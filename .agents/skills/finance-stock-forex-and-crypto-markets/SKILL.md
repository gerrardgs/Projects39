---
name: finance-stock-forex-and-crypto-markets
description: "Analyzes corporate finance (3-statement, DCF, WACC), stock/equities fundamentals, Forex (FX pip/lot sizing, carry, macro), crypto spot/perps/DeFi market microstructure, leakage-free quant backtesting, and ruin-proof portfolio risk management. Use for financial modeling, stock/FX/crypto market analysis, or quant research."
---

# Corporate Finance, Stock, Forex, and Crypto Markets Engineering

Applies institutional-grade financial math, market-microstructure realism, and ruin-prevention risk controls across **Corporate Finance, Equities (`Stock`), Foreign Exchange (`Forex`), and Digital Assets (`Crypto`)**. Pair with rule [`20-finance-markets-stock-forex-and-crypto`](../../rules/20-finance-markets-stock-forex-and-crypto.md), [`business-strategy-and-operations`](../business-strategy-and-operations/SKILL.md), [`blockchain-web3-and-smart-contracts`](../blockchain-web3-and-smart-contracts/SKILL.md), and exact audited equations in [`references/market-microstructure-risk-and-valuation-math.md`](references/market-microstructure-risk-and-valuation-math.md).

> **Regulatory & Fiduciary Boundary**: All outputs provide educational and analytical frameworks—never personalized financial advice or guaranteed return claims. Flag jurisdictional tax, securities, and derivatives rules (`SEC`, `FCA`, `ESMA MiCA`, `OJK`/`Bappebti`) for licensed professional review.

## 1. Corporate Finance & Intrinsic Valuation (`3-Statement` & `DCF`)

1. **Three-Statement Integrity**: Reconcile Income Statement, Balance Sheet (`Assets == Liabilities + Equity`), and Cash Flow Statement (`Ending Cash == Beginning Cash + CFO + CFI + CFF`) in Python/spreadsheets—never mental math.
2. **Quality of Earnings Audit**: Compare `Operating Cash Flow (CFO)` against reported `Net Income` and check working-capital bloat (`DSO` receivables spikes, inventory buildup, capitalized opex, stock-based compensation dilution).
3. **DCF & Multiples Triage**: Compute `FCFF = EBIT(1 - t) + D&A - CapEx - Delta_NWC`, discount at `WACC`, check `ROIC vs WACC` spread (growth destroys value whenever `ROIC < WACC`!), and output a `WACC x Terminal Growth` sensitivity matrix rather than a single false-precision price target.

## 2. Stock, Forex (`FX`) & Crypto Market Microstructure

| Asset Class | Primary Mechanics to Model | Unique Hidden Traps to Audit |
| :--- | :--- | :--- |
| **Stocks / Equities** | Total return (dividends + splits + buybacks), float/ADV liquidity (`order <= 1–5% ADV`), factor exposures (market beta, size, value, momentum, quality), earnings-revision catalysts | Survivorship bias (omitting delisted firms), filing lag (using Q4 data on Jan 1 before the March `10-K` filing date!), borrow fees/recalls on shorts |
| **Forex (`FX`)** | Base/Quote convention (`EUR/USD`), exact `pip` value in account currency, lot tiers (`Standard = 100,000`, `Mini = 10,000`, `Micro = 1,000` base units), interest-rate differential rollover (`tom-next` carry) | Leverage illusion (`50:1`–`500:1` margin wiping equity on a `1%` central-bank gap), widening spreads during CPI/NFP/FOMC releases, correlated currency pairs doubling true USD exposure |
| **Crypto (`Spot, Perps & DEX`)** | `24/7/365` spot orderbook depth, perpetual futures **8-hour funding rates** & basis (`Mark` vs `Index` price), DEX Constant-Product (`x * y = k`) / concentrated-liquidity slippage & Impermanent Loss | Liquidation wicks & auto-deleveraging (`ADL`), CEX insolvency/custody risk (diversify + cold multisig), token unlock/FDV dilution cliffs, MEV sandwich attacks on wide DEX slippage tolerances |

## 3. Leakage-Free Quantitative Backtesting Protocol

Never trust a backtest until it passes all five falsification gates:
1. **Point-in-Time (`PIT`) Data**: Align every fundamental, macro, or alternative-data feature strictly to its **public release UTC timestamp** (`knowledge_time >= release_time + execution_delay`), never restatement dates.
2. **Transaction Cost & Slippage Deduction**: Subtract realistic round-trip commission + half-spread + volatility/size slippage + funding/borrow carry on every rebalance.
3. **Walk-Forward Out-of-Sample (`OOS`) Split**: Train -> Embargo/Purge overlapping labels -> Validate -> untouched OOS Test across at least one bull, bear, and high-volatility regime.
4. **Deflated Performance Metrics**: Report `CAGR`, annualized volatility, `Sharpe`, `Sortino`, `Max Drawdown (%)`, `Max Drawdown Duration`, `Calmar`, `Profit Factor`, and `Annual Turnover` alongside a passive buy-and-hold / equal-weight benchmark.
5. **Overfitting Check**: Test parameter stability across neighboring grid values; if changing a lookback from `20` to `22` days collapses Sharpe, reject the strategy as curve-fit noise.

## 4. Position Sizing & Portfolio Ruin Prevention

1. **Risk-First Sizing**: Define invalidation/stop distance *before* entry:
   $$\text{Position Units} = \frac{\text{Account Equity} \times \text{Max Risk \% per Trade}}{\text{Stop Distance per Unit (incl. slippage buffer)}}$$
2. **Portfolio Correlation & Drawdown Circuit Breakers**:
   - Recovery asymmetry: a `-20%` loss needs `+25%` to break even; `-50%` needs **`+100%`**; `-80%` needs **`+400%`**.
   - Enforce correlated-cluster risk caps (e.g., `<= 5–6%` total open risk across correlated tech stocks, USD pairs, or altcoins) and an automated daily/weekly drawdown pause ("tilt circuit breaker").

- **Practitioner Trap & Fix (`Case 14`)**: `Sharpe 3.8` backtests collapse `-35%` live due to survivorship bias, filing-date look-ahead, unmodeled spread/8h perp funding/FX rollover/AMM impermanent loss, and full-Kelly leverage—require walk-forward point-in-time net-of-cost tests, parameter plateau stability, and Quarter-Kelly `<= 1%` stop sizing (drill `#56` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 5. Verification Checklist

- [ ] Accounting identities, pip/lot units, funding/AMM equations, and drawdown math verified programmatically
- [ ] Backtests checked for look-ahead bias, survivorship bias, and net-of-fee/slippage realism
- [ ] Position sizing, leverage/liquidation distance, and custody/counterparty risks stated explicitly
- [ ] Clear non-advisory regulatory disclaimer included
