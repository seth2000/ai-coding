"Half a year of AI coding got me nowhere."

That one r/ClaudeAI post drew hundreds of replies from developers building real software with AI agents.

I read the thread, separated reproducible practices from anecdotes, and rewrote the lessons as a practical guide. The short version 👇

❌ WHY AI PROJECTS STALL

→ Big-bang design: generating the whole app on day one
→ Vague prompts like "continue development" with no spec or acceptance checks
→ Re-prompting the same failed fix without bringing new evidence
→ Bolting on features without refactoring
→ Trusting AI-written tests that pass but test nothing real
→ One endless chat until instructions get lost in the context

✅ WHAT EXPERIENCED BUILDERS DO

1️⃣ Build thin vertical slices — finish and verify one feature before the next
2️⃣ Two attempts without new information? Stop re-prompting. Revert to a clean state and change strategy: find the root cause, add context, or escalate
3️⃣ Separate writing from checking: pin the acceptance checks outside the agent's write scope, then get a fresh-context review
4️⃣ Keep short, human-owned docs: a lean spec + Architecture Decision Records (ADRs)
5️⃣ Start fresh sessions when a task ends or quality slips

🧭 TWO DEFAULT MODES — NOT A PERSONALITY TEST

👷 Human as Tech Lead
The AI is a fast junior dev. You retain architectural and merge accountability. Best for production systems.

📋 Human as Product Manager
Code is disposable. You prove outcomes with automated tests. One commenter *reported* growing nearly 7,000 QA tests over 10 months — an anecdote, not a guarantee. Even this mode needs human gates for auth, money, secrets, migrations and data deletion. Best for prototypes and MVPs — but expensive in usage.

Both modes agree: never trust an agent's own "done" ✋
Most real teams move between them depending on blast radius.

🛠️ TOOLS WORTH A LOOK

• Claude Code's /simplify for cleanup (it does not look for correctness bugs) and /code-review for defects
• pstack: an engineering harness that requires evidence before "done"
• bb: an open-source agentic IDE you customise with plugins
• Spec Kit and OpenSpec for spec-driven development
• Targeted MCP servers only — unused ones still add tool names, instructions and attack surface

💡 MY FAVOURITE INSIGHT

CLAUDE.md and AGENTS.md files are guidance, not enforcement.

I keep the root file under ~100 lines — a deliberately strict personal heuristic; official Claude Code guidance now targets under 200 — and point to ADRs the agent reads when sent there.

If a rule must NEVER be broken, put it in a linter, a CI check or a hook.

A repeatable, checkable AI mistake is a signal that a guardrail may be missing. Audit old scaffolding too: some rules only compensate for yesterday's model. 🔒

The full guide includes an illustrative, **uncompiled** .NET + PostgreSQL walk-through — an AGENTS.md, an AI-friendly ADR, keyset pagination and CI guardrails:
🔗 https://github.com/seth2000/ai-coding

Where do you draw the line between the two modes — and does it match the blast radius of the change? 👇

#AI #SoftwareEngineering #ClaudeCode #AICoding #DotNet
