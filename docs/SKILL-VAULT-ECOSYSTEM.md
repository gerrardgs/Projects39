# Skill Vault & Antigravity Plugin Ecosystem Guide

How to combine **Projects 39**'s 20 universal rules and 36 core skills with the broader open-source **Antigravity Skill Vault** ([`rmyndharis/antigravity-skills`](https://github.com/rmyndharis/antigravity-skills)), sibling production specifications (**Projects 23, 24 & 29**), and the **Google Antigravity Plugin Marketplace**—without overloading your context window.

---

## 1. Golden Rule: Selective Progressive Disclosure Beats Global Dumping

Even though Antigravity loads skills progressively (reading only `name` + `description` at session startup and opening `SKILL.md` on demand), installing **300+ skills globally** still injects 300+ descriptions into every conversation turn and increases skill-routing collisions.

- **Keep global skills (`~/.gemini/config/skills/`) lean**: Only 5–15 truly universal skills you use across every folder.
- **Install specialized domain skills per workspace (`.agents/skills/`)**: Add only the 3–12 extra skills relevant to that specific repository, client, or studio folder.

---

## 2. Using the Open-Source Antigravity Skill Vault (`rmyndharis/antigravity-skills`)

[`rmyndharis/antigravity-skills`](https://github.com/rmyndharis/antigravity-skills) provides **307+ curated Agent Skills** adapted to Antigravity's `.agents/skills/<name>/SKILL.md` format across **9 categories**:

| Vault Category | Count | High-Value Example Skills | Pairs With Projects 39 Skill |
| :--- | :--- | :--- | :--- |
| **`development`** | ~113 | `python-pro`, `typescript-pro`, `rust-pro`, `golang-pro`, `fastapi-pro`, `nextjs-app-router-patterns` | `software-development-lifecycle` |
| **`infrastructure`** | ~40 | `kubernetes-architect`, `terraform-module-library`, `helm-chart-scaffolding`, `gitops-workflow`, `cloud-architect` | `software-development-lifecycle`, `requirements-planning-deployment-maintenance-control`, `networking-cybersecurity-and-qa-qc` |
| **`data-ai`** | ~36 | `data-engineer`, `dbt-transformation-patterns`, `spark-optimization`, `rag-implementation`, `prompt-engineering-patterns` | `ai-ml-training-evaluation-and-data-platforms`, `data-research-and-intelligence` |
| **`business`** | ~31 | `business-analyst`, `content-marketer`, `competitive-landscape`, `customer-support`, `backtesting-frameworks` | `business-strategy-and-operations`, `executive-ceo-and-organizational-leadership`, `sales-customer-success-and-support` |
| **`security`** | ~29 | `security-auditor`, `threat-modeling-expert`, `sast-configuration`, `auth-implementation-patterns` | `networking-cybersecurity-and-qa-qc`, `legal-compliance-risk-and-governance`, `universal-quality-audit-and-mastering` |
| **`workflow`** | ~19 | `antigravity-skills-manager`, `conductor-implement`, `workflow-orchestration-patterns`, `changelog-automation` | `antigravity-power-workflows`, `automation-and-personal-systems` |
| **`architecture`** | ~18 | `architecture-patterns`, `c4-architecture-c4-architecture`, `microservices-patterns`, `architecture-decision-records` | `idea-interrogation-and-planning`, `software-development-lifecycle` |
| **`testing`** | ~14 | `tdd-workflows-tdd-cycle`, `e2e-testing-patterns`, `unit-testing-test-generate`, `bats-testing-patterns` | `software-development-lifecycle`, `universal-quality-audit-and-mastering` |
| **`general`** | ~7 | `accessibility-compliance-accessibility-audit`, `article-illustrations`, `context-management-context-save` | `digital-design-and-prototyping`, `writing-and-editorial-mastery` |

### Selective CLI Search & Installation Commands
 *(Always inspect installed third-party `SKILL.md` files once before committing them to your repo, per rule [`04-security-privacy-and-safety`](../.agents/rules/04-security-privacy-and-safety.md).)*

```bash
# 1. Search by domain keyword
npx @rmyndharis/antigravity-skills search business
npx @rmyndharis/antigravity-skills search kubernetes

# 2. Install one targeted skill into the current workspace (.agents/skills/)
npx @rmyndharis/antigravity-skills install business-analyst

# 3. Install by curated bundle or tag
npx @rmyndharis/antigravity-skills install --bundle core-dev
npx @rmyndharis/antigravity-skills install --tag security
```

---

## 3. Sharing Skills Across Local Workspaces Without Copying (`skills.json`)

Instead of copying folders into every project on your machine, register **Projects 39** (or **Projects 23 / 24**) inside any workspace's `.agents/skills.json` with optional `include_only` filtering:

```json
{
  "entries": [
    {
      "path": "/absolute/path/to/Projects39/.agents/skills",
      "include_only": [
        "antigravity-power-workflows",
        "idea-interrogation-and-planning",
        "business-strategy-and-operations",
        "marketing-growth-and-copywriting",
        "universal-quality-audit-and-mastering"
      ]
    }
  ]
}
```

---

## 4. Composing Projects 23, 24, 29, and 39 Together

| Repository | Specialization | When to Layer It In |
| :--- | :--- | :--- |
| **Projects 39** *(this repo)* | **Universal Antigravity & All-AI Operating System Across IT & Non-IT** (20 universal rules, 36 cross-domain skills, 9 Antigravity playbooks, 18 reference, casebook, recruitment & certification manuals) | Every workspace—agent harnesses/guardrails, business, `Stock/FX/Crypto` markets, `Senior->CEO` leadership, `Requirements->Control` & work dashboards, design/posters, production/bumpers, AI/data, security, Web3, quantum, hardware, software, `roadmap.sh` practice, `JobHunter`/portfolios, languages/exams, or personal life |
| **Projects 23** | **Deep Production Software Engineering** (40 verified coding lifecycle & domain skills, CI linters, `tech-lookup.mjs`, runnable Node/Python service templates) | Heavy backend, distributed systems, ML/RAG, cloud SRE, and strict CI codebases |
| **Projects 24** | **Deep Digital Design, Front-End & Media Pipelines** (52 design/UI/media skills, 470+ design references, Figma -> DTCG token compiler, axe-core & FFmpeg pipelines) | Production design systems, WCAG/Lighthouse-critical web/mobile apps, commercial media pipelines |
| **Projects 29** | **Deterministic Motion Graphics Studio (`frame = f(t)`)** (11-folder self-contained episode generator + `check-variation.mjs` registry uniqueness enforcement) | Serialized short-form/long-form video studios requiring mathematical frame determinism and guaranteed episode-to-episode visual/sonic uniqueness |

---

## 5. High-Leverage Official Antigravity Marketplace Plugin Shelves

Open **Plugins -> Marketplace** in the Antigravity App (or ask the agent to search via `search_marketplace`) when your task touches external platforms or specialized viewers:

- **Google Workspace**: Google Drive, Google Docs, Google Sheets, Gmail, Calendar (live office & business ops).
- **Build with Google**: Gemini API, Firebase, Flutter/Dart, Android CLI & Device Hub, Chrome DevTools, Google Maps Platform, Google Developer Knowledge.
- **Design, Creative & Media**: Figma (design tokens & Code Connect), Canva (brand & social assets).
- **Robotics & Hardware Engineering**: CAD and Simulation (live 3D CAD viewer, PCB/DXF/schematics, FEA/CFD/SPICE, 3D printing), Robotics Overview.
- **Science & Research**: Scientific Literature (OpenAlex, arXiv, bioRxiv, Europe PMC, ClinicalTrials, openFDA, interactive Citation Audit & Dataset Viewers), Structural Biology (AlphaFold, PDB, Mol* 3D Sidecar Viewer), Genomics, Chemistry (RDKit, ChEMBL, PubChem), Mass Spectrometry, Earth Science.
- **Productivity & Business**: GitHub, Notion, Linear, Obsidian, Stripe, Zapier, Supabase, Cloudflare, Vercel, Context7.

For the full verified table of live Marketplace catalog IDs (`antigravity-plugins-official/...` and `antigravity-plugins-partners/...`) alongside headless local CLIs, see [`UNIVERSAL-TOOLKIT.md`](UNIVERSAL-TOOLKIT.md). For primary standards and peer-reviewed papers, see [`UNIVERSAL-REFERENCES.md`](UNIVERSAL-REFERENCES.md).
