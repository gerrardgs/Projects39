# 02. "Forget Coding": Everyday Work, Business, Creative & Life Playbooks

The original credits XDA Developers’ *Forget coding* article as inspiration. Access to that article was unverified during this review. Treat the examples as project suggestions.

Use a dedicated workspace with the files required for the task. Verify access, file support and confidentiality restrictions before importing material.

---

## Playbook 1: Client-Ready Interactive Mockups & Dashboards (Without Opening Figma)

**When to use**: Pitching a client, aligning a team on a product concept, building an executive ROI calculator, creating an educational explainer, or previewing a landing page.

### How to run it
1. **Feed a plain-language brief** (audience, core offer, brand colors/tone, 3–5 key user actions, and real sample copy—no *lorem ipsum*).
2. **Choose your visual output mode**:
   - **Inline or Side-Pane Generative UI**: Ask Antigravity to render a self-contained interactive HTML widget/dashboard Artifact (styled with the built-in allowlisted Tailwind script and theme variables so dark/light mode works automatically).
   - **Full Multi-Page Prototype + Live Browser Check**: Ask the agent to build a zero-dependency responsive HTML/CSS/JS prototype, serve it locally, and inspect mobile (`360px`) and desktop (`1440px`) viewports via `/browser` while generating hero illustrations via the `image-generator` (Nano Banana) subagent.
3. **Iterate like an art director**: Leave plain-English visual edits (*"Tighten hero vertical rhythm by 25%, raise CTA contrast above 7:1, add an interactive pricing toggle for annual billing"*).

### Pro Trick
Ask for **five initial checks** (`default`, `empty`, `loading`, `error`, `mobile narrow`) so stakeholders review how the product actually behaves, not just a static happy-path postcard.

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
A structured interview can expose missing constraints and offer alternative explanations. Review its conclusions against your own evidence.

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
Check the [active browser profile](https://antigravity.google/docs/browser.md). CLI sessions can share Chrome sign-ins, and the built-in App browser retains its separate cookies across restarts. Restrict sites and accounts. Never ask the browser agent to solve CAPTCHAs or bypass paywalls/logins secretly. If an app requires your authenticated session (for example, auditing your own analytics dashboard or CRM), sign in once in the visible browser tab when prompted and let the agent resume in that same tab.

---

## Playbook 4: Build a "Forever" Second Brain & Company Operating System

Use this layout for recurring work such as customer replies, editorial reviews and project handoffs. The [brief and evaluation exercise](../.agents/skills/automation-and-personal-systems/references/ai-workflow-fundamentals.md) shows how to use existing folders, verify access in a new session and trial one change before saving it.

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
Use [`/learn`](https://antigravity.google/docs/commands/learn.md) for reusable, non-sensitive lessons. Review scope and contents before saving a persistent rule or skill.

---

## Playbook 5: Natural-Language Data, Spreadsheets, Docs & Operations Querying (MCP + CLI)

**When to use**: Analyzing sales CSVs/Excel workbooks, querying SQLite/Postgres/BigQuery databases in plain English, auditing PDFs/invoices, or coordinating across Google Drive, Docs, Sheets, Calendar, and Gmail.

### How to run it
- **Local files** — Attach supported formats. Compare worksheet references and formulas with the workbook, and independently calculate critical totals. Use local tools when available. Flag unreadable ranges, unsupported media and missing dependencies.
- **Live services via plugins and MCP** — Check the current catalog for needed integrations. Inspect ownership, requested permissions, source freshness and the active account. Use read-only credentials for analysis and a limited set of approved files.

---

## Playbook 6: Background "Mission Control" for Recurring Busywork (`/schedule` & `/automation`)

**When to use**: Morning briefings, weekly competitor/industry roundups, open PR/issue triage, content calendar audits, dependency/link freshness checks, or recurring personal review prompts.

### How to run it
1. Choose [`/schedule`](https://antigravity.google/docs/commands/schedule.md) for reminders within the current conversation. Set a stop point for repeated reminders. Choose [`/automation`](https://antigravity.google/docs/commands/automation.md) for persistent jobs in the App or eligible Web environment.
2. Specify the cadence, timezone, permitted sources and output destination. For example, a local automation could use `CRON_TZ=Asia/Jakarta 30 8 * * 1-5` for 08:30 on weekdays. Avoid relying on prior chat context, particularly for cloud runs.
3. Review a guided test with narrow permissions. Look for new `/automation` tasks under **Automations → Paused**. Only turn on an approved task. Check the first run and arrange monitoring for failures. Local tasks require the computer to be awake and connected.

---

## Playbook 7: Deterministic Creative, Editorial & Media Mastering Studio

**When to use**: Producing YouTube/Reels/TikTok series, podcasts, music masters, photo batches, or multi-article editorial series without repetitive AI sameness (adapted from **Projects 24 & Projects 29**).

### How to run it
1. Give each creative piece its own numbered folder (`001_topic/`, `002_topic/`) separating `brief`, `research_fact_check`, `script_or_draft`, `storyboard_or_tokens`, `master_exports`, `qc_audit`, and `distribution_copy`.
2. Keep a **`registry.json` or `VARIATION-LEDGER.md`** tracking prior hooks, color palettes, font pairings, pacing structures, and musical keys/BPM so the agent verifies every new installment breaks pattern from your last 2 releases.
3. Run objective CLI mastering checks (`ffprobe` stream inspection, `ffmpeg -nostats -i master.mp4 -map 0:a:0 -af ebur128=peak=true -f null -` for integrated LUFS and true peak on the first audio stream, caption timing check, and WCAG contrast math) before publishing a single frame or audio bounce.
