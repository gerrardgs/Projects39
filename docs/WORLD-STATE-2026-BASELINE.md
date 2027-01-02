# Dated reference checks for laws, standards, exams and platforms

Reviewed 29–30 December 2026. Use these entries for issue spotting. Linked passages identify evidence for specific points. Treat other release forecasts, product versions, platform limits and technical details as unverified until checked with the issuing body. Get qualified advice for decisions governed by local law.

---

## 1. Global AI, Data Privacy & Digital Platform Law (Late-2026 Status)

| Framework | Jurisdiction | Scope and dates to check |
| :--- | :--- | :--- |
| **[EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)** | EU | [Regulation 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) is dated 8 July 2026 and entered into force on 27 July. Article 50 generally applies from 2 August 2026. Providers of covered synthetic-content systems placed on the market before that day had until 2 December 2026 for Art. 50(2) marking. The amended Art. 113 phases in Chapter III sections 1–3 on 2 December 2027 for Art. 6(2) / Annex III and 2 August 2028 for Art. 6(1) / Annex I. Check the role, exclusions and Art. 111 transition for existing systems. |
| **ISO/IEC 42001** | International | A management system standard. Check actual procurement terms and separate statutory duties. |
| **Personal data protection** | Indonesia | [Indonesia’s Law 27/2022](https://jdih.komdigi.go.id/produk_hukum/view/id/832/t/crc32/) already requires a controller to give written notice of a personal data protection failure to the data subject and the institution within 3 × 24 hours (Art. 46). Public notice is also required in certain cases. High-risk processing requires an impact assessment (Art. 34). [Kendal’s government reports](https://kendalkab.go.id/berita/perkuat-tata-kelola-keamanan-spbe-dan-kesiapan-pdp-diskominfo-kendal-gelar-asistensi-manajemen-risiko-bersama-bssn) that implementing regulation PP 33/2026 takes effect on 16 January 2027. Confirm its text and current notification channel with local counsel. |
| **Personal data breach** | EU | Under [GDPR Arts. 33–34](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/), a processor informs the controller without undue delay. A controller informs the competent authority without undue delay and, where feasible, within 72 hours of awareness unless risk to individuals is unlikely. Explain delay, document breaches and assess communication to individuals separately for likely high risk, subject to exceptions. |
| **EU Digital Services Act (`DSA`) Article 40** | European Union | Operational **DSA Data Access Portal** under the Delegated Act on Data Access, enabling vetted & public-data systemic-risk research across VLOPs/VLOSEs. |

---

## 2. Cybersecurity, Post-Quantum Cryptography & Quantum Hardware (Late-2026 Status)

- **OWASP Top 10:2025**: `#1 A01:2025 Broken Access Control` (now folding in **SSRF**), `#2 A02:2025 Security Misconfiguration`, **`#3 A03:2025 Software Supply Chain Failures`** (elevated to reflect slopsquatting, poisoned packages, and CI compromises), `#4 Cryptographic Failures`, `#5 Injection`, `#6 Insecure Design`, `#7 Authentication Failures`, `#8 Software/Data Integrity Failures`, `#9 Security Logging & Alerting Failures`, `#10 Mishandling of Exceptional Conditions`.
- **NIST Post-Quantum Cryptography (`FIPS 203/204/205`, `HQC`, `NIST IR 8547`)**:
  - Finalized standards: **`FIPS 203` (`ML-KEM`)**, **`FIPS 204` (`ML-DSA`)**, **`FIPS 205` (`SLH-DSA`)**; **`HQC`** selected (March 2025) as code-based backup KEM; **`FIPS 206` (`FN-DSA`)** in development.
  - [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) sets a transition under NIST standards and guidelines. Quantum-vulnerable public-key cryptography is deprecated after 2030 and disallowed after 2035. Some US federal systems have earlier deadlines. Check the applicable profile before selecting algorithms and parameters.
- **Quantum Hardware Context**: Below-threshold surface-code quantum error correction demonstrated empirically (**Google Willow**—logical error rate decreases as physical qubit grid scales); industry roadmaps (**IBM Starling `2029`**, Quantinuum, Microsoft) remain focused on fault-tolerant logical-qubit scaling over the late-2020s/early-2030s horizon.

---

## 3. Blockchain, Web3 & Digital Asset Regulation (Late-2026 Status)

- **EU crypto-asset services.** [MiCA Arts. 59–60 and 143](https://eur-lex.europa.eu/eli/reg/2023/1114/oj/eng) set the latest grandfathering endpoint at 1 July 2026, with earlier cutoffs possible. Check CASP authorization or eligibility and notification under Art. 60 for an already regulated institution. Check token issuance obligations separately.
- **US GENIUS Act.** The [Office of the Comptroller of the Currency](https://www.occ.gov/news-issuances/news-releases/2026/nr-occ-2026-92.html) states that the Act and its implementing rule take effect on 18 January 2027. Check issuer category and separate rulemaking before relying on specific reserve or reporting requirements.
- **Ethereum.** [EIP-7702](https://eips.ethereum.org/EIPS/eip-7702) allows account code delegation. Confirm network, fork activation, current limits and [upgrade status](https://ethereum.org/roadmap/glamsterdam/) on the target network before deployment.
- **[OWASP Smart Contract Top 10:2026](https://scs.owasp.org/sctop10/)**: `SC01` Access Control, `SC02` Business Logic, `SC03` Price Oracle Manipulation, `SC04` Flash Loan–Facilitated Attacks, `SC05` Lack of Input Validation, `SC06` Unchecked External Calls, `SC07` Arithmetic Errors, `SC08` Reentrancy, `SC09` Integer Overflow and Underflow, `SC10` Proxy & Upgradeability.

---

## 4. World Language Proficiency Exams Overhauls (Late-2026 Status)

- **TOEFL iBT.** [ETS](https://www.ets.org/toefl/test-takers/ibt/about/content.html?version=after-jan-2026) advises allowing about two hours. Reading and Listening are adaptive. Since 21 January 2026, [score reports](https://www.ets.org/toefl/test-takers/ibt/scores/understand-scores.html) use 1–6 in half bands, with a comparable overall 0–120 score during the two-year transition.
- **IELTS.** The [One Skill Retake](https://ielts.org/take-a-test/booking-your-test/one-skill-retake) is available once within 60 days for eligible computer tests at participating centres. Check acceptance with the recipient.
- **HSK 3.0 (Mainland Simplified Chinese)**: **Three-stage, nine-level (`HSK 1–9`)** framework (Elementary `1–3`, Intermediate `4–6`, Advanced `7–9`). The first regular `HSK 3.0` sittings for **Levels 1–6** were [announced for 13 December 2026](https://old.chinesetest.cn/gonewcontent.do?flag=kdnew&id=51336883), with delivery to be confirmed by the test center; `HSK 7–9` is a separate combined exam, including translation, that was already running.
- **TOCFL (Taiwan Mandarin)**: **4 Bands / 8 Levels** (`Novice 1–2`, `Band A L1–L2`, `Band B L3–L4`, `Band C L5–L6` mapped to CEFR); Traditional characters mandatory inside Taiwan; Traditional/Simplified option overseas with Taiwanese Mandarin lexicon.
- **UKBI Adaptif (Bahasa Indonesia)**: [three, four or five sections by package](https://ukbi.kemendikdasmen.go.id/assets/panduan/panduan-ukbi-peserta.pdf#page=13), with scores `251–800` across 7 official predicates (*Terbatas, Marginal, Semenjana, Madya, Unggul, Sangat Unggul, Istimewa*) — verify any proposed crosswalk in the [language rule](../.agents/rules/18-multilingual-languages-and-proficiency-exams.md).

---

## 5. Social Media & Public AI Assistant Landscape (Late-2026 Status)

- **Social media.** See the [platform guide](SOCIAL-MEDIA-OSINT-AND-WEB-INTELLIGENCE.md). Treat format and distribution examples as provisional until checked in the intended account, country and posting interface.
- **AI clients.** File limits, browser profiles, user permissions, plans and model names vary. Use the [compatibility guide](ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md) and inspect the selected client.
- **Agent formats.** Check the negotiated [MCP revision](https://modelcontextprotocol.io/) and actual transport and authorization settings. Verify client support for `AGENTS.md` and [Agent Skills](https://agentskills.io/specification). [llms.txt](https://llmstxt.org/) is a proposal for publishing reference material.
