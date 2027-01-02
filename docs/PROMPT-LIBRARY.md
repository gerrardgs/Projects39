# Universal Prompt Library (All Aspects of Work & Life)

Replace each `<placeholder>` with your own details. Check which commands and [skills](../.agents/SKILLS.md) your assistant can use. If a command is unavailable, describe the action in ordinary language and supply the relevant instructions. Review external actions and sensitive inputs before running a prompt.

---

## 1. Google Antigravity Power Workflows

### 1.1 Pre-Project Interrogation + Blueprint (`/plan /grill-me`)
```text
/plan /grill-me I want to <describe project, business offer, technical build, or life plan>.
Constraints: <budget, deadline, tools, non-goals>. Success metric: <target>.
Use the idea-interrogation-and-planning skill: interrogate my hidden assumptions and edge cases
one question at a time with recommended defaults, then produce a checkable Implementation Plan Artifact.
```

### 1.2 Autonomous Competitor & Market Teardown (`/browser`)
```text
/browser Use the data-research-and-intelligence skill. Visit <URL 1>, <URL 2>, and <URL 3>.
Navigate their public pricing, onboarding/checkout flow, and core product pages. Compile an
Artifact comparison matrix covering exact pricing tiers, limits, positioning hooks, trust proof,
and UX friction points. Record access dates and mark gated pages UNVERIFIED rather than guessing.
```

### 1.3 Figma-Free Interactive Prototype / Calculator
```text
Use the digital-design-and-prototyping skill. Build a self-contained interactive HTML Artifact
for <product mockup / ROI calculator / dashboard> targeted at <audience>. Use real domain copy,
light/dark theme variables, WCAG 2.2 AA contrast, and all interactive states (default, empty,
error, mobile 360px). Embed inline with <agent-embed> only if <= 450px tall; otherwise deliver
as a standalone side-pane Artifact.
```

### 1.4 Recurring Background Automation (`/automation`)
```text
/automation Use the automation-and-personal-systems skill. Help me set up a scheduled automation
running <every weekday at 8:30 AM in Asia/Jakarta> that <checks X and writes a concise digest to Y>.
Preview the task without external actions. Show the permissions, timezone, next run and Paused state.
Leave it paused for review.
```

### 1.5 Crystallize Session Into Permanent Skill (`/learn`)
```text
/learn Distill the workflow, domain constraints, and corrections we verified in this session into
a reusable progressive-disclosure skill under .agents/skills/<skill-name>/SKILL.md (under 500 lines,
valid YAML frontmatter) and add it to .agents/SKILLS.md without overwriting existing rules.
```

### 1.6 Multi-File Parallel Audit (`/swarm` or `run_workflow`)
```text
Use the antigravity-power-workflows skill. We need to audit all items under <@folder/> against
<criteria>. Fan out parallel flash-tier workers via run_workflow with a strict JSON output schema
and a tested runtime limit, then aggregate confirmed issues ranked by severity into one Artifact.
```

### 1.7 Refresh a saved reference and test a new idea
```text
Use Projects 39 for <task, audience, region and time period>. Start with the closest local skill
and one relevant example. If you can access the project, use the source review guide and the
practice library. Otherwise, work from the material I provide and say what is unavailable.
Identify the assumption most likely to change the result. Check the current primary source,
then look outside the saved list for an independent source, counterexample or new approach.
Show the dated evidence and any disagreement. Separate the idea from the facts. Apply one
original adaptation to my task, test it against a baseline where feasible and report the result.
If the evidence is incomplete, state exactly what remains unresolved and when to check again.
```

---

## 2. Business Strategy, Finance & Operations

### 2.1 Unit Economics & Viability Stress Test
```text
Use the business-strategy-and-operations skill. Business model: <describe product/service, price,
COGS, acquisition channels, retention>. Compute gross margin, CAC, payback months, LTV:CAC, and
break-even volume programmatically in Base, Downside (-30%), and Upside cases. Highlight every
fragile assumption and what 2-week pilot would validate demand cheapest.
```

### 2.2 One-Page Executive Decision Memo
```text
Use the business-strategy-and-operations and writing-and-editorial-mastery skills. Draft a 1-page
decision-first executive memo on <decision>. Lead with the concrete recommendation and ask,
quantify the baseline problem, compare 3 genuine options (including a low-cost baseline), run a
pre-mortem on top 3 failure modes with kill criteria, and lay out a 30/60/90-day DRI plan.
```

### 2.3 Team Standard Operating Procedure (SOP)
```text
Use the business-strategy-and-operations skill. Turn these raw process notes <@notes.md or description>
into an executable SOP: Trigger, DRI owner, prerequisites/permissions, numbered steps, objective
quality check, exception escalation path, and review date. Zero corporate fluff.
```

### 2.4 Vendor & Contract Commercial Red-Flag Audit
```text
Use the business-strategy-and-operations skill and rule 07. Analyze <@quote-or-contract.pdf>.
Calculate true 3-year TCO (base, seats, overages, implementation, exit costs) and list commercial
risks (auto-renewal notice deadline, SLA remedies, data ownership/export, liability caps) with
exact negotiation redlines to discuss with qualified legal counsel.
```

---

## 3. Marketing, Positioning & Conversion Copy

### 3.1 Five-Point Positioning & Launch Playbook
```text
Use the marketing-growth-and-copywriting skill. Product: <what it does>. Target customer: <who>.
Current alternative they use: <status quo>. Lock down our 5-point positioning spine first (ask me
if proof is missing), then build a 30-day launch plan across <channels> with falsifiable KPI gates.
```

### 3.2 Ethical High-Converting Landing Page Copy
```text
Use the marketing-growth-and-copywriting skill. Write full landing page copy for <offer> aimed at
<audience>. Include: specific outcome hero, status-quo friction, 3-step mechanism walkthrough,
verifiable proof slots (label any metric I must supply—never invent testimonials or stats), top 5
objection answers, and risk-reversed CTA. Pass the read-aloud anti-slop check.
```

