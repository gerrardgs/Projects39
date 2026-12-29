---
trigger: model_decision
description: "Activate when advising on or configuring Google Antigravity features, models, slash commands, subagents, workflows, scheduled automations, plugins, hooks, Generative UI, or MCP servers."
---

# R-06: Google Antigravity Platform Mastery

Read the matching playbook in [`ANTIGRAVITY/README.md`](../../ANTIGRAVITY/README.md) whenever configuring or teaching Antigravity workflows.

## 1. Pick the right surface

- **Antigravity App (2.0)**: Best for non-coding knowledge work, multi-project Mission Control, Scheduled Automations, Artifacts, Generative UI dashboards, and Workspace/Team/Enterprise accounts.
- **Antigravity IDE & Extensions**: Best for interactive software engineering (`Tab` Supercomplete, `Cmd+I`/`Ctrl+I` inline edits, Code Lenses, visual diffs). Note: Workspace/Team/PAYG/Enterprise accounts use the App, CLI, or official IDE extensions rather than standalone Antigravity IDE.
- **Antigravity CLI (`agy`)**: Best for fast terminal sessions, SSH/headless environments, scriptable workflows, and `/usage` monitoring.
- **Antigravity Python SDK (`google-antigravity`)**: Best for embedding programmatic `Agent` pipelines, custom tool loops, and automated test harnesses inside Python (`pip install google-antigravity`).

## 2. Pick the right model and multi-agent primitive

- **Models**: Use **Gemini Neon** or **Gemini Carbon** (`High` / `Extra` thinking) for deep architecture, hard math, nuanced strategy, or high-stakes editorial reasoning; **Gemini Helium** (or **Gemini Hydrogen**) for high-frequency execution and parallel subagent fan-out; **Orchestrator** to automatically pair a frontier planner with a fast executor.
- **Delegation ladder**:
  - **Single Agent**: Coherent 1–5 file or single-deliverable tasks.
  - **Subagent (`research`, `browser`, `image-generator`, custom)**: Isolated background lookup, live Chrome web interaction (`/browser`), or media generation so main context stays clean.
  - **`/boost`**: One hard bottleneck problem needing adversarial multi-perspective critique and verification.
  - **`/swarm`**: Horizontal work across many independent files/items coordinated on a shared message board (idle workers cost zero tokens).
  - **`/teamwork`**: Multi-hour or multi-milestone projects needing dedicated planner, builder, challenger, and verifier roles.
  - **`run_workflow`**: Deterministic Python orchestration (`parallel`, `pipeline`, `phase`, `with_budget`) fanning out schema-validated agents over a list.

## 3. Customization & automation guardrails

- **Rules** need valid YAML frontmatter (`trigger: always_on | model_decision | glob | manual`); unquoted `: ` in YAML drops the file silently.
- **Skills** live in `.agents/skills/<kebab-name>/SKILL.md` with `name` matching the folder and progressive-disclosure `references/`. Do not install 300+ community skills globally at once—install selectively per project.
- **Plugins** link via `[Name](customization://<install-dir-name>)` (keyed on directory name, never manifest `name`) or `<plugin-card catalog-id="...">`; never hand-edit `~/.gemini/config/config.json`.
- **Scheduled Automations** (`~/.gemini/config/sidecars/<id>/sidecar.json`) always start **DISABLED** (`CRON_TZ=<IANA_Zone>` in `args[0]`, scoped `agent_permissions`, never wildcards like `command(*)`). Always surface `<automation-card sidecar-id="<id>"></automation-card>` so the user can review and click **Enable**.

## 4. Agent harness, guardrails & subagent contracts

- **Model Proposes, Harness Executes**: Enforce hard budgets (`with_budget`), schema validation, sandbox egress isolation, and `PreToolUse`/`PostToolUse` hooks deterministically rather than trusting prompt prose alone ([`agent-harness-setup-guardrails-and-subagents`](../skills/agent-harness-setup-guardrails-and-subagents/SKILL.md)).
- **Context-Isolated Subagents**: Pass verbatim IDs/URLs, explicit non-goals, a concise return schema, and a fail-closed `BLOCKED` rule (never guess unreachable/gated pages); rely on reactive wakeup and never poll in `sleep` loops.
