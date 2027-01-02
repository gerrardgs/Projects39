# Projects 39 — Rules, skills and reference guides for AI assistants

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Format: Agent Skills](https://img.shields.io/badge/Format-Agent%20Skills-blue.svg)](https://agentskills.io/specification)
[![Platform: AI compatibility guide](https://img.shields.io/badge/AI%20Tools-Compatibility%20Guide-4285F4.svg)](docs/ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md)
[![Skills: 36](https://img.shields.io/badge/Skills-36-success.svg)](.agents/skills/)
[![Rules: 20](https://img.shields.io/badge/Rules-20%20Core-blueviolet.svg)](.agents/rules/)
[![Playbooks: 9](https://img.shields.io/badge/Antigravity%20Playbooks-9%20Guides-orange.svg)](ANTIGRAVITY/README.md)
[![References: 230+](https://img.shields.io/badge/References-230%2B-indigo.svg)](docs/UNIVERSAL-REFERENCES.md)

Projects 39 is a collection of Markdown instructions for AI-assisted work. Pick a task, open its skill, and agree on how to verify the result. Reading the guides requires no installation.

## Start with one task

| What you want to do | Open first | What to check |
| --- | --- | --- |
| Use a chat assistant | [Choose a short or full prompt](docs/ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md#3-copy-paste-prompts) | Confirm what the assistant can actually read. |
| Work in an editor or terminal | [Project instructions](AGENTS.md) and [security policy](SECURITY.md) | Check active rules, workspace trust and write permissions. |
| Brief an AI on recurring work | [AI workflow fundamentals](.agents/skills/automation-and-personal-systems/references/ai-workflow-fundamentals.md) | Write a five-part brief and test one revision on the same cases. |
| Write or refactor code | [Clean code fundamentals](.agents/skills/software-development-lifecycle/references/clean-code-fundamentals.md) | Run both versions against the same shipping policy, then try a boundary error. |
| Pick a workflow | [107 scenarios](docs/DOMAIN-AND-LIFE-COVERAGE.md) or [36 skills](.agents/SKILLS.md) | Open one skill and its linked references first. |
| Refresh a saved idea | [Source review guide](.agents/skills/data-research-and-intelligence/references/source-refresh.md) or [research index](.agents/skills/hardskills-accelerated-learning/assets/practice/index.html) | Check what changed, find another source and test one adaptation. |
| Check a claim | [Evidence rules](.agents/rules/03-verification-and-truth.md) and [source directory](docs/UNIVERSAL-REFERENCES.md) | Verify the passage, date, scope and units. |
| Try an automation | [Automation and migration lab](.agents/skills/automation-and-personal-systems/references/automation-and-migration-lab.md) or [ten review prompts](docs/PROMPT-LIBRARY.md#13-prompts-for-review-decisions-and-learning) | Run `python3 scripts/automation_lab.py` locally. Expect two draft decisions and three holds. |
| Practice a skill | [Practice guide](.agents/skills/hardskills-accelerated-learning/references/practice-and-case-study-guide.md), [offline library](.agents/skills/hardskills-accelerated-learning/assets/practice/index.html) or [terminal search](scripts/practice.py) | Choose a resource, save the exercise and try the [case](docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md) before reading its solution. |
| Extend the collection | [Contributor checks](docs/CONTRIBUTING.md#3-run-the-checks) | Check the links, metadata and numerical examples locally. |

**Find practice material.** In a local copy, open the [practice library](.agents/skills/hardskills-accelerated-learning/assets/practice/index.html) in a browser. It has 397 entries and 62 exercises across all 36 skills. Try `python3 scripts/practice.py "SQL" --source roadmap.sh --group Skill --details` from the project root, or use the [study guide](.agents/skills/hardskills-accelerated-learning/references/practice-and-case-study-guide.md) on GitHub.

**Research a current question.** Run `python3 scripts/practice.py "YouTube reach" --brief` or search the browser index for `Pontianak`. The 25 dated notes cover all 62 exercises and include 55 source links. The brief works offline. Use [prompt 1.7](docs/PROMPT-LIBRARY.md#17-refresh-a-saved-reference-and-test-a-new-idea) to check for changes and apply what you find.

### Try a small example

Paste this into an assistant with the [business skill](.agents/skills/business-strategy-and-operations/SKILL.md) available.

> A subscription brings in $100 per customer per month. Gross margin is 60% and it costs $300 to acquire a customer. Estimate simple payback in months. Show the units, one assumption and what changes if the margin falls to zero.

The result should be **five months**. Monthly gross profit is $60 per customer, so $300 ÷ $60 per month gives 5 months, assuming constant margin and retention through payback. With zero gross profit there is no finite payback from that revenue. These inputs are illustrative.

### How the project fits together

The [core](AGENTS.md) points to five standing rules and fifteen task-specific rules. The [skills](.agents/SKILLS.md) explain the procedures. The [manuals](docs/README.md) supply examples and background. Use [88 prompt templates](docs/PROMPT-LIBRARY.md) to adapt the procedures to operations, engineering, design, media, research, hiring and learning.

**Review status · 2 January 2027.** The [audit notes](docs/RESEARCH-AND-AUDIT-SYNTHESIS.md) distinguish structural checks from selected source checks. Verify current pricing, legal obligations and account permissions before acting. A Markdown instruction cannot enforce access controls.

## 1. Google Antigravity Playbooks (`ANTIGRAVITY/` — 9 Guides)

| Playbook | Key Capabilities & Tricks |
| :--- | :--- |
| **[ANTIGRAVITY/README.md](ANTIGRAVITY/README.md)** | 60-second cheat sheet, top 10 habits, surfaces comparison (App 2.0, IDE, Extensions, CLI `agy`, Android/iOS Companion & Remote Control, Python SDK) |
| **[01-SLASH-COMMANDS-AND-SHORTCUTS.md](ANTIGRAVITY/01-SLASH-COMMANDS-AND-SHORTCUTS.md)** | `/grill-me`, `/plan`, `/goal`, `/boost`, `/swarm`, `/teamwork`, `/browser`, `/schedule`, `/automation`, `/learn`, `/compact`, `/btw`, `@` mentions, IDE `Tab` & `Cmd+I` |
| **[02-FORGET-CODING-EVERYDAY-PLAYBOOKS.md](ANTIGRAVITY/02-FORGET-CODING-EVERYDAY-PLAYBOOKS.md)** | 7 non-coding workflows: Figma-free mockups/Generative UI, `/grill-me` interrogation, `/browser` competitive teardowns, Second Brain OS, MCP data ops, `/automation` Mission Control |
| **[03-MULTI-AGENT-AND-ORCHESTRATION.md](ANTIGRAVITY/03-MULTI-AGENT-AND-ORCHESTRATION.md)** | Single agent vs Subagents vs `/boost` vs `/swarm` vs `/teamwork` vs dynamic workflows, runtime limits and Git worktrees |
| **[04-CUSTOMIZATIONS-COOKBOOK.md](ANTIGRAVITY/04-CUSTOMIZATIONS-COOKBOOK.md)** | Rules, Skills, `skills.json`, Plugins, Lifecycle Hooks (`hooks.json`), MCP (`mcp_config.json`), and Generative UI (`<agent-embed>`) |
| **[05-MODELS-QUOTA-AND-TOKEN-ECONOMY.md](ANTIGRAVITY/05-MODELS-QUOTA-AND-TOKEN-ECONOMY.md)** | Select a model and check the account’s limits, billing terms and usage. |
| **[06-TROUBLESHOOTING-AND-SAFETY-TRICKS.md](ANTIGRAVITY/06-TROUBLESHOOTING-AND-SAFETY-TRICKS.md)** | Prefix-matchable sandbox commands, fixing silent YAML rule drops, paused automations, Knowledge Work layout MCP toggle, slopsquatting & quota-loop defenses |
| **[07-DESIGN-AND-PRODUCTION-STUDIO.md](ANTIGRAVITY/07-DESIGN-AND-PRODUCTION-STUDIO.md)** | Figma/Canva/CAD MCP, `PDF/X` pre-press, Projects 29 11-folder deterministic studios (`frame = f(t)`), headless CLI engines (`ffmpeg`, `blender -b`), `EVT/DVT/PVT` & live events |
| **[08-ADVANCED-APIS-THEMES-AND-MIGRATION.md](ANTIGRAVITY/08-ADVANCED-APIS-THEMES-AND-MIGRATION.md)** | Compare supported MCP Apps, migration options and unverified implementation details. |

---

## 2. Normative Rules Catalog (`.agents/rules/` — 20 Core Rules)

| File | Trigger | Scope |
| :--- | :--- | :--- |
| [01-core-principles.md](.agents/rules/01-core-principles.md) | `always_on` | First-principles simplicity, scope discipline, completeness, preserving existing work, constructive pushback |
| [02-clean-output-and-craft.md](.agents/rules/02-clean-output-and-craft.md) | `always_on` | Universal anti-slop filter, decision-first structure, concrete proof, non-repetitive creative variation |
| [03-verification-and-truth.md](.agents/rules/03-verification-and-truth.md) | `always_on` | `Verified / Inferred / Unverified` labeling, domain math/citation/datasheet/mastering checks, pre-mortems |
| [04-security-privacy-and-safety.md](.agents/rules/04-security-privacy-and-safety.md) | `always_on` | Secrets, PII redaction, prompt-injection defense, sandbox least privilege, physical & clinical/legal boundaries |
| [05-clean-execution-and-antigravity.md](.agents/rules/05-clean-execution-and-antigravity.md) | `always_on` | Explore-Interrogate-Plan-Execute-Learn loop, parallel tool batching, Artifact isolation, context hygiene |
| [06-antigravity-platform-mastery.md](.agents/rules/06-antigravity-platform-mastery.md) | `model_decision` | Antigravity surfaces, model routing, delegation ladder, plugins, hooks, and scheduled automations |
| [07-business-strategy-and-operations.md](.agents/rules/07-business-strategy-and-operations.md) | `model_decision` | Unit economics, 1-page executive memos, executable SOPs, vendor/contract commercial prudence |
| [08-marketing-growth-and-brand.md](.agents/rules/08-marketing-growth-and-brand.md) | `model_decision` | 5-point positioning, ethical persuasion (zero fake social proof), channel-native creative, SEO/GEO, experiments |
| [09-editing-mastering-and-media.md](.agents/rules/09-editing-mastering-and-media.md) | `model_decision` | 4-tier editorial passes, non-destructive media workflows, `ITU/EBU/ATSC` LUFS/dBTP & color mastering, licensing |
| [10-engineering-software-and-hardware.md](.agents/rules/10-engineering-software-and-hardware.md) | `model_decision` | Clean software architecture/testing plus hardware schematics, datasheets, derating margins, BOMs, safe bring-up |
| [11-hardskills-and-softskills-growth.md](.agents/rules/11-hardskills-and-softskills-growth.md) | `model_decision` | 80/20 active-recall skill mastery, hint ladders, radical-candor communication, `BATNA` negotiation, role-play |
| [12-life-systems-and-decision-making.md](.agents/rules/12-life-systems-and-decision-making.md) | `model_decision` | Reversible vs one-way decisions, Ceiling+Floor habits, personal finance TCO checks, travel/event logistics |
| [13-design-systems-brand-and-ux.md](.agents/rules/13-design-systems-brand-and-ux.md) | `model_decision` | `DTCG 2025.10` tokens, distinct brand identity, WCAG 2.2 AA & 9 UI states, `ISO 15930 PDF/X` pre-press |
| [14-production-pipelines-and-delivery.md](.agents/rules/14-production-pipelines-and-delivery.md) | `model_decision` | Deterministic 11-folder studios, 7 stage gates, headless CLI engines, `EVT/DVT/PVT` & `AQL`, live Run-of-Show |
| [15-social-media-osint-and-web-data.md](.agents/rules/15-social-media-osint-and-web-data.md) | `model_decision` | Authorized social APIs/firehoses, `RFC 9309` crawling, `SIFT`/`InVID`/`C2PA` OSINT, 2026 platform specs |
| [16-executive-leadership-and-org-scale.md](.agents/rules/16-executive-leadership-and-org-scale.md) | `model_decision` | Senior/Staff IC -> Team Lead -> Manager -> VP -> CEO leadership, `DRI`, Goodhart guardrails, capital allocation |
| [17-frontier-computing-web3-and-quantum.md](.agents/rules/17-frontier-computing-web3-and-quantum.md) | `model_decision` | Networks, leakage-free AI train/test, `OWASP 2025`/`UU PDP`/`EU AI Act`, Web3 (`MiCA`/`GENIUS`/`EIP-7702`), `NIST PQC` |
| [18-multilingual-languages-and-proficiency-exams.md](.agents/rules/18-multilingual-languages-and-proficiency-exams.md) | `model_decision` | Script/lexicon isolation (`zh-TW` vs `zh-CN`, `id-ID` EYD V) & 2026 exam standards (`TOEFL 1–6`, `IELTS`, `TOCFL`, `HSK 3.0`, `UKBI`) |
| [19-requirements-planning-deployment-maintenance-control.md](.agents/rules/19-requirements-planning-deployment-maintenance-control.md) | `model_decision` | Testable `RTM` requirements, `WBS`/`p80` planning, progressive/rollback deployment, `ISO 14764` maintenance, control loops |
| [20-finance-markets-stock-forex-and-crypto.md](.agents/rules/20-finance-markets-stock-forex-and-crypto.md) | `model_decision` | Corporate `DCF`/`WACC`, Stock/Forex/Crypto microstructure, backtest leakage checks, risk scenarios & non-advisory gates |

---

## 3. Universal Skills Vault (`.agents/skills/` — 36 Skills + 13 Annexes)

Choose a procedure by domain in the [skills index](.agents/SKILLS.md).

For tools found on social media, use the [review guide](.agents/skills/agent-harness-setup-guardrails-and-subagents/references/social-skill-intake.md). The [78-card register](.agents/skills/agent-harness-setup-guardrails-and-subagents/assets/social-skill-leads.csv) maps each suggestion to a local skill and a practical check. All external candidates remain unverified.

- **Antigravity, Harness/Guardrails, Lifecycle & Work Dashboards (7)**: [antigravity-power-workflows](.agents/skills/antigravity-power-workflows/SKILL.md), [agent-harness-setup-guardrails-and-subagents](.agents/skills/agent-harness-setup-guardrails-and-subagents/SKILL.md), [idea-interrogation-and-planning](.agents/skills/idea-interrogation-and-planning/SKILL.md), [requirements-planning-deployment-maintenance-control](.agents/skills/requirements-planning-deployment-maintenance-control/SKILL.md), [work-dashboard-and-mission-control](.agents/skills/work-dashboard-and-mission-control/SKILL.md), [automation-and-personal-systems](.agents/skills/automation-and-personal-systems/SKILL.md), [universal-quality-audit-and-mastering](.agents/skills/universal-quality-audit-and-mastering/SKILL.md).
- **Business, Markets (`Stock/FX/Crypto`), Executive (`Senior -> CEO`), Sales, Legal, Marketing, OSINT & Science (9)**: [business-strategy-and-operations](.agents/skills/business-strategy-and-operations/SKILL.md) (+ [formulas annex](.agents/skills/business-strategy-and-operations/references/financial-and-unit-economics-formulas.md)), [finance-stock-forex-and-crypto-markets](.agents/skills/finance-stock-forex-and-crypto-markets/SKILL.md) (+ [markets/risk math annex](.agents/skills/finance-stock-forex-and-crypto-markets/references/market-microstructure-risk-and-valuation-math.md)), [executive-ceo-and-organizational-leadership](.agents/skills/executive-ceo-and-organizational-leadership/SKILL.md), [marketing-growth-and-copywriting](.agents/skills/marketing-growth-and-copywriting/SKILL.md), [sales-customer-success-and-support](.agents/skills/sales-customer-success-and-support/SKILL.md), [legal-compliance-risk-and-governance](.agents/skills/legal-compliance-risk-and-governance/SKILL.md), [social-media-osint-and-creator-intelligence](.agents/skills/social-media-osint-and-creator-intelligence/SKILL.md), [data-research-and-intelligence](.agents/skills/data-research-and-intelligence/SKILL.md), [science-academic-and-clinical-research](.agents/skills/science-academic-and-clinical-research/SKILL.md).
- **Software, All-Sector AI/Data, Network/Security/QA-QC, Web3, Quantum, Design & Hardware (9)**: [software-development-lifecycle](.agents/skills/software-development-lifecycle/SKILL.md) (+ [standards annex](.agents/skills/software-development-lifecycle/references/quality-security-and-architecture-standards.md)), [ai-ml-training-evaluation-and-data-platforms](.agents/skills/ai-ml-training-evaluation-and-data-platforms/SKILL.md), [networking-cybersecurity-and-qa-qc](.agents/skills/networking-cybersecurity-and-qa-qc/SKILL.md), [blockchain-web3-and-smart-contracts](.agents/skills/blockchain-web3-and-smart-contracts/SKILL.md), [quantum-computing-and-post-quantum-security](.agents/skills/quantum-computing-and-post-quantum-security/SKILL.md), [digital-design-and-prototyping](.agents/skills/digital-design-and-prototyping/SKILL.md), [brand-graphic-and-print-design](.agents/skills/brand-graphic-and-print-design/SKILL.md) (+ [pre-press annex](.agents/skills/brand-graphic-and-print-design/references/prepress-color-and-licensing-standards.md)), [motion-3d-and-creative-coding](.agents/skills/motion-3d-and-creative-coding/SKILL.md), [hardware-electronics-and-engineering](.agents/skills/hardware-electronics-and-engineering/SKILL.md) (+ [electrical/IPC annex](.agents/skills/hardware-electronics-and-engineering/references/electrical-thermal-and-ipc-standards.md)).
- **Studio Production, Manufacturing, Editing & Mastering (5)**: [studio-and-media-production-pipeline](.agents/skills/studio-and-media-production-pipeline/SKILL.md), [physical-manufacturing-and-production-ops](.agents/skills/physical-manufacturing-and-production-ops/SKILL.md), [writing-and-editorial-mastery](.agents/skills/writing-and-editorial-mastery/SKILL.md), [video-photo-and-visual-editing](.agents/skills/video-photo-and-visual-editing/SKILL.md), [audio-mixing-and-mastering](.agents/skills/audio-mixing-and-mastering/SKILL.md) (+ [loudness annex](.agents/skills/audio-mixing-and-mastering/references/loudness-and-delivery-specs.md)).
- **Hard Skills, `JobHunter`/Portfolio, Languages/Exams, Soft Skills, Life OS & Wellbeing (6)**: [hardskills-accelerated-learning](.agents/skills/hardskills-accelerated-learning/SKILL.md) (+ [cognitive science annex](.agents/skills/hardskills-accelerated-learning/references/cognitive-science-and-decision-frameworks.md)), [jobhunter-career-strategy-and-portfolio](.agents/skills/jobhunter-career-strategy-and-portfolio/SKILL.md), [multilingual-languages-and-exam-mastery](.agents/skills/multilingual-languages-and-exam-mastery/SKILL.md), [softskills-communication-and-leadership](.agents/skills/softskills-communication-and-leadership/SKILL.md), [personal-life-and-decision-os](.agents/skills/personal-life-and-decision-os/SKILL.md), [health-performance-and-sustainable-wellbeing](.agents/skills/health-performance-and-sustainable-wellbeing/SKILL.md).

---

## 4. Reference, Cross-AI, OSINT, Roadmap Casebook, Recruitment, Certifications & Sector Manuals (`docs/` — 18 Volumes)

The [documentation index](docs/README.md) includes reading paths by role.

- **[Compatibility guide](docs/ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md)** compares supported and manual transfer methods and includes short and full prompts.
- **[Practice and casebook](docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)** contains 64 practice projects and 40 illustrative cases mapped to the skills.
- **[Recruitment and interview practice](docs/RECRUITMENT-INTERVIEW-PSYCHOTEST-AND-CASE-PLAYBOOK.md)** covers application evidence, practice cases, 64 interview questions and contract review.
- **[Credentials and certifications](docs/GLOBAL-CERTIFICATIONS-AND-CREDENTIALS-PLAYBOOK.md)** covers role fit, eligibility, costs, verification and exam preparation. Confirm dates and prices with the issuer.
- **[MASTER-SECTORS-COMPENDIUM.md](docs/MASTER-SECTORS-COMPENDIUM.md)** — Unified governance across **24 Core Functional/Lifecycle/Markets/Frontier Sectors** + **12 Major Non-IT Physical & Service Industries** + **12 All-AI Sub-Sectors Train/Eval Matrix**.
- **[Dated reference points](docs/WORLD-STATE-2026-BASELINE.md)** covers regulatory dates, standards, language tests and platform limits.
- **[SOCIAL-MEDIA-OSINT-AND-WEB-INTELLIGENCE.md](docs/SOCIAL-MEDIA-OSINT-AND-WEB-INTELLIGENCE.md)** — Authorized APIs/firehoses, `RFC 9309` crawler safety, `SIFT`/`InVID`/`C2PA` OSINT verification, `gittrend.io` open-source repo vetting, indie `n8n` + `FFmpeg`/`Whisper` patterns, and 2026 creator specs across TikTok, Instagram, Threads, X, YouTube, Facebook, LinkedIn, Bluesky, and Reddit.
- **[Reference library](docs/UNIVERSAL-REFERENCES.md)** and **[toolkit](docs/UNIVERSAL-TOOLKIT.md)** cover standards, papers, community resources and software candidates. Verify licensing and client support for the exact version.
- **[DOMAIN-AND-LIFE-COVERAGE.md](docs/DOMAIN-AND-LIFE-COVERAGE.md)** & **[PROMPT-LIBRARY.md](docs/PROMPT-LIBRARY.md)** — 107-scenario router + 88 copy-paste prompts.
- **[UNIVERSAL-CONCEPTS-MAP.md](docs/UNIVERSAL-CONCEPTS-MAP.md)** & **[LEARNING-PATHS.md](docs/LEARNING-PATHS.md)** — 120+ cross-disciplinary mental models + 22 proof-of-work curricula, a selected **`roadmap.sh`** crosswalk, and 3-tier (`Beginner -> Intermediate -> Advanced`) capstone project ladder.
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)**, **[RESEARCH-AND-AUDIT-SYNTHESIS.md](docs/RESEARCH-AND-AUDIT-SYNTHESIS.md)**, **[ANTI-HALLUCINATION-AND-ANTI-SLOP.md](docs/ANTI-HALLUCINATION-AND-ANTI-SLOP.md)**, **[SKILL-VAULT-ECOSYSTEM.md](docs/SKILL-VAULT-ECOSYSTEM.md)**, **[CONTRIBUTING.md](docs/CONTRIBUTING.md)**, **[SECURITY.md](SECURITY.md)**, and **[CHANGELOG.md](CHANGELOG.md)**.

---

## License

[MIT](LICENSE) © 2026 Gerrard Sebastian.
