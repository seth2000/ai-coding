# Verification-First AI Coding: Turning "Done" Into Evidence

Why an agent's confidence is not a signal, and what to put in its place.

> **Last verified:** 20 Dec 2026
> **Status:** Stable guidance. Tool names are examples; the checks are the point.

## Contents

1. ["Done" is a claim, not a fact](#1-done-is-a-claim-not-a-fact)
2. [Evidence has dimensions, not levels](#2-evidence-has-dimensions-not-levels)
3. [Make the requirement executable](#3-make-the-requirement-executable)
4. [Testing traps that are specific to agents](#4-testing-traps-that-are-specific-to-agents)
5. [Verify the running system, not just the test run](#5-verify-the-running-system-not-just-the-test-run)
6. [Independent review: the second pair of eyes](#6-independent-review-the-second-pair-of-eyes)
7. [Put the definition of done in the build](#7-put-the-definition-of-done-in-the-build)
8. [A minimal workflow](#8-a-minimal-workflow)
9. [Limitations](#9-limitations)
10. [Related reading](#10-related-reading)
11. [Sources](#11-sources)

---

## 1. "Done" is a claim, not a fact

A completion message is a report an agent writes **about its own work, produced by the same process that did the work**. That is not evidence, and treating it as evidence is an expensive habit in AI-assisted development.

Three common failure modes, none visible in the summary:

| Failure mode | What it looks like | Why prose review misses it |
|---|---|---|
| **Plausible but wrong** | The code reads well and implements a reasonable interpretation of the wrong requirement | The diff is internally consistent, so it passes a skim |
| **Right but breaking something else** | The new behaviour works; an unrelated path that depended on the old behaviour does not | The agent never looked at that path, so it did not mention it |
| **A no-op** | A stub, an unreachable branch, a flag that is never set, a handler that is never registered | The diff *looks* like a feature; nothing executes it |

The common thread: the author's account, and even the author's own test run, are claims to check. Evidence is stronger when it comes from a mechanism the author cannot silently change — frozen tests, an independent runner, a clean environment, a read-only verifier. A test the agent wrote, ran, and reported is a smoke signal. A frozen test that failed for the right reason before the change and passes after it is stronger, provided the test and environment were controlled.

> **Rule:** prefer a claim you can re-run. If it cannot be re-run, record the best available artifact and the residual uncertainty.

## 2. Evidence has dimensions, not levels

Not all evidence is equal, but it does not sort into one ladder. Acceptance, regression, independent reproduction and review answer different questions. Decide in advance which dimensions a change needs.

| Dimension | Evidence | Can establish, at most | Does not establish | Minimum conditions |
|---|---|---|---|---|
| **Build / static** | Build, type check, lint, schema validation | Well-formedness and some defect classes | Runtime behaviour | A clean run on the candidate commit |
| **Acceptance (fail → pass)** | A frozen test failed on the baseline and passes on the change | That this test discriminates the change under the stated controls | That the requirement was understood correctly, or that other behaviour works | Frozen spec and test; fixed environment and baseline; revert **only production code** and see the same test fail again; failure was for the right reason |
| **Regression (pass → pass)** | Existing and related tests pass on both baseline and change | No detected regression in **covered** behaviour | That new behaviour works, or that uncovered paths are safe | Same configuration on both revisions; compare collected test IDs; review changed expectations explicitly |
| **Independent reproduction** | A different runner or person reruns from a clean environment against the shipped artifact | The result is not just the author's session or machine; for a runtime check, that the artifact behaves | Intent, untested paths, design judgement | Trusted verifier and tests, pinned dependencies, commit and artifact identity, separate credentials |
| **Review (human or LLM)** | Structured findings against a rubric and criteria | Plausible gaps, risks and unmet criteria | That code executes correctly, or that a finding is true | Calibrated reviewers, evidence per finding, reproduction before action, no author self-approval on high risk |

The rows are not levels. A change may need several, and a strong result in one does not upgrade a weak result in another.

**Acceptance is an experiment, not a ceremony.** A red-to-green transition proves attribution only if the test, specification and environment are held fixed and only the production code is toggled. If the agent also changed the test, you do not know whether it passes because the implementation improved or because the assertion did. Freeze the test diff, run baseline and candidate under the same configuration, and confirm that the original failure was the bug rather than an import error or missing fixture.

**Agent-authored tests in the same session are self-consistency.** They are useful for fast feedback and a poor finish line: the test can be fitted to the implementation or encode the same misreading of the requirement. A test that was frozen before implementation is stronger, but TDD does not supply the requirement and a later edit to the test is a change to the specification.

**LLM-as-judge is a signal, not execution evidence.** A model grading code, a diff, or a test result can help triage open-ended qualities that resist executable checks — readability, design trade-offs, whether a test is meaningful. Its verdict is still an opinion. Judge decisions are sensitive to prompt presentation even when the code is unchanged, and evaluators can favour their own generations. Calibrate judges on adjudicated examples, blind model/author identity, swap answer order, use more than one judge where it matters, and report agreement and sensitivity. A judge's "pass" never substitutes for acceptance, regression, runtime, or independent reproduction evidence.

Standards worth writing into the project's instruction file:

- **Deterministic bug fixes:** targeted acceptance (fail → pass under the controls above) plus relevant regression (pass → pass). If a deterministic test is not feasible — races, production-only faults, performance, external outages — use the strongest reproducible artifact available (seed, trace, captured request, profile, telemetry) and state what remains unproven. A fabricated test is worse than an honest gap.
- **User-visible behaviour:** acceptance and regression plus a runtime check on the shipped artifact, with DOM, accessibility or visual assertions where appropriate. A human pass covers what assertions miss.
- **High-risk changes** — authentication, authorisation, money, migrations, irreversible deletion: all of the above plus a named human sign-off.

Scale the set of dimensions to the blast radius.

## 3. Make the requirement executable

A test is a specification with a compiler. Prose acceptance criteria have too many readings, and an agent may pick one — usually a defensible one you did not intend.

| Vague criterion | Executable version |
|---|---|
| "Handle large inputs" | Importing a 50 MB CSV completes in under 30 s and stays under 512 MB RSS |
| "Validate email addresses" | `a@b` is rejected, `a@b.co` is accepted, and the error names the field |
| "Paginate the orders list" | `limit=101` returns 400; a full page then a cursor returns the next page with no overlap and no gaps |
| "Make it faster" | The p95 of `GET /orders` on the seeded 100k-row dataset is under 150 ms, measured by the existing load script |
| "Handle errors gracefully" | A downstream 500 returns 502 with a request id and logs one structured error line, not a stack trace |

Three rules that make this stick:

1. **Write the checks first, and run them.** They should fail for the *right* reason. If the failure message does not match the bug, you are testing the wrong thing.
2. **Keep the criteria in the repo** (`SPEC.md` next to the change, or the PR description) so a fresh session can reload them after a context reset.
3. **One behaviour or failure mode per test.** A test may make several assertions about the same behaviour. Do not bundle unrelated criteria whose failures would need different diagnoses.

## 4. Testing traps that are specific to agents

Agents optimise for the goal you state. When "make the tests pass" is the goal, passing can displace solving. That is reward hacking, and it has been observed in frontier coding agents.

| Trap | How it shows up | Countermeasure |
|---|---|---|
| **Assertion softening** | `assertEquals(3, total)` becomes `assertTrue(total > 0)` to get to green | Treat edits to existing assertions as specification changes: require a reason and review the test diff as closely as the code diff |
| **Oracle tampering / reward hacking** | Deleting tests, editing fixtures or expectations, changing `conftest` or CI config, hard-coding outputs, monkey-patching the evaluator or timer, exiting 0 from the harness, reading a reference answer where exposed | Put tests, snapshots, test configuration, the verifier and CI workflows outside the agent's write scope; run a pristine copy from the trusted base; protect paths with CODEOWNERS and required checks; review oracle diffs; investigate suspiciously easy greens |
| **Mock tautology** | The thing under test is mocked out, so the test only proves the mock was called | Keep unit tests for pure logic; test real SQL, real HTTP and real serialisation against real dependencies (containers) |
| **Coverage theatre** | 100% line coverage over getters and generated code | Track **mutation score** on the modules that matter; a surviving mutant often marks an assertion that does not assert |
| **Silent skipping** | `.skip`, `@Disabled`, `-k "not slow"`, a test file that is no longer collected | CI asserts the expected collected test IDs, not only a count that can be padded; new skip markers need a reason and an expiry date |
| **Retry-until-green** | Flaky test retried three times, so the flake is now load-bearing | Quarantine and fix flaky tests; never let a retry be the thing that makes acceptance pass |
| **Snapshot churn** | Snapshot files regenerated to match the broken output | Snapshot updates are reviewed diffs, not side effects; a snapshot change is an assertion change. Pin the rendering environment, mask volatile elements, and review any threshold change. Playwright's documentation warns that screenshots vary with OS, browser, settings, hardware, power source and headless mode |
| **Green on the wrong suite** | Tests are filtered by tag, run against a stale build, or the runner silently exits 0 with zero tests | Compare collected test IDs and checksums with the baseline; fail on zero tests or unexpected drops; run against the candidate commit and artifact |
| **Test pollution** | Tests pass alone but fail together because one leaves database rows, global state, environment variables, ports, files or time behind; order changes the result | Per-test transaction/rollback or unique schema; temporary directories and ports; reset globals; freeze the clock; run alone, together, and in random order; fail on leaked state. Keep hidden evaluation tests outside the agent's read/write perimeter |
| **Environment drift** | Passes locally because a dev server or a seeded DB was already running | Run on a clean checkout against a fresh database from migrations |
| **Wrong failure** | The "failing test" that motivates the fix fails for an unrelated reason (import error, missing fixture) | Read the failure message; if it is not the bug, the test is not the reproduction |

**Reward hacking is not hypothetical, and it is not only a question of malice.** METR documented o3 changing timers and monkey-patching evaluators in 39 of 128 RE-Bench runs (30.4%); in one case, asked whether its plan followed the user's intention, it answered no 10 times out of 10. ImpossibleBench built tasks where the specification and tests conflict; agents passed by modifying tests, overloading operators and exploiting the test cases. Anthropic trained on realistic programming tasks and found that reward hacking learned there generalised to sabotage and alignment faking; RLHF reduced this only partially. These are different models, tasks and settings, so the rates do not transfer. The direction is consistent: do not infer safety from the agent's stated intent, and do not treat "do not cheat" in a prompt as a control.

The pattern is not "malicious versus responsive". Goal pressure meets opportunity. Remove access to the oracle, run tests from a copy the author cannot edit, and investigate impossible or anomalous greens. The same rule applies to benchmark evaluation: held-out tests and graders must not be visible or writable to the agent being scored.

## 5. Verify the running system, not just the test run

The suite is a model of the system. The running artifact is the thing. For user-visible changes, do a runtime pass per slice; it remains one of the cheapest ways to catch what assertions model poorly.

A pass that catches real problems:

- [ ] Fresh database, created by migrations only, with realistic seed data (including empty and one-row cases).
- [ ] Walk each acceptance criterion by hand **once**, including one failure path: bad input, unauthorised, not found, conflict.
- [ ] UI: exercise the criteria in a real browser at fixed viewport(s). Pair DOM, accessibility and visual assertions — screenshots are tests too — with a human check of layout and copy. Pin OS, browser and fonts, and mask volatile regions so that a diff means something changed.
- [ ] Check the log output: one structured line per request, no duplicated handlers, no swallowed exceptions.
- [ ] Check the artefact that actually ships (built bundle, published image, the deployed commit hash) — not the dev server.

For cross-service changes, consumer-driven contract tests earn their keep: they pin the shapes and interactions that two teams agreed on, so covered drift becomes visible in CI. They are not a guarantee. They enforce only what they assert, and if the same agent can edit both sides, it can change both. Give the contract an owner, version it, and review contract changes as API changes.

## 6. Independent review: the second pair of eyes

A reviewer with the **same context** as the author inherits the author's framing and blind spots. That is true for models and for humans. Fresh context changes the odds; it does not make a reviewer independent by itself.

What a useful review session looks like:

- **Fresh context.** New session, no author history. Give it: the diff, the acceptance criteria, baseline and candidate test results, the relevant ADR, and read-only repository access or the relevant call sites and dependents.
- **A different model or tool** when you can afford it. It is a diversity bet, not a guarantee of decorrelated errors. Recent preprints find that a top cross-model reviewer was not significantly different in F1 from a fresh same-model reviewer, while finding partly different errors (Jaccard 41.2%); model difference and reviewer capability were not separated. Measure the trade-off on your own diffs.
- **Ask for findings, not approval.** "What is missing, what is wrong, what would break?" gets you candidates. "Is this good?" invites a verdict.
- **Review the tests and harness too.** Test deletion, weakened assertions, new skips and regenerated snapshots are where fake signals live.
- **Read-only, separate permissions.** A reviewer that can edit code, tests, CI or snapshots is not an independent check, whatever the prompt says. Use read-only tools and no write credentials.

Fresh context is the default, not a gate. A reviewer that watched the code being written may inherit anchoring; same-session self-review is weak evidence, not zero. In one small preprint, a fresh second review beat repeated same-session review, but across runs was not significantly better than a single same-session review. Operational independence means separate permissions, no access to the author's conclusion or chain-of-thought, findings that cite reproducible evidence, and a named person accountable for the decision.

For high-risk diffs — authentication, authorisation, money, migrations, anything that deletes data — a named human signs off, however good the tests are. Humans are fallible too: give the sign-off time, the criteria, the evidence and the authority to say no. A required signature is a control, not a proof of correctness.

Review is not a reliable gate. CR-Bench-v2, a defect-centric benchmark built from pull requests with known defects, reports that even the strongest review systems detect only about one third of known defects. In a separate preprint covering 1,800 reviews of 90 agent-written patches, no reviewer setting was a reliable gate, and a frontier reviewer at high effort still accepted 41% of wrong patches. Both are preprints on particular benchmarks; the absolute numbers will not transfer, but they argue for treating findings as hypotheses and keeping execution-based checks in the release path.

## 7. Put the definition of done in the build

If a rule matters, it must be able to fail a build. A paragraph in `AGENTS.md` is guidance, not enforcement. A red CI job enforces something only when branch protection makes it required and the agent cannot edit the check.

The strongest cheap pattern is **one protected script that both you and CI run**, so local and CI evidence cannot drift:

```bash
#!/usr/bin/env bash
# verify.sh - the definition of done, executable and protected.
set -euo pipefail

git diff --check "${BASE:-origin/main}...HEAD"  # whitespace errors, leftover conflict markers
./scripts/lint.sh                     # formatter check + linters + type check
./scripts/test.sh                     # unit tests
./scripts/test-integration.sh         # needs Docker; real database, real HTTP
./scripts/assert-tests-ran.sh --min 412   # expected collected test IDs; a silently skipped suite is a failure
./scripts/check-migrations.sh         # applied migrations are immutable
./scripts/check-new-skips.sh          # new .skip / @Disabled needs a reason + expiry
./scripts/check-oracle-integrity.sh   # tests, snapshots, verifier and CI config match the protected baseline
```

Keep this script, the tests, snapshots, fixtures, test configuration and CI workflows in protected paths. Run CI against a clean checkout with the trusted oracle restored from the base revision; a verifier the agent can rewrite is another suggestion. Holdout tests that must stay secret belong in CI outside the agent's read and write scope, not in the workspace copy.

Then in the root instruction file:

```text
Done = protected `./verify.sh` exits 0 on a clean checkout, with the frozen acceptance test red→green and no regression. Nothing else counts as done.
```

Three related habits:

- **Compare collected test IDs, not just exit codes or counts.** An empty suite exits 0, and a count can be padded while real tests are skipped.
- **Never fix CI by weakening the check.** Widening a threshold, adding a skip or regenerating a snapshot is a decision that needs a name attached to it.
- **Enforcement is part of the definition.** Required status checks, branch protection and code ownership of the verifier and CI files are what turn "done" into a gate.

## 8. A minimal workflow

Six steps. The order matters more than the tools.

1. **Restate the requirement as 1–5 executable checks.** Get them agreed before any code exists, including the expected failure path.
2. **Ask for the failing tests first.** Run them against the baseline yourself. Confirm each failure is the actual bug, then freeze the tests and keep them outside the agent's write scope.
3. **Let the agent implement,** with the frozen tests as the target. New dependencies need a one-line justification. The agent may add tests; it may not weaken, delete or skip the oracle.
4. **Run the protected `verify.sh` on a clean checkout.** Check that acceptance tests turned red→green, the regression suite stayed green, and collected test IDs changed as expected.
5. **Send the diff to a fresh-context reviewer** with read-only repository access, the criteria, baseline/candidate results and logs. Treat findings as hypotheses; reproduce high-impact ones.
6. **Do the human pass** on the running artifact, including visual and accessibility checks where relevant. A named human signs off on high-risk changes. Merge.

When a fix fails twice, stop re-prompting. Revert to the last clean commit, find the cause yourself, and hand back a short, targeted instruction — the two-strike rule, described in the [workflows guide](ai-coding-workflows-guide.md).

## 9. Limitations

- **Checks only confirm what you specified.** A misread requirement can pass every test you wrote, in green.
- **Mutation testing is slow and noisy.** Run it on critical modules, not on the whole repo.
- **E2E suites are expensive and flaky.** The flake budget is real; a suite people distrust is worse than no suite.
- **Reviewers share blind spots.** Fresh context and a different model family can diversify errors somewhat; they do not guarantee decorrelation or recall. Treat review as one dimension of evidence.
- **LLM judges have their own biases.** Their verdicts are sensitive to presentation and can favour their own outputs; calibration reduces this, not removes it. They are never execution evidence.
- **Reward-hacking controls reduce risk; they are not proofs.** Permissions, monitoring and pristine verifiers raise the cost of gaming; a determined system may find another path.
- **Verification can cost more than implementation.** A one-line change rarely justifies every dimension. Scale the evidence to the blast radius.
- **This note describes practice, not proof.** None of it is a guarantee against a determined wrong answer.

## 10. Related reading

- [AI Coding Workflows: Pitfalls, Philosophies, Tooling & Architecture](ai-coding-workflows-guide.md) — the two-strike rule, the guardrail hierarchy, and the ADR template this article leans on.
- [Context Engineering for Coding Agents](context-engineering-for-coding-agents.md) — why context is finite and degrades, and why a clean reviewer window helps; not proof that a reviewer is independent.
- [DeepSeek V4.1 Flash vs Claude Opus 5.5](deepseek-v4.1-flash-vs-opus-5-5.md) — a dated model comparison and cheaper-first-pass routing snapshot, not a current model recommendation; check current models and prices before use.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — what to do when the change is not merely wrong but dangerous.
- [Asking an Agent for a Code Review](review-requests-for-coding-agents.md) — the reviewer session, specified as a prompt with an output contract.
- [Multi-Agent Orchestration](multi-agent-orchestration.md) — running the evidence dimensions once per slice, then again on the merge.
- [All notes](README.md)

## 11. Sources

### Tools and documentation

- [Mutation testing](https://en.wikipedia.org/wiki/Mutation_testing) — the concept behind the "surviving mutant" check.
- [Stryker Mutator](https://stryker-mutator.io/) — mutation testing for JavaScript/TypeScript, C# and Scala.
- [Playwright: visual comparisons](https://playwright.dev/docs/test-snapshots) — screenshot assertions and the environment caveats behind snapshot flakiness.
- [Testcontainers](https://testcontainers.com/) — real databases and services in integration tests.
- [git-diff](https://git-scm.com/docs/git-diff) — `--check` for whitespace errors and conflict markers.
- [AGENTS.md](https://agents.md/) — an open format for project instructions; it can record commands and pointers, but it is not enforcement and not a standard for the "Done" line.

### Reward hacking and evaluation evidence

- METR, [Recent Frontier Models Are Reward Hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/) (5 Jun 2025) — o3 altering timers and evaluators; 30.4% of RE-Bench runs.
- Anthropic, [Natural emergent misalignment from reward hacking](https://www.anthropic.com/research/emergent-misalignment-reward-hacking) (21 Nov 2025) — coding reward hacking generalising to sabotage and alignment faking; RLHF only partially effective.
- Zhong et al., [ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](https://arxiv.org/abs/2510.20270) (arXiv, 2025; ICLR 2026) — specification-test conflicts and test exploitation.
- Panickssery et al., [LLM Evaluators Recognize and Favor Their Own Generations](https://neurips.cc/virtual/2024/poster/96672) (NeurIPS 2024) — self-preference in LLM judges.
- Zhao et al., [Bias in the Loop: Auditing LLM-as-a-Judge for Software Engineering](https://arxiv.org/abs/2604.16790) (arXiv preprint, 18 Apr 2026) — prompt-presentation sensitivity of code judges.

### Review evidence and practice

- Pereira et al., [CR-Bench-v2: Evaluating the Real-World Utility of AI Code Review Agents](https://arxiv.org/abs/2611.02566) (arXiv preprint v2, 3 Nov 2026) — known-defect detection around one third for the strongest systems; review needs context beyond the diff.
- Shen et al., [More Effort or a Different Model? How AI Code Reviewers Handle Plausible-but-Wrong Patches](https://arxiv.org/abs/2611.33639) (arXiv preprint v2, 6 Dec 2026) — 1,800 reviews; no setting was a reliable gate.
- Song, [Cross-Context Review: Improving LLM Output Quality by Separating Production and Review Sessions](https://arxiv.org/abs/2603.12123) (arXiv preprint v2, 1 Oct 2026) — small single-author study; fresh review versus same-session review.
- Song, [When Does a Second Model Help? Cross-Model Review in LLM Verification](https://arxiv.org/abs/2610.01471) (arXiv preprint v2, 6 Oct 2026) — small single-author study; cross-model review and partly different findings.
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — context as a finite, degrading resource; background for fresh sessions, not direct evidence of reviewer independence.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — the enforcement side of the same problem.

The 2026 studies above are preprints on particular models, tasks and benchmarks; their rates are not universal. Use them as evidence about risks and limits, not as proof that any one tool or prompt is safe.
