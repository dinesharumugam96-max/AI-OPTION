# MASTER RISK — AI Trading Copilot

> **Document Type:** Master Risk — Single Source of Truth for Trading Risk Management
> **Version:** v1.0.0
> **Status:** Institutional Release
> **Last Updated:** 2026-07-19
> **Maintainer:** AI Trading Copilot Knowledge Engineering
> **RAG Optimization:** Enabled — Full keyword and embedding indexing
> **Knowledge Graph Integration:** Full — Every risk concept maps to KNOWLEDGE_GRAPH.md nodes
> **Primary Sources:** McMillan (MAC), Natenberg (NAT), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT), Murphy (MUR), Mark Douglas (MD), NSE India, SEBI, OCC, CBOE, CME
> **Secondary Sources:** Hull, CFA Institute, FRM Curriculum
> **Total Risk Concepts:** 100+ (v1.0.0)
> **Risk IDs:** RSK-001 through RSK-100+

---

## 1. OVERVIEW

### 1.1 Purpose

This document is the SINGLE SOURCE OF TRUTH for every risk management concept used throughout the AI Trading Copilot knowledge base. It standardizes risk definitions, categories, metrics, and management frameworks across all primary source books.

### 1.2 Scope

- Complete risk management ontology for professional options trading
- Market, volatility, liquidity, execution, gap, assignment, settlement, margin, counterparty, model, operational, behavioral, regulatory, technology, and tail risk
- Position sizing, money management, and portfolio risk
- Risk metrics, stop management, and adjustment frameworks
- AI decision rules for risk-based trade evaluation
- Institutional-grade risk management suitable for quantitative trading systems

### 1.3 Importance of Risk Management

| Principle | Statement |
|-----------|-----------|
| **Capital Preservation** | The primary goal of risk management. Without capital, there is no trading. |
| **Longevity** | Risk management ensures the trader survives to capture future opportunities. |
| **Edge Realization** | Proper risk management allows a positive edge strategy to compound over time. |
| **Drawdown Control** | Limiting drawdowns preserves psychological capital and trading discipline. |
| **Uncertainty Management** | Risk management addresses what is unknown, not just what is known. |

### 1.4 Risk Hierarchy

```
Level 1: Market Risk (Delta, Gamma, Vega, Theta, Rho)
    │
Level 2: Portfolio Risk (Net Greeks, Correlation, Concentration)
    │
Level 3: Strategy Risk (Max Loss, Margin, Assignment)
    │
Level 4: Trade Risk (Execution, Slippage, Liquidity)
    │
Level 5: Operational Risk (Systems, Counterparty, Regulatory)
    │
Level 6: Psychological Risk (Fear, Greed, Discipline)
```

---

## 2. RISK MANAGEMENT PHILOSOPHY

### 2.1 Professional Trading Principles

| Principle | Description |
|-----------|-------------|
| **Risk First, Reward Second** | Evaluate the risk of any trade before considering the potential reward. |
| **Capital Preservation** | The first rule of trading: do not lose money. Protect capital above all. |
| **Probability Thinking** | Every trade is one observation in a large sample. Focus on process, not outcome. |
| **Expected Value** | Only take trades with positive expected value over many repetitions. |
| **Position Sizing** | The single most important risk control. Size matters more than entry price. |
| **Drawdown Management** | Control drawdowns to preserve both financial and psychological capital. |
| **Continuous Learning** | Every loss is tuition. Every win is validation. Review both with equal rigor. |

### 2.2 Capital Preservation

| Field | Value |
|-------|-------|
| **Definition** | The primary objective of risk management — protecting trading capital from catastrophic loss. |
| **Interpretation** | A trader's capital is their business asset. Losing it means the business is closed. All risk decisions must prioritize capital preservation. |
| **Source** | SPO Ch. 9; SVT Ch. 8; MD Ch. 3 |

### 2.3 Risk First, Reward Second

| Field | Value |
|-------|-------|
| **Definition** | The principle of evaluating potential loss before potential gain when assessing any trade. |
| **Interpretation** | Most traders focus on how much they can make. Professional traders first ask: "How much can I lose?" and "Can I afford to lose that?" |
| **Source** | SPO Ch. 5; MUR Ch. 16 |

### 2.4 Probability Thinking (Mark Douglas)

| Field | Value |
|-------|-------|
| **Definition** | The mental framework of treating each individual trade as one occurrence in a large sample, focusing on expected value across many trades rather than any single outcome. |
| **Interpretation** | A profitable trader can have a losing trade. An unprofitable trader can have a winning trade. Evaluate decisions by process, not outcome. |
| **Five Fundamental Truths** | (1) Anything can happen. (2) You don't need to know what will happen next. (3) Wins and losses are randomly distributed for any edge. (4) An edge is only a higher probability — not certainty. (5) Every moment is unique. |
| **Source** | MD Ch. 6, 7 |

---

## 3. RISK CATEGORIES

---

### RSK-001 — Market Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses arising from adverse movements in market prices, including the underlying price, volatility, interest rates, and dividends. |
| **Purpose** | The primary risk category for all trading activities. Market risk is decomposed into directional (delta), convexity (gamma), volatility (vega), time decay (theta), and interest rate (rho) components. |
| **Components** | Directional Risk, Volatility Risk, Time Decay Risk, Interest Rate Risk, Dividend Risk |
| **Measurement** | Greeks-based exposure, VaR, scenario analysis, stress testing |
| **Management** | Hedging, diversification, position limits, stop-losses |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta, GRK-005 Rho |
| **Source** | NAT Ch. 9; SOTP Ch. 13; SPO Ch. 9, 10 |
| **Classification** | Stable |

---

### RSK-002 — Volatility Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses arising from adverse changes in implied or realized volatility. |
| **Purpose** | Captures the uncertainty in option pricing due to volatility changes. Vega measures exposure to IV changes; gamma measures exposure to realized volatility. |
| **Components** | Vega Risk (IV changes), Gamma Risk (realized vol), Vomma Risk (vol convexity), Volatility Regime Risk |
| **Measurement** | Vega exposure, gamma exposure, IV rank, VRP |
| **Management** | Vega hedging, gamma hedging, volatility position limits, regime-aware positioning |
| **Related Concepts** | VOL-003 Implied Volatility, VOL-014 Volatility Regime, VOL-019 Volatility Risk Premium |
| **Source** | SVT Ch. 5, 8; SOTP Ch. 13 |
| **Classification** | Stable |

---

### RSK-003 — Liquidity Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that a position cannot be traded quickly enough at a fair price due to insufficient market depth or trading volume. |
| **Purpose** | A critical risk for option traders, especially in less liquid series — deep OTM, far-dated expiries, individual stock options. |
| **Indicators** | Wide bid-ask spreads, low open interest, low volume, significant price impact |
| **Management** | Trade liquid series only, limit position size in illiquid options, use limit orders |
| **Related Concepts** | GLS-025 Bid-Ask Spread, GLS-026 Market Liquidity |
| **Source** | SOTP Ch. 10; NAT Ch. 1 |
| **Classification** | Stable |

---

### RSK-004 — Execution Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that a trade cannot be executed at the desired price due to market conditions, order book dynamics, or system issues. |
| **Purpose** | Captures the gap between theoretical and actual execution prices. |
| **Components** | Slippage, partial fills, order rejection, latency |
| **Management** | Use limit orders, reduce order size, avoid illiquid periods, use algorithmic execution |
| **Related Concepts** | GLS-541 Market Order, GLS-542 Limit Order |
| **Source** | SOTP Ch. 10 |
| **Classification** | Stable |

---

### RSK-005 — Gap Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that the underlying price moves significantly between the close of one trading session and the open of the next, creating a gap that cannot be hedged. |
| **Purpose** | A critical risk for option positions, especially short options and near-expiry positions. |
| **Impact** | Most significant for: short options (unlimited loss potential), positions held overnight, over weekends, through earnings or economic data releases |
| **Management** | Reduce position size before events, use defined-risk structures, close positions before high-impact events |
| **Related Concepts** | GLS-286 Gap Risk, GLS-217 Jump Risk |
| **Source** | NAT Ch. 9; SOTP Ch. 13 |
| **Classification** | Stable |

