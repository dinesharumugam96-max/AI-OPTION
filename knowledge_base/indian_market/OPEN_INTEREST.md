# Open Interest (OI) — Reference Document

> **Purpose:** Authoritative reference on Open Interest (OI) in the Indian derivatives market — its meaning, analysis, interpretation, and applications for trading and market sentiment — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — option chain and F&O data)
> **Supporting Sources:** [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-17

---

## Table of Contents

1. [Overview](#1-overview)
2. [History of Open Interest Analysis](#2-history-of-open-interest-analysis)
3. [Purpose and Objectives](#3-purpose-and-objectives)
4. [Open Interest Fundamentals](#4-open-interest-fundamentals)
5. [OI vs. Volume: Key Distinctions](#5-oi-vs-volume-key-distinctions)
6. [OI Data Sources](#6-oi-data-sources)
7. [OI Interpretation Framework](#7-oi-interpretation-framework)
8. [OI for Futures vs. Options](#8-oi-for-futures-vs-options)
9. [OI Analysis by Market Participants](#9-oi-analysis-by-market-participants)
10. [OI Concentration Analysis](#10-oi-concentration-analysis)
11. [OI Build-Up and Unwinding Patterns](#11-oi-build-up-and-unwinding-patterns)
12. [OI Change Analysis](#12-oi-change-analysis)
13. [OI and Support/Resistance Levels](#13-oi-and-supportresistance-levels)
14. [OI and Max Pain](#14-oi-and-max-pain)
15. [OI and Put-Call Ratio (PCR)](#15-oi-and-put-call-ratio-pcr)
16. [OI for Index vs. Stock Derivatives](#16-oi-for-index-vs-stock-derivatives)
17. [OI Rollover Analysis](#17-oi-rollover-analysis)
18. [OI and Open Interest Concentration Limits](#18-oi-and-open-interest-concentration-limits)
19. [Practical Applications of OI Analysis](#19-practical-applications-of-oi-analysis)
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
| **Full Name** | Open Interest (OI) |
| **Asset Class** | Derivatives (Futures & Options) |
| **Exchanges** | NSE (primary), BSE |
| **Data Availability** | Real-time on NSE option chain; end-of-day in F&O bhavcopy |
| **Primary Use** | Market sentiment analysis, support/resistance identification, position tracking |
| **Regulator** | Securities and Exchange Board of India (SEBI) |

**Open Interest (OI)** is the total number of outstanding derivative contracts (futures or options) that have not been closed, exercised, or expired. It represents the total number of open positions in the market at a given point in time.

OI is one of the most important data points in derivatives trading analysis. Unlike price, which tells you the current value, OI tells you the **depth and participation** behind the price movement. It helps traders distinguish between strong trends driven by new capital and weak trends driven by position unwinding.

### Key Characteristics (Stable Concepts)

- **OI counts open positions**: Each open contract has a buyer and a seller — OI counts one side (the total number of contracts).
- **OI changes when new positions open or existing positions close**: OI increases when both a new buyer and a new seller enter a trade; OI decreases when an existing buyer and seller exit.
- **OI ≠ Volume**: Volume counts total trades; OI counts net open positions.
- **OI resets at expiry**: All open positions expire or are closed by expiry day.
- **OI is security-specific**: Each underlying (index or stock) and each expiry has its own OI data.
- **OI is strike-specific**: For options, OI is reported at each individual strike price.
- **OI is updated real-time**: NSE publishes OI data continuously during market hours.
- **OI is used for market-wide position limits**: SEBI monitors OI for position limit compliance.

### Importance in Trading

| Aspect | Significance |
|--------|-------------|
| **Trend Confirmation** | Rising OI + rising price = strong uptrend; rising OI + falling price = strong downtrend |
| **Sentiment Gauge** | High put OI = support; high call OI = resistance |
| **Institutional Activity** | Large OI changes indicate institutional positioning |
| **Expiry Dynamics** | OI near expiry reveals pin risk and Max Pain levels |
| **Rollover Analysis** | OI rollover percentage indicates trader conviction in the trend |
| **Market Depth** | High OI = deep, liquid market; low OI = thin, illiquid market |

---

## 2. History of Open Interest Analysis

### 2.1 Timeline of Key Milestones

| Year | Milestone |
|------|-----------|
| **2000** | NSE introduces equity options; OI data becomes publicly available |
| **2001** | Index options introduced; OI tracking begins for Nifty 50 |
| **2003** | Futures & Options volumes grow; OI analysis becomes mainstream |
| **2008** | NSE website publishes online option chain with OI data |
| **2014** | OI data enhanced with real-time updates and historical tracking |
| **2017** | Weekly options introduced; OI analysis adapts to shorter expiry cycles |
| **2019** | Bank Nifty weekly options added; OI analysis expands to multiple expiries |
| **2020** | Record OI levels during COVID-19 volatility; OI analysis gains prominence |
| **2021** | SEBI introduces enhanced position limit framework based on OI |
| **2023** | NSE adds OI change column to option chain; real-time OI tracking improved |
| **2026** | OI analysis is a standard tool used by retail and institutional traders |

### 2.2 Historical Significance

- OI analysis originated in the commodities futures markets and was adapted to Indian financial derivatives.
- Prior to electronic OI data, traders relied on end-of-day OI reports from exchanges.
- The introduction of weekly options made OI analysis more dynamic, as OI now builds and decays over shorter time frames.
- OI analysis in India has evolved from a niche analytical tool to a mainstream trading methodology.

---

## 3. Purpose and Objectives

### 3.1 Core Objectives

| Objective | Description |
|-----------|-------------|
| **Market Sentiment Measurement** | Gauge the strength and conviction behind price movements |
| **Trend Validation** | Confirm whether price trends are supported by new capital or driven by position unwinding |
| **Support/Resistance Identification** | Identify key price levels where large positions are concentrated |
| **Institutional Flow Tracking** | Detect institutional accumulation or distribution through OI changes |
| **Risk Assessment** | Evaluate market depth, liquidity, and potential for sharp reversals |
| **Expiry Analysis** | Understand pin risk, Max Pain, and position concentrations near expiry |

### 3.2 Use Cases

| Use Case | Description |
|----------|-------------|
| **Trend Analysis** | Confirm trend strength using OI price/volume correlation |
| **Key Level Identification** | Identify high-OI strikes as support/resistance for the underlying |
| **Sentiment Analysis** | Calculate PCR (Put-Call Ratio) using OI data |
| **Max Pain Calculation** | Compute Max Pain strike from OI distribution |
| **Rollover Analysis** | Track OI movement from near-month to far-month contracts |
| **Position Building Detection** | Identify accumulation/distribution patterns through OI build-up |
| **Risk Management** | Monitor OI concentration for position limit compliance |
| **Expiry Day Trading** | Analyse OI for pin risk and gamma effects near expiry |

---

## 4. Open Interest Fundamentals

### 4.1 Definition

**Open Interest (OI)** is the total number of outstanding derivative contracts that have not been settled (closed, exercised, or expired). Each open contract represents an obligation that has not yet been fulfilled.

### 4.2 How OI Changes

| Transaction | Impact on OI | Explanation |
|-------------|--------------|-------------|
| **New Buyer + New Seller** | OI increases (+1) | A new long and a new short position are created |
| **Existing Buyer Sells + Existing Seller Buys** | OI decreases (−1) | Both the long and short positions are closed |
| **New Buyer + Existing Seller (or vice versa)** | OI unchanged | One new position opens, one existing position closes |
| **Delivery / Exercise** | OI decreases | Position is settled through physical delivery or cash settlement |
| **Expiry** | OI resets to zero | All open positions expire or are closed |

### 4.3 OI Calculation Example

```
Day 1: Trader A buys 10 lots, Trader B sells 10 lots
  → OI = 10

Day 2: Trader C buys 5 lots, Trader D sells 5 lots
  → OI = 15 (new positions added)
  
Day 3: Trader A sells 10 lots, Trader B buys 10 lots
  → OI = 5 (positions closed)
  
Day 4: Trader C sells 5 lots, Trader E buys 5 lots (new entrant)
  → OI = 5 (existing position transferred, no net change)
```

### 4.4 OI Data Representation

| Representation | Format | Example |
|----------------|--------|---------|
| **Absolute OI** | Integer | 1,250,000 contracts |
| **OI Change** | Signed integer | +25,000 |
| **OI Change %** | Percentage | +2.04% |
| **OI Concentration %** | Percentage | 8.5% of total OI |
| **OI Rank** | Rank among all strikes | #3 highest OI strike |

### 4.5 OI Across Expiries

Total OI for a given underlying is the sum of OI across all available expiry dates:

```
Total OI = OI (Weekly 1) + OI (Weekly 2) + OI (Monthly) + OI (Quarterly) + OI (Far Month)

Example — Nifty 50:
  Weekly OI (24-Jul):    1,50,00,000
  Weekly OI (31-Jul):      80,00,000
  Monthly OI (28-Aug):   1,20,00,000
  Quarterly OI (26-Dec):   30,00,000
  ─────────────────────────────────
  Total OI:              3,80,00,000 contracts
```

---

## 5. OI vs. Volume: Key Distinctions

### 5.1 Fundamental Difference

| Aspect | Open Interest (OI) | Volume |
|--------|-------------------|--------|
| **Definition** | Total outstanding contracts (open positions) | Total contracts traded in a period |
| **Cumulative?** | Yes, until closed or expired | No, resets each trading day |
| **Indicates** | Market depth and participation | Trading activity and liquidity |
| **Directional Insight** | Shows if money is flowing in or out | Shows how much is being traded |
| **Changes** | Slowly (incremental) | Rapidly (intraday) |
| **Reset** | At expiry | Daily |

### 5.2 OI-Volume Relationship Matrix

| Scenario | Volume | OI | Interpretation |
|----------|--------|----|----------------|
| **Strong Trend** | High | Increasing | New positions supporting the trend |
| **Weak Trend** | High | Decreasing | Positions closing — trend may reverse |
| **Accumulation** | Low | Increasing | Gradual position building |
| **Distribution** | Low | Decreasing | Silent unwinding |
| **Day Trading** | High | Flat | Intraday activity, no carryover |
| **Holiday Effect** | Low | Flat | Low participation |

### 5.3 Practical Example

```
Nifty 50 Options Data:
  Day 1: Volume = 50,00,000 contracts, OI = 2,50,00,000
  Day 2: Volume = 70,00,000 contracts, OI = 2,75,00,000 (+25,000)
  Day 3: Volume = 90,00,000 contracts, OI = 2,50,00,000 (−25,000)

Interpretation:
  Day 1 → Day 2: Volume increased, OI increased = new positions being added (bullish)
  Day 2 → Day 3: Volume increased further, OI decreased = positions being closed (potential reversal)
```

### 5.4 When to Use Each Metric

| Analysis Type | Preferred Metric |
|---------------|------------------|
| **Short-term sentiment (intraday)** | Volume |
| **Medium-term sentiment (daily/weekly)** | OI Change |
| **Positional trend strength** | OI |
| **Liquidity assessment** | Volume and OI together |
| **Support/Resistance levels** | OI concentration |
| **Expiry pin risk** | OI near expiry |

---

## 6. OI Data Sources

### 6.1 NSE Official Sources

| Source | URL | Data Type | Update Frequency |
|--------|-----|-----------|-----------------|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time OI per strike | Real-time |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | Aggregate OI per underlying | Real-time |
| **NSE F&O Bhavcopy** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | End-of-day OI per contract | End-of-day |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical OI data | End-of-day |

### 6.2 OI Data Fields in Option Chain

| Field | Description | Available For |
|-------|-------------|---------------|
| **Open Interest (OI)** | Total outstanding contracts | Each strike, each expiry |
| **Change in OI** | OI today − OI previous day | Each strike, each expiry |
| **OI (Total)** | Sum of OI across all strikes | Per expiry, per underlying |
| **OI Concentration %** | OI at strike / Total OI × 100 | Each strike |

### 6.3 OI Data in F&O Bhavcopy

The NSE F&O bhavcopy (end-of-day CSV) contains:

| Column | Description |
|--------|-------------|
| **INSTRUMENT** | FUTIDX, FUTSTK, OPTIDX, OPTSTK |
| **SYMBOL** | NIFTY, BANKNIFTY, RELIANCE, etc. |
| **EXPIRY_DT** | Expiry date |
| **STRIKE_PR** | Strike price (0 for futures) |
| **OPTION_TYP** | CE (Call), PE (Put), or blank (Futures) |
| **OPEN** | Open price |
| **HIGH** | High price |
| **LOW** | Low price |
| **CLOSE** | Close price |
| **SETTLE_PR** | Settlement price |
| **CONTRACTS** | Volume (traded contracts) |
| **VAL_INLAKH** | Traded value in ₹ lakhs |
| **OPEN_INT** | Open Interest (contracts) |
| **CHG_IN_OI** | Change in Open Interest |

### 6.4 Third-Party Data Vendors

| Vendor | OI Data Available |
|--------|-------------------|
| **Bloomberg Terminal** | Real-time and historical OI |
| **Reuters Eikon** | Real-time and historical OI |
| **NSE Authorised Data Vendors** | Real-time and historical OI |
| **Broker Platforms** | Real-time OI (often delayed) |
| **TradingView** | End-of-day OI data |

> **Note:** For production systems, use SEBI-registered data vendors or exchange-authorised feeds. Unofficial APIs may violate NSE terms of service.

---

## 7. OI Interpretation Framework

### 7.1 Core OI-Price Interpretation Matrix

| Price | OI | Volume | Interpretation | Action Implication |
|-------|-----|--------|----------------|---------------------|
| **↑ Rising** | ↑ Increasing | ↑ High | Strong uptrend — new longs entering | Bullish; trend likely to continue |
| **↑ Rising** | ↓ Decreasing | ↑ High | Weak uptrend — shorts covering, longs closing | Caution; potential reversal |
| **↑ Rising** | ↑ Increasing | ↓ Low | Quiet accumulation — gradual buying | Bullish but slow |
| **↑ Rising** | ↓ Decreasing | ↓ Low | Weak bounce — no conviction | Avoid |
| **↓ Falling** | ↑ Increasing | ↑ High | Strong downtrend — new shorts entering | Bearish; trend likely to continue |
| **↓ Falling** | ↓ Decreasing | ↑ High | Weak downtrend — longs liquidating, shorts closing | Caution; potential reversal |
| **↓ Falling** | ↑ Increasing | ↓ Low | Quiet distribution — gradual selling | Bearish but slow |
| **↓ Falling** | ↓ Decreasing | ↓ Low | Weak decline — no conviction | Avoid |
| **↔ Rangebound** | ↑ Increasing | ↓ Low | Accumulation/distribution — position building | Prepare for breakout |
| **↔ Rangebound** | ↓ Decreasing | ↓ Low | Indecision — positions unwinding | Wait for clarity |

### 7.2 OI-Only Interpretation

When price information is not available or used in isolation:

| OI Change | Interpretation |
|-----------|----------------|
| **OI Increasing** | Money flowing into the derivative — new positions being created |
| **OI Decreasing** | Money flowing out of the derivative — positions being closed |
| **OI Stable** | Positions being held — status quo |
| **OI at High (relative to history)** | Significant market participation — potential for sharp moves |
| **OI at Low (relative to history)** | Low participation — potential for muted moves |

### 7.3 OI for Different Time Frames

| Time Frame | OI Significance |
|------------|-----------------|
| **Intraday** | OI changes are small; focus on price and volume |
| **Daily (1–5 days)** | OI change indicates daily flow of money |
| **Weekly (1–4 weeks)** | OI build-up or unwinding pattern emerges |
| **Monthly (1–3 months)** | OI rollover and trend conviction visible |
| **Quarterly** | Institutional positioning trends |

---

## 8. OI for Futures vs. Options

### 8.1 Futures OI

| Aspect | Futures OI |
|--------|------------|
| **Nature** | Each futures contract has a long and a short — OI represents the total number of contracts |
| **Direction** | OI change indicates new longs/shorts being created |
| **Strike-specific?** | No — futures have a single price, not multiple strikes |
| **Expiry-specific?** | Yes — OI is tracked per expiry month |
| **Settlement** | Daily MTM; final settlement at expiry |
| **Typical OI (Nifty 50)** | ~2,00,00,000 – 5,00,00,000 contracts (all expiries) |
| **Typical OI (Bank Nifty)** | ~50,00,000 – 1,50,00,000 contracts (all expiries) |

### 8.2 Options OI

| Aspect | Options OI |
|--------|------------|
| **Nature** | Each option contract has a buyer and a seller — OI represents total outstanding contracts |
| **Direction** | OI change indicates new option positions being created or closed |
| **Strike-specific?** | Yes — OI is reported separately for each strike price |
| **Call/Put specific?** | Yes — OI for calls and puts reported separately |
| **Expiry-specific?** | Yes — OI is tracked per expiry |
| **Moneyness classification** | OI can be classified by ITM, ATM, or OTM status |
| **Typical OI (Nifty 50)** | ~5,00,00,000 – 15,00,00,000 contracts (all strikes, all expiries) |

### 8.3 Key Differences: Futures OI vs. Options OI

| Aspect | Futures OI | Options OI |
|--------|------------|------------|
| **Granularity** | One OI per expiry | Multiple OI values (per strike × per expiry) |
| **Analysis Complexity** | Simpler — single OI value | Complex — OI distribution matters |
| **Directional Insight** | Indicates total directional bias | Indicates sentiment and positioning at specific levels |
| **Support/Resistance** | Not directly applicable | Directly applicable (high OI strikes) |
| **Max Pain** | Not applicable | Applicable |
| **PCR** | Not applicable | Applicable |

### 8.4 Combined Futures + Options OI Analysis

For a complete market view, combine futures OI and options OI:

| Scenario | Interpretation |
|----------|----------------|
| **Futures OI ↑ + Options Call OI ↑** | Strong bullish — futures longs + call buying |
| **Futures OI ↓ + Options Put OI ↑** | Bearish hedging — futures shorts + put buying |
| **Futures OI ↑ + Options Put OI ↑** | Hedged longs — futures longs + put protection |
| **Futures OI ↓ + Options Call OI ↑** | Covered calls — futures shorts + call selling |

---

## 9. OI Analysis by Market Participant

### 9.1 Retail vs. Institutional OI

| Participant | Typical OI Behaviour | Impact on Market |
|-------------|---------------------|-----------------|
| **Retail Traders** | High OI in OTM options (lottery tickets); high volume in weekly expiries | Contributes to OI at distant strikes; high turnover |
| **High Net Worth (HNI)** | Moderate OI in ATM/OTM options; spread strategies | Moderate impact |
| **Domestic Institutional (DII)** | Large OI in futures and near-ATM options; hedging focus | Significant market impact |
| **Foreign Institutional (FII)** | Very large OI in futures; significant put buying for hedging | Major market impact; FII OI data is tracked closely |
| **Proprietary Traders** | High OI in near-expiry; arbitrage and market-making | Provides liquidity; contributes to OI stability |

### 9.2 FII OI Tracking

Foreign Institutional Investor (FII) activity in derivatives is published daily by NSE and is closely tracked by the market.

| Data Point | Description | Significance |
|------------|-------------|--------------|
| **FII Index Futures OI** | Total FII long/short positions in index futures | Indicates FII directional view on the market |
| **FII Index Options OI** | Total FII positions in index options | Indicates FII hedging and volatility view |
| **FII Stock Futures OI** | Total FII positions in stock futures | Indicates FII stock-specific view |
| **FII Long-Short Ratio** | FII Long OI / FII Short OI | Sentiment indicator ( > 1 = bullish, < 1 = bearish) |

### 9.3 Participant OI Data Sources

| Source | Data | Frequency |
|--------|------|-----------|
| **NSE FII Derivatives Stats** | FII OI in index futures, stock futures, index options | Daily |
| **SEBI Participatory Notes** | FII derivative positions | Monthly |
| **NSE Monthly F&O Statistics** | Aggregate participant data | Monthly |

> **Note:** FII OI data is published with a one-day lag. Real-time participant-level OI is not publicly available.

---

## 10. OI Concentration Analysis

### 10.1 Definition

**OI Concentration** measures the percentage of total OI that is concentrated at a particular strike price. High concentration indicates significant market interest at that level.

### 10.2 Calculation

```
OI Concentration % = (OI at Strike X / Total OI Across All Strikes) × 100

Example:
  Total Nifty 50 Put OI:    2,00,00,000 contracts
  Put OI at Strike 24,500:    20,00,000 contracts
  OI Concentration:          20,00,000 / 2,00,00,000 × 100 = 10.0%
```

### 10.3 Concentration Thresholds

| OI Concentration | Classification | Significance |
|------------------|----------------|--------------|
| **> 10%** | Very High | Major support/resistance level; significant institutional interest |
| **5–10%** | High | Notable level; watch for price reaction |
| **2–5%** | Moderate | Normal OI distribution |
| **< 2%** | Low | Minimal interest at this level |

### 10.4 Identifying Key Levels Using OI Concentration

| Pattern | Identified Level | Trading Implication |
|---------|-----------------|---------------------|
| **High Put OI Concentration** | Support level | Price likely to find support; put writers defend this level |
| **High Call OI Concentration** | Resistance level | Price likely to face resistance; call writers defend this level |
| **High OI on Both Sides (Puts + Calls)** | Pivot zone | Market expects rangebound movement around this level |
| **Multiple High OI Strikes** | Support/resistance zone | Broader zone of interest; not a single sharp level |

### 10.5 OI Concentration Heat Map

A visual representation of OI concentration across strikes:

```
Strike    Call OI Conc.    Put OI Conc.
24500        12.5% ████████     4.2%  ███
24550         8.3% █████        6.1%  ████
24600         4.1% ███         14.8%  ██████████  ← Highest put OI (Support)
24650         3.2% ██          10.2%  ████████
24700         2.1% █            5.5%  ████
24750         1.5% █            3.1%  ██
```

---

## 11. OI Build-Up and Unwinding Patterns

### 11.1 OI Build-Up Patterns

| Pattern | Description | OI Change | Price Action | Signal |
|---------|-------------|-----------|--------------|--------|
| **Progressive Build-Up** | OI increases steadily over 3–5+ days | +OI each day | Trending or rangebound | Strong conviction — institutional accumulation |
| **OI Spiking** | Sudden large OI increase in one day | +OI (large) | Often accompanied by price spike | Event-driven — news, FII activity, or expiry |
| **OI Gap Build-Up** | OI jumps significantly at a specific strike | +OI at one strike | Price approaches that strike | Level is being protected or targeted |
| **OI Concentration Shift** | OI moves from one strike to adjacent strikes | +OI at new, −OI at old | Price moving to new level | Position rolling to new expected range |

### 11.2 OI Unwinding Patterns

| Pattern | Description | OI Change | Price Action | Signal |
|---------|-------------|-----------|--------------|--------|
| **Progressive Unwinding** | OI decreases steadily over multiple days | −OI each day | Price may reverse | Conviction weakening — trend may end |
| **OI Crash** | Sudden large OI decrease in one day | −OI (large) | Sharp price move | Panic unwinding — position liquidation |
| **Pre-Expiry Unwinding** | OI decreases in last 1–2 days before expiry | −OI | Price may gyrate | Normal expiry-related position closing |
| **Post-Event Unwinding** | OI drops sharply after a known event | −OI | Price may stabilise | Event risk removed; positions closed |

### 11.3 OI Divergence Patterns

| Pattern | OI | Price | Interpretation |
|---------|-----|-------|----------------|
| **Bullish Divergence** | OI increasing | Price not rising | Hidden accumulation — smart money building longs |
| **Bearish Divergence** | OI increasing | Price not falling | Hidden distribution — smart money building shorts |
| **Exhaustion (Bullish)** | OI decreasing | Price still rising | Trend weakening — longs closing, shorts covering |
| **Exhaustion (Bearish)** | OI decreasing | Price still falling | Trend weakening — shorts closing, longs liquidating |

### 11.4 Identifying Build-Up vs. Unwinding

| Clue | Build-Up (New Positions) | Unwinding (Closing Positions) |
|------|-------------------------|-------------------------------|
| **OI Change** | Positive (+) | Negative (−) |
| **Volume** | Typically elevated | Can be high or low |
| **Price Action** | Trending or breakout | Reversal or rangebound |
| **Time to Expiry** | Early to mid-cycle | Mid to late cycle |
| **Rollover Activity** | Low | High (near expiry) |

---

## 12. OI Change Analysis

### 12.1 Definition

**Change in Open Interest (OI Change)** is the difference between the current day's OI and the previous trading day's OI for each strike/expiry/underlying.

```
OI Change = OI Today − OI Previous Day
```

### 12.2 OI Change Categories

| OI Change | Category | Interpretation |
|-----------|----------|----------------|
| **> +10%** | Significant increase | Major new positioning |
| **+5% to +10%** | Moderate increase | Notable new activity |
| **+2% to +5%** | Mild increase | Gradual position building |
| **−2% to +2%** | Neutral | Status quo |
| **−2% to −5%** | Mild decrease | Gradual unwinding |
| **−5% to −10%** | Moderate decrease | Notable position closing |
| **< −10%** | Significant decrease | Major position unwinding |

### 12.3 OI Change and Price Change Matrix

| OI Change | Price Change | Interpretation | Action |
|-----------|--------------|----------------|--------|
| **+OI** | **Price ↑** | New long positions (strong bullish) | Bullish — trend likely to continue |
| **−OI** | **Price ↑** | Short covering (bullish exhaustion) | Caution — trend may reverse |
| **+OI** | **Price ↓** | New short positions (strong bearish) | Bearish — trend likely to continue |
| **−OI** | **Price ↓** | Long liquidation (bearish exhaustion) | Caution — trend may reverse |
| **+OI** | **Price ↔** | Position building (accumulation/distribution) | Prepare for breakout |
| **−OI** | **Price ↔** | Position unwinding (no conviction) | Wait for clarity |

### 12.4 Strike-Level OI Change Analysis

| OI Change at Strike | Interpretation |
|---------------------|----------------|
| **+OI at Higher Strikes (Calls)** | Resistance building — call writers active at higher levels |
| **+OI at Lower Strikes (Puts)** | Support building — put writers active at lower levels |
| **−OI at Key Strike (Calls)** | Resistance weakening — call writers closing |
| **−OI at Key Strike (Puts)** | Support weakening — put writers closing |
| **+OI at ATM** | Straddle/strangle positions — expect rangebound movement |
| **+OI at Distant Strikes** | Tail-risk hedging or speculative lottery tickets |

### 12.5 Top OI Change Analysis

Traders often scan for the top 5–10 strikes with the largest OI change to identify where money is flowing:

```
Example — Bank Nifty (Expiry: 24-Jul-2026):

Top 5 OI Gainers (Calls):
  1. 51,500 CE: +1,25,000 OI  →  Resistance building at 51,500
  2. 52,000 CE: +85,000 OI    →  Secondary resistance at 52,000
  3. 51,000 CE: +62,000 OI    →  Resistance at 51,000 (weakening?)
  
Top 5 OI Gainers (Puts):
  1. 50,500 PE: +1,50,000 OI  →  Strong support at 50,500
  2. 50,000 PE: +95,000 OI    →  Secondary support at 50,000
  3. 51,000 PE: +50,000 OI    →  Support building at 51,000
```

---

## 13. OI and Support/Resistance Levels

### 13.1 OI-Based Support and Resistance

High OI strikes act as **magnetic levels** for the underlying price.

| OI Type | Level Type | Mechanism |
|---------|------------|-----------|
| **High Put OI** | Support | Put writers benefit if price stays above; they may hedge by buying underlying, creating support |
| **High Call OI** | Resistance | Call writers benefit if price stays below; they may hedge by selling underlying, creating resistance |
| **High OI on Both Sides** | Pivot Zone | Market expects price to stay in a range |

### 13.2 Mechanism

Why high OI strikes act as support/resistance:

```
For Put Writers (at strike 24,500):
  - If Nifty is above 24,500 → puts expire worthless → writers keep premium
  - If Nifty approaches 24,500 → writers may buy Nifty futures to hedge → creates buying pressure (support)
  - If Nifty breaks below 24,500 → writers lose money and may be forced to cover → acceleration below

For Call Writers (at strike 25,000):
  - If Nifty is below 25,000 → calls expire worthless → writers keep premium
  - If Nifty approaches 25,000 → writers may sell Nifty futures to hedge → creates selling pressure (resistance)
  - If Nifty breaks above 25,000 → writers lose money and may be forced to cover → acceleration above
```

### 13.3 OI Level Strength

| Factor | Stronger Level | Weaker Level |
|--------|---------------|--------------|
| **OI Concentration** | > 10% | < 5% |
| **Number of Defenders** | Multiple high-OI strikes clustered | Single isolated high-OI strike |
| **Time to Expiry** | Nearer expiry (gamma effect stronger) | Far from expiry |
| **Recent OI Change** | OI increasing at the strike | OI decreasing at the strike |
| **Institutional Presence** | FII/DII OI present | Only retail OI |

### 13.4 Multi-Strike OI Support/Resistance Zones

OI analysis often reveals **zones** rather than single levels:

```
Support Zone (Put OI Clusters):
  Strike 24,300:  8.5% put OI concentration
  Strike 24,200:  6.2% put OI concentration
  Strike 24,100:  4.1% put OI concentration
  ⇒ Support Zone: 24,100–24,300

Resistance Zone (Call OI Clusters):
  Strike 24,600:  7.8% call OI concentration
  Strike 24,700:  5.5% call OI concentration
  Strike 24,800:  3.2% call OI concentration
  ⇒ Resistance Zone: 24,600–24,800
```

---

## 14. OI and Max Pain

### 14.1 Relationship

**Max Pain** is the strike price where the total value of all outstanding options (calls + puts) is minimised — i.e., the price where option buyers collectively lose the most money. It is calculated directly from OI data.

### 14.2 Calculation from OI

```
For each strike price:
  Call Pain = Sum of (Underlying Price − Strike) × Call OI for all strikes below
  Put Pain  = Sum of (Strike − Underlying Price) × Put OI for all strikes above
  Total Pain = Call Pain + Put Pain

Max Pain = Strike with the lowest Total Pain
```

### 14.3 OI and Max Pain Dynamics

| Relationship | Description |
|--------------|-------------|
| **Max Pain and OI Concentration** | Max Pain is typically at or near the highest OI concentration strike |
| **OI Shifts and Max Pain** | As OI shifts between strikes, Max Pain level moves |
| **Weekly vs. Monthly Max Pain** | Different OI distributions cause different Max Pain levels for each expiry |
| **Max Pain as Magnet** | High OI at Max Pain creates a "pinning" effect near expiry |

### 14.4 Using OI to Identify Max Pain

```
Step 1: Collect OI data for all strikes at a given expiry
Step 2: Calculate Call Pain and Put Pain at each strike
Step 3: Identify the strike with minimum Total Pain = Max Pain
Step 4: Monitor OI changes for Max Pain shift

Example — Nifty 50 Weekly Expiry:
  Highest OI Strikes:  24,500 (CE: 12,00,000; PE: 15,00,000)
                       24,400 (CE: 10,00,000; PE:  8,00,000)
                       24,600 (CE:  8,00,000; PE:  7,00,000)
  
  Max Pain likely near 24,500 (highest combined OI)
```

---

## 15. OI and Put-Call Ratio (PCR)

### 15.1 PCR from OI

The **Put-Call Ratio (PCR)** calculated from OI data is:

```
PCR (OI) = Total Put OI / Total Call OI
```

### 15.2 PCR Interpretation Using OI

| PCR (OI) | Interpretation |
|----------|----------------|
| **> 1.3** | Extremely bearish — very high put OI relative to call OI |
| **1.0 – 1.3** | Bearish bias — more puts than calls outstanding |
| **0.7 – 1.0** | Neutral — balanced put/call OI |
| **0.5 – 0.7** | Bullish bias — more calls than puts outstanding |
| **< 0.5** | Extremely bullish — very high call OI relative to put OI |

### 15.3 Strike-wise PCR

PCR at individual strikes provides more granular insight:

```
Strike-wise PCR = Put OI at Strike / Call OI at Strike

Interpretation:
  PCR > 1: Put OI > Call OI → strike acts as support (put writers dominate)
  PCR < 1: Call OI > Put OI → strike acts as resistance (call writers dominate)
  PCR ~ 1: Balanced OI → neutral level
```

### 15.4 OI-Based PCR vs. Volume-Based PCR

| Aspect | PCR (OI) | PCR (Volume) |
|--------|----------|--------------|
| **Time Frame** | Medium-term (positional) | Short-term (intraday to daily) |
| **Stability** | More stable, less noisy | More volatile, responsive |
| **Best Used For** | Trend analysis, support/resistance | Sentiment timing, momentum |
| **Interpretation** | Indicates overall positioning | Indicates current flow |

---

## 16. OI for Index vs. Stock Derivatives

### 16.1 Index Derivatives OI

| Index | Typical Total OI (All Expiries) | Notes |
|-------|--------------------------------|-------|
| **Nifty 50** | 5,00,00,000 – 15,00,00,000 | Highest OI of all underlyings |
| **Bank Nifty** | 2,00,00,000 – 5,00,00,000 | Second highest OI |
| **Nifty Financial Services** | 50,00,000 – 1,50,00,000 | Growing OI |
| **Nifty Midcap Select** | 20,00,000 – 60,00,000 | Moderate OI |
| **Nifty Next 50** | 10,00,000 – 30,00,000 | Lower OI (monthly only) |
| **Nifty IT** | 5,00,000 – 20,00,000 | Lower OI (monthly only) |

### 16.2 Stock Derivatives OI

| Parameter | Stock Derivatives OI |
|-----------|---------------------|
| **Typical OI Range** | 1,00,000 – 50,00,000 (varies by stock market cap) |
| **Highest OI Stocks** | RELIANCE, HDFC Bank, ICICI Bank, TCS, INFY |
| **Expiry** | Monthly only (last Thursday) |
| **Strike-specific OI** | Available for options |
| **OI Analysis** | Same framework as indices, adjusted for lower liquidity |

### 16.3 OI Characteristics by Underlying Type

| Characteristic | Index OI | Stock OI |
|----------------|----------|----------|
| **OI Stability** | More stable | More volatile (event-driven) |
| **Institutional Influence** | High | Variable |
| **OI Concentration** | Distributed across many strikes | Concentrated at fewer strikes |
| **Bid-Ask Impact** | Lower impact on OI reporting | Higher impact |
| **Expiry Effect** | Weekly + Monthly | Monthly only |

---

## 17. OI Rollover Analysis

### 17.1 Definition

**OI Rollover** refers to the process of closing positions in the near-month contract and opening equivalent positions in the next-month contract. This typically happens during the last week before monthly expiry.

### 17.2 Rollover Calculation

```
Rollover % = (OI Shifted to Next Month / Total OI in Near Month) × 100

Where:
  OI Shifted = OI decrease in near month + OI increase in next month (adjusted for new positions)
  
Simplified:
  Rollover % ≈ (OI Next Month / OI Near Month Previous Day) × 100
```

### 17.3 Rollover Interpretation

| Rollover % | Interpretation |
|------------|----------------|
| **> 80%** | High rollover — strong conviction in the trend; positions rolled forward |
| **60–80%** | Moderate rollover — normal position management |
| **40–60%** | Low rollover — positions being closed rather than rolled |
| **< 40%** | Very low rollover — trend exhaustion; positions not carried forward |

### 17.4 Rollover Analysis by Instrument

| Instrument | Typical Rollover Activity |
|------------|--------------------------|
| **Index Futures (Nifty 50)** | High rollover (70–85%) — institutional positions rolled consistently |
| **Index Futures (Bank Nifty)** | High rollover (65–80%) |
| **Stock Futures** | Moderate rollover (50–70%) — varies by stock |
| **Index Options** | Lower rollover (30–50%) — most options expire or are closed |

### 17.5 Rollover Timeline

```
T - 7 days: Rollover begins — OI in near month starts decreasing
T - 5 days: Rollover accelerates — OI in next month increases
T - 3 days: Peak rollover activity — highest volume
T - 1 day: Final rollover — remaining positions closed or rolled
T = Expiry: Near-month OI resets to zero; next-month OI captures rolled positions
```

### 17.6 Rollover Cost (Basis)

| Term | Definition |
|------|------------|
| **Basis** | (Futures Price − Spot Price) / Spot Price |
| **Cost of Roll** | Difference between selling near-month futures and buying next-month futures |
| **Positive Basis (Contango)** | Futures > Spot; rolling costs money (negative carry) |
| **Negative Basis (Backwardation)** | Futures < Spot; rolling generates profit (positive carry) |

---

## 18. OI and Open Interest Concentration Limits

### 18.1 SEBI Position Limits Based on OI

SEBI uses OI data to enforce market-wide position limits (MWPL) and client-level position limits.

| Limit Type | Based On | Purpose |
|------------|----------|---------|
| **Market-Wide Position Limit (MWPL)** | Percentage of total OI | Prevents excessive concentration in any single derivative |
| **Client-Level Position Limit** | Percentage of MWPL | Limits individual client exposure |
| **Member-Level Position Limit** | Percentage of MWPL | Limits trading member exposure |

### 18.2 MWPL Calculation

```
MWPL = Total OI in the derivative (all expiries combined)

Client Limit = MWPL × SEBI-prescribed percentage
  - Index Derivatives: Typically lower percentage (diversified exposure)
  - Stock Derivatives: Higher percentage (stock-specific)
```

### 18.3 Position Limit Monitoring

| OI Level | Action |
|----------|--------|
| **OI < 80% of MWPL** | Normal trading; no restrictions |
| **OI 80–90% of MWPL** | Enhanced surveillance; margin may increase |
| **OI 90–100% of MWPL** | NSE may restrict new positions; only position reductions allowed |
| **OI > 100% of MWPL** | Position reduction mandated; no new positions |

### 18.4 OI and Market Integrity

| Aspect | Description |
|--------|-------------|
| **OI Manipulation** | SEBI monitors for artificial OI build-up (cornering, squeeze) |
| **OI Disclosure** | NSE publishes daily OI data for transparency |
| **OI-Based Surveillance** | Abnormal OI changes trigger regulatory alerts |

---

## 19. Practical Applications of OI Analysis

### 19.1 Trend Confirmation

| Scenario | OI Confirmation |
|----------|-----------------|
| **Uptrend with rising OI** | Strong trend — buy dips |
| **Uptrend with falling OI** | Weak trend — take profits |
| **Downtrend with rising OI** | Strong trend — sell rallies |
| **Downtrend with falling OI** | Weak trend — cover shorts |

### 19.2 Breakout Confirmation

| Breakout Type | OI Requirement | Confirmation |
|---------------|----------------|--------------|
| **Resistance Breakout** | OI increasing at higher call strikes | Resistance shifting higher — breakout valid |
| **Support Breakdown** | OI increasing at lower put strikes | Support shifting lower — breakdown valid |
| **False Breakout** | OI not confirming new levels | Likely to revert |

### 19.3 Reversal Identification

| Reversal Signal | OI Evidence |
|-----------------|-------------|
| **Potential Top** | Price making new highs, OI declining (divergence) |
| **Potential Bottom** | Price making new lows, OI declining (divergence) |
| **Exhaustion Gap** | Price gaps but OI collapses |

### 19.4 OI-Based Trade Setups

| Setup | Criteria | Entry | Target | Stop |
|-------|----------|-------|--------|------|
| **OI Support Bounce** | Price at high-OI put strike; OI increasing | Long at support | Next resistance level | Below support strike |
| **OI Resistance Rejection** | Price at high-OI call strike; OI increasing | Short at resistance | Next support level | Above resistance strike |
| **OI Breakout** | Price breaks high-OI strike with volume; OI shifts | In direction of breakout | Next OI level | Back below broken level |
| **OI Exhaustion** | Price trending, OI decreasing steadily | Fade the trend | Back to OI level | Beyond recent extreme |

### 19.5 OI Analysis Checklist

```
□ Check total OI trend (increasing/decreasing over 1–5 days)
□ Identify top 5 highest OI strikes (calls and puts)
□ Check OI change at key strikes (+/− and magnitude)
□ Calculate PCR (OI) and compare to historical range
□ Identify Max Pain level
□ Check OI concentration % at key levels
□ For monthly expiry: check rollover % and rollover cost
□ Check FII OI data (index futures long/short ratio)
□ Compare OI analysis with price action and technical indicators
□ Formulate trading plan based on OI insights
```

---

## 20. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of Open Interest understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **OI definition** | Total outstanding derivative contracts not yet closed, exercised, or expired |
| 2 | **OI increases with new positions** | OI rises when a new buyer and new seller enter a trade |
| 3 | **OI decreases with position closure** | OI falls when an existing buyer and seller exit a trade |
| 4 | **OI ≠ Volume** | OI counts open positions; Volume counts trades |
| 5 | **OI resets at expiry** | All OI returns to zero at contract expiry |
| 6 | **OI is strike-specific (options)** | Each option strike has its own OI value |
| 7 | **OI is expiry-specific** | OI is tracked separately for each expiry date |
| 8 | **High put OI = support** | High put concentration acts as price support |
| 9 | **High call OI = resistance** | High call concentration acts as price resistance |
| 10 | **OI + Price = trend strength** | Rising OI + trending price = strong trend |
| 11 | **OI − Price = trend weakness** | Falling OI + trending price = weak trend |
| 12 | **OI divergence = reversal signal** | OI and price moving in opposite directions |
| 13 | **Max Pain derived from OI** | Max Pain is calculated from strike-wise OI distribution |
| 14 | **PCR (OI) from OI data** | Put-Call Ratio calculated using OI values |
| 15 | **OI rollover near expiry** | OI shifts from near-month to next-month contracts |
| 16 | **OI concentration analysis** | High OI % at a strike = significant level |
| 17 | **FII OI tracking** | FII derivative OI published daily |
| 18 | **MWPL based on OI** | Market-wide position limits derived from OI |
| 19 | **OI available in bhavcopy** | End-of-day OI data in NSE F&O bhavcopy |
| 20 | **OI updates real-time** | NSE publishes OI continuously during market hours |

---

## 21. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 21.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **OI Values (All Strikes/Expiries)** | Real-time | NSE option chain |
| **OI Change Values** | Daily | NSE option chain |
| **Total Market OI** | Real-time | NSE F&O market data |
| **FII OI Data** | Daily (one-day lag) | NSE F&O market data |
| **MWPL (Market-Wide Position Limit)** | Periodic (SEBI review) | NSE/SEBI circulars |
| **Position Limit Percentages** | Periodic (SEBI review) | SEBI circulars |
| **Highest OI Strikes** | Real-time (changes intraday) | NSE option chain |
| **Max Pain Level** | Real-time (derived from OI) | Calculated from option chain |
| **PCR (OI)** | Real-time | Calculated from option chain |
| **OI Rollover %** | Monthly (near expiry) | Calculated from OI data |
| **FII Long-Short Ratio** | Daily | NSE F&O market data |
| **Available Underlyings** | Periodic (SEBI approval) | NSE F&O page |

### 21.2 Instructions for Verification

1. **Current OI Data**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select the desired underlying.
2. **FII OI Data**: Available at [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) → FII Derivatives Statistics.
3. **Historical OI Data**: Download from NSE historical data page or F&O bhavcopy.
4. **Position Limits**: Check SEBI circulars at [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars).
5. **Total Market OI**: Available on NSE F&O market data page (aggregate across all underlyings).

### 21.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **MWPL Framework** | SEBI may revise position limit methodology |
| **OI Reporting Standards** | NSE may change OI reporting format or frequency |
| **New Underlyings** | Additional indices/stocks may receive F&O approval |
| **Expiry Day Changes** | SEBI has discussed changing expiry day for risk management |
| **FII OI Reporting** | SEBI may change FII disclosure requirements |
| **Data Feed Changes** | NSE may update API endpoints or data format |

---

## 22. Official Resources

### 22.1 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time OI per strike |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | F&O segment data, OI, volumes |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical OI data downloads |
| **NSE F&O Bhavcopy** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | End-of-day OI bhavcopy (CSV) |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | Official circulars (position limits, margining) |

### 22.2 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |

### 22.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | Position limits, margin rules |

### 22.4 Data and Analytics

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Data Vendors** | [https://www.nseindia.com/market-data/data-vendors](https://www.nseindia.com/market-data/data-vendors) | Authorised data vendor list |
| **NSE FII Derivatives Stats** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | FII OI data |

---

## 23. Cross References

### 23.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism, F&O segment |
| **NIFTY.md** | `knowledge_base/indian_market/NIFTY.md` | Nifty index family, derivative products |
| **BANKNIFTY.md** | `knowledge_base/indian_market/BANKNIFTY.md` | Bank Nifty index, OI characteristics |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure, all OI fields |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 23.2 Book-Based Concepts (Options Theory)

For the theoretical foundations underlying OI analysis, refer to:

| Book | Applies To |
|------|------------|
| **Natenberg** (Option Volatility & Pricing) | OI and market dynamics, position concentration |
| **Sinclair OTP** (Option Trading) | OI analysis for trade structuring |
| **Sinclair PO** (Positional Option Trading) | Position sizing, OI-based trade management |
| **Sinclair VT** (Volatility Trading) | OI and volatility regime analysis |
| **Murphy** (Technical Analysis of Financial Markets) | OI as a technical indicator, volume-OI relationships |

### 23.3 Key Connections to Existing Concepts

| Existing Concept | OI Context |
|-----------------|------------|
| **Implied Volatility (VOL-001)** | OI concentration at strikes influences IV skew |
| **Option Pricing (CPT-001)** | OI reflects market participation in pricing |
| **Open Interest (MKT-010)** | Core subject of this document |
| **Put-Call Ratio (MKT-011)** | PCR calculated directly from OI data |
| **Max Pain (MKT-012)** | Max Pain derived from OI distribution |
| **Delta Hedging (STR-020)** | OI concentration affects hedging pressure at strikes |
| **Volatility Skew (VOL-004)** | OI distribution relates to skew shape |
| **Time Decay / Theta (GRK-004)** | OI behaviour near expiry related to theta decay |
| **Position Sizing (RSK-010)** | OI-based position limits constrain sizing |
| **Risk Management (RSK)** | OI analysis for identifying risk levels |

### 23.4 Key Connections to Automation

| Automation Context | Relevance |
|--------------------|-----------|
| **OI Data Feed** | Real-time OI data for automated systems |
| **OI-Based Alerts** | Automated alerts for significant OI changes |
| **Strategy Automation** | OI-based entry/exit rules for trading algorithms |
| **Risk Monitoring** | Automated tracking of OI concentration and position limits |

---

## 24. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Open Interest document.

### High Priority Keywords

```
open interest, oi, open interest analysis, oi analysis, oi interpretation,
oi volume difference, oi vs volume, oi price correlation, oi trend confirmation,
oi build up, oi unwinding, oi change, change in open interest, oi increase, oi decrease,
oi concentration, high oi strikes, oi support resistance, put oi support, call oi resistance,
oi futures, oi options, index oi, stock oi, nifty oi, bank nifty oi,
oi rollover, rollover percentage, oi rollover analysis, oi rollover cost,
max pain, max pain from oi, put call ratio, pcr from oi, oi based pcr,
fii oi, fii derivatives, fii long short ratio, institutional oi,
market wide position limit, mwpl, position limit oi
```

### Medium Priority Keywords

```
oi calculation, how oi changes, oi transaction types, new buyer new seller,
oi data sources, nse option chain oi, nse f&o bhavcopy oi, oi csv data,
oi concentration percentage, oi concentration threshold, top oi strikes,
oi build up patterns, progressive build up, oi spiking, oi shift,
oi unwinding patterns, oi divergence, bullish divergence, bearish divergence,
oi change categories, oi change percentage, significant oi change,
oi support levels, oi resistance levels, oi pivot zone, oi cluster,
oi rollover timeline, rollover near expiry, basis rollover cost,
fii index futures oi, fii index options oi, fii stock futures oi,
retail oi, institutional oi, participant oi analysis
```

### Low Priority (Contextual)

```
oi history, nse oi history, oi analysis origin, oi milestone timeline,
oi fundamentals, oi for beginners, oi trading strategies,
oi breakout confirmation, oi reversal identification, oi exhaustion,
oi based trade setups, oi support bounce, oi resistance rejection,
oi analysis checklist, oi for intraday, oi for positional trading,
oi for expiry day, oi weekly expiry, oi monthly expiry,
oi quarterly expiry, oi far month, nse bhavcopy oi columns,
sebi oi guidelines, oi manipulation, oi surveillance,
oi data vendors, bloomberg oi, reuters oi, tradingview oi
```

---

## 25. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | OPENINTEREST-REF-v1.0 |
| **Title** | Open Interest (OI) — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Primary Source** | [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — option chain and F&O data) |
| **Supporting Sources** | [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI) |
| **Source Authority** | NSE Limited (primary); SEBI (regulatory) |
| **Last Reviewed** | 2026-07-17 |
| **Review Cycle** | 6 months (or earlier when significant regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Market Analysis / Derivatives / Sentiment Indicators |
| **Preceding Documents** | NSE.md, NIFTY.md, BANKNIFTY.md, OPTION_CHAIN.md (knowledge_base/indian_market/) |
| **Successor Documents** | None planned |

---

## 26. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-17 | AI Trading KB | Initial creation. All sections populated from NSE, Nifty Indices, and SEBI official sources. |

---

## 27. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All OI data, position limits, regulatory frameworks, and market parameters are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current OI data, position limits, and regulatory rules from the **official NSE website** and **SEBI circulars** before trading.
> 5. OI analysis is an **analytical tool**, not a guaranteed predictive indicator. It should be used in conjunction with other analysis methods.
> 6. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.

---

## Appendix A: OI — Quick Reference Table

### OI-Price-Volume Interpretation Matrix

| Price | OI | Volume | Interpretation |
|-------|-----|--------|----------------|
| ↑ | ↑ | ↑ | Strong uptrend — new longs |
| ↑ | ↓ | ↑ | Weak uptrend — shorts covering |
| ↓ | ↑ | ↑ | Strong downtrend — new shorts |
| ↓ | ↓ | ↑ | Weak downtrend — longs liquidating |
| ↔ | ↑ | ↓ | Accumulation/distribution |
| ↔ | ↓ | ↓ | Indecision |

### OI Concentration Thresholds

| OI Concentration % | Classification | Significance |
|-------------------|----------------|--------------|
| > 10% | Very High | Major support/resistance |
| 5–10% | High | Notable level |
| 2–5% | Moderate | Normal distribution |
| < 2% | Low | Minimal interest |

### OI Rollover Interpretation

| Rollover % | Interpretation |
|------------|----------------|
| > 80% | High conviction — trend continues |
| 60–80% | Moderate — normal rollover |
| 40–60% | Low — positions closing |
| < 40% | Very low — trend exhaustion |

### Key OI Ratios

| Ratio | Formula | Purpose |
|-------|---------|---------|
| **PCR (OI)** | Total Put OI / Total Call OI | Sentiment indicator |
| **OI Concentration %** | OI at Strike / Total OI × 100 | Key level identification |
| **OI Change %** | (OI Today − OI Yesterday) / OI Yesterday × 100 | Flow intensity |
| **Rollover %** | OI Next Month / OI Near Month × 100 | Trend conviction |
| **Volume / OI Ratio** | Volume / OI | Position turnover |

---

## Appendix B: OI Data Resource Links

| Resource | URL |
|----------|-----|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) |

---

> _End of OPEN_INTEREST.md — Open Interest (OI) Reference Document_