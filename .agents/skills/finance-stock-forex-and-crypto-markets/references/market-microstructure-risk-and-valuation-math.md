# Market Microstructure, Risk Sizing, and Valuation Equations Annex

Model assumptions and equations for [`finance-stock-forex-and-crypto-markets`](../SKILL.md) and rule [`20-finance-markets-stock-forex-and-crypto`](../../../rules/20-finance-markets-stock-forex-and-crypto.md).

---

## 1. Corporate Valuation (`FCFF`, `WACC`, `DCF`)

Use noncash operating working capital, market weights for debt and equity and matching currency and inflation assumptions. The simplified two-source model assumes a usable interest tax shield. Forecast next-period FCFF explicitly if terminal reinvestment or returns differ from year N.

- **Free Cash Flow to Firm (`FCFF`)**:
  $$\text{FCFF} = \text{EBIT}(1 - t) + \text{D\&A} - \text{CapEx} - \Delta\text{NWC}$$
- **Weighted Average Cost of Capital (`WACC`)**:
  $$\text{WACC} = \frac{E}{E + D} k_e + \frac{D}{E + D} k_d (1 - t)$$
- **Gordon Growth Terminal Value (`TV_N`, constant rates, $g < \text{WACC}$, sustainable growth consistent with the long-run economy)**:
  $$\text{TV}_N = \frac{\text{FCFF}_N (1 + g)}{\text{WACC} - g}, \qquad \text{EV} = \sum_{t=1}^{N} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{TV}_N}{(1 + \text{WACC})^N}$$

---

## 2. Forex (`FX`) Pip Value, Lot Sizing & Covered Interest Parity

- **Common pip convention for the examples below. Check contract specifications**: `0.0001` (`10^{-4}`) for many non-JPY pairs (`EUR/USD`); `0.01` (`10^{-2}`) for many JPY-quoted pairs (`USD/JPY`).
- **Pip Value in Quote Currency**: $\text{Pip Value}_{\text{quote}} = \text{Lot Units} \times \text{Pip Size}$.
  - Example (`1` Standard Lot $= 100,000$ `EUR/USD`): $100,000 \times 0.0001 = \$10.00\text{ USD/pip}$ (`Mini` $10,000 = \$1.00/\text{pip}$; `Micro` $1,000 = \$0.10/\text{pip}$). If account currency differs from quote currency, divide/multiply by the live conversion rate.
- **Planned FX position size before costs, assuming execution at the stop**:
  $$\text{Lots} = \frac{\text{Equity} \times r_{\text{trade}}}{\text{Stop}_{\text{pips}} \times \text{Pip Value per Lot}}$$
  *(Verified check: $\$10,000$ equity, $1\%$ risk $=\$100$, $25$-pip stop on `EUR/USD` at $\$10/\text{pip}/\text{std lot} \implies 100 / (25 \times 10) = 0.40$ standard lots $= 40,000$ units.)*
  A stop cannot guarantee the execution price. At the same size a 40-pip realized loss costs USD 160 before fees. Use positive stop distance and pip value in account currency, include trading costs, stress gaps, round size down to the permitted lot increment and check margin.
- **Covered Interest Rate Parity (`CIRP` Forward Rate)**:
  $$F = S \cdot \frac{1 + r_{\text{quote}} \cdot (d / B_{\text{quote}})}{1 + r_{\text{base}} \cdot (d / B_{\text{base}})}$$
  for quote units per base unit and simple interest. Use actual settlement dates, instrument day counts and funding conventions. The displayed formula assumes actual days over 360 or 365 and ignores [cross-currency basis](https://www.bis.org/publications/qr-201609/covered-interest-parity-lost-understanding-cross-currency-basis) and costs.

---

## 3. Crypto Derivatives Funding & DEX AMM Impermanent Loss

- **Perpetual Futures Annualized Funding Carry** (assuming a constant signed rate, fixed notional and an 8-hour funding interval, $3 \times 365 = 1,095$ intervals/year):
  $$\text{APR}_{\text{simple}} = f_{8\text{h}} \times 3 \times 365$$
- **Constant-Product AMM ($x \cdot y = k$) Impermanent Loss (`IL`)**:
  For relative price ratio $r = P_1 / P_0 > 0$ (full-range, equal initial values, ignoring fees and comparing with holding the original assets):
  $$\text{IL}(r) = \frac{2\sqrt{r}}{1 + r} - 1$$
  - *Verified values*: $r = 1.25 \ (+25\%) \implies -0.62\%$; $r = 2.0 \ (2\times) \implies \frac{2\sqrt{2}}{3} - 1 \approx -5.72\%$; $r = 4.0 \ (4\times) \implies \frac{4}{5} - 1 = -20.00\%$.

---

## 4. Risk-Adjusted Return, Drawdown Asymmetry & Fractional Kelly

- **Drawdown Recovery Requirement** for fractional loss $D \in (0, 1)$:
  $$R_{\text{recover}} = \frac{D}{1 - D}$$
  *($D = 0.10 \implies +11.11\%$; $D = 0.25 \implies +33.33\%$; $D = 0.50 \implies +100.00\%$.)*
- **Annualized Sharpe & Sortino Ratios** ($N$ periods/year: `252` equity trading days, `365` crypto calendar days):
  $$\text{Sharpe} = \sqrt{N} \cdot \frac{\mathbb{E}[r_p - r_f]}{\sigma(r_p - r_f)}, \qquad \text{Sortino} = \sqrt{N} \cdot \frac{\mathbb{E}[r_p - r_f]}{\sqrt{\mathbb{E}[\min(0, r_p - r_f)^2]}}$$
  Both annualizations are conventions for comparable periodic observations with stable distributions and negligible serial dependence. Use period-matched risk-free returns, state the Sortino target (here the risk-free rate), and report zero-denominator ratios as undefined.
- **Binary Kelly fraction**:
  $$f^* = \frac{p \cdot b - (1 - p)}{b}$$
  Here $p$ is the probability of a win paying net $b>0$ per unit staked. A loss forfeits that unit. The result assumes repeatable binary outcomes and log utility. Estimated average gains and losses alone do not justify applying this formula to variable payoffs. For a long-only model a nonpositive fraction implies no stake. Fractional Kelly is a scenario, with no guaranteed loss cap.
