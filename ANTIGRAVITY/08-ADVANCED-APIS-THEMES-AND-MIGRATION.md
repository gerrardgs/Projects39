# 08. Advanced Antigravity APIs, MCP Apps, UI Pills, Custom Themes & Cross-Agent Migration

This playbook documents five power-user capabilities built directly into Google Antigravity's Language Server and plugin runtime that most users never discover on their own.

---

## 1. Programmatic Local Conversation API (`ConversationService`)

Shell scripts, local automations, and plugins running inside Antigravity can create, query, tag, pin, star, archive, or clean up conversations over Connect HTTP+JSON using the auto-injected `ANTIGRAVITY_LS_ADDRESS`, `ANTIGRAVITY_CSRF_TOKEN`, `ANTIGRAVITY_CONVERSATION_ID`, and `ANTIGRAVITY_PROJECT_ID` environment variables:

```bash
# List the 10 most recent non-archived conversations
curl -sS -X POST \
  "http://$ANTIGRAVITY_LS_ADDRESS/product.v1.ConversationService/ListConversations" \
  -H "Content-Type: application/json" \
  -H "Connect-Protocol-Version: 1" \
  -H "x-antigravity-csrf-token: $ANTIGRAVITY_CSRF_TOKEN" \
  -d '{"pageSize": 10, "includeArchived": false}'
```

- **Available RPC Methods**: `CreateConversation` (pass `"projectId": "$ANTIGRAVITY_PROJECT_ID"`, `"model": "flash" | "flash_lite" | "pro"`, `"tags": [...]`, and optional initial `"prompt": [{"text": "..."}]`), `ListConversations`, `GetConversation` (returns `RUN_STATE_IDLE | RUN_STATE_RUNNING | RUN_STATE_CANCELLING`), `UpdateConversation` (`title`, `pinned`, `starred`, `archived`, `tags`, `conversationGroupId`), and `DeleteConversation` (irreversible—prefer `"archived": true` to preserve transcripts!).
- **Guardrail**: Never use `ConversationService` inside an active turn to spawn subagents—use native `invoke_subagent` and `send_message` for in-turn delegation.

---

## 2. Interactive MCP Apps (`ui://` & SEP-1865 `@modelcontextprotocol/ext-apps`)

Beyond text-returning MCP tools, Antigravity implements **MCP Apps**: MCP tools whose results render as live, bidirectional interactive applications inline in chat, as tabs in the auxiliary side pane (`aux_pane`), or full-page from the left sidebar (`global`):

1. **Server Resource**: Expose a single bundled HTML file (`<= 10 MiB`) at a `ui://...` URI with MIME type `text/html;profile=mcp-app`.
2. **Tool `_meta` Wiring**:
   - Inline + Side Pane + Sidebar entrypoints:
     ```json
     {
       "ui": { "resourceUri": "ui://my-app/index.html" },
       "com.google.antigravity/ui": {
         "entrypoints": [
           { "type": "aux_pane", "title": "Ops Board", "hideFloatingComposer": true },
           { "type": "global", "title": "Ops Board" }
         ]
       }
     }
     ```
   - App-only backend tools (invisible to the LLM, callable up to 24 concurrent requests from the UI via `app.callServerTool()`): `{"ui": {"visibility": ["app"]}}`.
3. **Host Theme & Storage Rules**: Use `@modelcontextprotocol/ext-apps` (`applyDocumentTheme`, `applyHostStyleVariables` in `onhostcontextchanged`). Because each view runs in a fresh isolated iframe origin (`default-src 'none'` CSP; `localStorage`/`IndexedDB` discarded on close), persist state eagerly to the MCP server using `${PLUGIN_DATA}` rather than waiting for teardown!

---

## 3. One-Click UI Navigation Schemes (`sidecar://`, `customization://`, `conversation://`)

Antigravity renders specialized clickable pills in Markdown responses for three native URI schemes:

| URI Scheme | Exact Format | Critical Rule |
| :--- | :--- | :--- |
| **`sidecar://`** | `[Open Viewer](sidecar://<sidecar-id>/<view-path>)` (or `sidecar://<plugin>/<folder>/<view-path>`) | Toggles an **enabled, running** sidecar web panel (`has_web_ui: true`, `SIDECAR_UI_ENTRYPOINT_AUX_PANE`) in the side pane (mandatory whenever updating a Science 3D/Dataset/Citation viewer!). |
| **`customization://`** | `[Manage Plugin](customization://<install-dir-name>)` | Always key on the **on-disk folder name**, never `plugin.json`'s `name` (`plugin://` is invalid and renders as dead text). |
| **`conversation://`** | `[Prior Session](conversation://<conversation-id>)` | Deep-links directly to another local or subagent conversation; transcripts live at `<appDataDir>/brain/<id>/.system_generated/logs/transcript.jsonl`. |

---

## 4. Custom UI Theme & Wallpaper Plugins (`/theme`)

Package shareable light/dark color palettes, Prism syntax themes, and custom Home/Chat wallpapers under `~/.gemini/config/plugins/<dir>/`:
- `plugin.json`: `{"name": "studio-ink", "category": "themes", "description": "..."}`
- `themes/<id>.json` (JSONC, `<= 64 KiB`, up to 32 per plugin; avoid reserved built-in labels like `Default`, `Dracula`, `Tokyo Night`, `Catppuccin`, `Solarized Dark`):
  - **Core `seeds`** (opaque `#rrggbb` only): `background`, `foreground`, `primary`, `primaryForeground`, `codeForeground` (keep body & primary button text `>= 4.5:1` contrast; accents/comments `>= 3:1`).
  - **Extra `seeds`** (`#rrggbb` or `#rrggbbaa`): `sidebar`, `card`, `homeGlow`, `border`, `cardBorder`, `link`, `success`, `warning`, `error`, plus `*Strong` high-contrast variants.
  - **`wallpapers`** (`home`, `chat`, `chatColumn`): relative paths inside the plugin directory supporting `.svg` (`<= 512 KiB`, inline CSS `@keyframes` + `prefers-reduced-motion` allowed; scripts blocked) or `.webp` / `.png` / `.jpg` (`<= 4 MiB`; `.gif` unsupported). Apply via `[Theme](customization://<dir>)` -> **Apply** (or **Settings > Appearance > Preset**).

---

## 5. One-Step Migration From Claude Code, Codex, Cursor, or Gemini CLI

Switching from another coding agent? Invoke the built-in `migrate-agent-settings` workflow (*"Migrate my Claude Code and Cursor setup into an Antigravity plugin"*):
- Scans `~/.claude.json`, `.mcp.json`, `~/.claude/skills/`, `~/.codex/config.toml`, `~/.cursor/mcp.json`, `.cursor/rules/*.mdc`, and `~/.gemini/settings.json` without touching your original files.
- Packages everything into **one reversible plugin** (`~/.gemini/config/plugins/migrated-settings/`), automatically adding missing `SKILL.md` frontmatter, converting Cursor `.mdc` globs to Antigravity `trigger` frontmatter, bridging legacy `/sse` MCP servers via `npx -y mcp-remote`, and declaring plugin MCP secret `variables` cleanly.
