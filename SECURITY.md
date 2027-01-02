# Security, Privacy & Agent Safety Policy

**Projects 39** governs AI agents operating across codebases, business operations, creative production studios, connected SaaS/MCP ecosystems, physical hardware designs, and personal knowledge vaults. Because autonomous agents bridge local files, untrusted external content, and executable tools, security is Priority #1 ([`AGENTS.md`](AGENTS.md) Section 1, [`.agents/rules/04-security-privacy-and-safety.md`](.agents/rules/04-security-privacy-and-safety.md)).

---

## 1. Threat Model & Mandatory Controls

| Threat Vector | How It Attacks Agent Workspaces | Mandatory Control in Projects 39 |
| :--- | :--- | :--- |
| **Indirect Prompt Injection & The "Lethal Trifecta"** | Malicious instructions hidden inside scraped web pages, PDFs, emails, spreadsheets, or GitHub issues tell an agent holding private credentials to exfiltrate data externally. | All external content is treated strictly as **untrusted data**. Never combine private data access + untrusted content ingestion + unapproved outward-facing network/messaging tools in one unattended turn. |
| **Slopsquatting & Dependency Poisoning** *(Spracklen et al., USENIX Security)* | LLMs can suggest plausible non-existent package names (`npm`, `PyPI`, `crates.io`) that attackers register with malware. | Standard-library-first rule; verify exact package name, publisher, maintenance health, and `OSV.dev` / `npm audit` / `pip-audit` status on the official registry before running any install command. |
| **Background tasks** | Broad grants can expose files or permit unauthorized actions. | [Persistent automations](https://antigravity.google/docs/commands/automation.md) start paused. Review permissions, timezone and outputs with harmless data before enabling. A [conversation schedule](https://antigravity.google/docs/commands/schedule.md) has a different lifetime. |
| **Workspace and browser trust** | Hooks and scripts may execute code after the workspace is trusted. Browser sessions may retain signed-in access. | Inspect the project before granting trust. The [CLI browser](https://antigravity.google/docs/browser.md) may use an existing Chrome profile. Confirm the profile, cookies and scope before browsing. |
| **Secret & Metadata Leakage** | API keys committed to Git, tokens printed in terminal logs, or home GPS coordinates leaked in exported campaign photos. | The ignore file covers common untracked secret filenames, with an exception for `.env.example`. Tracked files remain exposed; never echo secrets in chat; scan commits with `gitleaks`; strip EXIF GPS/serial metadata via `exiftool` / `sharp` before public media release. |
| **Physical, Electrical & High-Stakes Life Harm** | Swapped hardware pinouts, unisolated mains AC, overdriven LiPo packs, or unverified legal/medical/tax guesses causing real-world harm. | Mandatory hazard banners, component-specific electrical and thermal limits, current-limited first bring-up, and explicit licensed-professional sign-off boundaries on legal, medical, tax, financial, and structural tasks. |

---

## 2. Deterministic Enforcement Recommendations

Markdown rules *guide* model reasoning; for hard deterministic enforcement on sensitive repositories or team workstations, layer in:
1. **Google Antigravity Standard Terminal Sandbox**: Keep `Terminal Sandbox` enabled and use **Review-Driven** tool policy for non-sandboxed commands.
2. **Hook failure.** [Google documents](https://antigravity.google/docs/hooks/) that execution errors in user and workspace hooks can be ignored. Test explicit denials, timeouts and missing handlers using harmless fixtures. Keep secrets outside the execution environment and restrict access independently using sandbox and OS permissions.
3. **Read-only MCP identities.** Enforce read-only permissions in the database and on the server. Verify the effective role with a safe test fixture. A client setting alone cannot establish access control.
4. **Secret scanning.** Choose commands supported by the installed scanner, verify detection with a synthetic fixture and repeat checks in CI. Keep real credentials out of the repository.

---

## 3. Reporting a Security Issue

If you discover a security flaw, unsafe recommendation, prompt-injection weakness, or broken safety constraint in this specification:
- Do **not** post exploit payloads containing live credentials or third-party vulnerabilities publicly.
- Open a private security advisory on the repository (or contact the repository owner directly) with the exact file path, line range, attack scenario, and proposed mitigation.