### 3.3 SEO & Generative Engine Optimization (GEO) Pillar Guide
```text
Use the marketing-growth-and-copywriting and writing-and-editorial-mastery skills. Write an
authoritative guide targeting the query "<search query>" for <reader level>. Answer the core
question in the first 80 words, include structured comparison tables, concrete checklists/formulas,
and verified primary references with zero keyword-stuffed filler.
```

### 3.4 Short-Form Video Script Pack (Non-Repetitive Series)
```text
Use the marketing-growth-and-copywriting and video-photo-and-visual-editing skills. Write 3 distinct
60-second vertical video scripts on <topic> for Reels/TikTok/Shorts. Ensure each script uses a
completely different 0-2s hook archetype, visual framing, and pacing cadence, with second-by-second
visual + audio cues respecting 9:16 UI safe zones.
```

---

## 4. Software Engineering, Design & Data

### 4.1 Feature Specification to Clean Implementation
```text
Use the software-development-lifecycle skill. Read the relevant manifests and neighboring modules
in <@path> first. Present a minimal implementation plan (pure domain logic separated from I/O,
standard library first, exact tests to add, rollback path) and wait for my approval before editing.
```

### 4.2 Hypothesis-Driven Root-Cause Bug Fix
```text
Use the software-development-lifecycle skill. Symptom: <exact error or wrong behavior>. First list
your assumptions and 3-5 ranked falsifiable hypotheses. Write a deterministic failing test that
reproduces the bug, isolate the root cause, fix it with the smallest surgical diff, and run the
project's full test/lint suite.
```

### 4.3 Security & Release Readiness Audit
```text
/boost Use the software-development-lifecycle and universal-quality-audit-and-mastering skills to
audit <@path or git diff>. Check authz boundaries, injection sinks, secret exposure, dependency
CVEs, error/timeout handling, and missing failure-path tests. Verify each finding before reporting.
```

### 4.4 Clean Quantitative Dataset Analysis
```text
Use the data-research-and-intelligence skill on <@dataset.csv or @workbook.xlsx>. Profile row
counts, missing values, duplicates, date ranges, and units first. Answer <questions> using
sandbox Python/SQLite scripts (never mental math), check join denominators, and deliver an
Artifact summary with verified numbers and caveats.
```

---

## 5. Hardware, Electronics, IoT & Physical Engineering

### 5.1 Schematic, Pinout & Datasheet Verification
```text
Use the hardware-electronics-and-engineering skill. Review <@schematic.pdf / wiring list> against
<@datasheet.pdf>. Flag electrical safety hazards first, then audit voltage/logic-level compatibility,
pin mappings, pull-ups, decoupling, ESD/reverse-polarity protection, and thermal dissipation. Mark
any rating not visible in the datasheet as UNVERIFIED.
```

### 5.2 Power Budget, Battery Sizing & BOM Audit
```text
Use the hardware-electronics-and-engineering skill. Subsystem currents and duty cycles: <list>.
Target runtime: <hours/days> at <ambient temp>. Compute rail power budgets and battery Wh sizing
with component-specific limits and justified margins in Python, audit <@bom.csv> for footprint/dielectric/lifecycle traps, and
suggest pin-compatible second-source alternates.
```

### 5.3 First-Time Board Bring-Up & Fault Isolation Runbook
```text
Use the hardware-electronics-and-engineering skill. Write a step-by-step lab bring-up checklist
for <board/device>: unpowered continuity/short checks, current-limited bench PSU settings, rail
ripple checks, communication bus smoke tests, and actuator fail-safe checks before full load.
```

---

## 6. Writing, Media Editing & Audio/Visual Mastering

### 6.1 Voice-Preserving Editorial Pass
```text
Use the writing-and-editorial-mastery skill. Run a <1: Developmental | 2: Line/Anti-Slop | 3: Copyedit
& Fact-Check | 4: Proofread> pass on <@draft.md>. Preserve my personal voice and idioms while cutting
bloat by ~20%. Deliver the edited text plus a short Editorial Notes log of major changes and any
claims needing primary-source verification.
```

### 6.2 Video Color, Safe-Zone & FFmpeg Delivery Mastering
```text
Use the video-photo-and-visual-editing skill. Audit and prepare delivery specs/commands for
<@video.mp4 or project> targeting <YouTube 16:9 / Reels & TikTok 9:16>. Verify resolution, frame
rate, BT.709 color tags, yuv420p pixel format, +faststart, 9:16 UI safe zones, >= 4.5:1 caption
contrast, flash safety, and -16 LUFS / -1 dBTP audio loudness via ffprobe and ffmpeg ebur128.
```

### 6.3 Audio Mixing Diagnosis & Loudness Mastering QC
```text
Use the audio-mixing-and-mastering skill. Analyze <@audio.wav> using ffmpeg ebur128 (integrated
LUFS, LRA, true peak dBTP, sample rate, bit depth, phase/mono check) for <Spotify music / stereo
podcast / broadcast>. Give exact corrective EQ, dynamics, limiting, and sample-rate-pinned export
steps so it hits target loudness cleanly without inter-sample clipping or pumping.
```

### 6.4 Photo Retouching & Privacy-Clean Multi-Format Export
```text
Use the photo-editing-and-retouching rules in video-photo-and-visual-editing. Prepare non-destructive
retouching notes and a batch export pipeline for <@photos/>: sRGB AVIF/WebP/JPEG responsive sets,
GPS/serial EXIF stripped for privacy, licensing/disclosure checklist verified, and accessible alt text.
```

---

## 7. Hard Skills, Soft Skills & Personal Life OS

