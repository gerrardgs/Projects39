# 05. Models, Plans, Quota & Token Economy

Check the model picker, billing source and usage panel before delegating expensive work. The task recommendations below are project preferences. Actual cost and performance depend on workload and account settings.

---

## 1. Practical Model & Thinking-Level Routing

The [Google model catalog](https://antigravity.google/docs/models.md) was checked on 29 December 2026. Availability depends on plan, rollout, administrator settings, client and region. Eligible premium-device trials may qualify for frontier Gemini models. Verify the active account before planning work.

| Model | Strength Profile | Best Tasks Across Work & Life | Thinking Level Tip |
| :--- | :--- | :--- | :--- |
| **Gemini Neon** | Flagship deep-reasoning model (`Low`, `Medium`, `High` default, `Extra`/`xhigh`); paid Pro, Ultra, and Enterprise, not Free or Plus | System architecture, hard debugging, executive strategy, complex financial/hardware math, nuanced editorial critique | `High` for standard complex work; `Extra` (`xhigh`) only for genuinely hard proofs, race conditions, or multi-constraint synthesis |
| **Gemini Carbon** | Frontier general & multimodal intelligence (`Low`, `Medium`, `High`); paid Pro, Ultra, and Enterprise, not Free or Plus | Cross-domain synthesis, long-document/media reasoning, UX/product design, full-stack coding, nuanced writing | `High` for multi-step planning and creation; `Medium` for fast iterative turns |
| **Gemini Helium** | High-speed, high-efficiency execution engine (`Low`, `Medium`, `High` default, `Extra`) | Rapid coding/editing loops, parallel subagent workers, structured formatting, routine refactors, CLI checklists | Available across all plans; default fast executor inside **Orchestrator** |
| **Gemini Hydrogen** | Broad-availability balanced model (`Low`, `Medium`, `High`, `Extra`) | Everyday drafting, summarization, Q&A, structured extraction, fallback executor workflows | Great steady workhorse when conserving flagship quota |
| **Gemini Argon** | Enterprise-grade frontier model (`Low`, `Medium`, `High`) | Eligible enterprise workloads on **Gemini Enterprise** (Cloud Console / Gemini Platform API) | Verify required regional, privacy and network controls for your plan |
| **Orchestrator** | Planner + Executor duo: planner Neon (default), Carbon, Claude Opus 5.5, or Argon (Enterprise only); executor Helium (default), Hydrogen as fallback, Neon, or Claude Sonnet 5.5. Not on Free or Plus | Multi-step implementation runs where strategic planning needs frontier intelligence but file-by-file edits benefit from speed | Ideal default for `/goal` and multi-file builds |
| **Claude Sonnet 5.5 / Claude Opus 5.5** *(partner models)* | Third-party reasoning models offered with thinking enabled | A second opinion from a different model family on plans, reviews, or stubborn bugs | Paid Pro and Ultra on personal plans. Business access requires a separate entitlement and administrative approval |

---

## 2. Quotas, credits and billing

- [Personal plans](https://antigravity.google/docs/plans.md) — Free and Plus have weekly limits. Paid Pro and Ultra have five-hour and weekly limits. Paid overages can consume credits automatically when enabled. Check **Settings → Usage**, `/usage` or `agy usage` before a large run.
- [Gemini Team](https://antigravity.google/docs/teams.md) — Standard and Premium offer per-user quota shared with Gemini agent, for eligible teams with up to 200 seats. Google advertises a 5× usage tier for Premium. Estimate usage from the active subscription.
- [Google Workspace](https://antigravity.google/docs/workspace.md) — A standard Workspace subscription alone does not automatically include Antigravity usage. Check for a Team seat, an eligible pay-as-you-go configuration or a separate Cloud plan. Third-party models depend on administrator configuration and funding. Check the work account's billing console.
- [Gemini Enterprise](https://antigravity.google/docs/enterprise.md) — Standard and Plus have a rolling seven-day pool across seats for first-party Gemini models. Pay-as-you-go consumption is metered separately.
- [API billing](https://antigravity.google/docs/pay-as-you-go.md) — A personal Gemini API key is a separate billing path on supported clients. Desktop App support is restricted to local chats with personal accounts. Verify CLI, SDK and Cloud account rules separately before using keys. Never paste credentials in chat or commit them.
- For work accounts, verify the supported client. The standalone IDE is for personal accounts. Organization restrictions may also limit remote agents, browser access and telemetry.

---

## 3. Twelve Habits That Stretch Quota & Improve Reasoning Accuracy

1. **Keep `AGENTS.md` Lean (`< 160–200` lines)**: Active rules occupy prompt space. Check the actual context footprint and any demotion to pointers. Keep `AGENTS.md` as a crisp router and push deep procedures into `.agents/skills/` (`SKILL.md` + `references/`).
2. **Batch Requests Into Complete Briefs**: One well-structured turn (*"Read `@brief.md` and `@pricing.csv`, check math, and update both the executive memo and pricing table"*) can reduce repeated context. Measure the effect using usage data.
3. **Never Dump Raw Mega-Logs Into Chat**: When running builds, tests, FFmpeg renders, or data scripts, summarize output (`--quiet`, `--short`, tail of errors only). Reading 50 lines of failure tail beats 8,000 lines of passing noise.
4. **Delegate Reconnaissance to `research` or `/browser` Subagents**: Let an ephemeral subagent digest huge docs or multi-page websites and return only the verified 20-line extract to your main thread.
5. **Check cost before using `/run-workflow`**: When auditing 30 files or extracting 50 paper summaries in parallel, set `model="flash"` or `"flash_lite"` on leaf workers and synthesize results once at the end.
6. **Start Fresh Conversations Between Unrelated Tasks**: Don't reuse a 60-turn debugging conversation to draft a marketing launch email. Check what context was retained or summarized.
7. **Run `/compact` at Phase Boundaries**: After finishing Research/Planning, run `/compact` before starting Implementation so dead exploration branches are compressed cleanly.
8. **Use `/btw` for Quick Side Lookups**: Ask tangential questions without bloating the main trajectory.
9. **Scope Media Reads Deliberately**: When inspecting a 60-page PDF, 10-sheet Excel workbook, or 45-minute video, pass explicit page ranges (`StartPage`/`EndPage`), sheet ranges (`VisibleCells`), or time windows/low FPS (`0.2 FPS` + `transcript`) first, then zoom into high resolution only on the exact pages/timestamps that matter.
10. **Gate Scheduled Automations with Pre-Checks**: For high-frequency cron jobs (e.g., polling every 30 minutes), use a lightweight deterministic check or `flash_lite` model so you don't spin up a heavy `pro` conversation when nothing changed.
11. **Write Checkable Acceptance Criteria Upfront**: Clear pass/fail criteria stop costly "almost right, try again" revision spirals.
12. **Keep useful lessons small.** Use [`/learn`](https://antigravity.google/docs/commands/learn.md) to propose a reusable fix. Verify it in a fresh session and weigh the time saved against the cost of loading and maintaining the instructions.
