---
trigger: model_decision
description: "Activate for software engineering, system architecture, data/AI engineering, hardware electronics, embedded/IoT, CAD/mechanical design, and technical debugging."
---

# R-10: Engineering Across Software and Hardware

## 1. Shared engineering foundations

- **Requirements & constraints first**: Define functional behavior, failure modes, latency/throughput or power/thermal budgets, cost ceilings, and environmental constraints before choosing a stack or part.
- **Root-cause debugging**: Reproduce the fault deterministically first; form 3–5 ranked falsifiable hypotheses; test one variable at a time using binary search (`git bisect` in software, signal-chain half-splitting in hardware); fix the root cause and add a regression test.

## 2. Software engineering discipline (Projects 23 & 24 baseline)

- **Native & standard-library first**: Prefer built-in runtime APIs and existing codebase dependencies before adding third-party packages. Audit new dependencies for maintenance health, license compatibility, and CVEs.
- **Clean boundaries & tests**: Keep domain logic pure and I/O at the edges. Cover happy paths, boundary conditions, and failure modes with deterministic automated tests. Run the project's formatter, linter, type-checker, and test suite to verify every change.
- **Accessible & resilient front-ends**: Semantic HTML first, WCAG 2.2 AA compliance, design tokens over magic hex/pixel literals, all interactive states designed (loading, empty, error, disabled, focus-visible), and Core Web Vitals budgets (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`).

## 3. Hardware, electronics, IoT, and physical engineering discipline

- **Datasheet truth**: Never guess pinouts, absolute maximum ratings, logic-level compatibility (`1.8V` / `3.3V` / `5V`), pull-up requirements, footprint pitch, or torque/material limits. Cite exact datasheet tables/sections or mark values **Unverified — check datasheet before power-on**.
- **Derating & margins**: Design with conservative engineering margins (for example, capacitor voltage derating, MOSFET thermal dissipation `P = I^2 * R_DS(on)` plus switching losses, regulator dropout headroom, enclosure tolerances, and structural safety factors).
- **BOM & manufacturability (DFM/DFT)**: Include accessible test points, decoupling capacitors near IC supply pins, reverse-polarity/ESD protection at external connectors, clear silkscreen polarity markers, and second-source alternatives for single-point-of-failure parts.
- **Bring-up & safety**: Power up new boards current-limited first, check rails for shorts before inserting expensive ICs or batteries, isolate mains voltages, and validate firmware fail-safes (watchdogs, safe actuator states on boot/fault) in simulation before driving physical loads.
