# Put-Call Ratio (PCR) — Reference Document

> **Purpose:** Authoritative reference on the Put-Call Ratio (PCR), its calculation methodology, interpretation, and applications for market sentiment analysis, trading, and risk management — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — Option Chain)
> **Supporting Sources:** [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), [https://www.theocc.com](https://www.theocc.com) (OCC — reference methodology)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-18

---

## Table of Contents

1. [Overview](#1-overview)
2. [History of Put-Call Ratio](#2-history-of-put-call-ratio)
3. [Purpose and Objectives](#3-purpose-and-objectives)
4. [Put-Call Ratio Calculation Methodology](#4-put-call-ratio-calculation-methodology)
5. [Types of PCR](#5-types-of-pcr)
6. [Formula](#6-formula)
7. [Data Inputs and Sources](#7-data-inputs-and-sources)
8. [PCR Interpretation](#8-pcr-interpretation)
9. [PCR Ranges and Market Sentiment](#9-pcr-ranges-and-market-sentiment)
10. [PCR vs. Market Trend](#10-pcr-vs-market-trend)
11. [PCR vs. India VIX](#11-pcr-vs-india-vix)
12. [PCR vs. Open Interest](#12-pcr-vs-open-interest)
13. [PCR vs. Max Pain](#13-pcr-vs-max-pain)
14. [PCR vs. Option Chain Analysis](#14-pcr-vs-option-chain-analysis)
15. [Institutional vs. Retail Behaviour](#15-institutional-vs-retail-behaviour)
16. [Intraday PCR](#16-intraday-pcr)
17. [Positional PCR](#17-positional-pcr)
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
| **Full Name** | Put-Call Ratio |
| **Common Abbreviation** | PCR |
| **Type** | Market Sentiment Indicator |
| **Category** | Options Market Derivative Indicator |
| **Calculation Basis** | Open Interest (OI) and/or Trading Volume |
| **Primary Market** | NSE India — Futures & Options Segment |
| **Data Source** | NSE Option Chain ([https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain)) |
| **Calculation Frequency** | Real-time (intraday), End-of-day (EOD), Historical |
| **Expressed As** | Ratio (decimal) or Percentage |
| **Interpretation Horizon** | Short-term to Medium-term (intraday to weeks) |

The **Put-Call Ratio (PCR)** is a widely followed market sentiment indicator that measures the relative trading activity or open interest of put options versus call options. It is calculated by dividing the total number of put options by the total number of call options for a given underlying instrument, index, or the entire market.

PCR is based on the principle that market participants buy puts to hedge against downside risk or speculate on a decline, and buy calls to speculate on an upside move or express bullish sentiment. By analysing the ratio of puts to calls, traders and analysts can gauge the prevailing market sentiment — whether it is bullish, bearish, or neutral — and identify potential turning points when sentiment reaches extreme levels.

### Key Characteristics (Stable Concepts)

- **Sentiment indicator**: PCR measures the relative demand for puts versus calls, reflecting market participants' collective bias.
- **Contrarian nature**: Extreme PCR values often signal market turning points — very high PCR (excessive puts) can indicate a market bottom; very low PCR (excessive calls) can indicate a market top.
- **Two primary types**: Open Interest PCR (OI-PCR) and Volume PCR (V-PCR), each providing different insights.
- **Not a directional predictor**: PCR indicates sentiment, not guaranteed price direction. It must be used in conjunction with other analysis.
- **Context-dependent**: Interpretation varies by market regime (trending vs. rangebound), time to expiry, and underlying instrument.
- **Applicable across instruments**: Can be calculated for individual stocks, indices, or the entire market.
- **Real-time availability**: PCR can be calculated in real-time using live option chain data from NSE.
- **Mean-reverting tendency**: PCR tends to revert to its historical average range over time.

### Importance in Trading

| Aspect | Significance |
|--------|-------------|
| **Market Sentiment** | Indicates whether the market is bullish, bearish, or neutral |
| **Contrarian Signals** | Extreme PCR values can identify potential market tops and bottoms |
| **Trend Confirmation** | PCR trends can confirm or contradict prevailing price trends |
| **Risk Assessment** | High put activity may indicate hedging demand and perceived downside risk |
| **Expiry Dynamics** | PCR behaviour near expiry provides insights into pinning and max pain |
| **Institutional Activity** | PCR can help distinguish between retail and institutional positioning |
| **Volatility Context** | PCR combined with India VIX provides a comprehensive sentiment picture |

---

## 2. History of Put-Call Ratio

### 2.1 Origin and Evolution

| Year | Milestone |
|------|-----------|
| **1960s–1970s** | Put-Call Ratio concept emerges alongside the growth of the listed options market in the United States |
| **1973** | Chicago Board Options Exchange (CBOE) launches — first organised options exchange; PCR gains prominence as a sentiment indicator |
| **1980s** | CBOE begins publishing the Equity Put-Call Ratio and Index Put-Call Ratio as official market data |
| **1990s** | PCR becomes a standard tool for technical analysts and market timers; widely referenced in financial media |
| **2000** | NSE introduces index options (Nifty 50 options) — PCR becomes applicable to Indian markets |
| **2001** | NSE introduces stock options — PCR expands to individual securities |
| **2008** | Global financial crisis highlights the value of PCR as a fear/euphoria gauge |
| **2010s** | High-frequency trading and algorithmic trading increase the speed and granularity of PCR analysis |
| **2017** | NSE introduces weekly index options — PCR analysis becomes more granular with weekly expiry data |
| **2020** | COVID-19 crash demonstrates extreme PCR readings (very high put activity) at market bottoms |
| **2024–2026** | PCR is widely used by Indian retail and institutional traders; integrated into trading platforms and analytical tools |

### 2.2 Historical Significance

- The Put-Call Ratio was one of the earliest options-based sentiment indicators developed for the US options market.
- Martin Zweig, a prominent market analyst, popularised the contrarian interpretation of PCR in the 1980s and 1990s.
- The CBOE publishes multiple PCR variants: Equity PCR, Index PCR, Total Market PCR, and ETF PCR.
- In India, PCR gained prominence after the introduction of weekly index options, which significantly increased options trading volumes.
- During the COVID-19 crash (March 2020), the Nifty PCR spiked to extreme levels, correctly signalling a capitulation bottom.
- PCR is now a standard feature on all major Indian trading platforms (Zerodha, ICICI Direct, HDFC Securities, etc.).

---

## 3. Purpose and Objectives

### 3.1 Core Objectives

| Objective | Description |
|-----------|-------------|
| **Sentiment Measurement** | Quantify the relative demand for puts versus calls to gauge market sentiment |
| **Contrarian Signal Generation** | Identify extreme sentiment conditions that may precede market reversals |
| **Trend Confirmation** | Validate or challenge prevailing price trends using options market activity |
| **Risk Assessment** | Monitor hedging activity (put buying) as a proxy for perceived downside risk |
| **Expiry Analysis** | Understand positioning dynamics as expiry approaches |
| **Market Timing** | Provide inputs for entry and exit decisions based on sentiment extremes |
| **Institutional Flow Detection** | Identify potential institutional activity through unusual PCR movements |

### 3.2 Use Cases

| Use Case | Description |
|----------|-------------|
| **Swing Trading** | Identify sentiment extremes for swing entry/exit points |
| **Positional Trading** | Use PCR trends to confirm or challenge multi-day/weeks positions |
| **Expiry Trading** | Analyse PCR near expiry for pinning and max pain dynamics |
| **Intraday Trading** | Monitor volume PCR for real-time sentiment shifts |
| **Options Selling** | Assess whether option premiums are inflated due to extreme sentiment |
| **Options Buying** | Identify periods of low put demand (cheap puts) for hedging |
| **Portfolio Hedging** | Gauge hedging demand to determine cost/benefit of portfolio protection |
| **Risk Management** | Use PCR extremes as warning signals for position size reduction |

---

## 4. Put-Call Ratio Calculation Methodology

### 4.1 Core Principle

The Put-Call Ratio is calculated by dividing the total put option activity (or open interest) by the total call option activity (or open interest) for a given underlying instrument, index, or market segment.

### 4.2 Calculation Overview

```
Step 1: Identify the underlying instrument (index, stock, or market-wide)
    ↓
Step 2: Select the data type (Open Interest or Volume)
    ↓
Step 3: Aggregate all put option data across all strikes and expiries
    ↓
Step 4: Aggregate all call option data across all strikes and expiries
    ↓
Step 5: Divide total puts by total calls → PCR value
    ↓
Step 6: Interpret the ratio in the context of historical ranges and market conditions
```

### 4.3 Calculation Frequency

| Frequency | Description | Use Case |
|-----------|-------------|----------|
| **Real-time (Intraday)** | Calculated continuously as new trades/orders occur | Intraday trading, real-time sentiment |
| **End-of-Day (EOD)** | Calculated at market close using closing OI/volume | Positional analysis, daily sentiment |
| **Weekly** | Calculated at weekly expiry | Weekly sentiment assessment |
| **Monthly** | Calculated at monthly expiry | Monthly sentiment assessment |
| **Rolling Average** | Moving average of PCR over N days | Trend identification, smoothing noise |

### 4.4 Aggregation Methods

| Method | Description | Example |
|--------|-------------|---------|
| **All Expiries Combined** | Sum of puts/calls across all available expiry dates | Total market PCR |
| **Single Expiry** | Puts/calls for a specific expiry only | Current weekly expiry PCR |
| **Near-Term Only** | Puts/calls for the nearest expiry | Short-term sentiment |
| **All Strikes** | Puts/calls across all strike prices | Broad market PCR |
| **OTM Only** | Only out-of-the-money puts and calls | Tail risk sentiment |
| **ATM Only** | Only at-the-money strikes | Immediate-term sentiment |

---

## 5. Types of PCR

### 5.1 Open Interest PCR (OI-PCR)

| Field | Value |
|-------|-------|
| **Full Name** | Open Interest Put-Call Ratio |
| **Abbreviation** | OI-PCR |
| **Data Source** | Open Interest (outstanding contracts) |
| **Time Horizon** | Medium-term (days to weeks) |
| **Primary Use** | Positioning analysis, sentiment trend |
| **Interpretation** | Reflects the aggregate positioning of all market participants |

**OI-PCR** measures the ratio of total put open interest to total call open interest. It represents the collective positioning of all market participants who have not yet closed their positions. OI-PCR is a **slower, more stable** indicator compared to Volume PCR, as open interest changes only when new positions are opened or existing positions are closed.

**Key Characteristics:**

- Reflects **aggregate market positioning** rather than flow.
- Changes **gradually** as positions are built or unwound.
- More reliable for **medium-term sentiment** analysis.
- Less susceptible to **intraday noise** and speculative flurries.
- Useful for identifying **support and resistance zones** (high OI strikes).

### 5.2 Volume PCR (V-PCR)

| Field | Value |
|-------|-------|
| **Full Name** | Volume Put-Call Ratio |
| **Abbreviation** | V-PCR |
| **Data Source** | Trading Volume (contracts traded) |
| **Time Horizon** | Short-term (intraday to days) |
| **Primary Use** | Real-time sentiment, flow analysis |
| **Interpretation** | Reflects the current trading activity and flow |

**Volume PCR** measures the ratio of total put volume to total call volume over a specific period (typically the current trading session). It represents the **flow** of trading activity — the relative number of put contracts versus call contracts being traded.

**Key Characteristics:**

- Reflects **current trading flow** rather than accumulated positioning.
- Changes **rapidly** with market activity.
- More useful for **intraday and short-term** sentiment analysis.
- More susceptible to **noise** and speculative activity.
- Can spike sharply during **news events** or market dislocations.

### 5.3 Comparison: OI-PCR vs. Volume PCR

| Aspect | OI-PCR | Volume PCR |
|--------|--------|------------|
| **Data Type** | Stock (open interest) | Flow (volume) |
| **Speed** | Slow-changing | Fast-changing |
| **Noise Level** | Low | Moderate to High |
| **Time Horizon** | Medium-term (days–weeks) | Short-term (intraday–days) |
| **Primary Signal** | Positioning | Activity |
| **Reliability** | Higher (less noise) | Lower (more noise) |
| **Best Use** | Trend confirmation, support/resistance | Real-time sentiment, momentum |
| **Expiry Impact** | Declines near expiry (positions closed) | Spikes near expiry (rollover, closing) |

### 5.4 Strike-Wise PCR

Strike-wise PCR analyses the put-call ratio at **individual strike prices** rather than aggregating across all strikes. This provides granular insight into which specific strikes have concentrated put or call activity.

| Application | Description |
|-------------|-------------|
| **Support Identification** | Strikes with high put OI (high PCR) act as strong support levels |
| **Resistance Identification** | Strikes with high call OI (low PCR) act as strong resistance levels |
| **Max Pain Analysis** | Strike-wise PCR helps identify the max pain strike |
| **Pin Risk Assessment** | High PCR at a specific strike increases the likelihood of pinning |
| **Whale Detection** | Unusually high PCR at a distant strike may indicate large institutional positioning |

### 5.5 Index PCR

| Field | Value |
|-------|-------|
| **Definition** | PCR calculated using options on a specific index (e.g., Nifty 50, Bank Nifty) |
| **Data Source** | Index option chain |
| **Interpretation** | Reflects sentiment on the broader market or sector |
| **Liquidity** | High (index options are the most liquid) |
| **Reliability** | High (due to high liquidity and participation) |

### 5.6 Stock PCR

| Field | Value |
|-------|-------|
| **Definition** | PCR calculated using options on an individual stock |
| **Data Source** | Stock option chain |
| **Interpretation** | Reflects sentiment on a specific company |
| **Liquidity** | Variable (depends on the stock) |
| **Reliability** | Moderate (lower liquidity = more noise) |

### 5.7 Expiry-Wise PCR

Expiry-wise PCR calculates the ratio for a **specific expiry date** (e.g., current weekly expiry, next monthly expiry). This helps traders understand positioning for a particular expiration cycle.

| Expiry Type | PCR Characteristics |
|-------------|---------------------|
| **Current Weekly** | Most active; reflects near-term sentiment; OI declines as expiry approaches |
| **Next Weekly** | Building positions for the following week; less OI |
| **Current Monthly** | Reflects month-end positioning; higher OI than weekly |
| **Far Month** | Lower OI; reflects longer-term views; less sentiment impact |

### 5.8 Overall Market PCR

| Field | Value |
|-------|-------|
| **Definition** | PCR calculated across all available options (all indices, all stocks) |
| **Data Source** | Entire NSE F&O segment |
| **Interpretation** | Reflects overall market sentiment |
| **Liquidity** | Very high (aggregate of all instruments) |
| **Reliability** | High (broad-based, diversified) |

---

## 6. Formula

### 6.1 Open Interest PCR (OI-PCR)

```
OI-PCR = Total Put Open Interest
         ------------------------
         Total Call Open Interest

Where:
  Total Put Open Interest  = Sum of OI of all put options (all strikes, all expiries)
  Total Call Open Interest = Sum of OI of all call options (all strikes, all expiries)
```

### 6.2 Volume PCR (V-PCR)

```
V-PCR = Total Put Volume
        ----------------
        Total Call Volume

Where:
  Total Put Volume  = Sum of volume of all put options traded (all strikes, all expiries)
  Total Call Volume = Sum of volume of all call options traded (all strikes, all expiries)
```

### 6.3 Strike-Wise PCR

```
Strike PCR (K) = Put OI at Strike K
                 ------------------
                 Call OI at Strike K

Where:
  K = Specific strike price
  Put OI at Strike K  = Open interest of put options at strike K
  Call OI at Strike K = Open interest of call options at strike K
```

### 6.4 Expiry-Wise PCR

```
Expiry PCR (E) = Total Put OI for Expiry E
                 -------------------------
                 Total Call OI for Expiry E

Where:
  E = Specific expiry date
  Total Put OI for Expiry E  = Sum of put OI across all strikes for expiry E
  Total Call OI for Expiry E = Sum of call OI across all strikes for expiry E
```

### 6.5 Rolling Average PCR

```
PCR_MA(N) = (PCR_T + PCR_{T-1} + ... + PCR_{T-N+1}) / N

Where:
  N = Number of periods in the moving average
  PCR_T = PCR value at time T
```

### 6.6 PCR Percentage

PCR can also be expressed as a percentage:

```
PCR (%) = (Total Put OI / Total Call OI) × 100

Example:
  PCR = 0.85 → PCR (%) = 85%
  PCR = 1.20 → PCR (%) = 120%
```

### 6.7 Formula Insights

| Insight | Implication |
|---------|-------------|
| **Ratio, not absolute** | PCR is a relative measure; absolute OI/volume values matter for context |
| **Asymmetric range** | PCR can range from 0 (no puts) to infinity (no calls); practical range is ~0.3 to ~3.0 |
| **Neutral baseline** | PCR = 1.0 means equal puts and calls; but true neutral varies by market and instrument |
| **Logarithmic interpretation** | A move from 0.5 to 0.6 (+20%) is not equivalent to a move from 1.5 to 1.6 (+6.7%) |
| **Denominator sensitivity** | Low call OI/volume can cause PCR to spike artificially |

---

## 7. Data Inputs and Sources

### 7.1 Primary Data Inputs

| Input | Source | Description |
|-------|--------|-------------|
| **Put Open Interest** | NSE Option Chain | Total outstanding put contracts for the selected underlying/expiry |
| **Call Open Interest** | NSE Option Chain | Total outstanding call contracts for the selected underlying/expiry |
| **Put Volume** | NSE Option Chain | Total put contracts traded in the current session |
| **Call Volume** | NSE Option Chain | Total call contracts traded in the current session |
| **Strike Prices** | NSE Option Chain | All available strike prices for the selected underlying |
| **Expiry Dates** | NSE Derivative Market | All available expiry dates for the selected underlying |

### 7.2 Data Sources by Instrument

| Instrument | Data Source URL | Data Available |
|------------|-----------------|----------------|
| **Nifty 50 Options** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | OI, Volume, LTP, IV, Greeks |
| **Bank Nifty Options** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | OI, Volume, LTP, IV, Greeks |
| **Nifty Financial Services Options** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | OI, Volume, LTP, IV, Greeks |
| **Nifty Midcap Select Options** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | OI, Volume, LTP, IV, Greeks |
| **Stock Options** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | OI, Volume, LTP, IV, Greeks |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | Aggregate OI and volume data |

### 7.3 Data Quality Considerations

| Factor | Impact on PCR |
|--------|---------------|
| **Option Liquidity** | Illiquid options may have stale OI/volume data, distorting PCR |
| **Bid-Ask Spread** | Wide spreads may indicate unreliable pricing but do not directly affect OI/volume PCR |
| **Expiry Day** | OI declines sharply on expiry day as positions are closed; PCR may become volatile |
| **New Series** | On the Monday after expiry, new series have low OI; PCR may be less meaningful |
| **Corporate Actions** | Stock options may have adjusted strikes; PCR calculation must use adjusted data |
| **Data Feed Latency** | Real-time PCR may lag actual market activity depending on data feed speed |

### 7.4 Data Aggregation Rules

| Rule | Description |
|------|-------------|
| **All strikes included** | PCR typically includes all available strikes for the selected underlying |
| **All expiries included** | Unless specified otherwise, PCR includes all available expiry dates |
| **ITM vs. OTM** | Some analysts calculate PCR using only OTM options (more sentiment-relevant) |
| **Exclude illiquid strikes** | Strikes with zero OI or volume may be excluded to avoid distortion |
| **Adjust for splits/dividends** | Stock option strikes may be adjusted; PCR calculation must use adjusted data |

---

## 8. PCR Interpretation

### 8.1 Core Interpretation Framework

| PCR Range | Sentiment | Contrarian Signal |
|-----------|-----------|-------------------|
| **< 0.50** | Extremely Bullish (excessive calls) | **Bearish** — market may be overbought; top may be near |
| **0.50 – 0.70** | Bullish (more calls than puts) | Cautious — trend may be extended |
| **0.70 – 1.00** | Neutral to Slightly Bullish | Neutral — no strong contrarian signal |
| **1.00 – 1.30** | Neutral to Slightly Bearish | Neutral — no strong contrarian signal |
| **1.30 – 1.50** | Bearish (more puts than calls) | Cautious — trend may be extended |
| **> 1.50** | Extremely Bearish (excessive puts) | **Bullish** — market may be oversold; bottom may be near |

> **Important Note:** These ranges are **indicative** and vary by market, instrument, and time period. The neutral PCR for Nifty 50 may differ from Bank Nifty or individual stocks. Always calibrate to historical ranges.

### 8.2 Contrarian Interpretation

The contrarian interpretation of PCR is one of its most powerful applications. The logic is:

- When **everyone is bearish** (high PCR, excessive put buying), there may be few sellers left — the market may be near a bottom.
- When **everyone is bullish** (low PCR, excessive call buying), there may be few buyers left — the market may be near a top.

```
Extreme Optimism (Low PCR)          Extreme Pessimism (High PCR)
        ↓                                      ↓
    Market Top ←──────────────────────────────→ Market Bottom
        ↑                                      ↑
    Sell Signal                            Buy Signal
   (Contrarian)                          (Contrarian)
```

### 8.3 PCR in Trending Markets

| Market Condition | PCR Behaviour | Interpretation |
|-----------------|---------------|----------------|
| **Strong Uptrend** | PCR remains low (< 0.70) | Consistent call buying; trend is strong |
| **Strong Uptrend (Exhaustion)** | PCR drops to extreme lows (< 0.40) | Euphoria; trend may be near exhaustion |
| **Strong Downtrend** | PCR remains high (> 1.30) | Consistent put buying/hedging; trend is strong |
| **Strong Downtrend (Capitulation)** | PCR spikes to extreme highs (> 2.00) | Panic; trend may be near exhaustion |
| **Trend Reversal (Up)** | PCR declines from high levels | Put unwinding; sentiment improving |
| **Trend Reversal (Down)** | PCR rises from low levels | Call unwinding; sentiment deteriorating |

### 8.4 PCR in Range-Bound Markets

| Market Condition | PCR Behaviour | Interpretation |
|-----------------|---------------|----------------|
| **Range-Bound (Neutral)** | PCR oscillates between 0.70–1.30 | No strong directional bias |
| **Range-Bound (Near Support)** | PCR rises towards upper range | Put buying near support; potential bounce |
| **Range-Bound (Near Resistance)** | PCR falls towards lower range | Call buying near resistance; potential rejection |
| **Range Expansion** | PCR breaks out of its range | Sentiment shift; potential trend initiation |

### 8.5 PCR Divergence

| Divergence Type | Price Action | PCR Action | Interpretation |
|-----------------|--------------|------------|----------------|
| **Bullish Divergence** | Price making lower lows | PCR making higher lows | Put activity increasing despite falling prices; potential bottom |
| **Bearish Divergence** | Price making higher highs | PCR making lower highs | Call activity increasing despite rising prices; potential top |
| **Hidden Bullish Divergence** | Price making higher lows | PCR making lower lows | Call activity increasing on pullbacks; trend continuation |
| **Hidden Bearish Divergence** | Price making lower highs | PCR making higher highs | Put activity increasing on rallies; trend continuation |

### 8.6 PCR Confirmation Techniques

| Technique | Description |
|-----------|-------------|
| **Trendline Analysis** | Draw trendlines on PCR to identify breaks and continuations |
| **Moving Average Crossover** | Use short-term PCR MA crossing long-term PCR MA as signal |
| **Multiple Timeframe Analysis** | Confirm PCR signals across intraday, daily, and weekly timeframes |
| **Volume Confirmation** | High volume during PCR extreme increases signal reliability |
| **Price Action Confirmation** | Wait for price action to confirm PCR signal (e.g., price rejection at support) |
| **India VIX Correlation** | Check if VIX confirms the PCR signal (e.g., high PCR + high VIX = stronger bottom signal) |

---

## 9. PCR Ranges and Market Sentiment

### 9.1 PCR Range Classification

| Category | OI-PCR Range | Volume PCR Range | Sentiment | Market Stage |
|----------|--------------|------------------|-----------|--------------|
| **Very Low** | < 0.40 | < 0.50 | Extreme Bullishness / Euphoria | Market top (contrarian sell) |
| **Low** | 0.40 – 0.70 | 0.50 – 0.80 | Bullish / Optimism | Uptrend in progress |
| **Neutral** | 0.70 – 1.30 | 0.80 – 1.20 | Neutral / Balanced | Range-bound or mild trend |
| **High** | 1.30 – 1.70 | 1.20 – 1.50 | Bearish / Pessimism | Downtrend in progress |
| **Very High** | > 1.70 | > 1.50 | Extreme Bearishness / Fear | Market bottom (contrarian buy) |

> **Note:** These ranges are **indicative** and should be calibrated to the specific instrument and market regime. Nifty 50 PCR ranges may differ from Bank Nifty or individual stock PCR ranges.

### 9.2 PCR Range by Instrument (Indicative)

| Instrument | Typical Neutral Range | Typical Low (Bullish) | Typical High (Bearish) | Extreme Low | Extreme High |
|------------|----------------------|----------------------|----------------------|-------------|--------------|
| **Nifty 50** | 0.70 – 1.20 | < 0.60 | > 1.40 | < 0.40 | > 1.80 |
| **Bank Nifty** | 0.60 – 1.10 | < 0.50 | > 1.30 | < 0.35 | > 1.60 |
| **Nifty Financial Services** | 0.65 – 1.15 | < 0.55 | > 1.35 | < 0.38 | > 1.70 |
| **Nifty Midcap Select** | 0.60 – 1.00 | < 0.50 | > 1.20 | < 0.35 | > 1.50 |
| **Individual Stocks** | 0.50 – 1.00 | < 0.40 | > 1.20 | < 0.30 | > 1.50 |

### 9.3 PCR and Market Sentiment Matrix

| PCR Level | Market Sentiment | Typical Price Action | Strategy Implication |
|-----------|-----------------|---------------------|---------------------|
| **Very Low** | Euphoria / Greed | Strong uptrend, possibly overextended | Reduce longs; consider hedging; prepare for reversal |
| **Low** | Confidence / Optimism | Healthy uptrend | Maintain longs; trend-following strategies |
| **Neutral** | Indifference / Balance | Range-bound or mild trend | Neutral strategies; iron condors; wait for breakout |
| **High** | Fear / Pessimism | Healthy downtrend | Maintain shorts; put hedging; defensive positioning |
| **Very High** | Panic / Capitulation | Sharp decline, possibly oversold | Cover shorts; consider long entry; prepare for reversal |

### 9.4 PCR and Market Regimes

| Market Regime | Typical PCR Behaviour | Trading Approach |
|---------------|----------------------|------------------|
| **Bull Market (Low Vol)** | PCR oscillates in low range (0.40–0.80) | Buy dips; PCR extremes less reliable |
| **Bull Market (High Vol)** | PCR oscillates in wider range (0.50–1.20) | Buy PCR spikes; sell PCR declines |
| **Bear Market (Low Vol)** | PCR oscillates in high range (1.00–1.50) | Sell rallies; PCR extremes less reliable |
| **Bear Market (High Vol)** | PCR oscillates in very wide range (0.80–2.00+) | Sell PCR spikes (contrarian buy); buy PCR declines (contrarian sell) |
| **Transition (Bull to Bear)** | PCR rises from low to high range | PCR confirms trend change |
| **Transition (Bear to Bull)** | PCR declines from high to low range | PCR confirms trend change |

---

## 10. PCR vs. Market Trend

### 10.1 PCR and Price Action Relationship

| Price Action | PCR Action | Interpretation | Reliability |
|-------------|------------|----------------|-------------|
| **Price ↑, PCR ↑** | Price rising, put activity increasing | Bearish divergence — weakness beneath the surface | High |
| **Price ↑, PCR ↓** | Price rising, call activity increasing | Bullish confirmation — strong uptrend | High |
| **Price ↑, PCR Stable** | Price rising, PCR unchanged | Trend intact; no sentiment shift | Moderate |
| **Price ↓, PCR ↑** | Price falling, put activity increasing | Bearish confirmation — strong downtrend | High |
| **Price ↓, PCR ↓** | Price falling, call activity increasing | Bullish divergence — strength beneath the surface | High |
| **Price ↓, PCR Stable** | Price falling, PCR unchanged | Trend intact; no sentiment shift | Moderate |
| **Price Rangebound, PCR ↑** | Price flat, put activity increasing | Distribution — potential downside breakout | Moderate |
| **Price Rangebound, PCR ↓** | Price flat, call activity increasing | Accumulation — potential upside breakout | Moderate |

### 10.2 PCR Trend Analysis

| PCR Trend | Interpretation | Trading Implication |
|-----------|----------------|---------------------|
| **Rising PCR** | Increasing put activity relative to calls | Bearish sentiment; potential downside |
| **Falling PCR** | Increasing call activity relative to puts | Bullish sentiment; potential upside |
| **PCR at High Plateau** | Sustained bearishness | May indicate prolonged downtrend or hedging |
| **PCR at Low Plateau** | Sustained bullishness | May indicate prolonged uptrend or euphoria |
| **PCR Breaking Higher** | Sentiment turning bearish | Potential trend reversal or acceleration |
| **PCR Breaking Lower** | Sentiment turning bullish | Potential trend reversal or acceleration |

### 10.3 PCR and Trend Strength

| Trend Strength | PCR Characteristic | Interpretation |
|----------------|-------------------|----------------|
| **Strong Trend** | PCR consistently in extreme zone | Trend has strong conviction |
| **Weak Trend** | PCR oscillates around neutral | Trend lacks conviction; potential reversal |
| **Accelerating Trend** | PCR moves further into extreme zone | Trend gaining momentum |
| **Decelerating Trend** | PCR moves back towards neutral | Trend losing momentum; potential reversal |
| **Trend Reversal** | PCR crosses from one extreme to the other | Sentiment shift confirmed |

### 10.4 PCR and Support/Resistance

| Concept | Description |
|---------|-------------|
| **PCR Support** | Level where PCR tends to stop falling (buyers step in) |
| **PCR Resistance** | Level where PCR tends to stop rising (sellers step in) |
| **PCR Breakout** | PCR moving beyond its historical range — signals regime change |
| **PCR and Price Support** | High put OI strikes (high strike PCR) act as price support |
| **PCR and Price Resistance** | High call OI strikes (low strike PCR) act as price resistance |

---

## 11. PCR vs. India VIX

### 11.1 Relationship Overview

| Aspect | PCR | India VIX | Combined Signal |
|--------|-----|-----------|-----------------|
| **What it measures** | Sentiment (bullish/bearish bias) | Expected volatility (fear/uncertainty) | Comprehensive market psychology |
| **Directional bias** | Yes (put vs. call preference) | No (volatility magnitude only) | PCR provides direction; VIX provides magnitude |
| **Time horizon** | Short to medium-term | 30-day forward | Multi-timeframe sentiment |
| **Primary driver** | Options positioning | Option implied volatility | Different dimensions of option market |

### 11.2 PCR and VIX Correlation Matrix

| PCR | India VIX | Combined Interpretation | Signal Strength |
|-----|-----------|------------------------|-----------------|
| **High** | **High** | Extreme fear — puts being bought aggressively; volatility spiking | **Strong bottom signal** (capitulation) |
| **High** | **Low** | Bearish sentiment but no fear — hedging without panic | Moderate bearish; less likely to reverse |
| **Low** | **High** | Bullish sentiment but high volatility — unusual; may indicate uncertainty | Caution — conflicting signals |
| **Low** | **Low** | Complacency — calls being bought; low expected volatility | **Strong top signal** (euphoria) |
| **Neutral** | **High** | No clear directional bias but elevated volatility | Range-bound with high uncertainty |
| **Neutral** | **Low** | No clear directional bias; low volatility | Range-bound with complacency |

### 11.3 PCR-VIX Divergence

| Divergence | PCR | VIX | Interpretation |
|------------|-----|-----|----------------|
| **Bullish Divergence** | Falling (becoming bullish) | Rising (fear increasing) | Market may be bottoming — fear is high but put activity declining |
| **Bearish Divergence** | Rising (becoming bearish) | Falling (complacency) | Market may be topping — complacency but put activity increasing |
| **Confirmation (Bearish)** | Rising | Rising | Confirmed bearish — fear and put buying both increasing |
| **Confirmation (Bullish)** | Falling | Falling | Confirmed bullish — confidence and call buying both increasing |

### 11.4 Practical Application

| Scenario | PCR | VIX | Action |
|----------|-----|-----|--------|
| **Market Bottom** | Very High (> 1.70) | Very High (> 35) | Contrarian buy; sell put spreads |
| **Market Top** | Very Low (< 0.40) | Very Low (< 12) | Contrarian sell; buy put protection |
| **Trending Down** | High (1.30–1.70) | High (25–35) | Maintain shorts; buy puts |
| **Trending Up** | Low (0.40–0.70) | Low (12–18) | Maintain longs; buy calls |
| **Uncertainty** | Neutral (0.70–1.30) | High (> 25) | Reduce position size; use defined-risk strategies |

---

## 12. PCR vs. Open Interest

### 12.1 Relationship Overview

| Aspect | PCR | Open Interest | Combined Insight |
|--------|-----|---------------|------------------|
| **Definition** | Ratio of puts to calls | Total outstanding contracts | PCR shows bias; OI shows participation |
| **Direction** | Sentiment bias | Participation level | High OI + extreme PCR = strong conviction |
| **Change Analysis** | PCR change = relative shift | OI change = new/closing positions | OI change × PCR change = flow analysis |

### 12.2 OI Change and PCR Change Matrix

| OI Change | PCR Change | Interpretation |
|-----------|------------|----------------|
| **OI ↑ (Overall)** | **PCR ↑** | New put positions being added; bearish flow |
| **OI ↑ (Overall)** | **PCR ↓** | New call positions being added; bullish flow |
| **OI ↓ (Overall)** | **PCR ↑** | Call positions being closed; relative bearish |
| **OI ↓ (Overall)** | **PCR ↓** | Put positions being closed; relative bullish |
| **OI ↑ (Puts only)** | **PCR ↑** | Aggressive put buying; bearish |
| **OI ↑ (Calls only)** | **PCR ↓** | Aggressive call buying; bullish |
| **OI ↓ (Puts only)** | **PCR ↓** | Put unwinding; bullish |
| **OI ↓ (Calls only)** | **PCR ↑** | Call unwinding; bearish |

### 12.3 OI Concentration and PCR

| OI Concentration | PCR Implication |
|------------------|-----------------|
| **High OI at a single put strike** | Strong support level; high strike PCR |
| **High OI at a single call strike** | Strong resistance level; low strike PCR |
| **High OI across many put strikes** | Broad-based hedging; bearish sentiment |
| **High OI across many call strikes** | Broad-based speculation; bullish sentiment |
| **OI building in OTM puts** | Tail risk hedging; fear of downside |
| **OI building in OTM calls** | Speculative upside bets; optimism |

### 12.4 OI-PCR vs. Volume-PCR Divergence

| OI-PCR | Volume-PCR | Interpretation |
|--------|------------|----------------|
| **High** | **Low** | Existing put positions are large but no new put buying; potential position unwinding |
| **Low** | **High** | Existing call positions are small but active call buying; sentiment improving |
| **High** | **High** | Large existing put positions + active put buying; strong bearish conviction |
| **Low** | **Low** | Small existing call positions + low call buying; weak bullish conviction |

---

## 13. PCR vs. Max Pain

### 13.1 Relationship Overview

| Aspect | PCR | Max Pain | Combined Insight |
|--------|-----|----------|------------------|
| **Definition** | Ratio of puts to calls | Strike where option buyers lose the most | PCR shows sentiment; Max Pain shows expected pinning |
| **Calculation** | Put OI / Call OI | Sum of (OI × moneyness) across strikes | Both derived from option chain OI data |
| **Primary Use** | Sentiment analysis | Expiry price prediction | PCR confirms/rejects Max Pain expectations |

### 13.2 PCR and Max Pain Interaction

| Scenario | PCR at Max Pain Strike | Interpretation |
|----------|------------------------|----------------|
| **High PCR at Max Pain** | Put OI >> Call OI at the max pain strike | Strong support at max pain; price likely to stay above |
| **Low PCR at Max Pain** | Call OI >> Put OI at the max pain strike | Strong resistance at max pain; price likely to stay below |
| **Balanced PCR at Max Pain** | Put OI ≈ Call OI at the max pain strike | Max pain is true equilibrium; price likely to pin |
| **PCR Extreme (Market-wide)** | Overall PCR is very high or very low | Max pain may be overridden by strong directional bias |

### 13.3 Strike-Wise PCR and Max Pain

```
Example — Nifty 50 Weekly Expiry

Strike    Put OI    Call OI    Strike PCR    Max Pain Contribution
------    -------   --------    ----------    --------------------
24200     1,20,000    8,00,000      0.15      Low (calls dominate)
24300     2,50,000    6,50,000      0.38      Low (calls dominate)
24400     4,00,000    5,00,000      0.80      Moderate (balanced)
24500     6,00,000    3,50,000      1.71      High (puts dominate) ← Max Pain likely here
24600     5,50,000    2,00,000      2.75      Very High (puts dominate)
24700     3,00,000    1,00,000      3.00      Very High (puts dominate)

Interpretation:
  - Max Pain is likely at 24500 (where total option buyer loss is minimised)
  - High PCR at 24500–24700 suggests strong put support below current levels
  - Low PCR at 24200–24300 suggests call resistance at lower levels
```

### 13.4 PCR and Max Pain Trading Strategies

| Strategy | PCR Condition | Max Pain Condition | Action |
|----------|---------------|-------------------|--------|
| **Expiry Pinning** | PCR balanced at max pain strike | Max pain is clear | Expect price to pin at max pain |
| **Support Bounce** | High PCR at a strike below current price | Max pain above current price | Buy near high-PCR support |
| **Resistance Rejection** | Low PCR at a strike above current price | Max pain below current price | Sell near low-PCR resistance |
| **PCR-Max Pain Divergence** | PCR extreme contradicts max pain | Max pain at a different level | Expect max pain to shift or be violated |

---

## 14. PCR vs. Option Chain Analysis

### 14.1 PCR in the Option Chain

The option chain is the primary data source for PCR calculation. Each row in the option chain represents a strike price, with columns for call and put data.

```
Standard Option Chain with PCR Columns:

Strike    Call OI    Call Vol    Call IV    Put OI    Put Vol    Put IV    Strike PCR    OI-PCR
------    -------    --------    -------    -------    -------    -------    ----------    ------
24200     8,00,000    1,20,000    14.5%     1,20,000     25,000    16.2%        0.15       0.15
24300     6,50,000      95,000    14.8%     2,50,000     45,000    16.5%        0.38       0.38
24400     5,00,000      80,000    15.2%     4,00,000     60,000    16.8%        0.80       0.80
24500     3,50,000      55,000    15.5%     6,00,000     85,000    17.2%        1.71       1.71
24600     2,00,000      35,000    15.8%     5,50,000     70,000    17.5%        2.75       2.75
24700     1,00,000      20,000    16.2%     3,00,000     40,000    18.0%        3.00       3.00
```

### 14.2 Option Chain PCR Analysis

| Analysis Type | Description |
|---------------|-------------|
| **Strike-wise PCR Profile** | Plot PCR across strikes to identify support/resistance levels |
| **PCR and IV Relationship** | High PCR strikes often have higher IV (put skew) |
| **PCR and OI Concentration** | Strikes with extreme PCR and high OI are significant levels |
| **PCR and Delta** | High PCR at low-delta strikes indicates tail risk hedging |
| **PCR and Theta** | Near expiry, PCR at OTM strikes may be less reliable (low premium) |

### 14.3 PCR and Implied Volatility

| Relationship | Description |
|--------------|-------------|
| **High PCR + High IV** | Put skew is steep; OTM puts are expensive; fear priced in |
| **Low PCR + Low IV** | Call skew is flat; options are cheap; complacency |
| **High PCR + Low IV** | Unusual — puts are in demand but IV is low; potential IV expansion |
| **Low PCR + High IV** | Unusual — calls are in demand but IV is high; potential IV contraction |

### 14.4 PCR and Option Greeks

| Greek | PCR Relationship |
|-------|------------------|
| **Delta** | High PCR strikes have negative delta (put-heavy); low PCR strikes have positive delta (call-heavy) |
| **Gamma** | Near ATM, high PCR indicates gamma on the put side; price may be pinned |
| **Theta** | High PCR (put-heavy) benefits from theta decay if market does not decline |
| **Vega** | High PCR (put-heavy) is long vega on the put side; benefits from IV increase |

---

## 15. Institutional vs. Retail Behaviour

### 15.1 PCR by Participant Type

| Participant | Typical PCR Behaviour | Interpretation |
|-------------|----------------------|----------------|
| **Institutional (FII/DII)** | Often buy puts for hedging; may sell calls for premium | Institutional put buying can inflate PCR without bearish conviction |
| **Retail** | Tend to buy calls in uptrends (low PCR); buy puts in downtrends (high PCR) | Retail PCR tends to be trend-following and often wrong at extremes |
| **Proprietary Traders** | More nuanced; may use complex strategies | Prop PCR may not reflect directional bias |
| **Market Makers** | Neutral — hedge their books; PCR impact is indirect | Market maker activity can distort PCR |

### 15.2 Retail vs. Institutional PCR Characteristics

| Aspect | Retail PCR | Institutional PCR |
|--------|------------|-------------------|
| **Directional Bias** | Trend-following (buy calls in uptrend, puts in downtrend) | Contrarian / hedging (buy puts in uptrend, sell calls in downtrend) |
| **Typical PCR Level** | Low in uptrends, high in downtrends | May be high in uptrends (hedging) |
| **Timing** | Often late — enters at extremes | Often early — positions ahead of moves |
| **Position Size** | Smaller (retail lots) | Larger (institutional blocks) |
| **Impact on PCR** | Significant due to volume | Significant due to OI (longer holding period) |
| **Reliability as Contrarian** | High — retail is often wrong at extremes | Low — institutional activity may be smart money |

### 15.3 Identifying Institutional Activity via PCR

| Signal | Description |
|--------|-------------|
| **Unusual PCR Spike (Low Volume)** | PCR spikes without corresponding volume increase — may be institutional hedging |
| **OI Building at Distant Strikes** | High OI at far OTM strikes — likely institutional tail risk hedging |
| **PCR Divergence from Price** | PCR moving opposite to price — potential smart money positioning |
| **Sustained PCR at Extreme** | PCR staying at extreme levels for extended period — institutional hedging program |
| **PCR Reversal on High Volume** | PCR reversing direction on high volume — potential institutional flow |

### 15.4 PCR and FII/DII Activity

| FII/DII Activity | Typical PCR Impact | Interpretation |
|------------------|-------------------|----------------|
| **FIIs buying index puts** | PCR increases (put OI rises) | Hedging — not necessarily bearish |
| **FIIs selling index calls** | PCR increases (call OI stable or declining) | Premium collection — neutral to bearish |
| **DIIs buying index calls** | PCR decreases (call OI rises) | Bullish positioning |
| **Retail buying OTM calls** | PCR decreases significantly | Euphoria — potential top |
| **Retail buying OTM puts** | PCR increases significantly | Panic — potential bottom |

---

## 16. Intraday PCR

### 16.1 Intraday PCR Characteristics

| Aspect | Description |
|--------|-------------|
| **Data Type** | Volume PCR (primarily) |
| **Calculation** | Cumulative put volume / cumulative call volume for the current session |
| **Update Frequency** | Real-time (every trade) |
| **Noise Level** | High (especially in the first hour) |
| **Best Use** | Real-time sentiment shifts, momentum confirmation |
| **Limitations** | Highly volatile; susceptible to large single trades |

### 16.2 Intraday PCR Patterns

| Time of Day | Typical PCR Behaviour |
|-------------|----------------------|
| **Market Open (9:15–10:00 AM)** | High volatility; PCR may spike or dip sharply due to overnight orders |
| **Mid-Morning (10:00–11:30 AM)** | PCR stabilises as market finds direction |
| **Lunch Period (11:30 AM–1:00 PM)** | PCR may drift; lower volume; less reliable |
| **Afternoon (1:00–2:30 PM)** | PCR may trend in the direction of the day's bias |
| **Last Hour (2:30–3:30 PM)** | PCR can spike on expiry day; position squaring; increased volatility |

### 16.3 Intraday PCR Trading Strategies

| Strategy | Entry Signal | Exit Signal | Risk Management |
|----------|-------------|-------------|-----------------|
| **PCR Spike Reversal** | V-PCR spikes above 1.50 on a down day | V-PCR falls back below 1.20 | Stop if V-PCR continues rising |
| **PCR Dip Reversal** | V-PCR drops below 0.50 on an up day | V-PCR rises back above 0.70 | Stop if V-PCR continues falling |
| **PCR Trend Following** | V-PCR trending in one direction for > 30 min | V-PCR reverses or reaches extreme | Trail with V-PCR moving average |
| **PCR Divergence** | Price making new high/low but PCR not confirming | Price reverses | Stop on PCR confirmation of price move |

### 16.4 Intraday PCR Limitations

| Limitation | Description |
|------------|-------------|
| **High Noise** | Single large trade can distort V-PCR significantly |
| **Low Volume Periods** | During lunch or low-volume periods, PCR may be unreliable |
| **Expiry Day Distortion** | Position squaring and rollover activity distort PCR |
| **Data Feed Latency** | Real-time PCR may lag actual market activity |
| **False Signals** | V-PCR can give false signals during news events or large block trades |

---

## 17. Positional PCR

### 17.1 Positional PCR Characteristics

| Aspect | Description |
|--------|-------------|
| **Data Type** | Open Interest PCR (primarily) |
| **Calculation** | End-of-day OI-PCR |
| **Update Frequency** | Daily (EOD) |
| **Noise Level** | Low (smoothed by OI data) |
| **Best Use** | Multi-day to multi-week sentiment analysis |
| **Limitations** | Slow to react; may miss short-term reversals |

### 17.2 Positional PCR Analysis Framework

| Timeframe | PCR Type | Moving Average | Signal Threshold |
|-----------|----------|----------------|------------------|
| **Short-term Positional (1–5 days)** | OI-PCR (current expiry) | 3-day MA | ±1 standard deviation |
| **Medium-term Positional (1–4 weeks)** | OI-PCR (all expiries) | 5-day MA | ±1.5 standard deviations |
| **Long-term Positional (1–3 months)** | OI-PCR (monthly) | 10-day MA | ±2 standard deviations |

### 17.3 Positional PCR Entry/Exit Framework

| Signal | PCR Condition | Price Condition | Action |
|--------|---------------|-----------------|--------|
| **Long Entry** | PCR at extreme high (> 1.70) and declining | Price at support or showing reversal | Buy; place stop below support |
| **Long Exit** | PCR falls to neutral (0.70–1.00) | Price at resistance | Take partial profits |
| **Short Entry** | PCR at extreme low (< 0.40) and rising | Price at resistance or showing reversal | Sell; place stop above resistance |
| **Short Exit** | PCR rises to neutral (0.70–1.00) | Price at support | Take partial profits |
| **Add to Long** | PCR declining from high, price pulling back | Price at support | Add to position |
| **Add to Short** | PCR rising from low, price rallying | Price at resistance | Add to position |

### 17.4 Positional PCR and Trend Trading

| Trend | PCR Condition | Action |
|-------|---------------|--------|
| **Uptrend** | PCR pulls back to low range (0.40–0.60) | Buy the dip |
| **Uptrend** | PCR reaches extreme low (< 0.40) | Reduce position; prepare for reversal |
| **Downtrend** | PCR rallies to high range (1.30–1.50) | Sell the rally |
| **Downtrend** | PCR reaches extreme high (> 1.70) | Cover shorts; prepare for reversal |
| **No Trend** | PCR oscillates in neutral range | Use range-bound strategies |

---

## 18. Trading Characteristics

### 18.1 PCR for Swing Trading

| Aspect | Description |
|--------|-------------|
| **Timeframe** | 2–10 trading days |
| **PCR Type** | OI-PCR (primary), V-PCR (confirmation) |
| **Entry Signal** | PCR extreme + price reversal pattern |
| **Exit Signal** | PCR returns to neutral + price target achieved |
| **Stop Loss** | PCR continues to extreme + price breaks support/resistance |

**Swing Trading Example:**

```
Scenario: Nifty 50 at 24,500; OI-PCR reaches 1.80 (extreme high)

Step 1: Identify PCR extreme
  - OI-PCR = 1.80 (above 1.70 threshold)
  - Historical context: 95th percentile

Step 2: Confirm with price action
  - Nifty 50 at support level (24,200)
  - Bullish reversal candlestick pattern (hammer)

Step 3: Enter long
  - Entry: 24,300 (after confirmation)
  - Stop: 24,000 (below support)
  - Target: 24,800 (next resistance)

Step 4: Monitor PCR
  - PCR declining towards neutral confirms the trade
  - If PCR continues rising, reassess
```

### 18.2 PCR for Positional Trading

| Aspect | Description |
|--------|-------------|
| **Timeframe** | 2–8 weeks |
| **PCR Type** | OI-PCR (all expiries) |
| **Entry Signal** | PCR extreme + trendline break |
| **Exit Signal** | PCR returns to neutral + trend target |
| **Stop Loss** | PCR extreme persists + trend continues against position |

### 18.3 PCR for Expiry Trading

| Aspect | Description |
|--------|-------------|
| **Timeframe** | Last 1–3 days before expiry |
| **PCR Type** | OI-PCR (current expiry), Strike-wise PCR |
| **Key Concept** | Max Pain, pinning, gamma squeeze |
| **Entry Signal** | PCR imbalance at key strikes |
| **Exit Signal** | Expiry or position squared |

**Expiry Trading Example:**

```
Scenario: Nifty 50 weekly expiry; current price 24,500

Step 1: Analyse strike-wise PCR
  - 24,400: PCR = 0.45 (call-heavy) → Resistance
  - 24,500: PCR = 1.20 (put-heavy) → Support
  - 24,600: PCR = 2.50 (very put-heavy) → Strong support

Step 2: Identify max pain
  - Max pain calculated at 24,500

Step 3: Trade the pin
  - If price is above 24,500, expect it to stay above (put support)
  - If price is below 24,500, expect it to move up towards max pain

Step 4: Position
  - Bullish put spread: Buy 24,400 put, Sell 24,300 put
  - Target: Price stays above 24,500 at expiry
```

### 18.4 PCR for Intraday Trading

| Aspect | Description |
|--------|-------------|
| **Timeframe** | Minutes to hours |
| **PCR Type** | Volume PCR |
| **Entry Signal** | V-PCR extreme + price rejection |
| **Exit Signal** | V-PCR reversal + price target |
| **Stop Loss** | V-PCR continues to extreme + price breaks level |

### 18.5 PCR for Options Selling

| Strategy | PCR Condition | Rationale |
|----------|---------------|-----------|
| **Sell Put Spread** | PCR very high (> 1.70) | Puts are expensive; high premium; expect mean reversion |
| **Sell Call Spread** | PCR very low (< 0.40) | Calls are expensive; high premium; expect mean reversion |
| **Sell Iron Condor** | PCR neutral (0.70–1.30) | No extreme sentiment; collect premium in range-bound market |
| **Sell OTM Puts** | PCR high but declining | Put premium elevated; sentiment improving |
| **Sell OTM Calls** | PCR low but rising | Call premium elevated; sentiment deteriorating |

### 18.6 PCR for Options Buying

| Strategy | PCR Condition | Rationale |
|----------|---------------|-----------|
| **Buy Put** | PCR low and rising | Puts are cheap; sentiment turning bearish |
| **Buy Call** | PCR high and falling | Calls are cheap; sentiment turning bullish |
| **Buy Straddle** | PCR at extreme (either direction) | Expect volatility expansion; options may be mispriced |
| **Buy Put Spread** | PCR moderate, expecting increase | Defined risk bearish bet |
| **Buy Call Spread** | PCR moderate, expecting decrease | Defined risk bullish bet |

### 18.7 PCR for Risk Management

| Risk Management Application | PCR Usage |
|-----------------------------|-----------|
| **Position Sizing** | Reduce position size when PCR is at extreme (high risk of reversal) |
| **Hedging** | Increase hedging when PCR is low (complacency — risk of sudden decline) |
| **Stop Loss Placement** | Use high PCR strikes as stop-loss levels (put support) |
| **Profit Taking** | Take profits when PCR returns to neutral from extreme |
| **Portfolio Rebalancing** | Use PCR to gauge overall market sentiment for asset allocation |

### 18.8 PCR for Portfolio Hedging

| Hedging Strategy | PCR Condition | Action |
|------------------|---------------|--------|
| **Protective Put** | PCR low (< 0.50) | Buy puts — hedging is cheap when PCR is low |
| **Collar Strategy** | PCR moderate | Buy put, sell call — cost-effective hedging |
| **Put Spread Hedge** | PCR high | Buy put spread — hedging is expensive; use defined risk |
| **VIX-Based Hedge** | PCR low + VIX low | Best time to hedge — both cheap |

### 18.9 False Signals

| False Signal Type | Description | How to Avoid |
|-------------------|-------------|--------------|
| **Expiry Distortion** | PCR spikes due to position squaring, not new sentiment | Use OI-PCR; exclude expiry day data |
| **Low Volume Spike** | PCR spikes due to a single large trade | Check volume; ignore if volume is low |
| **Series Change** | PCR jumps when new series starts (low OI) | Use rolling average; wait for OI to build |
| **Hedging Activity** | PCR elevated due to institutional hedging, not bearishness | Check FII/DII data; use VIX for confirmation |
| **Market-Maker Activity** | PCR distorted by market-maker hedging | Use multiple timeframes; confirm with price action |
| **News Event** | PCR spikes/dips on news; may not be sustainable | Wait for PCR to stabilise before acting |

### 18.10 Confirmation Techniques

| Confirmation Method | Description |
|---------------------|-------------|
| **Price Action** | Wait for price to confirm PCR signal (e.g., support bounce at high PCR) |
| **Volume** | High volume during PCR extreme increases signal reliability |
| **India VIX** | VIX confirming PCR signal (e.g., high PCR + high VIX = stronger bottom) |
| **OI Change** | OI building in the direction of the PCR signal confirms conviction |
| **Multiple Timeframes** | PCR signal consistent across intraday, daily, weekly |
| **Technical Indicators** | RSI, MACD, or moving averages confirming the PCR signal |
| **Market Breadth** | Advance-decline ratio or other breadth indicators confirming |

---

## 19. Risk Factors

### 19.1 Market Risks

| Risk Factor | Description | Mitigation |
|-------------|-------------|------------|
| **False Signal Risk** | PCR extremes may not lead to reversals; trend may continue | Use confirmation techniques; never trade PCR alone |
| **Regime Change Risk** | PCR ranges may shift due to market structure changes | Periodically recalibrate PCR ranges |
| **Liquidity Risk** | Illiquid options can distort PCR | Use only liquid instruments for PCR analysis |
| **Expiry Risk** | PCR becomes unreliable near expiry | Exclude expiry day data; use OI-PCR |
| **Gap Risk** | Overnight gaps can invalidate PCR-based levels | Use stop-losses; avoid holding through events |

### 19.2 Interpretational Risks

| Risk Factor | Description |
|-------------|-------------|
| **Misreading Extremes** | Not all PCR extremes lead to reversals; trends can persist |
| **Ignoring Context** | PCR must be interpreted in the context of market regime, volatility, and time to expiry |
| **Over-reliance** | PCR is one indicator among many; never trade based on PCR alone |
| **Historical Bias** | Past PCR ranges may not apply to current market conditions |
| **Instrument Differences** | PCR ranges vary significantly across instruments; using Nifty ranges for stocks is incorrect |

### 19.3 Data Risks

| Risk Factor | Description |
|-------------|-------------|
| **Data Feed Latency** | Real-time PCR may lag actual market activity |
| **Data Errors** | NSE data may have occasional errors or delays |
| **Calculation Errors** | Incorrect aggregation (e.g., including ITM options) can distort PCR |
| **Survivorship Bias** | Historical PCR data may not include expired or delisted instruments |

### 19.4 Trading Risks

| Risk Factor | Description |
|-------------|-------------|
| **PCR-Based Entry Risk** | Entering a trade based solely on PCR without price confirmation |
| **PCR-Based Exit Risk** | Exiting a trade prematurely because PCR has returned to neutral |
| **Position Sizing Risk** | Taking oversized positions based on PCR conviction |
| **Hedging Risk** | Hedging based on PCR without considering cost and timing |

---

## 20. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of PCR understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **PCR definition** | Ratio of put options to call options (by OI or volume) |
| 2 | **OI-PCR** | PCR calculated using open interest — reflects aggregate positioning |
| 3 | **Volume PCR** | PCR calculated using trading volume — reflects current flow |
| 4 | **Strike-wise PCR** | PCR calculated at individual strike prices |
| 5 | **Expiry-wise PCR** | PCR calculated for a specific expiry date |
| 6 | **Index PCR** | PCR calculated using index options (Nifty 50, Bank Nifty, etc.) |
| 7 | **Stock PCR** | PCR calculated using individual stock options |
| 8 | **Overall Market PCR** | PCR calculated across all available options |
| 9 | **PCR formula** | Total Puts ÷ Total Calls |
| 10 | **Contrarian nature** | Extreme PCR values often signal market turning points |
| 11 | **Sentiment indicator** | PCR measures market sentiment (bullish/bearish/neutral) |
| 12 | **Not a directional predictor** | PCR indicates sentiment, not guaranteed price direction |
| 13 | **Context-dependent interpretation** | PCR interpretation varies by market regime, instrument, and timeframe |
| 14 | **Mean-reverting tendency** | PCR tends to revert to its historical average range |
| 15 | **Negative correlation with price (at extremes)** | Very high PCR often coincides with market bottoms; very low PCR with tops |
| 16 | **Derived from option chain** | PCR is calculated using option chain data (OI and volume) |
| 17 | **Two primary types** | OI-PCR (positioning) and Volume PCR (flow) |
| 18 | **Neutral PCR varies by instrument** | Neutral PCR for Nifty 50 differs from Bank Nifty or stocks |
| 19 | **PCR and support/resistance** | High put OI strikes act as support; high call OI strikes act as resistance |
| 20 | **PCR and max pain relationship** | Strike-wise PCR helps identify max pain and pinning levels |
| 21 | **PCR and VIX relationship** | PCR provides directional sentiment; VIX provides volatility magnitude |
| 22 | **PCR and OI relationship** | OI change × PCR change = flow analysis |
| 23 | **Institutional vs. retail PCR** | Retail PCR tends to be trend-following; institutional PCR may be hedging |
| 24 | **Contrarian interpretation logic** | Excessive bullishness (low PCR) → potential top; excessive bearishness (high PCR) → potential bottom |
| 25 | **PCR advantages** | Simple calculation, widely available, applicable across instruments, contrarian signals |
| 26 | **PCR limitations** | False signals, context-dependent, expiry distortion, data quality dependency |

---

## 21. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 21.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Current PCR Value (Nifty 50)** | Real-time | NSE Option Chain |
| **Current PCR Value (Bank Nifty)** | Real-time | NSE Option Chain |
| **Current PCR Value (Stocks)** | Real-time | NSE Option Chain |
| **Current Volume PCR** | Real-time (every trade) | NSE Option Chain |
| **Current OI-PCR** | Real-time (every OI change) | NSE Option Chain |
| **Strike-wise PCR** | Real-time | NSE Option Chain |
| **Expiry-wise PCR** | Real-time | NSE Option Chain |
| **Historical PCR Ranges** | Daily (EOD) | NSE Historical Data |
| **PCR Moving Averages** | Daily | Calculated from historical data |
| **PCR Percentile Ranks** | Daily | Calculated from historical data |
| **Neutral PCR Range** | Periodic (market regime changes) | Historical analysis |
| **Extreme PCR Thresholds** | Periodic (market regime changes) | Historical analysis |
| **Option Chain Data** | Real-time | NSE Option Chain |
| **FII/DII Activity** | Daily | NSE / SEBI |

### 21.2 Instructions for Verification

1. **Current PCR (Nifty 50)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select Nifty 50. Calculate PCR from the displayed OI/volume data.
2. **Current PCR (Bank Nifty)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select Bank Nifty.
3. **Current PCR (Stocks)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select the desired stock.
4. **Historical PCR Data**: Available at [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data).
5. **FII/DII Activity**: Check SEBI or NSE website for FII/DII derivative statistics.
6. **Option Chain Data**: Available in real-time at [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain).

### 21.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **PCR Calculation Methodology** | NSE may change how OI/volume data is reported |
| **Option Expiry Structure** | Changes to expiry cycles would impact PCR calculation |
| **New Index Options** | Introduction of new index options would expand PCR coverage |
| **Data Feed Changes** | NSE may update option chain data format or availability |
| **Regulatory Changes** | SEBI may mandate changes to options market structure affecting PCR |
| **Lot Size Changes** | Changes to lot sizes do not affect PCR (ratio is independent) |

---

## 22. Official Resources

### 22.1 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time option chain data (OI, Volume, IV, Greeks) |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | Live equity and derivative market data |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | Derivatives segment data and statistics |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical OI and volume data downloads |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | Official circulars (contract specs, lot sizes, margining) |
| **NSE Clearing** | [https://www.nseindia.com/regulations/clearing-corporation](https://www.nseindia.com/regulations/clearing-corporation) | Clearing rules and circulars |

### 22.2 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) | Index methodology documents |

### 22.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars, investor protection |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | All SEBI regulatory circulars |

### 22.4 Reference Resources

| Resource | URL | Content |
|----------|-----|---------|
| **OCC (Options Clearing Corporation)** | [https://www.theocc.com](https://www.theocc.com) | Options clearing and risk management reference |
| **CBOE Put-Call Ratio** | [https://www.cboe.com/tradable_products/put_call_ratio/](https://www.cboe.com/tradable_products/put_call_ratio/) | CBOE PCR data (reference methodology) |
| **NSE Data Vendors** | [https://www.nseindia.com/market-data/data-vendors](https://www.nseindia.com/market-data/data-vendors) | Authorised data vendor list |

---

## 23. Cross References

### 23.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism, derivative products |
| **NIFTY.md** | `knowledge_base/indian_market/NIFTY.md` | Nifty 50 index, derivative products, PCR for Nifty |
| **BANKNIFTY.md** | `knowledge_base/indian_market/BANKNIFTY.md` | Bank Nifty index, PCR for Bank Nifty |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure, OI, volume, IV, Greeks |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, OI change interpretation, OI-PCR relationship |
| **INDIA_VIX.md** | `knowledge_base/indian_market/INDIA_VIX.md` | India VIX, volatility analysis, PCR-VIX relationship |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 23.2 Future Documents (Planned)

| Document | Path | Relevance |
|----------|------|-----------|
| **MAX_PAIN.md** | `knowledge_base/indian_market/MAX_PAIN.md` | Max Pain calculation, PCR-Max Pain relationship |
| **IMPLIED_VOLATILITY.md** | `knowledge_base/indian_market/IMPLIED_VOLATILITY.md` | IV analysis, PCR-IV relationship |
| **OPTION_GREEKS.md** | `knowledge_base/indian_market/OPTION_GREEKS.md` | Greeks analysis, PCR-Greeks relationship |
| **MARGIN.md** | `knowledge_base/indian_market/MARGIN.md` | Margin framework, PCR impact on margin |
| **SETTLEMENT.md** | `knowledge_base/indian_market/SETTLEMENT.md` | Settlement process, expiry dynamics |

### 23.3 Book-Based Concepts (Options Theory)

For the theoretical foundations of sentiment analysis and options market dynamics, refer to:

| Book | Applies To |
|------|------------|
| **Natenberg** (Option Volatility & Pricing) | Option pricing, volatility, market dynamics |
| **Sinclair OTP** (Option Trading) | Sentiment analysis, positioning, risk management |
| **Sinclair PO** (Positional Option Trading) | Positional trading, exit rules, sentiment-based entries |
| **Sinclair VT** (Volatility Trading) | Volatility surface, regime identification, vega strategies |
| **Macmillan** (Options as a Strategic Investment) | Options strategies, market analysis, hedging |

### 23.4 Key Connections to Existing Concepts

| Existing Concept | PCR Context |
|-----------------|-------------|
| **Implied Volatility (VOL-001)** | PCR and IV relationship; high PCR often correlates with high IV (put skew) |
| **Option Pricing (CPT-001)** | PCR reflects demand imbalance which affects option pricing |
| **Volatility Skew (VOL-004)** | PCR across strikes reveals skew structure |
| **Delta Hedging (STR-020)** | PCR extremes may indicate hedging pressure |
| **Time Decay / Theta (GRK-004)** | PCR near expiry affected by theta decay dynamics |
| **Vega (GRK-003)** | PCR extremes often coincide with high vega environments |
| **Gamma (GRK-002)** | High PCR at specific strikes creates gamma concentration |
| **Open Interest (MKT-010)** | OI-PCR is the primary PCR type; OI change analysis |
| **Max Pain (MKT-012)** | Strike-wise PCR helps identify max pain and pinning |
| **India VIX (MKT-013)** | PCR and VIX together provide comprehensive sentiment picture |
| **Position Sizing (RSK-010)** | PCR regime should influence position sizing |
| **Risk Management (RSK)** | PCR used for hedging decisions and risk assessment |

### 23.5 Key Connections to Automation

| Automation Context | Relevance |
|--------------------|-----------|
| **Real-Time PCR Calculation** | Automated calculation of PCR from live option chain data |
| **PCR Alert System** | Automated alerts when PCR reaches extreme levels |
| **PCR-Based Strategy Execution** | Automated entry/exit based on PCR signals |
| **PCR and VIX Combined Analysis** | Automated sentiment scoring using PCR + VIX |
| **Historical PCR Database** | Storage and analysis of historical PCR data |
| **PCR Regime Detection** | Automated identification of PCR regime shifts |

---

## 24. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Put-Call Ratio document.

### High Priority Keywords

```
put call ratio, pcr, put call ratio india, pcr nse, pcr nifty, pcr bank nifty,
open interest pcr, oi pcr, volume pcr, v pcr, strike wise pcr, expiry wise pcr,
index pcr, stock pcr, overall market pcr, pcr formula, pcr calculation,
pcr interpretation, pcr sentiment, pcr contrarian, pcr extreme,
pcr very high, pcr very low, pcr neutral, pcr bullish, pcr bearish,
pcr market sentiment, pcr and vix, pcr and open interest, pcr and max pain,
pcr and option chain, pcr and implied volatility, pcr and price action,
pcr divergence, pcr confirmation, pcr false signal, pcr trading strategy,
pcr swing trading, pcr positional trading, pcr expiry trading, pcr intraday trading,
pcr options selling, pcr options buying, pcr hedging, pcr risk management,
pcr institutional, pcr retail, pcr fii dii, pcr support resistance
```

### Medium Priority Keywords

```
pcr history, pcr origin, pcr cboe, pcr nse history, pcr 2000, pcr 2008,
pcr calculation methodology, pcr aggregation, pcr data sources, pcr option chain,
pcr oi data, pcr volume data, pcr real time, pcr end of day, pcr historical,
pcr range classification, pcr range nifty, pcr range bank nifty, pcr range stock,
pcr percentile, pcr moving average, pcr trend analysis, pcr trend strength,
pcr and market trend, pcr and market regime, pcr bull market, pcr bear market,
pcr range bound, pcr trending market, pcr reversal signal, pcr continuation signal,
pcr and vix correlation, pcr vix divergence, pcr vix combined signal,
pcr and oi change, pcr oi concentration, pcr oi building, pcr oi unwinding,
pcr and max pain strike, pcr pinning, pcr gamma, pcr theta, pcr vega, pcr delta,
pcr intraday pattern, pcr intraday strategy, pcr morning, pcr afternoon, pcr expiry day,
pcr positional entry, pcr positional exit, pcr swing entry, pcr swing exit,
pcr risk factors, pcr limitations, pcr false signals, pcr confirmation techniques,
pcr stable concepts, pcr dynamic information, pcr official sources, nse option chain pcr
```

### Low Priority (Contextual)

```
pcr for beginners, pcr explained, pcr tutorial, pcr how to calculate,
pcr how to interpret, pcr trading examples, pcr case study,
pcr and portfolio management, pcr and asset allocation, pcr and market timing,
pcr and technical analysis, pcr and rsi, pcr and macd, pcr and breadth,
pcr and volatility, pcr and fear gauge, pcr and greed,
pcr and put skew, pcr and call skew, pcr and volatility smile,
pcr and earnings, pcr and budget, pcr and rbi policy, pcr and fed,
pcr and geopolitical events, pcr and black swan,
pcr data api, pcr automated calculation, pcr python, pcr excel,
pcr backtesting, pcr strategy backtest, pcr performance,
sebi pcr, nse pcr, cboe pcr, occ pcr, occ put call ratio,
pcr and stock selection, pcr and sector analysis, pcr and market cap
```

### RAG Optimized Retrieval Phrases

```
"put call ratio calculation methodology"
"how to calculate put call ratio"
"put call ratio interpretation guide"
"put call ratio and market sentiment"
"put call ratio contrarian signals"
"put call ratio extreme levels"
"open interest put call ratio vs volume put call ratio"
"put call ratio and india vix relationship"
"put call ratio and open interest analysis"
"put call ratio and max pain strike"
"put call ratio trading strategies"
"put call ratio for nifty 50"
"put call ratio for bank nifty"
"put call ratio institutional vs retail"
"put call ratio intraday trading"
"put call ratio positional trading"
"put call ratio expiry analysis"
"put call ratio false signals and confirmation"
"put call ratio support and resistance levels"
"put call ratio divergence with price"
```

### Knowledge Graph Relationships

| Source Node | Relationship | Target Node |
|-------------|--------------|-------------|
| Put-Call Ratio | is_a | Market Sentiment Indicator |
| Put-Call Ratio | calculated_from | Option Chain |
| Put-Call Ratio | has_types | Open Interest PCR |
| Put-Call Ratio | has_types | Volume PCR |
| Put-Call Ratio | has_types | Strike-wise PCR |
| Put-Call Ratio | has_types | Expiry-wise PCR |
| Put-Call Ratio | has_types | Index PCR |
| Put-Call Ratio | has_types | Stock PCR |
| Put-Call Ratio | has_types | Overall Market PCR |
| Put-Call Ratio | related_to | India VIX |
| Put-Call Ratio | related_to | Open Interest |
| Put-Call Ratio | related_to | Max Pain |
| Put-Call Ratio | related_to | Implied Volatility |
| Put-Call Ratio | related_to | Option Greeks |
| Put-Call Ratio | used_for | Market Sentiment Analysis |
| Put-Call Ratio | used_for | Contrarian Signal Generation |
| Put-Call Ratio | used_for | Trend Confirmation |
| Put-Call Ratio | used_for | Risk Management |
| Put-Call Ratio | used_for | Portfolio Hedging |
| Put-Call Ratio | used_for | Expiry Analysis |
| Put-Call Ratio | used_in | Swing Trading |
| Put-Call Ratio | used_in | Positional Trading |
| Put-Call Ratio | used_in | Intraday Trading |
| Put-Call Ratio | used_in | Options Selling |
| Put-Call Ratio | used_in | Options Buying |
| Open Interest PCR | calculated_using | Put Open Interest |
| Open Interest PCR | calculated_using | Call Open Interest |
| Volume PCR | calculated_using | Put Volume |
| Volume PCR | calculated_using | Call Volume |
| Nifty 50 | has_pcr | Nifty 50 PCR |
| Bank Nifty | has_pcr | Bank Nifty PCR |
| NSE | provides_data_for | Put-Call Ratio |

---

## 25. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | PCR-REF-v1.0 |
| **Title** | Put-Call Ratio (PCR) — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Primary Source** | [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — Option Chain) |
| **Supporting Sources** | [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), [https://www.theocc.com](https://www.theocc.com) (OCC — reference methodology) |
| **Source Authority** | NSE Limited (primary data); SEBI (regulator); OCC (reference methodology) |
| **Last Reviewed** | 2026-07-18 |
| **Review Cycle** | 6 months (or earlier when significant market structure or regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **Knowledge Domain** | Derivatives / Market Sentiment / Options Analysis |
| **RAG Category** | Market Sentiment Indicator / Options Market Analysis / Trading Strategies |
| **Dependencies** | NSE.md, NIFTY.md, BANKNIFTY.md, OPTION_CHAIN.md, OPEN_INTEREST.md, INDIA_VIX.md |
| **Successor Documents** | MAX_PAIN.md, IMPLIED_VOLATILITY.md, OPTION_GREEKS.md, MARGIN.md, SETTLEMENT.md |

---

## 26. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-18 | AI Trading KB | Initial creation. All sections populated from NSE, Nifty Indices, SEBI, and OCC official sources. |

---

## 27. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All PCR data, calculation methodologies, and market conditions are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current PCR data, option chain information, and regulatory rules from the **official NSE website**, **Nifty Indices website**, and **SEBI circulars** before trading.
> 5. PCR is an **analytical tool**, not a guaranteed predictive indicator. It should be used in conjunction with other analysis methods and never as a sole basis for trading decisions.
> 6. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.
> 7. The PCR ranges, thresholds, and interpretations provided in this document are **indicative** and should be calibrated to the specific instrument, market regime, and time period being analysed.

---

## Appendix A: PCR — Quick Reference Table

### PCR Interpretation Guide

| PCR Range (OI) | Sentiment | Contrarian Signal | Strategy Implication |
|----------------|-----------|-------------------|---------------------|
| < 0.40 | Extreme Bullish / Euphoria | **Bearish** (market top) | Reduce longs; consider hedging |
| 0.40 – 0.70 | Bullish / Optimism | Cautious | Maintain longs; trend-following |
| 0.70 – 1.00 | Neutral to Slightly Bullish | Neutral | Neutral strategies |
| 1.00 – 1.30 | Neutral to Slightly Bearish | Neutral | Neutral strategies |
| 1.30 – 1.70 | Bearish / Pessimism | Cautious | Maintain shorts; defensive |
| > 1.70 | Extreme Bearish / Fear | **Bullish** (market bottom) | Cover shorts; consider longs |

### PCR Types at a Glance

| Type | Data Source | Time Horizon | Primary Use |
|------|-------------|--------------|-------------|
| **OI-PCR** | Open Interest | Medium-term (days–weeks) | Positioning analysis |
| **Volume PCR** | Trading Volume | Short-term (intraday–days) | Flow analysis |
| **Strike-wise PCR** | OI per strike | Expiry-specific | Support/resistance, max pain |
| **Expiry-wise PCR** | OI per expiry | Expiry-specific | Expiry positioning |
| **Index PCR** | Index options | Variable | Market sentiment |
| **Stock PCR** | Stock options | Variable | Stock-specific sentiment |

### Key Facts at a Glance

| Parameter | Value |
|-----------|-------|
| **Full Name** | Put-Call Ratio |
| **Abbreviation** | PCR |
| **Type** | Market Sentiment Indicator |
| **Primary Data Source** | NSE Option Chain |
| **Calculation** | Total Puts ÷ Total Calls |
| **Primary Types** | OI-PCR, Volume PCR |
| **Neutral Range (Nifty 50)** | ~0.70 – 1.20 |
| **Extreme Low (Nifty 50)** | < 0.40 |
| **Extreme High (Nifty 50)** | > 1.70 |
| **Contrarian Nature** | Yes — extremes signal reversals |
| **Update Frequency** | Real-time / End-of-day |

---

## Appendix B: PCR Resource Links

| Resource | URL |
|----------|-----|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) |
| **OCC (Options Clearing Corporation)** | [https://www.theocc.com](https://www.theocc.com) |
| **CBOE Put-Call Ratio** | [https://www.cboe.com/tradable_products/put_call_ratio/](https://www.cboe.com/tradable_products/put_call_ratio/) |

---

> _End of PUT_CALL_RATIO.md — Put-Call Ratio (PCR) Reference Document_