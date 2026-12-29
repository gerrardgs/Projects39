---
name: quantum-computing-and-post-quantum-security
description: "Guides quantum computing algorithms, quantum error correction (surface codes, logical vs physical qubits), Qiskit/Cirq/PennyLane hybrid simulation, cryptographic inventory (CBOM), and NIST Post-Quantum Cryptography migration (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA, HQC, NIST IR 8547 2030/2035 deadlines). Use for quantum computing research, quantum circuits, or enterprise PQC security migration."
---

# Quantum Computing Engineering and Post-Quantum Cryptography (`NIST PQC`)

Separates real quantum information science and urgent enterprise cryptographic migration from vendor hype—covering circuit simulation, fault-tolerant scaling economics, and **NIST IR 8547** post-quantum readiness. Pair with rule [`17-frontier-computing-web3-and-quantum`](../../rules/17-frontier-computing-web3-and-quantum.md).

## 1. Honest Classical-vs-Quantum Triage (Anti-Hype Gate)

Before designing a quantum circuit, answer three questions quantitatively:
1. **What is the best known classical baseline?** (Tensor networks, simulated annealing, Monte Carlo, `GUROBI`/`OR-Tools` MILP, or DFT/CCSD(T) in chemistry). Never compare a quantum circuit only against naive brute force!
2. **Data Loading (`QRAM`) Bottleneck Check**: If an algorithm requires loading gigabytes of unstructured classical tabular data into amplitude-encoded quantum states, state preparation (`O(N)`) destroys exponential speedup—use classical ML instead.
3. **Physical vs Logical Qubit Resource Estimation**: Distinguish noisy physical NISQ gate counts/depths ($T_1/T_2$ decoherence, 2-qubit gate fidelity `~99.5%–99.9%`) from fault-tolerant **logical qubits** protected by quantum error correction (such as surface codes demonstrated below threshold on **Google Willow**, and targeted in **IBM's Starling** fault-tolerant roadmap). Estimate logical qubit count + `T`-gate / magic-state distillation overhead honestly.

## 2. Quantum Circuit & Hybrid Algorithm Workflow (`Qiskit` / `Cirq` / `PennyLane`)

1. **Start on Exact Statevector / Stabilizer Simulators**: Verify unitarity, gate decompositions, symmetries, and noiseless expectation values on small qubit counts (`n <= 24` statevector; `n >> 100` Clifford/stabilizer via `Stim` for QEC research).
2. **Inject Realistic Noise Models**: Simulate depolarizing, readout, and thermal-relaxation noise matching target hardware topology (coupling map + native gate set transpilation) *before* spending real QPU queue credits.
3. **Error Mitigation vs Error Correction**: For near-term hardware experiments, apply Zero-Noise Extrapolation (`ZNE`), Readout Error Mitigation, and Dynamical Decoupling—and check barren-plateau gradient variance on variational (`VQE`/`QAOA`) ansätze.

## 3. Enterprise Post-Quantum Cryptography (`PQC`) Migration Playbook

**Urgency**: Adversaries harvesting encrypted traffic today (*"Harvest Now, Decrypt Later"*) can decrypt data with multi-year confidentiality lifetimes once cryptographically relevant quantum computers (`CRQCs`) arrive. Follow **NIST IR 8547 (finalized October 2026)** and **NSA CNSA 2.0**:
- **Hard Deadlines (`NIST IR 8547`)**: Legacy quantum-vulnerable public-key algorithms (`RSA`, `ECDSA`, `EdDSA`, `ECDH`, finite-field `DH`—broken by Shor's algorithm) are **deprecated after 2030** and **disallowed after 2035** (`AES-256` and `SHA-384/SHA-512` remain quantum-safe against Grover's quadratic speedup).
- **Approved Replacement Standards**:
  - *Key Encapsulation / TLS & VPN Key Exchange*: **NIST FIPS 203 (`ML-KEM`, e.g. `ML-KEM-768` / `ML-KEM-1024`)**, often deployed initially in **hybrid mode** (`X25519MLKEM768` in TLS 1.3 / SSH) during transition; **HQC** selected (March 2025) as code-based backup KEM.
  - *Digital Signatures (Code Signing, PKI, Auth)*: **NIST FIPS 204 (`ML-DSA`)** primary lattice signature; **NIST FIPS 205 (`SLH-DSA`)** conservative stateless hash-based signature; **FIPS 206 (`FN-DSA`)** compact lattice signature (in development).
- **4-Step Migration Execution**:
  1. Generate a **Cryptographic Bill of Materials (`CBOM`)** scanning certificates, TLS endpoints, SSH keys, JWT signers, VPNs, firmware bootloaders (note hardware immutable boot ROMs need `SLH-DSA`/`ML-DSA` *now* because devices ship for 10+ years!), and KMS/HSM support.
  2. Audit packet/buffer size impacts (`ML-KEM` and `ML-DSA` keys/signatures are kilobytes rather than 32–64 bytes—verify TLS handshake fragmentation, UDP/DNSSEC MTU, and certificate chain sizes!).
  3. Build **crypto-agility** (algorithm identifiers parameterized behind standard libraries like `BoringSSL`/`OpenSSL 3.5+`/`liboqs`—never hand-roll lattice math!).
  4. Roll out hybrid TLS/KEM on external data-in-transit first, followed by PKI/code-signing cutover well ahead of 2030.

- **Practitioner Trap & Fix (`Case 33`)**: Multi-kilobyte hybrid `ML-KEM` (`FIPS 203`) TLS keyshares can stall behind legacy `1500`-byte `MTU` middleboxes—canary-test `X25519MLKEM768` fragmentation from a full `CBOM` and drill `#48` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 4. Verification Checklist

- [ ] Quantum claims distinguish physical vs error-corrected logical qubits and compare against strong classical baselines
- [ ] Zero custom home-grown cryptography; only vetted `FIPS 203/204/205` implementations used
- [ ] `CBOM` inventory accounts for key/signature byte-size expansion (`MTU`/handshake tests) and 2030/2035 `NIST IR 8547` milestones