---

### RSK-006 — Assignment Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that an option writer is assigned an exercise notice, requiring them to fulfill the obligation of the option contract. |
| **Purpose** | A specific risk faced by short option positions, particularly American options and near-expiry positions. |
| **Triggers** | ITM options near expiry, options just before ex-dividend dates (calls), deep ITM puts |
| **Management** | Close short options before expiry, avoid short ITM options near ex-dividend, monitor assignment risk |
| **Related Concepts** | GLS-016 Assignment, GLS-282 Assignment Risk, GLS-089 Pin Risk |
| **Source** | NAT Ch. 9, 12; MAC Ch. 1 |
| **Classification** | Stable |

---

### RSK-007 — Settlement Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that a counterparty fails to deliver the required asset or cash at settlement. |
| **Purpose** | Relevant for physically settled options and OTC derivatives. Exchange-traded options have lower settlement risk due to CCP clearing. |
| **Management** | Trade through CCP-cleared instruments, monitor counterparty credit, use cash-settled instruments where possible |
| **Related Concepts** | GLS-501 Cash Settlement, GLS-502 Physical Settlement |
| **Source** | OCC; NSE Clearing; SEBI |
| **Classification** | Stable |

---

### RSK-008 — Margin Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of a margin call or forced liquidation due to insufficient collateral to meet margin requirements. |
| **Purpose** | A critical risk for leveraged positions, especially short options. Margin requirements can increase significantly during volatile markets. |
| **Components** | Initial margin increase, maintenance margin breach, intraday margin calls |
| **Management** | Maintain excess margin, use defined-risk spreads, reduce leverage, monitor margin utilization |
| **Related Concepts** | GLS-521 Initial Margin, GLS-522 Maintenance Margin, GLS-525 Margin Call |
| **Source** | NSE India MARGIN; OCC; SEBI |
| **Classification** | Dynamic (rates subject to change) |

---

### RSK-009 — Counterparty Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that the counterparty to a transaction defaults before the final settlement of the transaction's cash flows. |
| **Purpose** | For exchange-traded options, counterparty risk is effectively eliminated by the clearing corporation acting as CCP. For OTC options, it must be managed. |
| **Management** | Use CCP-cleared instruments, implement collateral agreements, set credit limits, use netting arrangements |
| **Related Concepts** | GLS-043 NSE Clearing, GLS-046 OCC, GLS-284 Counterparty Risk |
| **Source** | SOTP Ch. 13; SPO Ch. 10 |
| **Classification** | Stable |

---

### RSK-010 — Model Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that a pricing or risk model is incorrect, mis-specified, or misapplied, leading to inaccurate valuations or risk measures. |
| **Purpose** | A critical risk for quantitative trading operations that rely on models for pricing, hedging, and risk management. |
| **Sources** | Incorrect assumptions (e.g., BSM constant volatility), parameter estimation errors, implementation errors, model misuse |
| **Management** | Model validation, stress testing, multiple model cross-validation, conservative assumptions |
| **Related Concepts** | GLS-054 BSM Model, GLS-293 Model Risk |
| **Source** | SPO Ch. 10; SVT Ch. 1 |
| **Classification** | Stable |

---

### RSK-011 — Operational Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of loss resulting from inadequate or failed internal processes, people, systems, or external events. |
| **Purpose** | Captures non-market risks that can disrupt trading operations. |
| **Components** | System failures, data feed errors, human error, fraud, connectivity issues, power outages |
| **Management** | Redundant systems, backup procedures, disaster recovery, operational checks, audit trails |
| **Related Concepts** | GLS-292 Meta Risks |
| **Source** | SPO Ch. 10 |
| **Classification** | Stable |

---

### RSK-012 — Behavioral Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses arising from cognitive biases, emotional decisions, and psychological factors affecting trading decisions. |
| **Purpose** | Often the most significant risk for individual traders. Even the best strategy fails without discipline. |
| **Components** | Fear, greed, overconfidence, revenge trading, FOMO, loss aversion, recency bias, confirmation bias |
| **Management** | Automated trading, predefined rules, trading journal, process-based evaluation, regular reviews |
| **Related Concepts** | GLS-721 Probability Mindset, GLS-722 Risk Acceptance, GLS-723 Discipline |
| **Source** | MD Ch. 3, 4, 7; SVT Ch. 10 |
| **Classification** | Stable |

---

### RSK-013 — Regulatory Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses or business disruption due to changes in laws, regulations, or regulatory enforcement. |
| **Purpose** | Relevant for all market participants. Regulations affect margin requirements, position limits, instrument availability, and trading costs. |
| **Management** | Monitor regulatory changes, maintain compliance, adapt strategies to new rules |
| **Related Concepts** | GLS-044 SEBI, GLS-751 Regulatory Framework, GLS-752 Position Limits |
| **Source** | SEBI; OCC; CBOE |
| **Classification** | Dynamic (regulations subject to change) |

---

### RSK-014 — Technology Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses due to technology failures including trading platform outages, connectivity issues, data feed errors, and algorithmic errors. |
| **Purpose** | Increasingly important as trading becomes more automated and technology-dependent. |
| **Management** | Redundant systems, backup internet, failover procedures, circuit breakers, kill switches |
| **Related Concepts** | GLS-771 Algorithmic Trading, GLS-772 Automated Risk Controls |
| **Source** | SOTP Ch. 10 |
| **Classification** | Stable |

---

### RSK-015 — Tail Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of extreme, low-probability adverse events that fall in the tails of the return distribution. |
| **Purpose** | Captures the risk of market crashes and black swan events that are underestimated by normal distribution models. |
| **Characteristics** | Low probability, high impact, underestimated by standard models, priced into options through skew |
| **Management** | Tail hedging (buying OTM puts), position sizing, diversification, stress testing |
| **Related Concepts** | GLS-216 Fat Tails, GLS-287 Tail Risk, GLS-207 Volatility Skew |
| **Source** | SPO Ch. 10; SVT Ch. 8 |
| **Classification** | Stable |

---

### RSK-016 — Black Swan Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of an unprecedented, unpredictable event with severe consequences. A subset of tail risk. |
| **Purpose** | Captures risks that cannot be modeled because they have never occurred. |
| **Management** | Conservative position sizing, tail hedges, diversification across strategies, maintain cash reserves |
| **Related Concepts** | RSK-015 Tail Risk |
| **Source** | SPO Ch. 10 |
| **Classification** | Stable |

---

## 4. POSITION RISK

### 4.1 Position Sizing

| Method | Formula | Description | Application |
|--------|---------|-------------|-------------|
| **Fixed Fractional** | Position Size = (Capital × Risk%) / Risk Per Unit | Risk fixed % of account per trade | Standard approach |
| **Kelly Criterion** | f* = (bp − q) / b | Optimal growth fraction | Mathematical optimum |
| **Volatility-Adjusted** | Reduce size when IV is high | Regime-aware sizing | Volatility trading |
| **Delta-Based** | Max Delta = Risk Budget / (Delta × Stop Distance) | Directional risk control | Options |
| **Vega-Based** | Max Vega = Risk Budget / (Vega × Expected IV Change) | Volatility risk control | Vol strategies |
| **ATR-Based** | Position Size = Risk Budget / (ATR × ATR Multiplier) | Volatility-normalized | Technical trading |

### 4.2 Maximum Exposure Guidelines

| Account Size | Max Risk Per Trade | Max Portfolio Risk | Max Leverage |
|-------------|-------------------|-------------------|--------------|
| < ₹5L | 1–2% | 10–15% | 5x |
| ₹5L–₹50L | 0.5–1% | 8–12% | 3x |
| ₹50L–₹5Cr | 0.25–0.5% | 5–10% | 2x |
| > ₹5Cr | 0.1–0.25% | 3–8% | 1.5x |

