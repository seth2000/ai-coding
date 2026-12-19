# DeepSeek V4.1 Flash vs Claude Opus 5.5: A Dated Snapshot, Not a Buying Guide

**Current API check:** the `deepseek-flash` alias, the public apps and the API moved from the `1017` checkpoint to **V4.1-Flash-1214 on 14 December 2026**. The comparison that originally gave this file its name measured `1017`. Its community tests therefore describe a model no longer served under that alias.

This revision keeps the old evidence as history, records what changed, and replaces the routing advice with an evaluation protocol that survives the next checkpoint.

> **Last verified:** 20 Dec 2026
> **Status:** Dated research note / archived 1017 snapshot. Prices, checkpoints, harnesses and benchmarks move faster than prose. Re-run your own evaluation before using any statement here to choose a model.

## Summary

- **The original `1017` snapshot was real but is no longer current.** Official community tests and the previous version of this note measured DeepSeek V4.1 Flash 1017 against Claude Opus 5.5. On 14 December DeepSeek replaced 1017 with **1214** in its web app and API. The API name and price stayed the same, which is exactly why old results are easy to misattribute.
- **Under the same current index, Opus 5.5 still leads 1214 on overall capability, but the gap is smaller.** Artificial Analysis's Intelligence Index v5.1, published 18 December, scores DeepSeek V4.1 Flash 1214 (max) at **38** and Claude Opus 5.5 (max) at **55**. The previous note recorded 32 vs 59 under the then-current index. Those pairs are not directly comparable: both the model and the index changed.
- **The two-model frame was already incomplete on 26 November.** Claude Fable 5.2 was available, priced at $8 / $40 per million input / output tokens and scoring 62 in the same AA v5.1 table. Gemini 4 Neon scored 59. A choice between only Flash and Opus 5.5 is a useful cost contrast, not a complete model-selection guide.
- **Treat “Opus plans, Flash works” as a hypothesis to test, not a validated universal routing policy.** The 1017 community tests were small and none was reproduced on 1214. The right unit of evaluation is the whole configuration — checkpoint, effort, harness, tools and verification policy — measured by cost per accepted change, not by a vendor headline or a token-price ratio.

## 1. Timeline that matters

| Date (2026) | Event | Why it changes the note |
|---|---|---|
| 22 Sep | Claude Opus 5.5 released | The Opus baseline in the original table |
| 17 Oct | DeepSeek V4.1 Flash `1017` checkpoint | The model actually measured in the original community tests |
| 9 Nov | Claude Fable 5.2 released | A higher-capability, higher-price Anthropic model already missing from the 26 Nov comparison |
| 14 Dec | DeepSeek V4.1 Flash `1214` replaces 1017 across web, app and API | Old test results no longer describe the live `deepseek-flash` |
| 18 Dec | Artificial Analysis Intelligence Index v5.1 | Scores and several evaluations changed; old and new index numbers cannot be mixed |

The `1017` and `1214` names are checkpoint identifiers, not separate API names. The official instruction remains: call `deepseek-flash` for the latest model. **A date-stamped checkpoint matters more than a family name in any evaluation.**

## 2. The original comparison — what was measured

The table below is the stable, non-benchmark part of the original snapshot. Prices are list prices per million tokens unless stated. DeepSeek's API also has off-peak pricing at half its peak rates; the table uses peak rates and is therefore not the cost for every workload.

| | DeepSeek V4.1 Flash (`1017`) | Claude Opus 5.5 |
|---|---|---|
| API price, input / output per 1M tokens (peak) | $0.30 / $1.20 | $4.00 / $20.00 |
| Cached input per 1M tokens | $0.006 | $0.20 |
| Nominal context window | 1,048,576 tokens | 1,000,000 tokens |
| Weights | Open; MIT license | Closed; API only |
| Current status | Superseded by `1214` in the live API and apps | Still in Anthropic's current lineup |

Two mechanical conclusions survived the update: **V4.1 Flash is much cheaper per token at list price**, and **nominal context windows are similar**. Neither is a quality result. The original note itself correctly warned that cost per task differs from a blended token-price multiple because models use different numbers of input, cached, reasoning and output tokens, and because effort settings change the bill.

### The original benchmark rows are historical

The 26 November version recorded an AA Intelligence Index of **32 vs 59** and a Terminal-Bench 4.1 result of **32.3% vs 59.1%**, plus per-task costs and speed. Those were snapshot readings of a moving third-party dashboard. The original AA comparison URL now returns 404, and AA republished its index on 18 December with changed evaluations.

Those old numbers are superseded for selecting today's model. They remain useful for one purpose only: they show how quickly a confident comparison can become a description of a retired checkpoint. The archived version is in Git history at commit `29f8474` if you need the exact table.

## 3. What the live checkpoint changed

DeepSeek's official [14 December update](https://api-docs.deepseek.com/news/news261214/) states:

