# Context Engineering for Coding Agents: Spend the Attention Budget on Purpose

Many "the agent got dumber" stories start with context. This is the working model I use to keep sessions sharp.

> **Last verified:** 20 Dec 2026
> **Status:** Stable guidance. Token figures and line thresholds are working heuristics, not measurements. External findings are labelled; some 2026 results are arXiv preprints and may change.

## Contents

1. [The window is a budget, not a shelf](#1-the-window-is-a-budget-not-a-shelf)
2. [What actually occupies it](#2-what-actually-occupies-it)
3. [Four levers](#3-four-levers)
4. [Instruction files: an index, not a manual](#4-instruction-files-an-index-not-a-manual)
5. [Read less: retrieval discipline](#5-read-less-retrieval-discipline)
6. [Tool output hygiene](#6-tool-output-hygiene)
7. [Isolate: subagents as context firewalls](#7-isolate-subagents-as-context-firewalls)
8. [Survive the long task: checkpoints and compaction](#8-survive-the-long-task-checkpoints-and-compaction)
9. [Prune the tool surface](#9-prune-the-tool-surface)
10. [Diagnose: symptom, contributors, checks](#10-diagnose-symptom-contributors-checks)
11. [A worked budget](#11-a-worked-budget)
12. [Limitations](#12-limitations)
13. [Related reading](#13-related-reading)
14. [Sources](#14-sources)

---

## 1. The window is a budget, not a shelf

A large context window is capacity, not attention. As input length grows, average performance tends to become less reliable and degrade non-uniformly — an empirical effect called **context rot**. Chroma's 2025 report found this across 18 models, even on a trivial repeated-words task. The mechanism is unresolved: Chroma explicitly does not explain why it happens. Quadratic attention cost for dense attention is real, and an "attention budget" or training-distribution effects are plausible explanations, but "every added token dilutes the pairwise relationships" is a hypothesis, not a demonstrated cause.

Two consequences follow:

1. **A bigger window does not by itself solve a long task.** It may move the failure later, and make it quieter.
2. **Context quality is an engineering variable you control.** You decide what enters, when, and in what form.

> **The goal is not a small prompt.** It is the smallest set of high-signal tokens that reliably produces the outcome — which is often *more* than a small prompt, just much less than an unfiltered one.

## 2. What actually occupies it

Rough costs for a coding-agent session, so you know where to look. These are order-of-magnitude working estimates, not measurements; harness design, model, caching, and loading mode can move them by orders of magnitude. Measure your own.

| Component | Illustrative size | Grows with | Under your control? |
|---|---|---|---|
| System prompt + tool definitions | Wide: from a few thousand to 100k+ depending on loading mode | Model, number of eagerly loaded tools and servers; see §9 | Yes, by loading fewer tools and using deferred discovery where available |
| Root instruction file (`AGENTS.md` / `CLAUDE.md`) | ~1–3k | Number of rules you keep in one file; auto-memory/imports may add more | Yes |
| Task description | ~0.5–2k | How much you paste instead of summarise | Yes |
| Scoped rules loaded on demand | ~0.5–2k each | How often the agent wanders between areas; whether rules persist across compaction | Partly |
| File reads | ~0.2–2k per file | Reading whole files instead of ranges | Yes |
| Tool output (tests, builds, `git diff`) | ~0.5–20k per call | `cat`, package-install chatter, full CI logs | Yes, plus cleanup/compaction |
| Conversation history | ~1–5k per turn | Every turn, including failures | Yes, by cleaning, compacting, or starting fresh |
| Agent reasoning / plan text | ~0.5–3k per turn; provider-dependent | Deliberation on hard problems | Partly: effort/thinking settings and block clearing |

The two silent killers are usually **tool output** and **history**. A single unfiltered `npm install` plus a failing test log can cost more than everything you wrote on purpose. But such output need not stay for the rest of the session: it persists until the harness clears or compacts it. Current Claude Code compacts automatically as a session approaches its window; Anthropic's context editing (currently beta) can clear old tool results at a configured threshold. Prefer preventing the dump, and use cleanup when it is too late.

Reasoning is not entirely outside your control either. With current Claude APIs, the effort parameter changes how many tokens Claude spends on the whole response, including thinking, tool calls, and text; adaptive thinking and effort controls vary by model. Treat the exact amount as provider-dependent, not as a fixed "uncontrollable" cost.

## 3. Four levers

Every context decision is one of these:

| Lever | Question | Typical moves |
|---|---|---|
| **Exclude** | Does this need to be here at all? | Drop unused MCP servers; delete historical rules; do not paste the whole file |
| **Defer** | Can it be loaded only when relevant? | Pointers from the root file to ADRs; search-then-read; scoped rules |
| **Compress** | Can it be smaller and still sufficient? | `head`/`tail`, `--short`, `-q`, summary of a diff instead of the diff |
| **Externalise** | Can it live outside the window? | Write the plan to `NOTES.md`; save long output to a file and read a range |

**Exclude** is often the cheapest lever and the one people skip, but it is not free: omit a needed constraint and the agent can become confidently wrong. **Externalise** is the lever most likely to survive a reset, provided the artifact is actually written, readable, and reloaded. It can also go stale, so it is not automatically more reliable than a summary.

## 4. Instruction files: an index, not a manual

The root instruction file should get a new session productive quickly. There is no validated two-minute target here.

- **Aim for under 100 lines as a stricter personal target.** Current Claude Code docs suggest targeting under 200 lines per `CLAUDE.md` and note that longer files consume more context and may reduce adherence. No evidence establishes a sharp ~150-line "skimmed like documentation" cliff; both numbers are heuristics.
- **Put in it:** how to build and test, the hard boundaries, the definition of done, and *pointers* to detail.
- **Keep out of it:** project history, style essays, framework tutorials, and anything that must never happen (that belongs in a linter, a hook, or CI).
- **Prefer pointers over copies.** Detail that lives in one place is less likely to drift out of sync.

```markdown
# AGENTS.md (index form)

## Commands
Build: `pnpm build` · Test: `pnpm test` · Full check: `./verify.sh`

## Boundaries
- `src/domain/**` must not import `src/infra/**`.
- Applied migrations are immutable.

## Read before acting
- SQL or repositories -> `docs/adr/0002-data-access.md`
- Anything touching billing -> `docs/adr/0007-billing.md`

## Done
`./verify.sh` exits 0 on a clean checkout.
```

**Nested files are useful, but precedence is harness-specific.** The open AGENTS.md convention says the closest file to the edited file wins, and that explicit user instructions override it. Current Claude Code docs for `CLAUDE.md` differ: files discovered from the working directory and its ancestors are **all concatenated rather than overriding one another**; closer files are read later, and conflicting guidance may be followed arbitrarily. Descendant files below the launch directory are not loaded for free — Claude Code loads one when it reads, writes, or edits another file in that subdirectory. Ancestors are already loaded at launch. Check what actually loaded with `/context all` or the harness's equivalent; keep global hard rules in the root file and avoid duplicate or conflicting copies.

> **One line, one rule.** A rule that needs a paragraph of justification to be followed is often a lint rule waiting to be written.

## 5. Read less: retrieval discipline

The agent's search behaviour can be shaped with a short block in the root file:

```text
Before reading, locate: grep for the symbol, then read the smallest range that answers the question.
Prefer the smallest sufficient read; read a whole file only when it is short (say, under ~200 lines) or genuinely needed.
State the files you intend to touch before editing them.
```

Why each line earns its place:

- **Locate first.** Fifty one-line search hits usually cost less than reading one wrong 900-line file, and they narrow the next read. This is a heuristic, not a guarantee: grep output can also be huge.
- **Ranges over files.** A 1,000-line file is roughly 10–15k tokens; lines 120–180 are roughly 800 tokens and often contain the answer. Token density varies by language and file.
- **Declare the plan first.** A five-line list of intended edits is a cheap way to catch "this may touch 40 files" before it happens.
- **Ask for the shape of the change, not the whole file back.** A summary of a diff is usually cheaper than the diff, and far cheaper than the file.

For broad "where is X handled?" questions across a large repository, it can pay to hand the search to a subagent (§7) that reads many files and returns a short map with `file:line`. It is not an unconditional rule: for a quick targeted lookup, setting up a subagent and digesting its report can cost more than searching directly. Give the subagent an explicit return format and budget.

## 6. Tool output hygiene

Tool output is often the highest-leverage thing to fix: verbose logs are high-volume and mostly low-signal. It is not "pure overhead" — failure messages and test evidence are exactly what you need. The waste is the raw bulk and the parts irrelevant to the next decision.

| Instead of | Try |
|---|---|
| `cat large-file.json` | `head -c 2000`, or `jq '.[0:3]'` |
| `npm install` chatter | If a lockfile exists and a clean install is acceptable: `npm ci --loglevel=error`. `npm ci` deletes `node_modules` first and is not a drop-in for every incremental state; `--silent` also hides warnings. |
| Full CI log | The failing job's section, or `grep -A20 -i error build.log` |
| `git diff` on a large refactor | `git diff --stat` first, then the specific files |
| Verbose test runners | `pytest -x -q --tb=short`, `dotnet test --logger "console;verbosity=minimal"` |
| A 3,000-line build output | Redirect to a gitignored temporary log, then read the range you need |

Three habits that pay for themselves:

- **Save, then slice.** Long output can go to a file outside version control; the agent reads the interesting range. The file can outlive compaction, but only if a later session knows its path and reloads it. Record that pointer in `NOTES.md`. A saved file nobody reads has no effect.
- **Summarise after a dump.** "In two sentences: what did that output tell us, and what is the next command?" turns noise into a decision. If the conclusion must survive compaction, copy it into `NOTES.md` or an ADR rather than trusting it to remain in chat.
- **Clear stale tool results when the harness supports it.** Anthropic's context editing (currently beta) can remove old tool results above a token threshold. Make sure needed failure evidence is saved to notes or an artifact first, and expect cache invalidation when content is cleared.

**Saved logs are still sensitive data.** Build and test output can contain tokens, credentials, private data, or text that looks like instructions to the agent. Put logs in a gitignored, access-restricted location, redact secrets before sharing, set a short retention period, and delete them when done. `.tmp/` alone does not make a file ignored or safe.

## 7. Isolate: subagents as context firewalls

A subagent is a **context isolation primitive** before it is a parallelism trick. It can explore for tens of thousands of tokens and return a condensed result — Anthropic describes summaries often on the order of 1–2k tokens — while keeping the exploration out of the parent's window. That size is a target to enforce through the return format, not a guarantee.

Good uses:

- **Research:** "Find every place that constructs a database connection and report the pattern, with file:line." Returns a list, not 40 files.
- **Review:** a fresh-context reviewer can be a useful complementary check against a misread requirement, especially when findings must cite evidence. "Single best defence" is too strong. Cognition reports that its clean-context Devin Review catches an average of two bugs per PR, about 58% severe; that is vendor-reported data, not independent evaluation. See [verification-first AI coding](verification-first-ai-coding.md).
- **Bulk mechanical work:** a migration across 30 files, reported as a summary plus failures — only when each slice is verifiably independent. Deterministic codemods are usually better handled by deterministic tooling.

Bad uses:

- **Tasks needing the parent's full conversation state.** A default non-fork subagent starts with a fresh conversation context, so state must be handed over. It is not categorically impossible: current Claude Code has fork subagents that inherit the parent conversation and can resume with history. Use those when shared state is worth the extra inherited noise and cost.
- **One-line questions.** Setup, reading, and summary overhead are likely to outweigh any isolation benefit.

What "fresh" means is harness-specific. In current Claude Code, a non-fork subagent does not see the parent's conversation history, invoked skills, or files already read, but it still receives its own system prompt, the task message, applicable instruction files, a git-status snapshot, and any preloaded skills. A fork inherits the parent conversation instead. Check the actual startup contents rather than assuming a blank slate.

**Isolation redirects tokens; it does not eliminate them.** Exploration tokens stay out of the parent, but the returned report enters it, and every subagent consumes its own tokens against the same usage limits. In Anthropic's research system, agents used about 4× the tokens of chat and multi-agent runs about 15×. Set a return schema and cap — for example a fixed number of findings, `file:line`, confidence, unresolved questions, and artifact paths for anything long. Several detailed reports can still flood the parent.

> **Context firewall, not delegation of accountability.** The parent still owns the decision. A subagent's conclusion is evidence to check, not an authority to trust.

## 8. Survive the long task: checkpoints and compaction

Every session that outlives its window needs a way to hand off to the next one. Three techniques, with different trade-offs:

**1. Structured notes (usually the safest default).** The agent maintains `NOTES.md` — progress, decisions, next step, evidence — and reads it at the start of a new session. This is cheap and externally inspectable, but not bulletproof: a stale note can be silently wrong, and an external file helps only if it is reloaded. Treat notes as dated claims with evidence, refresh them at checkpoints, and verify them against the repository.

```markdown
# Task: keyset pagination for GET /orders

Base commit: <SHA> · Last updated: 2026-12-20T14:30Z · Owner: <session or human>

## Goal
Cursor paging with no OFFSET; 100 max page size.

## Done (with evidence)
- Migration V002 with the composite index — `./scripts/test-integration.sh` exit 0, run 2026-12-20.
- Repository method and unit tests — `pnpm test orders` exit 0.

## In progress
- `OrderEndpoints.List` still passes `page`/`pageSize`; needs the cursor wire format.

## Next step
1. Change the handler to accept `?after=<base64(created_at,id)>`.
2. Add the 400 test for `limit=101` and a malformed-cursor test.

## Decisions
- Cursor is opaque base64 JSON; keeps the API free to change the encoding.
- Kept OFFSET for admin lists under 200 rows.

## Dead ends / failed attempts
- Ordering by `created_at` alone duplicated rows with equal timestamps. Do not retry without an `(created_at, id)` tie-breaker test.

## Unverified assumptions
- Default page size is 20; not yet confirmed against the product spec.

## Commands
- `docker compose up -d postgres && ./scripts/test-integration.sh`
```

At resume, check the recorded commit/time and `git diff --stat` against the working tree, then rerun one cheap command that supports a key "Done" claim. If the state has moved on, mark the note stale before acting.

**2. Compaction (useful, lossy, with measurable risk).** Summarise history and restart from the summary. Keep decisions, unresolved work, acceptance evidence, and next steps; drop redundant tool output. Do it *before* the window is full and quality has already degraded. **Compact-Bench** (arXiv preprint, 22 Oct 2026) pairs full-history and summary-only continuations from the same repository state across 35 SWE-bench repairs, 146 agentic sessions, and 106 production chains. Across 14 summarizer backbones, stable damage ranged from 5–64% of 22 full-history successes; LLM summaries retained at most 16.0% of recurring details, versus 79.1% for mechanical extraction, and production summaries retained 15.7% at the first boundary. The practical point is not a universal damage rate: summary-only continuation can lose the state needed to finish, and retaining relevant facts alone does not guarantee task continuation.

**AutoCompact** (arXiv preprint, 1 Oct 2026) trains the agent to decide when to compact, what to preserve, and how to continue. It reports absolute pass-rate gains over the base model of 9.2 points on SWE-bench Verified and 5.0 on SWE-PolyBench Verified, with both 256K and 16K windows. That supports treating timing and state selection as part of the policy; it is a trained method, not a prompt tip or a product guarantee. More recent **Hinge** (15 Dec 2026; v2 16 Dec) reports, with Qwen3.5-9B and a 64K working context, 37.66% / 52.40% / 36.80% success on SWE-rebench / SWE-bench Verified / SWE-bench Multilingual, and fewer actions and generated tokens than GRPO on tasks both solve. It is a very recent preprint; track it, but do not turn it into an operating rule yet.

In current Claude Code, compaction also happens automatically near the model's auto-compact window. You can compact before that with `/compact <focus instructions>` (for example, `/compact focus on the auth bug fix`), summarise part of the conversation through `/rewind`, change when auto-compaction runs with `/autocompact`, or start a different task with `/clear`. The docs say project-root `CLAUDE.md`, auto memory, and a plan written in plan mode reload from disk; nested `CLAUDE.md` and path-scoped rules reload on demand and may have been summarised away. For files Claude read or edited, recent versions may retain only the paths of a few recently modified files, not their contents. Features and versions change, so verify what survived: re-read `NOTES.md`, inspect the actual loaded instructions, and rerun relevant checks before continuing.

**3. Fresh session (often clearest, weakest continuity).** One task per session. When a session has served its task, abandon it rather than nursing it. Starting fresh discards accumulated noise but also your working state, so use a note or artifact to bridge the gap.

> **Order of operations:** write or update `NOTES.md` **first**, then compact or clear. The note is a small handoff artifact relative to the history; it is what makes a reset safer, not a guarantee that the reset is safe.

## 9. Prune the tool surface

Whether a connected MCP server costs prompt tokens on every request depends on the harness's loading mode. With eager loading, its exposed tool descriptions can be injected into every request whether or not you use them. With **deferred tool search**, only tool names and server instructions need load at startup, and definitions are discovered on demand. MCP tool search is enabled by default in current Claude Code for supported configurations; Anthropic's API Tool Search Tool supports deferring tools or entire MCP servers with `defer_loading`. So "every connected server contributes every tool description to every request" is no longer generally true.

Deferral makes the baseline cheaper, not free: names, server instructions, and skill descriptions still consume context, and discovery adds a search step and latency. Anthropic reports that a traditional five-server, 58-tool setup can consume about 55k tokens before work starts (and says it has seen 134k of tool definitions before optimisation), while its tool-search example used about 8.7k versus 77k. Its guidance says the trade-off is most favourable with large tool libraries or selection problems — definitions over roughly 10k tokens, 10+ tools, or many servers — and less beneficial for small, stable, frequently used tool sets.

Bloat has a second cost beyond tokens: overlapping or vague tools create ambiguous choice points. Anthropic reports that wrong tool selection and incorrect parameters are common failures, especially with similarly named tools. "Hesitates and therefore picks wrong" is a useful shorthand, not a measured inner state.

A short hygiene routine:

- **Per project, not per machine.** A small set serving the current repository is easier to reason about than a dozen "just in case" servers; measure rather than treating three as a magic number.
- **Prefer a narrow, token-efficient tool or CLI.** A stable CLI that returns concise, verifiable output can replace several overlapping wrappers. Do not replace every typed tool with raw shell: generic shell can flood context and has coarser permission controls and no typed schema. Wrap recurring operations in scoped tools.
- **Remove candidates you cannot justify.** If you cannot name a task that needed a server recently, consider removing it and measuring the effect; "noise" is a hypothesis until tested.
- **Inspect the loaded surface, not the intended one.** Current Claude Code exposes `/context` for a live breakdown and `/context all` for per-file detail; `/mcp` shows server status and tools. Other harnesses differ, so use their reporting and check actual token breakdowns.
- **Measure after pruning.** Track tool-definition tokens, wrong-tool selections, and task success. Removing a useful tool can cost more than the context it saved.

## 10. Diagnose: symptom, contributors, checks

These are working hypotheses, not one-to-one diagnoses. Several causes can coexist, and acting on the first plausible story is how context folklore gets mistaken for evidence.

| Symptom | Plausible contributors | Cheapest checks and moves |
|---|---|---|
| Repeats a rule from the first message | Rule is far back, buried, vague, or contradicted by another loaded rule | Check actually loaded rules; move it nearer the start, shorten it, or enforce it with a linter/hook |
| Contradicts an earlier decision | Decision lived only in chat; compaction dropped it; notes are stale or conflicting | Write decisions to an ADR or `NOTES.md` with a date/commit; reload and check before acting |
| Invents APIs or functions that do not exist | Never read the definition; stale guide; guessed from the name | Require search and read before writing; name the source file; use typecheck/tests as checks |
| Answers degrade after `/compact` | Summary lost a subtle constraint; file content survived only as a path; stale tool state | Write a handoff note first; use focused compaction; reread the note and rerun relevant checks |
| Edits are small and timid despite a clear ask | Ambiguous acceptance criteria; tool output crowding; accumulated failures; effort/model mismatch | Clarify the definition of done; inspect loaded context and recent failures; try a fresh session with notes; adjust effort deliberately and measure |
| Constantly re-reads the same files | No map; map stale; files changing; search is hard; verification legitimately needs a reread | Inspect queries and trace first; add a short verified "where things live" map only if it addresses the cause; fix search commands |
| Slow, expensive turns that change nothing | High effort; broad or duplicate reads; tool bloat; retries; slow environment; poorly bounded parallel exploration | Measure turns, tool latency, and token categories; cap retries; prune/defer tools; scope research; try lower effort and compare quality |
| Confidently wrong about the requirement | Ambiguous prose; missing acceptance examples; conflicting docs; overlong context | Restate as executable checks and examples; use an independent reviewer; reduce or reorganise context |

A diagnosis is an experiment: change one variable, compare on a similar task, and record what changed. Chroma finds degradation is not a simple function of "tokens remaining"; do not infer a single cause from a symptom alone.

## 11. A worked budget

These are illustrative ledgers, not a recommendation to fill one third of a window. Suppose a 200k window and a personal soft budget of about one third (~67k). Generated reasoning and answers also count toward the window, and retention of earlier thinking varies by provider and model. No study establishes one third as a universal safe threshold; tune it against your own evals.

| Item | Cost | Running total |
|---|---|---|
| System prompt + built-in tools + deferred MCP names (6 servers) | ~12k | 12k |
| Root `AGENTS.md` (80 lines) | ~1.5k | 13.5k |
| Task + acceptance criteria | ~1k | 14.5k |
| Targeted reads (6 files, ranges only) | ~5k | 19.5k |
| Test output, filtered (8 runs) | ~4k | 23.5k |
| Failure-and-fix history (12 turns) | ~18k | 41.5k |
| Plan and summaries | ~3k | 44.5k |

The ~44.5k total is a planning sketch. With eager loading of full tool definitions, the first row alone could be tens of thousands of tokens; see §9. If six servers were pruned to three, the deferred-name cost would move much less, whereas the cost of eagerly loaded definitions could drop substantially.

Now replace the good choices with bad ones in the same task — this is a substitution ledger, not an addition to the good one. The fixed items are the non-read non-test rows: 12 + 1.5 + 1 + 18 + 3 = 35.5k.

| Bad version: replacement | Cost | Running total |
|---|---|---|
| Fixed items above | 35.5k | 35.5k |
| Whole-file reads instead of targeted ranges | ~40k | 75.5k |
| One unfiltered `npm install` dump | ~8k | 83.5k |
| Two full CI logs instead of filtered test output | ~30k | 113.5k |
| Extra unused MCP definitions loaded eagerly | ~9k | 122.5k |

That is about **122.5k** before integration and any remaining hard work, leaving roughly 77.5k of a 200k window. Adding those four bad costs to the good 44.5k ledger would give ~131.5k (the earlier "~132k"), but only by counting both the good and bad reads/tests — targeted 5k plus whole-file 40k, and filtered tests 4k plus full logs 30k. That is a double-work scenario, not the same task done badly. Also note that the ledger already includes 18k of failure history and 3k of planning, so it is not literally "before the model has done anything difficult".

## 12. Limitations

- **Token counts are estimates.** Measure with your harness's own reporting rather than trusting this article's tables.
- **Aggressive pruning has a cost too.** Removing context the agent needed can produce confident wrong answers, which are harder to spot than slow ones.
- **Compaction quality is model- and task-dependent.** The Compact-Bench preprint finds large stable damage across summaries; there is no universal "keep these five files" rule. Preserve executable evidence and task state, not merely a prose gist.
- **Subagent isolation is not free and is not a total token saving.** Each subagent consumes its own tokens, reports still enter the parent, and fork/resume can inherit costly or noisy context. Summaries lose detail the parent may later need.
- **The mechanism behind context rot is unsettled, and models improve.** The empirical pattern warrants caution; do not turn one proposed mechanism into a law. Re-test on current models and harnesses.
- **Tooling and evidence move fast.** Specific commands, thresholds, and listed default behaviours are point-in-time as of 20 Dec 2026. Some cited 2026 studies are preprints and vendor reports are not independent. The levers and the habit of measuring are the durable parts.

## 13. Related reading

- [AI Coding Workflows: Pitfalls, Philosophies, Tooling & Architecture](ai-coding-workflows-guide.md) — where the lean root file and the ADR pattern come from.
- [Verification-First AI Coding](verification-first-ai-coding.md) — the reviewer session this article's isolation argument depends on.
- [DeepSeek V4.1 Flash vs Claude Opus 5.5](deepseek-v4.1-flash-vs-opus-5-5.md) — why long-context work is where a stronger model earns its price.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — what to do when the context itself is hostile.
- [Asking an Agent for a Code Review](review-requests-for-coding-agents.md) — what to put in a reviewer's window, and what to keep out.
- [Multi-Agent Orchestration](multi-agent-orchestration.md) — where the subagent firewall ends and coordination begins.
- [All notes](README.md)

## 14. Sources

- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — attention budget as a working model, just-in-time retrieval, compaction, structured notes, subagent summaries. Its mechanism explanation is not proof of cause; Chroma explicitly leaves the mechanism open.
- Chroma, [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://www.trychroma.com/research/context-rot) (14 Jul 2025) — 18 models, non-uniform degradation, and the limitations disclaiming a mechanistic explanation.
- [AGENTS.md](https://agents.md/) — open convention, closest-file precedence in its FAQ, and "README for agents" framing.
- [Model Context Protocol](https://modelcontextprotocol.io/) — the protocol behind MCP tools and servers.
- Claude Code docs: [Commands](https://code.claude.com/docs/en/commands) · [Memory and instruction files](https://code.claude.com/docs/en/memory) · [Explore the context window](https://code.claude.com/docs/en/context-window) · [Create custom subagents](https://code.claude.com/docs/en/sub-agents) · [MCP tool search](https://code.claude.com/docs/en/mcp#scale-with-mcp-tool-search)
- Anthropic, [Writing effective tools for AI agents](https://www.anthropic.com/research/writing-tools-for-agents) — token-efficient tool outputs and costs of overlapping tools.
- Anthropic, [Introducing advanced tool use](https://www.anthropic.com/research/advanced-tool-use) — Tool Search Tool/deferred loading, the five-server cost example, and when the trade-off pays.
- Anthropic docs: [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) — tool-result and thinking-block clearing, cache effects. [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) — effort levels and what they control.
- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) — agent/multi-agent token multipliers and research-domain caveats.
- Compact-Bench, [Measuring What Context Compaction Costs Long-Horizon Coding Agents](https://arxiv.org/abs/2610.31710) (arXiv:2610.31710v2, 28 Oct 2026; preprint).
- AutoCompact, [Learning When to Compact Context in Long-Horizon Coding Agents](https://arxiv.org/abs/2610.02163) (arXiv:2610.02163, 1 Oct 2026; preprint).
- Hinge, [Learning Efficient Long-Horizon Software Agents from Compaction Boundaries](https://arxiv.org/abs/2612.23859) (arXiv:2612.23859v2, 16 Dec 2026; preprint).
- Cognition, [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) (22 Apr 2026) — vendor-reported clean-context review results.
