# Multi-Agent Orchestration: Fan Out the Work, Not the Risk

Running five agents in parallel is easy. Making the five results merge into one coherent change is the actual engineering problem.

> **Default: one writer.** For most coding work, start with one accountable writer. Add agents only where they buy a measured improvement: read-only research, independent review or verification, or long-horizon work with genuinely independent, verifiable slices. Parallel writers must earn their place.
>
> **Last verified:** 20 Dec 2026
> **Status:** Stable guidance. Topology names are descriptive, not a product taxonomy. Some cited 2026 controlled results are arXiv preprints; vendor reports are labelled as such.

## Contents

1. [When parallelism actually pays](#1-when-parallelism-actually-pays)
2. [Three topologies](#2-three-topologies)
3. [Slicing: by verifiable unit, not by file](#3-slicing-by-verifiable-unit-not-by-file)
4. [The worker brief](#4-the-worker-brief)
5. [Fan-in is where the cost lives](#5-fan-in-is-where-the-cost-lives)
6. [Who verifies what](#6-who-verifies-what)
7. [Failure modes](#7-failure-modes)
8. [A workflow you can run](#8-a-workflow-you-can-run)
9. [When it must be serial](#9-when-it-must-be-serial)
10. [Limitations](#10-limitations)
11. [Related reading](#11-related-reading)
12. [Sources](#12-sources)

---

## 1. When parallelism actually pays

Every worker incurs setup and task cost: its own prompt, tool use, repository reading, reasoning, and generated actions. Prompt caching can reduce the billed input cost of a shared prefix, so the bill is not simply N times one setup. But workers also produce output, retry, and create integration and review work. **You are buying wall-clock time with tokens, and the exchange rate must be measured.**

The evidence since the first wave of multi-agent enthusiasm argues for a single writer as the default:

- **A widely cited positive result was research, not coding.** Anthropic's research system used a lead plus parallel research subagents. It reported large gains on an internal research evaluation, but also that agents used about 4× the tokens of chat and multi-agent runs about 15×. In its own analysis, token usage alone explained 80% of performance variance on a browsing benchmark. The same post warns that most coding tasks have fewer truly parallelizable parts than research and that agents are not yet good at real-time coordination and delegation.
- **A leading coding-agent vendor found the same boundary.** Cognition's June 2025 essay argued that parallel workers make conflicting implicit decisions. Its April 2026 follow-up still described parallel-writer swarms as fragile, while reporting that the multi-agent patterns actually working kept **writes single-threaded** and added agents for intelligence such as clean-context review. It also reported that its clean-context reviewer caught an average of two bugs per PR, about 58% severe — vendor-reported results, not an independent trial.
- **The direct coding comparison is sobering.** A controlled arXiv study (Li et al., 7 Oct 2026) enabled or disabled native dynamic concurrency across Codex, Claude Code, and Kimi Code: 354 tasks, 2,124 executions, 11.2 billion recorded tokens, and over $20,000 at standard API rates. Resolution effects ranged from **11.9 percentage points worse to 2.3 points better**, while mean token use was **1.41–3.31×** sequential. Bounded SWE-bench Verified tasks showed no gain: for example, Claude Code solved 59% with concurrency versus 83% sequentially, using 2.14M versus 1.02M tokens. Benefits concentrated in long-horizon, complementary work, alternative-solution exploration, and independent validation. This tests native dynamic concurrency, not every carefully hand-sliced workflow, but it directly undercuts a blanket "fan out coding tasks" default.
- **More agents are not a free capability upgrade.** A Nature Machine Intelligence 2026 study held prompts, tools, and compute budgets constant across 260 configurations, six benchmarks, five architectures, and three model families. Single-agent baseline performance was the strongest predictor of whether coordination helped; the authors identify a capability-saturation threshold beyond which extra agents are unlikely to improve results. That is cross-domain evidence, not a coding-specific law, but it is another reason to test the stronger single-agent baseline first.

Parallelism is worth testing when four conditions hold:

1. **Write ownership is genuinely separable.** There is no simultaneously mutable shared file, type, schema, generated artifact, or environment, although all slices may read one frozen contract.
2. **Verification is cheap and local.** Each slice can prove its acceptance criteria without waiting for the others.
3. **The contract is frozen first.** The interface every slice must satisfy is decided and owned by the integrator before anyone writes.
4. **The expected wall-clock or quality gain exceeds the token, coordination, review, and integration cost.** For bounded tasks, start from a single-agent baseline; for a new workflow, measure rather than assume.

| Task shape | Fan out? | Why |
|---|---|---|
| Ten endpoints following one existing pattern | **Conditional** | Only if each endpoint owns disjoint implementation and test files; any shared router, registry, schema, or client contract must be frozen and owned outside the slices |
| A mechanical rename or import rewrite across 40 files | **No as parallel writers** | Prefer one deterministic codemod and a reviewable patch. Typecheck/tests matter; compile plus grep is not sufficient |
| Five similar bug reports in different modules | **Conditional** | Only after checking for shared fixtures, types, and infrastructure; reproduce each bug before fixing in parallel |
| One feature that needs a design decision first | **No, plan first** | Parallel read-only exploration of options may help, but one owner decides the contract before implementation |
| A cross-cutting refactor of a shared type | **No** | Slices touch the same declarations and call sites; use a single refactor or deterministic tooling |
| Hunting a flaky test | **Usually no for fixes** | Parallel read-only reproduction or log analysis in isolated environments can help; concurrent guesses against shared state add noise |
| "Build the whole app" | **No as the first move** | First decide architecture, contracts, and vertical slices; only then consider genuinely independent modules |

> **The test before you fan out:** can you write the interface, the test command and the acceptance criteria for slice *i* without knowing what slices *j* and *k* will do? If not, you are not ready to parallelise — you are ready to plan.

## 2. Three topologies

| Topology | Shape | Coordination cost | Best for | Signature risk |
|---|---|---|---|---|
| **Fan-out / fan-in** | N workers, one integrator | Low per worker, high at merge and verification | Independent slices of one contract | Duplicate implementations, contract drift, integration failures |
| **Pipeline** | Each item flows through stages; no barrier between items | Low to medium; needs per-item gates and isolated workspaces | Repetitive, deterministic staging — analyse, transform, verify — per file or module | Slowest stage throttles throughput; bad output can flow downstream without a gate |
| **Hierarchical** | Lead + specialists (research, implement, review) | Medium | Ambiguous problems needing exploration | The lead's summary loses the specialist's nuance; the lead cannot steer work already in flight |

**Fan-out/fan-in** is what most people mean by "multi-agent". Its economics depend on fan-in cost and the token multiplier, which in turn depend on how clean the slices were. The controlled coding study above found that bounded tasks often saw little or negative improvement, so topology choice should follow the task, not the other way round.

**Pipeline** is underrated for repetitive, staged work. With no barrier between items, one item finishing early does not wait for the slowest item. That does not make the pipeline infinitely fast: the slowest **stage** limits steady-state throughput, and one slow item raises tail latency. A pipeline also needs a verification gate per item and isolated workspaces, otherwise an early item's unverified output becomes the next stage's input.

**Hierarchical** can be useful when the problem is *finding* the work rather than doing it. A research subagent that reads forty files and returns a ten-line map with citations may be more useful than several implementers guessing where to start. Keep the lead's plan explicit and external, or summarisation loses the detail that made the exploration worthwhile. Anthropic's research system also noted that synchronous leads wait on batches and cannot steer subagents in real time; it identified that as a bottleneck.

## 3. Slicing: by verifiable unit, not by file

The instinct is to slice by directory, because that is how the repository is laid out. It is often the wrong cut, because directories are not independent — the shared type, the parent component and the migration may all be in someone else's folder.

Slice by **what can be verified on its own**:

- ✅ "`POST /orders` accepts a cursor and returns 400 for `limit=101`" — one endpoint, one acceptance claim.
- ✅ "Every `*.sql` migration gets the standard header" — mechanical and checkable by a deterministic tool.
- ❌ "The types" and "the code that uses the types" — the second slice is blocked on the first; this is serial work with extra steps.
- ❌ "Half the refactor" — no slice can pass the suite, so no slice can be verified.

Three rules make slicing safer:

**Freeze the contract first — as read-only shared input.** Types, API shape, database schema, error format, and naming are part of the contract. Publish it in every brief and give it one owner, the integrator. Workers may read it but must not silently revise it. Merge pain can be semantic as well as textual: independently plausible decisions disagree about the interface. That is a risk to manage, not an empirical claim that such disagreements are "most" merge pain.

**One owner per file and per generated artifact.** Give each worker an explicit allowed-write list and a forbidden list. In separate branches, two edits to the same file can surface as a textual merge conflict; non-overlapping hunks can also auto-merge into code that is semantically incompatible. Only a shared checkout with no version-control coordination gives literal last-writer-wins. File ownership prevents both conflict types, but it does not replace contract tests and integrated review. Lockfiles, schemas, route registries, and generated code need owners too.

**One worktree per worker — for version control, not security.** `git worktree add` per slice gives each worker its own checkout and branch, and a clean way to discard a slice. Linked worktrees still share the repository's object database and refs and, by default, its config; only files such as `HEAD`, index, and the working tree are per-worktree. Git's manual still calls multiple checkout experimental, notes incomplete submodule support, and advises against multiple checkouts of a superproject.

A worktree isolates **file edits**, not test runs, credentials, ports, caches, or databases. Commands can still reach the main checkout through `cp`, shell redirects, or git calls hidden inside a script. Current Claude Code docs likewise describe worktrees as isolating file edits, and even their Bash sandbox is explicitly not a security boundary. For untrusted workers, use a container or VM, least-privilege credentials, and per-worker services: a database or schema, Redis namespace, ports, temporary/cache directories, and test data. Claude Code now offers `--worktree` and `isolation: worktree`; these add guardrails but do not turn a worktree into a security or runtime boundary.

**Use deterministic tooling for large mechanical edits.** A repo-wide rename, import rewrite, or formatting pass is usually one atomic codemod, not 40 independent negotiations. Compile plus grep can miss dynamic references, reflection, templates, and runtime strings; include typecheck/tests and review the generated diff. If the rewrite truly must be partitioned, freeze the complete old-to-new mapping, partition by disjoint write ownership, define how intermediate states build, and merge in dependency order. Otherwise treat it as a cross-cutting refactor and keep it serial.

## 4. The worker brief

A default non-fork worker starts with fresh conversation context, but not a blank slate. It can also receive its own agent system prompt, the task message, the harness's applicable instruction files and rules, a git-status snapshot, preloaded skills, and sometimes a sibling roster. A fork inherits the parent conversation instead. Check what your harness actually injects. The brief is therefore a high-leverage artifact, not the worker's only input, and identical convention sections across workers are the main defence against divergent styles.

```markdown
# Slice: keyset pagination for GET /orders

Base commit: <SHA>
Worktree: ../wt/01-pagination
Brief / rules version: <commit or date>

## Contract (frozen, read-only — owned by integrator)
- Query params: `limit` (1..100), `after` (opaque base64 of `created_at,id`)
- Response: `{ items: Order[], nextCursor: string | null }`
- Errors: 400 for limit outside 1..100, 400 for a malformed cursor

## Allowed writes
- src/orders/endpoints.ts
- src/orders/queries.ts
- tests/orders/pagination.dev.test.ts
Read-only frozen acceptance suite: tests/orders/pagination.acceptance.test.ts
Forbidden: db/migrations/**, src/domain/**, package.json, lockfiles

## Read-only references
- docs/adr/0002-data-access.md
- src/orders/order.ts (existing Order type)

## Definition of done
`./verify.sh --slice orders-pagination` exits 0 against the frozen acceptance suite:
- Pagination_FirstPage_Returns100
- Pagination_NextPage_NoOverlap
- Pagination_LimitOver100_Returns400
- Pagination_MalformedCursor_Returns400
- Pagination_LimitBelow1_Returns400

You may add development tests. Do not edit the acceptance suite.

## Do not
- Add dependencies. Rename public functions. Touch other slices' files.
- Edit an applied migration.

## Report back
- Files changed, grouped by owned path.
- Commands/tests run and their exit codes.
- Each criterion: met, not met, or unverified, with evidence.
- Gaps, failed attempts, and assumptions that still need confirmation.
```

The "Report back" section matters more than it looks: it is what the integrator reads instead of the worker's full transcript. Ask for the short structured version, not a summary of its reasoning, and have the integrator independently rerun the acceptance suite rather than trusting the worker's test report.

## 5. Fan-in is where the cost lives

Fan-out creates the illusion of parallel progress; fan-in is where schedules slip and cost concentrates. Treat it as the hard part and budget for it.

- **Keep integration single-threaded and accountable.** Do not hand five diffs to an unreviewed model with write access and no rubric. An integrator — normally a human or the accountable lead session — should apply or approve changes. If automation assists, constrain it to mechanical steps and approved paths, with tests, a diff review, and a rollback path. A model can assist without owning the merge decision.
- **Watch for duplicate abstractions.** This is a common fan-out failure: five workers each needing a date formatter and writing one in a different style. Name shared utilities in the contract where known; assign a shared-code owner or reserve that utility for integration. Dedupe after merge, then re-verify.
- **Assign shared code an owner.** Either give it its own slice or reserve it for the integration pass; never leave a shared utility as an implicit free-for-all.
- **Re-run everything after merge.** Green slices do not imply a green integration; that is the difference between `A` and `A ∧ B`. Re-run the frozen slice acceptance checks and the full suite on the merged result.
- **Keep reports, not transcripts, for routine integration.** Full transcripts can contain crucial evidence, but they are expensive to reread and can crowd out review attention. Five short transcripts might fit a large window; that does not make rereading them cheap. Use structured reports and open the transcript only to investigate a specific discrepancy.

> **Dedupe pass, then re-verify, then review.** Reviewing before dedupe often spends effort on code that is about to change. Review the small, high-risk parts before they are buried if waiting would make a defect much more expensive to find.

## 6. Who verifies what

Layered verification helps because each layer is blind to something the others see:

| Layer | Who runs it, on what | Catches | Blind to |
|---|---|---|---|
| Worker development tests | The worker, in its worktree while developing | Local regressions and cases the worker thought to test | Independent acceptance; other slices; cases the worker did not imagine |
| Frozen slice acceptance | Integrator-owned tests/commands, run by the integrator or a fresh verifier in a clean environment after handoff | Whether the slice satisfies the contract and acceptance criteria | Other slices; requirements the acceptance tests themselves encode wrongly |
| Fresh slice review (optional, risk-based) | Reviewer with clean context, the diff and contract, read-only access | Slice-internal correctness, security, missing evidence | Cross-slice conflicts; intent not represented in the contract |
| Integration suite | After merge, on the combined result | Combined-system behaviour and regressions | Intent conformance |
| Integrated review | Reviewer(s) on the merged diff, contract, and test evidence | Duplication, contract drift, missing pieces, risky semantic merges | History and problems not visible in the diff or in unexercised paths |
| Human pass | Running the artifact against agreed acceptance checks | Judgement, usability, residual product risk | Anything not exercised; it is not proof of "everything above" |

**Treat worker-run tests as feedback, not independent acceptance.** A worker that grades its own slice has produced a claim, not sufficient evidence. The fix is structural: freeze the acceptance suite and expected commands with the contract, make it read-only to workers, then have the integrator or a fresh verifier run it in a clean environment. Worker-added tests remain useful for development; they do not count as independent verification. See [verification-first AI coding](verification-first-ai-coding.md) for the evidence dimensions.

**Review the integration, with slice review as a risk-based supplement.** The integrated result must be reviewed regardless. For small, low-risk slices, spending the review budget at integration is usually more efficient than commissioning a fresh reviewer for every slice. For large or high-risk slices, a clean-context slice review can be valuable: Cognition reports that giving its reviewer a clean context rather than the coder's context is a key reason it works. Its data are vendor-reported, not a general guarantee, and reviewers given the contract can still spot cross-slice issues. The trade-off is cost and duplicated findings, not a claim that five reviewers have "none of the cross-slice insight".

**A human pass is judgement, not omniscience.** Human review of the running artifact can catch product or usability problems that tests miss, but it does not automatically see every defect the automated layers missed. Record what was actually exercised.

## 7. Failure modes

This is a working checklist, not an exhaustive taxonomy:

| Failure | Symptom | Mitigation |
|---|---|---|
| **Duplicate abstraction** | Several helpers doing the same thing | Freeze known utilities in the contract; assign a shared-code owner; dedupe and re-verify |
| **Contract drift** | Slices disagree on error shape or cursor format | Publish one read-only contract; acceptance/integration tests on the contract; explicit change control |
| **Concurrent writes** | Agents edit the same file, schema, registry, lockfile, or generated artifact; partial commits appear | One owner per path/artifact; isolated worktrees; integrated diff review; do not rely on the same checkout |
| **Shared environment contamination** | Tests interfere through shared database rows, Redis keys, ports, temp/cache dirs, environment variables, or credentials | Per-worker database/schema, namespaces, ports, temp and cache dirs; read-only shared services where possible; teardown and fresh-environment verification |
| **Silent partial completion** | A worker "finishes" having met some criteria; tests exist but are weak or never ran | Frozen per-criterion acceptance; report gaps explicitly; integrator reruns commands and inspects evidence |
| **Handoff / global context loss** | A worker or retry misses an earlier decision; the lead's summary drops nuance; progress is repeated or lost | Dated notes with commit, decisions, done/next, failed attempts, and artifact paths; explicit lead plan; fresh-context reviewers get the contract; never assume agents share state |
| **Batch-wait starvation / timeout mismatch** | The lead waits for a whole batch past the useful deadline; some agents time out after writing partial code; no time remains for integration and tests | Incremental joins where supported; per-worker timeout shorter than the global deadline; cancel/report as missing; reserve time for integration and verification; inspect worktrees for unreported changes |
| **Runaway retries** | A worker loops on a failing test or keeps restating the same plan | Configurable per-slice turn/time/token caps; stop and report the blocker; a two-strike rule is an example policy, not an observed threshold |
| **Token multiplier shock** | Spend or usage limits arrive before useful output | Measure per-worker and per-accepted-change cost; fewer and clearer slices; cheaper models only where evals support it; token/time budgets and telemetry |
| **Confident merge** | Integration looks clean because nobody ran the suite | CI on the merged branch; rerun frozen acceptance and full suite; no "looks mergeable" exception |
| **Convention entropy** | Different styles, test names, logging calls, and error handling | Shared conventions/rubric in every brief; repository linters and formatters enforce the rest |
| **Scope creep** | A worker "helpfully" refactors an unrelated module | Explicit allowed-write and forbidden lists; diff review; revert out-of-scope changes before integration |
| **False-consensus review** | Reviewer agents agree with each other or the author without enough evidence | Require reproducible evidence and citations; explicit structured disagreement; fresh-context reviewer; never treat agreement as verification |

The research does not support reducing these to one root cause. MAST (NeurIPS 2025) analysed more than 1,600 annotated traces across seven multi-agent frameworks and derived 14 failure modes in three categories: system design, inter-agent misalignment, and task verification. A coding-specific arXiv preprint (7 Oct 2026) annotated 650 concurrent trajectories and counted 804 failure-pattern instances: shared state and merge **33.2%**, execution governance **29.0%**, task orchestration **28.5%**, and global context management **9.3%**; concurrent writes alone accounted for 26.5% of all instances. Those percentages describe that sample, not a universal law, but they show why "the boundary only existed in your head" is an incomplete explanation. Vendor experience adds escalation failures too: a weaker primary may not know when to ask a stronger model, managers can over-prescribe without codebase context, and agents may assume they share state when they do not.

## 8. A workflow you can run

Six steps, with the artifacts that make it repeatable:

1. **Decide whether this task earns fan-out, then define the contract and slices.** Check the conditions in §1; where uncertain, use a single-agent baseline first. Write `slices/NN-name/brief.md` for each slice. If you cannot write the done-criteria and the independent acceptance command, the slice is not ready.
2. **Create one worktree per slice from the same recorded base commit, plus isolated runtime state.** For example, `git worktree add ../wt/01-pagination -b slice/01-pagination <base-sha>`. Do not reuse one database schema or port set across concurrently running tests. Commit the briefs and instruction files, or copy them explicitly; do not assume untracked local rules appear in a fresh worktree.
3. **Dispatch workers with identical conventions and frozen rubric.** Use the same conventions block, acceptance policy, and report template in every brief. Only the slice-specific contract details and allowed-write list differ. Verify which instruction files each worker actually loaded.
4. **Collect `report.md` per slice.** Files changed, commands/tests and exit codes, criteria met/unmet/unverified, gaps, failed attempts, unverified assumptions. Not full transcripts.
5. **Integrate serially in dependency order.** After each merge, run the relevant frozen acceptance checks in a clean environment; inspect diffs for semantic conflicts and out-of-scope edits. After all merges, dedupe shared code, then run the full suite again. Worker-run tests are not a substitute for this step.
6. **One integrated review, then the human pass.** Review the merged diff and the execution evidence; a fresh slice review can be added earlier for high-risk slices. Record residual risks and what the human actually exercised. Then open or finalise the PR.

```text
slices/
├── 01-pagination/
│   ├── brief.md        # base SHA, contract, allowed writes, done criteria, frozen acceptance pointer
│   └── report.md       # changes, commands/exit codes, evidence, gaps, failed attempts, assumptions
├── 02-cursor-encoding/
│   ├── brief.md
│   └── report.md
└── integration-checklist.md   # merge order, environment isolation, dedupe notes, suite runs, residual risks
```

The `integration-checklist.md` is the artifact that makes the second run safer than the first. What went wrong at merge time should feed back into the next set of briefs and acceptance checks.

## 9. When it must be serial

| Work | Why usually serial |
|---|---|
| Schema migrations | Ordering is part of the semantics; parallel migrations against one history can produce a broken sequence. Independent migrations still need reserved versions and one coordinator. |
| Cross-cutting refactors | Slices touch the same declarations and call sites; use one refactor or deterministic tooling |
| Anything touching auth, money or deletion | Blast radius; one author, one reviewer, one human with explicit authority |
| Urgent production fixes | Coordination overhead may exceed the work, and shared runtime state is changing |
| Unclear requirements | Parallel implementation tends to multiply ambiguity; parallel read-only exploration can still inform one decision-maker |
| Skill-shaped work (one hard algorithm) | Splitting rarely divides the difficulty; alternative exploration or independent validation can be parallel if bounded |

A useful heuristic: **if two workers would need to negotiate repeatedly, they should probably be one worker.** Splitting is for work that genuinely needs little back-and-forth. One-way handoff through a frozen contract is different from ongoing coordination.

## 10. Limitations

- **Cost is real and not simply N times setup.** Workers spend tokens on their own reasoning and tool calls, retry, and generate integration/review work. Observed multipliers were about 15× chat for Anthropic's research multi-agent system and 1.41–3.31× sequential for one 2026 coding-concurrency study. Prompt caching can reduce billed input tokens but does not remove the need for budgets or accounting.
- **Wall-clock gains are smaller than the agent count implies.** Fan-in is serial, and the slowest dependency can gate the merge.
- **Slice independence is an aspiration.** Shared code and implicit assumptions leak in; write ownership and dedupe remain necessary.
- **Large integrations can receive shallow review.** A 2,000-line diff is a heuristic warning sign, not a measured universal cliff; calibrate review depth against risk and your own defect detection.
- **Topologies are not a substitute for a spec.** Five workers with a bad contract can produce five coherent pieces of the wrong thing.
- **More capable models can change the balance.** The Nature MI study identifies a capability-saturation threshold; single-year results are not a permanent verdict. Re-run a single-agent baseline with current models before adopting a heavy topology.
- **Evidence in this area is young.** Several 2026 results are arXiv preprints or vendor-reported and were measured on particular models and harnesses. The conclusion for now is still: one writer by default, parallel intelligence where it has demonstrated value, and measured benefits rather than agent-count optimism.

## 11. Related reading

- [Context Engineering for Coding Agents](context-engineering-for-coding-agents.md) — why subagents are a context firewall, what each worker's cold start costs, and why isolation is not a total token saving.
- [Verification-First AI Coding](verification-first-ai-coding.md) — the evidence dimensions applied per slice, and the definition of done in the brief.
- [Asking an Agent for a Code Review](review-requests-for-coding-agents.md) — the rubric an integrated review should use.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — sandboxes, credentials, and the blast radius of parallel sessions; worktrees alone are not a security boundary.
- [AI Coding Workflows: Pitfalls, Philosophies, Tooling & Architecture](ai-coding-workflows-guide.md) — thin vertical slices, the two-strike rule as a configurable policy, and where ADRs fit.
- [DeepSeek V4.1 Flash vs Claude Opus 5.5](deepseek-v4.1-flash-vs-opus-5-5.md) — model-capability and cost trade-offs relevant to choosing worker models; cheap models still need task-specific evaluation.
- [All notes](README.md)

## 12. Sources

- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) — lead + specialists, 4×/15× token multipliers, synchronous bottlenecks, and the explicit warning that most coding tasks are less parallelizable than research.
- Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — workflows versus agents, and starting with the simplest structure that works.
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — subagent isolation, condensed returns, and why context is a finite resource.
- Cognition, [Don’t Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents) (12 Jun 2025) — shared context and the implicit decisions carried by actions.
- Cognition, [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) (22 Apr 2026) — vendor report on single-threaded writes, clean-context review, and coordination/escalation failures.
- Li et al., [When Sub-Agents Work in Parallel: The Promises and Pitfalls of Dynamic Concurrency in Long-Horizon Coding Tasks](https://arxiv.org/abs/2610.10263) (arXiv:2610.10263, 7 Oct 2026; preprint).
- Kim et al., [Capable language models can outgrow the benefits of collaboration](https://www.nature.com/articles/s42256-026-01268-y), *Nature Machine Intelligence* 8, 1157–1172 (2026). Abstract also available from the [MIT Media Lab](https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/).
- Cemri et al., [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) (arXiv:2503.13657v3; NeurIPS 2025) — MAST, 14 failure modes in three categories.
- Mediratta et al., [Decentralized Multi-Agent Coordination and Communication in Shared Codebases](https://arxiv.org/abs/2611.00314) (arXiv:2611.00314, 30 Oct 2026; preprint) — ParallACT; oracle versus parallel agents on complementary and contradictory tasks.
- Qiu and Gill, [Adversarial Review: Structured Disagreement for Grounded Agentic Code Review](https://arxiv.org/abs/2608.18167) (arXiv:2608.18167, 16 Aug 2026; preprint; accepted to an ICML 2026 workshop).
- [git-worktree](https://git-scm.com/docs/git-worktree) — shared refs/config, per-worktree files, and experimental/submodule caveats.
- [AGENTS.md](https://agents.md/) — open convention and closest-file precedence in its FAQ; precedence is harness-specific in practice.
- Claude Code docs: [Commands](https://code.claude.com/docs/en/commands) · [Memory and instruction files](https://code.claude.com/docs/en/memory) · [Create custom subagents](https://code.claude.com/docs/en/sub-agents) · [Run parallel sessions with worktrees](https://code.claude.com/docs/en/worktrees) · [Bash sandboxing overview](https://code.claude.com/docs/en/sandboxing)
