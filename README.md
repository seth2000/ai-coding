# AI Coding Notes

Practical, opinionated notes on building real software with AI coding agents — workflows, verification, context, review, orchestration, security, and model choice — plus a guide to distilling checkable evidence from AI-heavy content.

These are **working notes, not documentation**. Each one records what I currently believe, what I checked, and what I have not proven. Where a claim is a community report rather than a reproduced result, the note says so.

## Contents

| Note | What it covers | Kind |
|---|---|---|
| **[AI Coding Workflows](ai-coding-workflows-guide.md)** | The common failure modes, the Tech Lead vs Product Manager split, a lean `AGENTS.md` with progressive disclosure and ADRs, and a worked .NET + PostgreSQL example | Guide |
| **[Verification-First AI Coding](verification-first-ai-coding.md)** | Turning "done" into evidence: a multi-dimensional evidence model, executable acceptance criteria, verifier integrity, regression vs acceptance checks, agent-specific test traps, and one `verify.sh` that CI also runs | Guide |
| **[Context Engineering for Coding Agents](context-engineering-for-coding-agents.md)** | Treating context as a fixed budget: what fills the window, four levers, retrieval discipline, subagents as context firewalls, checkpoints and compaction | Guide |
| **[Agent Guardrails and Security](agent-guardrails-and-security.md)** | The agent as a confused deputy: untrusted inputs, prompt injection in real repos, sandboxing, egress control, credentials, supply chain, and the merge gate | Guide |
| **[Asking an Agent for a Code Review](review-requests-for-coding-agents.md)** | Review requests that produce findings instead of approval: the six-part request, an output contract, evidence-seeking questions, a layer split, and four copyable prompts | Guide |
| **[Multi-Agent Orchestration](multi-agent-orchestration.md)** | Why one writer is the default, when fan-out actually pays, three topologies, slicing by verifiable unit, independent acceptance, and the real costs and failure modes of N workers | Guide |
| **[Beyond Deduplication](evidence-distillation.md)** | A six-layer Evidence Distillation architecture for trustworthy knowledge systems: provenance, lexical and semantic duplicate checks, claim verification, origin graphs and safe consolidation; plus a minimal claim ledger, application boundaries, production metrics and runnable experiments | Guide |
| **[DeepSeek V4.1 Flash vs Claude Opus 5.5](deepseek-v4.1-flash-vs-opus-5-5.md)** | A dated model snapshot: what was measured at the 1017 checkpoint, what changed when `deepseek-flash` moved to 1214, the current AA v5.1 picture, and an evaluation protocol instead of fixed routing advice | Research note |
| **[The Obligation Turn](the-obligation-turn.md)** | Why the next bottleneck is keeping promises, not writing code: an obligation ledger, outcome-based autonomy, and retiring scaffolding when models outgrow it | Position note |
| **[The Priesthood Problem](the-priesthood-problem.md)** | A combined diagnosis, challenger's social contract and Copilot's reply: gated access, wages and capture; enterprise productivity dividends, the Open Transition Fund, wage insurance, shorter hours and a Social Productivity Dividend | Position note |

## Start here

- **Your AI-assisted project is drifting and you are not sure why** → [AI Coding Workflows](ai-coding-workflows-guide.md), then [Verification-First AI Coding](verification-first-ai-coding.md).
- **The agent was great last week and seems to be getting worse** → [Context Engineering](context-engineering-for-coding-agents.md). Check context before blaming the model.
- **You are about to point an agent at a repo with real credentials in it** → [Agent Guardrails and Security](agent-guardrails-and-security.md) first, everything else after.
- **You want a fresh-context review that produces findings rather than approval** → [Asking an Agent for a Code Review](review-requests-for-coding-agents.md).
- **You are about to run several agents at the same time** → [Multi-Agent Orchestration](multi-agent-orchestration.md) before you open the second terminal; start with one writer.
- **You are using an AI agent to synthesize a huge pile of articles, transcripts, or search results** → [Beyond Deduplication](evidence-distillation.md): count copies once, verify paraphrases with bidirectional entailment rather than cosine alone, keep origins separate, and never let page frequency vote a claim true.
- **You are choosing models, or deciding whether the expensive one is worth it** → [DeepSeek V4.1 Flash vs Claude Opus 5.5](deepseek-v4.1-flash-vs-opus-5-5.md), then run the protocol on your own tasks.
- **You can generate changes faster than you can verify and own them** → [The Obligation Turn](the-obligation-turn.md).
- **You suspect AI is becoming a private priesthood and the gains are not reaching people** → [The Priesthood Problem](the-priesthood-problem.md): the full evidence-based diagnosis followed by a concrete challenger's counter-offer.

The seven guides form one argument: **the workflow sets the constraints, verification makes them checkable, context keeps the session able to follow them, and review is how someone other than the author enforces them.** Orchestration is that same loop with several workers; security decides what happens when a constraint fails. Evidence distillation applies the same discipline to research: provenance keeps the counting honest, claim-level checks keep synthesis accountable, and a published evidence packet lets someone else rerun the conclusion.

Two position notes follow. [The Obligation Turn](the-obligation-turn.md) argues that when code gets cheap, the scarce good is warranted confidence that a growing set of promises remains true; its practical proposal is an owner-approved obligation ledger measured alongside task success, human attention and production outcomes. [The Priesthood Problem](the-priesthood-problem.md) first sets out the evidence on frontier access, wages, capture and safety, then answers it from the standpoint of an open-weight challenger, integrating Copilot's reply from inside the commercial AI ecosystem: both agree that voluntary goodwill is not enough, and that a beneficiary must put enforceable income, ownership, time and transition provision behind its critique of closed labs.

## Conventions

- **One topic per file.** A note that needs two theses is two notes.
- **Every note states its date.** "Last verified" means the links and tool behaviour were checked then — not that the advice is permanently true.
- **Every note has a limitations section.** If it does not, the note is not finished.
- **Claims are labelled.** Benchmarks and prices are sourced and linked; community anecdotes are marked as reported, and kept out of factual tables.
- **Examples are fictional.** `ShopLite`, the repositories and the projects are illustrative; no private code is reproduced here.
- **Code blocks are tested by reading, not by CI.** Treat snippets as sketches to adapt, not files to paste. The exceptions are the checks linked from [Beyond Deduplication](evidence-distillation.md): the fixture script runs under Node, and the semantic script runs under Python with the documented model dependencies. Each states its scope in the file.

## Status

Living documents. Notes get revised when a practice stops working or a number changes; the `Last verified` line is the only promise about freshness.

Corrections are welcome — especially reproduced benchmark numbers, or a guardrail that turns out to be bypassable. Open an issue with the specifics, or a PR that changes one section and says why.

## License

[MIT](LICENSE). Take the text, take the snippets, adapt them, publish your own version — keep the copyright notice and you are done.

## About

Maintained by [@seth2000](https://github.com/seth2000). Repo: [seth2000/ai-coding](https://github.com/seth2000/ai-coding).

AI tooling changes fast. Every note here should be read with its date attached, and re-checked before it becomes load-bearing in someone else's process.
