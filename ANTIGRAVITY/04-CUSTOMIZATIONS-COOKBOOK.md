# 04. Antigravity Customizations Cookbook

Choose a customization by its activation conditions and test whether the intended client loads it.

---

## 1. Choosing the Right Customization Primitive

| Primitive | Path | Loads When | Use It For |
| :--- | :--- | :--- | :--- |
| **Core Rules** | `AGENTS.md`, `GEMINI.md` | Workspace and eligible parents up to the repository root | Short project/life priorities, non-negotiables, workflow, and file indexes (`< 200` lines) |
| **Scoped Rules** | `.agents/rules/*.md` | `always_on`, `model_decision`, `glob`, or `manual` | Normative "must / must not" guardrails (`<= 12,000` chars recommended; Antigravity [limit](https://antigravity.google/docs/rules.md) of 24,000 bytes per file after include expansion and a 20,000-token active rules budget, with demotion to pointers if exceeded) |
| **Skills** | `.agents/skills/<name>/SKILL.md` | Progressive disclosure (name + description at start; body on match or `/<name>`) | Multi-step SOPs, playbooks, checklists, helper scripts, and `references/` manuals |
| **JSON Manifests** | `.agents/skills.json`, `.agents/plugins.json` | Workspace discovery | Sharing team skills/plugins from custom repo folders or inheriting shared team configs (`include_only` / `exclude`) |
| **Plugins** | `~/.gemini/config/plugins/<dir>/plugin.json` (or `.agents/plugins/`) | When plugin is enabled | Packaging skills, rules (`rules/AGENTS.md`), agents, hooks, and MCP servers into one toggleable unit |
| **Lifecycle Hooks** | `.agents/hooks.json` (or `<plugin>/hooks.json`) | Deterministic agent loop events | Blocking risky commands (`PreToolUse`), auto-linting (`PostToolUse`), injecting reminders (`PreInvocation`), enforcing completion checks (`Stop`) |
| **MCP Servers** | `~/.gemini/config/mcp_config.json` (or `<plugin>/mcp_config.json`) | Global or while parent plugin is active | Connecting external APIs, databases, SaaS tools, and interactive `ui://` MCP Apps |

### Discovery and precedence

[Google’s discovery guide](https://antigravity.google/docs/customization-discovery/) distinguishes duplicate skills and custom agents from rule activation. For name collisions, a configured personal directory inside the repository precedes workspace files and manifests, then personal `~/.gemini/config/`, personal `~/.agents/skills/` for skills, and built-ins. CLI legacy skill folders can take priority over this order. Inspect loaded customizations in the active client. Open the intended workspace root, since discovery does not traverse arbitrary child folders.

---

## 2. Authoring Bulletproof Rules & Skills

### Rule Frontmatter Template (`.agents/rules/my-rule.md`)
```markdown
---
trigger: model_decision
description: "Activate when reviewing vendor contracts, SaaS renewals, or procurement quotes."
---

# Vendor Procurement Guardrails

- Always verify total 3-year TCO, data-export exit terms, and auto-renewal notice windows.
```
> **YAML validation** — Use a quoted or block scalar for a description containing a colon followed by a space. Check the parsed value and the trigger. Missing frontmatter or invalid trigger values can silently disable a scoped rule.

### Skill Template (`.agents/skills/my-workflow/SKILL.md`)
```markdown
---
name: my-workflow
description: >-
  Executes our three-step weekly business and KPI review. Use when the user asks
  for a weekly review, KPI scorecard, or Monday operating digest.
---

# Weekly Business & KPI Review

1. Read `@01_context/kpi-targets.md` and latest metrics export.
2. Compute week-over-week deltas and flag metrics >10% off plan.
3. For detailed variance formulas, read [references/formulas.md](references/formulas.md).
```
> **Project preference** — Keep `SKILL.md` under 500 lines and link long tables from `references/`. Supply all referenced files before installation.

### Leveraging Community Vaults Without Context Bloat
Treat community catalogs such as [antigravity-skills](https://github.com/rmyndharis/antigravity-skills) as untrusted dependencies. Review the publisher, version, license, code, hooks and requested access before installing selected skills. Prefer a pinned and reviewed copy. The [skills guide](https://antigravity.google/docs/skills.md) explains why every advertised description consumes context.

---

## 3. Lifecycle Hooks (`.agents/hooks.json`)

[Hooks](https://antigravity.google/docs/hooks.md) run at specified checkpoints and use JSON on standard input and output. **User and workspace hooks fail open on execution errors.** A missing executable, timeout, nonzero exit or invalid output can leave the request subject only to the remaining hooks and normal permission policy. Enforce critical restrictions independently with permissions, scoped credentials and a verified sandbox.

This disabled template requires a reviewed, executable `.agents/scripts/guard-commands.sh`. The path resolves from `.agents/hooks.json`. This project does not ship or run that script. Before enabling any handler, test its denial, timeout, invalid response and missing-executable behavior in a disposable workspace.

```json
{
  "protect-secrets-and-prod": {
    "enabled": false,
    "PreToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "type": "command",
            "command": "./scripts/guard-commands.sh",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

- **`PreToolUse` output**: Return valid JSON such as `{"decision":"deny","reason":"Outside approved scope"}` with exit status 0 to block. `allow` defers to ordinary policy. `ask` can honor previous grants, while `force_ask` requests fresh review.
- **`PostToolUse` output**: `{}` or `{"overwriteResult": "..."}` for redaction.
- **`PreInvocation` tip**: Fires before *every* model call in a turn (`invocationNum`: `0, 1, 2...`), not just once per user prompt! Always gate turn-start reminders on `invocationNum == 0` so you do not re-inject the same reminder after every single tool step.
- **`Stop` tip**: Check `continuationActive` on `stdin` before returning `{"decision": "continue", "reason": "..."}` so your hook never traps the agent in an infinite continuation loop.

---

## 4. MCP Servers (`mcp_config.json`) & Interface Layout Tip

[Antigravity MCP configuration](https://antigravity.google/docs/mcp.md) supports **Stdio** (local binaries) and **Streamable HTTP** (configured remote endpoint).

Both entries are disabled examples. Substitute a reviewed server and an approved endpoint, enforce read-only data access at the database or process level, and check the server’s actual arguments. A name or environment variable cannot enforce read-only access.

```json
{
  "mcpServers": {
    "analytics-readonly": {
      "command": "/absolute/path/to/reviewed-server",
      "disabled": true
    },
    "team-remote-mcp": {
      "serverUrl": "https://mcp.example.com/mcp",
      "disabled": true
    }
  }
}
```

> **[Layout check](https://antigravity.google/docs/settings.md)** — In the Antigravity App, if **Settings > General > Interface Layout** is set to **Knowledge Work**, the **Installed** tab hides **MCP Servers**, **Skills & Rules**, and **Custom Agents**. Hidden tools can remain active. Switch to **Software Engineering** to review access or configure servers.

---

## 5. Rich Interactive Generative UI (`<agent-embed>`)

In the [App’s Generative UI](https://antigravity.google/docs/commands/generative-ui.md), test the generated preview. The following styling tokens, embedding markup and dimensions are client-specific examples and project preferences. When plain Markdown tables aren't enough—ROI simulators, interactive study flashcards, audio loudness calculators, architecture explorers, comparison sliders—ask Antigravity to build a **Generative UI HTML Artifact**:
- Keep scripts self-contained. Google documents a Tailwind exception. Confirm the actual script and theme variables in a client-generated preview, then test both light and dark modes.
- **Placement rule**: Embed compact single-purpose widgets (`<= 450px` tall, no `100vh`/`h-screen`, no nested scroll containers) inline in chat via `<agent-embed src="file:///.../widget.html"></agent-embed>`, and deliver multi-tab full dashboards as standalone side-pane Artifacts.