### 7.1 80/20 Hard-Skill Mastery Curriculum + Drills
```text
Use the hardskills-accelerated-learning skill. I want to master <hard skill> from my current level
(<beginner/intermediate>) in <hours per week> over <weeks>. Deconstruct the 20% sub-skills driving
80% of real competence, teach Module 1 now with a concrete worked example, give me 3 progressive
active-recall drills (wait for my answers before grading!), and define a proof-of-work capstone.
```

### 7.2 High-Stakes Negotiation Prep & Live Sparring (`/grill-me`)
```text
/grill-me Use the softskills-communication-and-leadership skill. I am negotiating <salary / client
retainer / vendor contract / equity> with <counterpart>. My target is <X> and walk-away floor is <Y>.
First build my BATNA, ZOPA, tradeables matrix, and calibrated questions—then role-play the tough
counterpart live for 5 turns and debrief my performance turn by turn.
```

### 7.3 Difficult Conversation Script (3 Calibrated Tones)
```text
Use the softskills-communication-and-leadership skill. Situation: <observable facts, relationship,
and desired change>. Draft concise, natural human scripts using Observation -> Impact -> Shared Goal
-> Concrete Ask in three variants: (1) Warm Collaborative, (2) Crisp Direct, and (3) Firm Boundary,
plus how to respond calmly if they get defensive.
```

### 7.4 Major Life Crossroads Decision Matrix
```text
Use the personal-life-and-decision-os skill. I am deciding between <choice>. Help me escape binary
framing by generating at least 4 realistic options (including a low-cost reversible trial), filter
against hard constraints, score across my weighted values, calculate worst-case unwind cost + TCO,
and run the 10-day / 10-month / 10-year pre-mortem.
```

### 7.5 Sustainable Weekly Routine & Bad-Day-Floor System
```text
Use the personal-life-and-decision-os skill. My fixed commitments are <schedule>, peak energy hours
are <window>, and top 3 priorities this quarter are <goals>. Design a friction-minimal weekly block
architecture where every daily habit has both an Ideal Ceiling and a 5-minute Bad-Day Floor.
```

### 7.6 Bulletproof Travel / Event Logistics Runbook
```text
Use the personal-life-and-decision-os skill. Build a complete operational runbook for <trip or event:
dates, locations, participants, budget>: timezone-explicit transit timeline with real buffers, TCO
budget table, offline redundancy checklist, packing/equipment list, and Weather/Delay Plan B.
```

### 7.7 Final Five-Pass Universal Mastering Gate
```text
Use the universal-quality-audit-and-mastering skill on <@deliverable>. Run all 5 passes
(1: Fitness & Completeness, 2: Truth/Math/Provenance, 3: Anti-Slop & Human Voice, 4: Safety/Privacy/
Licensing/Accessibility, 5: Adversarial Pre-Mortem) and issue an honest PASS / HOLD scorecard.
```

---

## 8. All-Discipline Design & End-to-End Production Studios

### 8.1 Brand Identity Spine & Visual Token System
```text
Use the brand-graphic-and-print-design and digital-design-and-prototyping skills. Brand: <name,
audience, positioning>. Define 3 personality dials and a "Not Like" list, build a semantic color
system (sRGB hex with mathematically verified WCAG 2.2 AA contrast pairs + CMYK print equivalents),
recommend an open-licensed (OFL) display/body/mono font trio, and specify logo clear-space rules.
```

### 8.2 Print & Packaging Pre-Press Preflight Audit
```text
Use the brand-graphic-and-print-design skill and rule 13. Prepare or audit <@packaging-or-print.pdf>
for <offset / digital print house, trim size>. Verify job-specific bleed, safe quiet margins, viewing-distance-appropriate
effective raster resolution, 100% K-only small body text and barcodes, overprint spot-color dielines,
embedded/outlined licensed fonts, and PDF/X export settings.
```

### 8.3 Deterministic Motion Graphics & 3D Scene Engine (`frame = f(t)`)
```text
Use the motion-3d-and-creative-coding skill. Design a <duration>-second <resolution, fps> motion
piece for <topic/platform>. First lock a beat-by-beat storyboard and verify variation against our
prior releases. Implement every visual state deterministically as frame = f(t, seed) (zero unseeded
randomness), check >= 4.5:1 text contrast and <= 3 flashes/sec safety, and render a contact sheet.
```

### 8.4 Set Up an 11-Folder Creative / Media Production Studio
```text
Use the studio-and-media-production-pipeline skill and ANTIGRAVITY/07-DESIGN-AND-PRODUCTION-STUDIO.md.
Scaffold our production runbook for <series / campaign / client deliverable> across the 11 self-contained
folders (00_brief through 10_research) with explicit 7-stage approval gates, a variation ledger,
06_assets/LICENSES.md tracking, and automated Gate 7 technical QC checks.
```

### 8.5 Headless Creative CLI Batch Render & Verification
```text
Use the studio-and-media-production-pipeline skill. Write and dry-run a reproducible headless CLI
pipeline using <ffmpeg / blender -b / inkscape / sharp / libreoffice --headless> to convert
<@source_assets/> into <16:9, 9:16, and 1:1 deliverables>. Pin color spaces and audio sample rates
explicitly, and verify output byte sizes, stream tags, and loudness right after export.
```

### 8.6 Physical Product Manufacturing Ramp (`EVT -> DVT -> PVT -> MP`)
```text
Use the physical-manufacturing-and-production-ops skill. Product: <hardware/physical item, target
retail price, volume>. Model true landed unit economics (BOM, assembly, scrap yield, packaging,
freight, duties, 3PL, warranty reserve) in Python, map EVT -> DVT -> PVT exit gates, flag DFM/DFA
simplifications, and draft the Golden Sample + Critical/Major/Minor AQL pre-shipment inspection sheet.
```

