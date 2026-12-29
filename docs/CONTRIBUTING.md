# Contributing & Extending Projects 39

Quality standards and deterministic checks for adding new rules, skills, reference annexes, Antigravity playbooks, or cross-AI-tool prompts to **Projects 39**.

---

## 1. Core Architectural Limits (Never Break These)

| Component | Path | Hard Specification Limit | Why It Exists |
| :--- | :--- | :--- | :--- |
| **Always-On Core** | `AGENTS.md` | `< 200` lines (`~100–120` target); links every rule in `.agents/rules/` + `.agents/SKILLS.md` + `docs/` | Prevents mid-context attention decay (*Lost in the Middle*) across every turn |
| **Aggregate Always-On Budget** | `AGENTS.md` + `always_on` rules (`01`–`05`) | `< 20,000` estimated tokens (`chars / 4`; keep `< 10,000` for `> 50%` headroom) | Antigravity demotes over-budget always-on rules to file pointers |
| **Scoped Normative Rules** | `.agents/rules/NN-<slug>.md` | `<= 12,000` characters; strict YAML frontmatter with `trigger: always_on \| model_decision \| glob \| manual` and double-quoted `description: "..."` | Windsurf caps rules at `12,000` chars; Antigravity silently drops rules missing `trigger` or containing unquoted `: ` in YAML |
| **Universal Skills** | `.agents/skills/<kebab-name>/SKILL.md` | `name` (`1–64` chars, `^[a-z0-9]+(-[a-z0-9]+)*$`) must match folder name; `description <= 1024` chars; body `< 500` lines; listed in `.agents/SKILLS.md` | [Agent Skills Specification (`agentskills.io`)](https://agentskills.io/specification) & Claude/Antigravity skill validators |
| **Skill Reference Annexes** | `.agents/skills/<name>/references/*.md` | Must be linked explicitly from parent `SKILL.md` | Prevents orphaned files that no agent can discover |
| **Compact Any-AI Prompt** | `docs/ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md` Section 3 | `< 4,000` characters | Fits Perplexity Space (`4,000`), ChatGPT Custom Instructions (`5,000`), and local `8K` models |

---

## 2. Content & Anti-Hallucination Quality Gates

Before committing any addition:
1. **IT + Non-IT Applicability**: Ensure universal rules and lifecycle skills serve physical, operational, creative, business, academic, and personal users just as cleanly as software developers.
2. **Primary Source Verification**: Verify every standard number (`ISO`, `ITU`, `EBU`, `IETF`, `IPC`, `NIST`, `OWASP`), academic DOI/arXiv ID, statutory timeline, exam scoring scale, and CLI flag against primary authorities—never memory.
3. **Link & Anchor Hygiene**: Use relative Markdown links (`../.agents/skills/...`) inside repository files—never machine-specific `file:///Users/...` paths or insecure `http://` external links. Verify both target files and `#section-anchor` slugs exist.
4. **Human-Only Authorship**: Commit solely under the human contributor's Git identity without AI `Co-Authored-By` trailers.
