---
trigger: model_decision
description: "Activate for computer networks, AI/ML training and evaluation, data platforms, cybersecurity (OWASP 2025, UU PDP, EU AI Act), blockchain/Web3 (MiCA, GENIUS Act, EVM/Solidity), and quantum computing / post-quantum cryptography (NIST PQC)."
---

# R-17: Networks, AI Train/Test, Cybersecurity, Web3, and Quantum Computing

## 1. AI/ML train/test integrity & data platforms

- **Zero data leakage**: Split `Train / Validation / Held-Out Test` **before** normalization, imputation, oversampling, feature selection, or embedding indexing—and split by **entity, user, or time horizon** (`temporal split`), never random row shuffling on time-series or grouped user events.
- **Beat a dumb baseline first**: Always benchmark complex deep-learning or multi-agent pipelines against a simple regularized baseline (`logistic regression / LightGBM / BM25 / single prompt`) on cost, latency (`p95`), and held-out accuracy.

## 2. Networks & modern cybersecurity (late-2026 baseline)

- **Layered network diagnosis**: Debug strictly by layer (`Physical/Link -> IP/Routing/MTU -> TCP/TLS/QUIC -> DNS -> HTTP/Application Authz`) using measured packet/socket evidence rather than blind firewall disabling.
- **Security and compliance.** Check authorization, secure configuration and software supply chains against [OWASP](https://owasp.org/Top10/2025/). Map separate privacy and AI duties by role and jurisdiction in the [legal checklist](../skills/legal-compliance-risk-and-governance/SKILL.md).

## 3. Blockchain & Web3 engineering

- Smart contracts hold immutable value: assume hostile Byzantine callers, MEV searchers, and flash-loan adversaries. Audit against **OWASP Smart Contract Top 10:2026** (2026 order: `SC01` Access Control, `SC02` Business Logic, `SC03` Price Oracle Manipulation, `SC04` Flash Loan–Facilitated Attacks, `SC08` Reentrancy) with fuzz + stateful invariant tests (`Foundry` / `Slither`).
- Account for post-**Pectra (`EIP-7702` EOA code delegation)** and post-**Fusaka (`PeerDAS` rollup blob scaling)** EVM semantics—never assume `tx.origin == msg.sender` means a contract-less EOA! Flag **EU MiCA** (check Arts. 59, 60 and 143 for the applicable route) and the **US GENIUS Act** (enacted July 18, 2025; takes effect January 18, 2027) for stablecoins.

## 4. Quantum computing & Post-Quantum Cryptography (`NIST PQC`)

- **No quantum hype**: Recommend quantum algorithms only where provable or empirically benchmarked structure exists (quantum chemistry/materials simulation, cryptanalysis, specific optimization/sampling research)—never claim near-term NISQ speedups for ordinary CRUD or classical tabular ML.
- **PQC planning.** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) sets a transition under NIST standards and guidelines. Quantum-vulnerable public-key cryptography is deprecated after 2030 and disallowed after 2035. Some US federal systems have earlier deadlines. Check the applicable profile before selecting algorithms and parameters. Distinguish finalized FIPS 203, 204 and 205 from candidates under standardization.
