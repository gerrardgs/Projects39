# 04. Antigravity Customizations Cookbook

Customizations turn Google Antigravity from a general assistant into a domain-hardened specialist that remembers your standards automatically.

---

## 1. Choosing the Right Customization Primitive

| Primitive | Path | Loads When | Use It For |
| :--- | :--- | :--- | :--- |
| **Core Rules** | `AGENTS.md`, `GEMINI.md` | Always in that directory tree | Short project/life priorities, non-negotiables, workflow, and file indexes (`< 200` lines) |
| **Scoped Rules** | `.agents/rules/*.md` | `always_on`, `model_decision`, `glob`, or `manual` | Normative "must / must not" guardrails (`<= 12,000` chars recommended; Antigravity hard cap `24 KB` per file, `20,000` tokens aggregate always-on budget) |
| **Skills** | `.agents/skills/<name>/SKILL.md` | Progressive disclosure (name + description at start; body on match or `/<name>`) | Multi-step SOPs, playbooks, checklists, helper scripts, and `references/` manuals |
| **JSON Manifests** | `.agents/skills.json`, `.agents/plugins.json` | Workspace discovery | Sharing team skills/plugins from custom repo folders or inheriting shared team configs (`include_only` / `exclude`) |
| **Plugins** | `~/.gemini/config/plugins/<dir>/plugin.json` (or `.agents/plugins/`) | When plugin is enabled | Packaging skills, rules (`rules/AGENTS.md`), agents, hooks, and MCP servers into one toggleable unit |
| **Lifecycle Hooks** | `.agents/hooks.json` (or `<plugin>/hooks.json`) | Deterministic agent loop events | Blocking risky commands (`PreToolUse`), auto-linting (`PostToolUse`), injecting reminders (`PreInvocation`), enforcing completion checks (`Stop`) |
| **MCP Servers** | `~/.gemini/config/mcp_config.json` (or `<plugin>/mcp_config.json`) | Global or while parent plugin is active | Connecting external APIs, databases, SaaS tools, and interactive `ui://` MCP Apps |

### Precedence Order (Highest -> Lowest)
1. **Workspace hierarchical discovery** (`.agents/`, `AGENTS.md`, `GEMINI.md` walking from CWD up to repo root)
2. **Workspace declared JSON configs** (`.agents/skills.json`, `.agents/plugins.json`)
3. **Global user discovery** (`~/.gemini/config/`)
4. **Built-in application customizations**
5. **Global declared JSON configs**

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
> **Critical YAML Rule**: Always wrap `description` in double quotes `"..."` if it contains colons (`: `) or special characters. Antigravity silently ignores rule files with malformed YAML frontmatter or missing `trigger` values!

### Skill Template (`.agents/skills/my-workflow/SKILL.md`)
```markdown
---
name: my-workflow
description: >-
  Executes our 5-step weekly business and KPI review. Use when the user asks
  for a weekly review, KPI scorecard, or Monday operating digest.
---

# Weekly Business & KPI Review

1. Read `@01_context/kpi-targets.md` and latest metrics export.
2. Compute week-over-week deltas and flag metrics >10% off plan.
3. For detailed variance formulas, read [references/formulas.md](references/formulas.md).
```
> **Progressive Disclosure Rule**: Keep `SKILL.md` under 500 lines and move heavy reference tables into `references/*.md` linked from `SKILL.md` so unused manuals consume **zero** startup tokens.

### Leveraging Community Vaults Without Context Bloat
The open-source **[`rmyndharis/antigravity-skills`](https://github.com/rmyndharis/antigravity-skills)** vault provides 307+ skills across 9 categories (`development`, `infrastructure`, `data-ai`, `business`, `security`, `workflow`, `architecture`, `testing`, `general`).
- **Do NOT install all 307 skills globally.** Even progressive disclosure loads every installed skill's `name` + `description` at session startup.
- **Do this instead**: Search and install only the exact skills a workspace needs:
  ```bash
  npx @rmyndharis/antigravity-skills search business
  npx @rmyndharis/antigravity-skills install business-analyst
  ```

---

## 3. Deterministic Lifecycle Hooks (`.agents/hooks.json`)

Instructions *guide* the model; **hooks enforce deterministically**. Hooks run shell commands receiving strict **camelCase protojson** on `stdin` and returning strict JSON on `stdout`:

```json
{
  "protect-secrets-and-prod": {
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

- **`PreToolUse` output**: `{"decision": "allow" | "deny" | "ask" | "force_ask", "reason": "..."}` (plus optional top-level `overwrite` args).
- **`PostToolUse` output**: `{}` or `{"overwriteResult": "..."}` for redaction.
- **`PreInvocation` tip**: Fires before *every* model call in a turn (`invocationNum`: `0, 1, 2...`), not just once per user prompt! Always gate turn-start reminders on `invocationNum == 0` so you do not re-inject the same reminder after every single tool step.
- **`Stop` tip**: Check `continuationActive` on `stdin` before returning `{"decision": "continue", "reason": "..."}` so your hook never traps the agent in an infinite continuation loop.

---

## 4. MCP Servers (`mcp_config.json`) & Interface Layout Tip

Antigravity supports **Stdio** (local binaries) and **Streamable HTTP** (remote `https://.../mcp` endpoints; legacy `/sse` requires a stdio bridge like `mcp-remote`):

```json
{
  "mcpServers": {
    "analytics-readonly": {
      "command": "sqlite-mcp-server",
      "args": ["/absolute/path/to/metrics.db"],
      "env": {
        "DB_READONLY": "true"
      }
    },
    "team-remote-mcp": {
      "url": "https://mcp.example.com/mcp"
    }
  }
}
```

> **Hidden UI Setting Trap**: In the Antigravity App, if **Settings > General > Interface Layout** is set to **Knowledge Work**, the **Installed** tab hides **MCP Servers**, **Skills & Rules**, and **Custom Agents**. Switch **Interface Layout** to **Software Engineering** whenever you need to add, view, or OAuth-authenticate custom MCP servers!

---

## 5. Rich Interactive Generative UI (`<agent-embed>`)

When plain Markdown tables aren't enough—ROI simulators, interactive study flashcards, audio loudness calculators, architecture explorers, comparison sliders—ask Antigravity to build a **Generative UI HTML Artifact**:
- Uses the CSP-allowlisted Tailwind script (`https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js`) and host semantic CSS tokens (`var(--foreground)`, `var(--card)`, `var(--primary)`, `var(--chart-1)`..`var(--chart-6)`) for instant light/dark theme fidelity.
- **Placement rule**: Embed compact single-purpose widgets (`<= 450px` tall, no `100vh`/`h-screen`, no nested scroll containers) inline in chat via `<agent-embed src="file:///.../widget.html"></agent-embed>`, and deliver multi-tab full dashboards as standalone side-pane Artifacts.
