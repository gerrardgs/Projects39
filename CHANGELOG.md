# Changelog

All notable additions, audits, and verified enhancements to **Projects 39** are documented in this file.

## [1.0.1] — 2026-12-29

### Corrected
- **Law**: `PP No. 33/2026` takes effect January 16, 2027 while `UU PDP` already applies, and `3 x 24 hours` is no longer glossed as working days; added the EU AI Act `Art. 50(2)` December 2, 2026 marking date and the U.S. GENIUS Act effective date (January 18, 2027).
- **Security & Web3**: OWASP Smart Contract Top 10 updated to the 2026 list and order; `NIST IR 8547` and `SP 800-63B-4` now link to the final versions; added Ethereum Glamsterdam's tentative mainnet date.
- **Exams & certifications**: `HSK 3.0` first sittings cover Levels 1–6 only; updated AWS `MLA-C02`, Snowflake `COF-C03`, Terraform `004`, NVIDIA `NCA-GENM`, `ITIL` Version 5, the July 2026 `PMP` exam, `OSCP`/`OSCP+` validity, and Microsoft retirements; ISC2 `CC` is no longer free.
- **Audio, print & hardware**: EBU R 128 v5 tolerances; AES guidance updated from TD1004 to TD1008 / `AES77-2023`; viewing-distance PPI formula fixed; `4.7 kΩ` I2C pull-up limit stated; ISO 2859-1 updated to the 2026 edition.
- **Research claims**: package-hallucination figures restated as the study reports them; the 25-outcome false-positive example corrected to about 72%; interview-validity, brainteaser, deliberate-practice, and re-reading claims now match their sources.
- **Unsourced figures removed or softened**: speed-up multiples, listing percentages, and the 90-minute "ultradian" work cycle. Casebook numbers are now labeled as illustrative.
- **Consistency**: skill, rule, case, reference, prompt-length, and token-budget counts aligned with measured values; personal machine paths replaced with placeholders; dead links replaced.

### Not confirmed
- EU AI Act dates were checked against law-firm summaries, not the Official Journal text. AES target values come from a published summary, because the AES site blocks automated access.
- The ISO 9001 sixth edition was scheduled for September 16, 2026; publication and transition rules were not confirmed on ISO's site.
- Social-platform limits, third-party AI-tool limits, IPC revision letters, and most exam prices were not re-verified in this pass.

## [1.0.0] — 2026-12-29

### Added
- **Universal Always-On Core & Multi-Platform Adapters**:
  - [`AGENTS.md`](AGENTS.md) (100 lines; about 35% of Antigravity's 20,000-token always-on rules budget when combined with the five always-on rules), [`GEMINI.md`](GEMINI.md), [`CLAUDE.md`](CLAUDE.md), [`.github/copilot-instructions.md`](.github/copilot-instructions.md), [`.gemini/settings.json`](.gemini/settings.json), [`.aider.conf.yml`](.aider.conf.yml), [`.editorconfig`](.editorconfig), [`.gitattributes`](.gitattributes), [`.gitignore`](.gitignore), [`SECURITY.md`](SECURITY.md), and [`LICENSE`](LICENSE) (MIT).
- **20 Normative Rules ([`.agents/rules/`](.agents/rules/))**:
  - 5 `always_on` rules (`01`–`05`) + 15 `model_decision` rules (`06`–`20`) covering Google Antigravity & agent harness/guardrails mastery, business/unit economics, marketing, media editing/bumpers/mastering, software/hardware engineering, hard/soft skills & career prep, personal life OS, design/poster/print pre-press, production pipelines, social media OSINT, `Senior -> Lead -> Manager -> CEO` leadership, frontier AI/Web3/Quantum/Security, world languages & 2026 exams, `Requirements -> Planning -> Deployment -> Maintenance -> Control`, and corporate finance + `Stock / Forex / Crypto` quantitative markets.
- **36 Universal Progressive-Disclosure Skills ([`.agents/skills/`](.agents/skills/) & [`.agents/SKILLS.md`](.agents/SKILLS.md)) + 7 Formula/Standards Annexes**:
  - Full IT and Non-IT operational playbooks including deterministic Setup, Agent Harnesses & 5-Layer Guardrails, Parent-Subagent Topologies, Work Dashboard & Mission Control cockpits, Stock/Forex/Crypto Markets & Backtesting, Proof-of-Work Portfolios & `JobHunter` pipelines, `1.5–5s` Motion Bumpers/Stingers, and `10ft/3ft/1ft` Large-Format Poster engineering.
- **9 Google Antigravity Playbooks ([`ANTIGRAVITY/`](ANTIGRAVITY/README.md))**:
  - Hub & 60s cheat sheet, Slash Commands & IDE shortcuts, *"Forget Coding"* everyday playbooks, Multi-Agent & `run_workflow` orchestration, Customizations cookbook, Models/Plans/Quota economy, Troubleshooting/Sandbox safety, Design & Production Studios, and Advanced APIs (`ConversationService`, SEP-1865 MCP Apps, `sidecar://` pills, `/theme` JSONC wallpapers, cross-agent migration).
- **18 Reference, Cross-AI, OSINT, Roadmap Casebook, Recruitment, Global Certifications, Sector & Audit Manuals ([`docs/`](docs/README.md))**:
  - `README.md`, `ARCHITECTURE.md`, `ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md` (25+ public AI platforms + `2,969`-char Compact Core Prompt), `ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md` (full `roadmap.sh` + Non-IT synthesis across all 36 skills, 64 graded project specs + edge cases, 40 real-world failure cases & step-by-step practitioner solutions, bar-raiser question bank), `RECRUITMENT-INTERVIEW-PSYCHOTEST-AND-CASE-PLAYBOOK.md` (10-point Verified Fact-Sheet audit, 3-tier vacancy-scored ATS CV matrix, cognitive & `Kraepelin/Pauli` psychotests, IT & Non-IT practical tests + `LGD/FGD`, 5 worked `MECE` study/business case blueprints, 64-question bank across `HR -> User -> Manager -> Owner/CEO` & scholarship interviews, and `MT`/`PKWT` contract red-flag audit), `GLOBAL-CERTIFICATIONS-AND-CREDENTIALS-PLAYBOOK.md` (4-tier CV signal hierarchy, online vs offline proctoring rules, Dual-Track CV Multiplier Stack, late-2026 verified credentials across all 12 IT & Non-IT sectors, `$0` to `-50%` voucher pathways, and `1 Cert = 1 Capstone` verification hygiene), `MASTER-SECTORS-COMPENDIUM.md` (24 core sectors + 12 Non-IT industries + 12 AI sub-sectors), `WORLD-STATE-2026-BASELINE.md`, `SOCIAL-MEDIA-OSINT-AND-WEB-INTELLIGENCE.md`, `UNIVERSAL-REFERENCES.md` (230+ primary `https://` links across 16 sections), `UNIVERSAL-TOOLKIT.md` (incl. Self-Hosted SaaS Replacement Matrix & `MCP 2026-07-28`), `UNIVERSAL-CONCEPTS-MAP.md`, `LEARNING-PATHS.md` (22 tracks + project ladder), `DOMAIN-AND-LIFE-COVERAGE.md` (107 scenarios), `PROMPT-LIBRARY.md` (77 prompts), `RESEARCH-AND-AUDIT-SYNTHESIS.md`, `ANTI-HALLUCINATION-AND-ANTI-SLOP.md`, `SKILL-VAULT-ECOSYSTEM.md`, and `CONTRIBUTING.md`.