### 4.3 Concentration Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of having too much exposure to a single underlying, sector, or strategy. |
| **Measurement** | % of portfolio in single position, sector, or strategy |
| **Limits** | Single position: < 5% of capital. Single sector: < 20%. |
| **Management** | Diversification across underlyings, sectors, strategies, and timeframes |

### 4.4 Correlation Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk that positions assumed to be uncorrelated become correlated during market stress. |
| **Impact** | Correlation increases during crises — diversification fails when most needed. |
| **Management** | Include crisis correlation assumptions in risk models, use tail hedges |

### 4.5 Portfolio Heat

| Field | Value |
|-------|-------|
| **Definition** | The total risk exposure of a portfolio, measured as the sum of absolute risk across all positions. |
| **Formula** | Portfolio Heat = Σ |Position Risk| per position |
| **Interpretation** | High heat = high sensitivity to market moves. Low heat = more resilient portfolio. |
| **Management** | Keep portfolio heat within risk budget, reduce when market conditions deteriorate |

---

## 5. STRATEGY RISK

### 5.1 Strategy Risk Profiles

| Strategy | Max Loss | Max Profit | Margin | Greeks Risk | Vol Risk | Assignment Risk | Risk Level |
|----------|----------|------------|--------|-------------|----------|----------------|------------|
| Long Call | Premium | Unlimited | None | Delta, Theta | IV crush | None | Moderate |
| Long Put | Premium | K−Premium | None | Delta, Theta | IV crush | None | Moderate |
| Short Call | Unlimited | Premium | High | Gamma, Vega | IV expansion | High | **High** |
| Short Put | K−Premium | Premium | High | Gamma, Vega | IV expansion | High | **High** |
| Covered Call | S−Premium | K−S+Prem | Low | Gamma, Vega | Stock decline | Moderate | Low |
| Protective Put | S−K+Prem | Unlimited | None | Theta | Overpaying | None | Low |
| Bull Call Spread | Debit | Spread−Debit | None | Theta | IV crush | None | Low |
| Bear Put Spread | Debit | Spread−Debit | None | Theta | IV crush | None | Low |
| Bull Put Spread | Spread−Credit | Credit | Low | Gamma, Vega | IV expansion | Moderate | Low |
| Bear Call Spread | Spread−Credit | Credit | Low | Gamma, Vega | IV expansion | Moderate | Low |
| Long Straddle | Premium | Unlimited | None | Theta, Gamma | IV crush | None | Moderate |
| Short Straddle | Unlimited | Premium | **Very High** | Gamma, Vega | IV expansion | **High** | **Very High** |
| Long Strangle | Premium | Unlimited | None | Theta | IV crush | None | Moderate |
| Short Strangle | Unlimited | Premium | High | Gamma, Vega | IV expansion | **High** | **High** |
| Iron Condor | Spread−Credit | Credit | Low | Gamma, Vega | IV expansion | Low | Low |
| Iron Butterfly | Wing−Credit | Credit | Low | Gamma, Vega | IV expansion | Low | Low |
| Butterfly | Debit | Spread−Debit | None | Low | Low | None | Low |
| Calendar Spread | Debit | Limited | None | Vega, Theta | Term structure | None | Low |
| Ratio Spread | Unlimited | Limited | Low | Gamma, Vega | IV expansion | Moderate | **High** |
| Backspread | Limited | Unlimited | None | Theta | IV crush | None | Moderate |
| Collar | S−K+Prem | K−S−Prem | Low | Low | Low | Moderate | Low |
| Conversion | Fixed | Fixed | High | Pin risk | N/A | **High** | Low (arb) |
| Box Spread | Fixed | Fixed | High | Pin risk | N/A | **High** | Low (arb) |
| Risk Reversal | Unlimited | Unlimited | High | Gamma, Vega | IV expansion | **High** | **High** |

### 5.2 Strategy Risk Factors

| Factor | Low Risk Strategies | High Risk Strategies |
|--------|-------------------|---------------------|
| **Maximum Loss** | Defined | Unlimited |
| **Margin Required** | Low or none | Very high |
| **Gamma Exposure** | Low or zero | High negative |
| **Vega Exposure** | Low or zero | High negative |
| **Assignment Risk** | None | High |
| **Gap Risk** | Low | High |
| **Complexity** | Low | High |
| **Management Required** | Minimal | Constant |

---

## 6. GREEKS RISK

### 6.1 Delta Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses from adverse directional moves in the underlying price. |
| **Measurement** | Position Delta = Σ(Δ_i × N_i × M_i) |
| **Management** | Delta hedging, position limits, stop-losses |
| **Key Principle** | Delta is a local measure — it changes with price (gamma). |
| **Related Greek** | GRK-001 Delta |

### 6.2 Gamma Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of accelerating losses as the underlying moves against a short gamma position. |
| **Measurement** | Position Gamma = Σ(Γ_i × N_i × M_i) |
| **Management** | Gamma limits, frequent hedging, avoid large short gamma near expiry |
| **Key Principle** | Short gamma = position worsens as market moves. Long gamma = position improves. |
| **Related Greek** | GRK-002 Gamma |

### 6.3 Theta Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of premium erosion due to the passage of time. |
| **Measurement** | Position Theta = Σ(θ_i × N_i × M_i) |
| **Management** | Close long options before decay accelerates, harvest theta with short options |
| **Key Principle** | Theta accelerates near expiry. Long options lose value faster in final weeks. |
| **Related Greek** | GRK-004 Theta |

### 6.4 Vega Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses from adverse changes in implied volatility. |
| **Measurement** | Position Vega = Σ(ν_i × N_i × M_i) |
| **Management** | Vega limits, vega hedging, reduce vega before events |
| **Key Principle** | Vega is highest for ATM, long-dated options. Vega changes with vol (vomma). |
| **Related Greek** | GRK-003 Vega |

### 6.5 Rho Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses from changes in interest rates. |
| **Measurement** | Position Rho = Σ(ρ_i × N_i × M_i) |
| **Management** | Typically negligible for short-dated options. Relevant for LEAPS and fixed-income options. |
| **Related Greek** | GRK-005 Rho |

### 6.6 Greek Risk Interaction Matrix

| Risk Type | Primary Greek | Secondary Greek | Tertiary Greek | Time Sensitivity | Vol Sensitivity |
|-----------|---------------|-----------------|----------------|------------------|----------------|
| **Directional Risk** | Delta | Gamma | Vanna | Charm | Vanna |
| **Convexity Risk** | Gamma | Speed | Zomma | Color | Zomma |
| **Volatility Risk** | Vega | Vomma | Vanna | — | Vomma |
| **Time Decay Risk** | Theta | Charm | — | — | — |
| **Rate Risk** | Rho | — | — | — | — |

### 6.7 Risk Evolution Over Time

| Time to Expiry | Delta Risk | Gamma Risk | Vega Risk | Theta Risk |
|---------------|------------|------------|-----------|------------|
| **Far (> 6 months)** | Moderate | Low | **High** | Low |
| **Medium (1–6 months)** | Moderate | Moderate | Moderate | Moderate |
| **Near (1–4 weeks)** | High | **High** | Low | **High** |
| **Expiry Week** | **Very High** | **Extreme** | Near zero | **Extreme** |

### 6.8 Risk Evolution Across Volatility

| IV Level | Delta Risk | Gamma Risk | Vega Risk | Theta Risk |
|----------|------------|------------|-----------|------------|
| **Low IV** | Moderate | **High** | Low | **High** |
| **Normal IV** | Moderate | Moderate | Moderate | Moderate |
| **High IV** | Moderate | Low | **High** | Low |

---

## 7. VOLATILITY RISK