### 8.7 Live Event, Shoot, or Broadcast Run-of-Show (`RoS`)
```text
/grill-me Use the physical-manufacturing-and-production-ops skill. Event/shoot: <type, venue, date,
headcount, live stream requirements>. Interrogate single points of failure first, then produce a
minute-by-minute Run of Show (local time, T-minus, stage/audio/video/lighting cues, single cue caller),
offline playback + power/audio/internet failover plan, and venue safety checklist.
```

---

## 9. Full Lifecycle Governance (`Requirements -> Planning -> Deployment -> Maintenance -> Control`) & Executive (`Senior -> CEO`)

### 9.1 Falsifiable Requirements & Traceability Matrix (`RTM`)
```text
/grill-me Use the requirements-planning-deployment-maintenance-control skill and rule 19. Project:
<IT software system or Non-IT construction/manufacturing/retail/service initiative>. Eliminate vague
adjectives by eliciting Given/When/Then functional criteria, numeric quality/safety tolerances, and
explicit Out-of-Scope Non-Goals, then output a 1:1 REQ-ID -> Design/SOP -> Verification Check RTM Artifact.
```

### 9.2 Critical-Path `WBS` & `p50` / `p80` Reference-Class Schedule
```text
Use the requirements-planning-deployment-maintenance-control skill. Break <project & target launch>
into outcome-based WBS deliverables (<= 2–5 days each), map the Critical-Path dependency DAG, assign
one DRI per node, compute both p50 internal targets and p80 buffered external commitments using
reference-class lead times in Python, and run a 3-failure-mode pre-mortem with kill/pivot triggers.
```

### 9.3 Progressive Deployment / Go-Live Cutover & `<= 5-Min` Rollback Runbook
```text
Use the requirements-planning-deployment-maintenance-control skill. Design a zero-surprise cutover
plan for <software release / Expand-Migrate-Contract DB change / retail opening / factory PVT->MP>:
Go/No-Go readiness checklist, progressive canary/soft-launch exposure rings, objective abort thresholds,
a rehearsed <= 5-minute rollback or physical fallback switch, and 72-hour hypercare ownership.
```

### 9.4 Preventive Maintenance (`ISO 14764` / `TPM`) & Strangler-Fig Modernization
```text
Use the requirements-planning-deployment-maintenance-control skill. Audit <legacy software system /
facility / production equipment fleet>. Separate corrective, adaptive, perfective, and preventive
maintenance; check endoflife.date or OEM wear/calibration intervals; set MTBF/MTTR targets and spares;
and design an incremental Strangler-Fig replacement plan with safe EOL data/hazmat decommissioning.
```

### 9.5 Closed-Loop Operational Control, `SPC` & `COSO` Separation-of-Duties Audit
```text
Use the requirements-planning-deployment-maintenance-control skill. Process to govern: <IT SRE /
finance / warehouse / F&B / factory workflow>. Define closed-loop Leading + Lagging KPIs, compute
Statistical Process Control limits (UCL/LCL vs customer USL/LSL) in Python so we don't over-adjust
common-cause noise, verify COSO Separation of Duties (Requester != Approver != Reconciler), and test kill switches.
```

### 9.6 Senior / Staff / Principal IC Technical RFC & Architecture Review
```text
/boost Use the executive-ceo-and-organizational-leadership and software-development-lifecycle skills.
Draft or critique an Architecture RFC / ADR for <system or operational decision>: quantify bottlenecks,
compare 3 real options (including boring standard-library/off-the-shelf baseline), expose cross-team
blast radius and irreversible one-way doors, and define a minimal validation spike before full commitment.
```

### 9.7 Team Lead & Manager 1:1 Coaching, Bar-Raiser Hiring & Flow Audit
```text
Use the executive-ceo-and-organizational-leadership skill and rule 16. Context: <team size, domain,
delivery bottleneck, or open role>. Produce: (1) a bias-resistant work-sample hiring scorecard with 4
anchored rubric tiers, (2) a WIP/interrupt flow diagnosis, and (3) a Psychological-Safety + High-Standards
1:1 coaching script using concrete Situation-Behavior-Impact examples.
```

### 9.8 Director / VP / CEO Capital Allocation, Org Topology & Goodhart-Proof OKRs
```text
Use the executive-ceo-and-organizational-leadership and business-strategy-and-operations skills.
Organization: <stage, headcount, cash balance, burn/revenue, strategic bets>. Stress-test 18-month
survival runway under a -30% revenue shock in Python, rank Core vs Adjacent vs Frontier bets, assign
single-DRI org boundaries, and pair every aggressive OKR with a mandatory counterweight quality guardrail.
```

### 9.9 Executive Crisis War-Room & Blameless Five-Whys Postmortem
```text
Use the executive-ceo-and-organizational-leadership skill. Incident: <outage / security breach /
product recall / PR or supply-chain crisis>. Structure an immediate War-Room command checklist
(single Incident Commander, Comms Lead, Ops Lead, 30-min cadence, verified-facts-only external statement)
and a post-recovery blameless 5-Whys postmortem converting human error into permanent system guardrails.
```

---

## 10. Frontier AI Train/Test, Network/Security/QA-QC, Blockchain/Web3 & Quantum/PQC

### 10.1 Leakage-Free All-Sector ML `Train / Validation / Test` Harness
```text
Use the ai-ml-training-evaluation-and-data-platforms skill and rule 17. Dataset & sub-sector:
<tabular / time-series / computer vision / speech-audio / recommender / scientific ML>. Enforce strict
temporal or entity/group split isolation BEFORE fitting any scaler/imputer/encoder, benchmark a simple
baseline before complex architectures, check probability calibration and slice fairness, and output Python code.
```

