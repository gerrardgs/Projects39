---
name: automation-and-personal-systems
description: "Designs reliable recurring automations, Google Antigravity scheduled tasks (/schedule, /automation, sidecar.json), SOP runbooks, CLI batch pipelines, and portable Second-Brain knowledge bases. Use when automating repetitive busywork, organizing files/notes, or setting up recurring digests and monitors."
---

# Workflow Automation and Second-Brain Systems

Eliminate repetitive manual drudgery across engineering, business operations, creative production, and daily life using deterministic scripts, Antigravity Scheduled Automations, and durable plain-text systems.

## 1. Decide What Should Be Code vs AI vs Human

Apply the **3-Layer Automation Rule**:
1. **Deterministic Script / Formula** (bash, Python, Node, SQL, cron pre-gate): Use for exact math, file renaming, deduplication, schema checks, API polling, and threshold filtering (fast, zero hallucinations, zero LLM tokens).
2. **AI Agent Reasoning** (Antigravity skill / scheduled conversation): Use for unstructured synthesis, classification, drafting, anomaly explanation, and cross-document triage.
3. **Human Approval Gate**: Keep humans in control of irreversible or outward-facing steps (deleting archives, sending external client emails, moving money, publishing).

## 2. Building Antigravity Scheduled Automations (`/automation`)

When setting up recurring background tasks in Google Antigravity (`~/.gemini/config/sidecars/<id>/sidecar.json`):
1. **Timezone-Explicit Cron**: Always prefix `args[0]` with an IANA timezone (`CRON_TZ=Asia/Jakarta 0 8 * * 1-5` for 8:00 AM weekdays).
2. **Self-Contained Prompt & Concrete Deliverable**: State exact input paths/tools, output format, and destination file (or add `"--reuse-conversation"` right after `<cron>` when comparing sequentially against prior runs).
3. **Right-Sized Model**: Use `--model=flash_lite` or `flash` for routine triage/digests; reserve `--model=pro` for deep analytical reports.
4. **Live Dry-Run & Least-Privilege Grants**: Execute the task once interactively first to verify required tools and record narrow `agent_permissions` (`command(gh pr list)`, `read_file(/abs/path)`, never wildcards like `command(*)`).
5. **Explicit Enablement Reminder**: New scheduled automations always start **DISABLED**—surface `<automation-card sidecar-id="<id>"></automation-card>` prominently so the user can review permissions and click **Enable**.

## 3. Idempotent Batch & File Automation Hygiene

- **Dry-Run First**: Every file organizer, bulk renamer, data sync, or cleanup workflow must support a preview/dry-run table showing `Before -> After` counts and sample rows before touching real files.
- **Idempotency**: Running the automation twice on the same day must not create duplicate entries, double-send alerts, or corrupt state (use content hashes, dated ledger keys, or atomic temp-file renames).
- **Backup & Undo Manifest**: Log every moved/transformed item to a dated manifest so any batch run can be reversed cleanly.

## 4. Portable "Forever" Second-Brain Architecture

Organize personal or company knowledge vaults around actionability (inspired by PARA + workspace rules):
- `00_inbox/` (raw captures awaiting weekly triage)
- `01_projects/` (active outcomes with deadlines + local brief)
- `02_areas/` (ongoing responsibilities: finances, health, hiring, brand, ops SOPs)
- `03_resources/` (reference notes, templates, research dossiers)
- `04_archive/` (completed/inactive items with `YYYY-MM` prefix)
- Root `AGENTS.md` + `.agents/skills/` so Antigravity maintains your vault using your exact taxonomy.

- **Practitioner Traps & Fixes (`Cases 10 & 22`)**: New `/automation` sidecars start `DISABLED` (must click **Enable** on `<automation-card>` with `CRON_TZ=`); self-hosted Docker/cron jobs fail silently on unrotated logs and `0-byte` backups—enforce dry-run diff previews, undo manifests, log rotation, and monthly restore tests ([`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 5. Verification Checklist

- [ ] Dry-run preview executed and edge cases (spaces in filenames, empty inputs, network failure) handled safely
- [ ] Automation is idempotent and logs runs/errors cleanly
- [ ] Permissions follow strict least privilege and outward-facing actions require human review
