# AI Coding Workflows: Pitfalls, Philosophies, Tooling & Architecture
Practical lessons for building real software with AI coding agents, drawn from the r/ClaudeAI discussion [*"Half a year of AI coding got me nowhere"*](https://www.reddit.com/r/ClaudeAI/comments/1y1my5l/half_a_year_of_ai_coding_got_me_nowhere/) (Nov 2026) and combined with patterns that hold up in production.

> **Last verified:** 20 Dec 2026
> **Status:** Stable guidance. The tooling examples age faster than the practices.
> Tool commands and behaviour were checked against public documentation on 20 Dec 2026. AI tooling changes fast, so check the linked docs before relying on any detail.

## Contents
1. [Common pitfalls](#1-common-pitfalls)
2. [How experienced builders avoid them](#2-how-experienced-builders-avoid-them)
3. [Tools and commands that help](#3-tools-and-commands-that-help)
4. [Two philosophies: Tech Lead vs Product Manager](#4-two-philosophies-tech-lead-vs-product-manager)
5. [A lean AGENTS.md with progressive disclosure and ADRs](#5-a-lean-agentsmd-with-progressive-disclosure-and-adrs)
6. [Worked example: a PostgreSQL + .NET sample project](#6-worked-example-a-postgresql--net-sample-project)
7. [Limitations](#7-limitations)
8. [References](#8-references)
9. [Related reading](#9-related-reading)

---

## 1. Common pitfalls
| Pitfall | What happens |
|---|---|
| **Big-bang design**: asking the AI to design and generate the whole app on day one | You can end up maintaining a large codebase the team does not fully understand. Later bugs mean debugging unfamiliar code: one step forward, two steps back. |
| **Letting the AI drive the vision**: vague prompts like *"continue development"* | The model does not reliably hold your long-term product intent. It fills the gaps by guessing, over-engineering, and producing brittle, inconsistent code. |
| **Endless bug-fix loops**: re-prompting the same failed fix | The AI stacks patches instead of finding the root cause, adds more buggy code, and burns through usage limits. |
| **Spaghetti and duplicate code**: new features bolted on without refactoring | Agents often work from partial context, so they duplicate logic, introduce competing styles, and leave dead code behind. |
| **Trusting AI-written tests**: "everything is done" and the tests are green | Tests may be shallow, may not reflect real behaviour, or may have been edited to pass. Basic features can still be broken. |
| **Context bloat and session drift**: one very long chat, bloated instruction files, an ever-growing tool or MCP roster | As context fills up, the model forgets rules, contradicts itself, and breaks working features. |

## 2. How experienced builders avoid them
- **Build thin vertical slices.** Finish and manually check one small feature end-to-end before starting the next.
- **Use a two-strike rule.** If two attempts fail without new evidence or a genuine change of approach, stop. Revert to the last clean commit, reproduce the bug and find the cause yourself, then give the agent a short instruction based on what you learned.
- **Separate writing from checking.**
  - Ask for a **failing test that reproduces the bug** before any code change, and/or
  - Use a **fresh-context reviewer** — a separate session, or Claude Code's `/code-review` — to check the diff against the acceptance criteria.
- **Keep short, human-owned documentation.** A concise spec plus Architecture Decision Records (ADRs) gives every new session the same source of truth without bloating the prompt.
- **Start fresh sessions often.** One task per session; don't let a chat run forever.

## 3. Tools and commands that help

### 3.1 Claude Code commands
| Command | What it does | When to use |
|---|---|---|
| `/simplify` | Bundled skill. Four review agents run in parallel over the change — reuse of existing helpers, simplification, efficiency, and level of abstraction — then it applies the clean-ups. It is a cleanup pass, **not** a correctness-bug review. | After a feature works, before committing. Use `/code-review` for bugs. |
| `/code-review` (alias `/review`) | Reviews the current branch's commits ahead of the origin default branch plus uncommitted tracked changes, for correctness bugs. Runs as a background subagent with its own context. Accepts effort levels (`low` through `max`, or `ultra` for a deeper cloud review), `--fix` to apply findings, `--comment` to post them, and a PR number, branch, path or range to retarget. | Before every commit or PR. It also serves as a fresh-context reviewer, but counts toward plan usage. |
| `/security-review` | Reviews the current branch's changes against the origin default branch for security vulnerabilities. Requires an `origin` remote. | Anything touching auth, user input, secrets, or external data. |
| `/verify`, `/run` | Bundled skills. `/verify` builds and runs the app to confirm a change works against the running app rather than tests or type checks alone; `/run` launches and drives it. `/run-skill-generator` records a reliable build/launch recipe for projects where inference fails (databases, env files, graphical apps). | After implementing and before calling it done. Run the generator once per non-trivial project so later sessions reuse the recipe. |
| `/context all`, `/compact`, `/clear` | See what is filling the window, including which memory files loaded; summarise the conversation; or start a new one. `/compact` frees space without ending the task. | When responses start drifting. Use `/context all` to audit the loaded memory files. |

Local `/code-review` runs in its own context, but `--fix` edits from a background review sit outside your session checkpoints: `/rewind` will not restore them. Commit first if you want a clean diff to revert against; otherwise undo the review's edits with git.

For a large change that decomposes cleanly, `/batch` is the bundled skill that fans independent units out into separate worktrees; keep it for well-separated work, since merging and review are still on you.

**Frontend tip:** generate a visual mock-up first and hand it to the agent along with a UI/UX skill, so it builds against a concrete target instead of guessing.

### 3.2 Guardrails that actually enforce rules

> `CLAUDE.md` / `AGENTS.md` are **guidance, not enforcement**. Anything that must *never* happen belongs in a linter, a CI check, or a hook — and a hook only counts if it fails closed and covers every tool that can take the action.
- **Linters and analyzers.** Turn the AI's repeat mistakes into rules so bad code can't pass.
  - .NET: Roslyn analyzers, `dotnet format --verify-no-changes`
  - Kotlin: Detekt
  - JavaScript/TypeScript: ESLint (or oxlint)
  - SQL: `sqlfluff` for style; a migration linter such as `squawk` for risky PostgreSQL migrations
- **Hooks.** In Claude Code, a `PreToolUse` hook can veto a tool call — for example, block `Edit`/`Write` calls that touch an existing migration file. But hooks fail open by default when they crash or time out: set `"onFailure": "block"` (Claude Code v2.1.295+) and test that failure path. A matcher sees only the tool it names; an `Edit`/`Write` hook does not stop a Bash `sed` or redirect, so cover every write-capable tool, sandbox the agent, and keep CI as the backstop.
- **CI as the final gate.** Build, tests, format check and lint must pass before merge, whoever wrote the code.

### 3.3 Agent harnesses, IDEs and MCP servers
| Tool | What it is | Why it helps |
|---|---|---|
| **[pstack](https://github.com/michael-denyer/pstack-claude)** | An engineering harness and skill stack. The upstream is Lauren Tan's pstack for Cursor; this link is a community port for Claude Code, Codex, Pi, GitHub Copilot, OpenCode and other agents. It pushes disciplined practices such as TDD, verification and review. | Requires concrete evidence before a task is marked "done", with the workflow in skills rather than a long always-on prompt. |
| **[bb](https://getbb.app/)** | An MIT-licensed "agentic IDE" with a plugin architecture. Runs multiple coding agents (Claude Code, Codex, Cursor and others) in one workspace. As of v0.52.0 (Dec 2026) it also has an experimental built-in `bb harness`, off by default. | You shape the editor around your workflow with plugins (or by prompting an agent to change it) instead of adapting to a fixed tool. |
| **[qt-commander](https://github.com/tiefeiyu/qt-commander)** | An MCP server for live Qt 5/6 UI automation. It links or injects an in-process runtime into a QWidget or QML app, exposing the live object tree over local JSON-RPC; the agent can query, act, screenshot and resolve QML source. Verified on Windows and Linux. "Playwright for Qt" is a rough analogy. | A good example of a *targeted* MCP server: it gives the agent eyes on real UI state instead of guessing. |
A setup mentioned in the thread pairs the two: **pstack** as the engineering harness, running inside **bb** as the customisable IDE.

> **MCP hygiene:** unused MCP servers still add tool names, server instructions and attack surface. In current Claude Code, tool search is on by default for supported models: only tool names and server instructions load up front, and full tool schemas are deferred until needed. That cuts the cost that motivated the old rule of thumb, but it is not zero — disable servers you do not use and measure with `/context all`. Where tool search is off or unavailable (older models, some gateways or providers), every schema loads up front. Prefer a CLI when one already does the job.

### 3.4 Planning and specification tools
| Tool | Approach | Notes |
|---|---|---|
| **[Spec Kit](https://github.github.io/spec-kit/)** (GitHub) | A project constitution once, then per feature: `specify → plan → tasks → implement → converge`, with optional clarify, checklist and analyze gates. Implement and converge repeat until the convergence check passes. Shipped as agent skills; the exact invocation spelling depends on the agent. | Agent-agnostic (Copilot, Claude, Codex, Gemini and more), so specs survive switching tools or hitting usage limits. Bug-fixing and idea-assessment extensions ship separately. |
| **[OpenSpec](https://github.com/Fission-AI/OpenSpec)** | Lightweight flow: optional explore, then `propose → apply → archive`, producing proposal, specs, design and tasks as Markdown. The 2.x line ships these as agent skills and replaced the earlier 1.x command names. | Designed for existing codebases as well as new ones. |
| **ADRs + a lean `AGENTS.md`** | Keep the root file short; point to ADRs with plain paths so the agent reads them when relevant. Do not `@`-import them: imports load eagerly. | See section 5. |

### 3.5 Models and plans (community observations)
- **Stronger models (e.g. Claude Opus)** are often reported to need fewer turns on hard problems because they get stuck in fix loops less often. That is a community observation, not a measured comparison.
- **Higher-tier plans (e.g. Claude Max):** some in the "hands-off" camp rely on them because self-refactoring loops consume a lot of usage. Others in the same thread argue that Max can burn usage while producing worse results; treat the plan advice as contested, not settled.
- **Using a second tool** (Claude Code plus Codex or Gemini) is common, either to keep working when one hits a limit or to have a second model review plans and diffs with fresh eyes.

## 4. Two philosophies: Tech Lead vs Product Manager
Both camps try to prevent drift and spaghetti code. They differ on **who owns the code** and **where the guardrails live**.

### 4.1 Human as Tech Lead (strict architecture)
The AI is a fast junior developer. You own the architecture and quality.
- **Principle:** never merge code you don't understand.
- **Workflow:** write specs, ADRs and interface boundaries first. Give the AI small, isolated tasks inside them. Build in thin slices.
- **Verification:** read diffs, write tests before implementation, enforce linters and CI.
- **Best for:** production systems, complex backends, regulated domains, long-lived codebases, anything with database migrations.
- **Trade-off:** slower at the start; needs strong engineering judgement to spot drift early.

### 4.2 Human as Product Manager (outcomes over code)
Code is treated as disposable. You care about behaviour and automated proof.
- **Principle:** review outcomes rather than every line. Define acceptance criteria and make the AI audit and refactor itself, subject to the hard gates below.
- **Workflow:** high-level goals with strict acceptance criteria, plus regular whole-repo refactor passes (find duplicates, merge abstractions, delete dead code).
- **Verification:** end-to-end browser/API tests, runtime checks, and fresh-context reviewer agents testing the live app against user stories. One commenter reported their QA suite growing from a handful to nearly 7,000 checks over 10 months, with runs kept near 20 minutes after two dev-server hardware upgrades — a self-report, not a proven output of this workflow.
- **Hard gates still apply.** Auth, money movement, secrets, deletion and migrations keep a human reviewer and a deterministic CI check even here; a green E2E suite does not prove them safe.
- **Best for:** prototypes, internal tools, solo MVPs, greenfield apps where speed matters most.
- **Trade-off:** often much higher usage cost, and a risk of dead ends when a deep design flaw needs a rewrite that the agent keeps patching around.

### 4.3 Side by side
| Dimension | Tech Lead | Product Manager |
|---|---|---|
| **Human role** | Architect / tech lead | Product manager / QA lead |
| **Code ownership** | Human understands the architecture and key boundaries | Code is treated as a black box, except the high-risk areas covered by the hard gates |
| **Main guardrail** | ADRs, linters, static analysis, diff review | E2E tests, fresh-context reviewer agents, hard gates for high-risk changes |
| **Tech debt** | Addressed up front | Cleaned up periodically |
| **Usage cost** | Tends to be lower (small, focused context) | Tends to be higher (many self-correction loops); not measured |

### 4.4 Where both camps agree
- **Never trust an agent's own "done"** without an independent check.
- **Never let one session run forever** once quality starts slipping.
- **Choose per project, not per person.** Write the chosen mode at the top of the root instruction file so every session knows the rules of the game.

## 5. A lean AGENTS.md with progressive disclosure and ADRs
**Progressive disclosure** means the root file stays short and only *points* to detailed docs, which the agent reads when it touches the relevant area.

**Rule of thumb:** aim for a root file under ~100 lines and split past ~150. That is a deliberately conservative author heuristic, not an official cutoff: current Claude Code guidance targets under 200 lines per `CLAUDE.md` file and skips a file over 4 MiB. Shorter, more specific instructions are followed more reliably.

> **AGENTS.md vs CLAUDE.md:** `AGENTS.md` is the cross-tool default; `CLAUDE.md` is Claude Code's native file. Since Claude Code v2.1.277 it reads `AGENTS.md` natively, but by default only when there is no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in the working directory or above it. (`~/.claude/CLAUDE.md`, managed policy and `.claude/rules/` do not block it.) A `CLAUDE.local.md` is easy to add and will silently stop `AGENTS.md` loading; set **Project instructions** to `claude-md-and-agents-md` via `/config` to read both. For a repo used with several agents, keep one `AGENTS.md` tree and omit `CLAUDE.md`; a one-line `CLAUDE.md` containing `@AGENTS.md` is now a compatibility shim for older Claude Code sessions or for a repo that also needs a `CLAUDE.md`.

### 5.1 How instruction files load

| | Claude Code | Codex |
|---|---|---|
| **At launch** | Project `CLAUDE.md` / `CLAUDE.local.md` files in the working directory and above it — or `AGENTS.md` files when no `CLAUDE.md`-family file is present (v2.1.277+). | Global `~/.codex/AGENTS.md` (or `AGENTS.override.md`), then one instruction file per directory from the git root down to the current directory. |
| **On demand in a subdirectory** | A nested `CLAUDE.md` loads the first time Claude reads, writes or edits another file in its folder. In native `AGENTS.md` mode, a nested `AGENTS.md` loads when Claude opens a file there with Read — unless that directory has a `CLAUDE.md`-family file of its own. | **No.** The chain is built once at startup for the current directory. A nested `AGENTS.md` is read only if it lies on the chain from the repo root to the directory where you launch Codex. |
| **Notes** | `.claude/rules/` supports path-scoped rules via `paths:` frontmatter — useful when rules follow file types such as `*.sql`. | At each level `AGENTS.override.md` beats `AGENTS.md`; `project_doc_fallback_filenames` maps other names. Combined instructions stop at `project_doc_max_bytes` (32 KiB by default). |

Put the rules the agent must know *before* it starts in the root. Scoped files are a bonus with harness-specific loading rules, not a guarantee — Codex in particular will not discover a nested test guide when run from the repo root.

- **Verify, don't assume.** Run `/context all` in a new Claude Code session and read the **Memory files** list. `/memory` opens and edits memory files (including files that do not exist yet) and toggles auto memory; it is not the load audit. For lazy-loaded files, the log line when a file loads, or the `InstructionsLoaded` hook, shows what happened. (A nested `CLAUDE.md` does not appear in the startup Memory files list because it has not loaded yet.)
- **Imports are eager.** `@path` imports inside a memory file are expanded with the importing file, recursively up to four hops, and do not reduce context cost. Only plain path pointers are read on demand. Point at ADRs with plain text; do not `@`-import them into the root.
- **Auto memory is separate.** In local Claude Code sessions it is on by default and loads up to the first 200 lines or 25KB of `MEMORY.md`; `/clear` does not reset it. Check `/memory` if you need a genuinely clean reviewer.

### 5.2 Keeping it from drifting
- **Treat a repeated, checkable mistake as a guardrail signal.** Don't just correct it in chat. It may mean a missing rule, an ambiguous instruction, an obsolete ritual, or a genuinely hard capability limit. Add a line to the relevant ADR or scoped file when judgment is required; if it must *never* happen and a deterministic check can enforce it, add that check outside the model.
- **Prune regularly.** When the root file passes ~150 lines, move detail into an ADR and leave a one-line pointer. Run `/doctor prompt-audit` to find stale or contradictory instruction files.

## 6. Worked example: a PostgreSQL + .NET sample project
A fictional order-tracking API ("**ShopLite**") using .NET, PostgreSQL, Dapper for reads, and Testcontainers for integration tests. Everything here is illustrative.

### 6.1 Repository layout

```text
shoplite/
├── AGENTS.md                         # Lean root index; no CLAUDE.md needed
├── docker-compose.yml                # Local PostgreSQL
├── docs/
│   └── adr/
│       ├── 0000-template.md
│       ├── 0001-layer-boundaries.md
│       ├── 0002-postgres-data-access.md
│       └── 0003-test-strategy.md
├── db/
│   └── migrations/
│       ├── V001__create_orders.sql
│       └── V002__add_orders_customer_index.sql
├── src/
│   ├── ShopLite.Domain/
│   ├── ShopLite.Application/
│   ├── ShopLite.Infrastructure/
│   │   └── AGENTS.md                 # Data-access rules (loading: see 5.1)
│   └── ShopLite.Api/
└── tests/
    ├── AGENTS.md                     # Test conventions (loading: see 5.1)
    ├── ShopLite.UnitTests/
    └── ShopLite.IntegrationTests/
```

> The root `CLAUDE.md` is intentionally absent: with v2.1.277+ Claude Code reads `AGENTS.md` natively, and it loads the scoped `AGENTS.md` files on demand when it opens a file in those folders with Read. Codex does not discover nested files when launched from the repo root — the root's **Read Before Acting** pointers tell it to open them explicitly, or launch Codex from the relevant subtree. Do not add a root `CLAUDE.md` just for Claude Code: by default its presence makes Claude read `CLAUDE.md` instead of the `AGENTS.md` files.

### 6.2 Root `AGENTS.md`

````markdown
# ShopLite: Agent Guide
**Mode:** Tech Lead. Small slices; humans review every diff.
## Build & Verify
- Start DB:          `docker compose up -d postgres`
- Restore:           `dotnet restore`
- Build:             `dotnet build --no-restore`
- Unit tests:        `dotnet test tests/ShopLite.UnitTests`
- Integration tests: `dotnet test tests/ShopLite.IntegrationTests` (needs Docker)
- Format check:      `dotnet format --verify-no-changes`
## Non-Negotiable Rules
1. Dependencies point inward: Api -> Application -> Domain. Domain has no data-access packages.
2. Never edit an applied migration in `db/migrations/`. Add a new, higher-numbered file.
3. No unbounded queries. Every list endpoint is paginated with a capped page size.
4. Done = build passes + relevant tests run. Never change an existing assertion to make a test pass; stop and explain.
## Read Before Acting
- SQL, repositories, migrations -> `docs/adr/0002-postgres-data-access.md` and `src/ShopLite.Infrastructure/AGENTS.md`
- New tests or fixtures         -> `docs/adr/0003-test-strategy.md` and `tests/AGENTS.md`
- Structural changes            -> draft a new ADR from `docs/adr/0000-template.md` first
````

### 6.3 AI-friendly ADR
A normal ADR explains *why*. An AI-friendly ADR adds an **Agent Rules** section saying exactly what to do and avoid.

````markdown
# ADR-0002: PostgreSQL Data Access
- **Status:** Accepted
- **Scope:** `src/ShopLite.Infrastructure/**`, `db/migrations/**`
## Context
Tables use `snake_case`; C# models use `PascalCase`. Early prototypes used per-query aliases,
`SELECT *`, and OFFSET paging on the `orders` table, which caused mapping bugs and slow pages
once the table grew.
## Decision
1. Set `Dapper.DefaultTypeMap.MatchNamesWithUnderscores = true` once at startup.
2. Use keyset (cursor) pagination for growing tables such as `orders`.
   OFFSET is allowed only for small, bounded lists. Max page size: 100.
3. Every keyset query has a matching composite index.
4. Schema changes ship as forward-only SQL migrations.
## Agent Rules
- DO parameterise every value (`@param`); never build SQL with string concatenation.
- DO list columns explicitly; no `SELECT *`.
- DO keep SQL in `*Queries.cs` classes, not inline in services.
- DO create indexes on large existing tables with `CREATE INDEX CONCURRENTLY`
  in its own migration, outside a transaction (and confirm your migration runner supports that).
- DO NOT edit or delete an applied migration.
- DO NOT add a column as `NOT NULL` without a default on a populated table in one step.
````

### 6.4 Migration and query that follow the ADR
`db/migrations/V001__create_orders.sql`

```sql
CREATE TABLE orders (
    id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id  bigint        NOT NULL,
    status       text          NOT NULL CHECK (status IN ('pending', 'paid', 'shipped', 'cancelled')),
    total_amount numeric(12,2) NOT NULL CHECK (total_amount >= 0),
    created_at   timestamptz   NOT NULL DEFAULT now()
);
```
`db/migrations/V002__add_orders_customer_index.sql`

```sql
-- Supports keyset paging: newest orders first, per customer.
-- Run outside a transaction (required for CONCURRENTLY).
CREATE INDEX CONCURRENTLY IF NOT EXISTS ix_orders_customer_created_id
    ON orders (customer_id, created_at DESC, id DESC);
```
`src/ShopLite.Infrastructure/Orders/OrderQueries.cs`

```csharp
internal static class OrderQueries
{
    // Keyset pagination: pass the last row's (created_at, id) from the previous page.
    // The row comparison matches the index order, so PostgreSQL can seek instead of scan.
    public const string ListByCustomer = """
        SELECT id, customer_id, status, total_amount, created_at
        FROM orders
        WHERE customer_id = @CustomerId
          AND (@AfterCreatedAt::timestamptz IS NULL
               OR (created_at, id) < (@AfterCreatedAt, @AfterId))
        ORDER BY created_at DESC, id DESC
        LIMIT @PageSize;
        """;
}
```
`src/ShopLite.Infrastructure/Orders/OrderReadRepository.cs`

```csharp
public sealed class OrderReadRepository(NpgsqlDataSource dataSource) : IOrderReadRepository
{
    private const int MaxPageSize = 100;
    public async Task<IReadOnlyList<OrderDto>> ListByCustomerAsync(
        long customerId, OrderCursor? after, int pageSize, CancellationToken ct)
    {
        await using var conn = await dataSource.OpenConnectionAsync(ct);
        var rows = await conn.QueryAsync<OrderDto>(new CommandDefinition(
            OrderQueries.ListByCustomer,
            new
            {
                CustomerId     = customerId,
                AfterCreatedAt = after?.CreatedAt,
                AfterId        = after?.Id ?? 0L,
                PageSize       = Math.Clamp(pageSize, 1, MaxPageSize)
            },
            cancellationToken: ct));
        return rows.AsList();
    }
}
```

> The `::timestamptz` cast gives the first-page `NULL` parameter a type; without it, Npgsql/Dapper can reject the query with `42P18: could not determine data type of parameter` (see [Dapper #1755](https://github.com/DapperLib/Dapper/issues/1755)). Keep `OrderCursor.CreatedAt` as a `DateTimeOffset` so it maps to `timestamptz`.

### 6.5 Scoped test rules: `tests/AGENTS.md`

````markdown
# Test Conventions
- Naming: `Method_State_ExpectedResult`.
- Unit tests may stub repository interfaces. Real SQL behaviour is tested only in
  `ShopLite.IntegrationTests` against PostgreSQL via Testcontainers (same major version as production).
- Every reproducible bug fix starts with a failing test that reproduces it. For flaky, performance or production-only faults, preserve the trace, seed, log or recorded input that reproduces the failure.
- Paging tests must cover: first page, next page via cursor, last page, and ties on `created_at`.
````

### 6.6 Matching guardrails in CI
One rule, one deterministic check. Each row is a sketch to wire up, not a tested pipeline.

| Rule in the docs | Enforced by |
|---|---|
| Format and style | `dotnet format --verify-no-changes` |
| Risky migrations (missing `CONCURRENTLY`, unsafe `NOT NULL`) | Migration linter, e.g. `squawk db/migrations/*.sql` |
| Applied migrations never edited | CI step failing if any existing file in `db/migrations/` is modified |
| Real SQL works | Integration tests against a PostgreSQL container |

---

## 7. Limitations
- **One thread, one sample.** Most of the experience here comes from the r/ClaudeAI discussion. Its concrete numbers — one commenter's QA suite growing from a handful to nearly 7,000 checks over 10 months, and another's reliance on a high-tier plan for hands-off runs — are self-reported and were not reproduced; the thread also contains disagreement about the plan advice.
- **The tooling sections decay fastest.** Claude Code's `AGENTS.md` loading, `/simplify`, `/code-review`, `/security-review`, `/verify`, `/run`, `/context all`, `.claude/rules/` and hooks were checked against public documentation on 20 Dec 2026 (Claude Code v2.1.277 or later assumed for native `AGENTS.md`). Assume names and defaults have moved; the principle underneath them (a deterministic check beats a prompt instruction) has not.
- **The ShopLite example was never compiled or run.** It shows the shape of a guardrailed repository — layout, ADR, scoped rules, CI mapping — not a working application. Treat the SQL, the C# and the CI table as sketches to adapt; the cursor-parameter cast has not been executed either.
- **Line-count heuristics are heuristics.** "Keep the root file under ~100 lines, split past ~150" is the author's conservative guidance about instruction-following, not a measured threshold or the official target (current Claude Code docs target under 200 lines per `CLAUDE.md`).
- **The two camps are a simplification.** Real teams sit between Tech Lead and Product Manager and slide along that axis per component, per week. The value is naming the mode out loud, not picking a side.
- **Very little here is original.** It is a synthesis; the contribution is the ordering, the worked example and the guardrail hierarchy, not the individual observations.

---

## 8. References
- Reddit thread: [Half a year of AI coding got me nowhere](https://www.reddit.com/r/ClaudeAI/comments/1y1my5l/half_a_year_of_ai_coding_got_me_nowhere/)
- Claude Code: [Commands](https://code.claude.com/docs/en/commands) · [Memory, CLAUDE.md and AGENTS.md](https://code.claude.com/docs/en/memory) · [Skills](https://code.claude.com/docs/en/skills) · [Hooks](https://code.claude.com/docs/en/hooks) · [MCP](https://code.claude.com/docs/en/mcp) · [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local) · [Debug your configuration](https://code.claude.com/docs/en/debug-your-config)
- Codex: [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [pstack-claude](https://github.com/michael-denyer/pstack-claude) · [bb](https://getbb.app/) ([GitHub](https://github.com/get-bb/bb)) · [qt-commander](https://github.com/tiefeiyu/qt-commander)
- [Spec Kit](https://github.github.io/spec-kit/) ([SDD reference](https://github.github.io/spec-kit/reference/agentic-sdd.html)) · [OpenSpec](https://github.com/Fission-AI/OpenSpec)
- [Dapper `DefaultTypeMap`](https://github.com/DapperLib/Dapper/blob/main/Dapper/DefaultTypeMap.cs) · [Dapper nullable-parameter issue #1755](https://github.com/DapperLib/Dapper/issues/1755)

---

## 9. Related reading
- [DeepSeek V4.1 Flash vs Claude Opus 5.5](deepseek-v4.1-flash-vs-opus-5-5.md) — a dated model snapshot and an evaluation protocol, not perpetual routing advice.
- [Verification-First AI Coding](verification-first-ai-coding.md) — how to make "done" checkable instead of trusted.
- [Context Engineering for Coding Agents](context-engineering-for-coding-agents.md) — the budget behind section 5's lean root file.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — what to enforce when a linter is not enough.
- [Asking an Agent for a Code Review](review-requests-for-coding-agents.md) — how to get a second opinion that is worth reading.
- [Multi-Agent Orchestration](multi-agent-orchestration.md) — why one writer is the default, when fan-out pays, and what breaks at merge.
- [All notes](README.md)