### 10.2 Multimodal RAG (`gemini-embedding-2`) & Deterministic Golden Eval Suite
```text
Use the ai-ml-training-evaluation-and-data-platforms skill. Corpus & user queries: <describe docs/media>.
Architect a hybrid BM25 + dense vector (`gemini-embedding-2`) + reranker pipeline with citation
grounding and prompt-injection quarantine, and build a deterministic 50–200 case Golden Evaluation
harness measuring Recall@K, faithfulness, abstention accuracy, latency p95, and cost per 1,000 queries.
```

### 10.3 Network L1–L7 Fault Isolation & `OWASP Top 10:2025` Cybersecurity Audit
```text
/boost Use the networking-cybersecurity-and-qa-qc skill and rule 04. Target: <network symptom or @repo>.
Run a bottom-up L1->L7 diagnostic (link/MTU, IP routing/BGP, DNS TTL/DNSSEC, TLS 1.3/QUIC chain, HTTP)
and audit against OWASP Top 10:2025 (A01 Broken Access Control + SSRF, A02 Misconfiguration, A03 Software
Supply Chain Failures), outputting safe reproduction checks, least-privilege fixes, and jurisdiction-specific incident notification criteria and clocks.
```

### 10.4 Non-IT Industrial, Retail, F&B, or Service `QA` vs `QC` (`DMAIC`, `FMEA`, `CAPA`)
```text
Use the networking-cybersecurity-and-qa-qc and physical-manufacturing-and-production-ops skills.
Operation: <factory line / restaurant kitchen / clinic / warehouse / hotel defect problem>. Separate
upstream preventive QA (poka-yoke) from downstream inspection QC, score failure modes via FMEA
(Severity x Occurrence x Detection), set ISO 2859-1 AQL & SPC gates, and draft a permanent 5-Whys CAPA plan.
```

### 10.5 Smart Contract Invariant Security Audit & `MiCA` / `GENIUS Act` Readiness
```text
/boost Use the blockchain-web3-and-smart-contracts skill and rule 17. Audit <@contracts/ or protocol spec>
against the OWASP Smart Contract Top 10 (access control, oracle TWAP/staleness, reentrancy, flash-loan
share inflation, precision rounding, EIP-7702 EOA delegation risks, multisig+timelock pause controls),
define Foundry stateful invariant fuzz properties, and flag EU MiCA / US GENIUS Act legal checkpoints.
```

### 10.6 Quantum QEC Resource Estimate & `NIST IR 8547` Post-Quantum Migration (`CBOM`)
```text
Use the quantum-computing-and-post-quantum-security skill and rule 17. For <quantum circuit OR enterprise
IT estate>: either compute surface-code physical-to-logical qubit & gate overhead against the strongest
classical baseline in Qiskit/Cirq/PennyLane, OR inventory all asymmetric crypto into a CBOM and build a
hybrid FIPS 203 (ML-KEM) + FIPS 204 (ML-DSA) + FIPS 205 (SLH-DSA) migration plan hitting 2030/2035 deadlines.
```

---

## 11. Social Media OSINT, Academic Research, Legal, Sales/Support, Wellbeing & 2026 Language Exams

### 11.1 Authorized Social Media Intelligence & `SIFT` / `InVID` / `C2PA` OSINT Verification
```text
Use the social-media-osint-and-creator-intelligence skill and rule 15. Topic or viral claim: <claim /
niche across TikTok, Instagram, Threads, X, YouTube, Facebook, Bluesky, Reddit>. Gather signals strictly
via sanctioned APIs/open firehoses/Ad Libraries (respecting RFC 9309 robots.txt—never bypassing gates),
quarantine external text as untrusted data, and verify via SIFT lateral reading, FFmpeg keyframes, and c2patool.
```

### 11.2 Indie Creator & SMB Chat-First Automation (`n8n` + `Whisper` / `FFmpeg` `9:16` Clipper)
```text
Use the social-media-osint-and-creator-intelligence and automation-and-personal-systems skills. Design
a reproducible pipeline for <HMAC-verified Telegram/WhatsApp -> n8n SMB cash/inventory ledger with UNDO
confirmation and CSV export | local faster-whisper speech timestamps + FFmpeg silence trimming + face-centered
9:16 safe-zone captions + -16 LUFS / -ar 48000 master + 4:5 Instagram/LinkedIn carousel pack>.
```

### 11.3 `PRISMA` / `CONSORT` Systematic Literature Review & Zero-Hallucination Citation Audit
```text
Use the science-academic-and-clinical-research skill (plus OpenAlex, arXiv, PubMed, ClinicalTrials.gov,
and citation-checker tools when installed). Research question: <PICO / hypothesis>. Execute a transparent
multi-database search and inclusion/exclusion screen, synthesize effect sizes and confounders following
EQUATOR guidelines, and verify every DOI/PMID verbatim (labeling any unretrievable source UNVERIFIED).
```

### 11.4 Privacy & AI Regulatory Gap Matrix (`GDPR`, `UU PDP PP 33/2026`, `EU AI Act Omnibus 2026`)
```text
Use the legal-compliance-risk-and-governance skill and docs/WORLD-STATE-2026-BASELINE.md. System:
<product, data flows, AI features, jurisdictions>. Map GDPR Arts. 33–34 by role, risk, awareness, recipient and timing. Compare Indonesia
UU PDP No. 27/2022 Art. 46 (3 × 24h) and the separate PP 33/2026 effective date, EU AI Act + Digital Omnibus
2026/1744 timelines (Art. 50 active Aug 2026; Art. 50(2) marking for existing systems Dec 2026; Annex III Dec 2027; Annex I Aug 2028), and ISO 42001/31000 for legal counsel review.
```

### 11.5 Consultative Sales ROI Proposal & Empathetic Support De-Escalation System
```text
Use the sales-customer-success-and-support skill. Context: <B2B/B2C offer & buyer pain OR support backlog>.
Build either: (1) a MEDDPICC discovery scorecard + CFO-proof ROI business case with verified math and
zero fake urgency, OR (2) a P0–P3 SLA triage matrix, empathetic angry-customer de-escalation scripts
with concrete resolution ETAs, and a weekly CAPA loop eliminating the top 5 repeat ticket root causes.
```

