# Google Antigravity Mastery Hub: Universal Tips, Tricks & Playbooks

Welcome to the **Google Antigravity Playbooks Hub** inside **Projects 39**. While Google Antigravity is renowned as an AI-first software engineering platform, its underlying architecture—**persistent workspace memory, progressive-disclosure skills, autonomous browser agents, multi-agent orchestration, scheduled background sidecars, Generative UI artifacts, and native Model Context Protocol (MCP)**—turns it into a universal operating system for **every domain of work and life**.

---

## Playbook Index

| Playbook | What You Master | Best For |
| :--- | :--- | :--- |
| **[01. Slash Commands, `@` Mentions & Shortcuts](01-SLASH-COMMANDS-AND-SHORTCUTS.md)** | Complete tactical guide to `/grill-me`, `/plan`, `/goal`, `/boost`, `/swarm`, `/teamwork`, `/browser`, `/schedule`, `/automation`, `/learn`, `/compact`, `/btw`, `@` mentions, and IDE shortcuts (`Tab`, `Cmd+I`) | Daily speed, crisp prompting, zero wasted turns |
| **[02. "Forget Coding": Everyday Work & Life Playbooks](02-FORGET-CODING-EVERYDAY-PLAYBOOKS.md)** | Seven non-coding & hybrid workflows: Figma-free interactive mockups, pre-decision interrogation, autonomous browser research, "Forever" Second Brain SOPs, natural-language data/MCP ops, scheduled Mission Control, and creative media mastering | Business, marketing, research, design, editing, mastering, operations, personal life |
| **[03. Multi-Agent & Workflow Orchestration](03-MULTI-AGENT-AND-ORCHESTRATION.md)** | Choosing and combining Single Agent, Subagents (`research`, `browser`, `image-generator`), `/boost`, `/swarm`, `/teamwork`, dynamic Python `run_workflow`, and Git worktrees | Large projects, deep audits, batch processing, parallel execution |
| **[04. Customizations Cookbook](04-CUSTOMIZATIONS-COOKBOOK.md)** | Production blueprints for Rules (`AGENTS.md`, `.agents/rules/`), Skills (`SKILL.md`, `skills.json`, selective vault installs), Plugins (`plugin.json`), Lifecycle Hooks (`hooks.json`), MCP (`mcp_config.json`), and Generative UI (`<agent-embed>`) | Tailoring Antigravity into a domain specialist for you or your team |
| **[05. Models, Plans, Quota & Token Economy](05-MODELS-QUOTA-AND-TOKEN-ECONOMY.md)** | Selecting `Gemini Neon`, `Carbon`, `Helium`, `Hydrogen`, `Argon`, and `Orchestrator`; thinking effort tiers; Personal vs Workspace/Team/PAYG nuances; 12 habits that stretch quota | Maximum reasoning quality per credit and clean long-session accuracy |
| **[06. Troubleshooting, Sandbox & Safety Tricks](06-TROUBLESHOOTING-AND-SAFETY-TRICKS.md)** | Fixing silent rule/plugin drops, `DISABLED` scheduled automations, Knowledge Work layout hiding MCP servers, sandbox approval fatigue, hook loops, and prompt-injection traps | Unblocking fast and running autonomous agents safely |
| **[07. Design Agencies & Production Studios](07-DESIGN-AND-PRODUCTION-STUDIO.md)** | Running UI/UX, brand/print pre-press, 11-folder deterministic media/motion studios (`frame = f(t)`), headless CLI renders (FFmpeg, Blender, Inkscape), and `EVT/DVT/PVT` or live-event production in Antigravity | Designers, creative directors, video/audio producers, hardware & event ops |
| **[08. Advanced APIs, MCP Apps, UI Pills, Themes & Migration](08-ADVANCED-APIS-THEMES-AND-MIGRATION.md)** | Programmatic `ConversationService` Connect HTTP+JSON API, SEP-1865 interactive `ui://` MCP Apps, `sidecar://` & `conversation://` pills, `/theme` JSONC wallpapers, and 1-step Claude/Codex/Cursor/Gemini CLI migration | Power users, plugin authors, team toolsmiths |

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
4. **Delegate Web Legwork to `/browser` & Scoped Browser "Add to Chat"**: Point the browser subagent (running in an isolated cookie/certificate profile separate from your personal Chrome) at live URLs, localhost previews, competitor funnels, or vendor pricing pages—or use the built-in **Browser Picker -> Add to Chat** to pipe rendered page context straight into your active thread.
5. **Keep Side Questions Out of Main Context (`/btw`)**: Need a quick syntax check, formula sanity check, or vocabulary translation mid-project? Use `/btw` (or a separate quick thread) so tangential detours never pollute your active plan.
6. **Turn Repeated Corrections into Permanent Memory (`/learn`)**: Whenever you correct the agent twice on brand voice, coding style, formatting, or domain constraints, run `/learn` to crystallize that preference into `.agents/rules/` or `.agents/skills/`.
7. **Install Community Skills Selectively, Never All at Once**: Repositories like [`rmyndharis/antigravity-skills`](https://github.com/rmyndharis/antigravity-skills) offer 300+ specialized skills, but installing all 300 globally bloats startup descriptions. Install only the 5–20 skills your workspace actually uses (`npx @rmyndharis/antigravity-skills search <topic>` -> `install <skill>`).
8. **Pair Every `/goal` Run with an Objective Check**: Autonomous loops shine when given a deterministic stop test—`npm test`, a spreadsheet balance formula, `ffprobe` / `ebur128` loudness measurement, an accessibility scan, or a checklist rubric.
9. **Match Model Tier to Cognitive Load**: Reserve **Gemini Neon** and **Gemini Carbon** (`High`/`Extra`) for hard architecture, strategy, and subtle debugging; use **Gemini Helium** (or **Orchestrator**) for high-speed execution and parallel subagent fan-out.
10. **Compact Before Context Rots (`/compact`)**: After completing a major milestone in a long thread, run `/compact` (or start a fresh conversation linked via `@` to your plan Artifact) so the model never suffers "lost-in-the-middle" degradation.

---

## Surface Comparison Matrix

| Capability | Antigravity App (2.0) | Antigravity IDE | IDE Extensions (VS Code, JetBrains, etc.) | Antigravity CLI (`agy`) | Python SDK |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Chat, Slash Commands & `@` Mentions** | Yes | Yes | Yes | Yes | Programmatic |
| **Artifacts & Inline Generative UI** | Full native canvas + side pane | Editor + panel | Host IDE panel | Markdown / files | Streamed events |
| **Scheduled Automations UI** | Built-in Scheduled Tasks tab | Via App / config | Via App / config | `/schedule` + config | Python schedulers |
| **Tab Autocomplete & Supercomplete** | N/A (App is editor-independent) | Native | Native in host IDE | N/A | N/A |
| **Personal Google Account** | Supported | Supported | Supported | Supported | API key / Auth |
| **Google Workspace / Team / PAYG / Enterprise** | Supported | Use App, CLI, or Extensions | Supported | Supported | Supported |

For deep operational procedures across every industry and life domain, pair these playbooks with [`AGENTS.md`](../AGENTS.md), [`.agents/SKILLS.md`](../.agents/SKILLS.md), and [`docs/DOMAIN-AND-LIFE-COVERAGE.md`](../docs/DOMAIN-AND-LIFE-COVERAGE.md).
