# The Obligation Turn: AI Coding After Code Gets Cheap

The next scarce resource is not generated code. It is **warranted confidence that a growing set of promises is still true**.

> **Last reviewed:** 20 Dec 2026
> **Status:** Position note. This is my synthesis and a set of proposals, not a systematic review. Evidence is labelled inline: preprints, vendor reports and my own judgement are not the same thing.

The first question of AI coding was: *can the agent write this?*

That question is losing its power. Code is becoming abundant; the consequences of code are not. A feature now arrives in minutes and can break a billing rule, an accessibility promise or an incident-response procedure that nobody remembered to mention. The constraint is moving from **producing code** to **keeping obligations**.

I call this the obligation turn. Its unit of work is no longer a task or a pull request. It is a promise that has to survive many tasks and many agents.

**Generation is a task. Ownership is a graph of promises that must stay true across tasks.**

## Contents

1. [Why now: three signals](#1-why-now-three-signals)
2. [From task success to retained obligations](#2-from-task-success-to-retained-obligations)
3. [The obligation ledger](#3-the-obligation-ledger)
4. [Measure what survives](#4-measure-what-survives)
5. [Autonomy is a risk budget, not a model setting](#5-autonomy-is-a-risk-budget-not-a-model-setting)
6. [Retire scaffolding, keep boundaries](#6-retire-scaffolding-keep-boundaries)
7. [The uncomfortable implication: review is not reading](#7-the-uncomfortable-implication-review-is-not-reading)
8. [Five claims worth repeating](#8-five-claims-worth-repeating)
9. [Limitations and what would change my mind](#9-limitations-and-what-would-change-my-mind)
10. [Related reading](#10-related-reading)
11. [Sources](#11-sources)

---

## 1. Why now: three signals

Three observations from late 2026 moved this from a vague worry to the frame I now use.

**A task benchmark throws the patch away. A project keeps it.** The 14 December preprint [*From Tasks to Projects: Long-Horizon Software Engineering Agents*](https://arxiv.org/abs/2612.21569) compares agents working from someone else's repository with agents working on software they produced earlier. In controlled comparisons, agents succeeded markedly less often when they had to build on their own earlier work, and retaining the earlier conversation did not close the gap. Real projects accumulate: today's change constrains tomorrow's work. The authors propose measuring **retained functionality** and **conformance to active requirements** over a record of obligations.

That is the shift in one sentence: we have been measuring whether the agent can finish, when the harder question is whether the software can continue.

**A passing test leaves two gaps, not zero.** The preprint [*Reality Is the Final Verifier*](https://arxiv.org/abs/2609.12039) separates the **requirement gap** (requirements only approximate stakeholder intent) from the **model gap** (the test environment only approximates deployment). Reward hacking exploits what either gap omits. More tests can narrow the model gap while leaving the requirement gap untouched: an oracle copied from the implementation cannot tell you that the implementation is solving the wrong problem. The authors argue for an assurance-revision loop in which deployment evidence changes the requirements, the model or the evaluator. Tests remain useful proxies; reality has the final vote.

**Review capacity does not scale like generation capacity.** On 8 December the Claude Code team [reported](https://claude.dev/blog/our-prs-doubled-every-45-days/) that its pull requests were doubling roughly every 45 days. From June to October it landed more than seven times as many changes while its revert rate fell by about two thirds. By early November, 96% of changes in the relevant repositories landed with one human or fewer and about a third landed with no human review, where policy allowed. The enabler was not “better eyes on every diff”. It was an outcome-calibrated approval system: incidents, reverts, fix-forwards and failed canary promotions became the data set for deciding which changes needed which scrutiny.

That is a vendor self-report from one unusually instrumented organisation, not a general law. It is still the clearest public existence proof of the direction: **when output grows faster than review, the answer is not to read harder. It is to change what gets measured and who — or what — has to approve which class of change.**

## 2. From task success to retained obligations

The task mindset asks:

> What test proves that this ticket is done?

The obligation mindset asks:

> Which promises does this change touch, and what is the evidence that they still hold afterwards?

An **obligation** is a promise the system must keep until its owner deliberately changes it. It can be:

- a user-visible behaviour: “an invoice total can never be negative”;
- an invariant: “domain objects never perform I/O”;
- a constraint or non-goal: “this endpoint never returns another customer's records”;
- an operational promise: “a failed export can be retried without duplicating rows”;
- an accepted decision: “cursor pagination is opaque and forward-only”.

Acceptance tests are written for change. Obligations are written for persistence. They are different questions, and the second is the one that gets lost when every session starts fresh with a ticket and a clean context.

This also explains a failure that “the agent wrote passing tests” cannot explain. An agent can satisfy every acceptance criterion for today's task while quietly invalidating a promise that no current ticket mentions. The test suite is green because the promise had no test, or because the test was changed. The project is less trustworthy than it was yesterday.

## 3. The obligation ledger

`NOTES.md` helps one agent finish one task. An **obligation ledger** helps a project survive a series of agents.

It is a versioned, owner-approved record of the promises currently in force. The paper above proposes a formal record of obligations for evaluation. The format below is my lightweight, practical version.

```markdown
# OBL-004 — Invoice total cannot become negative
Owner: Payments
Status: active (since v1.4)
Promise: For every issued invoice, payable = sum(lines) - discounts, and payable >= 0.
Affects: src/billing/invoice*, pricing rules, invoice PDF and UI
Evidence:
  - tests/billing/invoice_total_test.py (property: total equals sum of lines minus discounts)
  - staging monitor: invoice_negative_total
Last verified: 9f3c2a1 · 18 Dec 2026
Changing this promise needs: Payments owner + Finance sign-off
```

Five rules keep it from turning into another stale wiki:

1. **One observable promise per entry.** “Handle payments correctly” is a topic, not an obligation. “Refunding a partially paid invoice never refunds more than was captured” is an obligation.
2. **Name an owner and a change policy.** The agent can draft text; it cannot decide that an active promise is now retired. Retiring or replacing one is an explicit decision with a reason.
3. **Give every active promise evidence.** An executable check, a monitor, or a named human decision procedure. “We all know this” is not evidence.
4. **Map it to the change surface.** File patterns, interfaces, schema objects or runtime events that tell an agent when an obligation is in scope. This is what makes retrieval possible.
5. **Record the last verification, not just the creation date.** Commit, date, command or monitor. Verification expires when the code or environment changes.

Then use it at three points in every slice:

- **Before editing:** list the active obligations whose change surface overlaps the task. Those are the “must survive” constraints alongside the new acceptance criteria.
- **While implementing:** tests for the new promise do not replace checks for the old ones. Keep regression checks for preserved behaviour; write a new acceptance check only for intentionally changed behaviour.
- **Before reporting done:** report each affected obligation as **preserved with evidence**, **superseded with the approving decision**, or **broken — blocker**. “Tests pass” without that third list is incomplete.

An obligation ledger is not an ADR: an ADR records why a decision was made at a point in time; the ledger says which promises are binding now and how we know. It is not a spec: a spec describes planned work; the ledger preserves accepted reality. And it is not a test list: tests are evidence; the ledger states what they mean, where they apply, and who may change them.

## 4. Measure what survives

AI coding metrics usually answer a task question: pass rate, tokens per task, time to first green test. Add lagging measures for ownership:

| Metric | Question it answers | How it can mislead |
|---|---|---|
| **Obligation retention** — affected active obligations with fresh passing evidence after the change | Did we keep what was already true? | A shrinking or rewritten ledger can look perfect |
| **Escaped failure cost** — user-impacting incidents, reverts and fix-forwards per 100 or 1,000 merged changes | What got through the whole system? | Noisy, delayed, and requires real incident attribution |
| **Human attention per accepted change** — review minutes, approval latency, rework rounds, repeat reviews | What did confidence cost a person? | Can be “improved” by lowering standards |
| **Recovery cost** — time to detect, revert or restore, and the data lost on the way | How expensive was being wrong? | Not every failure is equally recoverable |
| **Cost per retained change** — model + CI + review + rework + expected incident cost, divided by merged changes that still satisfy their obligations after a fixed observation window | What did one trustworthy change cost in total? | Any composite metric can be gamed; keep its inputs visible |

I would rather report the first four separately than collapse them into one number. If a single denominator is needed, “cost per retained change” is closer to the truth than “cost per token” or “cost per PR opened”.

The Anthropic report is useful here because its review team's evaluation set came from **outcomes** — incidents, public issues, reverts, fix-forwards and canary failures — not from whether reviewers liked the comments. Review comments are subjective, inconsistent and not exhaustive. A revert or an incident gives you a label.

That extends the verification article's evidence dimensions past merge: **production behaviour is evidence too.** It arrives late and noisily, so it must be paired with leading checks, but no pre-merge suite gets the last word.

## 5. Autonomy is a risk budget, not a model setting

The useful question is not “should an AI be allowed to merge?”

It is: **for which class of change do we have enough evidence, and a cheap enough recovery path, to grant which level of autonomy — and when is that grant revoked?**

That makes autonomy a policy over change classes:

| Class | Examples | Sensible default |
|---|---|---|
| Irreversible or high-blast-radius | Auth, money movement, credential changes, destructive migrations, production infrastructure | Named human ownership; independent approval; separation of duties |
| Reversible, observable, well-covered | Tests, docs, isolated UI, internal tools with easy rollback | Start with one human or strong automated review; expand toward zero-touch only on outcome evidence |
| Ambiguous or novel | New product rule, changed invariant, conflicting requirements | Human decides intent before code; agents can draft options |

Autonomy here is not trust in a model's personality. It is a measured risk budget that expands in the shallow end and stays narrow at the cliff. It also has to be **revocable**: if reverts, escaped defects or canary failures drift, the policy tightens. And it must be **stateful across a PR's life**: a scope-changing commit after approval is a new decision, not a continuation of the old one. The Anthropic team reports re-approving only when scope or risk changes enough to require it; that is a sensible rule, not a reason to forget that code changed.

One caution about “human in the loop”: a human click is evidence of approval, not necessarily of attention. In a vendor-run study with 1,053 paid testers, only about 14% caught a dangerous command deliberately substituted mid-session; the vendor reports that its auto-mode classifier blocked 89% of those same commands ([Claude Code team, 16 Dec](https://claude.dev/blog/rethinking-claude-code-best-practices/)). The setup was planted and artificial. It does not show that classifiers are generally safer than people. It does show that a rubber-stamp approval channel is not the deterministic control teams imagine it to be.

## 6. Retire scaffolding, keep boundaries

Advice to “add a guardrail for every repeated mistake” was good for weaker models. It is incomplete now. Some controls compensate for a capability the model used to lack; as the model improves, those controls become cost or even active interference.

The Claude Code team's 8 December playbook [*Unhobbling agent harnesses*](https://claude.dev/blog/unhobbling-agent-harnesses/) reports this from the other direction. On a toy support-desk benchmark with Opus 5.5, a ritual telling it to look up an order again after every refund or escalation raised cost about 23% with no accuracy gain; a reviewer checking every tool call raised cost about 89% with no gain; mandatory delegation to a specialist raised cost about 55%. These are vendor-run, non-coding results on deliberately planted anti-patterns. They are not an independent law. They are enough to reject “more structure is always safer”.

I now separate three things that were bundled under “guardrails”:

| Kind | Purpose | What to do over time |
|---|---|---|
| **Boundary control** — deny secrets, sandbox filesystem and egress, protect tests/CI, require approval for irreversible change | Bounds harm from mistakes, compromise or prompt injection; does not depend on the model having good intentions | **Keep; retest the implementation.** A better model does not make a malicious repository or a stolen credential safe |
| **Capability scaffold** — scripted reasoning, forced delegation, per-step reviewer, “be extra careful on every ticket”, old rules added for an old failure | Compensates for a capability gap or lowers variance | **Make it prove net value.** Retire on model, effort or harness upgrades unless an eval still shows a gain |
| **Context fact** — how to run the tests, a non-obvious naming exception, why an invariant matters | Information the model cannot infer from the repository | Keep short, specific, and truthful; delete when obsolete |

**Guardrail debt** is the cost of controls kept after their reason has expired. It is easy to miss because it shows up as extra tokens, latency and attention rather than a failing test. I use the phrase editorially; it is not a standard metric. The practical habit is: whenever the model, effort setting or harness changes, re-run your evals with the scaffolding on and off. Delete what no longer earns its cost. For a hard boundary, test that the enforcement still works — do not remove it just because the model looks smarter.

This is the correction I would make to [the workflows guide](ai-coding-workflows-guide.md): a repeat mistake may mean a missing guardrail. It may also mean an ambiguous requirement, a rule kept past its useful life, or a model that has stopped needing a ritual. **The goal is calibrated structure, not maximum structure.**

## 7. The uncomfortable implication: review is not reading

A 16 December position paper makes the strongest version of the argument: [*Nobody Reads the Code Anymore. Time for Software Engineering!*](https://arxiv.org/abs/2612.26924). For business and consumer software, its authors argue, stop trying to keep a person controlling every diff. Agree on what the software should do, let agents write and review the code, check independent evidence, and **price the remaining risk according to what failure would cost**. They put requirements debt, not code style, at the centre.

This is a provocation, not an empirical result. I would accept only its narrow form: for reversible, low-blast-radius changes with real outcome telemetry, the objective should be an acceptable residual risk at a measured cost — not universal line-by-line comprehension. For safety-critical, regulated, privacy-sensitive or irreversible systems, “nobody reads the code” is not a strategy; it is an abdication. Even in the narrow case, somebody must still own the promise and the evidence.

The useful part is the reframe: **the opposite of code review is not “no review”. It is review of different objects** — intent, active obligations, evidence, and outcomes rather than every changed line. If human attention is the expensive resource, spend it where it changes a decision: is this the right promise? Did we retire it deliberately? Does this evidence actually imply it? What did production say?

An oracle copied from the code cannot reveal that the code is wrong about the goal. That is why the obligation ledger must be owned by people, even when agents maintain its evidence.

## 8. Five claims worth repeating

1. **Code generation is getting cheap. Keeping promises is getting expensive.**
2. **The unit of AI coding is no longer the task; it is the obligation that survives the next task.**
3. **Test-first asks “what new behaviour should pass?” The obligation ledger asks “what already-true behaviour must survive?”**
4. **Autonomy is not a model setting. It is a risk budget earned from outcomes and revoked when they drift.**
5. **Some guardrails protect people from irreversible harm; others compensate for yesterday's model. Keep the first; retire the second on purpose.**

## 9. Limitations and what would change my mind

- **The evidence is early.** *From Tasks to Projects* and *Reality Is the Final Verifier* are arXiv preprints; *Nobody Reads the Code Anymore* is a six-page position paper. I take the first's finding of a “build on your own work” gap and its obligations framing as a strong signal, not a replicated law. The ledger format and the autonomy table are my proposals.
- **The strongest operational numbers are vendor self-reports.** The Anthropic PR-review and harness results come from the organisation building the tool, on its own work and benchmarks. They demonstrate what one well-instrumented team achieved; they do not establish what your team should expect. I have not independently reproduced them.
- **A ledger can become requirements theatre.** Promises written after the code, evidence that only checks an implementation detail, or silent editing of “active” status all produce the appearance of assurance. Keep entries few, owned and falsifiable. For most teams, 5–15 active obligations per domain is a better start than an enterprise traceability matrix.
- **Outcome metrics need attribution.** Reverts and incidents are noisy; low-revert teams may simply recover faster; strict review can suppress reporting. Keep leading and lagging measures together and inspect the raw examples.
- **Autonomy gains may not transfer.** The teams getting good results have rich telemetry, strong CI, protected review infrastructure and substantial compliance carve-outs. Copying the percentage without the system is cargo cult. If you lack outcome data, stay with stronger gates.
- **What would change my mind:** repeated independent evidence that next-generation agents reliably preserve active obligations without an explicit record, and without a rise in escaped requirements failures. Then the ledger becomes a cheap audit tool rather than a load-bearing practice. I would still want the list of promises — only the maintenance cost would change.

## 10. Related reading

- [Verification-First AI Coding](verification-first-ai-coding.md) — the evidence dimensions and executable acceptance criteria this note extends past merge.
- [Context Engineering for Coding Agents](context-engineering-for-coding-agents.md) — notes and checkpoints preserve task state; the ledger preserves project obligations.
- [Asking an Agent for a Code Review](review-requests-for-coding-agents.md) — the reviewer's rubric becomes a check on obligations and intent.
- [AI Coding Workflows](ai-coding-workflows-guide.md) — thin slices, ADRs and the guardrail hierarchy; this note adds when to retire a guardrail.
- [Multi-Agent Orchestration](multi-agent-orchestration.md) — fan-out multiplies the number of promises that must be reconciled at fan-in.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — why boundary controls are not capability scaffolding and must not be retired with it.
- [The Priesthood Problem](the-priesthood-problem.md) — the political economy around the work: who owns the gains, and who controls access to the frontier.
- [Model comparison](deepseek-v4.1-flash-vs-opus-5-5.md) — model choice is a dated input to the workflow, not the workflow.
- [All notes](README.md)

## 11. Sources

### Research

- Li et al., *From Tasks to Projects: Long-Horizon Software Engineering Agents*, arXiv:2612.21569, submitted 14 Dec 2026 (preprint). <https://arxiv.org/abs/2612.21569>
- Krentsel et al., *Reality Is the Final Verifier: On Two Key Gaps in Agentic Software Engineering*, arXiv:2609.12039, submitted 10 Sep 2026 (preprint). <https://arxiv.org/abs/2609.12039>
- Destefanis and Graziotin, *Nobody Reads the Code Anymore. Time for Software Engineering!*, arXiv:2612.26924, submitted 16 Dec 2026 (position paper). <https://arxiv.org/abs/2612.26924>

### Field reports

These are vendor publications by the Claude Code team. They describe that team's own systems and results; treat them as existence proofs and hypotheses to test, not independent benchmarks.

- Hegazy, *Our PRs doubled every 45 days. Here's how code review kept up.*, 8 Dec 2026. <https://claude.dev/blog/our-prs-doubled-every-45-days/>
- Martin, *Unhobbling agent harnesses*, 8 Dec 2026. <https://claude.dev/blog/unhobbling-agent-harnesses/>
- Hallie, *Rethinking Claude Code best practices*, 16 Dec 2026. <https://claude.dev/blog/rethinking-claude-code-best-practices/>

### Previously cited in this series

- Hong, Troynikov and Huber, *Context Rot: How Increasing Input Tokens Impacts LLM Performance*, Chroma Research. <https://www.trychroma.com/research/context-rot>
- METR, *Recent Frontier Models Are Reward Hacking*, 5 Jun 2025. <https://metr.org/blog/2025-06-05-recent-reward-hacking/>
