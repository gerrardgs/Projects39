# 08. Advanced Antigravity APIs, MCP Apps, UI Pills, Custom Themes & Cross-Agent Migration

Check the client and build before applying these examples. The local API and URI examples below remain unverified. Use documented commands for routine operations.

---

## 1. Unverified local conversation API (`ConversationService`)

For local inventory, `agy help conversations` in CLI 1.6.4 documents `agy conversations list`. Conversation listings may include private titles. Avoid sharing them or deleting transcripts without permission.

**Unverified implementation example.** Check an authorized, version-matched developer reference before relying on any endpoint, token, method or payload below. Never pass a token to an unverified address, expose it on a command line or copy it into a prompt.

```text
POST /product.v1.ConversationService/ListConversations
Content-Type: application/json
Connect-Protocol-Version: 1

{"pageSize": 10, "includeArchived": false}
```

- **Unverified method names**: `CreateConversation` (pass `"projectId": "$ANTIGRAVITY_PROJECT_ID"`, `"model": "flash" | "flash_lite" | "pro"`, `"tags": [...]`, and optional initial `"prompt": [{"text": "..."}]`), `ListConversations`, `GetConversation` (returns `RUN_STATE_IDLE | RUN_STATE_RUNNING | RUN_STATE_CANCELLING`), `UpdateConversation` (`title`, `pinned`, `starred`, `archived`, `tags`, `conversationGroupId`), and `DeleteConversation` (irreversible—prefer `"archived": true` to preserve transcripts!).
- **Guardrail**: Never use `ConversationService` inside an active turn to spawn subagents—use native `invoke_subagent` and `send_message` for in-turn delegation.

---

## 2. Interactive MCP Apps (`ui://` & SEP-1865 `@modelcontextprotocol/ext-apps`)

The [Antigravity App](https://antigravity.google/docs/mcp-apps.md) supports **MCP Apps**: MCP tools whose results render as live, bidirectional interactive applications inline in chat, as tabs in the auxiliary side pane (`aux_pane`), or full-page from the left sidebar (`global`):

1. **Server Resource**: Expose a single bundled HTML file (`<= 10 MiB`) at a `ui://...` URI with MIME type `text/html;profile=mcp-app`.
2. **Tool `_meta` Wiring**:
   - For an inline view use only `{"ui":{"resourceUri":"ui://my-app/index.html"}}` in `_meta`. Return plain-text content for clients without UI support.
   - The following side-pane and full-page entrypoints suppress inline rendering.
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
   - **Enforce access on the server.** The App supports `{"ui":{"visibility":["app"]}}` to hide helper tools from the model. Google states that the CLI ignores this visibility setting and can expose listed tools to the model. Authorize each operation independently, restrict which tools the server offers, and allow up to **four concurrent tool calls per App view** under the documented limit.
3. **Host Theme & Storage Rules**: Use `@modelcontextprotocol/ext-apps` (`applyDocumentTheme`, `applyHostStyleVariables` in `onhostcontextchanged`). Because each view runs in a fresh isolated iframe origin (`default-src 'none'` CSP; `localStorage`/`IndexedDB` discarded on close), persist only approved state in an authenticated store before close. Confirm the destination and retention policy first.

---

## 3. One-Click UI Navigation Schemes (`sidecar://`, `customization://`, `conversation://`)

Treat these URI schemes as unverified, client-specific examples. Use supported UI navigation if they do not resolve. Never expose session identifiers outside the intended workspace.

| URI Scheme | Example | Intended use |
| :--- | :--- | :--- |
| **`sidecar://`** | `[Open Viewer](sidecar://<sidecar-id>/<view-path>)` | Open a configured sidecar view. |
| **`customization://`** | `[Manage Plugin](customization://<install-dir-name>)` | Find an installed plugin. |
| **`conversation://`** | `[Prior Session](conversation://<conversation-id>)` | Reopen an authorized prior conversation. |

---

## 4. Custom UI Theme & Wallpaper Plugins (`/theme`)

For [desktop App v2.42.0 and newer](https://antigravity.google/docs/themes.md), `/theme` can scaffold a plugin. The CLI uses a different terminal theme format. Verify example schema, asset limits and keys against a fresh scaffold before installation. Package shareable light/dark color palettes, Prism syntax themes, and custom Home/Chat wallpapers under `~/.gemini/config/plugins/<dir>/`:
- `plugin.json`: `{"name": "studio-ink", "category": "themes", "description": "..."}`
- `themes/<id>.json` (JSONC, `<= 64 KiB`, up to 32 per plugin; avoid reserved built-in labels like `Default`, `Dracula`, `Tokyo Night`, `Catppuccin`, `Solarized Dark`):
  - **Core `seeds`** (opaque `#rrggbb` only): `background`, `foreground`, `primary`, `primaryForeground`, `codeForeground` (use [WCAG AA](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) text contrast of at least 4.5:1 for normal text including comments, or 3:1 for large text).
  - **Extra `seeds`** (`#rrggbb` or `#rrggbbaa`): `sidebar`, `card`, `homeGlow`, `border`, `cardBorder`, `link`, `success`, `warning`, `error`, plus `*Strong` high-contrast variants.
  - **`wallpapers`** (`home`, `chat`, `chatColumn`): relative paths inside the plugin directory supporting `.svg` (`<= 512 KiB`, inline CSS `@keyframes` + `prefers-reduced-motion` allowed; scripts blocked) or `.webp` / `.png` / `.jpg` (`<= 4 MiB`; `.gif` unsupported). Apply via `[Theme](customization://<dir>)` -> **Apply** (or **Settings > Appearance > Preset**).

---

## 5. Migrating settings from other clients

Start with a [vendor migration guide](https://antigravity.google/docs/migration/claude-code/). In CLI 1.6.4, `agy help plugin` lists `import` for Gemini or Claude and `validate` for checking plugin files. Verify support for your specific source before assuming a converter exists.

1. Make a private backup. Inspect only selected workspace configuration and redact personal paths, credentials and unrelated accounts.
2. Translate rules and skills into a separate staging directory. Compare globs and activation settings. Leave new hooks, servers and automations disabled until reviewed.
3. Validate the staged plugin, review dependencies and permissions, and test with a harmless sample. Confirm the source files remained unchanged. Retain the backup until the migrated configuration passes.