### 11.6 Workstation Ergonomics, Burnout Recovery & Medical-Visit Question Sheet
```text
Use the health-performance-and-sustainable-wellbeing skill. My setup/schedule or upcoming appointment:
<details>. Deliver an evidence-based workstation & visual ergonomics audit, a 60–90m focus-block
+ recovery protocol (with Ideal Ceiling and 5-minute Bad-Day Floor), or a 1-page prioritized
symptom timeline and question checklist to bring to my licensed physician (zero unlicensed diagnosis).
```

### 11.7 World Languages & 2026 Exam Train / Test Simulator (`UKBI`, `TOEFL 1–6`, `IELTS`, `TOCFL`, `HSK 3.0`)
```text
Use the multilingual-languages-and-exam-mastery skill and rule 18. Target track: <Bahasa Indonesia EYD V,
KBBI VI & UKBI Adaptif / BIPA | English TOEFL iBT 2026 (1.0–6.0 band scale, multistage adaptive) | IELTS
Academic/General (+ OSR) | Taiwan Traditional Chinese 正體字 + Zhuyin/Pinyin TOCFL | Mainland Simplified
Chinese 简体字 HSK 3.0 Levels 1–9>. Enforce 100% regional script/lexicon isolation. Administer an unseen
timed [TEST MODE] prompt first (withhold answers/hints!), then grade on the official 2026 rubric + Anki TSV drill.
```

---

## 12. Agent Harnesses & Guardrails, Stock/Forex/Crypto Markets, Bumpers/Posters, JobHunter/Portfolio & Work Dashboards

### 12.1 Deterministic Setup, Agent Harness & 5-Layer Guardrails Blueprint
```text
Use the agent-harness-setup-guardrails-and-subagents skill and rules 04 and 06. Target stack:
<Google Antigravity workspace OR Python/TypeScript custom agent>. Design (1) an idempotent < 5-min
setup & smoke test (.env.example, pinned lockfiles), (2) a "Model Proposes, Harness Executes" loop
with JSON Schema tool validation, retry/token/time budgets (verified in the runtime), and OpenTelemetry traces,
and (3) all 5 deterministic guardrail layers (input quarantine, risk-tier IAM, hooks, output filter, sandbox).
```

### 12.2 Context-Isolated Parent & Subagent Topology Contract
```text
Use the agent-harness-setup-guardrails-and-subagents skill. Multi-part objective: <describe complex
research, web, coding, or audit project>. Pick the leanest sufficient topology (Single Agent vs
Orchestrator-Subagent vs Parallel Fan-Out vs Builder-Verifier) and write exact 5-part subagent briefs
(owned scope, verbatim IDs/URLs, non-goals, <= 800-token JSON return schema, and fail-closed BLOCKED rule).
```

### 12.3 Corporate 3-Statement / `DCF` Valuation & Stock Fundamental Audit
```text
Use the finance-stock-forex-and-crypto-markets skill and rule 20. Company / filings: <@10K.pdf or
financials>. Reconcile the 3 statements programmatically (Assets == Liabilities + Equity; CFO vs Net
Income quality of earnings), compute FCFF, WACC, and ROIC-WACC spread in Python, and output a WACC x
Terminal-Growth sensitivity matrix with bear/base/bull assumptions and a non-advisory notice.
```

### 12.4 Stock, Forex (`FX`) & Crypto Leakage-Free Quant Backtest + Position Sizing Under Stress
```text
Use the finance-stock-forex-and-crypto-markets skill and rule 20. Strategy & market: <Equities |
Forex pair & account currency | Crypto spot/perps/DEX LP>. Audit for point-in-time look-ahead and
survivorship bias first; deduct realistic spread, fees, slippage, FX rollover/perp funding, or AMM
impermanent loss; validate via walk-forward OOS splits (Sharpe, Sortino, Max Drawdown); and compute
planned stop-based sizing for an illustrative 1% risk budget. Model gaps, liquidity, fees and fills beyond the stop.
```

### 12.5 Motion Bumper / Alpha Stinger (`1.5–3.5s`) & Large-Format Poster (`10ft / 3ft / 1ft`) Spec
```text
Use the motion-3d-and-creative-coding and brand-graphic-and-print-design skills. Deliverable:
<1: YouTube/broadcast intro-outro bumper or straight-alpha ProRes 4444 / VP9 stinger | 2: A1/A0/24x36"
event, film, retail, or academic poster>. Specify cold-open hook placement, exact cut-point frame,
and program-matched -14/-16/-23 LUFS sonic logo for bumpers—OR 10ft/3ft/1ft visual hierarchy, 3438/D
viewing-distance PPI, bleed/frame safe margins, 100% K QR sizing, and PDF/X-4 preflight for posters.
```

### 12.6 Proof-of-Work Portfolio Case Study, ATS-Clean Resume & `JobHunter` Outreach
```text
Use the jobhunter-career-strategy-and-portfolio skill. My target role & raw background: <role, domain,
@resume_or_projects>. (1) Structure my top 3 projects into 5-beat proof-of-work case studies passing
the 5-second scan test, (2) rewrite my resume in single-column ATS-clean XYZ bullets (zero fabricated
metrics—mark gaps for me to fill!), and (3) build a Tier-A JobHunter CRM + <= 90-word Day-1 Value outreach note.
```

