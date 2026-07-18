# Implied Volatility (IV) — Reference Document

> **Purpose:** Authoritative reference on Implied Volatility (IV), its calculation methodology, interpretation, and applications for options pricing, volatility analysis, trading strategies, and risk management — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — Option Chain)
> **Supporting Sources:** [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), Natenberg (Option Volatility & Pricing), Sinclair (Volatility Trading)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-18

---

## Table of Contents

1. [Overview](#1-overview)
2. [Definition of Implied Volatility](#2-definition-of-implied-volatility)
3. [Historical Background](#3-historical-background)
4. [Option Pricing Relationship](#4-option-pricing-relationship)
5. [Black-Scholes Relationship](#5-black-scholes-relationship)
6. [Mathematical Foundation](#6-mathematical-foundation)
7. [Volatility Concepts](#7-volatility-concepts)
8. [Historical Volatility vs. Implied Volatility](#8-historical-volatility-vs-implied-volatility)
9. [Implied Volatility Surface](#9-implied-volatility-surface)
10. [Volatility Smile](#10-volatility-smile)
11. [Volatility Skew](#11-volatility-skew)
12. [Term Structure of Volatility](#12-term-structure-of-volatility)
13. [IV Rank](#13-iv-rank)
14. [IV Percentile](#14-iv-percentile)
15. [Factors Affecting IV](#15-factors-affecting-iv)
16. [IV Crush](#16-iv-crush)
17. [Event Volatility](#17-event-volatility)
18. [IV Expansion](#18-iv-expansion)
19. [IV Contraction](#19-iv-contraction)
20. [Relationship with Option Premium](#20-relationship-with-option-premium)
21. [Relationship with Greeks](#21-relationship-with-greeks)
22. [Relationship with India VIX](#22-relationship-with-india-vix)
23. [Relationship with Option Chain](#23-relationship-with-option-chain)
24. [Relationship with Open Interest](#24-relationship-with-open-interest)
25. [Relationship with PCR](#25-relationship-with-pcr)
26. [Relationship with Max Pain](#26-relationship-with-max-pain)
27. [Practical Applications](#27-practical-applications)
28. [Options Buying Using IV](#28-options-buying-using-iv)
29. [Options Selling Using IV](#29-options-selling-using-iv)
30. [Volatility Trading](#30-volatility-trading)
31. [Institutional Perspective](#31-institutional-perspective)
32. [Risk Management](#32-risk-management)
33. [Common Misconceptions](#33-common-misconceptions)
34. [Advantages](#34-advantages)
35. [Limitations](#35-limitations)
36. [Stable Concepts](#36-stable-concepts)
37. [Dynamic Information](#37-dynamic-information)
38. [Official Resources](#38-official-resources)
39. [Cross References](#39-cross-references)
40. [AI Retrieval Keywords](#40-ai-retrieval-keywords)
41. [Knowledge Graph Relationships](#41-knowledge-graph-relationships)
42. [Metadata](#42-metadata)
43. [Version History](#43-version-history)
44. [Disclaimer](#44-disclaimer)
45. [Appendix A — IV Quick Reference](#45-appendix-a--iv-quick-reference)
46. [Appendix B — Official Resource Links](#46-appendix-b--official-resource-links)

---

## 1. Overview

| Field | Value |
|-------|-------|
| **Full Name** | Implied Volatility |
| **Common Abbreviation** | IV |
| **Type** | Market Derived Forward-Looking Volatility Estimate |
| **Category** | Options Pricing Input / Volatility Metric |
| **Calculation Basis** | Inversion of Option Pricing Model (Black-Scholes) |
| **Primary Market** | NSE India — Futures & Options Segment |
| **Data Source** | NSE Option Chain ([https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain)) |
| **Calculation Frequency** | Real-time (intraday), End-of-day (EOD) |
| **Expressed As** | Annualised Percentage (e.g., 15% = IV of 15) |
| **Interpretation Horizon** | Short-term to Medium-term (days to months) |

**Implied Volatility (IV)** is the market's forecast of a likely movement in the price of an underlying asset, derived from the current market price of an option. It represents the volatility parameter that, when input into an option pricing model (such as Black-Scholes), yields the observed market price of the option.

Unlike historical volatility, which measures past price movements, IV is **forward-looking** — it reflects the collective expectation of market participants regarding future price volatility over the remaining life of the option contract.

IV is one of the most critical concepts in options trading. It directly determines option premiums, influences strategy selection, and serves as a key input for risk management and pricing decisions. IV is not constant — it varies by strike price, expiry date, and market conditions, forming a multi-dimensional structure known as the **volatility surface**.

### Key Characteristics (Stable Concepts)

- **Forward-looking**: IV reflects expected future volatility, not past price movements.
- **Derived from option prices**: IV is extracted from observed market prices using an option pricing model.
- **Expressed as annualised percentage**: IV is standardised to an annualised figure (e.g., 20% IV implies ~20% annualised expected movement).
- **Varies by strike**: Different strike prices have different IVs, creating the volatility smile/skew.
- **Varies by expiry**: Different expiration dates have different IVs, creating the term structure.
- **Mean-reverting**: IV tends to revert toward its long-term average over time.
- **Pro-cyclical with fear**: IV typically rises during market declines and falls during rallies.
- **Not directly observable**: IV must be calculated using an option pricing model; it is not a traded price.
- **Regime-dependent**: IV behaves differently in low-volatility, normal-volatility, and high-volatility regimes.

### Importance in Trading

| Aspect | Significance |
|--------|-------------|
| **Option Pricing** | IV is the primary determinant of option premium beyond intrinsic value |
| **Strategy Selection** | High IV favours selling; low IV favours buying |
| **Volatility Regime** | Identifies whether options are cheap or expensive relative to history |
| **Risk Assessment** | Higher IV implies higher expected price movement and risk |
| **Market Sentiment** | Rising IV indicates fear/uncertainty; falling IV indicates complacency |
| **Hedging Cost** | IV determines the cost of portfolio protection (put options) |
| **Relative Value** | Comparing IV across strikes and expiries reveals mispricings |

---

## 2. Definition of Implied Volatility

### 2.1 Formal Definition

**Implied Volatility (IV)** is the volatility parameter that, when substituted into an option pricing model (typically Black-Scholes for European options), makes the model price equal to the observed market price of the option.

```
Market Price = Model Price (S, K, T, r, σ_implied)

Where:
  S = Underlying price
  K = Strike price
  T = Time to expiry
  r = Risk-free rate
  σ_implied = Implied Volatility (the unknown solved for)
```

### 2.2 Conceptual Understanding

IV represents the market's consensus estimate of future price volatility. It is the "price of uncertainty" — the premium that option buyers are willing to pay and option sellers demand for bearing the risk of future price movements.

| Concept | Analogy |
|---------|---------|
| **IV as a price** | Just as the price of a stock reflects supply and demand, IV reflects the supply and demand for option contracts |
| **IV as a forecast** | IV is the market's best guess of future volatility, aggregated from all participants |
| **IV as a risk premium** | IV includes a risk premium above expected future volatility to compensate sellers |

### 2.3 Key Properties

| Property | Description |
|----------|-------------|
| **Non-negative** | IV cannot be negative (volatility is always positive) |
| **Expressed as annualised %** | Standardised to a one-year horizon for comparability |
| **Strike-dependent** | Different strikes have different IVs (smile/skew) |
| **Expiry-dependent** | Different expiries have different IVs (term structure) |
| **Dynamic** | IV changes continuously as market conditions and sentiment evolve |
| **Mean-reverting** | IV tends to revert to its historical average over time |
| **Not constant** | IV varies across time, strikes, and expiries |

---

## 3. Historical Background

### 3.1 Timeline of Key Milestones

| Year | Milestone |
|------|-----------|
| **1900** | Louis Bachelier publishes "Théorie de la Spéculation" — first mathematical model for pricing options using Brownian motion |
| **1960s** | Paul Samuelson and others refine option pricing theory |
| **1973** | Fischer Black and Myron Scholes publish the Black-Scholes option pricing model; Robert Merton publishes related work |
| **1973** | Chicago Board Options Exchange (CBOE) launches — first organised options exchange |
| **1976** | Black-Scholes model becomes the industry standard; IV emerges as a key concept |
| **1987** | Market crash reveals the "volatility smile" — IV is not constant across strikes |
| **1990s** | Volatility surface concept develops; IV becomes a standalone trading instrument |
| **1993** | CBOE introduces the VIX (Volatility Index) — a benchmark for implied volatility |
| **2000** | NSE introduces index options; IV becomes relevant for Indian markets |
| **2008** | Global financial crisis demonstrates extreme IV behaviour; IV spikes to record levels |
| **2014** | India VIX re-launched with CBOE methodology; IV analysis becomes mainstream in India |
| **2017** | Weekly options introduced on NSE; IV analysis adapts to shorter expiry cycles |
| **2020** | COVID-19 crash causes IV to spike to extreme levels across all strikes |
| **2024–2026** | IV is a standard data point on NSE option chain; used by all market participants |

### 3.2 Significance of the Black-Scholes Revolution

- The Black-Scholes model provided a theoretical framework for option pricing, making IV a meaningful concept.
- Before Black-Scholes, option prices were determined by supply and demand without a standardised volatility reference.
- The model's assumption of constant volatility was quickly disproven by market data, leading to the discovery of the volatility smile and skew.
- IV has evolved from a theoretical byproduct of a pricing model to a standalone market indicator and trading instrument.

---

## 4. Option Pricing Relationship

### 4.1 IV as the Primary Pricing Input

Option premiums are determined by six primary inputs. IV is the only input that is not directly observable:

| Input | Symbol | Source | Nature |
|-------|--------|--------|--------|
| **Underlying Price** | S | Market | Observable |
| **Strike Price** | K | Contract | Fixed |
| **Time to Expiry** | T | Calendar | Observable |
| **Risk-Free Rate** | r | RBI / T-bills | Observable |
| **Dividend Yield** | q | Corporate actions | Observable |
| **Implied Volatility** | σ | Option price | **Derived** |

### 4.2 How IV Affects Option Premium

| IV Level | Call Premium | Put Premium | Interpretation |
|----------|-------------|-------------|----------------|
| **Low IV** | Low | Low | Options are cheap; low expected volatility |
| **Normal IV** | Moderate | Moderate | Fairly priced; normal expected volatility |
| **High IV** | High | High | Options are expensive; high expected volatility |
| **Extreme IV** | Very High | Very High | Options are very expensive; crisis-level expectations |

### 4.3 IV and Moneyness

| Moneyness | Typical IV Behaviour | Explanation |
|-----------|---------------------|-------------|
| **Deep ITM** | Higher IV | Low liquidity; early exercise premium (American options) |
| **ITM** | Moderate IV | Moderate liquidity |
| **ATM** | Lowest IV (typically) | Highest liquidity; most efficient pricing |
| **OTM** | Higher IV | Demand for tail risk protection (puts) or speculation (calls) |
| **Deep OTM** | Highest IV | Very low liquidity; high demand for tail risk hedging |

### 4.4 IV and Time to Expiry

| Time to Expiry | Typical IV Behaviour | Explanation |
|----------------|---------------------|-------------|
| **0–7 days** | Erratic | Low OI; expiry distortions; gamma effects dominate |
| **1–4 weeks** | Stable | Normal trading; term structure is most relevant |
| **1–3 months** | Moderate | Forward-looking; event risk priced in |
| **3–12 months** | Lower | Longer-term uncertainty is lower on a per-day basis |
| **> 12 months** | Lowest | Very long-term; limited liquidity |

---

## 5. Black-Scholes Relationship

### 5.1 Conceptual Overview

The Black-Scholes model provides a closed-form solution for pricing European-style options. The model takes five observable inputs and one unobservable input (volatility) to produce a theoretical option price.

```
Call Price = S × N(d₁) − K × e^(−rT) × N(d₂)

Put Price = K × e^(−rT) × N(−d₂) − S × N(−d₁)

Where:
  d₁ = [ln(S/K) + (r + σ²/2) × T] / (σ × √T)
  d₂ = d₁ − σ × √T
  N(·) = Cumulative standard normal distribution
  σ = Implied Volatility
```

### 5.2 The Inversion Problem

IV is obtained by **inverting** the Black-Scholes formula:

```
Given: Market Price (observed)
Solve for: σ such that Model Price(σ) = Market Price

This requires numerical methods (Newton-Raphson, bisection) because
the Black-Scholes formula cannot be algebraically inverted for σ.
```

### 5.3 Key Assumptions of Black-Scholes

| Assumption | Reality | Impact on IV |
|------------|---------|--------------|
| **Constant volatility** | Volatility changes over time | IV varies by strike and expiry (smile/skew) |
| **Constant interest rates** | Rates change | Minor impact for short-dated options |
| **Continuous trading** | Markets have gaps | IV may be overstated for gap risk |
| **No transaction costs** | Costs exist | IV may include a liquidity premium |
| **European exercise** | NSE index options are European | Model is appropriate for index options |
| **Lognormal distribution** | Returns have fat tails | IV is higher for OTM options (tail risk) |

### 5.4 Why Black-Scholes is Still Used

Despite its assumptions, the Black-Scholes model remains the industry standard because:

- It provides a **common language** for quoting option prices (in IV terms).
- The model is **computationally efficient** and well-understood.
- IV derived from Black-Scholes is a **standardised metric** that allows comparison across strikes and expiries.
- More sophisticated models (stochastic volatility, jump diffusion) are used by institutions but Black-Scholes IV remains the market convention.

---

## 6. Mathematical Foundation

### 6.1 Volatility Annualisation

Volatility is standardised to an annualised percentage to allow comparison across different time periods.

```
Annualised Volatility = Daily Volatility × √252

Where:
  252 = Typical number of trading days in a year
  √252 ≈ 15.87
```

### 6.2 Square Root of Time Rule

Volatility scales with the square root of time, not linearly.

```
σ_T = σ_annual × √(T / 365)

Where:
  σ_T = Volatility over T days
  σ_annual = Annualised volatility
  T = Number of days

Example:
  Annual IV = 20%
  30-day IV = 20% × √(30/365) = 20% × 0.287 = 5.73%
  7-day IV  = 20% × √(7/365)  = 20% × 0.138 = 2.77%
```

### 6.3 Expected Move Formula

The expected move of the underlying over a given time period can be estimated from IV:

```
Expected Move (1 SD) = Underlying Price × IV × √(T / 365)

Where:
  T = Days to expiry
  IV = Annualised implied volatility

Example:
  Nifty 50 = 24,500
  IV = 15%
  T = 30 days
  Expected Move = 24,500 × 0.15 × √(30/365)
                = 24,500 × 0.15 × 0.287
                = 24,500 × 0.043
                = ~1,054 points
```

### 6.4 One Standard Deviation Range

```
68% Confidence Range = Current Price ± (Price × IV × √(T/365))
95% Confidence Range = Current Price ± (2 × Price × IV × √(T/365))
99% Confidence Range = Current Price ± (3 × Price × IV × √(T/365))

Example (Nifty 50 @ 24,500, IV = 15%, T = 30 days):
  68% Range: 24,500 ± 1,054 = 23,446 to 25,554
  95% Range: 24,500 ± 2,108 = 22,392 to 26,608
  99% Range: 24,500 ± 3,162 = 21,338 to 27,662
```

### 6.5 The 68-95-99 Rule (Empirical Rule)

| Standard Deviations | Probability | Interpretation |
|--------------------|-------------|----------------|
| **±1 σ** | 68% | Approximately 2 in 3 chance price stays within this range |
| **±2 σ** | 95% | Approximately 19 in 20 chance price stays within this range |
| **±3 σ** | 99% | Approximately 99 in 100 chance price stays within this range |

### 6.6 Converting Between Time Periods

```
Daily IV = Annual IV / √252
Weekly IV = Annual IV / √52
Monthly IV = Annual IV / √12

Example (Annual IV = 20%):
  Daily IV   = 20% / 15.87 = 1.26%
  Weekly IV  = 20% / 7.21  = 2.77%
  Monthly IV = 20% / 3.46  = 5.78%
```

### 6.7 IV Rank Formula

```
IV Rank = (Current IV − IV_Low) / (IV_High − IV_Low) × 100

Where:
  Current IV = Current implied volatility
  IV_Low = Lowest IV over the lookback period (typically 1 year)
  IV_High = Highest IV over the lookback period (typically 1 year)

Example:
  Current IV = 18%
  52-week High IV = 35%
  52-week Low IV = 12%
  IV Rank = (18 − 12) / (35 − 12) × 100 = 6/23 × 100 = 26.1
```

### 6.8 IV Percentile Formula

```
IV Percentile = (Number of days IV < Current IV) / (Total days) × 100

Where:
  Number of days IV < Current IV = Count of trading days where IV was lower
  Total days = Total trading days in the lookback period

Example:
  Current IV = 18%
  Over the past 252 trading days, IV was below 18% on 180 days
  IV Percentile = 180/252 × 100 = 71.4
```

### 6.9 Volatility Cone

The volatility cone is a graphical representation of historical volatility across different time horizons, used to assess whether current IV is high or low relative to history.

```
Volatility Cone Structure:

Time Horizon    Low HV    Median HV    High HV    Current IV
-------------   -------   ----------   --------   ----------
10-day          8%        14%          32%        16%
30-day          10%       16%          28%        17%
60-day          12%       17%          25%        18%
90-day          13%       18%          23%        18%
180-day         14%       18%          21%        17%

Interpretation:
  - Current IV is near median for all time horizons
  - IV is not unusually high or low relative to history
  - No strong volatility regime signal
```

### 6.10 Converting IV to Daily Expected Range

Traders frequently convert annualised IV into a daily expected range to set profit targets, stop-losses, and position size.

```
Daily Expected Range (68% confidence) = Underlying Price × (IV / √252)

Example:
  Nifty 50 = 24,500
  IV = 20%
  Daily Expected Range = 24,500 × (0.20 / 15.87)
                       = 24,500 × 0.0126
                       = ~309 points

Interpretation:
  - There is a 68% probability that Nifty 50 will stay within ±309 points
  - There is a 95% probability that Nifty 50 will stay within ±618 points
```

### 6.11 Converting IV to Weekly Expected Range

```
Weekly Expected Range (68% confidence) = Underlying Price × (IV / √52)

Example:
  Nifty 50 = 24,500
  IV = 20%
  Weekly Expected Range = 24,500 × (0.20 / 7.21)
                        = 24,500 × 0.0277
                        = ~679 points
```

### 6.12 IV and Probability of Touching a Strike

The probability that the underlying will touch a specific strike price before expiry can be estimated using IV:

```
Probability of Touch ≈ 2 × N(|ln(K/S)| / (IV × √T))

Where:
  K = Strike price
  S = Current underlying price
  T = Time to expiry (in years)
  N = Cumulative normal distribution

Simplified approximation:
  Probability of Touch ≈ 2 × Probability of Expiring Beyond Strike
```

### 6.13 IV and Probability of Expiring ITM

The probability that an option will expire in-the-money can be estimated from IV:

```
Probability of Expiring ITM (Call) ≈ N(ln(S/K) / (IV × √T))
Probability of Expiring ITM (Put)  ≈ N(ln(K/S) / (IV × √T))

Where:
  N = Cumulative normal distribution
  S = Current underlying price
  K = Strike price
  T = Time to expiry (in years)

Example:
  Nifty 50 = 24,500
  Strike = 25,000 (OTM Call)
  IV = 20%
  T = 30 days = 30/365 = 0.082 years

  d = ln(24500/25000) / (0.20 × √0.082)
  d = ln(0.98) / (0.20 × 0.286)
  d = −0.0202 / 0.0572
  d = −0.353

  Probability ≈ N(−0.353) ≈ 36%

Interpretation: There is approximately a 36% probability that
Nifty 50 will be above 25,000 at expiry.
```

### 6.14 IV and Fair Value Estimation

IV can be used to estimate the fair value of an option and compare it to the market price:

```
If Market IV > Model IV: Option is overpriced → Favour selling
If Market IV < Model IV: Option is underpriced → Favour buying
If Market IV = Model IV: Option is fairly priced → Neutral

Note: "Model IV" refers to the trader's estimate of what IV should be,
based on historical volatility, expected events, and market conditions.
```

### 6.15 IV and Break-Even Calculation

The break-even point for an option position at expiry can be calculated using IV:

```
Long Call Break-Even = Strike + Premium
Long Put Break-Even  = Strike − Premium

Where Premium is a function of IV.

Example:
  Nifty 50 ATM Call (Strike 24,500)
  IV = 20%
  T = 30 days
  Premium ≈ 450 points (from option pricing model)

  Break-Even = 24,500 + 450 = 24,950

  For the option to be profitable at expiry:
  Nifty 50 must be above 24,950
  This requires a move of 450 points (1.84%)
```

### 6.16 IV and Expected Move vs. Actual Move

Comparing the expected move (from IV) to the actual move (realised) is a key post-trade analysis:

```
Expected Move (from IV) = Price × IV × √(T/365)
Actual Move = |Settlement Price − Entry Price|

If Actual Move > Expected Move: Volatility was higher than priced
If Actual Move < Expected Move: Volatility was lower than priced
If Actual Move ≈ Expected Move: IV was an accurate forecast

This comparison helps traders assess whether IV was fairly priced
and refine their volatility estimation process.
```

---

## 7. Volatility Concepts

### 7.1 Types of Volatility

| Type | Description | Source | Use Case |
|------|-------------|--------|----------|
| **Historical Volatility (HV)** | Actual price volatility observed in the past | Price data | Baseline for comparison |
| **Implied Volatility (IV)** | Expected future volatility derived from option prices | Option prices | Pricing, strategy selection |
| **Realised Volatility (RV)** | Actual volatility that occurs over a period | Price data | Post-trade analysis |
| **Future Volatility** | Actual volatility that will occur (unknown) | N/A | Cannot be known in advance |
| **Forward Volatility** | Implied volatility for a future period | Option prices | Calendar spread analysis |

### 7.2 Volatility Regimes

| Regime | IV Range (Nifty 50) | Characteristics | Strategy Bias |
|--------|---------------------|-----------------|---------------|
| **Low Volatility** | IV < 14% | Complacency; steady trend; low option premiums | Favour buying options |
| **Normal Volatility** | IV 14–22% | Typical market conditions; fair premiums | Neutral — both strategies viable |
| **Elevated Volatility** | IV 22–30% | Uncertainty; fear priced in; high premiums | Favour selling options |
| **High Volatility** | IV 30–40% | Crisis; extreme fear; very high premiums | Sell options (if peak confirmed) |
| **Extreme Volatility** | IV > 40% | Black swan; systemic stress | Hedge; reduce risk |

### 7.3 Volatility Clustering

Volatility tends to cluster — high-volatility periods are followed by high-volatility periods, and low-volatility periods by low-volatility periods. This is a well-documented empirical property of financial markets.

| Observation | Implication |
|-------------|-------------|
| **Volatility persists** | Current regime is likely to continue in the near term |
| **Regime changes are gradual** | IV typically does not jump from low to extreme instantly |
| **Mean reversion is slow** | IV can stay elevated or low for extended periods |

### 7.4 Volatility Mean Reversion

IV exhibits mean-reverting behaviour — it tends to return to its long-term average over time.

| Metric | Typical Value (Nifty 50) |
|--------|--------------------------|
| **Long-term mean IV** | ~18–20% |
| **Mean reversion half-life** | ~15–30 trading days |
| **Typical IV range** | 10–40% (normal conditions) |
| **Extreme IV range** | 8–80% (including crisis periods) |

---

## 8. Historical Volatility vs. Implied Volatility

### 8.1 Key Differences

| Aspect | Historical Volatility (HV) | Implied Volatility (IV) |
|--------|---------------------------|-------------------------|
| **Direction** | Backward-looking | Forward-looking |
| **Source** | Price data | Option prices |
| **Calculation** | Standard deviation of returns | Inversion of pricing model |
| **Interpretation** | What happened | What the market expects |
| **Predictive Power** | Limited (past ≠ future) | Contains market expectations |
| **Reaction to Events** | Lags (calculated after) | Leads (priced in before) |
| **Tradability** | Cannot be traded directly | Can be traded via options |

### 8.2 Relationship Between HV and IV

| Relationship | Interpretation | Trading Implication |
|--------------|----------------|---------------------|
| **IV > HV** | Options are expensive relative to recent volatility | Favour selling options (premium overpriced) |
| **IV < HV** | Options are cheap relative to recent volatility | Favour buying options (premium underpriced) |
| **IV = HV** | Options are fairly priced | Neutral — no clear advantage |
| **IV rising, HV stable** | Market expects increased volatility | Consider buying options or volatility strategies |
| **IV falling, HV stable** | Market expects decreased volatility | Consider selling options or volatility strategies |

### 8.3 Volatility Risk Premium (VRP)

The **Volatility Risk Premium** is the difference between IV and realised volatility. It represents the compensation that option sellers receive for bearing volatility risk.

```
VRP = IV − Realised Volatility

Typically: IV > Realised Volatility (positive VRP)
This means option sellers are generally compensated for the risk they bear.
```

| Market Condition | VRP | Implication |
|-----------------|-----|-------------|
| **Normal** | Positive (IV > RV) | Sellers are compensated; selling has positive expected value |
| **Crisis** | Very positive (IV >> RV) | Sellers are highly compensated but risk is extreme |
| **Complacent** | Low or negative (IV ≤ RV) | Buyers have advantage; options may be cheap |
| **Post-Event** | Negative (IV < RV) | IV may have collapsed but realised volatility remains high |

---

## 9. Implied Volatility Surface

### 9.1 Definition

The **IV Surface** is a three-dimensional representation of implied volatility across strike prices (moneyness) and expiration dates. It is the complete picture of how IV varies across the option chain.

### 9.2 Structure of the IV Surface

```
                    IV Surface
                        
                    ^
                    |                   ___
                    |                 /    \
                    |               /        \
     Implied        |             /            \
     Volatility     |           /                \
                    |         /                    \
                    |       /                        \
                    |     /                            \
                    |   /                                \
                    | /                                    \
                    |-----------------------------------------> Strike Price
                    
                    Different curves represent different expiries
                    (near-term front, far-term back)
```

### 9.3 IV Surface Dimensions

| Dimension | Axis | Description |
|-----------|------|-------------|
| **Strike (Moneyness)** | X-axis | How IV varies by strike price |
| **Time to Expiry** | Y-axis | How IV varies by expiration date |
| **IV Level** | Z-axis | The implied volatility value |

### 9.4 Interpreting the IV Surface

| Surface Feature | Interpretation |
|-----------------|----------------|
| **Flat surface** | IV is constant across strikes and expiries (rare) |
| **Smile shape** | IV is higher for OTM and ITM strikes, lowest for ATM |
| **Skew shape** | IV is higher on one side (typically puts) |
| **Steep term structure** | Large difference between near-term and far-term IV |
| **Flat term structure** | IV is similar across expiries |
| **Surface shift** | Overall IV level changes (parallel shift) |
| **Surface tilt** | Skew becomes more or less pronounced |

### 9.5 Practical Use of the IV Surface

| Application | Description |
|-------------|-------------|
| **Relative Value** | Identify strikes/expiries where IV is high or low relative to the surface |
| **Skew Trading** | Trade the difference in IV between OTM puts and OTM calls |
| **Calendar Spreads** | Trade the difference in IV between near-term and far-term expiries |
| **Volatility Arbitrage** | Exploit mispricings between IV and expected realised volatility |
| **Hedging** | Select optimal strikes for hedging based on IV levels |

---

## 10. Volatility Smile

### 10.1 Definition

The **Volatility Smile** is a pattern where implied volatility is higher for deep out-of-the-money (OTM) and deep in-the-money (ITM) options compared to at-the-money (ATM) options. When plotted on a graph, this creates a U-shaped curve resembling a smile.

### 10.2 Why the Smile Exists

| Reason | Explanation |
|--------|-------------|
| **Fat-tailed returns** | Financial asset returns have more extreme outcomes than predicted by a normal distribution |
| **Tail risk premium** | Market participants pay more for OTM options to hedge tail risks |
| **Liquidity effects** | OTM and ITM options have lower liquidity, leading to wider bid-ask spreads and higher IV |
| **Supply and demand** | Higher demand for OTM puts (hedging) and OTM calls (speculation) drives up IV |

### 10.3 Smile Before and After 1987

| Period | Smile Shape | Explanation |
|--------|-------------|-------------|
| **Pre-1987** | Nearly flat | Black-Scholes assumption of constant IV was considered reasonable |
| **Post-1987** | Pronounced smile | Market crash revealed fat tails; OTM puts became more expensive |
| **Modern markets** | Skewed smile | Smile is asymmetric — put side is steeper than call side |

### 10.4 Smile in Indian Markets

| Instrument | Smile Characteristics |
|------------|----------------------|
| **Nifty 50** | Pronounced put skew; moderate call skew |
| **Bank Nifty** | Steeper put skew than Nifty 50 |
| **Stock Options** | Variable — depends on stock-specific factors |

---

## 11. Volatility Skew

### 11.1 Definition

The **Volatility Skew** (also called the volatility smirk) refers to the asymmetry in implied volatility across strike prices. In most equity index markets, OTM puts have higher IV than OTM calls, creating a downward-sloping skew.

### 11.2 Types of Skew

| Skew Type | Shape | Market | Interpretation |
|-----------|-------|--------|----------------|
| **Put Skew (Downward)** | Higher IV for lower strikes | Equity indices (Nifty, Bank Nifty) | Fear of downside; hedging demand for puts |
| **Call Skew (Upward)** | Higher IV for higher strikes | Commodities, some currencies | Fear of upside; speculative demand for calls |
| **Symmetrical Smile** | Higher IV for both sides | Forex (some pairs) | Balanced fear of both directions |
| **Flat** | IV constant across strikes | Rare | No directional bias in volatility |

### 11.3 Measuring Skew

```
Skew = IV(OTM Put) − IV(OTM Call)

Where:
  OTM Put = Put option at a fixed delta (e.g., 25-delta put)
  OTM Call = Call option at a fixed delta (e.g., 25-delta call)

Example:
  25-delta Put IV = 22%
  25-delta Call IV = 16%
  Skew = 22% − 16% = 6% (positive = put skew)
```

### 11.4 Skew in Different Market Conditions

| Market Condition | Skew Behaviour | Implication |
|-----------------|----------------|-------------|
| **Normal** | Moderate put skew | Standard hedging demand |
| **Fearful** | Steep put skew | High demand for downside protection |
| **Complacent** | Flat skew | Low demand for hedging |
| **Crisis** | Extreme put skew | Panic buying of OTM puts |
| **Rally** | Skew may flatten or invert | Call demand increases; put demand decreases |

### 11.5 Skew Trading Strategies

| Strategy | Skew Condition | Action |
|----------|----------------|--------|
| **Skew Mean Reversion** | Skew is extremely steep | Sell OTM puts, buy OTM calls (expect skew to flatten) |
| **Skew Expansion** | Skew is flat, expecting fear | Buy OTM puts, sell OTM calls (expect skew to steepen) |
| **Risk Reversal** | Any skew level | Buy OTM calls, sell OTM puts (bullish) or vice versa (bearish) |
| **Put Spread** | Steep skew | Sell OTM put spread (high premium, defined risk) |

---

## 12. Term Structure of Volatility

### 12.1 Definition

The **Term Structure of Volatility** describes how implied volatility varies across different expiration dates for the same strike price (typically ATM).

### 12.2 Term Structure Shapes

| Shape | Description | Signal |
|-------|-------------|--------|
| **Contango (Upward Sloping)** | Near-term IV < Far-term IV | Normal — uncertainty increases with time |
| **Backwardation (Downward Sloping)** | Near-term IV > Far-term IV | Stress — near-term event or crisis expected |
| **Flat** | IV similar across expiries | Neutral — no near-term catalyst |
| **Humped** | Mid-term IV highest | Event expected in the medium term |

### 12.3 Term Structure Example

```
Nifty 50 ATM IV Term Structure (Illustrative):

Expiry          Days to Expiry    ATM IV     Shape
------------    --------------    -------    -----
Weekly 1        4                 22%        High (event premium)
Weekly 2        11                18%        Lower
Monthly         32                17%        Lower
Quarterly       95                16.5%      Lower
Far Month       180               16%        Lowest

Interpretation: Backwardation — near-term IV is elevated due to an expected event
```

### 12.4 Trading the Term Structure

| Strategy | Term Structure Condition | Action |
|----------|-------------------------|--------|
| **Calendar Spread** | Contango (near-term IV < far-term IV) | Sell far-term, buy near-term (if expecting IV to normalise) |
| **Calendar Spread** | Backwardation (near-term IV > far-term IV) | Sell near-term, buy far-term (if expecting IV to normalise) |
| **Diagonal Spread** | Any shape | Combine different strikes and expiries |
| **Volatility Roll** | Contango | Roll short volatility positions forward to capture premium decay |

---

## 13. IV Rank

### 13.1 Definition

**IV Rank** measures where the current IV stands relative to its high and low over a specified lookback period (typically 52 weeks or 1 year). It is expressed as a percentage from 0 to 100.

### 13.2 Formula

```
IV Rank = (Current IV − IV_Low) / (IV_High − IV_Low) × 100

Where:
  Current IV = Current implied volatility
  IV_Low = Lowest IV over the lookback period
  IV_High = Highest IV over the lookback period
```

### 13.3 Interpretation

| IV Rank Range | Interpretation | Strategy Implication |
|---------------|----------------|---------------------|
| **0–20** | IV is near its low; options are cheap | Favour buying options (low premium) |
| **20–50** | IV is below the midpoint; moderately cheap | Slight bias toward buying |
| **50–80** | IV is above the midpoint; moderately expensive | Slight bias toward selling |
| **80–100** | IV is near its high; options are expensive | Favour selling options (high premium) |

### 13.4 IV Rank Example

```
Nifty 50 ATM IV Data (52-week lookback):

  52-week High IV: 32%
  52-week Low IV:  12%
  Current IV:      18%

  IV Rank = (18 − 12) / (32 − 12) × 100
          = 6 / 20 × 100
          = 30

Interpretation: IV Rank of 30 means current IV is at the 30th percentile
of its 52-week range. Options are relatively cheap.
```

### 13.5 Limitations of IV Rank

| Limitation | Description |
|------------|-------------|
| **Lookback period dependency** | Different lookback periods produce different ranks |
| **Regime changes** | Past extremes may not be relevant if market structure has changed |
| **Single-strike focus** | IV Rank is typically calculated for ATM IV; skew may differ |
| **No direction information** | IV Rank does not indicate whether IV will rise or fall |

---

## 14. IV Percentile

### 14.1 Definition

**IV Percentile** measures the percentage of trading days over a specified lookback period where IV was lower than the current level. Unlike IV Rank (which uses only the high and low), IV Percentile uses the entire distribution of IV values.

### 14.2 Formula

```
IV Percentile = (Number of days IV < Current IV) / (Total days) × 100
```

### 14.3 IV Rank vs. IV Percentile

| Aspect | IV Rank | IV Percentile |
|--------|---------|---------------|
| **Calculation** | Uses only high and low | Uses entire distribution |
| **Sensitivity** | Sensitive to extremes | More stable |
| **Outlier Impact** | One extreme high/low can distort | Less affected by outliers |
| **Interpretation** | Where IV is in its range | Where IV is in its distribution |
| **Common Use** | Quick assessment | More accurate assessment |

### 14.4 Comparison Example

```
Scenario: IV has been at 15% for 6 months, then spiked to 30% for 1 day,
then returned to 15%.

IV Rank (52-week):
  High = 30%, Low = 12%, Current = 15%
  IV Rank = (15 − 12) / (30 − 12) × 100 = 16.7

IV Percentile (52-week):
  IV was below 15% on 120 out of 252 days
  IV Percentile = 120/252 × 100 = 47.6

Interpretation:
  - IV Rank (16.7) suggests options are very cheap (near the low)
  - IV Percentile (47.6) suggests options are near the median
  - IV Percentile is more accurate because the 30% spike was brief
```

---

## 15. Factors Affecting IV

### 15.1 Market Factors

| Factor | Effect on IV | Mechanism |
|--------|-------------|-----------|
| **Market Direction** | IV rises in declines; falls in rallies | Fear increases demand for puts |
| **Market Volatility** | Higher realised volatility → higher IV | Recent volatility influences expectations |
| **Trading Volume** | Higher volume → more stable IV | Liquidity reduces IV premiums |
| **Open Interest** | Higher OI → more stable IV | Deep markets have less IV distortion |
| **Time of Day** | IV higher at open and close | Uncertainty at market boundaries |
| **Day of Week** | Monday higher; Friday lower | Weekend risk premium |

### 15.2 Event Factors

| Factor | Effect on IV | Mechanism |
|--------|-------------|-----------|
| **RBI Monetary Policy** | IV rises 2–3 days before; collapses after | Event uncertainty priced in |
| **Government Budget** | IV rises before (Feb); collapses after | Major policy event |
| **US Federal Reserve** | IV rises before; collapses after | Global market impact |
| **Earnings (Stocks)** | IV rises before; collapses after (IV crush) | Company-specific uncertainty |
| **Expiry Day** | IV may spike intraday | Gamma effects; position squaring |
| **Global Events** | IV spikes sharply | Uncertainty; risk-off sentiment |

### 15.3 Structural Factors

| Factor | Effect on IV | Mechanism |
|--------|-------------|-----------|
| **Strike Price** | OTM strikes have higher IV | Skew/smile effect |
| **Time to Expiry** | Near-term IV more volatile | Less time for mean reversion |
| **Underlying Liquidity** | More liquid → lower IV | Lower risk premium |
| **Market Regime** | High vol regime → higher IV | Persistence of volatility |
| **Holidays** | IV may rise before long weekends | Gap risk premium |

### 15.4 Supply and Demand Factors

| Factor | Effect on IV | Mechanism |
|--------|-------------|-----------|
| **Institutional Hedging** | Increases put IV | Large put buying drives up IV |
| **Retail Speculation** | Increases OTM call IV | Call buying drives up IV |
| **Market Maker Positioning** | Can distort IV | Hedging activity affects IV |
| **Option Supply** | More sellers → lower IV | Increased supply reduces premium |

---

## 16. IV Crush

### 16.1 Definition

**IV Crush** refers to the rapid decline in implied volatility immediately following a known event (earnings, RBI policy, budget, etc.). The uncertainty that was priced into options before the event disappears once the event outcome is known, causing option premiums to collapse.

### 16.2 Mechanics of IV Crush

```
Before Event:
  - High uncertainty → High IV → Expensive options
  - Option prices include a significant "event premium"

Event Occurs:
  - Uncertainty resolved → IV drops sharply
  - Option prices fall even if the underlying moves in the expected direction

After Event:
  - IV returns to normal levels
  - Options that were expensive become cheap
```

### 16.3 IV Crush Example

```
Scenario: Nifty 50 before RBI policy announcement

Before RBI Policy:
  Nifty 50 = 24,500
  ATM IV = 25% (elevated due to event uncertainty)
  ATM Call Premium = 150 points

After RBI Policy:
  Nifty 50 = 24,500 (no change)
  ATM IV = 16% (IV crush — uncertainty resolved)
  ATM Call Premium = 95 points

Result: Option premium fell by 55 points (37%) even though
the underlying price did not change. This is the IV crush.
```

### 16.4 Strategies for IV Crush

| Strategy | Description | Risk |
|----------|-------------|------|
| **Sell Before Event** | Sell options before the event to capture IV crush | Underlying may move against the position |
| **Buy After Event** | Buy options after IV crush (cheap) | IV may not expand as expected |
| **Straddle/Strangle Sell** | Sell both sides before event | Large directional move causes losses |
| **Calendar Spread** | Sell near-term, buy far-term | Near-term IV crush benefits the position |

### 16.5 IV Crush Magnitude

| Event Type | Typical IV Crush | Duration |
|------------|------------------|----------|
| **Earnings (Stock)** | 40–60% drop in IV | Immediate (next trading session) |
| **RBI Policy** | 30–50% drop in IV | 1–2 days |
| **Government Budget** | 30–50% drop in IV | 1–3 days |
| **US Fed Decision** | 20–40% drop in IV | 1 day |
| **Weekly Expiry** | 10–20% drop in IV | Expiry day |

---

## 17. Event Volatility

### 17.1 Definition

**Event Volatility** refers to the increase in implied volatility leading up to a known event, as market participants price in the uncertainty of the event outcome.

### 17.2 Event Volatility Lifecycle

```
Phase 1: Anticipation (T-10 to T-3)
  - IV begins to rise as event approaches
  - Gradual increase as uncertainty builds

Phase 2: Peak (T-2 to T-1)
  - IV reaches maximum before the event
  - Highest uncertainty; most expensive options

Phase 3: Event (T)
  - Event occurs; uncertainty resolved
  - IV begins to collapse

Phase 4: Crush (T+1)
  - IV returns to normal levels
  - Options become cheap again
```

### 17.3 Event Volatility by Event Type

| Event Type | IV Rise Before | IV Crush After | Net Effect |
|------------|----------------|----------------|------------|
| **Earnings** | 20–40% rise | 40–60% drop | Significant net drop |
| **RBI Policy** | 15–30% rise | 30–50% drop | Significant net drop |
| **Budget** | 20–40% rise | 30–50% drop | Significant net drop |
| **Expiry** | 5–15% rise | 10–20% drop | Moderate net drop |
| **Global Event** | 30–60% rise | 20–40% drop | Variable |

### 17.4 Trading Event Volatility

| Approach | Description |
|----------|-------------|
| **Pre-Event: Buy Options** | Buy options before the event if expecting IV to rise further |
| **Pre-Event: Sell Options** | Sell options before the event if IV is already elevated (capture crush) |
| **Post-Event: Buy Options** | Buy options after IV crush (cheap) if expecting continued movement |
| **Post-Event: Sell Options** | Sell options after IV crush (low premium, not recommended) |

---

## 18. IV Expansion

### 18.1 Definition

**IV Expansion** refers to an increase in implied volatility, typically driven by increased uncertainty, fear, or anticipated market-moving events.

### 18.2 Causes of IV Expansion

| Cause | Description | Typical Magnitude |
|-------|-------------|-------------------|
| **Market Decline** | Sharp fall in the underlying increases fear | 20–80% increase |
| **Event Anticipation** | Uncertainty before known events | 15–40% increase |
| **Geopolitical Event** | Unexpected global events | 30–100% increase |
| **Volatility Regime Shift** | Transition from low to high vol regime | 50–200% increase |
| **Liquidity Crisis** | Market stress reduces liquidity | 50–150% increase |

### 18.3 Characteristics of IV Expansion

| Characteristic | Description |
|----------------|-------------|
| **Speed** | IV can expand very rapidly (minutes to hours) |
| **Magnitude** | Expansion can be 2–5x normal IV levels |
| **Skew Effect** | Put IV expands more than call IV (skew steepens) |
| **Term Structure** | Near-term IV expands more than far-term (backwardation) |
| **Persistence** | IV can stay elevated for days to weeks |

### 18.4 Trading IV Expansion

| Strategy | Description | Risk |
|----------|-------------|------|
| **Buy Options** | Buy options before expected IV expansion | IV may not expand; time decay |
| **Buy Straddle/Strangle** | Buy both sides to capture IV expansion | High cost; needs large move |
| **Buy Calendar Spread** | Buy far-term, sell near-term | Near-term IV expands more |
| **Buy VIX (if available)** | Direct volatility exposure | Not available in India (as of 2026) |

---

## 19. IV Contraction

### 19.1 Definition

**IV Contraction** refers to a decrease in implied volatility, typically driven by reduced uncertainty, market calm, or the resolution of anticipated events.

### 19.2 Causes of IV Contraction

| Cause | Description | Typical Magnitude |
|-------|-------------|-------------------|
| **Event Resolution** | Known event passes; uncertainty resolved | 30–60% decrease |
| **Market Rally** | Rising market reduces fear | 10–30% decrease |
| **Volatility Regime Shift** | Transition from high to low vol regime | 30–70% decrease |
| **Increased Liquidity** | More market participants reduce premium | 5–15% decrease |
| **Time Decay** | IV naturally declines as expiry approaches | 5–20% decrease |

### 19.3 Characteristics of IV Contraction

| Characteristic | Description |
|----------------|-------------|
| **Speed** | Can be rapid (event-driven) or gradual (mean reversion) |
| **Magnitude** | Contraction can be 50–80% from peak IV levels |
| **Skew Effect** | Put IV contracts more than call IV (skew flattens) |
| **Term Structure** | Near-term IV contracts more than far-term |
| **Persistence** | IV can stay low for extended periods |

### 19.4 Trading IV Contraction

| Strategy | Description | Risk |
|----------|-------------|------|
| **Sell Options** | Sell options when IV is high and expected to contract | Underlying may move against position |
| **Sell Straddle/Strangle** | Sell both sides to capture IV contraction | Unlimited risk (if unhedged) |
| **Sell Calendar Spread** | Sell far-term, buy near-term | Near-term IV contracts more |
| **Iron Condor** | Sell OTM call and put spreads | Defined risk; benefits from IV contraction |

---

## 20. Relationship with Option Premium

### 20.1 IV as a Premium Component

Option premium consists of two components:

```
Option Premium = Intrinsic Value + Time Value

Time Value = f(IV, Time to Expiry, Interest Rates, Dividends)

Higher IV → Higher Time Value → Higher Option Premium
Lower IV  → Lower Time Value  → Lower Option Premium
```

### 20.2 IV and Premium by Moneyness

| Moneyness | IV Sensitivity | Premium Composition |
|-----------|---------------|---------------------|
| **Deep ITM** | Low | Mostly intrinsic value; IV has small impact |
| **ITM** | Moderate | Mix of intrinsic and time value |
| **ATM** | Highest | Mostly time value; most sensitive to IV |
| **OTM** | High | All time value; very sensitive to IV |
| **Deep OTM** | Very High | All time value; extremely sensitive to IV (but low absolute premium) |

### 20.3 IV and Premium Decay

| IV Level | Theta Decay Rate | Premium Erosion |
|----------|------------------|-----------------|
| **Low IV** | Slow | Options lose value slowly |
| **Normal IV** | Moderate | Normal time decay |
| **High IV** | Fast | Options lose value quickly (if IV does not expand further) |
| **Extreme IV** | Very Fast | Options lose value very quickly (IV crush potential) |

### 20.4 IV and Option Pricing Table

| IV Level | ATM Call Premium (Nifty 50 @ 24,500, 30 DTE) | Interpretation |
|----------|----------------------------------------------|----------------|
| **10%** | ~225 points | Very cheap; low expected volatility |
| **15%** | ~340 points | Fairly priced; normal conditions |
| **20%** | ~450 points | Moderately expensive |
| **25%** | ~565 points | Expensive; elevated uncertainty |
| **30%** | ~675 points | Very expensive; high fear |
| **40%** | ~900 points | Extremely expensive; crisis-level |

---

## 21. Relationship with Greeks

### 21.1 Vega (IV Sensitivity)

| Greek | Symbol | Definition | Relationship with IV |
|-------|--------|------------|---------------------|
| **Vega** | ν | Sensitivity of option price to a 1% change in IV | Direct — higher IV increases option price |

**Vega Characteristics:**

| Characteristic | Description |
|----------------|-------------|
| **Highest for ATM options** | ATM options have the highest vega |
| **Increases with time to expiry** | Longer-dated options have higher vega |
| **Decreases near expiry** | Short-dated options have low vega |
| **Positive for long options** | Long options benefit from IV increase |
| **Negative for short options** | Short options benefit from IV decrease |

### 21.2 Delta and IV

| Relationship | Description |
|--------------|-------------|
| **IV affects delta** | Higher IV flattens the delta curve (more uncertainty about ITM/OTM status) |
| **ATM delta** | ATM call delta approaches 0.50 as IV → 0; deviates from 0.50 as IV increases |
| **OTM delta** | OTM options have higher absolute delta when IV is high (more likely to become ITM) |
| **ITM delta** | ITM options have lower delta when IV is high (more likely to become OTM) |

### 21.3 Gamma and IV

| Relationship | Description |
|--------------|-------------|
| **IV affects gamma** | Higher IV reduces gamma (wider distribution of possible prices) |
| **ATM gamma** | ATM gamma is highest when IV is low; decreases as IV increases |
| **Gamma peak** | The gamma peak flattens and widens as IV increases |
| **Near expiry** | Gamma is very high near expiry; IV has less impact |

### 21.4 Theta and IV

| Relationship | Description |
|--------------|-------------|
| **IV affects theta** | Higher IV increases theta (options lose value faster) |
| **ATM theta** | ATM theta is highest when IV is high |
| **Theta decay** | High IV options decay faster in absolute terms |
| **Theta/vega relationship** | High theta (short options) is compensated by high vega risk |

### 21.5 Rho and IV

| Relationship | Description |
|--------------|-------------|
| **Rho and IV** | Minimal interaction for short-dated options |
| **Long-dated options** | Rho becomes more significant for > 1-year options |

---

## 22. Relationship with India VIX

### 22.1 Overview

| Aspect | IV (Single Strike) | India VIX | Relationship |
|--------|-------------------|-----------|--------------|
| **Scope** | Single strike and expiry | Composite of all OTM strikes across two expiries | VIX is a weighted average of IV |
| **Calculation** | Black-Scholes inversion | CBOE VIX methodology | Different methodologies |
| **Output** | IV for a specific option | 30-day expected volatility of Nifty 50 | VIX ≈ ATM IV (typically) |
| **Use** | Option pricing, strategy selection | Market fear gauge, regime identification | Complementary |

### 22.2 VIX and ATM IV

```
VIX ≈ ATM IV of Nifty 50 options (approximately)

More precisely:
  VIX = Weighted average of OTM option IVs across near and next term expiries
  ATM IV = IV of the at-the-money strike for a specific expiry

In normal markets:
  VIX and ATM IV are closely correlated
  VIX is typically slightly higher than ATM IV (due to put skew)
```

### 22.3 IV and VIX Divergence

| Divergence | IV (ATM) | VIX | Interpretation |
|------------|----------|-----|----------------|
| **IV > VIX** | Higher than VIX | Lower | Skew is flat; OTM options not expensive relative to ATM |
| **IV < VIX** | Lower than VIX | Higher | Skew is steep; OTM options are expensive relative to ATM |
| **IV rising, VIX stable** | Rising | Stable | Skew flattening; OTM premium declining |
| **IV stable, VIX rising** | Stable | Rising | Skew steepening; OTM premium increasing |

### 22.4 Practical Application

| Scenario | IV (ATM) | VIX | Action |
|----------|----------|-----|--------|
| **Low IV, Low VIX** | Low | Low | Options are cheap; favour buying |
| **High IV, High VIX** | High | High | Options are expensive; favour selling |
| **IV low, VIX high** | Low | High | Skew is steep; OTM puts expensive, ATM options cheap |
| **IV high, VIX low** | High | Low | Skew is flat; OTM options cheap, ATM options expensive |

---

## 23. Relationship with Option Chain

### 23.1 IV in the Option Chain

The NSE option chain displays IV for each strike price, allowing traders to see the full IV surface.

```
Standard Option Chain with IV Columns:

Strike    Call IV    Call LTP    Call OI    Put IV     Put LTP    Put OI
------    -------    --------    -------    -------    --------    -------
24,200    16.5%      325.00      8,00,000   18.2%      22.50       1,20,000
24,300    16.2%      228.00      6,50,000   18.5%      38.00       2,50,000
24,400    15.8%      142.00      5,00,000   18.8%      65.00       4,00,000
24,500    15.5%       78.00      3,50,000   19.2%     105.00       6,00,000
24,600    15.2%       35.00      2,00,000   19.5%     158.00       5,50,000
24,700    14.8%       12.00      1,00,000   19.8%     225.00       3,00,000
```

### 23.2 Analysing IV from the Option Chain

| Analysis | Description |
|----------|-------------|
| **ATM IV Level** | IV of the strike closest to the current underlying price |
| **Put Skew** | Difference between OTM put IV and ATM IV |
| **Call Skew** | Difference between OTM call IV and ATM IV |
| **IV Smile** | Shape of IV across all strikes |
| **IV by Expiry** | Compare IV across different expiry tabs |

### 23.3 IV and Option Chain Data Quality

| Factor | Impact on IV Data |
|--------|-------------------|
| **Bid-Ask Spread** | Wide spreads produce unreliable IV (mid-quote may not be executable) |
| **Liquidity** | Illiquid strikes have stale or unreliable IV |
| **Last Trade Price** | IV based on LTP may be stale; mid-quote IV is more reliable |
| **Expiry Day** | IV may be erratic on expiry day due to low OI and gamma effects |

---

## 24. Relationship with Open Interest

### 24.1 Overview

| Aspect | IV | Open Interest | Combined Insight |
|--------|-----|---------------|------------------|
| **What it measures** | Expected volatility | Outstanding contracts | IV shows expected move; OI shows participation |
| **Source** | Option prices | Exchange data | Different dimensions of option market |
| **Change Analysis** | IV change = sentiment shift | OI change = position flow | IV + OI change = conviction |

### 24.2 IV and OI Change Matrix

| IV Change | OI Change | Interpretation |
|-----------|-----------|----------------|
| **IV ↑** | **OI ↑** | New positions opening; volatility increasing; strong sentiment |
| **IV ↑** | **OI ↓** | Positions closing; volatility increasing; panic/unwinding |
| **IV ↓** | **OI ↑** | New positions opening; volatility decreasing; confidence building |
| **IV ↓** | **OI ↓** | Positions closing; volatility decreasing; complacency |

### 24.3 IV and OI Concentration

| OI Concentration | IV Implication |
|------------------|----------------|
| **High OI at a strike with high IV** | Significant interest; potential support/resistance |
| **High OI at a strike with low IV** | Large positions but no volatility premium |
| **Low OI at a strike with high IV** | Illiquid; IV may be unreliable |
| **OI building at OTM puts with rising IV** | Hedging demand increasing; bearish signal |

---

## 25. Relationship with PCR

### 25.1 Overview

| Aspect | IV | PCR | Combined Insight |
|--------|-----|-----|------------------|
| **What it measures** | Expected volatility magnitude | Sentiment direction | IV shows how much; PCR shows which direction |
| **Directional bias** | No (magnitude only) | Yes (put vs. call preference) | PCR provides direction; IV provides magnitude |
| **Extreme signals** | High IV = fear; Low IV = complacency | High PCR = bearish; Low PCR = bullish | Combined extremes are powerful signals |

### 25.2 IV and PCR Correlation Matrix

| IV | PCR | Combined Interpretation | Signal Strength |
|----|-----|------------------------|-----------------|
| **High** | **High** | Extreme fear — puts expensive and in demand | **Strong bottom signal** |
| **High** | **Low** | Uncertainty but bullish bias — unusual | Caution — conflicting |
| **Low** | **High** | Bearish sentiment but no fear — hedging without panic | Moderate bearish |
| **Low** | **Low** | Complacency — calls cheap and in demand | **Strong top signal** |

### 25.3 Practical Application

| Scenario | IV | PCR | Action |
|----------|-----|-----|--------|
| **Market Bottom** | High IV | High PCR | Contrarian buy; sell put spreads |
| **Market Top** | Low IV | Low PCR | Contrarian sell; buy put protection |
| **Trending Down** | High IV | High PCR | Maintain shorts; buy puts |
| **Trending Up** | Low IV | Low PCR | Maintain longs; buy calls |

---

## 26. Relationship with Max Pain

### 26.1 Overview

| Aspect | IV | Max Pain | Combined Insight |
|--------|-----|----------|------------------|
| **What it measures** | Expected volatility | Expected pinning level | IV shows confidence; Max Pain shows level |
| **Time Horizon** | Option-specific | Expiry-specific | Both are short to medium-term |
| **Market Condition** | All conditions | Range-bound ideal | Low IV strengthens Max Pain reliability |

### 26.2 IV and Max Pain Interaction

| Scenario | IV | Max Pain | Interpretation |
|----------|-----|----------|----------------|
| **Low IV + Clear Max Pain** | Low | Clear | High probability of pinning; range-bound market |
| **High IV + Clear Max Pain** | High | Clear | Uncertainty may override pinning; Max Pain less reliable |
| **Rising IV + Price away from Max Pain** | Rising | Shifting | Strong trend; Max Pain likely to be violated |
| **Falling IV + Price approaching Max Pain** | Falling | Stable | Pinning likely; volatility contracting |

### 26.3 IV at Max Pain Strike

| IV at Max Pain Strike | Interpretation |
|-----------------------|----------------|
| **Low IV** | Options at Max Pain are cheap; low expected movement away from Max Pain |
| **High IV** | Options at Max Pain are expensive; high expected movement; Max Pain may not hold |
| **IV higher below Max Pain** | Put skew; downside protection is expensive; fear of breaking below |
| **IV higher above Max Pain** | Call skew; upside speculation is expensive; expectation of breaking above |

---

## 27. Practical Applications

### 27.1 Strategy Selection Based on IV

| IV Condition | Preferred Strategies | Avoid |
|--------------|---------------------|-------|
| **Low IV (< 14%)** | Long options, debit spreads, long straddles/strangles | Short options (low premium, high risk) |
| **Normal IV (14–22%)** | Neutral strategies, credit spreads, iron condors | Extreme directional strategies |
| **High IV (22–30%)** | Short options, credit spreads, iron condors, put selling | Long options (expensive) |
| **Extreme IV (> 30%)** | Short volatility (if peak confirmed), hedging | Adding new long option positions |

### 27.2 IV for Directional Trading

| Directional View | IV Condition | Strategy |
|-----------------|--------------|----------|
| **Bullish** | Low IV | Buy call (cheap premium) |
| **Bullish** | High IV | Sell put spread (collect high premium) |
| **Bearish** | Low IV | Buy put (cheap premium) |
| **Bearish** | High IV | Sell call spread (collect high premium) |

### 27.3 IV for Non-Directional Trading

| Strategy | IV Condition | Rationale |
|----------|--------------|-----------|
| **Long Straddle** | Low IV | Options are cheap; expect volatility expansion |
| **Long Strangle** | Low IV | Cheaper than straddle; expect volatility expansion |
| **Short Straddle** | High IV | Options are expensive; expect volatility contraction |
| **Short Strangle** | High IV | Lower risk than straddle; expect volatility contraction |
| **Iron Condor** | High IV | High premium; defined risk; expect range-bound movement |
| **Iron Butterfly** | High IV | High premium; defined risk; expect pinning at ATM |

### 27.4 IV for Calendar Spreads

| Term Structure | Strategy | Rationale |
|----------------|----------|-----------|
| **Contango** | Sell far-term, buy near-term | Far-term IV is higher; expect convergence |
| **Backwardation** | Sell near-term, buy far-term | Near-term IV is higher; expect convergence |
| **Flat** | Neutral — no clear advantage | Both legs have similar IV |

### 27.5 IV for Vertical Spreads

| Strategy | IV Condition | Rationale |
|----------|--------------|-----------|
| **Bull Call Spread** | Low IV | Cheap premium; defined risk bullish |
| **Bear Put Spread** | Low IV | Cheap premium; defined risk bearish |
| **Bull Put Spread** | High IV | High premium; defined risk bullish |
| **Bear Call Spread** | High IV | High premium; defined risk bearish |

---

## 28. Options Buying Using IV

### 28.1 When to Buy Options

| Condition | Rationale |
|-----------|-----------|
| **IV is low (IV Rank < 30)** | Options are cheap; less premium at risk |
| **IV is expected to rise** | Benefit from both directional move and IV expansion |
| **Event is anticipated** | IV may rise before the event; buy before the rise |
| **Volatility regime is shifting from low to normal** | Options are undervalued relative to expected volatility |

### 28.2 Best Strategies for Buying

| Strategy | IV Condition | Description |
|----------|--------------|-------------|
| **Buy ATM Call** | Low IV, Bullish | Direct bullish bet with cheap premium |
| **Buy ATM Put** | Low IV, Bearish | Direct bearish bet with cheap premium |
| **Buy OTM Call** | Low IV, Strongly Bullish | High leverage; cheap premium |
| **Buy OTM Put** | Low IV, Strongly Bearish | High leverage; cheap premium |
| **Buy Straddle** | Low IV, Expect Big Move | Profit from volatility expansion |
| **Buy Strangle** | Low IV, Expect Big Move | Cheaper than straddle; wider break-even |
| **Buy Call Spread** | Low IV, Moderately Bullish | Defined risk; lower cost |
| **Buy Put Spread** | Low IV, Moderately Bearish | Defined risk; lower cost |

### 28.3 Risks of Buying Options

| Risk | Description |
|------|-------------|
| **Time Decay (Theta)** | Options lose value every day; buyer fights against time |
| **IV Contraction** | Even if the underlying moves in the expected direction, IV contraction can reduce profits |
| **Wrong Direction** | Underlying moves opposite to expectation |
| **Not Enough Move** | Underlying moves but not enough to overcome premium paid |

### 28.4 Buying Options Checklist

```
□ IV Rank < 30 (options are cheap)
□ Expected catalyst or event
□ Sufficient time to expiry (at least 30 days recommended)
□ Defined risk (know maximum loss = premium paid)
□ Position size appropriate for portfolio
□ Exit plan defined (profit target and stop loss)
```

---

## 29. Options Selling Using IV

### 29.1 When to Sell Options

| Condition | Rationale |
|-----------|-----------|
| **IV is high (IV Rank > 70)** | Options are expensive; high premium to collect |
| **IV is expected to contract** | Benefit from IV crush and time decay |
| **Post-event** | IV is elevated but expected to normalise |
| **Volatility regime is shifting from high to normal** | Options are overvalued relative to expected volatility |

### 29.2 Best Strategies for Selling

| Strategy | IV Condition | Description |
|----------|--------------|-------------|
| **Sell OTM Call Spread** | High IV, Bearish/Neutral | Collect high premium; defined risk |
| **Sell OTM Put Spread** | High IV, Bullish/Neutral | Collect high premium; defined risk |
| **Sell Iron Condor** | High IV, Neutral | Collect high premium; defined risk |
| **Sell Iron Butterfly** | High IV, Neutral | Collect high premium; defined risk |
| **Sell Straddle** | High IV, Expect Low Volatility | High premium but unlimited risk |
| **Sell Strangle** | High IV, Expect Low Volatility | Lower premium than straddle but lower risk |

### 29.3 Risks of Selling Options

| Risk | Description |
|------|-------------|
| **Unlimited Risk (Naked)** | Short options have theoretically unlimited risk |
| **IV Expansion** | IV can expand further, causing losses on short options |
| **Gap Risk** | Overnight gaps can bypass stop-losses |
| **Assignment Risk** | Short options can be assigned at any time (American-style) |
| **Margin Expansion** | Rising IV increases margin requirements |

### 29.4 Selling Options Checklist

```
□ IV Rank > 70 (options are expensive)
□ Defined risk strategy (spreads preferred over naked)
□ Sufficient margin for worst-case scenario
□ Exit plan for IV expansion
□ Position size appropriate for portfolio
□ Understanding of assignment risk
```

---

## 30. Volatility Trading

### 30.1 Pure Volatility Strategies

| Strategy | Description | IV Condition |
|----------|-------------|--------------|
| **Long Volatility** | Buy options or straddles to profit from IV increase | Low IV |
| **Short Volatility** | Sell options or straddles to profit from IV decrease | High IV |
| **Volatility Arbitrage** | Trade the difference between IV and expected realised volatility | Mispricing |
| **Dispersion Trading** | Trade index IV vs. constituent stock IV | Skewed correlation |

### 30.2 Volatility Breakout Strategy

```
Concept: Buy options when IV is low and a breakout is expected.

Entry:
  - IV Rank < 20 (options are very cheap)
  - Price near a technical breakout level
  - Expected catalyst (earnings, event, etc.)

Execution:
  - Buy ATM straddle or strangle
  - Defined risk = premium paid

Exit:
  - Profit: IV expands + price moves beyond break-even
  - Stop loss: IV continues to contract or price stays range-bound
```

### 30.3 Volatility Mean Reversion Strategy

```
Concept: Sell options when IV is high and expected to revert to mean.

Entry:
  - IV Rank > 80 (options are very expensive)
  - No expected catalyst in the near term
  - IV has spiked due to fear/event

Execution:
  - Sell OTM put spread and OTM call spread (iron condor)
  - Defined risk; collect high premium

Exit:
  - Profit: IV contracts; options expire worthless
  - Stop loss: IV expands further; adjust or close
```

### 30.4 Earnings Volatility Trading

| Approach | Description |
|----------|-------------|
| **Pre-Earnings: Sell** | Sell options before earnings if IV is already elevated (capture IV crush) |
| **Pre-Earnings: Buy** | Buy options before earnings if expecting a large move (directional or straddle) |
| **Post-Earnings: Buy** | Buy options after IV crush if expecting continued movement (cheap premium) |
| **Post-Earnings: Sell** | Not recommended (low premium after crush) |

### 30.5 Expiry Week Volatility Trading

| Day | IV Behaviour | Strategy |
|-----|-------------|----------|
| **Monday (T-3)** | IV may be elevated from weekend | Sell options if IV is high |
| **Tuesday (T-2)** | Gamma increases; IV may rise | Sell options; collect theta |
| **Wednesday (T-1)** | Highest gamma; IV may spike | Sell options; manage gamma risk |
| **Thursday (Expiry)** | IV erratic; positions squared | Avoid new positions; close existing |

---

## 31. Institutional Perspective

### 31.1 How Institutions Use IV

| Application | Description |
|-------------|-------------|
| **Portfolio Hedging** | Institutions buy index puts to hedge equity portfolios; IV is the cost of hedging |
| **Volatility Selling** | Institutions systematically sell options to collect the volatility risk premium |
| **Structured Products** | IV is used to price structured products (capital-guaranteed notes, etc.) |
| **Risk Management** | IV is an input for Value-at-Risk (VaR) and stress testing models |
| **Algorithmic Trading** | IV-based signals are used in automated trading strategies |

### 31.2 Institutional vs. Retail IV Behaviour

| Aspect | Institutional | Retail |
|--------|---------------|--------|
| **Typical Activity** | Net sellers of options (collect premium) | Net buyers of options (pay premium) |
| **Time Horizon** | Longer-term (months) | Short-term (days to weeks) |
| **Strategy** | Systematic selling, hedging | Directional speculation |
| **IV Impact** | Reduce IV (supply of options) | Increase IV (demand for options) |
| **Advantage** | Access to lower transaction costs | Flexibility, smaller size |

### 31.3 The Volatility Risk Premium (Institutional View)

Institutions recognise that IV is typically higher than realised volatility. This creates a positive expected return for option sellers over time.

```
Expected Return (Short Volatility) ≈ IV − Realised Volatility

Historical Observation:
  - IV exceeds realised volatility by ~2–5% annually (Nifty 50)
  - This premium compensates sellers for tail risk
  - Systematic selling has positive expected value but negative skew (rare large losses)
```

---

## 32. Risk Management

### 32.1 IV-Based Position Sizing

| IV Condition | Position Size Adjustment | Rationale |
|--------------|-------------------------|-----------|
| **Low IV** | Normal or slightly larger | Options are cheap; less premium at risk |
| **Normal IV** | Normal | Standard conditions |
| **High IV** | Reduced | Options are expensive; higher risk of IV expansion |
| **Extreme IV** | Significantly reduced | Crisis conditions; unpredictable |

### 32.2 IV and Stop-Loss Placement

| Application | Description |
|-------------|-------------|
| **IV-Based Stop Distance** | Set stops at 1–2 expected daily moves based on IV |
| **IV Expansion Stop** | If IV expands beyond a threshold, reduce or exit positions |
| **IV Regime Stop** | If IV regime changes (e.g., low to high), reassess all positions |

### 32.3 IV and Portfolio Hedging

| Hedging Strategy | IV Consideration |
|------------------|------------------|
| **Protective Put** | Cost depends on IV level — hedge when IV is low |
| **Collar** | Buy put, sell call — cost-effective when IV is high |
| **Put Spread** | Defined risk hedge — use when IV is high (expensive puts) |
| **VIX-Based Hedge** | Not available in India (as of 2026) |

### 32.4 IV Risk Scenarios

| Scenario | Impact | Mitigation |
|----------|--------|------------|
| **IV Spike (Long Options)** | Positive — options increase in value | Take profits; don't get greedy |
| **IV Spike (Short Options)** | Negative — options increase in value (losses) | Use defined risk spreads; set stops |
| **IV Crush (Long Options)** | Negative — options lose value | Buy before events; sell before crush |
| **IV Crush (Short Options)** | Positive — options lose value (profits) | Take profits; don't hold too long |

---

## 33. Common Misconceptions

### 33.1 Myth: IV Predicts Direction

| Claim | Fact |
|-------|------|
| "High IV means the market will go down." | **False.** IV measures the magnitude of expected movement, not the direction. Markets can have high IV during rallies (e.g., short squeezes) as well as declines. |

### 33.2 Myth: IV is the Same as Historical Volatility

| Claim | Fact |
|-------|------|
| "IV is just a forecast of historical volatility." | **False.** IV includes a risk premium above expected future volatility. It reflects supply and demand for options, not just a statistical forecast. |

### 33.3 Myth: Low IV Always Means Buy Options

| Claim | Fact |
|-------|------|
| "When IV is low, you should always buy options." | **False.** Low IV means options are cheap, but if IV stays low or goes lower, long options will lose money due to time decay. Low IV is necessary but not sufficient for buying. |

### 33.4 Myth: High IV Always Means Sell Options

| Claim | Fact |
|-------|------|
| "When IV is high, you should always sell options." | **False.** High IV means options are expensive, but IV can go higher. Selling options during high IV carries significant risk of further IV expansion. |

### 33.5 Myth: IV is Constant Across Strikes

| Claim | Fact |
|-------|------|
| "IV is the same for all strike prices." | **False.** IV varies significantly across strikes (volatility smile/skew). OTM options typically have higher IV than ATM options. |

### 33.6 Myth: IV is Constant Across Expiries

| Claim | Fact |
|-------|------|
| "IV is the same for all expiration dates." | **False.** IV varies across expiries (term structure). Near-term IV can be higher or lower than far-term IV depending on market conditions. |

### 33.7 Myth: Black-Scholes IV is the "True" Volatility

| Claim | Fact |
|-------|------|
| "Black-Scholes IV is the correct measure of expected volatility." | **False.** Black-Scholes IV is model-dependent. Different models (stochastic volatility, jump diffusion) can produce different IV values from the same option price. |

### 33.8 Myth: IV Always Mean-Reverses Quickly

| Claim | Fact |
|-------|------|
| "IV always returns to its average quickly." | **False.** IV can stay elevated or low for extended periods (months to years) during persistent volatility regimes. |

---

## 34. Advantages

| Advantage | Description |
|-----------|-------------|
| **Forward-Looking** | IV reflects market expectations of future volatility, unlike historical measures |
| **Standardised Metric** | IV allows comparison across different strikes, expiries, and instruments |
| **Real-Time Availability** | IV is available in real-time on the NSE option chain |
| **Strategy Selection** | IV level directly informs whether to buy or sell options |
| **Risk Assessment** | Higher IV indicates higher expected risk and potential reward |
| **Relative Value** | Comparing IV across strikes and expiries reveals mispricings |
| **Market Sentiment** | IV levels and changes reflect market fear and complacency |
| **Hedging Decisions** | IV determines the cost of portfolio protection |
| **Volatility Regime Identification** | IV helps identify whether we are in low, normal, or high volatility |
| **Complementary to Other Indicators** | IV enhances analysis when combined with PCR, OI, and VIX |

---

## 35. Limitations

### 35.1 Methodological Limitations

| Limitation | Description |
|------------|-------------|
| **Model Dependency** | IV depends on the pricing model used; different models give different IVs |
| **Assumption Violations** | Black-Scholes assumptions (constant volatility, lognormal returns) are violated in practice |
| **Numerical Errors** | IV calculation requires numerical methods that can have convergence issues |
| **Bid-Ask Sensitivity** | IV based on mid-quotes may not be executable at those levels |

### 35.2 Interpretational Limitations

| Limitation | Description |
|------------|-------------|
| **Not a Directional Indicator** | IV measures magnitude, not direction |
| **Can Stay High/Low** | IV can remain elevated or low for extended periods |
| **Historical Comparison Issues** | Market structure changes over time; historical IV levels may not be comparable |
| **No Guarantee** | High IV does not guarantee large moves; low IV does not guarantee small moves |

### 35.3 Practical Limitations

| Limitation | Description |
|------------|-------------|
| **Illiquid Strikes** | IV for illiquid strikes may be unreliable |
| **Expiry Day Distortions** | IV can be erratic on expiry day |
| **Data Feed Latency** | Real-time IV may lag actual market activity |
| **Calculation Complexity** | IV is not directly observable; requires calculation or data feed |

---

## 36. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of IV understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **IV definition** | The volatility parameter that makes model price equal market price |
| 2 | **Forward-looking** | IV reflects expected future volatility, not past |
| 3 | **Derived from option prices** | IV is extracted from observed market prices |
| 4 | **Annualised percentage** | IV is standardised to an annualised figure |
| 5 | **Varies by strike** | Different strikes have different IVs (smile/skew) |
| 6 | **Varies by expiry** | Different expirations have different IVs (term structure) |
| 7 | **Mean-reverting** | IV tends to revert toward its long-term average |
| 8 | **Pro-cyclical with fear** | IV rises during declines; falls during rallies |
| 9 | **Not directly observable** | IV must be calculated using a pricing model |
| 10 | **Black-Scholes inversion** | IV is obtained by inverting the Black-Scholes formula |
| 11 | **Square root of time rule** | Volatility scales with √T, not T |
| 12 | **Expected move formula** | Expected move = Price × IV × √(T/365) |
| 13 | **68-95-99 rule** | One, two, and three standard deviation probabilities |
| 14 | **IV Rank** | Where IV stands relative to its 52-week high/low |
| 15 | **IV Percentile** | Percentage of days IV was lower than current |
| 16 | **Volatility Risk Premium** | IV typically exceeds realised volatility |
| 17 | **IV Crush** | Rapid IV decline after an event |
| 18 | **IV Surface** | 3D representation of IV across strikes and expiries |
| 19 | **Volatility Smile** | Higher IV for OTM and ITM options |
| 20 | **Volatility Skew** | Asymmetric IV across strikes (put skew) |
| 21 | **Term Structure** | IV variation across expiration dates |
| 22 | **Vega** | Sensitivity of option price to IV changes |
| 23 | **IV and option premium** | Higher IV = higher premium |
| 24 | **IV and theta** | Higher IV = faster time decay |
| 25 | **IV and gamma** | Higher IV = lower gamma |
| 26 | **IV and delta** | Higher IV flattens the delta curve |
| 27 | **Contango** | Near-term IV < far-term IV |
| 28 | **Backwardation** | Near-term IV > far-term IV |
| 29 | **Volatility clustering** | High vol follows high vol; low vol follows low vol |
| 30 | **Regime-dependent** | IV behaviour differs across volatility regimes |

---

## 37. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 37.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Current IV (Nifty 50 ATM)** | Real-time | NSE Option Chain |
| **Current IV (Bank Nifty ATM)** | Real-time | NSE Option Chain |
| **Current IV (Stocks)** | Real-time | NSE Option Chain |
| **IV by Strike** | Real-time | NSE Option Chain |
| **IV by Expiry** | Real-time | NSE Option Chain |
| **IV Surface** | Real-time | NSE Option Chain |
| **IV Rank** | Daily (EOD) | Calculated from historical IV data |
| **IV Percentile** | Daily (EOD) | Calculated from historical IV data |
| **Volatility Smile Shape** | Real-time | NSE Option Chain |
| **Volatility Skew Level** | Real-time | NSE Option Chain |
| **Term Structure** | Real-time | NSE Option Chain |
| **India VIX** | Real-time | NSE India VIX page |
| **Expected Move** | Real-time | Calculated from IV and price |
| **Event IV** | Before events | NSE Option Chain |
| **IV Percentile Rank** | Daily | Calculated from historical data |

### 37.2 Instructions for Verification

1. **Current IV (Nifty 50)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select Nifty 50. IV is displayed for each strike.
2. **Current IV (Bank Nifty)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select Bank Nifty.
3. **Current IV (Stocks)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select the desired stock.
4. **India VIX**: Visit [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix).
5. **Historical IV Data**: Available at [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data).
6. **IV Rank/Percentile**: Calculate from historical IV data or use third-party platforms that provide this metric.

### 37.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **IV Calculation Methodology** | NSE may change how IV is reported in the option chain |
| **Option Expiry Structure** | Changes to expiry cycles would affect term structure |
| **New Index Options** | Introduction of new index options would expand IV coverage |
| **Data Feed Changes** | NSE may update option chain data format or availability |
| **Regulatory Changes** | SEBI may mandate changes to options market structure affecting IV |
| **India VIX Methodology** | NSE may update India VIX calculation methodology |

---

## 38. Official Resources

### 38.1 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time option chain data (IV, OI, Volume, Greeks) |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | Live equity and derivative market data |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | Derivatives segment data and statistics |
| **NSE India VIX Page** | [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix) | Real-time India VIX data |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical data downloads |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | Official circulars |

### 38.2 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) | Index methodology documents |

### 38.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars, investor protection |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | All SEBI regulatory circulars |

### 38.4 Reference Resources

| Resource | URL | Content |
|----------|-----|---------|
| **CBOE VIX Methodology** | [https://www.cboe.com/tradable_products/vix/](https://www.cboe.com/tradable_products/vix/) | Original VIX methodology (reference) |
| **NSE Data Vendors** | [https://www.nseindia.com/market-data/data-vendors](https://www.nseindia.com/market-data/data-vendors) | Authorised data vendor list |

---

## 39. Cross References

### 39.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism, derivative products |
| **NIFTY.md** | `knowledge_base/indian_market/NIFTY.md` | Nifty 50 index, derivative products, IV for Nifty |
| **BANKNIFTY.md** | `knowledge_base/indian_market/BANKNIFTY.md` | Bank Nifty index, IV for Bank Nifty |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure, IV data, Greeks |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, OI-IV relationship |
| **PUT_CALL_RATIO.md** | `knowledge_base/indian_market/PUT_CALL_RATIO.md` | PCR analysis, PCR-IV relationship |
| **MAX_PAIN.md** | `knowledge_base/indian_market/MAX_PAIN.md` | Max Pain analysis, IV-Max Pain relationship |
| **INDIA_VIX.md** | `knowledge_base/indian_market/INDIA_VIX.md` | India VIX, volatility analysis, VIX-IV relationship |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 39.2 Future Documents (Planned)

| Document | Path | Relevance |
|----------|------|-----------|
| **OPTION_GREEKS.md** | `knowledge_base/indian_market/OPTION_GREEKS.md` | Greeks analysis, IV-Greeks relationship |
| **MARGIN.md** | `knowledge_base/indian_market/MARGIN.md` | Margin framework, IV impact on margin |
| **SETTLEMENT.md** | `knowledge_base/indian_market/SETTLEMENT.md` | Settlement process, expiry dynamics |

### 39.3 Book-Based Concepts (Options Theory)

For the theoretical foundations of volatility and IV analysis, refer to:

| Book | Applies To |
|------|------------|
| **Natenberg** (Option Volatility & Pricing) | Option pricing, IV theory, volatility surface, Greeks |
| **Sinclair OTP** (Option Trading) | Volatility dynamics, regime identification, IV trading |
| **Sinclair VT** (Volatility Trading) | Volatility surface, IV modelling, vega strategies |
| **Sinclair PO** (Positional Option Trading) | IV-based trade structuring, exit rules |
| **Macmillan** (Options as a Strategic Investment) | IV strategies, volatility trading, hedging |

### 39.4 Key Connections to Existing Concepts

| Existing Concept | IV Context |
|-----------------|------------|
| **India VIX (MKT-013)** | VIX is a composite measure of IV; VIX ≈ ATM IV |
| **Open Interest (MKT-010)** | OI change × IV change = flow analysis |
| **Put-Call Ratio (MKT-011)** | PCR provides direction; IV provides magnitude |
| **Max Pain (MKT-012)** | Low IV strengthens Max Pain reliability |
| **Option Chain (MKT-009)** | IV is a standard column in the option chain |
| **Implied Volatility (VOL-001)** | This document is the primary IV reference |
| **Volatility Skew (VOL-004)** | Skew is the difference in IV across strikes |
| **Option Pricing (CPT-001)** | IV is the key input for option pricing models |
| **Delta Hedging (STR-020)** | IV affects delta and hedging frequency |
| **Time Decay / Theta (GRK-004)** | IV determines the rate of theta decay |
| **Vega (GRK-003)** | Vega measures sensitivity to IV changes |
| **Gamma (GRK-002)** | IV affects gamma; higher IV = lower gamma |
| **Position Sizing (RSK-010)** | IV regime should influence position sizing |
| **Risk Management (RSK)** | IV used for stop placement, hedging, and risk assessment |

### 39.5 Key Connections to Automation

| Automation Context | Relevance |
|--------------------|-----------|
| **Real-Time IV Calculation** | Automated extraction of IV from live option chain data |
| **IV Alert System** | Automated alerts when IV reaches threshold levels |
| **IV-Based Strategy Execution** | Automated entry/exit based on IV signals |
| **IV Surface Construction** | Automated generation of IV surface from option chain data |
| **IV Rank/Percentile Calculation** | Automated calculation from historical IV database |
| **Volatility Regime Detection** | Automated identification of volatility regime shifts |

---

## 40. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Implied Volatility document.

### High Priority Keywords

```
implied volatility, iv, implied volatility nse, iv nifty, iv bank nifty,
iv option chain, iv calculation, iv formula, black scholes iv,
iv and option pricing, iv and option premium, iv and vega, iv and theta,
iv and gamma, iv and delta, iv surface, volatility surface,
volatility smile, volatility skew, put skew, call skew,
term structure, volatility term structure, contango, backwardation,
iv rank, iv percentile, iv rank formula, iv percentile formula,
expected move, expected move formula, one standard deviation range,
68 95 99 rule, square root of time, volatility annualization,
iv crush, event volatility, iv expansion, iv contraction,
volatility risk premium, vrp, historical volatility vs implied volatility,
high iv, low iv, expensive options, cheap options,
buying options iv, selling options iv, volatility trading,
iv and india vix, iv and open interest, iv and pcr, iv and max pain,
iv and option chain, iv and greeks
```

### Medium Priority Keywords

```
iv definition, iv explained, iv how to calculate, iv black scholes,
iv numerical methods, newton raphson iv, iv inversion,
iv by strike, iv by expiry, iv and moneyness, iv atm, iv otm, iv itm,
iv deep otm, iv deep itm, iv and time to expiry,
iv and market direction, iv and fear, iv and complacency,
iv and events, iv and earnings, iv and rbi policy, iv and budget,
iv and global events, iv and geopolitical risk,
iv and liquidity, iv and bid ask spread, iv and volume,
iv and open interest change, iv and oi building, iv and oi unwinding,
iv and pcr combined, iv and vix divergence, iv and max pain pinning,
iv and support resistance, iv and price action,
iv strategies, iv based strategies, iv for options buyers,
iv for options sellers, iv for calendar spreads, iv for vertical spreads,
iv for iron condor, iv for iron butterfly, iv for straddle, iv for strangle,
iv for covered call, iv for protective put,
iv risk management, iv position sizing, iv stop loss, iv hedging,
iv advantages, iv limitations, iv misconceptions, iv myths,
iv stable concepts, iv dynamic information, iv official sources,
nse option chain iv, nse iv data
```

### Low Priority (Contextual)

```
iv for beginners, iv tutorial, iv guide, iv explained simply,
iv and technical analysis, iv and price patterns,
iv and volatility cone, iv and volatility clustering,
iv and mean reversion, iv and volatility regimes,
iv and portfolio management, iv and asset allocation,
iv and value at risk, iv and stress testing,
iv data api, iv automated calculation, iv python, iv excel,
iv backtesting, iv strategy backtest, iv performance,
iv and stock selection, iv and sector analysis,
sebi iv, nse iv, nifty indices iv,
iv and futures, iv and physical settlement, iv and cash settlement,
iv and american options, iv and european options,
iv and dividend impact, iv and interest rate impact,
iv and stock split, iv and corporate action
```

### RAG Optimized Retrieval Phrases

```
"implied volatility calculation methodology"
"how to calculate implied volatility from option prices"
"implied volatility interpretation guide"
"implied volatility and option premium relationship"
"implied volatility surface explained"
"volatility smile and skew in indian markets"
"iv rank vs iv percentile comparison"
"expected move formula using implied volatility"
"iv crush after earnings and events"
"high iv vs low iv trading strategies"
"implied volatility and india vix relationship"
"implied volatility and open interest analysis"
"implied volatility and put call ratio combined"
"implied volatility and max pain relationship"
"implied volatility and option greeks relationship"
"volatility risk premium in nifty options"
"term structure of volatility trading strategies"
"implied volatility for options selling"
"implied volatility for options buying"
"implied volatility regime identification"
```

---

## 41. Knowledge Graph Relationships

| Source Node | Relationship | Target Node |
|-------------|--------------|-------------|
| Implied Volatility | is_a | Volatility Metric |
| Implied Volatility | derived_from | Option Price |
| Implied Volatility | calculated_using | Black-Scholes Model |
| Implied Volatility | has_property | Mean-Reverting |
| Implied Volatility | has_property | Forward-Looking |
| Implied Volatility | varies_by | Strike Price |
| Implied Volatility | varies_by | Expiry Date |
| Implied Volatility | forms | IV Surface |
| Implied Volatility | exhibits | Volatility Smile |
| Implied Volatility | exhibits | Volatility Skew |
| Implied Volatility | exhibits | Term Structure |
| Implied Volatility | measured_by | IV Rank |
| Implied Volatility | measured_by | IV Percentile |
| Implied Volatility | related_to | India VIX |
| Implied Volatility | related_to | Open Interest |
| Implied Volatility | related_to | Put-Call Ratio |
| Implied Volatility | related_to | Max Pain |
| Implied Volatility | related_to | Option Chain |
| Implied Volatility | related_to | Historical Volatility |
| Implied Volatility | related_to | Realised Volatility |
| Implied Volatility | affects | Option Premium |
| Implied Volatility | affects | Vega |
| Implied Volatility | affects | Theta |
| Implied Volatility | affects | Gamma |
| Implied Volatility | affects | Delta |
| Implied Volatility | used_for | Option Pricing |
| Implied Volatility | used_for | Strategy Selection |
| Implied Volatility | used_for | Risk Management |
| Implied Volatility | used_for | Volatility Trading |
| Implied Volatility | used_for | Portfolio Hedging |
| Implied Volatility | used_in | Options Buying |
| Implied Volatility | used_in | Options Selling |
| Implied Volatility | used_in | Calendar Spreads |
| Implied Volatility | used_in | Vertical Spreads |
| Implied Volatility | used_in | Iron Condor |
| Implied Volatility | used_in | Straddle |
| Implied Volatility | used_in | Strangle |
| IV Surface | composed_of | Volatility Smile |
| IV Surface | composed_of | Term Structure |
| Volatility Smile | caused_by | Fat-Tailed Returns |
| Volatility Skew | caused_by | Hedging Demand |
| IV Rank | calculated_from | Historical IV Range |
| IV Percentile | calculated_from | Historical IV Distribution |
| India VIX | approximates | ATM Implied Volatility |
| Nifty 50 | has_iv | Nifty 50 IV |
| Bank Nifty | has_iv | Bank Nifty IV |
| NSE Option Chain | provides | Implied Volatility Data |

---

## 42. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | IV-REF-v1.0 |
| **Title** | Implied Volatility (IV) — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Category** | Volatility Analysis / Options Pricing |
| **Domain** | Derivatives / Volatility / Options Trading |
| **Difficulty** | Intermediate to Advanced |
| **Prerequisites** | Understanding of options basics, option pricing, option chain |
| **Primary Source** | [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — Option Chain) |
| **Supporting Sources** | [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), Natenberg (Option Volatility & Pricing), Sinclair (Volatility Trading) |
| **Source Authority** | NSE Limited (primary data); SEBI (regulator); Natenberg, Sinclair (theoretical reference) |
| **Last Reviewed** | 2026-07-18 |
| **Review Cycle** | 6 months (or earlier when significant market structure or regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Volatility Analysis / Options Pricing / Trading Strategies |
| **Dependencies** | NSE.md, OPTION_CHAIN.md, OPEN_INTEREST.md, PUT_CALL_RATIO.md, MAX_PAIN.md, INDIA_VIX.md, NIFTY.md, BANKNIFTY.md |
| **Successor Documents** | OPTION_GREEKS.md, MARGIN.md, SETTLEMENT.md |
| **Repository Path** | `knowledge_base/indian_market/IMPLIED_VOLATILITY.md` |

---

## 43. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-18 | AI Trading KB | Initial creation. All sections populated from NSE, Nifty Indices, SEBI, Natenberg, and Sinclair official sources. |

---

## 44. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All IV data, option chain information, and market conditions are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current IV data, option chain information, and regulatory rules from the **official NSE website**, **Nifty Indices website**, and **SEBI circulars** before trading.
> 5. IV is an **analytical tool**, not a guaranteed predictive indicator. It should be used in conjunction with other analysis methods and never as a sole basis for trading decisions.
> 6. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.
> 7. Markets evolve. Dynamic information must always be verified from official NSE publications before making trading decisions.

---

## 45. Appendix A — IV Quick Reference

### IV Interpretation Guide

| IV Level (Nifty 50) | Interpretation | Strategy Bias |
|--------------------|----------------|---------------|
| < 14% | Low IV — options are cheap | Favour buying options |
| 14–22% | Normal IV — fairly priced | Neutral — both strategies viable |
| 22–30% | High IV — options are expensive | Favour selling options |
| 30–40% | Very High IV — crisis-level | Sell options (if peak confirmed) |
| > 40% | Extreme IV — black swan | Hedge; reduce risk |

### IV Rank Interpretation

| IV Rank | Interpretation | Strategy Bias |
|---------|----------------|---------------|
| 0–20 | IV near low; very cheap | Strong bias toward buying |
| 20–50 | IV below midpoint; cheap | Slight bias toward buying |
| 50–80 | IV above midpoint; expensive | Slight bias toward selling |
| 80–100 | IV near high; very expensive | Strong bias toward selling |

### Expected Move Reference (Nifty 50 @ 24,500)

| IV | 1-Day Expected Move | 7-Day Expected Move | 30-Day Expected Move |
|-----|---------------------|---------------------|----------------------|
| 12% | ~185 points | ~490 points | ~1,015 points |
| 15% | ~232 points | ~613 points | ~1,269 points |
| 20% | ~309 points | ~817 points | ~1,692 points |
| 25% | ~386 points | ~1,021 points | ~2,115 points |
| 30% | ~463 points | ~1,226 points | ~2,538 points |

### Key Facts at a Glance

| Parameter | Value |
|-----------|-------|
| **Full Name** | Implied Volatility |
| **Abbreviation** | IV |
| **Type** | Forward-Looking Volatility Estimate |
| **Primary Data Source** | NSE Option Chain |
| **Calculation** | Black-Scholes inversion (numerical methods) |
| **Expression** | Annualised percentage |
| **Varies By** | Strike, Expiry, Market Conditions |
| **Key Metrics** | IV Rank, IV Percentile, IV Surface |
| **Mean-Reversion** | Yes — tends to revert to long-term average |
| **Primary Use** | Option pricing, strategy selection, risk management |

---

## 46. Appendix B — Official Resource Links

| Resource | URL |
|----------|-----|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE India VIX Page** | [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix) |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) |
| **CBOE VIX Methodology** | [https://www.cboe.com/tradable_products/vix/](https://www.cboe.com/tradable_products/vix/) |

---

> _End of IMPLIED_VOLATILITY.md — Implied Volatility (IV) Reference Document_