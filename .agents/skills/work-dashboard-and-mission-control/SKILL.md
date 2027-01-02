---
name: work-dashboard-and-mission-control
description: "Designs and builds high-signal operational work dashboards, executive/team Mission Control cockpits, WIP flow boards, SLA/KPI/guardrail monitors, and automated morning briefings across IT and Non-IT workflows using Generative UI, Markdown/SQLite/DuckDB, or Sheets/Linear/Notion MCP. Use for work dashboard control, command centers, KPI/OKR tracking, or operational visibility."
---

# Work Dashboard Control & Operational Mission Control (IT & Non-IT)

Turns scattered tabs, noisy chat pings, and vanity charts into a **decision-driving Mission Control cockpit**—whether built as an interactive **Google Antigravity Generative UI** widget, a portable local **Markdown + SQLite/DuckDB/CSV** command center, a spreadsheet/BI board, or a physical factory/retail shift board. Pair with [`requirements-planning-deployment-maintenance-control`](../requirements-planning-deployment-maintenance-control/SKILL.md), [`executive-ceo-and-organizational-leadership`](../executive-ceo-and-organizational-leadership/SKILL.md), and [`digital-design-and-prototyping`](../digital-design-and-prototyping/SKILL.md).

## 1. The Five-Second Three-Zone Cockpit Layout

Every work control dashboard must answer *"Are we healthy, what is blocked, and who acts next?"* within **5 seconds** without scrolling through decorative chrome:

1. **Zone 1 — Vital Signs & Paired Counterweight Strip (`3–5` Cards Max)**:
   - Pair every throughput/growth metric with its quality/safety counterweight (e.g., `Revenue / Shipped Tasks` paired with `Cash Runway / Defect Escape Rate`; `Ticket Close Speed` paired with `Reopen Rate / CSAT`).
   - Show **Current Value**, **Target / Setpoint**, **Period Delta + Sparkline**, and **Data Freshness Timestamp** (`"As of 2026-12-29 09:00 WIB"`—stale dashboards lie!).
2. **Zone 2 — Flow, WIP & Bottleneck Radar (Little's Law $L = \lambda \cdot W$)**:
   - Visualize active Work-in-Progress (`WIP`) against hard column caps (`WIP > Cap` increases cycle time $W$ linearly!), aging items stuck `> p80` cycle time, critical-path blockers, and approaching SLA/deadline breaches.
3. **Zone 3 — Action & Escalation Queue (Zero Orphan Alerts)**:
   - Every `RED` or `AMBER` breach automatically surfaces one row: `Signal Breach -> Root Context -> Single DRI Owner -> Pre-Committed Playbook Action -> Due Timestamp`. If a metric has no owner or action threshold, remove it from the top cockpit!

## 2. Telemetry Integrity, `SPC` & Accessible Visual Encoding

- **Signal vs Common-Cause Noise (`SPC`)**: Compute rolling baseline mean and control bounds (`UCL/LCL` or `SLO` error-budget burn rate) so teams do not thrash priorities over normal day-of-week variance.
- **Zero Chart Distortion**: Start bar-chart axes at `0`, ban 3D charts and multi-slice pie charts (`> 3` categories -> sorted horizontal bar with direct value labels), and keep consistent time grains and currency/unit denominators across adjacent panels.
- **WCAG 2.2 AA & Colorblind-Safe Status**: Never encode `Red / Amber / Green` health by hue alone—always combine **high-contrast text badge (`BLOCKED` / `AT RISK` / `ON TRACK`) + distinct shape/icon + `>= 4.5:1` text contrast** across both light and dark themes, plus keyboard-operable filters and Empty/Loading/Stale-Error states.

## 3. Six Ready-to-Deploy Work Dashboard Archetypes

| Cockpit Archetype | Zone 1 Vital Signs (+ Guardrail) | Zone 2 Flow / Risk Panel | Cadence & Automation Pairing |
| :--- | :--- | :--- | :--- |
| **1. CEO / Founder Operating Cockpit** | Cash & Runway Months, Net New ARR/Sales (+ Gross Margin %), Burn Multiple, Customer Churn | Top-3 quarterly `DRI` bets, hiring/cash commitments, `COSO` approval queue | Weekly Monday `/automation` digest + interactive scenario slider |
| **2. Engineering, AI & SRE Control** | `SLI/SLO` Error Budget, Deploy Freq / Lead Time (+ Change Fail Rate), Cloud/Token Spend and Limits | Open `SEV-1/2` incidents, PR aging `> 24h`, Golden Eval regression pass rate | Live CI/GitHub MCP + Pager threshold circuit breakers |
| **3. Creative, Video & Design Studio** | Episodes/Assets Shipped (+ Gate-7 Technical QC Pass %), Client Approval Turnaround, Budget Burn | 11-folder Stage-Gate board (`00_brief -> 09_delivery`), Variation Ledger collisions, missing `LICENSES.md` | Daily standup Artifact + headless `ffprobe`/`ebur128` status JSON |
| **4. Markets & Treasury Risk Monitor** | Net Liquid Equity, Open Portfolio Risk % (`<= ceiling`), Rolling Drawdown %, Margin/Liquidity Buffer | Per-position stop distance, correlated-cluster exposure, upcoming macro/unlock calendar | End-of-session risk reconciliation script + tilt kill-switch rule |
| **5. Factory, Retail & Field Ops Board** | Throughput / Same-Store Sales (+ First-Pass Yield / Lot Acceptance Rate / Spoilage %), On-Time Fulfillment, `LOTO`/Safety `== 0` | Machine/station downtime (`MTTR`), critical stockout pars, open `CAPA` corrective actions | Shift-handoff physical/tablet board + automated par-level alert |
| **6. Personal & `JobHunter` Command** | Deep-Work Focus Blocks (+ Sleep/Recovery Floor), Active Tier-A Outreach/Interviews, Monthly Cash Savings Rate | Today's Top-3 `MITs` (`WIP <= 3`), follow-up queue due today, weekly skill capstone progress | `5-minute` morning boot + Friday `/compact` & weekly review |

## 4. Implementation Rules in Google Antigravity & Any AI Tool

- **Interactive Generative UI**: When building an HTML cockpit in Antigravity, honor theme CSS variables, avoid `100vh` viewport traps, wire working filter/scenario controls with real data (zero dead buttons), and embed inline via `<agent-embed>` only when `<= 450px` tall (otherwise deliver as a full side-pane Artifact).
- **Portable Data Backing**: Store underlying operational state in plain **CSV / JSON / SQLite / DuckDB / Markdown tables** (or synced Sheets/Linear/Notion MCP) so the dashboard never locks user data inside an opaque binary blob.

- **Practitioner Trap & Fix (`Cases 18 & 34`)**: Dashboards stuffed with 25 unowned pie charts, red/green-only dots, and 4-day-old stale numbers cause bad decisions—enforce freshness timestamps, `Text + Icon + Color` badges, paired counterweight KPIs, and drill project `#32` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Dashboard passes the 5-second hierarchy test (`Vital Signs + Counterweights -> WIP/Blockers -> DRI Action Queue`)
- [ ] Every KPI states exact formula, unit, denominator, and data-freshness timestamp
- [ ] Status indicators use text + icon + `>= 4.5:1` contrast (never red/green color alone) and all interactive controls work
- [ ] WIP limits and alert thresholds connect directly to concrete `DRI` actions without alert spam
