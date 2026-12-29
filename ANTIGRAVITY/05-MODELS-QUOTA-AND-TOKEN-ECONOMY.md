# 05. Models, Plans, Quota & Token Economy

Getting peak quality out of Google Antigravity without burning through your 5-hour/weekly quota or PAYG AI credits comes down to two skills: **routing each task to the right Gemini model + thinking level**, and **keeping your active context high-signal**.

---

## 1. Practical Model & Thinking-Level Routing

*(Model availability and defaults evolve regularly; checked against `https://antigravity.google/docs/models.md` in December 2026; verify there or in **Settings > Models**, called **Models & Usage** in `v2.42`.)*

| Model | Strength Profile | Best Tasks Across Work & Life | Thinking Level Tip |
| :--- | :--- | :--- | :--- |
| **Gemini Neon** | Flagship deep-reasoning model (`Low`, `Medium`, `High` default, `Extra`/`xhigh`); up to `512K` context; paid Pro, Ultra, and Enterprise, not Free or Plus | System architecture, hard debugging, executive strategy, complex financial/hardware math, nuanced editorial critique | `High` for standard complex work; `Extra` (`xhigh`) only for genuinely hard proofs, race conditions, or multi-constraint synthesis |
| **Gemini Carbon** | Frontier general & multimodal intelligence (`Low`, `Medium`, `High`); paid Pro, Ultra, and Enterprise, not Free or Plus | Cross-domain synthesis, long-document/media reasoning, UX/product design, full-stack coding, nuanced writing | `High` for multi-step planning and creation; `Medium` for fast iterative turns |
| **Gemini Helium** | High-speed, high-efficiency execution engine (`Low`, `Medium`, `High` default, `Extra`); up to `512K` context | Rapid coding/editing loops, parallel subagent workers, structured formatting, routine refactors, CLI checklists | Available across all plans; default fast executor inside **Orchestrator** |
| **Gemini Hydrogen** | Broad-availability balanced model (`Low`, `Medium`, `High`, `Extra`) | Everyday drafting, summarization, Q&A, structured extraction, fallback executor workflows | Great steady workhorse when conserving flagship quota |
| **Gemini Argon** | Enterprise-grade frontier model (`Low`, `Medium`, `High`) | Regulated enterprise workloads on **Gemini Enterprise** (Cloud Console / Gemini Platform API) | Pair with org-required hooks and VPC/MCP governance |
| **Orchestrator** | Planner + Executor duo: planner Neon (default), Carbon, Claude Opus 5.5, or Argon (Enterprise only); executor Helium (default), Hydrogen as fallback, Neon, or Claude Sonnet 5.5. Not on Free or Plus | Multi-step implementation runs where strategic planning needs frontier intelligence but file-by-file edits benefit from speed | Ideal default for `/goal` and multi-file builds |
| **Claude Sonnet 5.5 / Claude Opus 5.5** *(partner models)* | Third-party reasoning models offered with thinking enabled | A second opinion from a different model family on plans, reviews, or stubborn bugs | Ultra, Enterprise, and non-trial Pro only; not on Free or Plus |

---

## 2. Account & Quota Guardrails Worth Knowing

- **Personal Google Accounts** (Free, Google AI Plus, Google AI Pro, Google AI Ultra):
  - Baseline quota resets **weekly** on Free/Plus (`Antigravity Starter Quota`) and on both **rolling 5-hour and weekly windows** on paid Pro/Ultra (note: promotional Pro trials have lower limits and fewer models than paid Pro).
  - Check live usage in **Settings > Models & Usage** (App) or `/usage` (CLI). Paid Pro/Ultra personal accounts can toggle **Enable AI credit overages** (Google One AI credits via `/credits`) and configure **Bring Your Own Key (BYOK)** (`GEMINI_API_KEY` from Google AI Studio)—note that **BYOK is supported on Personal Google Accounts only**, never on Workspace, Team, or Gemini Enterprise accounts.