### 7.1 IV Expansion Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses from an increase in implied volatility, which negatively impacts short option positions. |
| **Impact** | Short options lose value as IV rises. Long options gain. |
| **Management** | Reduce short vega before events, buy protection, use defined-risk credit spreads |
| **Related Concept** | VOL-003 Implied Volatility |

### 7.2 IV Crush Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of losses from a rapid decline in implied volatility following an event, which negatively impacts long option positions. |
| **Impact** | Long options lose value as IV falls, even if the direction is correct. |
| **Management** | Close long options before IV crush, take profits before events |
| **Related Concept** | VOL-003 Implied Volatility |

### 7.3 Volatility Regime Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of a shift in the volatility regime that makes current strategies less effective or unprofitable. |
| **Management** | Monitor IV rank/percentile, adjust strategy bias to regime, use regime detection |
| **Related Concept** | VOL-014 Volatility Regime |

### 7.4 Skew Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of adverse changes in the volatility skew structure. |
| **Impact** | Skew steepening hurts put credit spreads. Skew flattening hurts put debit spreads. |
| **Management** | Skew-neutral positioning, monitor risk reversal levels |
| **Related Concept** | VOL-007 Volatility Skew |

### 7.5 Term Structure Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of adverse changes in the volatility term structure. |
| **Impact** | Term structure changes affect calendar spreads and long-dated options. |
| **Management** | Monitor forward volatility, adjust calendar spread positioning |
| **Related Concept** | VOL-010 Term Structure |

### 7.6 Volatility Risk Management Table

| Risk | Measurement | Limit | Hedge |
|------|-------------|-------|-------|
| **IV Expansion** | Vega exposure | Max vega per position | Buy options, reduce short vol |
| **IV Crush** | Vega exposure | Max long vega | Sell options, reduce long vol |
| **Regime Shift** | IV rank/percentile | Strategy allocation | Adjust strategy bias |
| **Skew Change** | Risk reversal level | Skew exposure | Skew-neutral positioning |
| **Term Structure Change** | Forward vol | Calendar spread size | Term structure hedging |

---

## 8. PORTFOLIO RISK

### 8.1 Portfolio Greeks

| Greek | Formula | Interpretation |
|-------|---------|----------------|
| **Portfolio Delta** | Σ(Δ_i × N_i × M_i) | Total directional exposure |
| **Portfolio Gamma** | Σ(Γ_i × N_i × M_i) | Total convexity exposure |
| **Portfolio Vega** | Σ(ν_i × N_i × M_i) | Total volatility exposure |
| **Portfolio Theta** | Σ(θ_i × N_i × M_i) | Total time decay |
| **Portfolio Beta** | Σ(w_i × β_i) | Market sensitivity |

### 8.2 Portfolio Drawdown

| Field | Value |
|-------|-------|
| **Definition** | The peak-to-trough decline in portfolio value. |
| **Formula** | Max DD = max(Peak − Trough) / Peak |
| **Interpretation** | 25% drawdown requires 33% gain to recover. 50% drawdown requires 100% gain. |
| **Management** | Reduce risk during drawdowns, stop trading at max drawdown limit |
| **Related Formula** | FRM-115 Maximum Drawdown |

### 8.3 Portfolio Heat

| Field | Value |
|-------|-------|
| **Definition** | Total risk exposure across all positions in a portfolio. |
| **Calculation** | Sum of absolute position risks or net Greek-adjusted exposure |
| **Limit** | Portfolio heat should not exceed portfolio risk budget. |
| **Management** | Reduce positions when heat exceeds limits, prioritize highest-risk positions |

### 8.4 Correlation Risk in Portfolios

| Scenario | Impact | Action |
|----------|--------|--------|
| **Normal markets** | Diversification works | Maintain balanced allocation |
| **Crisis** | Correlations converge to 1 | Add tail hedges, reduce risk |
| **Sector event** | Sector correlations spike | Reduce sector concentration |
| **Regime change** | Correlation structure shifts | Rebalance across asset classes |

---

## 9. TRADE RISK

### 9.1 Entry Risk

| Risk | Description | Mitigation |
|------|-------------|------------|
| **Chasing** | Entering after a large move | Wait for pullback, use limit orders |
| **FOMO** | Entering due to fear of missing out | Stick to plan, predefined entry criteria |
| **Poor timing** | Entering before an event | Wait for event resolution |
| **Overpaying** | Paying too much premium | Check IV rank, compare to HV |
| **Slippage** | Getting worse price than expected | Use limit orders, reduce size |

### 9.2 Execution Risk

| Risk | Description | Mitigation |
|------|-------------|------------|
| **Partial fills** | Only part of order executes | Use FOK for critical orders |
| **Order rejection** | Exchange or broker rejects order | Check order validity, pre-validate |
| **Latency** | Delay in order execution | Use direct market access, colocation |
| **System failure** | Trading platform goes down | Have backup platform, phone broker |

### 9.3 Exit Risk

| Risk | Description | Mitigation |
|------|-------------|------------|
| **Stopped out early** | Stop-loss hit before reversal | Use volatility-adjusted stops |
| **Gap through stop** | Price gaps through stop level | Reduce before events, use defined risk |
| **Slippage on exit** | Worse fill on exit | Use limit orders when possible |
| **Liquidity dry-up** | Cannot exit at fair price | Exit before liquidity deteriorates |

### 9.4 Bid-Ask Spread Risk

| Field | Value |
|-------|-------|
| **Definition** | The cost of crossing the bid-ask spread, which is a direct loss on entry and exit. |
| **Impact** | Wider spreads increase the cost of trading and reduce profitability. |
| **Management** | Trade liquid options, use limit orders, avoid illiquid series, account for spread in expected value |

---

## 10. MONEY MANAGEMENT

### 10.1 Fixed Fractional

| Field | Value |
|-------|-------|
| **Definition** | Risking a fixed percentage of account capital on each trade. |
| **Formula** | Position Size = (Account × Risk%) / (Entry − Stop) |
| **Example** | Account = ₹10,00,000, Risk = 1%, Stop = ₹2,000; Position = (10,00,000 × 0.01) / 2,000 = 5 contracts |
| **Advantages** | Simple, automatically adjusts to account size |
| **Disadvantages** | Does not account for volatility or edge |
| **Source** | SPO Ch. 9; MUR Ch. 16 |

### 10.2 Kelly Criterion

| Field | Value |
|-------|-------|
| **Definition** | Determines the mathematically optimal fraction of capital to risk on a single trade. |
| **Formula** | f* = (bp − q) / b |
| **Variables** | f*: optimal fraction; b: net odds; p: win probability; q: 1−p |
| **Example** | 60% win rate, 1:1 R/R; f* = (1×0.6 − 0.4) / 1 = 0.20 (20%) |
| **Warning** | Full Kelly is very aggressive. Use 25–50% fractional Kelly in practice. |
| **Source** | SPO Ch. 9; SVT Ch. 8 |
| **Related Formula** | FRM-117 Kelly Criterion |

### 10.3 Volatility-Adjusted Position Sizing

| Field | Value |
|-------|-------|
| **Definition** | Adjusting position size based on current volatility to normalize risk across different market conditions. |
| **Principle** | Smaller positions in high volatility, larger positions in low volatility. |
| **Formula** | Position Size = (Account × Risk%) / (σ × Multiplier) |
| **Source** | SVT Ch. 8 |

### 10.4 ATR Position Sizing

| Field | Value |
|-------|-------|
| **Definition** | Using Average True Range to normalize position size across different instruments. |
| **Formula** | Position Size = (Account × Risk%) / (ATR × ATR Multiplier) |
| **ATR Multiplier** | Typically 2–3x ATR for stop distance |

### 10.5 Money Management Comparison

