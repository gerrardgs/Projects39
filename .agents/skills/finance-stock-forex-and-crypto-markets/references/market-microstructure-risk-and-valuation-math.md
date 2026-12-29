# Market Microstructure, Risk Sizing, and Valuation Equations Annex

Audited mathematical reference for [`finance-stock-forex-and-crypto-markets`](../SKILL.md) and rule [`20-finance-markets-stock-forex-and-crypto`](../../../rules/20-finance-markets-stock-forex-and-crypto.md).

---

## 1. Corporate Valuation (`FCFF`, `WACC`, `DCF`)

- **Free Cash Flow to Firm (`FCFF`)**:
  $$\text{FCFF} = \text{EBIT}(1 - t) + \text{D\&A} - \text{CapEx} - \Delta\text{NWC}$$
- **Weighted Average Cost of Capital (`WACC`)**:
  $$\text{WACC} = \frac{E}{E + D} k_e + \frac{D}{E + D} k_d (1 - t)$$
- **Gordon Growth Terminal Value (`TV_N`, valid strictly for $g < \text{WACC}$ and $g \le \text{long-run nominal GDP}$)**:
  $$\text{TV}_N = \frac{\text{FCFF}_N (1 + g)}{\text{WACC} - g}, \qquad \text{EV} = \sum_{t=1}^{N} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{TV}_N}{(1 + \text{WACC})^N}$$

---

## 2. Forex (`FX`) Pip Value, Lot Sizing & Covered Interest Parity

- **Standard Pip Convention**: `0.0001` (`10^{-4}`) for non-JPY pairs (`EUR/USD`); `0.01` (`10^{-2}`) for JPY pairs (`USD/JPY`).
- **Pip Value in Quote Currency**: $\text{Pip Value}_{\text{quote}} = \text{Lot Units} \times \text{Pip Size}$.
  - Example (`1` Standard Lot $= 100,000$ `EUR/USD`): $100,000 \times 0.0001 = \$10.00\text{ USD/pip}$ (`Mini` $10,000 = \$1.00/\text{pip}$; `Micro` $1,000 = \$0.10/\text{pip}$). If account currency differs from quote currency, divide/multiply by the live conversion rate.
- **Exact Risk-Bounded FX Position Size**:
  $$\text{Lots} = \frac{\text{Equity} \times r_{\text{trade}}}{\text{Stop}_{\text{pips}} \times \text{Pip Value per Lot}}$$
  *(Verified check: $\$10,000$ equity, $1\%$ risk $=\$100$, $25$-pip stop on `EUR/USD` at $\$10/\text{pip}/\text{std lot} \implies 100 / (25 \times 10) = 0.40$ standard lots $= 40,000$ units.)*
- **Covered Interest Rate Parity (`CIRP` Forward Rate)**:
  $$F = S \cdot \frac{1 + r_{\text{quote}} \cdot (d / B_{\text{quote}})}{1 + r_{\text{base}} \cdot (d / B_{\text{base}})}$$
  where $B \in \{360, 365\}$ is each currency's money-market day-count convention!

---

## 3. Crypto Derivatives Funding & DEX AMM Impermanent Loss

- **Perpetual Futures Annualized Funding Carry** (for 8-hour funding interval, $3 \times 365 = 1,095$ intervals/year):
  $$\text{APR}_{\text{simple}} = f_{8\text{h}} \times 3 \times 365$$
- **Constant-Product AMM ($x \cdot y = k$) Impermanent Loss (`IL`)**:
  For relative price ratio $r = P_1 / P_0 > 0$ (ignoring LP swap fee income):
  $$\text{IL}(r) = \frac{2\sqrt{r}}{1 + r} - 1$$
  - *Verified values*: $r = 1.25 \ (+25\%) \implies -0.62\%$; $r = 2.0 \ (2\times) \implies \frac{2\sqrt{2}}{3} - 1 \approx -5.72\%$; $r = 4.0 \ (4\times) \implies \frac{4}{5} - 1 = -20.00\%$.

---

## 4. Risk-Adjusted Return, Drawdown Asymmetry & Fractional Kelly

- **Drawdown Recovery Requirement** for fractional loss $D \in (0, 1)$:
  $$R_{\text{recover}} = \frac{D}{1 - D}$$
  *($D = 0.10 \implies +11.11\%$; $D = 0.25 \implies +33.33\%$; $D = 0.50 \implies +100.00\%$.)*
- **Annualized Sharpe & Sortino Ratios** ($N$ periods/year: `252` equity trading days, `365` crypto calendar days):
  $$\text{Sharpe} = \sqrt{N} \cdot \frac{\mathbb{E}[r_p - r_f]}{\sigma(r_p - r_f)}, \qquad \text{Sortino} = \sqrt{N} \cdot \frac{\mathbb{E}[r_p - r_f]}{\sqrt{\mathbb{E}[\min(0, r_p - r_f)^2]}}$$
- **Binary / Asymmetric Kelly Fraction & Practical Cap**:
  $$f^* = \frac{p \cdot b - (1 - p)}{b}$$
  where $p$ is win probability and $b = \text{Avg Win} / \text{Avg Loss}$. Because empirical $p$ and $b$ carry estimation error and fat-tailed kurtosis, institutional practice caps live deployment at **Quarter- to Half-Kelly** ($0.25 f^*$ to $0.50 f^*$) subject to a hard per-trade max equity loss ceiling.
