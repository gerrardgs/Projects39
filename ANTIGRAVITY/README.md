# Google Antigravity Mastery Hub: Universal Tips, Tricks & Playbooks

These playbooks describe project workflows for Google Antigravity. Start with the [client-specific commands](01-SLASH-COMMANDS-AND-SHORTCUTS.md) and the [security checks](06-TROUBLESHOOTING-AND-SAFETY-TRICKS.md). The installed CLI and the desktop App use separate versions.

---

## Playbook Index

| Playbook | What You Master | Best For |
| :--- | :--- | :--- |
| **[01. Slash Commands, `@` Mentions & Shortcuts](01-SLASH-COMMANDS-AND-SHORTCUTS.md)** | Client-specific examples for `/grill-me`, `/plan`, `/goal`, `/boost`, `/swarm`, `/teamwork`, `/browser`, `/schedule`, `/automation`, `/learn`, `/compact`, `/btw`, `@` mentions, and IDE shortcuts (`Tab`, `Cmd+I`) | Planning, task delegation and review |
| **[02. "Forget Coding": Everyday Work & Life Playbooks](02-FORGET-CODING-EVERYDAY-PLAYBOOKS.md)** | Seven non-coding & hybrid workflows: Figma-free interactive mockups, pre-decision interrogation, autonomous browser research, "Forever" Second Brain SOPs, natural-language data/MCP ops, scheduled Mission Control, and creative media mastering | Business, marketing, research, design, editing, mastering, operations, personal life |
| **[03. Multi-Agent & Workflow Orchestration](03-MULTI-AGENT-AND-ORCHESTRATION.md)** | Choosing and combining Single Agent, Subagents (`research`, `browser`, `image-generator`), `/boost`, `/swarm`, `/teamwork`, Python `/run-workflow`, and Git worktrees | Large projects, deep audits, batch processing, parallel execution |
| **[04. Customizations Cookbook](04-CUSTOMIZATIONS-COOKBOOK.md)** | Reviewed guidance and illustrative templates for Rules (`AGENTS.md`, `.agents/rules/`), Skills (`SKILL.md`, `skills.json`, selective vault installs), Plugins (`plugin.json`), Lifecycle Hooks (`hooks.json`), MCP (`mcp_config.json`), and Generative UI (`<agent-embed>`) | Tailoring Antigravity into a domain specialist for you or your team |
| **[05. Models, Plans, Quota & Token Economy](05-MODELS-QUOTA-AND-TOKEN-ECONOMY.md)** | Selecting `Gemini Neon`, `Carbon`, `Helium`, `Hydrogen`, `Argon`, and `Orchestrator`; thinking effort tiers; Personal vs Workspace/Team/PAYG nuances; 12 habits that stretch quota | Maximum reasoning quality per credit and clean long-session accuracy |
| **[06. Troubleshooting, Sandbox & Safety Tricks](06-TROUBLESHOOTING-AND-SAFETY-TRICKS.md)** | Fixing silent rule/plugin drops, paused automations, Knowledge Work layout hiding MCP servers, sandbox approval fatigue, hook loops, and prompt-injection traps | Unblocking fast and running autonomous agents safely |
| **[07. Design Agencies & Production Studios](07-DESIGN-AND-PRODUCTION-STUDIO.md)** | Running UI/UX, brand/print pre-press, 11-folder deterministic media/motion studios (`frame = f(t)`), headless CLI renders (FFmpeg, Blender, Inkscape), and `EVT/DVT/PVT` or live-event production in Antigravity | Designers, creative directors, video/audio producers, hardware & event ops |
| **[08. Advanced APIs, MCP Apps, UI Pills, Themes & Migration](08-ADVANCED-APIS-THEMES-AND-MIGRATION.md)** | Unverified `ConversationService` example, SEP-1865 interactive `ui://` MCP Apps, `sidecar://` & `conversation://` pills, `/theme` JSONC wallpapers, and staged migration from other clients | Power users, plugin authors, team toolsmiths |

---

## 60-Second Cheat Sheet: The 10 Highest-Leverage Antigravity Habits