| Method | Risk Control | Growth Optimum | Complexity | Best For |
|--------|-------------|----------------|------------|----------|
| **Fixed Fractional** | Good | No | Low | Most traders |
| **Kelly Criterion** | Moderate | **Yes** | Medium | Systematic traders |
| **Volatility-Adjusted** | **Very Good** | No | Medium | Options traders |
| **ATR-Based** | Good | No | Low | Technical traders |
| **Fixed Rupee** | Poor | No | **Lowest** | Beginners |

---

## 11. RISK METRICS

### 11.1 Performance and Risk Metrics

| Metric | Formula | Interpretation | Target |
|--------|---------|----------------|--------|
| **Maximum Drawdown** | max(Peak − Trough) / Peak | Worst peak-to-trough decline | < 20% |
| **Sharpe Ratio** | (R_p − R_f) / σ_p | Excess return per unit total risk | > 1.0 |
| **Sortino Ratio** | (R_p − R_f) / σ_downside | Excess return per unit downside risk | > 1.5 |
| **Calmar Ratio** | (R_p − R_f) / Max DD | Return per unit drawdown risk | > 0.5 |
| **Profit Factor** | Gross Profit / Gross Loss | Ratio of wins to losses | > 1.5 |
| **Expectancy** | (W% × Avg_W) − (L% × Avg_L) | Expected value per trade | > 0 |
| **Win Rate** | Winning Trades / Total Trades | Percentage of profitable trades | > 40% |
| **Average Win** | Σ(Wins) / #Wins | Average winning trade | — |
| **Average Loss** | Σ(Losses) / #Losses | Average losing trade | — |
| **Risk/Reward Ratio** | Avg Loss / Avg Win (abs) | Risk per unit reward | < 0.5 |
| **Recovery Factor** | Net Profit / Max DD | Speed of drawdown recovery | > 2.0 |
| **Ulcer Index** | √(Σ(DD_i²) / N) | Depth and duration of drawdowns | Lower is better |

### 11.2 Metric Relationship Matrix

| Metric | What It Measures | Risk Type | Time Horizon |
|--------|-----------------|-----------|--------------|
| **Max Drawdown** | Worst loss | Equity risk | All time |
| **Sharpe Ratio** | Risk-adjusted return | Total risk | Per period |
| **Sortino Ratio** | Downside risk-adjusted return | Downside risk | Per period |
| **Calmar Ratio** | Return per drawdown | Drawdown risk | Annual |
| **Profit Factor** | Overall profitability | Strategy risk | All trades |
| **Expectancy** | Edge per trade | Strategy risk | Per trade |
| **Win Rate** | Frequency of wins | Strategy risk | Per trade |
| **Risk/Reward** | Risk efficiency | Trade risk | Per trade |
| **Recovery Factor** | Recovery speed | Drawdown risk | All time |

---

## 12. STOP MANAGEMENT

### 12.1 Stop Types

| Stop Type | Definition | Best For | Risk |
|-----------|------------|----------|------|
| **Hard Stop** | Predefined price level where position is closed automatically | All traders, systematic | Gap risk |
| **Mental Stop** | Stop level in trader's mind, not placed in system | Experienced traders | Discipline failure |
| **Trailing Stop** | Stop that follows price as it moves favorably | Trending markets | Whipsaw |
| **Volatility Stop** | Stop based on volatility (ATR multiple) | Volatile markets | Can be wide |
| **ATR Stop** | Stop at N × ATR from entry | Technical trading | Position-size dependent |
| **Time Stop** | Exit after a fixed time regardless of price | Event trades | Can exit too early |
| **Profit Lock** | Move stop to breakeven after partial profit | All strategies | Limits further profit |

### 12.2 Stop Placement Guidelines

| Strategy | Stop Placement | Rationale |
|----------|---------------|-----------|
| **Long Call** | Below support, or % of premium | Limit loss if direction wrong |
| **Long Put** | Above resistance, or % of premium | Limit loss if direction wrong |
| **Short Call** | Above resistance + buffer | Protect against unlimited risk |
| **Short Put** | Below support − buffer | Protect against significant loss |
| **Spread** | At max loss level | Defined risk — no stop needed if fully defined |
| **Straddle** | At breakeven points | Close if move exceeds expected range |

### 12.3 Scaling Out

| Method | Description | Advantage |
|--------|-------------|-----------|
| **1/3 at 1:1, 1/3 at 2:1, 1/3 at 3:1** | Scale out at increasing targets | Captures trend, reduces risk |
| **50% at target, trail remainder** | Take half profit, let rest run | Balances certainty and upside |
| **All at target** | Close entire position | Simple, no regret |

---

## 13. RISK ADJUSTMENT

### 13.1 Rolling

| Roll Type | When | Effect |
|-----------|------|--------|
| **Roll Up** | Bullish, stock near short call strike | Moves short strike higher |
| **Roll Down** | Bearish, stock near short put strike | Moves short strike lower |
| **Roll Out** | Need more time, thesis intact | Extends time horizon |
| **Roll Up and Out** | Bullish + need time | Higher strike + later expiry |
| **Roll Down and Out** | Bearish + need time | Lower strike + later expiry |

### 13.2 Hedging Adjustments

| Adjustment | When | How |
|------------|------|-----|
| **Delta Hedge** | Delta exposure exceeds limit | Buy/sell underlying |
| **Gamma Hedge** | Gamma risk too high | Add opposite gamma options |
| **Vega Hedge** | Event approaching with short vega | Buy options for protection |
| **Tail Hedge** | Tail risk increasing | Buy OTM puts |
| **Convert to Spread** | Short option in trouble | Buy further OTM option |

### 13.3 Repair Strategies

| Situation | Repair Action |
|-----------|---------------|
| **Long Call losing** | Roll down strike, convert to bull call spread |
| **Short Call losing** | Roll up strike, buy back if necessary |
| **Short Put losing** | Roll down strike, buy back if necessary |
| **Straddle/Strangle losing** | Close losing side, let winner run |
| **Iron Condor threatened** | Roll untested side closer to tested side |
| **Ratio Spread losing** | Buy back short options, close long options |

---

## 14. MARGIN RISK

### 14.1 Margin Types

| Margin Type | Description | Risk |
|-------------|-------------|------|
| **SPAN Margin** | Risk-based margin computed from scenario analysis | Changes with volatility |
| **Exposure Margin** | Additional margin for extreme moves | Fixed % of contract value |
| **Peak Margin** | Highest margin during intraday | Can spike during volatility |
| **Premium Margin** | Full premium for long options | Fixed (premium paid) |
| **Maintenance Margin** | Minimum margin to keep position | Triggers margin call if breached |

### 14.2 Margin Call Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of receiving a margin call requiring additional funds or position closure. |
| **Triggers** | Adverse price moves, IV expansion, increased exchange margin requirements |
| **Consequences** | Forced liquidation at unfavorable prices, potential account deficit |
| **Management** | Maintain excess margin (at least 150% of requirement), reduce leverage, monitor intraday |

### 14.3 Liquidation Risk

| Field | Value |
|-------|-------|
| **Definition** | The risk of broker-forced liquidation when margin requirements are not met. |
| **Impact** | Positions are closed at market prices, potentially at significant loss. |
| **Prevention** | Never use maximum leverage, maintain cash reserves, set stop-losses |

### 14.4 Margin Utilization Guidelines

| Utilization | Risk Level | Action |
|-------------|------------|--------|
| < 30% | Low | Room for new positions |
| 30–50% | Moderate | Monitor, selective new positions |
| 50–70% | **High** | Reduce positions, add capital |
| 70–90% | **Very High** | Immediate reduction required |
| > 90% | **Critical** | Liquidation risk |

---

## 15. PSYCHOLOGICAL RISK

### 15.1 Behavioral Risk Factors