- `1214` is live across the official web app, app and API; `deepseek-flash` resolves to it and prices are unchanged.
- The model was trained on Nvidia GPUs and Ascend 950DT hardware and adds parallel tool calling and substantially stronger long-horizon agent and computer-use capability.
- DeepSeek's **own** reported scores for 1214 include Terminal-Bench 4.1 **61.1**, Terminal-Bench Science 0.1 **46.5**, SWE-sweep **13.1**, OSWorld V2.1 **83.3** and THU-ResearchMath **65.7**.
- The coding-agent figures were obtained with the **Claude Code harness**. The OSWorld score uses an offline 82-task subset; THU-ResearchMath is a private test set.

These are vendor-reported results, not an independent reproduction. They do establish that this was a substantive update, not a rename. Any 1017 result — good or bad — is now a statement about a retired checkpoint.

### The independent snapshot from Artificial Analysis

[Artificial Analysis Intelligence Index v5.1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1), published 18 December, reports:

| Model | AA Intelligence Index v5.1 |
|---|---:|
| Claude Fable 5.2 (max) | 62 |
| Gemini 4 Neon (xhigh) | 59 |
| Claude Opus 5.5 (max) | 55 |
| GPT-6.2 Sol (max) | 54 |
| Kimi K3.1 Pro | 43 |
| DeepSeek V4.1 Flash 1214 (max) | 38 |

This is one benchmark family with its own weights and limits. It is not a universal ranking. Two facts from it are directly relevant to the old note:

1. **Opus 5.5's overall-capability lead over DeepSeek Flash remains substantial even after the update** — 55 vs 38 on this index. “Flash is cheap and much better now” does not mean “the gap is gone”.
2. **The index itself changed on 18 December.** AA says scores fell by about three points on average largely because it replaced one physics evaluation and upgraded others. The move from the old 32 vs 59 to 38 vs 55 combines a model update, a deeper-evaluation update and a methodology change. Do not attribute the whole move to either model.

Anthropic's [current model overview](https://platform.claude.com/docs/en/models/overview) recommends Opus 5.5 for most workloads and Fable 5.2 for demanding reasoning and long-horizon agentic work, at roughly twice Opus's list price. That is a useful default recommendation from the vendor, not an independent evaluation. For current pricing, limits and deprovisioning dates, the vendor page is authoritative.

## 4. The community tests were evidence about 1017 — and mostly weak evidence even then

The original Section 2 collected six tests. None was reproduced here, none should be presented as a current result for 1214, and their evidential weight differed enormously:

| Evidence | What it originally suggested | Its status after 1214 |
|---|---|---|
| Single-run landing-page comparison: Flash faster and cheaper on a strict design brief | Bounded UI work might favour the cheap model | One run, different harnesses; cannot establish a general speed or quality difference; now about 1017 only |
| Diplomacy tournament: tie on agreement outcomes | Flash could match Opus on a narrow multi-agent negotiation task | Not coding; small per-model sample; now about 1017 |
| LeanZero Forge 2.0 + Gauntlet 7.2: median roughly 0.45 vs 0.67, much higher cost for Opus | Opus handled more edge cases in agentic app builds | Best of the community items, but two builds per model, one author's harness, not reproduced; now about 1017 |
| Informal planner/worker reports: Opus uses fewer tokens when Flash does scoped work | Hybrid “Opus plans, Flash works” could balance cost and quality | Anecdotes from unspecified users and settings; not a routing result |
| Informal reports that Flash at high context loses constraints | Opus more reliable on long-context debugging | Anecdotal and about 1017; official 1214 claims much stronger long-horizon performance but is vendor-reported |
| Informal visual/spatial comparisons | Opus better on vague creative prompts | Anecdotal; not a controlled capability test |

The most valuable observation in the old note was its own admission that LeanZero's two 1017 builds scored **0.2422 and 0.6618**, a spread larger than most between-model differences on its board. That is an argument for repeated runs, confidence intervals and variance reporting — not for ranking two models from one run each. Keep that lesson. Drop the old ranking table.

The speed figures deserve the same treatment. One informal harness reported Flash near 1,000 output tokens/s and Opus around 155; AA's first-party measurements were in very different ranges. Provider, caching, effort, reasoning tokens and tool waits dominate such comparisons. **Wall-clock time to an accepted result** is a better user outcome than tokens per second.

## 5. How to choose now

### 5.1 Stop routing on the model name alone

The thing you deploy is a bundle:

> **model checkpoint + reasoning effort + harness + system/context policy + tools + verification and review policy.**

Change any component and the result can move. A 2026 model note should therefore report the bundle alongside every score. The newer [Obligation Turn](the-obligation-turn.md) adds the missing denominator: what did one *retained* change cost, including retries, review and recovery?

### 5.2 A routing experiment worth trusting

If your work is repeatable, run an evaluation before choosing:

1. **Sample your own backlog.** Use 20–50 held-out tasks, stratified by easy/medium/hard and by risk. Public leaderboard wins may not survive your repository, tools and definition of done.
2. **Freeze the non-model variables.** Same harness, tools, effort policy, context budget and acceptance checks. Record checkpoint IDs, provider and date.
3. **Run each task at least three times per configuration.** Report median, spread and failures — not just the best run. LeanZero's two-build spread is the reason.
4. **Do not let the evaluated model own the verdict.** Tests, grader and CI evidence live outside its writable workspace. A failed test can trigger escalation only if the failure is trustworthy.
5. **Measure the full cost.** Include input, cached, reasoning and output tokens; wall-clock time; human review minutes; rework rounds; and incidents or reverts. Compare **cost per accepted, retained change**, not cost per million tokens.
6. **Re-run when the checkpoint or harness changes.** Alias-based routing is a moving target. Prefer pinned checkpoints for production evaluations and make an alias change a trigger to revalidate.

### 5.3 The defensible default, as of 20 December 2026

For a cost-sensitive task with clear acceptance checks, **start by testing V4.1 Flash 1214**. It is dramatically cheaper per list-price token, open-weight under MIT, and its family has improved on the vendor's numbers. For ambiguous requirements, long-horizon reliability, architecture or high-blast-radius work, **test Opus 5.5 and also Claude Fable 5.2**; Opus still leads 1214 by a wide margin on AA v5.1, and Fable is the vendor's higher-effort option. For other vendors, Gemini 4 Neon scores above Opus 5.5 on AA v5.1 and may warrant inclusion. These are starting hypotheses for your eval, not a purchase order.

“Send everything to Flash first and escalate when tests fail” is a reasonable experiment, not a policy. If the cheap model can weaken or edit the tests, escalation measures its ability to pass the wrong oracle. Pair it with the [verification-first](verification-first-ai-coding.md) controls and hold out tasks that neither model has seen.

## 6. Limitations

- **This note is a dated snapshot.** Its current facts were checked on 20 December 2026. Model aliases, prices, checkpoints and vendor recommendations can change without notice.
- **Vendor results are vendor results.** DeepSeek's 1214 benchmark numbers and Anthropic's model recommendations are useful disclosures, not independent replications.
- **Third-party indices disagree and change.** Artificial Analysis, LLM Stats and other leaderboards use different suites, effort settings and aggregation. Never splice their scores into one ranking. AA's 18 December update explicitly changed the index.
- **Community evidence is weak and now historical.** The old tests were small, differently harnessed and not reproduced. No claim here says 1214 will repeat 1017's outcomes; the release is recent enough that independent evaluations are still catching up.
- **Prices are list prices, not your bill.** DeepSeek has peak/off-peak rates; Anthropic has batch and caching terms; your provider may mark up or cache differently. Cost per accepted change is the quantity to measure.
- **Open weights are not free hosting.** MIT licensing removes a legal restriction, not a GPU bill. A self-hosted model can cost more than an API for small workloads.
- **This file keeps its old filename for link stability.** The content describes a moving target; trust the dated facts and your own eval over the filename.

## 7. Related reading

- [AI Coding Workflows](ai-coding-workflows-guide.md) — the workflow these model choices plug into.
- [Verification-First AI Coding](verification-first-ai-coding.md) — why a green check is only evidence if the verifier is trustworthy.
- [Context Engineering for Coding Agents](context-engineering-for-coding-agents.md) — why the same weights behave differently at different context loads.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — what must be enforced outside the model.
- [Asking an Agent for a Code Review](review-requests-for-coding-agents.md) — review as evidence seeking, not an approval gate.
- [Multi-Agent Orchestration](multi-agent-orchestration.md) — why parallel writers are not the default.
- [The Obligation Turn](the-obligation-turn.md) — cost and autonomy measured by retained promises.
- [The Priesthood Problem](the-priesthood-problem.md) — who captures the gains when frontier access and price become stratified.
- [All notes](README.md)

## Sources

### Primary checks

- DeepSeek, [*DeepSeek V4.1 Flash 进阶更新：自主执行，一步到位*](https://api-docs.deepseek.com/zh-cn/news/news261214/), 14 December 2026. The announcement states the switch to `1214`, unchanged API name/pricing, training hardware and benchmarks.
- DeepSeek, [*Change Log*](https://api-docs.deepseek.com/updates/), entries for 2026-12-14 and 2026-10-17 (and the 2026-08-13 note on peak/off-peak pricing).
- Anthropic, [*Models overview*](https://platform.claude.com/docs/en/models/overview), accessed 20 December 2026: current lineup, pricing, context and recommended use.

### Independent/third-party snapshot

- Artificial Analysis, [*Announcing Artificial Analysis Intelligence Index v5.1*](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1), 18 December 2026. Contains the scores quoted in Section 3 and explains the evaluation/methodology changes.

### Historical record

- The previous version of this note is preserved in Git history at commit `29f8474`. Its old third-party comparison links are no longer reliable; the only safe use of its 1017 rows is as a dated record of what was believed on 26 November.
- DeepSeek, [*DeepSeek-V4.1-Flash-1214 model weights*](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214). Community quantisations are not the primary weights.
