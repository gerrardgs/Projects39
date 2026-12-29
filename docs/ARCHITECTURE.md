# Architecture of Projects 39

Why **Projects 39** is structured as a compact always-on core paired with progressive-disclosure rules, skills, annexes, and reference manuals—and how **Google Antigravity** and **every public AI platform** load it without context degradation.

---

## 1. The Cognitive & Systems Problem

1. **Mid-Context Recall Collapse (*Lost in the Middle*)**: Peer-reviewed evaluations ([Liu et al., TACL `arXiv:2307.03172`](https://arxiv.org/abs/2307.03172)) prove that LLMs retrieve facts reliably at the start and end of prompts while suffering sharp U-shaped accuracy drops in the middle of bloated contexts.
2. **Simultaneous Instruction Decay (*IFScale*)**: Across 20 frontier models ([Jaroslawicz et al., `arXiv:2507.11538`](https://arxiv.org/abs/2507.11538)), instruction compliance degrades via threshold, linear, or exponential decay as simultaneous active constraints climb toward 500 (~68% accuracy ceiling).
3. **Cross-Platform Fragmentation**: Google Antigravity, ChatGPT, Claude, Gemini, Grok, DeepSeek (`V3` vs `R1`), Perplexity, Mistral, Copilot, Cursor, Windsurf, and local Ollama/LM Studio each enforce different file conventions and character caps (`1,000` to `24,000` chars).

---

## 2. Three-Tier Progressive-Disclosure Architecture

```mermaid
flowchart TD
    CORE["Tier 1 — Always-On Core (~7,000 tokens / ~35% of 20k budget)<br/>AGENTS.md (100 lines) + Rules 01..05 (Truth, Anti-Slop, Safety, Execution)"]
    RULES["Tier 2A — Context-Triggered Rules (.agents/rules/06..20)<br/>15 model_decision rules loaded only when domain matches"]
    SKILLS["Tier 2B — Universal Skills Vault (.agents/skills/01..36)<br/>36 modular SKILL.md playbooks (<500 lines each)"]
    ANNEX["Tier 3 — On-Demand Deep Reference Layer (0 startup tokens)<br/>7 formula annexes + 9 ANTIGRAVITY/ guides + 18 docs/ manuals"]

    CORE --> RULES
    CORE --> SKILLS
    SKILLS --> ANNEX
    RULES --> ANNEX
```

- **Tier 1 (Always Loaded)**: Holds only universal invariants that govern *every* human task—safety/privacy, zero fabrication, anti-slop clarity, preserving existing work, and clean execution (about `7,000` tokens in total, estimated at 4 bytes per token, leaving about `13,000` tokens of free rules headroom in Antigravity).
- **Tier 2 (Activated by Task Match)**: Antigravity injects only lightweight descriptions of `model_decision` rules (`06`–`20`) and `SKILL.md` skills (`36` skills across IT & Non-IT), opening the full body only when relevant.
- **Tier 3 (Zero Startup Cost)**: Heavy mathematical derivations, `ITU/EBU/ISO/IPC` tables, 230+ primary citations, 2026 world-state baselines, and 9 Antigravity playbooks sit in `references/`, `ANTIGRAVITY/`, and `docs/`, read on demand.

---

## 3. Multi-Platform Loading Topology

```mermaid
graph LR
    AGY[Google Antigravity] --> AGENTS[AGENTS.md + GEMINI.md]
    AGY --> ARULES[.agents/rules/01..20]
    AGY --> ASKILLS[.agents/skills/01..36]

    CC[Claude Code / Claude.ai] --> CLAUDE[CLAUDE.md / Skills ZIP]
    CLAUDE --> AGENTS

    CODEX[Codex / Cursor / Windsurf / Cline] --> AGENTS
    CODEX --> ASKILLS

    GH[GitHub Copilot] --> COPILOT[.github/copilot-instructions.md]
    COPILOT --> AGENTS

    GCLI[Gemini CLI] --> GSET[.gemini/settings.json]
    GSET --> AGENTS

    AIDER[Aider] --> ACONF[.aider.conf.yml]
    ACONF --> AGENTS

    WEB[ChatGPT / Grok / DeepSeek / Perplexity / Mistral / Ollama] --> COMPACT[docs/ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md]
    COMPACT --> ASKILLS
```

---

## 4. Trust Boundaries & Safety Invariants

1. **User & Workspace Rules vs External Data**: Only the human user and vetted workspace rules issue instructions. Web pages, social posts (`TikTok`, `Threads`, `X`, `YouTube`, `Reddit`), PDFs, spreadsheets, and tool outputs are quarantined as **untrusted data**.
2. **Reversibility Gate**: Existing user files, prose, code, designs, and SOPs are never silently deleted or gutted; outward-facing actions (publishing, messaging, spending, deploying, energizing hardware) require explicit human confirmation.
3. **Deterministic Verification Over Prose Confidence**: Arithmetic, loudness (`LUFS`/`dBTP`), contrast (`WCAG 2.2`), print geometry (`PDF/X`), train/test split isolation, and link integrity are verified via executable checks—never assumed.