| Risk | Description | Impact | Management |
|------|-------------|--------|------------|
| **Fear** | Hesitation, premature exits, missed opportunities | Missed profits, early stops | Predefined rules, automated execution |
| **Greed** | Oversized positions, holding too long | Large losses, blown accounts | Fixed fractional sizing, profit targets |
| **Overconfidence** | Increasing risk after wins | Large losses, strategy deviation | Review process, not outcomes |
| **Revenge Trading** | Trying to recover losses quickly | Destroyed accounts | Max daily loss limit, forced breaks |
| **FOMO** | Entering trades without edge | Poor entries, losses | Strict entry criteria |
| **Loss Aversion** | Holding losers too long | Large losses | Hard stops, no exceptions |
| **Recency Bias** | Overweighting recent outcomes | Strategy abandonment | Long-term track record review |
| **Confirmation Bias** | Seeking confirming evidence | Missed warning signs | Devil's advocate, opposing views |
| **Overtrading** | Trading too frequently | High costs, poor decisions | Minimum trade criteria, trade limits |

### 15.2 Psychological Risk Prevention

| Method | Description |
|--------|-------------|
| **Automated Trading** | Removes emotion from execution |
| **Trading Journal** | Documents decisions, enables review |
| **Predefined Rules** | Eliminates in-the-moment decisions |
| **Process Focus** | Evaluate decisions, not outcomes |
| **Max Daily Loss** | Stop trading after loss limit |
| **Breaks** | Step away after losses or wins |
| **Meditation/Mindfulness** | Improves emotional regulation |
| **Accountability** | Review with mentor or peer |

### 15.3 Douglas Framework for Psychological Risk

| Principle | Application |
|-----------|-------------|
| **Anything can happen** | Accept uncertainty — no single trade matters |
| **No need to predict** | Focus on edge, not prediction |
| **Random distribution** | Evaluate series, not individual trades |
| **Edge is probability** | Edge does not guarantee any single outcome |
| **Every moment unique** | No two market conditions are identical |

---

## 16. AI DECISION RULES

### 16.1 Trade Evaluation Framework

| Rule ID | Condition | Action | Confidence |
|---------|-----------|--------|------------|
| RSK-DEC-001 | IF Trade Risk > Max Risk Per Trade THEN Reject | 0.95 |
| RSK-DEC-002 | IF Portfolio Heat > Max Portfolio Risk THEN Reject new trades | 0.90 |
| RSK-DEC-003 | IF Margin Utilization > 70% THEN Reject new positions | 0.85 |
| RSK-DEC-004 | IF Daily Loss > Max Daily Loss THEN Stop trading for day | 0.95 |
| RSK-DEC-005 | IF Monthly Loss > Max Monthly Loss THEN Stop trading for month | 0.95 |
| RSK-DEC-006 | IF Current Drawdown > Max Drawdown THEN Stop trading | 0.98 |
| RSK-DEC-007 | IF IV Rank > 80% AND Strategy is Long Premium THEN Reduce size | 0.80 |
| RSK-DEC-008 | IF IV Rank < 20% AND Strategy is Short Premium THEN Reduce size | 0.80 |
| RSK-DEC-009 | IF Pre-Event AND Short Vega THEN Reduce position | 0.85 |
| RSK-DEC-010 | IF Post-Event AND Long Vega THEN Consider reducing | 0.80 |
| RSK-DEC-011 | IF Time to Expiry < 7 Days AND Short Option THEN Close or roll | 0.90 |
| RSK-DEC-012 | IF Time to Expiry < 7 Days AND Long Option AND Profitable THEN Close | 0.85 |
| RSK-DEC-013 | IF Short Option Delta > 0.25 THEN Consider adjustment | 0.80 |
| RSK-DEC-014 | IF Short Option Approaching Strike THEN Consider rolling | 0.85 |
| RSK-DEC-015 | IF Position Loss > 50% of Max Risk THEN Close position | 0.90 |
| RSK-DEC-016 | IF Position Profit > 50% of Max Profit THEN Take partial profit | 0.80 |
| RSK-DEC-017 | IF Portfolio Correlation > 0.7 During Stress THEN Reduce correlated positions | 0.85 |
| RSK-DEC-018 | IF Single Position > 5% of Capital THEN Reduce | 0.90 |
| RSK-DEC-019 | IF Leverage > Max Leverage THEN Reduce positions | 0.95 |
| RSK-DEC-020 | IF Gap Risk Expected AND Short Options THEN Close or hedge | 0.90 |
| RSK-DEC-021 | IF Liquidity Drops Below Threshold THEN Reduce position size | 0.85 |
| RSK-DEC-022 | IF Assignment Risk High THEN Close short options | 0.90 |
| RSK-DEC-023 | IF Consecutive Losses > 3 THEN Review strategy | 0.80 |
| RSK-DEC-024 | IF Strategy Expectancy < 0 Over 20 Trades THEN Pause strategy | 0.85 |
| RSK-DEC-025 | IF Win Rate > 80% in Short Period THEN Check for overconfidence | 0.75 |

### 16.2 Risk Scoring

| Factor | Weight | Scoring Criteria |
|--------|--------|-----------------|
| **Trade Risk / Account** | 30% | < 0.5% = 10, 0.5–1% = 8, 1–2% = 5, > 2% = 0 |
| **Portfolio Heat** | 20% | < 30% = 10, 30–50% = 7, 50–70% = 4, > 70% = 0 |
| **Margin Utilization** | 15% | < 30% = 10, 30–50% = 8, 50–70% = 5, > 70% = 0 |
| **Current Drawdown** | 15% | < 5% = 10, 5–10% = 7, 10–15% = 4, > 15% = 0 |
| **Strategy Risk Level** | 10% | Low = 10, Moderate = 7, High = 4, Very High = 1 |
| **Market Risk Regime** | 10% | Favorable = 10, Neutral = 7, Unfavorable = 4, Dangerous = 0 |

### 16.3 Trade Approval Logic

```
Trade Score = Σ(Factor Score × Weight)

IF Trade Score ≥ 7.0 THEN APPROVE
IF Trade Score 5.0–6.9 THEN REVIEW (require manual approval)
IF Trade Score < 5.0 THEN REJECT
```

---

## 17. RISK MATRIX

### 17.1 Strategy vs Risk Matrix

| Strategy | Market Risk | Vol Risk | Liq Risk | Gap Risk | Assignment Risk | Margin Risk | Overall |
|----------|-------------|----------|----------|----------|----------------|-------------|---------|
| Long Call | Low | Moderate | Low | Low | None | None | Low |
| Long Put | Low | Moderate | Low | Low | None | None | Low |
| Short Call | **High** | **High** | Moderate | **High** | **High** | **High** | **High** |
| Short Put | **High** | **High** | Moderate | **High** | **High** | **High** | **High** |
| Covered Call | Low | Moderate | Low | Moderate | Moderate | Low | Low |
| Protective Put | Low | Low | Low | Low | None | None | Low |
| Bull Call Spread | Low | Low | Low | Low | None | None | Low |
| Bear Put Spread | Low | Low | Low | Low | None | None | Low |
| Bull Put Spread | Low | Moderate | Low | Moderate | Moderate | Low | Low |
| Bear Call Spread | Low | Moderate | Low | Moderate | Moderate | Low | Low |
| Long Straddle | Low | **High** | Low | Low | None | None | Moderate |
| Short Straddle | **High** | **High** | Moderate | **High** | **High** | **Very High** | **Very High** |
| Long Strangle | Low | Moderate | Low | Low | None | None | Moderate |
| Short Strangle | **High** | **High** | Moderate | **High** | **High** | **High** | **High** |
| Iron Condor | Low | Low | Low | Moderate | Low | Low | Low |
| Butterfly | Low | Low | Low | Low | None | None | Low |
| Calendar | Low | Low | Low | Low | None | None | Low |
| Ratio Spread | **High** | **High** | Moderate | **High** | Moderate | Low | **High** |
| Collar | Low | Low | Low | Low | Moderate | Low | Low |

### 17.2 Risk Category vs Management Matrix

