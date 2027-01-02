# Financial, Unit-Economics, and Operations Formulas Reference

Model equations and dimensional sanity checks for [`business-strategy-and-operations`](../SKILL.md). Compute every figure via sandbox Python/Node/spreadsheet scripts—never mental estimation.

---

## 1. Core Unit Economics & SaaS / Commerce Metrics

| Metric | Formula and scope | Common Trap to Catch |
| :--- | :--- | :--- |
| **Gross margin ratio** | `(Net revenue − COGS) / Net revenue` | Reconcile COGS to the stated accounting policy. Classify processing, hosting, freight and support consistently, avoiding omissions and double counting. |
| **Contribution margin (CM)** | `Net revenue − total variable costs` | Include variable production, fulfillment and sales costs once. Separate fixed overhead even if included in COGS. |
| **Blended vs paid CAC** | Blended uses all acquisition costs divided by new paying customers. Paid CAC uses attributed paid costs and corresponding paid acquisitions. | State attribution, sales-cycle lag and allocation of overhead or retention costs. |
| **CAC Payback Period** | `CAC / (Monthly ARPU * Gross Margin %)` | Dividing by raw `ARPU` instead of gross-margin-adjusted `ARPU` (overstates payback speed by `1 / GM%`) |
| **Steady-state gross-profit LTV** | `(ARPU × gross margin ratio) / customer churn rate` for constant ARPU, positive constant churn, no discounting and a consistent time unit | Annualizing the monthly numerator alone inflates this model by `12×`. For immature cohorts, zero churn or changing margins, model period-by-period retention over a disclosed horizon. |
| **Net Dollar Retention (NDR)** | `(Starting MRR + Expansion - Contraction - Churn) / Starting MRR` | Including *new* customer MRR from the period inside NDR |
| **Burn multiple** | `Net cash burned / Net new ARR` over matching periods | When ARR growth is zero or negative, report components separately. Peer ranges depend on business stage and market conditions. |
| **Rule of 40** | `YoY Revenue Growth % + Free Cash Flow Margin %` | Mixing EBITDA adjustments that hide capitalized R&D cash burn |

---

Express percentages as fractions in multiplication. Match customer and account units across ARPU, CAC and churn. A zero denominator gives an undefined ratio. Payback assumes a positive and stable monthly gross profit per customer, with enough retained months to recover CAC. Otherwise use cumulative cohort cash flows.

## 2. Pricing Sensitivity & Break-Even Volume Shift

Assume one product, fixed cost and variable cost per unit unchanged, positive initial price, quantity and margin, and a positive new unit contribution. At or below zero new contribution, no finite nonnegative sales volume recovers the original positive contribution. If costs vary with price, use `Q_new / Q_old = old unit contribution / new unit contribution`.

When changing price by proportion $\Delta P$ (e.g., $+0.20$ for a $+20\%$ price increase, or $-0.15$ for a $15\%$ discount) on a product with initial Contribution Margin ratio $CM_0$:

$$\text{Break-Even Volume Change } (\Delta Q_{\text{BE}}) = \frac{-\Delta P}{CM_0 + \Delta P}$$

- **Worked example**: At $CM_0 = 0.60$ ($60\%$ contribution margin), a **$+20\%$ price increase** ($\Delta P = +0.20$) yields $\Delta Q_{\text{BE}} = -0.20 / (0.60 + 0.20) = -0.25$ (**$-25.0\%$**). Total contribution rises for any volume decline smaller than $25\%$ under these assumptions. Conversely, a **$-20\%$ discount** ($\Delta P = -0.20$) requires $\Delta Q_{\text{BE}} = +0.20 / (0.60 - 0.20) = +0.50$ (**$+50.0\%$ more unit volume**) just to tread water!

---

## 3. Working Capital, Throughput & Valuation Sanity Checks

- **Cash Conversion Cycle (`CCC`)**: `CCC (days) = DSO (Days Sales Outstanding) + DIO (Days Inventory Outstanding) - DPO (Days Payable Outstanding)`. A positive cycle can create a funding need. Estimate the cash impact using actual balances and timing.
- **Little's Law (Operations & Support Queues)**: `WIP (Items in System) = Throughput_Rate * Lead_Time` (`L = lambda * W`). Use long-run averages for the same stable system. Halving average WIP halves average lead time only if throughput stays constant.
- **Net Present Value (`NPV`)**: $\text{NPV} = \sum_{t=0}^{T} \frac{CF_t}{(1 + r)^t}$. Match the rate period and nominal or real basis to cash flows. As an example, test project sensitivity across three discount rates $r$ (cost of capital, $+300\text{ bps}$ stress, and opportunity-cost hurdle).