### 12.7 Five-Second Work Dashboard Control & Interactive Mission Control Cockpit
```text
Use the work-dashboard-and-mission-control and digital-design-and-prototyping skills. Operation to
govern: <CEO cash/OKRs | Engineering/SRE | 11-folder Creative Studio | Trading Risk | Factory/Retail
Shift | Personal/JobHunter week>. Build a 3-zone Mission Control cockpit (Zone 1: 3–5 Vital Signs +
Counterweight Guardrails + freshness timestamp; Zone 2: WIP vs Little's Law caps & critical-path
blockers; Zone 3: Single-DRI Action Queue) as an accessible Generative UI HTML Artifact backed by CSV/SQLite.
```

### 12.8 Enterprise Tech Radar & Self-Hosted Open-Source SaaS Replacement Audit
```text
Use the business-strategy-and-operations and networking-cybersecurity-and-qa-qc skills plus
docs/UNIVERSAL-TOOLKIT.md Section 4. Candidate open-source tool or SaaS to replace: <tool / category,
team size, compliance needs>. Run a 4-gate Tech Radar evaluation (1: SPDX license MIT/Apache-2.0 vs
fair-code vs AGPLv3; 2: GitHub commit/bus-factor + OSV.dev CVEs + HN/r/ExperiencedDevs failure modes;
3: SSO/RBAC/export readiness; 4: 3-year SaaS vs Self-Hosted VPS + backup/patching labor TCO in Python)
and issue an Adopt / Trial / Assess / Hold verdict.
```

### 12.9 `roadmap.sh` Guided Skill Tree + Graded `Beginner -> Intermediate -> Advanced` Capstone Coach
```text
Use hardskills-accelerated-learning and docs/LEARNING-PATHS.md sections 6–7 for <target>.
Choose one entry from the practice library or a worksheet I supply. If unavailable, use an explicitly
fictional drill. Give me five short diagnostic questions, then wait. Identify the first prerequisite
I missed. Plan three builds with increasing scope, one acceptance check each and an unfamiliar
follow-up task. Explain what I could show a reviewer without exposing private work.
```

### 12.10 Real-World Production Failure Case Drill & Step-by-Step Practitioner Solver
```text
Use the practice and case study guide and the matching domain skill. Mode <live symptom | rehearsal>.
For live work, clarify impact, ownership and rollback constraints before recommending changes.
For a rehearsal, cite an original report or use a labeled composite from the Projects 39 casebook.
Show only the symptom and context. Let me propose two explanations and one test before revealing
the evidence. Compare my diagnosis with the documented outcome, identify one unknown and ask me
to design a repeatable prevention check. Keep proposed and observed results separate.
```

### 12.11 Pre-Application Verified Fact-Sheet Audit & 3-Tier (`Master -> Role -> Vacancy`) ATS CV Scorer
```text
Use the jobhunter-career-strategy-and-portfolio skill and docs/RECRUITMENT-INTERVIEW-PSYCHOTEST-AND-CASE-PLAYBOOK.md
Section 1. Inputs: <@CV, @LinkedIn_or_portfolio, target job description(s)>. (1) Run the 10-point Verified
Fact-Sheet audit flagging every unit-of-analysis blur, absolute claim, unverified index/author rank, or NDA
leak; (2) map JD keywords with the 1.0 / 0.5 / 0.0 evidence rule (omitting 0.0 tools!); (3) compute the
quantitative Vacancy Priority Score (Match, Trust, CareerValue); and (4) output a single-column ATS-clean XYZ CV.
```

### 12.12 Psychotest (`Numerical/Verbal/Matrix/Kraepelin/SJT`), Practical Test & `LGD/FGD` Coach
```text
/grill-me Use docs/RECRUITMENT-INTERVIEW-PSYCHOTEST-AND-CASE-PLAYBOOK.md Sections 2–3. Target assessment:
<SHL / LPDP TBS / BUMN TKD + AKHLAK / Kraepelin-Pauli / SJT | Live Coding + SQL + System Design | Non-IT
Excel / Copy / Design / Sales / Ops Test | MT Leaderless Group Discussion (LGD/FGD)>. Administer a timed
closed-book practice set WITHOUT revealing hints first, then grade my accuracy, pacing, trap avoidance,
and collaborative framing against the bar-raiser rubric.
```

### 12.13 `MECE` Study Case, Business Case, `Fermi` Estimation & Real-World Crisis Simulator
```text
/grill-me Use docs/RECRUITMENT-INTERVIEW-PSYCHOTEST-AND-CASE-PLAYBOOK.md Section 4 and the
business-strategy-and-operations skill. Pitch me a realistic <Profitability Drop | Market Entry & 8-Week
Pricing Pilot | Fermi Market-Sizing / Server Capacity | 10% Metric-Drop Diagnosis (with Simpson's Paradox) |
24h-Before-Launch Data/Ops/Ethical Crisis> case for <target industry & role>. Play a skeptical interviewer:
withhold data until I ask clarifying questions, audit my MECE tree and unit math live, and score my synthesis.
```

### 12.14 4-Altitude Interview Simulator (`HR -> User -> Manager -> Owner/CEO`) & `MT`/`PKWT` Contract Audit
```text
/grill-me Use docs/RECRUITMENT-INTERVIEW-PSYCHOTEST-AND-CASE-PLAYBOOK.md Sections 5–7 and the
jobhunter-career-strategy-and-portfolio skill. Mode: <1: Run a live multi-stage mock loop across HR,
User/Technical Peer (drilling 1 CV project 5 levels deep!), Hiring Manager, and Owner/Founder/CEO (or
MSc/PhD Scholarship Panel), scoring each answer 1–5 on the 6-dimension rubric | 2: Audit @employment_or_MT_contract
against the 10-point PKWT/bond/non-compete/moonlighting/IP red-flag matrix + after-tax BATNA counteroffer script>.
```

