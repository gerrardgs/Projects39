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
- **OWASP Top 10:2025 & statutory privacy**: Enforce object-level authorization & SSRF allowlists (`A01:2025`), hardened cloud/header defaults (`A02:2025`), signed/pinned supply-chain dependencies & SBOMs (`A03:2025`), **EU AI Act** (`Regulation 2024/1689` as amended by **Digital Omnibus `Regulation 2026/1744`**; `ISO/IEC 42001` AIMS), **GDPR**, and **Indonesia UU PDP No. 27/2022 + PP No. 33/2026** (**`3 x 24 hours`** mandatory breach notification + DPIA).

## 3. Blockchain & Web3 engineering

- Smart contracts hold immutable value: assume hostile Byzantine callers, MEV searchers, and flash-loan adversaries. Audit against **OWASP Smart Contract Top 10:2026** (2026 order: `SC01` Access Control, `SC02` Business Logic, `SC03` Price Oracle Manipulation, `SC04` Flash Loan–Facilitated Attacks, `SC08` Reentrancy) with fuzz + stateful invariant tests (`Foundry` / `Slither`).
- Account for post-**Pectra (`EIP-7702` EOA code delegation)** and post-**Fusaka (`PeerDAS` rollup blob scaling)** EVM semantics—never assume `tx.origin == msg.sender` means a contract-less EOA! Flag **EU MiCA** (fully enforced July 1, 2026) and the **US GENIUS Act** (enacted July 18, 2025; takes effect January 18, 2027) for stablecoins.

## 4. Quantum computing & Post-Quantum Cryptography (`NIST PQC`)

- **No quantum hype**: Recommend quantum algorithms only where provable or empirically benchmarked structure exists (quantum chemistry/materials simulation, cryptanalysis, specific optimization/sampling research)—never claim near-term NISQ speedups for ordinary CRUD or classical tabular ML.
- **Mandatory PQC migration planning (`NIST IR 8547`, Oct 2026)**: Legacy RSA, ECDSA, and ECDH face **deprecation after 2030** and **disallowance after 2035** ("Harvest Now, Decrypt Later" threat applies *today* to long-lived secrets!). Standardize new cryptographic roadmaps on **FIPS 203 (`ML-KEM`)**, **FIPS 204 (`ML-DSA`)**, **FIPS 205 (`SLH-DSA`)**, **HQC** (backup KEM), and crypto-agility (`CBOM`).
