---
name: business-strategy-and-operations
description: "Builds rigorous business strategies, unit-economics and pricing models, executive decision memos, SOP runbooks, vendor/contract evaluations, and 30/60/90-day operating plans. Use for startups, SMBs, enterprise operations, consulting, financial sanity checks, and commercial decisions."
---

# Business Strategy, Unit Economics, and Operations

Replaces buzzword-heavy business advice with concrete unit economics, incentive analysis, executable SOPs, and decision-first memos. Pair with rule [`07-business-strategy-and-operations`](../../rules/07-business-strategy-and-operations.md) and audited equations in [`references/financial-and-unit-economics-formulas.md`](references/financial-and-unit-economics-formulas.md).

## 1. Unit Economics & Viability Diagnosis

Before scaling any product, service, or operational initiative, compute and stress-test:
- **Gross Margin per Unit**: `(Net Revenue - Direct COGS - Fulfillment - Payment/Platform Fees - Support Cost) / Net Revenue`
- **Customer Acquisition & Payback**: `CAC = Total Sales & Marketing Spend / New Paying Customers`; `CAC Payback (months) = CAC / (Monthly ARPU * Gross Margin %)`
- **LTV & Ratio**: `LTV = (ARPU * Gross Margin %) / Monthly Churn Rate` (or cohort cumulative contribution margin over 24–36 months). Flag immediately if `LTV:CAC < 3:1` or payback exceeds cash runway.
- **Cash Conversion & Bottleneck**: Map working-capital float (days receivable vs inventory vs payable) and identify the single Theory-of-Constraints bottleneck limiting throughput today.

## 2. Pricing & Packaging Architecture

1. Anchor pricing to **quantified customer value or pain avoided**, bounded below by fully loaded variable cost + target margin and laterally by the customer's real switching alternative.
2. Design clear 2–3 tier packaging (`Core / Growth / Enterprise` or `Standard / Turnkey`) around a value metric that scales naturally as customer value grows—without confusing 25-row feature checklists.
3. Model sensitivity: *"If price increases +20%, how much conversion drop breaks even on contribution profit?"* (`Break-even volume change = -Delta_Price / (Contribution_Margin + Delta_Price)`).

## 3. One-Page Executive Decision Memo Template

1. **Verdict & Ask** (3 sentences: exact decision, capital/headcount required, expected ROI & timeline)
2. **Problem & Baseline Data** (verified metrics today vs cost of doing nothing)
3. **Options Matrix** (Option A: Status quo/minimal fix; Option B: Recommended path; Option C: High-ambition alternative—scored on Cost, Time, Upside, Risk)
4. **Assumptions, Kill Criteria & Reversible Pilot** (what 2-week pilot proves demand before full spend, and what threshold triggers stopping)
5. **30 / 60 / 90-Day Operating Plan** (single DRI owner per milestone, weekly leading indicator, monthly lagging KPI)

## 4. Executable SOP & Vendor Audit Checklist

- **SOP Structure**: `Purpose & Trigger -> Role/DRI -> Required Access/Tools -> Step-by-Step Actions -> Quality Check -> Failure Escalation -> Last Verified Date`.
- **Vendor / Contract Pre-Review**: Check 3-year TCO (implementation, seats, usage overages, exit export cost), SLA uptime credits, data ownership/AI-training opt-out, termination-for-convenience, auto-renewal notice deadline, and indemnity caps. Always flag formal legal/CPA sign-off items clearly.

- **Practitioner Traps & Fixes (`Cases 24 & 40`)**: Computing LTV on gross revenue or mixing annual ARPU with monthly churn inflates LTV `12x` while `CCC` working-capital float drains cash, and physical/F&B margins vanish on unmeasured `10–15%` spoilage + auto-renewing SaaS contracts—audit margin-adjusted cash float and practice `#54`/`#55` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Every financial table balances and includes Base / Downside / Upside sensitivity cases
- [ ] Historical facts separated cleanly from modeled projections
- [ ] Clear DRI owners, kill criteria, and legal/tax review caveats included
