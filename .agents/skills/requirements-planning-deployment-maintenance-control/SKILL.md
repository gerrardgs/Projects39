---
name: requirements-planning-deployment-maintenance-control
description: "Governs the five universal lifecycle pillars across IT and Non-IT systems: Requirements (elicitation, Given/When/Then, RTM), Planning (WBS, critical path, p50/p80 buffers), Deployment (go-live checklists, canary/soft-launch, expand-contract, rollback), Maintenance (preventive/corrective/strangler-fig, MTBF/MTTR, EOL), and Control (SPC, change control, COSO separation of duties, kill switches). Use whenever specifying, planning, launching, maintaining, or controlling any project or operation."
---

# Requirements, Planning, Deployment, Maintenance, and Control (IT & Non-IT Lifecycle)

Provides an end-to-end engineering and operational control backbone from the first stakeholder conversation through years of reliable production operation—equally applicable to software platforms, hardware/factories, retail/hospitality launches, construction, agencies, and personal systems. Pair with rule [`19-requirements-planning-deployment-maintenance-control`](../../rules/19-requirements-planning-deployment-maintenance-control.md).

## 1. Requirements Engineering (Zero Ambiguity Gate)

1. **Elicit Constraints & Non-Goals First**: Capture actors/stakeholders, business/human objective, hard ceilings (budget, deadline, compliance, safety), and explicit **Out-of-Scope Non-Goals**.
2. **Testable Acceptance Criteria**: Express functional rules as `Given / When / Then` and quantify quality attributes (`p95 <= 200 ms`, `WCAG 2.2 AA`, `landed unit cost <= $14.50`, `defect rate < 0.5%`).
3. **Traceability Matrix (`RTM`)**: Map `Req ID -> Owner -> Deliverable/Module -> Verification Test` so nothing promised is forgotten and no gold-plated extras sneak in.

## 2. Planning & Scheduling Architecture

1. **Work Breakdown Structure (`WBS`) & Critical Path**: Decompose deliverables into atomic checkable work packages (`<= 1–3 days` each) with explicit predecessor/blocking edges (`DAG`).
2. **Reference-Class Estimation (`p50` / `p80`)**: Estimate both median (`p50`) and high-confidence (`p80`) duration/cost including integration, QA/QC, review cycles, and supplier lead times.
3. **Tracer-Bullet First Wave**: Schedule the highest-uncertainty integration or market proof in Wave 1 before scaling parallel workstreams.

## 3. Deployment & Go-Live Cutover Runbook

Never launch without a written, timestamped **Go / No-Go & Cutover Sheet**:
- **Pre-Flight Readiness**: All acceptance & security/safety checks green; backups/snapshots verified restorable; monitoring/dashboards live; support/frontline team briefed.
- **Progressive Rollout**:
  - *Software/Data*: **Expand -> Backfill/Dual-Write -> Verify -> Switch Reads -> Contract** for schemas; feature-flagged canary (`1% -> 10% -> 50% -> 100%`) or blue-green cutover.
  - *Physical/Business Ops*: Pilot site / soft-opening cohort / first-article batch before full network rollout.
- **Tested Rollback Trigger**: Pre-define the exact metric breach (e.g., `error rate > 1%`, `latency > 2x`, `safety/quality defect > 0`) that triggers immediate rollback within `< 5 minutes`—without waiting for a committee meeting.

## 4. Maintenance & Long-Term Sustainment (`ISO/IEC 14764` + TPM)

1. **Preventive Maintenance (`PM`) Cadence**: Calendarize dependency/security updates, `endoflife.date` runtime migrations, backup restore drills, calibration/cleaning schedules, and SOP freshness reviews (`MTBF` up, `MTTR` down).
2. **Safe Legacy Evolution (Strangler Fig)**: Wrap undocumented legacy code or manual workflows in characterization tests/metrics first, route one slice at a time to the replacement, and retire old paths only after parity is proven.
3. **Debt Ledger**: Track technical and operational debt by **carrying cost per week** (incidents + slowdown hours), paying down only debt that taxes active work or safety.

## 5. Control Systems & Governance Loops

Run live operations with five deterministic control mechanisms:
1. **KPI + Guardrail Telemetry**: Leading indicators + quality/safety counterweights reviewed on a fixed cadence.
2. **Statistical Process Control (`SPC`)**: Separate common-cause noise from special-cause drift before tampering with stable processes.
3. **Change Control Gate**: Every mid-project scope, spec, BOM, or budget change logs `Delta Cost | Delta Schedule | Risk | Approver` before work shifts.
4. **Internal Controls (`COSO` Separation of Duties)**: Separate authoring/requesting from approving and auditing on money, production deploys, permissions, and inventory write-offs.
5. **Runtime Kill Switches & Budgets**: Test rate and spend controls and emergency stop procedures. Treat billing alerts as notifications. Verify whether the service actually stops usage.

- **Practitioner Traps & Fixes (`Cases 09, 18 & 40`)**: `ALTER TABLE` locking `80M` rows on deploy -> set `lock_timeout = '2s'` + Expand-Migrate-Contract; solo speed KPIs triggering churn -> pair counterweight guardrails; verbal field scope creep -> require signed written Change Orders before execution (practice `#20`, `#43`, `#61` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 6. Verification Checklist

- [ ] Every requirement has a measurable acceptance test and traces cleanly in the `RTM`
- [ ] Plan identifies the Critical Path, `p50/p80` buffers, and Wave-1 risk reducer
- [ ] Deployment includes progressive rollout, live health signals, and an explicit rollback trigger
- [ ] Preventive maintenance cadence and closed-loop change/internal controls assigned to named `DRI` owners
