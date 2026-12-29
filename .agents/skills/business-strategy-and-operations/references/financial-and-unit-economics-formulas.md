# Financial, Unit-Economics, and Operations Formulas Reference

Audited equations and dimensional sanity checks for [`business-strategy-and-operations`](../SKILL.md). Compute every figure via sandbox Python/Node/spreadsheet scripts—never mental estimation.

---

## 1. Core Unit Economics & SaaS / Commerce Metrics

| Metric | Verified Formula | Common Trap to Catch |
| :--- | :--- | :--- |
| **Gross Margin %** | `(Net Revenue - Direct COGS) / Net Revenue` | Omitting payment processing fees (`~2.9% + $0.30`), hosting/inference cost per user, freight, or direct support labor from COGS |
| **Contribution Margin (CM)** | `Net Revenue - Direct COGS - Variable Fulfillment/Sales Commissions` | Using bare Gross Margin when variable fulfillment scales per order |
| **Blended vs Paid CAC** | `Total Sales & Marketing Spend (incl. salaries/tools) / New Paying Customers Acquired` | Counting only ad-click spend while ignoring agency/team overhead, or dividing current-month spend by organic signups when sales cycle is 60 days |
| **CAC Payback Period** | `CAC / (Monthly ARPU * Gross Margin %)` | Dividing by raw `ARPU` instead of gross-margin-adjusted `ARPU` (overstates payback speed by `1 / GM%`) |
| **Steady-State LTV** | `(ARPU * Gross Margin %) / Logo Churn Rate` *(same time unit!)* | Mixing **annual** ARPU with **monthly** churn (inflates LTV by `12x`!), or applying `1 / churn` to early-stage products with `< 12` months of cohort history (cap modeled lifetime at `24–36` months instead) |
| **Net Dollar Retention (NDR)** | `(Starting MRR + Expansion - Contraction - Churn) / Starting MRR` | Including *new* customer MRR from the period inside NDR |
| **Burn Multiple** *(David Sacks)* | `Net Cash Burned / Net New ARR Added` | `< 1.0x` elite, `1.0–1.5x` healthy, `> 2.0x` leaky bucket needing unit-economics repair before scaling spend |
| **Rule of 40** | `YoY Revenue Growth % + Free Cash Flow Margin %` | Mixing EBITDA adjustments that hide capitalized R&D cash burn |

---

## 2. Pricing Sensitivity & Break-Even Volume Shift

When changing price by proportion $\Delta P$ (e.g., $+0.20$ for a $+20\%$ price increase, or $-0.15$ for a $15\%$ discount) on a product with initial Contribution Margin ratio $CM_0$:

$$\text{Break-Even Volume Change } (\Delta Q_{\text{BE}}) = \frac{-\Delta P}{CM_0 + \Delta P}$$

- **Example (Verified)**: At $CM_0 = 0.60$ ($60\%$ contribution margin), a **$+20\%$ price increase** ($\Delta P = +0.20$) yields $\Delta Q_{\text{BE}} = -0.20 / (0.60 + 0.20) = -0.25$ (**$-25.0\%$**). Contribution profit rises even if unit volume drops up to $24.9\%$. Conversely, a **$-20\%$ discount** ($\Delta P = -0.20$) requires $\Delta Q_{\text{BE}} = +0.20 / (0.60 - 0.20) = +0.50$ (**$+50.0\%$ more unit volume**) just to tread water!

---

## 3. Working Capital, Throughput & Valuation Sanity Checks

- **Cash Conversion Cycle (`CCC`)**: `CCC (days) = DSO (Days Sales Outstanding) + DIO (Days Inventory Outstanding) - DPO (Days Payable Outstanding)`. Positive `CCC` means fast growth *consumes* cash even when profitable on paper!
- **Little's Law (Operations & Support Queues)**: `WIP (Items in System) = Throughput_Rate * Lead_Time` (`L = lambda * W`). To cut cycle time in half without adding staff, cut concurrent work-in-progress (`WIP`) in half.
- **Net Present Value (`NPV`)**: $\text{NPV} = \sum_{t=0}^{T} \frac{CF_t}{(1 + r)^t}$. Always test project sensitivity across three discount rates $r$ (cost of capital, $+300\text{ bps}$ stress, and opportunity-cost hurdle).
