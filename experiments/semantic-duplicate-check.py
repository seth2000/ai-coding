#!/usr/bin/env python3
"""Check semantic duplicates with embeddings and bidirectional NLI.

This is a small, explicit demonstration on hand-labelled pairs, not a
benchmark. Candidate recall uses a multilingual embedding model. Verification
uses a multilingual NLI model in both directions and reports uncertainty rather
than forcing a verdict.

Install (tested 1 Jan 2027, Python 3.13, CPU):
    python -m venv .venv-semantic
    .venv-semantic/Scripts/python -m pip install torch==2.9.1 \
        --index-url https://download.pytorch.org/whl/cpu
    .venv-semantic/Scripts/python -m pip install \
        -r experiments/semantic-requirements.txt

Run:
    .venv-semantic/Scripts/python experiments/semantic-duplicate-check.py
    .venv-semantic/Scripts/python experiments/semantic-duplicate-check.py \
        --out experiments/semantic-duplicate-results.json

Models download from Hugging Face on first run. No network source is treated
as evidence here; the inputs are local fixtures.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import sentence_transformers
import torch
import transformers
from sentence_transformers import CrossEncoder, SentenceTransformer


EMBED_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
NLI_MODEL = "MoritzLaurer/mDeBERTa-v3-base-mnli-xnli"

# Deliberately conservative review band. These are not universal thresholds:
# calibrate on labelled pairs from the target language, domain and model.
ENTAIL_MIN = 0.80
CONTRADICT_MIN = 0.80


PAIRS = [
    {
        "id": "en-verbatim",
        "gold_relation": "equivalent",
        "a": "Daily walking reduced falls by 20 percent in older adults.",
        "b": "Daily walking reduced falls by 20 percent in older adults.",
        "gold_reason": "identical text",
    },
    {
        "id": "en-paraphrase",
        "gold_relation": "equivalent",
        "a": "Daily walking reduced falls by 20 percent in older adults.",
        "b": "Among older adults, a daily walking routine lowered fall rates by one fifth.",
        "gold_reason": "synonyms and 20 percent = one fifth",
    },
    {
        "id": "en-ai-rewrite",
        "gold_relation": "equivalent",
        "a": "Daily walking reduced falls by 20 percent in older adults.",
        "b": "A daily walking regimen cut the incidence of falls by 20% among seniors.",
        "gold_reason": "same claim, different wording",
    },
    {
        "id": "en-added-detail",
        "gold_relation": "a_entails_b",
        "a": "In a 12-month trial, daily walking reduced falls by 20 percent in adults aged 65 or older.",
        "b": "Daily walking reduced falls in adults aged 65 or older.",
        "gold_reason": "A adds duration and a magnitude; B is a weaker summary",
    },
    {
        "id": "en-scope-narrowing",
        "gold_relation": "b_entails_a",
        "a": "Daily walking reduced falls by 20 percent in older adults.",
        "b": "Daily walking reduced falls by 20 percent in older adults with osteoporosis.",
        "gold_reason": "B is a narrower population and therefore entails the broader A",
    },
    {
        "id": "en-modality",
        "gold_relation": "b_entails_a",
        "a": "Daily walking may reduce falls by 20 percent in older adults.",
        "b": "Daily walking reduces falls by 20 percent in older adults.",
        "gold_reason": "certainty entails possibility, not the reverse",
    },
    {
        "id": "en-causal-vs-association",
        "gold_relation": "a_entails_b",
        "a": "Daily walking reduces falls by 20 percent in older adults.",
        "b": "Daily walking is associated with 20 percent fewer falls in older adults.",
        "gold_reason": "a causal claim entails association, not the reverse",
    },
    {
        "id": "en-negation",
        "gold_relation": "contradiction",
        "a": "Daily walking reduced falls by 20 percent in older adults.",
        "b": "Daily walking did not reduce falls by 20 percent in older adults.",
        "gold_reason": "negation flips the claim",
    },
    {
        "id": "en-number",
        "gold_relation": "contradiction",
        "a": "Daily walking reduced falls by 20 percent in older adults.",
        "b": "Daily walking reduced falls by 12 percent in older adults.",
        "gold_reason": "different effect magnitude",
    },
    {
        "id": "en-time-horizon",
        "gold_relation": "different",
        "a": "Daily walking reduced falls by 20 percent over 12 months in older adults.",
        "b": "Daily walking reduced falls by 20 percent over 24 months in older adults.",
        "gold_reason": "different follow-up horizons; both could be true over different windows, so not equivalent",
    },
    {
        "id": "en-different-outcome",
        "gold_relation": "different",
        "a": "Daily walking reduced falls by 20 percent in older adults.",
        "b": "Daily walking improved balance scores in older adults.",
        "gold_reason": "different outcome; related topic, not the same proposition",
    },
    {
        "id": "zh-paraphrase",
        "gold_relation": "equivalent",
        "a": "每天步行能降低老年人的跌倒风险。",
        "b": "每日散步可减少老年群体的跌倒风险。",
        "gold_reason": "语序和用词不同，命题相同",
    },
    {
        "id": "zh-negation",
        "gold_relation": "contradiction",
        "a": "每天步行能降低老年人的跌倒风险。",
        "b": "每天步行不能降低老年人的跌倒风险。",
        "gold_reason": "否定词改变了真值",
    },
    {
        "id": "zh-number",
        "gold_relation": "contradiction",
        "a": "康复训练使参与者的跌倒次数减少了20%。",
        "b": "康复训练使参与者的跌倒次数减少了12%。",
        "gold_reason": "数字不同，不可互换",
    },
    {
        "id": "zh-cross-lingual",
        "gold_relation": "equivalent",
        "a": "Daily walking reduces the risk of falls in older adults.",
        "b": "每天步行能降低老年人的跌倒风险。",
        "gold_reason": "cross-lingual paraphrase of the same claim",
    },
]


def normalise_label(label: str) -> str:
    value = label.lower().strip()
    if value.startswith("entail"):
        return "entailment"
    if value.startswith("contrad"):
        return "contradiction"
    if value.startswith("neutral"):
        return "neutral"
    raise ValueError(f"unrecognised NLI label: {label!r}")


def nli_record(probabilities: np.ndarray, id2label: dict[int, str]) -> dict:
    by_label = {
        normalise_label(id2label[index]): float(probabilities[index])
        for index in range(len(probabilities))
    }
    return {
        "predicted": max(by_label, key=by_label.get),
        "p_entailment": round(by_label.get("entailment", 0.0), 6),
        "p_neutral": round(by_label.get("neutral", 0.0), 6),
        "p_contradiction": round(by_label.get("contradiction", 0.0), 6),
    }


def verdict(ab: dict, ba: dict) -> str:
    """Conservative relation from two directional NLI distributions."""
    if (
        ab["p_contradiction"] >= CONTRADICT_MIN
        or ba["p_contradiction"] >= CONTRADICT_MIN
    ):
        return "conflict"
    a_to_b = ab["p_entailment"] >= ENTAIL_MIN
    b_to_a = ba["p_entailment"] >= ENTAIL_MIN
    if a_to_b and b_to_a:
        return "equivalent_candidate"
    if a_to_b:
        return "a_entails_b_only"
    if b_to_a:
        return "b_entails_a_only"
    return "unresolved"


def surface_cues(text: str) -> dict:
    """Cues for human review, not truth conditions and not a decision rule."""
    number = re.findall(r"\d+(?:[.,]\d+)?(?:%|％)?", text)
    negation = re.findall(
        r"\b(?:not|no|never|neither|cannot|can't|doesn't|don't|didn't)\b|不是|不能|不会|没有|并未|无法|不",
        text,
        flags=re.IGNORECASE,
    )
    modal = re.findall(
        r"\b(?:may|might|could|possibly|probably|must|will)\b|可能|也许|或许|一定|必须|将会",
        text,
        flags=re.IGNORECASE,
    )
    return {
        "numbers": sorted(set(number)),
        "negation_terms": sorted(set(negation)),
        "modal_terms": sorted(set(modal)),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--embed-model", default=EMBED_MODEL)
    parser.add_argument("--nli-model", default=NLI_MODEL)
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--out", type=Path, help="optional JSON output path")
    args = parser.parse_args()

    print(f"Loading embeddings: {args.embed_model}", flush=True)
    embedder = SentenceTransformer(args.embed_model, device=args.device)
    print(f"Loading NLI: {args.nli_model}", flush=True)
    nli = CrossEncoder(args.nli_model, device=args.device)
    id2label = {
        int(key): value for key, value in nli.model.config.id2label.items()
    }

    texts = sorted(
        {text for pair in PAIRS for text in (pair["a"], pair["b"])}
    )
    vectors = embedder.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False,
        convert_to_numpy=True,
    )
    vector_by_text = dict(zip(texts, vectors))

    rows = []
    for pair in PAIRS:
        a, b = pair["a"], pair["b"]
        cosine = float(
            np.dot(vector_by_text[a], vector_by_text[b])
        )
        outputs = nli.predict(
            [(a, b), (b, a)],
            apply_softmax=True,
            show_progress_bar=False,
            convert_to_numpy=True,
        )
        ab = nli_record(outputs[0], id2label)
        ba = nli_record(outputs[1], id2label)
        predicted = verdict(ab, ba)
        rows.append(
            {
                **pair,
                "embedding_cosine": round(cosine, 6),
                "nli_a_to_b": ab,
                "nli_b_to_a": ba,
                "nli_verdict": predicted,
                "surface_cues": {
                    "a": surface_cues(a),
                    "b": surface_cues(b),
                },
            }
        )

    gold_equivalent = [
        row["gold_relation"] == "equivalent" for row in rows
    ]
    predicted_equivalent = [
        row["nli_verdict"] == "equivalent_candidate" for row in rows
    ]
    false_equivalence = [
        row["id"]
        for row, gold, predicted in zip(
            rows, gold_equivalent, predicted_equivalent
        )
        if not gold and predicted
    ]
    missed_equivalence = [
        row["id"]
        for row, gold, predicted in zip(
            rows, gold_equivalent, predicted_equivalent
        )
        if gold and not predicted
    ]
    exact_relation_matches = [
        row["id"]
        for row in rows
        if {
            "equivalent": "equivalent_candidate",
            "a_entails_b": "a_entails_b_only",
            "b_entails_a": "b_entails_a_only",
            "contradiction": "conflict",
            "different": "unresolved",
        }[row["gold_relation"]]
        == row["nli_verdict"]
    ]

    result = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "models": {
            "embeddings": args.embed_model,
            "nli": args.nli_model,
        },
        "runtime": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "torch": torch.__version__,
            "transformers": transformers.__version__,
            "sentence_transformers": sentence_transformers.__version__,
            "device": args.device,
        },
        "thresholds": {
            "entailment_min": ENTAIL_MIN,
            "contradiction_min": CONTRADICT_MIN,
            "note": "Review band chosen for this demonstration, not calibrated thresholds.",
        },
        "nli_id2label": {str(k): v for k, v in id2label.items()},
        "summary": {
            "pairs": len(rows),
            "gold_equivalent": sum(gold_equivalent),
            "predicted_equivalent": sum(predicted_equivalent),
            "false_equivalence": false_equivalence,
            "missed_equivalence": missed_equivalence,
            "exact_relation_matches": len(exact_relation_matches),
            "relation_mismatches": [
                {
                    "id": row["id"],
                    "gold": row["gold_relation"],
                    "predicted": row["nli_verdict"],
                }
                for row in rows
                if row["id"] not in exact_relation_matches
            ],
        },
        "pairs": rows,
    }

    print()
    print(
        f"{'id':<27} {'gold':<15} {'cosine':>8} "
        f"{'A>B':<14} {'B>A':<14} verdict"
    )
    for row in rows:
        print(
            f"{row['id']:<27} {row['gold_relation']:<15} "
            f"{row['embedding_cosine']:>8.3f} "
            f"{row['nli_a_to_b']['predicted']:<14} "
            f"{row['nli_b_to_a']['predicted']:<14} {row['nli_verdict']}"
        )
    print()
    print(json.dumps(result["summary"], ensure_ascii=False, indent=2))
    print(
        "\nScope: hand-labelled, mostly short synthetic sentences. "
        "Cosine is candidate-generation signal; NLI is fallible verification. "
        "Neither establishes provenance, independence or truth."
    )

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        print(f"\nWrote {args.out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
