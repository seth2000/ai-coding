# Asking an Agent for a Code Review: Prompts That Produce Findings

Reviewer agents fail in four familiar ways, pulling in two directions: they approve too easily, and when they do complain, they often complain about the wrong things. Prompt and output-contract design help, but they are not the whole cause — and a review is a source of hypotheses, not a reliable release gate.

> **Last verified:** 20 Dec 2026
> **Status:** Stable guidance. Template wording is a starting point; the output contract is the part that matters.

## Contents

1. [How reviewer agents fail](#1-how-reviewer-agents-fail)
2. [The minimum viable review request](#2-the-minimum-viable-review-request)
3. [The output contract](#3-the-output-contract)
4. [Turn opinions into evidence](#4-turn-opinions-into-evidence)
5. [What context to give, and what to withhold](#5-what-context-to-give-and-what-to-withhold)
6. [Layer the review: don't spend tokens on lint](#6-layer-the-review-dont-spend-tokens-on-lint)
7. [Calibrate the review, not just the prompt](#7-calibrate-the-review-not-just-the-prompt)
8. [Four prompts you can copy](#8-four-prompts-you-can-copy)
9. [Anti-patterns](#9-anti-patterns)
10. [Limitations](#10-limitations)
11. [Related reading](#11-related-reading)
12. [Sources](#12-sources)

---

## 1. How reviewer agents fail

| Failure | What it looks like | What contributes to it |
|---|---|---|
| **Approval bias** | "This looks good overall, a few minor suggestions" — on a diff with an unhandled null and no authz check | Asking for a verdict and evidence-free agreement; helpfulness and agreeableness tendencies in the model; a plausible-looking diff |
| **Coverage mode** | Forty comments: naming, spacing, "consider extracting a helper", zero on correctness | No priority rubric, so easy-to-state observations may crowd out harder failure paths; "find all bugs" encourages volume and speculation |
| **Diff-only tunnel vision** | Detailed review of the changed lines, silent about the code path the change broke | No intent and no access to callers, dependents or the code outside the diff |
| **Reviewer turns author** | It rewrites the implementation instead of describing the problem | You asked it to "fix anything it finds", or gave it write tools; the reviewer then owns the change |

These tendencies are real, but they are not one prompt bug. Two recent preprints set expectations. **CR-Bench-v2** (3 Nov 2026) evaluates review against pull requests with known defects: even the strongest systems detect only about one third of known defects, and Gemini Code Assist detects 8.1%. **More Effort or a Different Model?** (6 Dec 2026) covers 1,800 reviews of 90 agent-written patches by 20 reviewer settings; no setting was a reliable gate, and Claude Opus 5.5 at high effort still accepted 41% of the wrong patches. These are preprints on particular benchmarks; the absolute rates are not universal. They are enough to rule out treating prompt wording as a cure or a reviewer as a trustworthy gate. A good review produces a small set of falsifiable hypotheses worth checking.

> **The ask determines the answer.** "Is this good?" and "What would break in production?" are the same diff and often very different reviews.

A rubric still matters: it makes priority and evidence explicit, so low-value observations do not crowd out harder correctness and failure-path questions. But do not assume that a model without a rubric literally optimises for style because style is "verifiable in one line". The evidence shows biased, noisy review; it does not establish one internal optimisation target.

## 2. The minimum viable review request

Six parts. Missing any one increases the chance of a vague answer; missing intent or the rubric is usually the most damaging.

1. **Scope** — what is under review, and what is explicitly out of scope (other branches, uncommitted experiments, the legacy module).
2. **Artifact** — the diff itself, not a summary of it, plus read-only repository access (or at least the relevant call sites, dependents, tests and interfaces). Focus it; split it if it is too large.
3. **Intent** — the acceptance criteria, so "wrong" has a definition. Without intent a reviewer can still spot some generic defects, such as null handling or injection, but cannot decide specification conformance.
4. **Rubric** — the ordered list of what counts as a finding, and what does not.
5. **Output contract** — the exact shape of the answer: label, severity, location or scope, scenario where required, verification step, and evidence.
6. **Boundaries** — do not edit, do not rewrite, do not approve, and do not spend effort on what a linter decides. Enforce this with read-only tools and no write credentials; a sentence in the prompt is not a security boundary.

Intent and rubric are the two parts most often missing. Without them, review drifts toward generic defect lists or style commentary: sometimes useful, but it cannot settle whether the change does what was asked. The linter does not answer that question either.

## 3. The output contract

Ask for a shape you can triage. A prose-only verdict slides into approval; the fields below make each claim checkable and tell you what kind of claim it is.

Adapted from [Conventional Comments](https://conventionalcomments.org/) — its labels and decorations are worth stealing because they make the kind of comment and its blocking status explicit:

```text
issue (blocking): Order total overflows int32 when quantity × unitPrice exceeds 2^31 − 1
file: src/orders/Total.ts:41
scenario: accumulator is int32; unitPrice = 1, quantity = 2_147_483_648 (2^31) -> expected 2147483648, returns -2147483648
verify by: add a test `Total_Quantity2Pow31_ReturnsWideTotal` asserting the returned total equals 2147483648
```

Keep the `(blocking|non-blocking)` decoration: blocking means resolve before acceptance; non-blocking does not. The label determines which fields are required:

| Label | Use for | Required fields |
|---|---|---|
| `issue` | A defect with a concrete failure | location or scope; a failing scenario; a verification step |
| `todo` | A necessary follow-up not shown to fail, such as a missing test or document | location or scope; the required change; a completion condition |
| `question` | An uncertainty the available context cannot settle | location or scope; the question; what evidence would settle it |
| `suggestion` | A non-blocking improvement | location or scope; the proposed change; rationale or trade-off |

Rules that keep the output honest:

- **Location or explicit scope.** An `issue` or `todo` without a `file:line` must say what is absent and where you searched. A finding without any location or scope is hard to triage; a missing control can be real even when no line exists to cite.
- **A failing scenario is required for `issue`.** "This could be a problem" is not an issue; "for unitPrice = 1 and quantity = 2^31 this returns −2147483648" is. Do not fabricate a failure scenario for a `question` or `suggestion`; state the uncertainty and what would settle it.
- **A verification step is required for `issue` and `todo`** — a test to write, a command to run, an input to try. If no such check is feasible, say what evidence is available and what remains unknown. This is what makes the review auditable instead of rhetorical.
- **Silence must be explicit and evidenced.** For each category write "no findings in category N" and what was inspected. An empty list is ambiguous; "nothing found" without coverage is not a clean bill of health.
- **No approval authority.** Remove "approve" as an output. But an agreeable reviewer can still approve by returning an empty list: require category coverage and evidence for clean categories, and keep code review separate from the execution-based release gate.

| Weak output | Usable output |
|---|---|
| "Error handling could be improved." | "`issue (blocking): fetchOrders turns a 409 into the empty state; scope: src/orders/fetchOrders.ts:72; verify by stubbing 409 in the handler test`." |
| "Consider adding tests." | "`todo: the 400 path for limit=101 has no test; scope: OrderEndpointsTests; completion: add a test asserting status 400 for limit=101`." |
| "This looks correct." | "`question: what happens when two cursors arrive out of order? scope: OrderEndpoints.ts:88; would settle with the tie-break test`." |

## 4. Turn opinions into evidence

One of the highest-yield moves is to ask for a reproduction, not a worry. A failing input or test turns a review comment into a checkable claim. It is not a guarantee: proposed tests can be wrong, flaky or tautological, so a test is a lead until someone runs it.

| Instead of | Ask |
|---|---|
| "Are there any bugs?" | "Look for defects against the criteria. For each candidate, give a concrete failure scenario and a test or command that would expose it. If there is none, say no finding and list what you checked." |
| "Is this robust?" | "Give an input or sequence at the public interface that violates a stated requirement: a wrong result, exception, unauthorised access or leak." |
| "Did I miss anything?" | "List the acceptance criteria, then mark each CONFORMS / PARTIAL / NOT MET with `file:line` evidence." |
| "Is this secure?" | "For each new entry point, state where authz is enforced, with `file:line`, or say `not enforced`." |
| "Is the test good?" | "For each new or changed test, say whether it is an acceptance test (should fail if only the feature code is reverted) or a regression/characterisation test (should pass before and after). Which acceptance assertions still pass on reversion?" |

That last question is high-value because tests can be weakened, deleted, skipped or fitted to a broken implementation. But not every new test is an acceptance test: a regression or characterisation test should survive reversion and still pass. Ask separately whether the oracle — tests, harness, snapshots, CI configuration — was edited.

> **Make the finding falsifiable.** Ask what evidence would confirm or refute it. A hunch without a failing scenario is a question, not a blocking issue; a reviewer that cannot find one should say so and list what it tried.

## 5. What context to give, and what to withhold

**Give:**

- The diff, in full, with base and head commits.
- Read-only repository and tool access: files outside the diff, call sites, dependents, schemas, tests and configuration. Where useful and safe, an isolated reproduction workspace copied from the candidate, with no write path to the protected repository, CI or secrets.
- The acceptance criteria or the ticket, verbatim.
- The test command and results for both baseline and candidate: pass/fail summary, failing logs, seed and environment where relevant.
- The relevant ADR, or the interfaces and invariants the change must not break.
- The repository conventions that are *not* enforced by tooling.
- Known failed attempts and open risks. They are evidence, not a conclusion.

**Withhold:**

- **Your own conclusion.** "I think this is fine, just double-check" is an instruction to agree. Give the criteria and evidence, not your verdict.
- **The implementation chat and author's chain-of-thought.** The reviewer inherits the author's framing, including its mistakes. A short factual change summary with the diff is enough.
- **Noise.** Unrelated files, other branches, the whole session history and secrets dilute attention. "Everything else" is not a rule: call sites and tests outside the diff are often exactly what the reviewer needs.

**Fresh context is a default, not a guarantee.** A new session removes the author's framing and is a reasonable default; a reviewer that watched the code may inherit anchoring. But same-session review is weak evidence, not zero. Two small single-author 2026 preprints test the stronger claim: a fresh second review beat repeated same-session review, but across runs was not significantly better than a single same-session review; a top cross-model reviewer was not significantly different in F1 from a fresh same-model reviewer, though they found partly different errors (Jaccard 41.2%). The studies use planted errors and small samples and are not settled results. Treat a different model family as a diversity bet: it may find partly different defects, but it also brings different leniency, strictness and capability. Measure it on your own diffs.

**Independence is permissions and accountability, not just a new chat.** Give the reviewer read-only tools and no write credentials for the repository, CI or snapshots. Do not show it your conclusion. Require evidence, reproduce material findings, and assign a named human owner. A reviewer that can edit the thing it reviews is no longer an independent check.

**Chunk by concern, not by file.** A large diff can produce a shallower review when everything is requested at once. For example, make three passes over the same diff focused on intent, failure paths and tests, allowing overlap — three 400-line slices do not cover a 1,500-line diff. Keep read-only access to the relevant outside context in each pass, then add a cross-cutting pass for security and contracts, since splitting can hide interactions. Chunk size is a heuristic; no size guarantees findings.

## 6. Layer the review: don't spend tokens on lint

| Layer | Owner | Catches | Does not catch |
|---|---|---|---|
| Format, style, obvious dead code | Formatter, linter, static analysis | Consistency and some mechanically detectable defects | Semantic dead code, wrong behaviour |
| Types | Compiler | Shape mismatches | Wrong shapes that type-check |
| Behaviour | Test suite | Regression in covered behaviour | Uncovered paths, misread requirements |
| Intent conformance | Agent review with criteria | Some wrong-but-plausible implementations | Whether the requirement was right; categories outside the rubric reliably |
| Failure paths, contracts, security | Agent review with a rubric, plus deterministic scanners | Some unhandled states, compatibility breaks and missing authz; clues for deeper work | Abuse you did not think of, full attack surface; this is not an audit |
| Context, design, risk acceptance, accountability | Human owner or reviewer | Judgement about fit, trade-offs and whether to accept residual risk | Misses from fatigue, limited time, shared assumptions; humans are not infallible |

**The rule:** when a deterministic check can decide something, run it before asking a model. Not because the model is always wrong, but because deterministic evidence is repeatable and wasted findings cost reviewer credibility. Deterministic checks are incomplete; do not infer correctness from their silence.

Run the protected `./verify.sh` from the [verification guide](verification-first-ai-coding.md#7-put-the-definition-of-done-in-the-build) **before** the review, so the reviewer does not spend its budget telling you the build is broken. That step is necessary, not sufficient, and it does not make the review a gate.

## 7. Calibrate the review, not just the prompt

A review process you cannot measure degrades into ritual. Measure the review, not just whether you liked the wording. Four things worth recording:

- **Adjudicated precision on a sample.** Confirm or refute sampled findings by reproducing them or inspecting the evidence, blinded to reviewer and author where possible. Report confirmed ÷ (confirmed + refuted), plus unresolved count and sample size. This estimates precision on the sample, not the whole population. Author acceptance rate is only perceived usefulness: it is not precision, and a low rate does not by itself prove the rubric is too broad.
- **Sensitivity on a known set.** On held-out diffs with adjudicated known defects, or a seeded-fault set, report the fraction detected and the false-positive or usefulness rate on clean diffs. CR-Bench-v2 uses known-defect detection rate and usefulness rate. This estimates sensitivity on that distribution, not general recall.
- **Escaped-defect hit rate (retrospective).** For defects that shipped and caused harm, how often had the reviewer flagged the same failure path or category? This is a hit rate, not recall: you do not know all the defects that were missed and never surfaced.
- **Useful yield and cost.** Confirmed actionable findings per review-hour or per token. Track clean diffs too, so that a reviewer cannot look better simply by staying silent. Small samples are noisy; state the counts and time period.

**If an LLM judges the reviewers, calibrate the judge too.** An LLM-as-judge can triage open-ended qualities at scale, but its verdict is a signal, not execution evidence or ground truth. Code-judge decisions are highly sensitive to prompt presentation even when the code is unchanged, and evaluators can favour their own generations. Use a human-adjudicated calibration set, blind model and author identity, swap presentation order, use multiple judges where it matters, and report agreement and bias sensitivity. Do not optimise the reviewer against a single judge's scores.

Then version the rubric. Put it in the repo:

```text
docs/review-rubric.md
```

Not in your shell history. A rubric in the repository can be reviewed, diffed and improved. When a bug escapes, the same instinct as [treating a repeat mistake as a guardrail signal](ai-coding-workflows-guide.md) is useful — but triage first. The cause may be a missing test, tool, permission or clearer specification, not a missing rubric line.

> **Triage first; generalize second; prune later.** A missing review category may deserve one rubric line; a single incident does not. Add a line only for a generalisable review miss, merge duplicates, and delete lines that only fit one story.

## 8. Four prompts you can copy

### 8.1 Diff review with a rubric

```text
You are reviewing a diff in a repository you did not write. You have read-only
access to the repository; use it to check call sites, dependents, tests and
interfaces. Do not edit the repository, CI, credentials or external systems.

## Artifact
Base and head commits: <paste>
Diff: <git diff base...head>
Acceptance criteria: <paste>
Test command: <paste>
Baseline result: <pass/fail and relevant failure messages>
Change result: <pass/fail and relevant failure messages>

## Rubric (in priority order)
1. Intent: does the diff implement the acceptance criteria, and nothing else?
2. Correctness: wrong results, unhandled states, empty/null, off-by-one, concurrency.
3. Failure paths: swallowed errors, unbounded retries, partial writes.
4. Contracts: API and schema changes, backwards compatibility, migrations.
5. Security: authz on new entry points, untrusted input, secrets, injection,
   excessive tool or agent permissions.
6. Tests: classify new or changed tests as acceptance or regression; regression
   must pass before and after; acceptance should fail if only production code
   is reverted. Were assertions, tests, fixtures, snapshots or CI config weakened?

## Output
One block per finding, beginning with:
  <label> (blocking|non-blocking): <subject>
  scope: <path:line, symbol, or "cross-cutting: <what was searched>">
  scenario: <for issue: concrete input/sequence/state, observed vs expected>
  verify by: <command, test or inspection that could confirm or refute>
  evidence: <optional, but required when scope is not a single line>

Use labels issue, todo, question, suggestion.
  issue: scope + scenario + verify by
  todo: scope + required change + completion check
  question: scope + uncertainty + what would settle it
  suggestion: scope + proposed change + rationale
Do not invent a failure scenario for a question or suggestion.

For every category with no findings write "no findings in category N" and what
you checked. List changes the criteria did not ask for. Give no approve verdict;
findings are hypotheses, not decisions.

## Prohibitions
Do not edit files or rewrite the implementation. Do not comment on formatting,
naming or style that a linter owns. Do not approve; there is no approve.
Do not report a reproduction you did not run; if you could not run it, say so.
```

### 8.2 Adversarial review ("break it")

```text
Your goal is to try to find one input, sequence or environment in which this
change fails — or to report that you could not. You have read-only access to
the repository. An isolated copy may be used for reproduction; do not write to
the protected repository, CI, credentials or external systems.

Deliver, in order:
1. The three most plausible failure scenarios, ranked by impact × likelihood.
   Mark each as observed or hypothesised.
2. For the top one: the exact test (path, name, code) and the expected failure
   message. If you can run it in the isolated copy, report the command and output.
3. Which files a fix would have to touch. Do not write the fix.

Constraints: use the public interface unless the criteria require otherwise.
Do not modify shared files. If you cannot find a failure scenario, say
"no failure found", list what you tried, and state what remains untested.
```

### 8.3 Criteria conformance

```text
Here are the acceptance criteria and the diff. You may inspect the repository
read-only. Add no criteria of your own.

For each criterion output exactly one of CONFORMS / PARTIAL / NOT MET,
with file:line or repository evidence, and for PARTIAL or NOT MET the precise gap.

Then output a separate list: everything in the diff that the criteria did not ask for.
Then: any criterion that cannot be verified from the diff alone, and what would verify it.
```

This pass answers conformance only. It does not replace correctness, regression or security review; pair it with 8.1 and, where relevant, 8.4.

### 8.4 Security-focused pass

```text
This is a focused security review, not a security audit or penetration test.
Review for security; ignore style, naming and non-security performance. Use
read-only repository tools. Do not request or expose real secrets.

For each new or changed entry point or trust boundary report:
- where authentication, authorization and tenant boundaries are enforced
  (file:line) or "not enforced"
- input validation and output handling; injection surfaces: SQL, shell,
  template, path traversal
- secrets or sensitive data in code, logs, error messages, URLs, prompts or
  model context (or "none found")
- untrusted content reaching the model or its tools (repository files, issues,
  tool output): prompt injection, hidden context exposure, excessive agency
- new dependencies, hooks, scripts, generated code execution or CI permission
  changes: what they do, why they are needed, and supply-chain risk
- unbounded consumption or missing resource limits where relevant

Rate each finding: blocking | should-fix | note.
Where a control does not apply, write "not applicable" rather than omitting it.
State what you did not inspect. Do not give an overall security sign-off.
```

Use the [OWASP LLM Top 10 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) as a checklist for prompt-injection, secret-disclosure, excessive-agency and supply-chain questions. A bounded review is not an audit; run dedicated security testing where the risk warrants it.

## 9. Anti-patterns

| Anti-pattern | Why it fails |
|---|---|
| "Review this" | No scope, no rubric, no contract — you get generic commentary |
| "Is this good?" | Invites agreement; the model will find something nice to say |
| "Find all bugs" | Unbounded; produces speculation that costs triage time and lowers precision |
| "Be thorough" | Increases volume, not precision |
| "Fix anything you find" | The reviewer becomes the author, and you lose the only independent check you had |
| Reviewing in the authoring session | Same history and likely same framing; weak independence |
| Reviewing a summary instead of the diff | You are reviewing the agent's description of its own work |
| Asking about formatting | The linter already answered; you just taught the reviewer to nitpick |
| Accepting findings without reproducing them | Many are wrong or unreproducible; you pay triage cost and false alarms. Reproduce before acting |
| Treating "no findings" as approval | Removing the approve button does not remove sycophancy; require category coverage and evidence |
| Assuming a new session or another model makes a reviewer independent | Freshness and different training can diversify errors; permissions, evidence and accountability are what constrain it |

## 10. Limitations

- **A rubric is a frame, and a ceiling.** The reviewer is more likely to find what the rubric names; unlisted categories are easily missed. A broader rubric can also lower precision, so calibrate the trade-off rather than just adding more lines.
- **Sycophancy and leniency are reduced, not removed.** Fresh context, a no-approve contract and a different model can help somewhat; they do not make a reviewer reliable by nature. Frontier reviewers still accept wrong patches.
- **Benchmark evidence is provisional.** The 2026 studies cited here are preprints, some with small samples or planted errors and particular repositories; absolute numbers should not be assumed for your code. They establish risk and upper-bound scepticism, not universal performance.
- **Precision and sensitivity are expensive to estimate.** They need adjudicated ground truth and enough samples; author acceptance is not accuracy, and low rates do not identify a single cause.
- **Reviewer and author share training data,** so correlated blind spots persist even across model families. Cross-model review can surface partly different defects; it is not guaranteed decorrelation.
- **LLM judges add their own bias.** Code-judge verdicts are sensitive to prompt presentation and can favour their own outputs. Calibration and aggregation help; they remain signals, not ground truth.
- **Human reviewers are fallible too.** Fatigue, time pressure, hierarchy and shared assumptions produce misses and rubber stamps. Sign-off is a required control, not proof of correctness.
- **Review is not verification.** A finding is a hypothesis until you reproduce it — see [verification-first AI coding](verification-first-ai-coding.md).
- **Templates age.** The wording here is a starting point; the output contract and calibration loop are the durable parts. Revalidate against current models and benchmarks before relying on a dated claim.

## 11. Related reading

- [Verification-First AI Coding](verification-first-ai-coding.md) — evidence dimensions, why the reviewer is one signal rather than a gate, and what "reproduce it" means.
- [AI Coding Workflows: Pitfalls, Philosophies, Tooling & Architecture](ai-coding-workflows-guide.md) — the two-strike rule, and the guardrail hierarchy the rubric feeds into.
- [Context Engineering for Coding Agents](context-engineering-for-coding-agents.md) — fresh sessions, chunking, and what a reviewer's window costs.
- [Multi-Agent Orchestration](multi-agent-orchestration.md) — when the review itself fans out into parallel reviewers.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — the security pass, and what to do when a finding is a real incident.
- [DeepSeek V4.1 Flash vs Claude Opus 5.5](deepseek-v4.1-flash-vs-opus-5-5.md) — a dated model comparison and cheap-first-pass review snapshot, not a current model recommendation; check current models and prices before use.
- [All notes](README.md)

## 12. Sources

### Review guidance and tooling

- [Conventional Comments](https://conventionalcomments.org/) — the label and decoration format this article extends with required fields.
- [Google eng-practices: How to do a code review](https://google.github.io/eng-practices/review/reviewer/) — the human standard this borrows from, especially "what to look for" and how to write comments.
- [AGENTS.md](https://agents.md/) — an open format for project instructions, a possible place to point agents at `docs/review-rubric.md`. It is plain Markdown, not enforcement; loading and adherence are not guaranteed.
- [OWASP GenAI LLM Top 10 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) — published 4 Aug 2026; checklist context for the security-focused pass, not a substitute for a security audit.

### Evidence on reviewer and judge reliability

- Pereira et al., [CR-Bench-v2: Evaluating the Real-World Utility of AI Code Review Agents](https://arxiv.org/abs/2611.02566) (arXiv preprint v2, 3 Nov 2026) — known-defect detection around one third for the strongest systems; review needs context beyond the diff.
- Shen et al., [More Effort or a Different Model? How AI Code Reviewers Handle Plausible-but-Wrong Patches](https://arxiv.org/abs/2611.33639) (arXiv preprint v2, 6 Dec 2026) — 1,800 reviews of 90 patches by 20 settings; no reliable gate.
- Song, [Cross-Context Review: Improving LLM Output Quality by Separating Production and Review Sessions](https://arxiv.org/abs/2603.12123) (arXiv preprint v2, 1 Oct 2026) — small single-author study; fresh review versus same-session review.
- Song, [When Does a Second Model Help? Cross-Model Review in LLM Verification](https://arxiv.org/abs/2610.01471) (arXiv preprint v2, 6 Oct 2026) — small single-author study; cross-model review and partly different findings.
- Panickssery et al., [LLM Evaluators Recognize and Favor Their Own Generations](https://neurips.cc/virtual/2024/poster/96672) (NeurIPS 2024) — self-preference in LLM judges.
- Zhao et al., [Bias in the Loop: Auditing LLM-as-a-Judge for Software Engineering](https://arxiv.org/abs/2604.16790) (arXiv preprint, 18 Apr 2026) — code judges' sensitivity to prompt presentation.

The 2026 studies above are preprints on particular models, tasks and benchmarks; their rates are not universal. Use them as evidence about risks and limits, not as proof that any one tool or prompt is safe.