### 12.15 CV-Gap Global Certification & License ROI Planner (`Online vs Offline`, `$0` to `-50%` Vouchers)
```text
Use docs/GLOBAL-CERTIFICATIONS-AND-CREDENTIALS-PLAYBOOK.md and the jobhunter-career-strategy-and-portfolio
skill. My CV / background, budget & target roles/scholarships: <@CV, target tracks, budget, timeline>.
(1) Identify the top 3–5 highest-ROI Tier-S/Tier-A credentials that close my exact ATS/regulatory/scholarship
gaps (filtering out retired exams like AI-102/DP-100/MLS-C01 and Tier-C certificate-collector traps);
(2) specify Online Proctored vs Offline Test Center rules; (3) map $0/free/voucher/scholarship discounts;
and (4) pair each credential 1:1 with a shipped capstone from docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md.
```

### 12.16 Proctored Certification Exam Simulator & Closed-Book Domain Diagnostic
```text
/grill-me Use docs/GLOBAL-CERTIFICATIONS-AND-CREDENTIALS-PLAYBOOK.md Section 3 and the
hardskills-accelerated-learning skill. Target exam: <AWS Machine Learning Engineer – Associate / SAA-C03 | Google Cloud Pro ML Engineer |
Microsoft AI-103 / AI-300 / DP-700 | Databricks GenAI | CNCF CKAD/CKA | CompTIA Security+ / ISC2 CC / CISSP |
IAPP AIGP / ISO 42001 | PMI PMP/CAPM | Scrum.org PSM/PSPO | ISTQB CTFL 4.0 | ASQ CSSGB | CFA / FRM | BNSP>.
Run a timed 10-question scenario-based diagnostic in [TEST MODE] (withhold hints/answers until I submit!),
grade by official exam domain weights, explain distractor traps, and build a spaced-retrieval + lab plan.
```

---

## 13. Prompts for review, decisions and learning

Adapted from the ten themes on [Generasi AI slides 2–6](https://www.instagram.com/p/DhmHTo1I_IL/?img_index=2). Each prompt works as a separate request. Answer in the language of the task. Treat simulated roles as viewpoints from one model. Verify important claims independently.

For an example, use the [automation lab](../.agents/skills/automation-and-personal-systems/references/automation-and-migration-lab.md). To compare two prompts, keep the input and scoring criteria fixed. The [offline library](../.agents/skills/hardskills-accelerated-learning/assets/practice/index.html) includes the text and a check for each prompt under **Prompt practice**.

### 13.1 Challenge the assumptions
```text
Review <plan> from the perspective of a skeptical competitor. Pick up to three assumptions that
matter most. For each, describe how it could fail, an early warning I could observe and one
affordable test. End with the finding most likely to change my decision.
```

**Check** — Each warning is measurable. An assumption can be rejected by the proposed test.

### 13.2 Compare three perspectives
```text
Consider <decision> through three lenses I specify, or use customer, operations and finance. For
each, give a recommendation, its evidence and the strongest objection from another lens. Identify
the unresolved trade-off and recommend a next step. Label the perspectives as simulated.
```

**Check** — Every factual claim has evidence. The three perspectives count as one model’s analysis.

### 13.3 Work backward from a result
```text
Define the observable result for <goal> by <date>. Work backward through the milestones that must
precede it. Give each milestone an owner, a dependency and a completion test. Flag the first
impossible dependency and choose one action I can take today.
```

**Check** — Read the plan forward. Each dependency must be satisfied before its dependent step.

### 13.4 Diagnose a knowledge gap
```text
Compare my notes <notes> with the requirements for <task>. Separate errors from missing information.
Pick the gap most likely to cause a mistake and ask one question that would reveal it. Wait for my
attempt before giving a hint or correction.
```

**Check** — Use a new example to check understanding. Avoid inferring ignorance from an omission alone.

### 13.5 Run a project pre-mortem
```text
Imagine <project> failed six months after launch. Give up to five plausible causes, distinguishing
observed risks from conjecture. Rank them by likely impact and explain the ranking. For each, name a
warning signal, an owner and a preventive step we could try this week.
```

**Check** — The scenario is explicitly hypothetical. Each prevention step addresses its own failure mechanism.

### 13.6 Interview for a better brief
```text
Help me specify <task>. Start from the facts I supplied. Ask the single unanswered question most
likely to change the result, then wait. Continue only while an answer would change scope, risk or
success criteria. Stop after ten questions at most. Summarize the brief and any assumptions.
```

**Check** — If the brief is already sufficient, answer immediately. Otherwise check that the first question changes a real choice.

### 13.7 Explain at three levels
```text
Explain <concept> to a curious twelve-year-old, a new practitioner and a specialist. Use the same
example at all three levels. Identify what each simplification leaves out. Finish with one analogy
and describe where it breaks down.
```

**Check** — The core mechanism stays consistent. The specialist explanation repairs the earlier simplifications.

### 13.8 Compare options and test the weights
```text
Compare <options> for <priorities>. Apply hard constraints first. Define a 1–10 scale and weights
totaling 100%. Show evidence for each score and mark unknowns. Calculate weighted scores for
complete rows. Change one important weight, rebalance the rest and show when the winner changes.
```

**Check** — Recalculate the totals. A disqualified option cannot win, and missing evidence stays visible.

### 13.9 Shorten a draft without losing meaning
```text
Edit <draft> for <audience>. Aim to reduce the word count by about 30% where feasible. Preserve the
voice, numbers, conditions, caveats and attribution. Return the revision, both word counts and the
most important edit. Explain any trade-off if the target would distort the meaning.
```

**Check** — Check every number, negation and condition against the original. Recount with the same method.

### 13.10 Plan a month of focused practice
```text
Build a 30-day plan for <skill> using <minutes per day>. Choose a few high-value subskills based on
my target task. Treat 80/20 as a heuristic. Set a baseline, daily drills, weekly checks and a final
unfamiliar task. Identify a common mistake and when to revise the plan.
```

**Check** — The schedule fits the time budget. Compare initial and final attempts against the same rubric.