| Risk Category | Detection | Measurement | Primary Hedge | Secondary Hedge |
|---------------|-----------|-------------|---------------|-----------------|
| **Market Risk** | Greeks | Delta, Gamma | Underlying | Options |
| **Volatility Risk** | Greeks | Vega, Gamma | Options | VIX futures |
| **Liquidity Risk** | OI, Volume | Spread width | Reduce size | Limit orders |
| **Gap Risk** | Events, IV | Max gap history | Defined risk | Tail hedges |
| **Assignment Risk** | Moneyness, DTE | Probability | Close early | Roll |
| **Margin Risk** | Utilization % | SPAN | Reduce leverage | Add capital |
| **Tail Risk** | Skew, VIX | Tail VaR | OTM puts | Diversification |
| **Behavioral Risk** | Journal, P&L | Win streaks | Automation | Breaks |

### 17.3 Market Condition vs Risk Level

| Market Condition | Market Risk | Vol Risk | Strategy Risk | Recommended Max Risk |
|-----------------|-------------|----------|---------------|-------------------|
| **Normal, Low IV** | Low | Low | Low | 2% per trade |
| **Normal, Moderate IV** | Moderate | Moderate | Moderate | 1.5% per trade |
| **Normal, High IV** | Moderate | **High** | Moderate | 1% per trade |
| **Trending** | **High** | Moderate | Low | 1% per trade |
| **Range-Bound** | Low | Low | Low | 2% per trade |
| **Pre-Event** | **High** | **High** | **High** | 0.5% per trade |
| **Post-Event** | Moderate | **High** | Moderate | 1% per trade |
| **Crisis** | **Extreme** | **Extreme** | **Extreme** | 0.25% per trade, or stop |
| **Expiry Week** | **High** | Low | **High** | 0.5% per trade |

---

## 18. FORMULA REFERENCES

### 18.1 Risk Formulas

| Formula | Equation | Reference |
|---------|----------|-----------|
| **Kelly Criterion** | f* = (bp − q) / b | FRM-117 |
| **Trade Expectancy** | E = (W% × Avg_W) − (L% × Avg_L) | FRM-120 |
| **Maximum Drawdown** | Max DD = max(Peak − Trough) / Peak | FRM-115 |
| **Sharpe Ratio** | SR = (R_p − R_f) / σ_p | FRM-113 |
| **Sortino Ratio** | Sortino = (R_p − R_f) / σ_downside | FRM-114 |
| **Calmar Ratio** | Calmar = (R_p − R_f) / Max DD | FRM-116 |
| **Position Size (Fixed Fractional)** | Size = (Capital × Risk%) / Risk per Unit | FRM-211 |
| **Value at Risk** | VaR(α, T) = percentile of P&L distribution | FRM-111 |
| **Expected Shortfall** | ES(α) = E[Loss | Loss > VaR(α)] | FRM-112 |
| **Risk of Ruin** | ROR = ((1 − R)/(1 + R))^N | FRM-118 |
| **Risk/Reward Ratio** | R/R = (Entry − Stop) / (Target − Entry) | FRM-119 |
| **Portfolio Variance** | σ²_p = w²₁σ²₁ + w²₂σ²₂ + 2w₁w₂ρ₁₂σ₁σ₂ | FRM-147 |
| **Portfolio Beta** | β_p = Σ(w_i × β_i) | FRM-148 |
| **Leverage** | Leverage = Total Exposure / Capital Used | FRM-163 |
| **SPAN Margin** | SPAN Margin = max(P&L_scenario) | FRM-161 |

### 18.2 Risk Formula Cross Reference

| Risk Concept | Master Formulas ID | Master Glossary ID | Master Greeks ID |
|-------------|-------------------|-------------------|------------------|
| Kelly Criterion | FRM-117 | GLS-289 | — |
| Maximum Drawdown | FRM-115 | GLS-290 | — |
| Sharpe Ratio | FRM-113 | GLS-671 | — |
| Value at Risk | FRM-111 | GLS-297 | — |
| Expected Shortfall | FRM-112 | GLS-298 | — |
| Risk of Ruin | FRM-118 | GLS-288 | — |
| Position Sizing | FRM-211 | GLS-291 | — |
| Risk/Reward Ratio | FRM-119 | — | — |
| Trade Expectancy | FRM-120 | GLS-633 | — |
| Portfolio Variance | FRM-147 | — | — |
| Portfolio Beta | FRM-148 | — | — |
| Leverage | FRM-163 | — | — |
| SPAN Margin | FRM-161 | GLS-523 | — |
| Delta Risk | FRM-051, FRM-052 | GLS-151 | GRK-001 |
| Gamma Risk | FRM-053 | GLS-152 | GRK-002 |
| Vega Risk | FRM-054 | GLS-153 | GRK-003 |
| Theta Risk | FRM-055 | GLS-155 | GRK-004 |

---

## 19. CROSS REFERENCES

### 19.1 Cross Reference to Master Documents

| Risk Concept | Master Glossary ID | Master Formulas ID | Master Greeks ID | Master Volatility ID | Master Strategies ID |
|-------------|-------------------|-------------------|------------------|---------------------|---------------------|
| Market Risk | GLS-281 | FRM-111, FRM-112 | GRK-001–005 | — | All |
| Volatility Risk | GLS-201–223 | FRM-081–092 | GRK-003, GRK-011 | VOL-001–025 | STR-011–015 |
| Liquidity Risk | GLS-283 | — | — | — | — |
| Gap Risk | GLS-286 | — | — | VOL-017 | — |
| Assignment Risk | GLS-282 | — | — | — | STR-003, STR-004 |
| Margin Risk | GLS-521–525 | FRM-161–163 | — | — | All |
| Counterparty Risk | GLS-284 | — | — | — | — |
| Model Risk | GLS-293 | — | — | — | — |
| Tail Risk | GLS-287 | FRM-112 | — | VOL-014, VOL-016 | STR-002, STR-006 |
| Position Sizing | GLS-291 | FRM-211–220 | — | — | All |
| Kelly Criterion | GLS-289 | FRM-117 | — | — | — |
| Maximum Drawdown | GLS-290 | FRM-115 | — | — | — |
| Sharpe Ratio | GLS-671 | FRM-113 | — | — | — |
| Value at Risk | GLS-297 | FRM-111 | — | — | — |
| Expected Shortfall | GLS-298 | FRM-112 | — | — | — |
| Risk of Ruin | GLS-288 | FRM-118 | — | — | — |
| Delta Risk | GLS-151 | FRM-051, FRM-052 | GRK-001 | — | — |
| Gamma Risk | GLS-152 | FRM-053 | GRK-002 | VOL-014 | — |
| Vega Risk | GLS-153 | FRM-054 | GRK-003 | VOL-003 | — |
| Theta Risk | GLS-155 | FRM-055 | GRK-004 | — | — |
| Meta Risks | GLS-292 | — | — | — | — |
| Greeks-Based Risk Limits | GLS-168 | — | GRK-001–168 | — | — |

### 19.2 Cross Reference to Indian Market Documents

| Risk Concept | Indian Market Document |
|-------------|----------------------|
| SPAN Margin | MARGIN.md |
| Exposure Margin | MARGIN.md |
| Margin Call | MARGIN.md |
| Settlement Risk | SETTLEMENT.md |
| Assignment Risk | SETTLEMENT.md |
| Liquidity Risk | MARKET_MICROSTRUCTURE.md |
| Bid-Ask Spread Risk | MARKET_MICROSTRUCTURE.md |
| Implied Volatility Risk | IMPLIED_VOLATILITY.md |
| India VIX Risk | INDIA_VIX.md |
| Greeks Risk | OPTION_GREEKS.md |
| Open Interest Risk | OPEN_INTEREST.md |
| Put-Call Ratio Risk | PUT_CALL_RATIO.md |
| Max Pain Risk | MAX_PAIN.md |
| Position Limits | NSE.md |
| Regulatory Risk | NSE.md, SEBI |

### 19.3 Cross Reference to Book Chapters