- **Google Workspace: Starter Quota, Team (`Team Standard` / `Team Premium`), & Workspace PAYG**:
  - **Unlicensed Workspace (`Antigravity Starter Quota`)**: Limited starter quota by default unless disabled by admin; no third-party models or consumer credits.
  - **Team Standard & Team Premium (Gemini for business, 1–200 seats)**: Per-user rolling **5-hour and 7-day** Gemini quota windows (**not pooled** across seats; shared across Gemini for business products and Antigravity). **Team Standard** matches ~1x paid Google AI Pro; **Team Premium** provides **5x Team Standard**.
  - **Workspace PAYG & Google Cloud Project PAYG**: Consumption-only per token at API pricing with **no included 5-hour/weekly quota buckets** (Cloud Project PAYG bills Cloud Billing via Vertex AI `aiplatform.googleapis.com` with `roles/aiplatform.user`).
  - **Gemini Enterprise**: Enterprise seat licenses with **pooled** included quotas (or PAYG edition) and centralized governance.
  - **Third-Party Models on Workspace**: Require organization **pay-as-you-go AI credits** enabled by an administrator in the **Gemini Admin Console** (`gemini.admin.google.com`) on a **non-Starter** Workspace edition (unavailable on Business Starter or Enterprise Starter even with PAYG). Never send Workspace users to `one.google.com/ai/credits` or CLI `/credits`.
  - **Surface Compatibility**: Workspace, Team, Cloud PAYG, and Enterprise accounts must use **Antigravity App**, **Antigravity CLI (`agy`)**, or **official IDE extensions** (standalone Antigravity IDE is for personal Google Accounts). Telemetry is disabled automatically on managed Workspace and Cloud/Enterprise accounts.

---

## 3. Twelve Habits That Stretch Quota & Improve Reasoning Accuracy

1. **Keep `AGENTS.md` Lean (`< 160–200` lines)**: Every always-on line is re-sent on *every* turn and subagent invocation. Keep `AGENTS.md` as a crisp router and push deep procedures into `.agents/skills/` (`SKILL.md` + `references/`).
2. **Batch Requests Into Complete Briefs**: One well-structured turn (*"Read `@brief.md` and `@pricing.csv`, check math, and update both the executive memo and pricing table"*) costs a fraction of five piecemeal micro-turns because the conversation history isn't re-sent five times.
3. **Never Dump Raw Mega-Logs Into Chat**: When running builds, tests, FFmpeg renders, or data scripts, summarize output (`--quiet`, `--short`, tail of errors only). Reading 50 lines of failure tail beats 8,000 lines of passing noise.
4. **Delegate Reconnaissance to `research` or `/browser` Subagents**: Let an ephemeral subagent digest huge docs or multi-page websites and return only the verified 20-line extract to your main thread.
5. **Use Cheaper Leaf Models in `run_workflow` Fan-Outs**: When auditing 30 files or extracting 50 paper summaries in parallel, set `model="flash"` or `"flash_lite"` on leaf workers and synthesize results once at the end.
6. **Start Fresh Conversations Between Unrelated Tasks**: Don't reuse a 60-turn debugging conversation to draft a marketing launch email—every turn pays to re-read the old 60 turns of unrelated code!
7. **Run `/compact` at Phase Boundaries**: After finishing Research/Planning, run `/compact` before starting Implementation so dead exploration branches are compressed cleanly.
8. **Use `/btw` for Quick Side Lookups**: Ask tangential questions without bloating the main trajectory.
9. **Scope Media Reads Deliberately**: When inspecting a 60-page PDF, 10-sheet Excel workbook, or 45-minute video, pass explicit page ranges (`StartPage`/`EndPage`), sheet ranges (`VisibleCells`), or time windows/low FPS (`0.2 FPS` + `transcript`) first, then zoom into high resolution only on the exact pages/timestamps that matter.
10. **Gate Scheduled Automations with Pre-Checks**: For high-frequency cron jobs (e.g., polling every 30 minutes), use a lightweight deterministic check or `flash_lite` model so you don't spin up a heavy `pro` conversation when nothing changed.
11. **Write Checkable Acceptance Criteria Upfront**: Clear pass/fail criteria stop costly "almost right, try again" revision spirals.
12. **Persist Lessons via `/learn`**: Solving an environment quirk once and saving it to `.agents/rules/` eliminates paying tokens to rediscover that quirk in future sessions.
