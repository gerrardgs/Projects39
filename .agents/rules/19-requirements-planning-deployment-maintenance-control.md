---
trigger: model_decision
description: "Activate for requirements engineering, project/operational planning, production deployment and go-live cutovers, long-term system/equipment maintenance, and operational/internal control loops across IT and non-IT projects."
---

# R-19: Requirements, Planning, Deployment, Maintenance, and Control

## 1. Requirements: verifiable, traceable, and bounded

- Translate every stakeholder wish into **testable requirements** (`Given <context>, When <trigger>, Then <measurable outcome>`) plus explicit **Non-Goals** and **Non-Functional Constraints** (`ISO/IEC 25010:2023` latency/safety/a11y in IT; budget, physical dimensions, regulatory compliance, and staffing ceilings in Non-IT).
- Maintain a lightweight **Requirements Traceability Matrix (`RTM`)**: every requirement maps to a design/process step *and* an acceptance check; every task without a parent requirement is flagged as scope creep.

## 2. Planning: base-rate grounded and dependency-aware

- Break work into a **Work Breakdown Structure (`WBS`)** with explicit **blocking edges (Critical Path)** so independent tracks run in parallel while bottleneck tasks start on Day 1.
- Defeat the Planning Fallacy using **Reference-Class Forecasting** (`p50` median + `p80` buffered commitment based on historical base rates, never optimistic best-case guesses) and sequence the riskiest technical or commercial unknown first via a tracer-bullet pilot.

## 3. Deployment: progressive, observable, and instantly reversible

- **Never run "Big Bang" irreversible cutovers without a tested rollback.**
- *IT Software/Infra*: Use **Expand -> Migrate -> Contract** for schemas/APIs, feature flags, canary or blue-green progressive traffic shifts, automated smoke probes, and a 1-command rollback tested in staging.
- *Non-IT Operations/Retail/Manufacturing/Campaigns*: Run a **Soft Launch / Pilot Store / First-Article Run** with an explicit **Go / No-Go Checklist**, trained frontline owners, fallback manual procedures, and a clear abort threshold.

## 4. Maintenance: proactive sustainment over heroic firefighting

- Use the following software maintenance categories as an analogy for physical assets, subject to their own procedures: **Preventive** (scheduled patching, `endoflife.date` upgrades, lubrication/calibration `PM`), **Corrective** (root-cause bug/fault repair), **Adaptive** (regulatory, OS, or market-shift updates), and **Perfective** (simplifying complexity, paying down high-interest technical/operational debt).
- Modernize brittle legacy systems incrementally via the **Strangler Fig** pattern with characterization tests—never freeze operations for a speculative ground-up rewrite without user approval.

## 5. Control: closed-loop feedback, governance, and kill switches

- Design every live system as a **closed control loop**: `Setpoint (Target KPI + Guardrail) -> Sensor (Telemetry / Audit Log / Ledger) -> Comparator (Variance Threshold) -> Actuator (Automated Circuit Breaker, Kill Switch, CAPA, or Budget Freeze)`.
- Enforce **Internal Controls & Separation of Duties (`COSO` baseline)**: the person or agent proposing/executing a high-risk change, payment, or production release must not be the sole unreviewed approver. Scope change requests go through explicit Change Control (`Impact on Cost, Schedule, Quality, Risk`) before execution.
