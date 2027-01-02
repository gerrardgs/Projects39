---
name: networking-cybersecurity-and-qa-qc
description: "Covers computer networking (TCP/IP, DNS, TLS, BGP, Zero-Trust), cybersecurity auditing (OWASP Top 10:2025, ASVS, supply-chain security, incident response), software QA engineering, and non-IT industrial/service QA vs QC (ISO 9001, Six Sigma DMAIC, SPC, FMEA, CAPA). Use for network troubleshooting, security hardening, software testing, or physical/operational quality assurance and quality control."
---

# Computer Networking, Cybersecurity, and Universal QA / QC (IT & Non-IT)

Unifies network engineering, modern cybersecurity defense, and systematic **Quality Assurance (`QA` — process defect prevention) + Quality Control (`QC` — output defect detection)** across both digital infrastructure and physical/service industries. Pair with rule [`17-frontier-computing-web3-and-quantum`](../../rules/17-frontier-computing-web3-and-quantum.md).

## 1. Layered Network Architecture & Deterministic Troubleshooting

Diagnose connectivity, latency, and packet drops bottom-up with concrete probes—never disable TLS verification or open `0.0.0.0/0` firewall rules to "test":
1. **Link & IP / Routing (`L1–L3`)**: Interface state, subnet/CIDR overlap, route tables, `MTU` / PMTU blackholes (`1500` vs VPN/tunnel `1420/1380`), NAT/egress rules.
2. **Transport & Crypto (`L4–L6`)**: Socket listen address (`127.0.0.1` loopback trap inside containers vs `0.0.0.0` / specific interface), TCP handshake/retransmits, `QUIC`/UDP blocks, TLS 1.3 certificate chain, SANs, expiration, and OCSP/ALPN.
3. **DNS & Application (`L7`)**: Authoritative vs recursive resolver TTLs, split-horizon DNS, `SPF/DKIM/DMARC` mail auth, HTTP/2 & HTTP/3 proxy timeouts, CORS/CSP headers, and Zero-Trust mTLS / WireGuard / identity-aware proxies.

## 2. Cybersecurity Hardening & Incident Readiness (OWASP Top 10:2025)

- **Triage existing findings.** Record the report, affected revision, evidence, disposition and owner. Check what the change means for permissions and defaults. Require evidence for a false-positive decision and a regression check for a fix. Treat a suggested security tool as a [separate review](../agent-harness-setup-guardrails-and-subagents/references/social-skill-intake.md).

- **Preventive Controls**:
  - `A01:2025 Broken Access Control (incl. SSRF)`: Default-deny server-side object/tenant checks on every route + outbound URL/IP allowlisting blocking cloud metadata (`169.254.169.254`) and RFC1918 internal ranges.
  - `A02:2025 Security Misconfiguration` & `A04 Cryptographic Failures`: Private buckets, strict security headers (`CSP`, `HSTS`, `X-Content-Type-Options`), modern AEAD (`AES-256-GCM` / `ChaCha20-Poly1305`), Passkeys/WebAuthn or Argon2id password hashing, and PQC transition inventory (`NIST IR 8547`).
  - `A03:2025 Software Supply Chain Failures`: Lockfile integrity hashes, commit-SHA-pinned CI actions, SBOM generation, `gitleaks` secret scanning, and registry verification before installing packages.
- **Incident response.** Run notification assessment alongside containment, evidence preservation, recovery and review. Log detection and awareness separately. Use the [legal checklist](../legal-compliance-risk-and-governance/SKILL.md) for jurisdiction, risk, recipients and deadlines.

## 3. Universal QA vs QC (Software IT & Industrial/Service Non-IT)

| Dimension | Quality Assurance (`QA` — Process Focus) | Quality Control (`QC` — Deliverable Focus) |
| :--- | :--- | :--- |
| **Core Mission** | Design the workflow so defects *cannot* easily occur | Inspect/test the finished output to reduce defects reaching the customer |
| **Software / IT** | Architecture seams, strict types, TDD, CI gates, threat modeling, contract schemas (`Pact`/OpenAPI), chaos game days | Unit/integration/Playwright E2E runs, fuzz/property tests, `axe-core` a11y scans, SAST/DAST, canary synthetic probes |
| **Manufacturing / Hospitality / Healthcare / Ops (Non-IT)** | `ISO 9001` SOPs, poka-yoke fixtures, supplier qualification, staff training certification, `FMEA` (Failure Mode & Effects Analysis) | Incoming material checks, Statistical Process Control (`SPC` control charts), Golden Sample comparison, `ISO 2859-1` **AQL** lot sampling, mystery-shopper / pre-shipment audits |

- **Closed-Loop `CAPA` (Corrective and Preventive Action)**: Every escaped QC defect must trigger a 5-Whys root-cause trace updating the upstream QA process and check whether corrective action reduces recurrence.

- **Cases 04, 08, 10 and 12.** Test actual network exposure and tenant authorization. A predictable ID alone does not demonstrate a leak. Three nested layers making three total attempts each can cause 27 downstream calls. Three retries plus the first attempt at each layer allow 64. Bound attempts and elapsed time. See the [casebook](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 4. Verification Checklist

- [ ] Network & security findings backed by observed packet/config/boundary evidence (zero speculative alarms)
- [ ] Supply-chain, access-control, and breach-logging controls verified against `OWASP Top 10:2025`
- [ ] Both upstream `QA` prevention gates and downstream `QC` acceptance criteria explicitly defined
