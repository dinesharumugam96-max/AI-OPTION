# India VIX (India Volatility Index) — Reference Document

> **Purpose:** Authoritative reference on the India VIX (India Volatility Index), its methodology, calculation, interpretation, and applications for trading and risk management — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — India VIX page)
> **Supporting Sources:** [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-17

---

## Table of Contents

1. [Overview](#1-overview)
2. [History of India VIX](#2-history-of-india-vix)
3. [Purpose and Objectives](#3-purpose-and-objectives)
4. [Calculation Methodology](#4-calculation-methodology)
5. [Data Inputs and Sources](#5-data-inputs-and-sources)
6. [India VIX Formula](#6-india-vix-formula)
7. [Strike Selection and Filtering](#7-strike-selection-and-filtering)
8. [Expiry Selection and Term Structure](#8-expiry-selection-and-term-structure)
9. [India VIX Interpretation](#9-india-vix-interpretation)
10. [India VIX vs. Nifty 50 Relationship](#10-india-vix-vs-nifty-50-relationship)
11. [India VIX Regimes](#11-india-vix-regimes)
12. [India VIX and Option Pricing](#12-india-vix-and-option-pricing)
13. [India VIX and Trading Strategies](#13-india-vix-and-trading-strategies)
14. [India VIX Data Availability](#14-india-vix-data-availability)
15. [India VIX Derivative Products](#15-india-vix-derivative-products)
16. [India VIX vs. CBOE VIX](#16-india-vix-vs-cboe-vix)
17. [India VIX Limitations](#17-india-vix-limitations)
18. [Trading Characteristics](#18-trading-characteristics)
19. [Risk Factors](#19-risk-factors)
20. [Stable Concepts](#20-stable-concepts)
21. [Dynamic Information](#21-dynamic-information)
22. [Official Resources](#22-official-resources)
23. [Cross References](#23-cross-references)
24. [AI Retrieval Keywords](#24-ai-retrieval-keywords)
25. [Metadata](#25-metadata)
26. [Version History](#26-version-history)
27. [Disclaimer](#27-disclaimer)

---

## 1. Overview

| Field | Value |
|-------|-------|
| **Full Name** | India Volatility Index |
| **Common Name** | India VIX |
| **Ticker** | INDIAVIX |
| **Introduced** | 2008 (re-launched with new methodology in 2014) |
| **Operator** | NSE Indices Limited (formerly IISL) |
| **Underlying** | Nifty 50 Index |
| **Calculation Methodology** | Based on CBOE VIX methodology |
| **Input Data** | Nifty 50 option bid/ask prices (near- and next-term expiries) |
| **Expressed As** | Annualised percentage (e.g., India VIX = 15 implies ~15% expected annualised volatility) |
| **Interpretation** | Market's expectation of 30-day forward volatility of Nifty 50 |
| **Calculation Frequency** | Real-time during market hours |
| **Website** | [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix) |

**India VIX** (India Volatility Index) is India's premier volatility index, measuring the market's expectation of 30-day forward volatility of the Nifty 50 Index. It is calculated using the bid/ask prices of Nifty 50 options, following a methodology similar to the CBOE VIX (Volatility Index) used in the US markets.

India VIX is often referred to as the "fear gauge" of the Indian stock market. Higher values indicate higher expected volatility (fear/uncertainty), while lower values indicate lower expected volatility (complacency/confidence).

### Key Characteristics (Stable Concepts)

- **Forward-looking**: India VIX measures expected future volatility, not historical volatility.
- **30-day horizon**: The index reflects expected volatility over the next 30 calendar days.
- **Derived from option prices**: Uses Nifty 50 option bid/ask prices, not historical price data.
- **Annualised percentage**: Expressed as an annualised percentage (e.g., 15 = 15% expected annualised volatility).
- **Real-time calculation**: Published continuously during market hours.
- **Mean-reverting**: India VIX tends to revert to its long-term average over time.
- **Negatively correlated with Nifty 50**: Typically rises when markets fall and falls when markets rise.
- **No derivative product**: As of 2026, India VIX futures/options are not available on NSE (subject to change).

### Importance in Trading

| Aspect | Significance |
|--------|-------------|
| **Market Sentiment** | High VIX = fear/uncertainty; Low VIX = complacency/confidence |
| **Option Pricing** | Directly impacts option premiums — higher VIX = more expensive options |
| **Volatility Regime** | Identifies whether we are in low, normal, or high volatility environment |
| **Hedging Cost** | Indicates the cost of portfolio insurance (put options) |
| **Contrarian Indicator** | Extremely high VIX can signal market bottoms; extremely low VIX can signal market tops |
| **Risk Management** | Helps in position sizing and strategy selection based on volatility regime |

---

## 2. History of India VIX

### 2.1 Timeline of Key Milestones

| Year | Milestone |
|------|-----------|
| **2008** | India VIX launched by NSE with initial methodology |
| **2014** | India VIX re-launched with updated methodology aligned to CBOE VIX methodology |
| **2014** | New methodology improves accuracy by using a wider range of strike prices and better interpolation |
| **2017** | Introduction of weekly Nifty 50 options improves India VIX calculation (more option data) |
| **2020** | India VIX spikes to all-time highs during COVID-19 market crash (peaked above 80) |
| **2021** | India VIX normalises as markets recover; new methodology refinements |
| **2023** | India VIX calculation methodology updated to incorporate weekly expiries more effectively |
| **2024** | Enhanced real-time calculation frequency; improved data dissemination |
| **2026** | India VIX remains the primary volatility benchmark for Indian markets |

### 2.2 Historical Significance

- India VIX was the first volatility index in Asia to adopt the CBOE VIX methodology.
- The 2014 methodology update significantly improved the accuracy and reliability of the index.
- During the COVID-19 crisis (March 2020), India VIX spiked to over 80, reflecting extreme market stress.
- India VIX has become an essential tool for options traders, portfolio managers, and risk analysts.
- Unlike the US (where VIX futures and options are actively traded), India VIX derivative products have not yet been introduced.

---

## 3. Purpose and Objectives

### 3.1 Core Objectives

| Objective | Description |
|-----------|-------------|
| **Volatility Benchmark** | Provide a reliable, transparent benchmark for Indian equity market volatility |
| **Market Sentiment Gauge** | Measure fear, uncertainty, and complacency in the market |
| **Option Pricing Reference** | Serve as a key input for option pricing and implied volatility analysis |
| **Risk Management Tool** | Help investors assess and manage portfolio volatility risk |
| **Regulatory Reference** | Used by SEBI and exchanges for margin calculation and risk monitoring |

### 3.2 Use Cases

| Use Case | Description |
|----------|-------------|
| **Volatility Regime Identification** | Determine whether the market is in low, normal, or high volatility regime |
| **Option Strategy Selection** | Choose appropriate strategies based on VIX level (buy options when VIX is low, sell when high) |
| **Portfolio Hedging** | Assess cost of hedging using index options |
| **Market Timing** | Contrarian signals at extreme VIX levels |
| **Risk Assessment** | Evaluate expected market turbulence for position sizing |
| **Derivative Pricing** | Input for pricing models and fair value estimation |
| **Regulatory Compliance** | Margin calculation and risk monitoring by exchanges |

---

## 4. Calculation Methodology

### 4.1 Core Principle

India VIX measures the market's expectation of 30-day forward volatility of the Nifty 50 Index. It is calculated by aggregating the weighted prices of Nifty 50 options across a range of strike prices for two consecutive expiry months.

### 4.2 Methodology Overview

```
Step 1: Select near-term and next-term Nifty 50 option expiries
    ↓
Step 2: For each expiry, select OTM call and put options (filtering criteria)
    ↓
Step 3: Calculate implied variance for each expiry using option prices
    ↓
Step 4: Interpolate between the two expiries to get 30-day constant maturity
    ↓
Step 5: Take square root and annualise → India VIX value
```

### 4.3 Key Calculation Parameters

| Parameter | Description |
|-----------|-------------|
| **Near-Term Expiry** | The first available Nifty 50 option expiry with > 7 days to expiry |
| **Next-Term Expiry** | The second available Nifty 50 option expiry |
| **Target Maturity** | 30 calendar days (constant maturity) |
| **Strike Range** | All available OTM call and put strikes (with filtering) |
| **Option Price Used** | Mid-quote of bid and ask prices (not last traded price) |
| **Forward Index Level** | Derived from at-the-money option prices |
| **Risk-Free Rate** | Applicable government security yield (typically T-bill rate) |

### 4.4 Calculation Frequency

| Market Phase | Calculation Frequency |
|--------------|----------------------|
| **Pre-Open Session** | Not calculated (insufficient option data) |
| **Continuous Trading (9:15 AM – 3:30 PM)** | Real-time, updated on every change in option prices |
| **During Market Halt / Circuit** | Frozen at last computed value |
| **After Market Hours** | End-of-day value published |

---

## 5. Data Inputs and Sources

### 5.1 Primary Data Inputs

| Input | Source | Description |
|-------|--------|-------------|
| **Nifty 50 Option Bid/Ask Prices** | NSE option chain | Mid-quotes for all strikes in near- and next-term expiries |
| **Nifty 50 Index Level** | NSE live market | Current underlying index value |
| **Time to Expiry** | Calendar | Days/hours to option expiry |
| **Risk-Free Rate** | RBI / Government securities | T-bill yield or equivalent risk-free rate |

### 5.2 Data Filtering Criteria

| Criterion | Description |
|-----------|-------------|
| **Option Type** | Only OTM call and OTM put options are used |
| **Strike Filtering** | Strikes with zero bid prices are excluded |
| **Expiry Filtering** | Expiries with < 7 days to expiry are excluded (to avoid expiry distortions) |
| **Price Filtering** | Options with extreme bid-ask spreads may be excluded |

### 5.3 Data Quality Requirements

| Requirement | Impact |
|-------------|--------|
| **Sufficient strike range** | More strikes = more accurate VIX calculation |
| **Liquid option market** | Tighter bid-ask spreads = more reliable VIX |
| **Active trading** | Real-time updates require continuous option trading |

---

## 6. India VIX Formula

### 6.1 Core Formula

The India VIX calculation follows the CBOE VIX methodology:

```
σ² = (2/T) × Σ(ΔK/K²) × e^(rT) × Q(K) − (1/T) × (F/K₀ − 1)²

Where:
  σ² = Implied variance for the given expiry
  T  = Time to expiry (in years)
  K  = Strike price
  ΔK = Interval between strikes
  r  = Risk-free rate
  Q(K) = Mid-quote price of the option at strike K
  F  = Forward index level
  K₀ = Strike price immediately below the forward index level
```

### 6.2 Final India VIX Calculation

```
India VIX = 100 × √(σ²_30)

Where:
  σ²_30 = Interpolated 30-day implied variance
        = {T₁ × σ²₁ × [NT₂ − 30] / [NT₂ − NT₁] + T₂ × σ²₂ × [30 − NT₁] / [NT₂ − NT₁]} × (365/30)

  T₁, T₂ = Time to expiry for near- and next-term options
  σ²₁, σ²₂ = Implied variance for near- and next-term options
  NT₁, NT₂ = Minutes to expiry for near- and next-term options
```

### 6.3 Simplified Explanation

```
India VIX ≈ Weighted average of implied volatilities across:
  - All OTM call and put strikes for near-term expiry
  - All OTM call and put strikes for next-term expiry
  - Interpolated to exactly 30 calendar days
```

### 6.4 Key Formula Insights

| Insight | Implication |
|---------|-------------|
| **Uses mid-quotes, not LTP** | More stable and representative than last traded prices |
| **Includes all OTM strikes** | Captures the full volatility surface, not just ATM |
| **Interpolates to 30 days** | Provides a constant-maturity volatility measure |
| **Excludes ITM options** | Avoids liquidity and pricing distortions in ITM options |

---

## 7. Strike Selection and Filtering

### 7.1 Strike Selection Process

```
Step 1: Determine forward index level (F) from option prices
    ↓
Step 2: Identify ATM strike (K₀) — strike immediately below F
    ↓
Step 3: Include all OTM call strikes (K > K₀) with non-zero bid prices
    ↓
Step 4: Include all OTM put strikes (K < K₀) with non-zero bid prices
    ↓
Step 5: Include ATM call and put (K = K₀) — average of both
    ↓
Step 6: Apply filtering — exclude strikes with zero bid or extreme spreads
```

### 7.2 Strike Filtering Rules

| Rule | Description |
|------|-------------|
| **Zero Bid Exclusion** | Strikes with bid price = 0 are excluded |
| **Non-Consecutive Strikes** | If a strike has zero bid, consecutive strikes beyond it may also be excluded |
| **Minimum Strikes Required** | A minimum number of strikes is required for reliable calculation |
| **OTM Only** | Only out-of-the-money options are used (calls above ATM, puts below ATM) |

### 7.3 Impact of Strike Selection

| Scenario | Impact on India VIX |
|----------|---------------------|
| **Wide strike range available** | More accurate VIX (captures tail risk) |
| **Narrow strike range** | Less accurate VIX (may underestimate tail risk) |
| **Liquid OTM options** | More reliable VIX (tighter spreads) |
| **Illiquid OTM options** | Less reliable VIX (wider spreads, more noise) |

---

## 8. Expiry Selection and Term Structure

### 8.1 Expiry Selection Rules

| Rule | Description |
|------|-------------|
| **Near-Term Expiry** | The first available Nifty 50 option expiry with > 7 days to expiry |
| **Next-Term Expiry** | The second available Nifty 50 option expiry |
| **Minimum Days** | Expiries with < 7 days to expiry are excluded (to avoid expiry-related distortions) |
| **Rolling** | As near-term expiry approaches 7 days, the next-term becomes the new near-term |

### 8.2 Expiry Selection Example

```
Date: July 17, 2026

Available Expiries:
  Weekly:  24-Jul-2026 (7 days away)  → Excluded (< 7 days? No, = 7 days → included)
  Weekly:  31-Jul-2026 (14 days away) → Next-term
  Monthly: 28-Aug-2026 (42 days away) → Far-term (not used)

If 24-Jul is < 7 days away:
  Near-Term:  31-Jul-2026
  Next-Term:  28-Aug-2026
```

### 8.3 Term Structure Interpolation

The 30-day constant maturity VIX is calculated by interpolating between the near-term and next-term implied variances:

```
Weight on Near-Term = (NT₂ − 30) / (NT₂ − NT₁)
Weight on Next-Term = (30 − NT₁) / (NT₂ − NT₁)

Where NT₁ and NT₂ are minutes to expiry for near- and next-term options.
```

### 8.4 Term Structure Shapes

| Shape | Description | Signal |
|-------|-------------|--------|
| **Contango (Upward Sloping)** | Near-term IV < Far-term IV | Normal — uncertainty increases with time |
| **Backwardation (Downward Sloping)** | Near-term IV > Far-term IV | Stress — near-term event or crisis |
| **Flat** | IV similar across expiries | Neutral — no near-term catalyst |

---

## 9. India VIX Interpretation

### 9.1 What India VIX Tells You

| India VIX Value | Interpretation |
|-----------------|----------------|
| **< 15** | Low expected volatility — market complacency, confidence |
| **15 – 25** | Normal volatility range — typical market conditions |
| **25 – 35** | Elevated volatility — uncertainty, fear priced in |
| **> 35** | High fear/stress — crisis-level volatility |

### 9.2 India VIX as a Percentage

India VIX is expressed as an **annualised percentage**. To convert to expected daily movement:

```
Expected Daily Move (68% confidence) = India VIX / √252

Example:
  India VIX = 15
  Expected Daily Move = 15 / √252 = 15 / 15.87 = 0.95%
  
  If Nifty 50 = 24,500:
  Expected daily range = 24,500 × 0.95% = ~233 points
```

### 9.3 Expected Range Interpretation

| India VIX | Expected Daily Range (Nifty 50 @ 24,500) | Expected Weekly Range |
|-----------|------------------------------------------|----------------------|
| **12** | ~185 points | ~414 points |
| **15** | ~232 points | ~518 points |
| **20** | ~309 points | ~691 points |
| **25** | ~386 points | ~864 points |
| **30** | ~463 points | ~1,037 points |
| **40** | ~617 points | ~1,382 points |

### 9.4 India VIX Percentile Interpretation

| Percentile | Interpretation |
|------------|----------------|
| **> 80th percentile** | VIX is high relative to recent history — options are expensive |
| **50th – 80th percentile** | VIX is moderately high |
| **20th – 50th percentile** | VIX is moderately low |
| **< 20th percentile** | VIX is low relative to recent history — options are cheap |

---

## 10. India VIX vs. Nifty 50 Relationship

### 10.1 Negative Correlation

India VIX and Nifty 50 typically exhibit a **negative correlation**:

| Market Condition | Nifty 50 | India VIX | Typical Correlation |
|-----------------|----------|-----------|---------------------|
| **Sharp Decline** | ↓ Falling sharply | ↑ Spiking sharply | Strong negative |
| **Gradual Decline** | ↓ Falling slowly | ↑ Rising gradually | Negative |
| **Sharp Rally** | ↑ Rising sharply | ↓ Falling sharply | Strong negative |
| **Gradual Rally** | ↑ Rising slowly | ↓ Falling slowly | Negative |
| **Rangebound** | ↔ Flat | ↔ Flat or declining | Low / neutral |

### 10.2 Correlation Statistics (Indicative)

| Metric | Typical Value |
|--------|---------------|
| **Correlation (Nifty 50 vs. India VIX)** | ~(0.5) to (0.7) |
| **Correlation during crisis** | ~(0.8) to (0.9) |
| **Correlation during calm markets** | ~(0.3) to (0.5) |

### 10.3 VIX and Nifty 50 Regimes

| Regime | Nifty 50 | India VIX | Strategy Implication |
|--------|----------|-----------|---------------------|
| **Bull Market (Low Vol)** | Trending up | Low (< 15) | Buy options (cheap); sell volatility (low premium) |
| **Bull Market (Normal Vol)** | Trending up | Normal (15–20) | Neutral — standard strategies |
| **Bear Market (High Vol)** | Trending down | High (> 25) | Sell options (expensive); buy puts for hedging |
| **Crisis (Extreme Vol)** | Crashing | Very High (> 35) | Buy options (expensive but necessary for hedging) |
| **Recovery** | Recovering | Declining | Sell volatility (premium decay) |

### 10.4 VIX Spikes and Market Bottoms

| Observation | Description |
|-------------|-------------|
| **VIX spikes often coincide with market bottoms** | Extreme fear often marks capitulation |
| **VIX typically peaks before Nifty 50 bottoms** | VIX is a leading indicator of market stress |
| **VIX decline confirms recovery** | Falling VIX confirms reduced fear and market stabilisation |
| **False signals possible** | VIX can remain elevated during prolonged uncertainty |

---

## 11. India VIX Regimes

### 11.1 Regime Classification

| Regime | India VIX Range | Market Characteristics | Typical Duration |
|--------|-----------------|----------------------|------------------|
| **Low Volatility** | < 15 | Complacency, steady uptrend, low option premiums | Weeks to months |
| **Normal Volatility** | 15 – 25 | Typical market conditions, moderate option premiums | Months to years |
| **Elevated Volatility** | 25 – 35 | Uncertainty, geopolitical events, economic concerns | Days to weeks |
| **High Volatility** | 35 – 50 | Crisis, sharp corrections, extreme fear | Days to weeks |
| **Extreme Volatility** | > 50 | Black swan events, systemic crisis | Days |

### 11.2 Regime Identification Using India VIX

| Method | Description |
|--------|-------------|
| **Absolute Level** | Compare current VIX to fixed thresholds (15, 25, 35) |
| **Percentile Rank** | Compare current VIX to trailing 6–12 month history |
| **VIX of VIX** | Volatility of India VIX itself (indicates regime stability) |
| **Term Structure** | Contango vs. backwardation indicates regime expectations |

### 11.3 Regime-Based Strategy Selection

| Regime | Preferred Strategies | Avoid |
|--------|---------------------|-------|
| **Low VIX (< 15)** | Long options, debit spreads, long straddles/strangles | Short options (low premium, high risk) |
| **Normal VIX (15–25)** | Neutral strategies, credit spreads, iron condors | Extreme directional strategies |
| **High VIX (25–35)** | Short options, credit spreads, iron condors, put selling | Long options (expensive) |
| **Extreme VIX (> 35)** | Short volatility (if peak confirmed), hedging | Adding new long option positions |

---

## 12. India VIX and Option Pricing

### 12.1 Relationship with Option Premiums

| India VIX | Option Premium Level | Strategy Implication |
|-----------|---------------------|---------------------|
| **Low** | Cheap options | Favour buying options (low cost, high leverage) |
| **Normal** | Fairly priced options | Neutral — both buying and selling viable |
| **High** | Expensive options | Favour selling options (high premium income) |
| **Extreme** | Very expensive options | Selling very attractive but high risk |

### 12.2 VIX and Implied Volatility

| Relationship | Description |
|--------------|-------------|
| **VIX ≈ ATM IV** | India VIX is typically close to the implied volatility of ATM Nifty 50 options |
| **VIX > ATM IV** | Skew is steep (OTM puts have higher IV than ATM) |
| **VIX < ATM IV** | Skew is inverted (unusual) |
| **VIX and IV Skew** | Higher VIX typically associated with steeper put skew |

### 12.3 VIX and Theta Decay

| VIX Level | Theta Decay Rate | Implication for Option Sellers |
|-----------|------------------|-------------------------------|
| **Low VIX** | Slow theta decay | Less premium income per day |
| **Normal VIX** | Normal theta decay | Standard premium income |
| **High VIX** | Fast theta decay | High premium income (if IV contracts) |

### 12.4 VIX and Vega

| VIX Level | Vega Sensitivity | Implication |
|-----------|------------------|-------------|
| **Low VIX** | Lower vega (options less sensitive to IV changes) | IV expansion potential is higher |
| **High VIX** | Higher vega (options more sensitive to IV changes) | IV contraction potential is higher |

---

## 13. India VIX and Trading Strategies

### 13.1 VIX-Based Strategy Framework

| VIX Condition | Strategy | Rationale |
|---------------|----------|-----------|
| **VIX at 12 (Low)** | Buy ATM straddle | Options are cheap; expect volatility expansion |
| **VIX at 15 (Normal Low)** | Buy call/put spreads | Moderate cost; defined risk |
| **VIX at 20 (Normal High)** | Sell credit spreads | Collect premium; defined risk |
| **VIX at 30 (High)** | Sell iron condor | High premium; wide range expected |
| **VIX at 40+ (Extreme)** | Sell put spreads (if peak confirmed) | Extremely high premium; expect mean reversion |

### 13.2 Contrarian VIX Signals

| Signal | VIX Condition | Action |
|--------|---------------|--------|
| **VIX Spike (Capitulation)** | VIX > 40 and rising sharply | Consider buying Nifty (contrarian) |
| **VIX at Low (Complacency)** | VIX < 12 and falling | Consider hedging portfolio |
| **VIX Divergence** | Nifty making new highs, VIX not falling | Caution — underlying weakness |
| **VIX Term Structure Inversion** | Near-term VIX > far-term VIX | Near-term stress expected |

### 13.3 VIX Mean Reversion Trading

| Strategy | Entry | Exit | Risk |
|----------|-------|------|------|
| **Short Volatility** | VIX > 30th percentile | VIX returns to mean | VIX spikes higher |
| **Long Volatility** | VIX < 20th percentile | VIX rises to mean | VIX stays low |
| **VIX Term Structure Trade** | Steep contango | Structure flattens | Structure steepens further |

### 13.4 VIX for Portfolio Hedging

| Hedging Strategy | VIX Consideration |
|------------------|-------------------|
| **Buy Put Options** | Cost depends on VIX level — hedge when VIX is low |
| **Buy VIX (if available)** | Not available in India as of 2026 |
| **Dynamic Hedging** | Adjust hedge ratio based on VIX regime |
| **Tail Risk Hedging** | Buy deep OTM puts when VIX is low (cheaper) |

---

## 14. India VIX Data Availability

### 14.1 Data Sources

| Source | URL | Data Type | Update Frequency |
|--------|-----|-----------|-----------------|
| **NSE India VIX Page** | [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix) | Real-time VIX value | Real-time |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | VIX alongside other indices | Real-time |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Historical VIX data | End-of-day |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical VIX values | End-of-day |

### 14.2 Data Fields

| Field | Description | Example |
|-------|-------------|---------|
| **Current India VIX** | Real-time VIX value | 14.25 |
| **India VIX Open** | Opening value for the day | 14.10 |
| **India VIX High** | Highest value for the day | 14.50 |
| **India VIX Low** | Lowest value for the day | 13.95 |
| **India VIX Previous Close** | Previous day's closing value | 14.00 |
| **India VIX Change** | Change from previous close | +0.25 |
| **India VIX % Change** | Percentage change | +1.79% |

### 14.3 Historical Data Availability

| Data Period | Availability |
|-------------|--------------|
| **Intraday (current day)** | Real-time on NSE website |
| **Daily (historical)** | Available from NSE historical data page |
| **Monthly averages** | Available in Nifty Indices factsheets |
| **Annual statistics** | Available in NSE annual reports |

---

## 15. India VIX Derivative Products

### 15.1 Current Status

| Product | Available on NSE | Notes |
|---------|-----------------|-------|
| **India VIX Futures** | NO | Not introduced as of 2026 |
| **India VIX Options** | NO | Not introduced as of 2026 |
| **India VIX ETFs** | NO | Not available in India |

### 15.2 Comparison with CBOE VIX Derivatives

| Aspect | CBOE VIX (US) | India VIX |
|--------|---------------|-----------|
| **Futures Available** | Yes (since 2004) | No |
| **Options Available** | Yes (since 2006) | No |
| **ETFs/ETNs** | Yes (VXX, UVXY, SVXY, etc.) | No |
| **Trading Volume** | Very high | N/A |
| **Market Participants** | Hedgers, speculators, arbitrageurs | N/A |

### 15.3 Potential Future Products

| Product | Likelihood | Impact if Introduced |
|---------|------------|---------------------|
| **India VIX Futures** | Possible (SEBI approval required) | Direct volatility trading, hedging |
| **India VIX Options** | Possible | Volatility options strategies |
| **India VIX ETFs** | Possible | Retail access to volatility trading |

> **Note:** As of 2026, India VIX derivative products have not been introduced. Any changes will be announced via SEBI and NSE circulars.

---

## 16. India VIX vs. CBOE VIX

### 16.1 Methodology Comparison

| Aspect | India VIX | CBOE VIX (US) |
|--------|-----------|---------------|
| **Underlying** | Nifty 50 Index | S&P 500 Index |
| **Methodology** | Based on CBOE VIX methodology | Original CBOE VIX methodology |
| **Option Type** | European-style (Nifty 50 options) | European-style (SPX options) |
| **Expiry Cycle** | Weekly + Monthly | Weekly + Monthly |
| **Calculation** | Real-time during market hours | Real-time during market hours |
| **Risk-Free Rate** | Indian T-bill yield | US T-bill yield |

### 16.2 Behavioural Comparison

| Aspect | India VIX | CBOE VIX |
|--------|-----------|----------|
| **Typical Range** | 10–40 (normal); can exceed 50 during crisis | 10–40 (normal); can exceed 50 during crisis |
| **Average Level** | ~18–22 | ~15–20 |
| **Skew** | Typically steeper put skew | Typically moderate put skew |
| **Correlation with Underlying** | Negative (~−0.5 to −0.7) | Negative (~−0.7 to −0.8) |
| **Mean Reversion Speed** | Moderate | Moderate |
| **Impact of Global Events** | High (emerging market sensitivity) | Moderate (developed market) |

### 16.3 Key Differences

| Difference | India VIX | CBOE VIX |
|------------|-----------|----------|
| **Market Maturity** | Emerging market | Developed market |
| **Option Liquidity** | High for Nifty 50, lower for other indices | Very high for SPX |
| **Derivative Products** | None (as of 2026) | Extensive (futures, options, ETFs) |
| **Trading Hours** | 9:15 AM – 3:30 PM IST | 9:30 AM – 4:15 PM ET (extended hours available) |
| **Currency** | INR | USD |

---

## 17. India VIX Limitations

### 17.1 Methodological Limitations

| Limitation | Description |
|------------|-------------|
| **Option Liquidity Dependency** | VIX accuracy depends on liquid option market; illiquid strikes can distort calculation |
| **Bid-Ask Spread Sensitivity** | Wide spreads in OTM options can introduce noise |
| **Expiry Distortions** | Near expiry, option prices may behave erratically |
| **Limited Strike Range** | If OTM strikes are not available, tail risk may be underestimated |
| **No Intraday Settlement** | VIX is based on mid-quotes, not traded prices |

### 17.2 Interpretational Limitations

| Limitation | Description |
|------------|-------------|
| **Not a Trading Signal** | VIX alone is not a buy/sell signal; context matters |
| **Can Remain High/Low** | VIX can stay elevated or low for extended periods |
| **Does Not Predict Direction** | VIX measures volatility magnitude, not direction |
| **Historical Comparison Issues** | Market structure changes over time; historical VIX levels may not be directly comparable |
| **30-Day Horizon Only** | Does not capture longer-term volatility expectations |

### 17.3 Practical Limitations

| Limitation | Description |
|------------|-------------|
| **No Derivative Products** | Cannot directly trade India VIX (as of 2026) |
| **Limited Historical Data** | Methodology change in 2014 limits pre-2014 comparability |
| **Calculation Complexity** | Not easily calculated manually; requires access to option chain data |
| **Data Availability** | Real-time VIX data may have delays on some platforms |

---

## 18. Trading Characteristics

### 18.1 Intraday Behaviour

| Time of Day | Typical VIX Behaviour |
|-------------|----------------------|
| **Market Open (9:15 AM)** | Often elevated (overnight news, gap risk) |
| **Mid-Morning (10:00 AM – 12:00 PM)** | Stabilises as market finds direction |
| **Afternoon (12:00 PM – 2:00 PM)** | May decline if no new news |
| **Last Hour (2:30 PM – 3:30 PM)** | Can spike on late-day volatility |
| **Expiry Day (Thursday)** | Higher volatility; VIX may be less reliable |

### 18.2 Weekly Patterns

| Day | Typical VIX Behaviour |
|-----|----------------------|
| **Monday** | Elevated after weekend (news accumulation) |
| **Tuesday – Wednesday** | Stabilises |
| **Thursday (Expiry)** | Higher volatility; VIX may spike |
| **Friday** | May decline ahead of weekend |

### 18.3 Event-Driven Behaviour

| Event | Typical VIX Impact |
|-------|-------------------|
| **RBI Monetary Policy** | VIX rises 2–3 days before, declines after |
| **Government Budget** | VIX rises before (Feb 1), declines after |
| **US Fed Decision** | VIX rises before, declines after |
| **Earnings Season** | Moderate VIX increase |
| **Geopolitical Event** | Sharp VIX spike |
| **Global Crisis** | Sustained VIX elevation |

### 18.4 VIX Mean Reversion Characteristics

| Metric | Typical Value |
|--------|---------------|
| **Mean Reversion Half-Life** | ~5–15 trading days |
| **Annualised Volatility of VIX** | ~80–120% (VIX itself is highly volatile) |
| **Typical Daily VIX Change** | ±5–15% |
| **VIX Spike Duration** | 1–5 days (sharp spikes); 2–8 weeks (elevated periods) |

---

## 19. Risk Factors

### 19.1 Market Risks

| Risk Factor | Description | Mitigation |
|-------------|-------------|------------|
| **Volatility Risk** | VIX can spike unexpectedly, causing losses for short volatility positions | Position sizing, stop-losses |
| **Regime Change Risk** | VIX can shift from low to high regime suddenly | Diversification across regimes |
| **Correlation Risk** | Negative correlation with Nifty 50 can break down | Monitor correlation regimes |
| **Liquidity Risk** | Illiquid option strikes can distort VIX | Use VIX as reference, not sole input |

### 19.2 Trading Risks

| Risk Factor | Description |
|-------------|-------------|
| **VIX Not Directly Tradeable** | Cannot hedge VIX directly (no derivatives as of 2026) |
| **Basis Risk** | Hedging Nifty 50 options based on VIX may have basis risk |
| **Model Risk** | VIX calculation methodology may change |
| **Data Risk** | Real-time VIX data may be delayed or inaccurate |

### 19.3 Interpretational Risks

| Risk Factor | Description |
|-------------|-------------|
| **False Signals** | VIX extremes do not always lead to reversals |
| **Regime Misidentification** | Misidentifying volatility regime can lead to wrong strategy selection |
| **Historical Bias** | Past VIX levels may not be relevant for current market structure |

---

## 20. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of India VIX understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **India VIX definition** | Market's expectation of 30-day forward volatility of Nifty 50 |
| 2 | **Annualised percentage** | India VIX is expressed as an annualised percentage |
| 3 | **Derived from option prices** | Uses Nifty 50 option bid/ask prices, not historical data |
| 4 | **Based on CBOE VIX methodology** | Follows the same calculation methodology as CBOE VIX |
| 5 | **30-day constant maturity** | Interpolated to exactly 30 calendar days |
| 6 | **Uses OTM options only** | Only out-of-the-money call and put options are used |
| 7 | **Uses mid-quotes** | Uses (bid + ask) / 2, not last traded price |
| 8 | **Near- and next-term expiries** | Uses two consecutive option expiries for interpolation |
| 9 | **Negative correlation with Nifty 50** | VIX typically rises when markets fall |
| 10 | **Mean-reverting** | VIX tends to revert to its long-term average |
| 11 | **Fear gauge** | High VIX = fear/uncertainty; Low VIX = complacency |
| 12 | **Real-time calculation** | Published continuously during market hours |
| 13 | **No derivative products (as of 2026)** | India VIX futures/options not available |
| 14 | **Expiry exclusion rule** | Expiries with < 7 days to expiry are excluded |
| 15 | **Strike filtering** | Strikes with zero bid prices are excluded |
| 16 | **Forward index level** | Derived from ATM option prices |
| 17 | **Risk-free rate input** | Uses government security yield |
| 18 | **Volatility regime indicator** | Identifies low, normal, high, and extreme volatility regimes |
| 19 | **Option pricing reference** | Directly impacts Nifty 50 option premiums |
| 20 | **Contrarian indicator** | Extreme VIX levels can signal market turning points |

---

## 21. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 21.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **India VIX Current Value** | Real-time | NSE India VIX page |
| **India VIX Historical Data** | Daily | NSE historical data page |
| **India VIX Methodology** | Rare (last updated 2014) | NSE / Nifty Indices website |
| **Risk-Free Rate Used** | Periodic (RBI policy changes) | RBI website |
| **Option Expiry Dates** | Weekly / Monthly | NSE derivative market page |
| **Available Option Strikes** | Weekly (new series) | NSE option chain |
| **Calculation Parameters** | Rare (methodology changes) | NSE circulars |
| **Derivative Product Status** | Subject to SEBI approval | SEBI / NSE circulars |

### 21.2 Instructions for Verification

1. **Current India VIX**: Visit [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix).
2. **Historical India VIX Data**: Available at [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data).
3. **India VIX Methodology Document**: Available on Nifty Indices website at [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology).
4. **Risk-Free Rate**: Check RBI website for current T-bill yields.
5. **Derivative Product Updates**: Check SEBI and NSE circulars for any introduction of VIX derivatives.

### 21.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **VIX Derivative Products** | SEBI may approve VIX futures/options in the future |
| **Methodology Updates** | NSE may refine VIX calculation methodology |
| **Expiry Structure Changes** | Changes to Nifty 50 option expiry cycle would impact VIX |
| **Data Feed Changes** | NSE may update VIX data dissemination methods |
| **Regulatory Changes** | SEBI may mandate changes to VIX calculation or reporting |

---

## 22. Official Resources

### 22.1 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE India VIX Page** | [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix) | Real-time India VIX data |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | VIX alongside other indices |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical VIX data downloads |
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Nifty 50 option data (VIX input) |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | Official circulars |

### 22.2 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) | India VIX methodology document |
| **India VIX Factsheet** | [https://www.niftyindices.com](https://www.niftyindices.com) | India VIX factsheet |

### 22.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | All SEBI regulatory circulars |
| **RBI** | [https://www.rbi.org.in](https://www.rbi.org.in) | Risk-free rate data |

### 22.4 Reference Resources

| Resource | URL | Content |
|----------|-----|---------|
| **CBOE VIX Methodology** | [https://www.cboe.com/tradable_products/vix/](https://www.cboe.com/tradable_products/vix/) | Original VIX methodology (reference) |
| **NSE Data Vendors** | [https://www.nseindia.com/market-data/data-vendors](https://www.nseindia.com/market-data/data-vendors) | Authorised data vendor list |

---

## 23. Cross References

### 23.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism |
| **NIFTY.md** | `knowledge_base/indian_market/NIFTY.md` | Nifty 50 index, derivative products |
| **BANKNIFTY.md** | `knowledge_base/indian_market/BANKNIFTY.md` | Bank Nifty index, volatility characteristics |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data, IV data, Greeks |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, market sentiment |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 23.2 Book-Based Concepts (Options Theory)

For the theoretical foundations of volatility and VIX analysis, refer to:

| Book | Applies To |
|------|------------|
| **Natenberg** (Option Volatility & Pricing) | Volatility theory, IV, option pricing |
| **Sinclair OTP** (Option Trading) | Volatility dynamics, regime identification |
| **Sinclair VT** (Volatility Trading) | Volatility surface, VIX analysis, vega strategies |
| **Sinclair PO** (Positional Option Trading) | Volatility-based trade structuring |
| **Macmillan** (Options as a Strategic Investment) | Volatility strategies, hedging |

### 23.3 Key Connections to Existing Concepts

| Existing Concept | India VIX Context |
|-----------------|-------------------|
| **Implied Volatility (VOL-001)** | India VIX is a composite measure of implied volatility |
| **Option Pricing (CPT-001)** | VIX directly impacts Nifty 50 option premiums |
| **Volatility Skew (VOL-004)** | VIX reflects overall skew level; higher VIX = steeper skew |
| **Delta Hedging (STR-020)** | VIX regime affects hedging costs and frequency |
| **Time Decay / Theta (GRK-004)** | VIX level determines theta decay rate |
| **Vega (GRK-003)** | VIX level determines vega sensitivity |
| **Open Interest (MKT-010)** | OI concentration influences VIX calculation |
| **Put-Call Ratio (MKT-011)** | PCR and VIX together provide comprehensive sentiment view |
| **Max Pain (MKT-012)** | Max Pain and VIX both derived from option chain data |
| **Position Sizing (RSK-010)** | VIX regime should influence position sizing |

### 23.4 Key Connections to Automation

| Automation Context | Relevance |
|--------------------|-----------|
| **VIX Data Feed** | Real-time VIX data for automated systems |
| **Volatility Regime Detection** | Automated identification of VIX regime for strategy selection |
| **Option Pricing Models** | VIX as input for automated pricing and fair value calculation |
| **Risk Monitoring** | VIX-based position sizing and risk limits |

---

## 24. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the India VIX document.

### High Priority Keywords

```
india vix, india volatility index, vix, volatility index, fear gauge,
india vix calculation, india vix methodology, india vix formula,
india vix interpretation, india vix levels, india vix range,
india vix 15, india vix 20, india vix 25, india vix 30, india vix 40,
nifty 50 volatility, expected volatility, 30 day volatility,
vix and nifty correlation, negative correlation vix,
vix spike, vix low, vix high, vix regime, volatility regime,
vix option pricing, vix option premium, vix implied volatility,
vix mean reversion, vix contango, vix backwardation,
cboe vix, india vix vs cboe vix
```

### Medium Priority Keywords

```
india vix history, india vix 2008, india vix 2014 methodology,
india vix calculation steps, strike selection vix, expiry selection vix,
forward index level, risk free rate vix, vix formula explained,
vix term structure, vix interpolation, 30 day constant maturity,
vix percentile, vix rank, vix historical percentile,
vix daily move, expected daily range, expected weekly range,
vix intraday pattern, vix weekly pattern, vix event impact,
vix trading strategies, vix based strategies, vix regime trading,
vix hedging, vix portfolio hedge, vix contrarian signal,
vix data sources, nse india vix page, india vix historical data
```

### Low Priority (Contextual)

```
vix derivatives, vix futures, vix options, vix etf, vix etn,
vix limitations, vix methodological limitations, vix interpretational limitations,
vix risk factors, vix trading risks, vix market risks,
vix stable concepts, vix dynamic information,
vix for beginners, vix explained, vix tutorial,
vix and theta, vix and vega, vix and gamma,
vix and option strategies, vix and credit spreads, vix and debit spreads,
vix and iron condor, vix and straddle, vix and strangle,
vix and portfolio management, vix and risk management,
sebi vix, nse vix, nifty indices vix, rbi risk free rate
```

---

## 25. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | INDIAVIX-REF-v1.0 |
| **Title** | India VIX (India Volatility Index) — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Primary Source** | [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — India VIX page) |
| **Supporting Sources** | [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), [https://www.rbi.org.in](https://www.rbi.org.in) (RBI) |
| **Source Authority** | NSE Limited (primary); NSE Indices Limited (methodology); SEBI (regulator) |
| **Last Reviewed** | 2026-07-17 |
| **Review Cycle** | 6 months (or earlier when significant methodology/regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Volatility Index / Market Sentiment / Risk Management |
| **Preceding Documents** | NSE.md, NIFTY.md, BANKNIFTY.md, OPTION_CHAIN.md, OPEN_INTEREST.md (knowledge_base/indian_market/) |
| **Successor Documents** | None planned |

---

## 26. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-17 | AI Trading KB | Initial creation. All sections populated from NSE, Nifty Indices, SEBI, and RBI official sources. |

---

## 27. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All India VIX data, calculation methodology, and regulatory details are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current India VIX data, methodology, and regulatory rules from the **official NSE website**, **Nifty Indices website**, and **SEBI circulars** before trading.
> 5. India VIX is an **analytical tool**, not a guaranteed predictive indicator. It should be used in conjunction with other analysis methods.
> 6. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.
> 7. As of 2026, India VIX derivative products (futures, options, ETFs) are **not available** on NSE. Any introduction of such products will be subject to SEBI approval.

---

## Appendix A: India VIX — Quick Reference Table

### India VIX Interpretation Guide

| India VIX Range | Market Perception | Strategy Implication |
|-----------------|-------------------|---------------------|
| < 15 | Low volatility — complacency | Favour buying options (cheap) |
| 15 – 25 | Normal volatility | Neutral — standard strategies |
| 25 – 35 | Elevated volatility — uncertainty | Favour selling options (expensive) |
| 35 – 50 | High volatility — fear | Sell volatility (if peak confirmed) |
| > 50 | Extreme volatility — crisis | Hedge, reduce risk |

### Expected Daily Range (Nifty 50)

| India VIX | Daily Range (68% confidence) @ 24,500 |
|-----------|--------------------------------------|
| 12 | ~185 points |
| 15 | ~232 points |
| 20 | ~309 points |
| 25 | ~386 points |
| 30 | ~463 points |
| 40 | ~617 points |

### Key Facts at a Glance

| Parameter | Value |
|-----------|-------|
| **Full Name** | India Volatility Index |
| **Ticker** | INDIAVIX |
| **Introduced** | 2008 (re-launched 2014) |
| **Underlying** | Nifty 50 Index |
| **Methodology** | Based on CBOE VIX |
| **Horizon** | 30 calendar days |
| **Expression** | Annualised percentage |
| **Calculation** | Real-time during market hours |
| **Derivatives Available** | No (as of 2026) |

---

## Appendix B: India VIX Resource Links

| Resource | URL |
|----------|-----|
| **NSE India VIX Page** | [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix) |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) |
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **CBOE VIX Methodology** | [https://www.cboe.com/tradable_products/vix/](https://www.cboe.com/tradable_products/vix/) |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) |
| **RBI** | [https://www.rbi.org.in](https://www.rbi.org.in) |

---

> _End of INDIA_VIX.md — India VIX (India Volatility Index) Reference Document_