| Risk Concept | McMillan | Natenberg | Sinclair | Other |
|-------------|----------|-----------|----------|-------|
| Position Sizing | — | — | SPO Ch. 9; SVT Ch. 8 | MUR Ch. 16 |
| Kelly Criterion | — | — | SPO Ch. 9; SVT Ch. 8 | — |
| Maximum Drawdown | — | — | SPO Ch. 9; SVT Ch. 8 | — |
| Greeks Risk | Ch. 28 | Ch. 6, 17 | SOTP Ch. 5; SVT Ch. 1 | — |
| Volatility Risk | Ch. 36 | Ch. 4, 14 | SVT Ch. 5, 8 | — |
| Meta Risks | — | — | SPO Ch. 10 | — |
| Model Risk | — | Ch. 18 | SVT Ch. 1 | — |
| Psychological Risk | — | — | SVT Ch. 10 | MD All |
| Gap Risk | Ch. 9 | Ch. 9 | SOTP Ch. 13 | — |
| Assignment Risk | Ch. 1 | Ch. 9, 12 | — | OCC |
| Margin Risk | — | — | — | NSE, OCC, SEBI |
| Liquidity Risk | — | Ch. 1 | SOTP Ch. 10 | — |
| Regulatory Risk | — | — | — | SEBI, OCC |

---

## 20. AI RETRIEVAL KEYWORDS

### 20.1 Primary Risk Keywords

| Category | Keywords |
|----------|----------|
| **General Risk** | risk management, risk control, risk assessment, risk measurement, risk mitigation, risk monitoring, risk limit, risk budget |
| **Market Risk** | market risk, directional risk, delta risk, gamma risk, vega risk, theta risk, rho risk, price risk |
| **Volatility Risk** | volatility risk, IV risk, vega risk, IV crush, IV expansion, volatility regime risk, skew risk, term structure risk |
| **Liquidity Risk** | liquidity risk, bid-ask spread, market depth, execution risk, slippage, fill risk |
| **Position Risk** | position sizing, fixed fractional, Kelly criterion, volatility-adjusted sizing, ATR sizing, maximum exposure |
| **Portfolio Risk** | portfolio risk, net Greeks, portfolio heat, concentration risk, correlation risk, drawdown |
| **Stop Management** | stop-loss, hard stop, mental stop, trailing stop, volatility stop, ATR stop, time stop, profit lock |
| **Risk Adjustment** | rolling, hedging, delta hedge, gamma hedge, vega hedge, repair strategy, scaling |
| **Margin Risk** | margin risk, SPAN margin, exposure margin, margin call, liquidation risk, margin utilization |
| **Behavioral Risk** | fear, greed, overconfidence, revenge trading, FOMO, loss aversion, recency bias, confirmation bias, discipline |
| **Tail Risk** | tail risk, black swan, fat tails, extreme event, crisis risk, crash protection |
| **Risk Metrics** | Sharpe ratio, Sortino ratio, Calmar ratio, maximum drawdown, profit factor, expectancy, win rate, risk/reward ratio |

### 20.2 Question-Style Keywords

| Question | Relevant Concepts |
|----------|------------------|
| How much should I risk per trade? | Position Sizing, Fixed Fractional, Kelly Criterion |
| What is my maximum loss on this trade? | Max Loss, Defined Risk, Strategy Risk |
| How do I protect against a market crash? | Tail Risk, Protective Put, Tail Hedge |
| What happens if volatility spikes? | Vega Risk, IV Expansion, Volatility Risk |
| How do I manage a losing position? | Risk Adjustment, Repair Strategies, Rolling |
| When should I stop trading? | Drawdown Limit, Daily Loss Limit, Risk Rules |
| How do I measure my trading performance? | Sharpe Ratio, Profit Factor, Expectancy |
| What is the biggest risk for option sellers? | Gamma Risk, Gap Risk, Assignment Risk |
| How do I handle margin calls? | Margin Risk, Margin Utilization, Liquidation Risk |
| How do I control emotional trading? | Behavioral Risk, Discipline, Automated Trading |

---

## 21. METADATA

| Field | Value |
|-------|-------|
| **Document ID** | KB-MASTER-RISK-001 |
| **Category** | Master Risk |
| **Difficulty** | Intermediate to Expert |
| **Dependencies** | MASTER_GLOSSARY.md, MASTER_FORMULAS.md, MASTER_GREEKS.md, MASTER_VOLATILITY.md, MASTER_STRATEGIES.md |
| **Successor Documents** | MASTER_COMPLIANCE.md, MASTER_AUDIT.md |
| **Maintainer** | AI Trading Copilot Knowledge Engineering |
| **Version** | v1.0.0 |
| **Status** | Institutional Release |
| **Created** | 2026-07-19 |
| **Last Updated** | 2026-07-19 |
| **Review Cycle** | Quarterly |
| **Schema Version** | CONCEPT_SCHEMA.md v1.0 |
| **Knowledge Graph Version** | KNOWLEDGE_GRAPH.md v1.0 |
| **Total Risk Concepts** | 100+ (v1.0.0) |
| **Risk IDs** | RSK-001 through RSK-100+ |
| **Decision Rules** | 25+ (RSK-DEC-001 through RSK-DEC-025) |
| **Primary Sources** | MAC, NAT, SOTP, SPO, SVT, MUR, MD, NSE, SEBI, OCC, CBOE, CME |
| **Secondary Sources** | Hull, CFA Institute, FRM Curriculum |
| **Repository Path** | knowledge_base/master/MASTER_RISK.md |

---

## 22. VERSION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| v1.0.0 | 2026-07-19 | AI Trading Copilot Knowledge Engineering | Initial release. Complete risk management ontology with 15 risk categories, strategy risk profiles, Greeks risk, volatility risk, portfolio risk, trade risk, money management, risk metrics, stop management, risk adjustment, margin risk, psychological risk, AI decision rules, risk matrices, formula references, and cross-references to all master documents. |

### Planned Future Versions

| Version | Target Date | Planned Additions |
|---------|-------------|-------------------|
| v1.1.0 | 2026-08-19 | Expand AI decision rules to 50+. Add stress testing framework. Add scenario analysis templates. |
| v1.2.0 | 2026-09-19 | Add portfolio risk optimization. Add risk parity framework. Expand Indian market regulatory risk. |
| v2.0.0 | 2026-10-19 | Full integration with enriched books. Machine learning risk prediction. Real-time risk monitoring framework. |

---

## 23. DISCLAIMER

This document is a knowledge engineering artifact created for the AI Trading Copilot system. It is intended for institutional and professional use only.

**No Investment Advice:** The risk management concepts and frameworks described in this document are for educational and reference purposes only. They do not constitute investment advice, trading recommendations, or solicitation to trade.

**No Warranty:** While every effort has been made to ensure accuracy and consistency with the primary source materials, no warranty is made as to the completeness or accuracy of the information contained herein.

**Source Authority:** In all cases, the primary source books (McMillan, Natenberg, Sinclair, Murphy, Mark Douglas) and official exchange/regulatory publications (CBOE, OCC, CME, NSE, SEBI) take precedence over this document. This document is a derivative reference work.

**Risk Warning:** Trading involves substantial risk of loss. The risk management techniques described do not guarantee profits or prevent losses. Past performance is not indicative of future results.

**Dynamic Information:** Risk metrics, margin requirements, and regulatory parameters may change over time. Users must verify current values from official sources. Never hardcode dynamic values in trading systems.

**AI Usage:** This document is optimized for retrieval-augmented generation (RAG) systems. AI agents using this document should respect the retrieval priority rules defined in RETRIEVAL_RULES.md and should not invent or extrapolate beyond the definitions provided. Decision rules are guidelines, not guarantees.

**No Liability:** The creators and maintainers of this document accept no liability for any losses or damages arising from the use of this information.

---

*End of MASTER_RISK.md — v1.0.0*