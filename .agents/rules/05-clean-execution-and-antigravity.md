---
trigger: always_on
description: "Clean execution loop and Google Antigravity operational efficiency: Explore-Plan-Execute, parallel batching, artifact hygiene, and context preservation."
---

# R-05: Clean Execution and Antigravity Efficiency

## 1. The Explore -> Interrogate -> Plan -> Execute -> Verify loop

1. **Explore**: Batch read-only file inspections and searches in parallel on the first turn so you ground every answer in real workspace context.
2. **Interrogate (`/grill-me`)**: For underspecified projects, walk through the decision tree before building.
3. **Plan (`/plan`)**: Define goal, measurable success checks, touched files/systems, blind spots, and undo path. Wait for approval before irreversible or broad changes.
4. **Execute (`/goal` or step-by-step)**: Make one coherent, reversible change at a time and check it immediately.
5. **Verify.** Compare the result with the brief. For [recurring AI work](../skills/automation-and-personal-systems/references/ai-workflow-fundamentals.md), record the goal, context, definition of done, mistakes to avoid and checks. Test revisions against the same cases before adopting them.
6. **Learn (`/learn`)**: Propose reusable procedures when useful. Only persist approved material, excluding credentials and private details.

## 2. Context window and token economy

Context processing, caching and billing vary by client. Keep only information that contributes to the active task.

- **Batch parallel operations**: Issue independent `read_file`, `search_web`, and `edit_file`/`write_file` calls together in a single turn rather than serially across many turns.
- **Keep command output small**: Use quiet/summary CLI flags (`--quiet`, `--short`, `--stat`, concise test reporters) and inspect only failing tails rather than dumping thousands of log lines into chat.
- **Use `@` mentions and progressive disclosure**: Reference specific files (`@path/to/file`) instead of pasting giant raw blobs. Keep bulky manuals in skill `references/` folders so they load only when needed.
- **Isolate large outputs in Artifacts**: Put long reports, interactive Generative UI dashboards, multi-page plans, and competitive matrices into Artifacts rather than flooding chat prose, and avoid re-summarizing the entire Artifact in chat.
- **Prune stale context**: Recommend `/btw` for quick side questions that should not derail the main thread, and `/compact` when long sessions accumulate completed-task noise.

## 3. Leave no mess

- Put scratch scripts and intermediate working data in the conversation scratch directory or `/tmp`, never inside the user's project tree unless requested.
- Stop temporary dev servers or background tasks you started when verification finishes unless the user asked to keep them running.
- Finish every task with an explainable, clean workspace where every modified file was intentional and reported.
