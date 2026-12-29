# Software Quality, Architecture, and AI/AppSec Standards Reference

Primary international standards and verification models for [`software-development-lifecycle`](../SKILL.md).

---

## 1. ISO/IEC 25010:2023 Product Quality Model (All 9 Characteristics)

Use this checklist to turn vague non-functional requirements ("make it enterprise-grade") into measurable engineering specs:

1. **Functional Suitability** (completeness, correctness, appropriateness)
2. **Performance Efficiency** (time behavior `p50/p95/p99`, resource utilization, capacity ceilings)
3. **Compatibility** (co-existence, interoperability via standard schemas/protocols)
4. **Interaction Capability** *(evolved from Usability in 2023)* (recognizability, learnability, operability, user error protection, user engagement, inclusivity/WCAG 2.2 AA, user assistance, self-descriptiveness)
5. **Reliability** (faultlessness, availability SLO, fault tolerance/bulkheads, recoverability `RTO/RPO`)
6. **Security** (confidentiality, integrity, non-repudiation, accountability, authenticity, resistance)
7. **Maintainability** (modularity, reusability, analyzability, modifiability, testability)
8. **Flexibility** *(evolved from Portability in 2023)* (adaptability, scalability, installability, replaceability)
9. **Safety** *(added as top-level characteristic in 2023)* (operational constraint, risk identification, fail-safe design, hazard warning, safe integration)

---

## 2. Authoritative Software, API & Agentic Security Standards

| Standard / Framework | Primary Reference & What It Enforces |
| :--- | :--- |
| **IEEE SWEBOK Guide V4.0** | Authoritative Software Engineering Body of Knowledge across requirements, architecture, construction, testing, maintenance, ops, quality, security, and engineering economics |
| **OWASP ASVS 5.0 & OWASP Top 10** | Application Security Verification Standard (L1 baseline, L2 sensitive data, L3 critical infrastructure) and web/API vulnerability classes |
| **OWASP Top 10 for LLM & Agentic Apps (`genai.owasp.org`)** | Prompt injection, sensitive info disclosure, supply-chain/slopsquatting, excessive agency, tool misuse, multi-agent trust boundaries, and unbounded token/cost consumption |
| **NIST AI RMF 1.0 (`AI 100-1`) & GenAI Profile (`AI 600-1`)** | `GOVERN`, `MAP`, `MEASURE`, `MANAGE` risk lifecycle for generative and agentic AI systems (`doi:10.6028/NIST.AI.600-1`) |
| **IETF RFC 9457 & RFC 9700** | `RFC 9457` Problem Details for HTTP APIs (standard machine-readable JSON errors); `RFC 9700` Best Current Practice for OAuth 2.0 Security (PKCE, exact redirect matching, no implicit flow) |
| **DORA Metrics (`dora.dev`)** | Deployment Frequency, Lead Time for Changes, Change Failure Rate, Failed Deployment Recovery Time, and Deployment Rework Rate |
| **OpenTelemetry (`opentelemetry.io`) & W3C Trace Context** | Vendor-neutral distributed tracing (`traceparent`), structured logs, and metrics correlation |