1. **Interrogate Before Building (`/plan /grill-me`)**: Never throw a vague 2-sentence idea straight into execution. Run `/grill-me` (or `/plan /grill-me <idea>`) so Antigravity interviews you one question at a time with recommended defaults, catches blind spots, and locks a clean Implementation Plan artifact first.
2. **Switch Surfaces by Task**:
   - **Antigravity App (2.0)**: Knowledge work, business/research Mission Control, Scheduled Automations, Generative UI dashboards, **Remote Control**, and Google Workspace/Team accounts.
   - **Antigravity IDE / Extensions**: Hands-on code editing (`Tab` Supercomplete, `Cmd+I` / `Ctrl+I` localized edits, inline visual diffs).
   - **Antigravity CLI (`agy`)**: Lightning-fast terminal sessions, SSH boxes, and quick repo surgeries.
   - **Mobile Companion Apps (Android & iOS) & Remote Control**: Monitor long-running background or remote agent tasks across machines and receive proactive push notifications on completion or blockers.
   - **Python SDK (`google-antigravity`)**: Embedding agents inside automated Python scripts and CI pipelines.
3. **Target Context with `@` Instead of Copy-Pasting**: Type `@` to attach exact files, folders, previous conversations, terminal outputs, rules, or MCP tools. Clean pointers beat giant pasted blobs every time.
4. **Check the browser profile first.** The [App's built-in browser](https://antigravity.google/docs/browser.md) has its own persistent cookies. CLI `/browser` can share a running Chrome profile and its signed-in sessions. Limit access to approved accounts and sites.
5. **Keep Side Questions Out of Main Context (`/btw`)**: Need a quick syntax check, formula sanity check, or vocabulary translation mid-project? Use `/btw` (or a separate quick thread) so tangential detours never pollute your active plan.
6. **Review recurring corrections.** Use [`/learn`](https://antigravity.google/docs/commands/learn.md) to propose a reusable rule or skill. Check the scope, remove private details and [test the revision](../.agents/skills/automation-and-personal-systems/references/ai-workflow-fundamentals.md#evaluate-the-revision) before approving it.
7. **Review community skills before use.** Inspect code, hooks, provenance and requested access. Keep only necessary skills active to reduce context usage.
8. **Pair Every `/goal` Run with an Objective Check**: Autonomous loops shine when given a deterministic stop test—`npm test`, a spreadsheet balance formula, `ffprobe` / `ebur128` loudness measurement, an accessibility scan, or a checklist rubric.
9. **Match Model Tier to Cognitive Load**: Reserve **Gemini Neon** and **Gemini Carbon** (`High`, or `Extra` on Neon where available) for hard architecture, strategy, and subtle debugging; use **Gemini Helium** (or **Orchestrator**) for high-speed execution and parallel subagent fan-out.
10. **Compact Before Context Rots (`/compact`)**: After completing a major milestone in a long thread, run `/compact` (or start a fresh conversation linked via `@` to your plan Artifact) and confirm that key decisions survived summarization.

---

## Surface Comparison Matrix

This orientation table summarizes common workflows. Verify each feature in the [command matrix](https://antigravity.google/docs/slash-commands.md), [model catalog](https://antigravity.google/docs/models.md) and account settings. The CLI and SDK expose different controls from the desktop App.

| Capability | Antigravity App (2.0) | Antigravity IDE | IDE Extensions (VS Code, JetBrains, etc.) | Antigravity CLI (`agy`) | Python SDK |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Chat, Slash Commands & `@` Mentions** | Yes | Yes | Yes | Yes | Programmatic |
| **Artifacts and previews** | Includes Generative UI | Check editor support | Check host IDE | Markdown / files | Verify SDK event support |
| **Scheduled Automations UI** | Automations tab | Use App or eligible Web client | Use App or eligible Web client | `/schedule` in the active conversation | Use an external scheduler |
| **Tab Autocomplete & Supercomplete** | N/A (App is editor-independent) | Native | Native in host IDE | N/A | N/A |
| **Personal Google Account** | Supported | Supported | Supported | Supported | Verify authentication path |
| **Google Workspace / Team / PAYG / Enterprise** | Check plan | Use App, CLI, or Extensions | Check plan | Check plan | Check authentication and policy |

For deep operational procedures across every industry and life domain, pair these playbooks with [`AGENTS.md`](../AGENTS.md), [`.agents/SKILLS.md`](../.agents/SKILLS.md), and [`docs/DOMAIN-AND-LIFE-COVERAGE.md`](../docs/DOMAIN-AND-LIFE-COVERAGE.md).
