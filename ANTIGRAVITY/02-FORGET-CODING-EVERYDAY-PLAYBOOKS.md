# 02. "Forget Coding": Everyday Work, Business, Creative & Life Playbooks

Inspired by non-coding power workflows pioneered across the Antigravity community (including XDA Developers' *"Forget coding: unique ways to use Google Antigravity to get the best out of it"*) and expanded across business, marketing, editorial, media mastering, hardware, and personal life systems.

You do not need to write software to get 10x leverage from Google Antigravity. Any folder on your computer containing notes, spreadsheets, PDFs, scripts, media files, or Markdown SOPs becomes an intelligent workspace the moment you open it in the **Antigravity App**.

---

## Playbook 1: Client-Ready Interactive Mockups & Dashboards (Without Opening Figma)

**When to use**: Pitching a client, aligning a team on a product concept, building an executive ROI calculator, creating an educational explainer, or previewing a landing page in 10 minutes instead of 2 days.

### How to run it
1. **Feed a plain-language brief** (audience, core offer, brand colors/tone, 3–5 key user actions, and real sample copy—no *lorem ipsum*).
2. **Choose your visual output mode**:
   - **Inline or Side-Pane Generative UI**: Ask Antigravity to render a self-contained interactive HTML widget/dashboard Artifact (styled with the built-in allowlisted Tailwind script and theme variables so dark/light mode works automatically).
   - **Full Multi-Page Prototype + Live Browser Check**: Ask the agent to build a zero-dependency responsive HTML/CSS/JS prototype, serve it locally, and inspect mobile (`360px`) and desktop (`1440px`) viewports via `/browser` while generating hero illustrations via the `image-generator` (Nano Banana) subagent.
3. **Iterate like an art director**: Leave plain-English visual edits (*"Tighten hero vertical rhythm by 25%, raise CTA contrast above 7:1, add an interactive pricing toggle for annual billing"*).

### Pro Trick
Ask for **all 5 real-world states** upfront (`default`, `empty`, `loading`, `error`, `mobile narrow`) so stakeholders review how the product actually behaves, not just a static happy-path postcard.

---

## Playbook 2: Pre-Decision & Pre-Project "Interrogation" (`/grill-me`)

**When to use**: Stress-testing a startup idea, pricing change, marketing launch, hiring plan, hardware build, thesis outline, salary negotiation, relocation, or major purchase *before* spending money or weeks of effort.

### How to run it
```text
/grill-me I am planning to <describe business, creative, technical, or life plan>.
My budget/timeline is <X>, and success looks like <Y>.
Act as a skeptical domain veteran: interrogate my hidden assumptions, unit economics,
operational bottlenecks, downside risks, and simpler alternatives one question at a time
before drafting our final decision memo and execution plan.
```

### Why it beats standard AI chat
Standard chat prompts encourage LLMs to flatter half-baked ideas and immediately generate 2,000 words of generic validation. `/grill-me` flips the dynamic: the agent cross-examines *you* first, exposes fatal contradictions early, and writes a plan grounded in your real constraints.

---

## Playbook 3: Autonomous Browser Research & Competitive Intelligence (`/browser`)

**When to use**: Competitor onboarding/pricing teardowns, vendor and SaaS procurement matrices, real-estate/travel/equipment comparisons, grant/RFP tracking, or content gap audits—without drowning in 30 open browser tabs.

### How to run it
1. Invoke `/browser` with a **clear target list, extraction schema, and completion condition**:
   ```text
   /browser Visit <URL 1>, <URL 2>, and <URL 3>. For each site, navigate their public
   pricing, onboarding flow, and FAQ/terms pages. Extract exact tier prices, free-trial
   limits, enterprise gates, headline positioning, and UX friction points into a single
   comparison Artifact table. Flag anything gated or unreachable instead of guessing.
   ```
2. Review the resulting **Artifact**: Every claim stays neatly isolated in a structured, linkable document ready for team review or executive slides.

### Pro Trick
Never ask the browser agent to solve CAPTCHAs or bypass paywalls/logins secretly. If an app requires your authenticated session (for example, auditing your own analytics dashboard or CRM), sign in once in the visible browser tab when prompted and let the agent resume in that same tab.

---

## Playbook 4: Build a "Forever" Second Brain & Company Operating System

**When to use**: Stopping AI amnesia across sessions for company SOPs, brand voice guides, editorial stylebooks, client dossiers, study vaults, household manuals, or personal decision journals.

### How to set up a non-coding Knowledge Workspace
Create a plain folder (for example, `~/CompanyOS` or `~/LifeOS`) and organize it cleanly:
```text
MyWorkspace/
├── AGENTS.md                 # Your standing priorities, tone, glossary & safety rules
├── .agents/
│   ├── rules/                # Always-on brand voice, formatting, and domain constraints
│   └── skills/               # Step-by-step SOPs (client-onboarding, weekly-review, etc.)
├── 01_context/               # Brand guide, ICP profiles, personal goals, active budgets
├── 02_projects/              # One subfolder per active campaign, client, or life project
└── 03_archive/               # Completed deliverables and dated decision logs
```
Every time you refine a workflow in chat, run **`/learn`** so your workspace compounds in intelligence week after week.

---

## Playbook 5: Natural-Language Data, Spreadsheets, Docs & Operations Querying (MCP + CLI)

**When to use**: Analyzing sales CSVs/Excel workbooks, querying SQLite/Postgres/BigQuery databases in plain English, auditing PDFs/invoices, or coordinating across Google Drive, Docs, Sheets, Calendar, and Gmail.

### How to run it
- **Local files (zero setup)**: Drop or `@`-mention `.xlsx`, `.csv`, `.pdf`, `.docx`, `.json`, or `.mp4`/`.mp3` files directly. Antigravity reads spreadsheets (values, formulas, visual sheets), multi-page documents, audio, and video natively, and can run local Python/SQLite checks in the sandbox to verify exact totals without mental-math errors.
- **Live services via Plugins & MCP**: Open **Plugins -> Marketplace** in the Antigravity App to connect official integrations (Google Drive, Google Sheets, Google Docs, GitHub, Notion, Linear, Figma, Canva, Supabase, Stripe, BigQuery/Cloud databases) and query live operational reality in plain English using **read-only** database roles for analytics safety.

---

## Playbook 6: Background "Mission Control" for Recurring Busywork (`/schedule` & `/automation`)

**When to use**: Morning briefings, weekly competitor/industry roundups, open PR/issue triage, content calendar audits, dependency/link freshness checks, or recurring personal review prompts.

### How to run it
1. Run **`/automation`** (or `/schedule`) and define:
   - **Cadence & Timezone**: e.g., Weekdays at `8:30 AM` (`CRON_TZ=Asia/Jakarta 30 8 * * 1-5`).
   - **Self-contained prompt + concrete deliverable**: State exact sources to check and where to write the summary (or `--reuse-conversation` to compare against yesterday's run).
2. **Do a live test run first** so Antigravity records narrow, verified `agent_permissions` (never wildcards).
3. **Click `Enable` on the Automation Card**: All newly created scheduled automations start **DISABLED** by design until you explicitly enable them.

---

## Playbook 7: Deterministic Creative, Editorial & Media Mastering Studio

**When to use**: Producing YouTube/Reels/TikTok series, podcasts, music masters, photo batches, or multi-article editorial series without repetitive AI sameness (adapted from **Projects 24 & Projects 29**).

### How to run it
1. Give each creative piece its own numbered folder (`001_topic/`, `002_topic/`) separating `brief`, `research_fact_check`, `script_or_draft`, `storyboard_or_tokens`, `master_exports`, `qc_audit`, and `distribution_copy`.
2. Keep a **`registry.json` or `VARIATION-LEDGER.md`** tracking prior hooks, color palettes, font pairings, pacing structures, and musical keys/BPM so the agent verifies every new installment breaks pattern from your last 2 releases.
3. Run objective CLI mastering checks (`ffprobe` stream inspection, `ffmpeg -af ebur128` integrated LUFS & true-peak dBTP check, caption timing check, and WCAG contrast math) before publishing a single frame or audio bounce.
