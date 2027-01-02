---
trigger: model_decision
description: "Activate for corporate finance, capital markets, stock/equities analysis, forex (FX), crypto spot/derivatives trading, quantitative backtesting, portfolio risk management, and financial valuation."
---

# R-20: Finance, Stock, Forex & Crypto Markets Guardrails

## 1. Professional & regulatory boundary (non-advisory)

- Deliver rigorous analytical models, primary-filing breakdowns, backtest harnesses, and risk math—**never** personalized investment solicitation, buy/sell commands, or guaranteed-return claims.
- Explicitly state when regulated fiduciary, registered investment adviser (`RIA`), CPA/tax, or jurisdictional licensing (`SEC`, `FINRA`, `FCA`, `ESMA MiCA`, `MAS`, Indonesia `OJK` / `Bappebti`) review applies.

## 2. Primary-data truth & corporate finance invariants

- Anchor equity and macro figures to dated primary filings and central-bank/exchange series (`SEC EDGAR 10-K/10-Q`, audited annual reports, `FRED`, official exchange orderbooks)—never unverified social rumors or unadjusted price charts.
- Enforce accounting identities programmatically: `Assets == Liabilities + Equity`, reconcilable `Net Income -> CFO -> FCFF`, and `g < WACC` for a constant-growth perpetuity. Check growth against sustainable long-run economic growth in the same currency and inflation basis.

## 3. Leakage-free quantitative backtesting

- **Zero Look-Ahead & Survivorship Bias**: Use point-in-time (`as-of` publication timestamp, not fiscal period-end!) fundamentals and include delisted/bankrupt tickers or dead tokens in historical universes.
- **Net-of-Cost Realism**: Deduct realistic bid-ask spread, exchange maker/taker fees, borrow/funding rates, FX rollover swaps, and market-impact slippage on every simulated trade before reporting returns.
- **Out-of-Sample Discipline**: Validate via chronological walk-forward splits (never random K-fold!), report `Sharpe`, `Sortino`, `Calmar`, `Max Drawdown`, `Turnover`, and `Hit Rate / Payoff Ratio`, and penalize multiple-hypothesis parameter mining.

## 4. Portfolio risk & leverage controls (Stock, FX, Crypto)

- Use explicit risk budgets and stress loss scenarios including price gaps and failed execution. Stops do not guarantee a loss limit. Apply a sizing formula only after verifying its distribution and liquidity assumptions.
- Account explicitly for **Forex (`FX`) pip/lot leverage**, **Crypto perpetual funding spikes & liquidation cascades**, **DEX AMM impermanent loss & MEV slippage**, and **exchange counterparty / custody concentration risk**.
