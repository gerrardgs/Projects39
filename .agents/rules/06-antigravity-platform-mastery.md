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
- **[Antigravity Python SDK](https://antigravity.google/docs/sdk/overview.md) ([`google-antigravity`](https://pypi.org/project/google-antigravity/))**: Best for embedding programmatic `Agent` pipelines, custom tool loops, and automated test harnesses inside Python (`pip install google-antigravity`).

## 2. Pick the right model and multi-agent primitive

- **Models**: Use [Gemini Neon](https://antigravity.google/docs/models.md) (`High` or `Extra` where available) or Gemini Carbon (`High`) for deep architecture, hard math, nuanced strategy, or high-stakes editorial reasoning; **Gemini Helium** (or **Gemini Hydrogen**) for high-frequency execution and parallel subagent fan-out; **Orchestrator** to automatically pair a frontier planner with a fast executor.
- **Delegation ladder**:
  - **Single Agent**: Coherent 1–5 file or single-deliverable tasks.
  - **Subagent (`research`, `browser`, `image-generator`, custom)**: Background lookup, live [browser interaction](https://antigravity.google/docs/browser.md) with a verified profile (`/browser` in the CLI may share Chrome cookies), or media generation so main context stays clean.
  - **`/boost`**: One hard bottleneck problem needing adversarial multi-perspective critique and verification.
  - **`/swarm`**: Horizontal work across many independent files/items coordinated on a shared message board (idle workers cost zero tokens).
  - **`/teamwork`**: Eligible paid plans for multi-hour or multi-milestone projects needing dedicated planner, builder, challenger, and verifier roles.
  - **`run_workflow`**: Use `/run-workflow` for Python orchestration (`parallel`, `pipeline`, `phase`) fanning out schema-validated agents over a list.

## 3. Customization & automation guardrails

For skills or plugins found in a social post, apply [rule 15](15-social-media-osint-and-web-data.md#social-post-skill-list-intake) before considering any installation. Keep unreviewed material outside discovery paths, including shared manifests. Reuse an existing workflow when it covers the task.

- **Scoped rules** inside `.agents/rules/` need a valid `trigger` of `always_on`, `model_decision`, `glob` or `manual`. Quote descriptions containing a colon followed by a space or use a block scalar.
- **Skills** live in `.agents/skills/<kebab-name>/SKILL.md` with `name` matching the folder and progressive-disclosure `references/`. Do not install 300+ community skills globally at once—install selectively per project.
- **Plugins** — Prefer the installed plugin manager. Inspect publisher, dependencies, hooks and access before activation. Verify custom links in the target client.
- **Scheduling** — [`/schedule`](https://antigravity.google/docs/commands/schedule.md) applies to the active conversation. [`/automation`](https://antigravity.google/docs/commands/automation.md) creates a persistent task listed under **Paused**. Check timezone, scope, permissions and execution location before the user turns it on. Test under narrow grants and verify the run log.

## 4. Agent harness, guardrails & subagent contracts

- **Model Proposes, Harness Executes**: Verify resource limits and sandbox isolation independently. [Workspace hooks can fail open](https://antigravity.google/docs/hooks.md), so require separate authorization controls ([`agent-harness-setup-guardrails-and-subagents`](../skills/agent-harness-setup-guardrails-and-subagents/SKILL.md)).
- **Context-Isolated Subagents**: Pass verbatim IDs/URLs, explicit non-goals, a concise return schema, and a fail-closed `BLOCKED` rule (never guess unreachable/gated pages); rely on reactive wakeup and never poll in `sleep` loops.
