---
name: automation-and-personal-systems
description: "Designs reliable recurring automations, Google Antigravity scheduled tasks (/schedule, /automation, sidecar.json), SOP runbooks, CLI batch pipelines, and portable Second-Brain knowledge bases. Use for draft-only automation, n8n, Make, Zapier and specialist handoffs, or when writing AI briefs, testing skill revisions, automating repetitive busywork, organizing files/notes, or setting up recurring digests and monitors."
---

# Workflow Automation and Second-Brain Systems

Eliminate repetitive manual drudgery across engineering, business operations, creative production, and daily life using deterministic scripts, Antigravity Scheduled Automations, and durable plain-text systems.

## 1. Decide What Should Be Code vs AI vs Human

Apply the **3-Layer Automation Rule**:
1. **Deterministic Script / Formula** (bash, Python, Node, SQL, cron pre-gate): Use for exact math, file renaming, deduplication, schema checks, API polling, and threshold filtering (test the implementation and inputs).
2. **AI Agent Reasoning** (Antigravity skill / scheduled conversation): Use for unstructured synthesis, classification, drafting, anomaly explanation, and cross-document triage.
3. **Human Approval Gate**: Keep humans in control of irreversible or outward-facing steps (deleting archives, sending external client emails, moving money, publishing).

Start with the [automation lab](references/automation-and-migration-lab.md) for n8n, Make, Zapier or a draft from a chat message. Define the event identity, hold conditions and approver. Test an exact retry and a conflicting retry. Keep real sends disconnected during exercises.

## 2. Building Antigravity Scheduled Automations (`/automation`)

Use [`/schedule`](https://antigravity.google/docs/commands/schedule.md) for the active conversation and [`/automation`](https://antigravity.google/docs/commands/automation.md) for persistent work.

1. Specify the time zone and inspect the next execution time, for example weekdays at 08:00 Asia/Jakarta.
2. Describe input paths, output destination, duplicate handling and the owner of failures.
3. Choose a supported model and verify cost and host availability in the installed client.
4. Test on harmless data with only the permissions required. Keep external actions out of the preview.
5. New persistent tasks appear under **Paused**. Show the user how to review permissions and turn on the task. Confirm the first scheduled result separately.

## 3. Idempotent Batch & File Automation Hygiene

For event-driven workflows, replay a synthetic event, then simulate a timeout immediately after the mock destination accepts it. Reconcile by event ID before retrying. Check the destination for duplicate records even if the run log reports success.

- **Dry-Run First**: Every file organizer, bulk renamer, data sync, or cleanup workflow must support a preview/dry-run table showing `Before -> After` counts and sample rows before touching real files.
- **Idempotency**: Running the automation twice on the same day must not create duplicate entries, double-send alerts, or corrupt state (use content hashes, dated ledger keys, or atomic temp-file renames).
- **Backup & Undo Manifest**: Log every moved/transformed item to a dated manifest so any batch run can be reversed cleanly.

## 4. Project memory across sessions

Use [AI workflow fundamentals](references/ai-workflow-fundamentals.md) for a five-part brief, portable notes, approved corrections and pass/fail cases. Run the process manually before deciding whether to schedule it.

For a cross-session handoff, agree on what may persist. Keep the decision, scope, evidence pointer, next step and review date. Exclude raw conversations and secrets. Verify retrieval in the intended workspace and check that an expired decision no longer drives new work.

Organize personal or company knowledge vaults around actionability (inspired by PARA + workspace rules):
- `00_inbox/` (raw captures awaiting weekly triage)
- `01_projects/` (active outcomes with deadlines + local brief)
- `02_areas/` (ongoing responsibilities: finances, health, hiring, brand, ops SOPs)
- `03_resources/` (reference notes, templates, research dossiers)
- `04_archive/` (completed/inactive items with `YYYY-MM` prefix)
- Use the existing `AGENTS.md` and `.agents/skills/` when supported. Verify which notes the client can read and which actions it can take.

- **Practitioner Traps & Fixes (`Cases 10 & 22`)**: Check the Paused list and the intended time zone; self-hosted Docker/cron jobs fail silently on unrotated logs and `0-byte` backups—enforce dry-run diff previews, undo manifests, log rotation, and monthly restore tests ([`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 5. Verification Checklist

- [ ] Dry-run preview executed and edge cases (spaces in filenames, empty inputs, network failure) handled safely
- [ ] Automation is idempotent and logs runs/errors cleanly
- [ ] Permissions follow strict least privilege and outward-facing actions require human review
