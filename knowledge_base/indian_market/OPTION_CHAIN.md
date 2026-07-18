# Option Chain — Reference Document

> **Purpose:** Authoritative reference on the NSE Option Chain data structure, fields, interpretation, and analytical applications — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) (official NSE option chain page)
> **Supporting Sources:** [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-17

---

## Table of Contents

1. [Overview](#1-overview)
2. [History of the Option Chain](#2-history-of-the-option-chain)
3. [Purpose and Objectives](#3-purpose-and-objectives)
4. [Option Chain Data Structure](#4-option-chain-data-structure)
5. [Data Fields Explained](#5-data-fields-explained)
6. [Option Chain Layout](#6-option-chain-layout)
7. [Data Sources and Delivery](#7-data-sources-and-delivery)
8. [Option Chain for Different Underlyings](#8-option-chain-for-different-underlyings)
9. [Strike Price Intervals](#9-strike-price-intervals)
10. [Expiry Cycles and Series](#10-expiry-cycles-and-series)
11. [Open Interest Analysis](#11-open-interest-analysis)
12. [Put-Call Ratio (PCR) Analysis](#12-put-call-ratio-pcr-analysis)
13. [Max Pain Analysis](#13-max-pain-analysis)
14. [Implied Volatility Analysis](#14-implied-volatility-analysis)
15. [Option Greeks in the Chain](#15-option-greeks-in-the-chain)
16. [Volume Analysis](#16-volume-analysis)
17. [Change in Open Interest (OI Change)](#17-change-in-open-interest-oi-change)
18. [Premium and Margin Calculations](#18-premium-and-margin-calculations)
19. [Trading Strategies Using Option Chain](#19-trading-strategies-using-option-chain)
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
| **Full Name** | Option Chain (also called Options Chain) |
| **Platform** | National Stock Exchange of India (NSE) |
| **Primary Access** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **Data Type** | Real-time market data for all available option contracts |
| **Underlyings Covered** | Indices (Nifty 50, Bank Nifty, etc.) and select equity stocks |
| **Update Frequency** | Real-time (during market hours) |
| **Data Format** | Tabular (web page), JSON (via NSE APIs), CSV (historical) |
| **Regulator** | Securities and Exchange Board of India (SEBI) |

The **Option Chain** is the primary data structure for options trading on NSE. It displays all available strike prices for a given underlying instrument across all available expiry dates. The option chain is the central reference point for options traders, providing real-time bid/ask prices, last traded prices, open interest, volume, implied volatility, and Greeks for every available strike and expiry combination.

### Key Characteristics (Stable Concepts)

- **Centralised display**: All strikes, expiries, calls, and puts in a single view.
- **Real-time updates**: Data refreshes continuously during market hours (9:15 AM – 3:30 PM).
- **Underlying-specific**: Each underlying (e.g., Nifty 50, Bank Nifty, stock) has its own option chain.
- **Expiry-specific**: Data is organised by expiry date (weekly and monthly).
- **Bid-Ask spread visible**: Best bid and ask prices are displayed for each strike.
- **Open Interest visible**: Total outstanding contracts for each strike.
- **Greeks available**: Delta, Gamma, Theta, Vega, and IV are published.
- **Publicly accessible**: Free to view on NSE website; programmatic access via NSE data feed.

### Importance in Trading

| Aspect | Significance |
|--------|-------------|
| **Price Discovery** | Reveals market expectations for future price levels |
| **Sentiment Analysis** | PCR, OI changes, and IV skew indicate market sentiment |
| **Support/Resistance** | High OI strikes often act as support/resistance levels |
| **Volatility Analysis** | IV across strikes reveals volatility skew and term structure |
| **Strategy Selection** | Helps identify appropriate strikes for various strategies |
| **Risk Management** | Greeks help quantify and manage position risk |
| **Expiry Dynamics** | Critical for understanding pin risk and gamma effects near expiry |

---

## 2. History of the Option Chain

### 2.1 Timeline of Key Milestones

| Year | Milestone |
|------|-----------|
| **2000** | NSE introduces equity options; basic option chain data available |
| **2001** | Index options introduced (Nifty 50); option chain expands |
| **2008** | NSE website launches online option chain viewer |
| **2014** | Enhanced option chain with Greeks and IV data added |
| **2017** | Weekly options introduced; option chain adds weekly expiry columns |
| **2019** | Bank Nifty weekly options added; option chain expands further |
| **2020** | NSE upgrades option chain with real-time JSON API endpoints |
| **2021** | SEBI mandates standardised option chain format across brokers |
| **2023** | Enhanced data fields (OI change, IV change) added to NSE option chain |
| **2024** | Mobile-optimised option chain interface launched |
| **2026** | Option chain remains the primary data tool for options traders in India |

### 2.2 Historical Significance

- The NSE option chain was one of the first in Asia to provide real-time Greeks and IV data publicly.
- Prior to the online option chain, traders relied on broker-provided data or third-party terminals.
- The introduction of weekly options significantly increased the depth and complexity of the option chain.
- The option chain has evolved from a simple price display to a comprehensive analytical tool.

---

## 3. Purpose and Objectives

### 3.1 Core Objectives

| Objective | Description |
|-----------|-------------|
| **Price Transparency** | Provide real-time bid/ask prices for all option contracts |
| **Market Depth** | Display open interest and volume for each strike |
| **Risk Metrics** | Provide Greeks and implied volatility for informed decision-making |
| **Sentiment Gauge** | Enable PCR, OI analysis, and Max Pain calculation |
| **Trading Reference** | Serve as the primary reference for strike selection and strategy planning |
| **Regulatory Compliance** | Meet SEBI requirements for market data transparency |

### 3.2 Use Cases

| Use Case | Description |
|----------|-------------|
| **Strike Selection** | Identify appropriate strikes for directional or non-directional strategies |
| **Sentiment Analysis** | Analyse PCR, OI concentration, and IV skew for market bias |
| **Support/Resistance Identification** | Identify high-OI strikes as potential support/resistance levels |
| **Volatility Surface Construction** | Build volatility surface from IV data across strikes and expiries |
| **Strategy Pricing** | Calculate net premium, margin, and risk for multi-leg strategies |
| **Expiry Management** | Monitor gamma risk, pin risk, and theta decay near expiry |
| **Automated Trading** | Feed option chain data into algorithmic trading systems |
| **Risk Monitoring** | Track Greeks and position exposure in real-time |

---

## 4. Option Chain Data Structure

### 4.1 Core Data Organisation

The NSE option chain is organised hierarchically:

```
Underlying (e.g., Nifty 50)
├── Expiry Date 1 (e.g., 24-Jul-2026 — Weekly)
│   ├── Strike 1
│   │   ├── Call Option Data
│   │   └── Put Option Data
│   ├── Strike 2
│   │   ├── Call Option Data
│   │   └── Put Option Data
│   └── ...
├── Expiry Date 2 (e.g., 31-Jul-2026 — Weekly)
│   └── ...
└── Expiry Date 3 (e.g., 28-Aug-2026 — Monthly)
    └── ...
```

### 4.2 Data Fields per Strike

For each strike price at each expiry, the option chain provides:

| # | Field | Call/Put | Description |
|---|-------|----------|-------------|
| 1 | **Strike Price** | Both | The predetermined price at which the option can be exercised |
| 2 | **Expiry Date** | Both | The date on which the option contract expires |
| 3 | **Underlying Price** | Both | Current market price of the underlying index/stock |
| 4 | **Last Price (LTP)** | Separate | Last traded price for calls and puts at this strike |
| 5 | **Bid Price** | Separate | Highest price a buyer is willing to pay |
| 6 | **Bid Qty** | Separate | Quantity available at the bid price |
| 7 | **Ask Price** | Separate | Lowest price a seller is willing to accept |
| 8 | **Ask Qty** | Separate | Quantity available at the ask price |
| 9 | **Open Interest (OI)** | Separate | Total outstanding contracts (not yet closed/expired) |
| 10 | **Change in OI** | Separate | Change in OI from the previous trading day |
| 11 | **Volume (Traded)** | Separate | Number of contracts traded in the current session |
| 12 | **Implied Volatility (IV)** | Separate | Implied volatility derived from option price |
| 13 | **Delta** | Separate | Sensitivity of option price to underlying price change |
| 14 | **Gamma** | Separate | Rate of change of Delta |
| 15 | **Theta** | Separate | Sensitivity of option price to time decay |
| 16 | **Vega** | Separate | Sensitivity of option price to IV change |
| 17 | **IV Change** | Separate | Change in implied volatility from previous day |

### 4.3 Data Types and Formats

| Field | Data Type | Format | Example |
|-------|-----------|--------|---------|
| **Strike Price** | Numeric (decimal) | 2 decimal places | 24500.00 |
| **Last Price** | Numeric (decimal) | 2 decimal places | 156.75 |
| **Bid Price** | Numeric (decimal) | 2 decimal places | 155.50 |
| **Ask Price** | Numeric (decimal) | 2 decimal places | 157.00 |
| **Open Interest** | Integer | Whole number | 1250000 |
| **Change in OI** | Integer | Signed integer | +25000 |
| **Volume** | Integer | Whole number | 500000 |
| **IV** | Numeric (decimal) | 2 decimal places | 14.25 |
| **Delta** | Numeric (decimal) | 4 decimal places | 0.5234 |
| **Gamma** | Numeric (decimal) | 6 decimal places | 0.000125 |
| **Theta** | Numeric (decimal) | 4 decimal places | -8.5432 |
| **Vega** | Numeric (decimal) | 4 decimal places | 12.3456 |

---

## 5. Data Fields Explained

### 5.1 Price Fields

| Field | Description | Interpretation |
|-------|-------------|----------------|
| **Last Price (LTP)** | The price at which the last trade was executed | Current market value of the option |
| **Bid Price** | The highest price a buyer is willing to pay | Maximum price you can sell at immediately |
| **Ask Price** | The lowest price a seller is willing to accept | Minimum price you can buy at immediately |
| **Bid-Ask Spread** | Ask Price − Bid Price | Measure of liquidity; narrower = more liquid |
| **Mid Price** | (Bid + Ask) / 2 | Fair value estimate; used for Greeks calculation |
| **Percentage Change** | (Current LTP − Previous Close) / Previous Close × 100 | Daily price movement |

### 5.2 Volume and Open Interest Fields

| Field | Description | Interpretation |
|-------|-------------|----------------|
| **Volume (Traded)** | Number of contracts traded in the current session | Indicates current trading activity |
| **Open Interest (OI)** | Total outstanding contracts that have not been closed, exercised, or expired | Indicates market participation and depth |
| **Change in OI** | OI today − OI previous day | Indicates whether new positions are being opened (+) or closed (−) |
| **OI Concentration** | OI at a strike / Total OI across all strikes | Identifies strikes with highest market interest |

### 5.3 Greeks Fields

| Greek | Symbol | Description | Typical Range |
|-------|--------|-------------|---------------|
| **Delta** | Δ | Change in option price for ₹1 change in underlying | 0.00 to 1.00 (calls); −1.00 to 0.00 (puts) |
| **Gamma** | Γ | Rate of change of Delta for ₹1 change in underlying | 0.0000 to 0.0010 (varies by time to expiry) |
| **Theta** | Θ | Change in option price for 1-day decrease in time to expiry | Typically negative; −5 to −50 (near expiry) |
| **Vega** | ν | Change in option price for 1% change in implied volatility | 5 to 30 (varies by strike and expiry) |
| **Rho** | ρ | Change in option price for 1% change in interest rate | Small impact; often not displayed |

### 5.4 Implied Volatility Fields

| Field | Description | Interpretation |
|-------|-------------|----------------|
| **Implied Volatility (IV)** | The volatility percentage implied by the option's market price | Higher IV = higher option premium |
| **IV Change** | Change in IV from previous trading day | Indicates shift in market volatility expectations |
| **IV Percentile** | Current IV rank vs. historical IV over a lookback period | Identifies if IV is high or low relative to history |
| **IV Skew** | Difference in IV between OTM puts and OTM calls | Indicates market bias (fear of downside vs. upside) |

### 5.5 Additional Fields (Broker/Platform Specific)

| Field | Description |
|-------|-------------|
| **Intrinsic Value** | Max(0, Underlying − Strike) for calls; Max(0, Strike − Underlying) for puts |
| **Time Value** | Option Premium − Intrinsic Value |
| **Moneyness** | ITM (In-the-Money), ATM (At-the-Money), OTM (Out-of-the-Money) |
| **Leverage** | Underlying Price / Option Premium |
| **Break-Even Point** | Strike + Premium (calls); Strike − Premium (puts) |
| **Probability of Profit (PoP)** | Estimated probability that the option expires ITM |

---

## 6. Option Chain Layout

### 6.1 Standard NSE Option Chain Layout

The NSE option chain is displayed in a tabular format with calls on the left and puts on the right, with the strike price in the centre:

```
+------------------+------------------+--------+------------------+------------------+
|     CALLS        |                  | STRIKE |                  |     PUTS         |
+--------+---------+--------+---------+--------+---------+--------+--------+---------+
|  OI    |  LTP    |  Bid   |  Ask    | PRICE  |  Bid    |  Ask   |  LTP   |  OI     |
+--------+---------+--------+---------+--------+---------+--------+--------+---------+
| 1250000|  156.75 | 155.50 | 157.00  | 24500  |  142.50 | 144.00 | 143.25 | 980000  |
|  980000|  112.30 | 111.50 | 113.00  | 24600  |  168.75 | 170.25 | 169.50 | 1120000 |
|  750000|   78.50 |  77.75 |  79.25  | 24700  |  198.00 | 199.50 | 198.75 | 1350000 |
+--------+---------+--------+---------+--------+---------+--------+--------+---------+
```

### 6.2 NSE Website Layout (Simplified)

On the NSE website, the option chain is presented with:

| Column Group | Columns |
|--------------|---------|
| **Calls** | OI, Change in OI, Volume, IV, LTP, Net Change, Bid Qty, Bid, Ask, Ask Qty |
| **Strike** | Strike Price (centre column) |
| **Puts** | Bid Qty, Bid, Ask, Ask Qty, LTP, Net Change, IV, Volume, Change in OI, OI |

### 6.3 Colour Coding

| Colour | Meaning |
|--------|---------|
| **Green** | Price increase / positive change |
| **Red** | Price decrease / negative change |
| **Grey / White** | No change |
| **Highlighted** | ATM strike (closest to underlying price) |

### 6.4 Expiry Selection

Users can select from available expiry dates:

| Expiry Type | Label | Example |
|-------------|-------|---------|
| **Weekly** | DD-Mon-YYYY | 24-Jul-2026 |
| **Monthly** | DD-Mon-YYYY | 28-Aug-2026 |
| **Far Month** | DD-Mon-YYYY | 25-Sep-2026 |
| **Quarterly** | DD-Mon-YYYY | 26-Dec-2026 |

---

## 7. Data Sources and Delivery

### 7.1 NSE Official Sources

| Source | URL | Data Type | Update Frequency |
|--------|-----|-----------|-----------------|
| **NSE Option Chain Web** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | HTML table | Real-time |
| **NSE Option Chain JSON** | [https://www.nseindia.com/api/option-chain-indices](https://www.nseindia.com/api/option-chain-indices) | JSON | Real-time |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | CSV | End-of-day |
| **NSE Bhavcopy (F&O)** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | CSV | End-of-day |

### 7.2 API Endpoints (Illustrative)

> **Note:** NSE does not officially publish a public REST API. The following endpoints are used by the NSE website and may change without notice. For production use, consider authorised data vendors.

| Endpoint | Description |
|----------|-------------|
| `/api/option-chain-indices?symbol=NIFTY` | Nifty 50 option chain data |
| `/api/option-chain-indices?symbol=BANKNIFTY` | Bank Nifty option chain data |
| `/api/option-chain-equities?symbol=RELIANCE` | Equity option chain data |
| `/api/option-chain-historical?symbol=NIFTY&date=DD-MM-YYYY` | Historical option chain snapshot |

### 7.3 Third-Party Data Vendors

| Vendor | Data Type | Reliability |
|--------|-----------|-------------|
| **Bloomberg Terminal** | Real-time option chain, Greeks, IV surface | High |
| **Reuters Eikon** | Real-time option chain, Greeks, IV surface | High |
| **NSE Authorised Data Vendors** | Real-time and historical data | High |
| **Broker Platforms** | Real-time option chain (via broker API) | Medium-High |
| **Open-Source Libraries** | Unofficial NSE API wrappers | Low (may break) |

> **Note:** For programmatic access in production, use SEBI-registered data vendors or exchange-authorised data feeds. Unofficial APIs may be unstable and violate NSE terms of service.

---

## 8. Option Chain for Different Underlyings

### 8.1 Index Option Chains

| Index | Symbol | Strike Interval | Expiry Cycle | Typical Strikes |
|-------|--------|-----------------|--------------|-----------------|
| **Nifty 50** | NIFTY | 50 points | Weekly & Monthly | 24,000 – 26,000 |
| **Bank Nifty** | BANKNIFTY | 100 points | Weekly & Monthly | 48,000 – 56,000 |
| **Nifty Financial Services** | FINNIFTY | 100 points | Weekly & Monthly | 20,000 – 26,000 |
| **Nifty Midcap Select** | MIDCPNIFTY | 50 points | Weekly & Monthly | 10,000 – 14,000 |
| **Nifty Next 50** | NIFTYNXT50 | 100 points | Monthly only | 60,000 – 80,000 |
| **Nifty IT** | NIFTYIT | 100 points | Monthly only | 30,000 – 40,000 |

### 8.2 Equity Option Chains

| Parameter | Detail |
|-----------|--------|
| **Underlyings** | Select equity stocks meeting SEBI eligibility criteria |
| **Strike Intervals** | Varies by stock price (e.g., ₹2.5, ₹5, ₹10, ₹20, ₹50, ₹100) |
| **Expiry** | Monthly only (last Thursday) |
| **Number of Stocks** | ~150–200 stocks (changes periodically) |
| **Exercise Style** | American (can be exercised any time before expiry) |
| **Settlement** | Physical delivery |

### 8.3 Key Differences: Index vs. Equity Option Chains

| Aspect | Index Option Chain | Equity Option Chain |
|--------|-------------------|---------------------|
| **Exercise Style** | European | American |
| **Settlement** | Cash | Physical delivery |
| **Expiry** | Weekly & Monthly | Monthly only |
| **Strike Intervals** | Fixed (50, 100 points) | Variable (by stock price) |
| **Liquidity** | Very high | Varies by stock |
| **Greeks Availability** | Yes | Yes |
| **IV Profile** | Smile/skew pattern | Varies by stock |

---

## 9. Strike Price Intervals

### 9.1 Standard Strike Intervals

| Underlying | Standard Interval | Notes |
|------------|------------------|-------|
| **Nifty 50** | 50 points | May be widened for deep OTM strikes |
| **Bank Nifty** | 100 points | May be widened for deep OTM strikes |
| **Nifty Financial Services** | 100 points | May be widened for deep OTM strikes |
| **Nifty Midcap Select** | 50 points | May be widened for deep OTM strikes |
| **Nifty Next 50** | 100 points | Monthly only |
| **Nifty IT** | 100 points | Monthly only |

### 9.2 Strike Interval Rules

| Rule | Description |
|------|-------------|
| **ATM Concentration** | More strikes near ATM (narrower intervals) |
| **OTM Widening** | Intervals may increase for deep OTM strikes |
| **SEBI Guidelines** | Strike intervals follow SEBI-prescribed framework |
| **Dynamic Adjustment** | Intervals may change based on underlying price level |

### 9.3 Strike Selection for Analysis

| Analysis Type | Preferred Strikes |
|---------------|-------------------|
| **Sentiment Analysis** | ATM and first 2–3 OTM strikes (highest OI) |
| **Volatility Skew** | OTM puts (25-delta) and OTM calls (25-delta) |
| **Support/Resistance** | Strikes with highest OI concentration |
| **Max Pain** | All strikes (weighted by OI) |
| **Strategy Construction** | Depends on strategy (e.g., credit spreads use OTM strikes) |

> **Dynamic Information:** Strike intervals are reviewed periodically by SEBI/NSE. Current intervals are available from the NSE option chain page.

---

## 10. Expiry Cycles and Series

### 10.1 Available Expiry Series

| Series | Description | Available For |
|--------|-------------|---------------|
| **Weekly** | Expires every Thursday | Nifty 50, Bank Nifty, Fin Nifty, Midcap Select |
| **Monthly** | Expires last Thursday of month | All index derivatives + stock derivatives |
| **Quarterly** | Expires last Thursday of Mar/Jun/Sep/Dec | Select indices |
| **Half-Yearly** | Expires last Thursday of Jun/Dec | Select indices |

### 10.2 Expiry Calendar Example

```
July 2026:
  Week 1: 02-Jul-2026 (Thursday) — Weekly Expiry
  Week 2: 09-Jul-2026 (Thursday) — Weekly Expiry
  Week 3: 16-Jul-2026 (Thursday) — Weekly Expiry
  Week 4: 23-Jul-2026 (Thursday) — Weekly Expiry
  Week 5: 30-Jul-2026 (Thursday) — Monthly Expiry (last Thursday)
```

### 10.3 Series Identification in Option Chain

| Label | Meaning |
|-------|---------|
| **24-Jul-2026** | Weekly expiry on July 24, 2026 |
| **31-Jul-2026** | Weekly expiry on July 31, 2026 |
| **28-Aug-2026** | Monthly expiry on August 28, 2026 |
| **25-Sep-2026** | Monthly expiry on September 25, 2026 |
| **26-Dec-2026** | Quarterly expiry on December 26, 2026 |

### 10.4 Number of Strikes per Expiry

| Expiry Type | Typical Number of Strikes |
|-------------|--------------------------|
| **Weekly (Near)** | 50–100 strikes (25–50 above and below ATM) |
| **Monthly** | 100–200 strikes (50–100 above and below ATM) |
| **Quarterly** | 50–100 strikes |

---

## 11. Open Interest Analysis

### 11.1 Definition and Significance

| Concept | Description |
|---------|-------------|
| **Open Interest (OI)** | Total number of outstanding option contracts that have not been closed, exercised, or expired |
| **OI Increase (+)** | New positions being opened (new buyers and sellers entering the market) |
| **OI Decrease (−)** | Positions being closed (existing buyers and sellers exiting) |
| **OI vs. Volume** | Volume counts total trades; OI counts net open positions |

### 11.2 OI Interpretation Framework

| Price Action | OI Change | Interpretation |
|-------------|-----------|----------------|
| **Price ↑** | OI ↑ | Strong bullish — new long positions being added |
| **Price ↑** | OI ↓ | Bullish exhaustion — shorts covering, longs closing |
| **Price ↓** | OI ↑ | Strong bearish — new short positions being added |
| **Price ↓** | OI ↓ | Bearish exhaustion — longs liquidating, shorts closing |
| **Price Rangebound** | OI ↑ | Accumulation / distribution — position building |
| **Price Rangebound** | OI ↓ | Indecision — positions being unwound |

### 11.3 High OI Strike Analysis

High OI strikes are significant because:

| Significance | Explanation |
|--------------|-------------|
| **Support Level** | High OI in put strikes often acts as support (put writers defend their strikes) |
| **Resistance Level** | High OI in call strikes often acts as resistance (call writers defend their strikes) |
| **Magnet Effect** | Price tends to move toward high-OI strikes near expiry (pinning) |
| **Max Pain** | The strike where total option buyer loss is minimised (often a high-OI strike) |
| **Institutional Activity** | High OI indicates institutional positioning at that level |

### 11.4 OI Concentration Analysis

```
OI Concentration % = (OI at Strike X / Total OI Across All Strikes) × 100

Interpretation:
  > 10%: Very high concentration — significant market interest
  5–10%: High concentration — notable level
  2–5%: Moderate concentration
  < 2%: Low concentration
```

### 11.5 OI Build-Up Patterns

| Pattern | Description | Signal |
|---------|-------------|--------|
| **Progressive OI Build-Up** | OI increasing steadily over multiple days | Strong conviction in direction |
| **OI Spiking** | Sudden large OI increase in a single day | Event-driven positioning |
| **OI Shift** | OI moving from one strike to adjacent strikes | Rollover of positions |
| **OI Unwinding** | OI decreasing across multiple strikes | Position closure before event/expiry |

---

## 12. Put-Call Ratio (PCR) Analysis

### 12.1 Definition

The **Put-Call Ratio (PCR)** is the ratio of put option volume or open interest to call option volume or open interest. It is a widely used sentiment indicator.

### 12.2 Types of PCR

| PCR Type | Formula | Interpretation |
|----------|---------|----------------|
| **PCR Volume** | Total Put Volume / Total Call Volume | Short-term sentiment (intraday to daily) |
| **PCR OI** | Total Put OI / Total Call OI | Medium-term sentiment (positional) |
| **PCR (Strike-wise)** | Put OI / Call OI at each individual strike | Identifies specific support/resistance levels |
| **PCR (Expiry-wise)** | Put OI / Call OI for a specific expiry | Sentiment for that expiry cycle |

### 12.3 PCR Interpretation Guide

| PCR Value | Interpretation | Contrarian Signal |
|-----------|----------------|-------------------|
| **> 1.3** | Extremely bearish (too many puts) | Potential market bottom (contrarian buy) |
| **1.0 – 1.3** | Bearish bias | Caution |
| **0.7 – 1.0** | Neutral | No clear bias |
| **0.5 – 0.7** | Bullish bias | Caution |
| **< 0.5** | Extremely bullish (too many calls) | Potential market top (contrarian sell) |

### 12.4 PCR Calculation Example

```
Nifty 50 Option Chain Data:
  Total Call OI:  2,50,00,000 contracts
  Total Put OI:   2,00,00,000 contracts
  
  PCR (OI) = 2,00,00,000 / 2,50,00,000 = 0.80
  
  Interpretation: Slightly bullish bias (more calls than puts)
```

### 12.5 PCR Limitations

| Limitation | Description |
|------------|-------------|
| **Does Not Account for Strike** | Treats all strikes equally regardless of moneyness |
| **Does Not Account for Premium** | Ignores the actual premium paid (a deep OTM put costs much less than an ATM put) |
| **Can Be Distorted** | Large institutional hedges (e.g., FII hedging) can skew PCR |
| **Not a Timing Tool** | PCR can remain extreme for extended periods |
| **Best in Conjunction** | Should be used with other indicators, not in isolation |

---

## 13. Max Pain Analysis

### 13.1 Definition

**Max Pain** (also called Maximum Pain) is the strike price at which the total value of all outstanding options (calls + puts) is minimised — i.e., the price where option buyers collectively lose the most money and option sellers (writers) gain the most.

### 13.2 Calculation Methodology

```
For each strike price:
  Call Pain = Sum of (Underlying Price − Strike) × Call OI for all strikes below
  Put Pain  = Sum of (Strike − Underlying Price) × Put OI for all strikes above
  Total Pain = Call Pain + Put Pain

Max Pain = Strike with the lowest Total Pain
```

### 13.3 Simplified Calculation Example

```
Underlying Price: 24,500

Strike  Call OI  Put OI  Call Pain (if expiry at 24,500)  Put Pain (if expiry at 24,500)  Total Pain
24400   500000   800000  (24500-24400)×500000 = 5,00,00,000  0                                 5,00,00,000
24500   1000000  1200000 0                                   0                                 0
24600   800000   600000  0                                   (24600-24500)×600000 = 6,00,00,000  6,00,00,000

Max Pain = 24,500 (lowest total pain)
```

### 13.4 Max Pain Interpretation

| Observation | Interpretation |
|-------------|----------------|
| **Price near Max Pain** | Market is "pinned" to the level where option writers profit most |
| **Price above Max Pain** | Call writers are losing; put writers are gaining |
| **Price below Max Pain** | Put writers are losing; call writers are gaining |
| **Max Pain shifts** | As OI changes, Max Pain level may move |
| **More relevant near expiry** | Max Pain effect is strongest in the last 1–2 days before expiry |

### 13.5 Max Pain Limitations

| Limitation | Description |
|------------|-------------|
| **Not a Guarantee** | Price does not always move to Max Pain |
| **OI Changes** | Max Pain changes as OI changes throughout the week |
| **Institutional Influence** | Large institutional flows can overwhelm the Max Pain effect |
| **Multiple Expiries** | Max Pain for weekly vs. monthly can differ |
| **Not a Trading Strategy** | Should not be used as the sole basis for trading decisions |

---

## 14. Implied Volatility Analysis

### 14.1 IV in the Option Chain

Implied Volatility (IV) is displayed for each strike in the option chain. It represents the market's expectation of future volatility of the underlying.

### 14.2 IV Skew Analysis

| Skew Type | Description | Market Signal |
|-----------|-------------|---------------|
| **Volatility Smile** | IV is higher for deep OTM and deep ITM strikes | Neutral — equal fear of upside and downside |
| **Volatility Skew (Put Skew)** | IV is higher for OTM puts than OTM calls | Bearish — market pricing downside risk |
| **Reverse Skew (Call Skew)** | IV is higher for OTM calls than OTM puts | Bullish — market pricing upside potential |
| **Flat Skew** | IV is similar across all strikes | Neutral — no extreme bias |

### 14.3 IV Term Structure

| Term Structure | Description | Signal |
|----------------|-------------|--------|
| **Contango (Upward Sloping)** | Near-term IV < Far-term IV | Normal — uncertainty increases with time |
| **Backwardation (Downward Sloping)** | Near-term IV > Far-term IV | Stress — near-term event or crisis |
| **Flat** | IV similar across expiries | Neutral — no near-term catalyst |

### 14.4 IV Percentile and Rank

| Metric | Description | Interpretation |
|--------|-------------|----------------|
| **IV Percentile** | Percentage of days IV was lower than current over a lookback period | > 80% = high IV; < 20% = low IV |
| **IV Rank** | (Current IV − Min IV) / (Max IV − Min IV) × 100 | Normalised measure of IV level |

### 14.5 IV Trading Implications

| IV Level | Strategy Implication |
|----------|---------------------|
| **High IV ( > 80th percentile)** | Options are expensive; prefer selling strategies (credit spreads, iron condors) |
| **Low IV ( < 20th percentile)** | Options are cheap; prefer buying strategies (long calls/puts, debit spreads) |
| **Rising IV** | Vega-positive strategies benefit (long options) |
| **Falling IV** | Vega-negative strategies benefit (short options) |
| **Steep Skew** | Tail risk strategies (put spreads, call spreads) |

---

## 15. Option Greeks in the Chain

### 15.1 Greeks Availability

| Greek | NSE Option Chain | Broker Platforms |
|-------|-----------------|------------------|
| **Delta** | Yes | Yes |
| **Gamma** | Yes | Yes |
| **Theta** | Yes | Yes |
| **Vega** | Yes | Yes |
| **Rho** | No (rarely) | Some platforms |

### 15.2 Delta Interpretation

| Delta Value | Call Option | Put Option |
|-------------|-------------|------------|
| **0.00 – 0.25** | Deep OTM | Deep OTM |
| **0.25 – 0.45** | OTM | OTM |
| **0.45 – 0.55** | ATM | ATM |
| **0.55 – 0.75** | ITM | ITM |
| **0.75 – 1.00** | Deep ITM | Deep ITM |

### 15.3 Gamma Interpretation

| Gamma Value | Significance |
|-------------|--------------|
| **High Gamma ( > 0.0005)** | Near expiry, ATM strikes — Delta changes rapidly |
| **Medium Gamma (0.0001 – 0.0005)** | 1–2 weeks to expiry, near ATM |
| **Low Gamma ( < 0.0001)** | Far from expiry, deep OTM/ITM |

### 15.4 Theta Interpretation

| Theta Value | Significance |
|-------------|--------------|
| **High Negative Theta ( < −10)** | Short-dated options (1–7 days to expiry) — rapid time decay |
| **Medium Theta (−5 to −10)** | 1–3 weeks to expiry |
| **Low Theta ( > −5)** | 1+ month to expiry — slow time decay |

### 15.5 Vega Interpretation

| Vega Value | Significance |
|-------------|--------------|
| **High Vega ( > 15)** | Longer-dated options, ATM — sensitive to IV changes |
| **Medium Vega (5–15)** | 1–4 weeks to expiry |
| **Low Vega ( < 5)** | Short-dated options, deep OTM/ITM |

### 15.6 Using Greeks from the Option Chain

| Use Case | Greeks to Monitor |
|----------|-------------------|
| **Directional Trade** | Delta (position direction), Gamma (risk of delta change) |
| **Volatility Trade** | Vega (IV exposure), Theta (time decay cost) |
| **Income Trade (Short Options)** | Theta (income), Gamma (risk), Vega (IV expansion risk) |
| **Hedging** | Delta (hedge ratio), Gamma (rebalancing frequency) |
| **Expiry Management** | Gamma (pin risk), Theta (time decay acceleration) |

---

## 16. Volume Analysis

### 16.1 Volume Interpretation

| Volume Pattern | Interpretation |
|----------------|----------------|
| **High Volume + OI Increasing** | New positions being established — trend likely to continue |
| **High Volume + OI Decreasing** | Positions being closed — trend may reverse |
| **Low Volume + OI Increasing** | Gradual position building — less conviction |
| **Low Volume + OI Decreasing** | Slow unwinding — no strong directional bias |
| **Volume Spike** | Event-driven activity — news, data release, or expiry |

### 16.2 Volume Concentration

| Metric | Formula | Interpretation |
|--------|---------|----------------|
| **Volume Concentration %** | Volume at Strike / Total Volume × 100 | Identifies most actively traded strikes |
| **Put/Call Volume Ratio** | Put Volume / Call Volume | Short-term sentiment |
| **Volume / OI Ratio** | Volume / OI | Measures turnover of open positions |

### 16.3 Volume Profile Analysis

| Pattern | Description |
|---------|-------------|
| **High Volume at ATM** | Normal trading activity |
| **High Volume at OTM Strikes** | Speculative activity or hedging |
| **High Volume at Distant Strikes** | Tail-risk hedging or lottery ticket buying |
| **Volume Clustering** | Multiple strikes with high volume — broad-based activity |

---

## 17. Change in Open Interest (OI Change)

### 17.1 Definition

**Change in Open Interest (OI Change)** is the difference between the current day's OI and the previous trading day's OI for each strike.

```
OI Change = OI Today − OI Previous Day
```

### 17.2 OI Change Interpretation

| OI Change | Price Change | Interpretation |
|-----------|--------------|----------------|
| **+OI** | **Price ↑** | New long positions (bullish) |
| **+OI** | **Price ↓** | New short positions (bearish) |
| **−OI** | **Price ↑** | Short covering (bullish exhaustion) |
| **−OI** | **Price ↓** | Long liquidation (bearish exhaustion) |

### 17.3 OI Change Analysis by Strike

| Pattern | Description |
|---------|-------------|
| **OI Adding at Higher Strikes (Calls)** | Resistance building — call writers active |
| **OI Adding at Lower Strikes (Puts)** | Support building — put writers active |
| **OI Unwinding at Key Strikes** | Support/resistance levels weakening |
| **OI Shift to Adjacent Strikes** | Position rolling to new levels |

### 17.4 OI Change vs. Volume

| Scenario | Interpretation |
|----------|----------------|
| **High Volume + High OI Change** | Significant new positioning |
| **High Volume + Low OI Change** | Day trading / intraday activity (positions closed same day) |
| **Low Volume + High OI Change** | Institutional position building (less frequent but larger) |
| **Low Volume + Low OI Change** | Low activity / holiday period |

---

## 18. Premium and Margin Calculations

### 18.1 Premium Calculation

```
Option Premium (₹) = LTP × Lot Size

Example:
  Nifty 50 Option LTP:    156.75
  Lot Size:                25
  Premium per Lot:         156.75 × 25 = ₹3,918.75
```

### 18.2 Contract Value Calculation

```
Contract Value (₹) = Underlying Price × Lot Size

Example:
  Nifty 50 Index Level:    24,500
  Lot Size:                25
  Contract Value:          24,500 × 25 = ₹6,12,500
```

### 18.3 Margin for Option Sellers

For short options, margin is calculated as:

```
Total Margin = SPAN Margin + ELM (Extreme Loss Margin) + Net Option Premium

Where:
  SPAN Margin: Risk-based margin (scenario analysis)
  ELM: Fixed percentage of contract value
  Net Option Premium: Premium received from short options
```

### 18.4 Cost of Carry (Futures)

```
Futures Price = Spot Price × e^(r × t)

Where:
  r = Risk-free rate (typically ~6–7% in India)
  t = Time to expiry (in years)
```

### 18.5 Break-Even Points

| Strategy | Break-Even Calculation |
|----------|------------------------|
| **Long Call** | Strike + Premium Paid |
| **Long Put** | Strike − Premium Paid |
| **Short Call** | Strike + Premium Received |
| **Short Put** | Strike − Premium Received |

---

## 19. Trading Strategies Using Option Chain

### 19.1 Directional Strategies

| Strategy | Option Chain Input | Strike Selection |
|----------|-------------------|------------------|
| **Long Call (Bullish)** | IV level (buy when IV low), OI trend | ATM or slightly OTM |
| **Long Put (Bearish)** | IV level (buy when IV low), OI trend | ATM or slightly OTM |
| **Bull Call Spread** | OI resistance level, credit/debit preference | Buy lower strike, sell higher strike |
| **Bear Put Spread** | OI support level, credit/debit preference | Buy higher strike, sell lower strike |

### 19.2 Non-Directional Strategies

| Strategy | Option Chain Input | Strike Selection |
|----------|-------------------|------------------|
| **Short Straddle** | High IV, rangebound market expectation | ATM strike (both call and put) |
| **Short Strangle** | High IV, rangebound market expectation | OTM call + OTM put |
| **Iron Condor** | High IV, defined risk | OTM put spread + OTM call spread |
| **Long Straddle** | Low IV, expected large move | ATM strike (both call and put) |
| **Calendar Spread** | Term structure analysis | Same strike, different expiry |

### 19.3 Income Strategies

| Strategy | Option Chain Input | Strike Selection |
|----------|-------------------|------------------|
| **Covered Call** | OI resistance level | OTM call (strike above expected range) |
| **Cash-Secured Put** | OI support level | OTM put (strike below expected range) |
| **Put Credit Spread** | OI support level, credit target | OTM put spread |
| **Call Credit Spread** | OI resistance level, credit target | OTM call spread |

### 19.4 Volatility Strategies

| Strategy | Option Chain Input | Strike Selection |
|----------|-------------------|------------------|
| **Vega Long (Buy Options)** | Low IV percentile | ATM (highest vega) |
| **Vega Short (Sell Options)** | High IV percentile | OTM (lower gamma risk) |
| **Volatility Arbitrage** | IV skew, IV term structure | Mismatched IV strikes/expiries |

---

## 20. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of Option Chain understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **Option chain structure** | Calls on left, puts on right, strike in centre |
| 2 | **Bid-Ask spread** | Difference between best bid and best ask; indicates liquidity |
| 3 | **Open Interest (OI)** | Total outstanding contracts not yet closed or expired |
| 4 | **Change in OI** | Difference in OI from previous trading day |
| 5 | **Volume** | Number of contracts traded in the current session |
| 6 | **Last Traded Price (LTP)** | Price of the most recent trade |
| 7 | **Implied Volatility (IV)** | Market's expectation of future volatility |
| 8 | **Option Greeks** | Delta, Gamma, Theta, Vega (available in option chain) |
| 9 | **Put-Call Ratio (PCR)** | Ratio of put volume/OI to call volume/OI |
| 10 | **Max Pain** | Strike where total option buyer loss is minimised |
| 11 | **Strike Price** | Predetermined price at which option can be exercised |
| 12 | **Expiry Date** | Date on which option contract expires |
| 13 | **Moneyness** | ITM, ATM, OTM classification |
| 14 | **European exercise (index)** | Index options can only be exercised at expiry |
| 15 | **Cash settlement (index)** | Index options settle in cash, not physical delivery |
| 16 | **Weekly expiry on Thursday** | Weekly index options expire every Thursday |
| 17 | **Monthly expiry on last Thursday** | Monthly index options expire on last Thursday |
| 18 | **OI concentration analysis** | High OI strikes act as support/resistance |
| 19 | **IV skew analysis** | Difference in IV across strikes indicates market bias |
| 20 | **Premium = Intrinsic Value + Time Value** | Fundamental option pricing relationship |

---

## 21. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 21.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Strike Prices Available** | Weekly (new series) | NSE option chain page |
| **Strike Intervals** | Periodic (via NSE circulars) | NSE circulars |
| **Lot Sizes** | As per SEBI/NSE circulars | NSE circulars |
| **Expiry Dates** | Weekly / Monthly | NSE derivative market page |
| **Number of Strikes** | Changes with underlying price | NSE option chain page |
| **OI Data** | Real-time | NSE option chain |
| **Volume Data** | Real-time | NSE option chain |
| **IV Data** | Real-time | NSE option chain |
| **Greeks Data** | Real-time | NSE option chain |
| **Underlying Price** | Real-time | NSE live market |
| **Available Underlyings for F&O** | Periodic (SEBI approval) | NSE F&O page |
| **Equity Stocks with Options** | Periodic (SEBI review) | NSE F&O page |

### 21.2 Instructions for Verification

1. **Current Option Chain Data**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select the desired underlying.
2. **Lot Sizes & Contract Specs**: Check latest NSE circular at [https://www.nseindia.com](https://www.nseindia.com) → Regulations → Circulars.
3. **Available F&O Stocks**: Available at [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market).
4. **Historical Option Chain Data**: Download from NSE historical data page.
5. **Margin Data**: Download SPAN margin files from NSE website.

### 21.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **Strike Intervals** | SEBI may change strike interval framework |
| **Lot Sizes** | Periodic rationalisation to maintain contract value |
| **Expiry Days** | SEBI has discussed changing expiry day for risk management |
| **New Underlyings** | Additional indices/stocks may receive F&O approval |
| **Data Feed Changes** | NSE may update API endpoints or data format |
| **Regulatory Changes** | SEBI may mandate additional data fields or change display format |

---

## 22. Official Resources

### 22.1 NSE Option Chain Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time option chain for all underlyings |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | F&O segment data, volumes, OI |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical option chain data downloads |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | Live underlying prices |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | Official circulars (lot size, contract specs) |

### 22.2 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) | Index methodology documents |

### 22.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | All SEBI regulatory circulars |

### 22.4 Data and Analytics

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Data Vendors** | [https://www.nseindia.com/market-data/data-vendors](https://www.nseindia.com/market-data/data-vendors) | Authorised data vendor list |
| **NSE Bhavcopy** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | End-of-day F&O bhavcopy (CSV) |

---

## 23. Cross References

### 23.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism, order types |
| **NIFTY.md** | `knowledge_base/indian_market/NIFTY.md` | Nifty index family, methodology, governance |
| **BANKNIFTY.md** | `knowledge_base/indian_market/BANKNIFTY.md` | Bank Nifty index, methodology, derivatives |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 23.2 Book-Based Concepts (Options Theory)

For the theoretical foundations of options trading that apply to option chain analysis, refer to:

| Book | Applies To |
|------|------------|
| **Natenberg** (Option Volatility & Pricing) | Option pricing, Greeks, volatility, IV analysis, skew |
| **Sinclair OTP** (Option Trading) | Pricing models, volatility dynamics, risk management |
| **Sinclair PO** (Positional Option Trading) | Trade structuring, sizing, exit rules |
| **Sinclair VT** (Volatility Trading) | Volatility surface, regime identification, vega strategies |
| **Macmillan** (Options as a Strategic Investment) | Comprehensive options strategies, advanced structures |

### 23.3 Key Connections to Existing Concepts

| Existing Concept | Option Chain Context |
|-----------------|---------------------|
| **Implied Volatility (VOL-001)** | IV data for each strike in the option chain |
| **Option Pricing (CPT-001)** | LTP, Bid, Ask prices in the chain reflect market pricing |
| **Delta Hedging (STR-020)** | Delta values from option chain used for hedge ratio |
| **Volatility Skew (VOL-004)** | Observable across strikes in the option chain IV column |
| **Time Decay / Theta (GRK-004)** | Theta values in option chain for each strike/expiry |
| **Open Interest (MKT-010)** | OI column in option chain for sentiment analysis |
| **Put-Call Ratio (MKT-011)** | Calculated from option chain OI/volume data |
| **Max Pain (MKT-012)** | Calculated from option chain OI data |
| **Position Sizing (RSK-010)** | Lot size determines contract value from option chain |
| **Risk Management (RSK)** | Greeks from option chain used for risk assessment |

### 23.4 Key Connections to Automation

| Automation Context | Relevance |
|--------------------|-----------|
| **Option Chain Data Feed** | Primary data source for automated options trading systems |
| **Real-Time Analytics** | PCR, Max Pain, OI concentration calculated from live chain data |
| **Strategy Automation** | Strike selection, premium calculation, margin estimation |
| **Risk Monitoring** | Real-time Greeks tracking from option chain data |

---

## 24. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Option Chain document.

### High Priority Keywords

```
option chain, nse option chain, options chain, option chain data, option chain structure,
option chain fields, strike price, expiry date, last traded price, ltp, bid price, ask price,
bid ask spread, open interest, oi, change in oi, volume traded, implied volatility, iv,
option greeks, delta, gamma, theta, vega, put call ratio, pcr, max pain,
option chain analysis, oi analysis, volume analysis, iv analysis, greeks analysis,
nifty option chain, bank nifty option chain, index options, equity options
```

### Medium Priority Keywords

```
option chain layout, calls and puts, strike intervals, expiry cycles, weekly expiry,
monthly expiry, quarterly expiry, oi concentration, high oi strikes, support resistance,
pcr volume, pcr oi, pcr interpretation, max pain calculation, iv skew, volatility smile,
iv term structure, iv percentile, iv rank, option premium, intrinsic value, time value,
contract value, lot size, margin calculation, span margin, elm,
option chain api, nse option chain json, nse data feed, historical option chain
```

### Low Priority (Contextual)

```
option chain history, nse option chain evolution, option chain colour coding,
moneyness, itm, atm, otm, break even point, probability of profit,
option strategies using chain, directional strategies, non directional strategies,
income strategies, volatility strategies, covered call, cash secured put,
credit spread, debit spread, iron condor, straddle, strangle,
nse bhavcopy, f&o bhavcopy, nse historical data, data vendors,
sebi option chain guidelines, regulatory framework options
```

---

## 25. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | OPTIONCHAIN-REF-v1.0 |
| **Title** | Option Chain — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Primary Source** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) (official NSE option chain page) |
| **Supporting Sources** | [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI) |
| **Source Authority** | NSE Limited (primary); NSE Indices Limited (index data); SEBI (regulatory) |
| **Last Reviewed** | 2026-07-17 |
| **Review Cycle** | 6 months (or earlier when significant data structure/regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Market Data / Options Trading / Analytical Tools |
| **Preceding Documents** | NSE.md, NIFTY.md, BANKNIFTY.md (knowledge_base/indian_market/) |
| **Successor Documents** | None planned |

---

## 26. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-17 | AI Trading KB | Initial creation. All sections populated from NSE option chain, Nifty Indices, and SEBI official sources. |

---

## 27. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All option chain data, contract specifications, lot sizes, strike intervals, and regulatory details are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current option chain data, contract specifications, and regulatory rules from the **official NSE website** and **SEBI circulars** before trading.
> 5. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.
> 6. Option chain analysis (PCR, Max Pain, OI analysis) are **analytical tools**, not guaranteed predictive indicators. They should be used in conjunction with other analysis methods.
> 7. The NSE does not officially publish a public REST API. Unofficial API endpoints may change without notice and should not be relied upon for production systems.

---

## Appendix A: Option Chain — Quick Reference Table

### Standard Data Fields

| # | Field | Call Column | Put Column | Data Type |
|---|-------|-------------|------------|-----------|
| 1 | Open Interest (OI) | ✓ | ✓ | Integer |
| 2 | Change in OI | ✓ | ✓ | Signed Integer |
| 3 | Volume | ✓ | ✓ | Integer |
| 4 | Implied Volatility (IV) | ✓ | ✓ | Percentage |
| 5 | Last Traded Price (LTP) | ✓ | ✓ | Decimal |
| 6 | Net Change | ✓ | ✓ | Signed Decimal |
| 7 | Bid Quantity | ✓ | ✓ | Integer |
| 8 | Bid Price | ✓ | ✓ | Decimal |
| 9 | Ask Price | ✓ | ✓ | Decimal |
| 10 | Ask Quantity | ✓ | ✓ | Integer |
| 11 | Strike Price | Centre | Centre | Decimal |
| 12 | Underlying Price | Header | Header | Decimal |
| 13 | Delta | ✓ | ✓ | Decimal |
| 14 | Gamma | ✓ | ✓ | Decimal |
| 15 | Theta | ✓ | ✓ | Decimal |
| 16 | Vega | ✓ | ✓ | Decimal |

### Key Analytical Ratios

| Ratio | Formula | Purpose |
|-------|---------|---------|
| **PCR (OI)** | Total Put OI / Total Call OI | Medium-term sentiment |
| **PCR (Volume)** | Total Put Volume / Total Call Volume | Short-term sentiment |
| **OI Concentration %** | OI at Strike / Total OI × 100 | Identify key levels |
| **Volume / OI Ratio** | Volume / OI | Position turnover |
| **Bid-Ask Spread %** | (Ask − Bid) / Mid Price × 100 | Liquidity measure |

### Expiry Schedule

| Expiry Type | Day | Frequency |
|-------------|-----|-----------|
| **Weekly** | Thursday | Every week |
| **Monthly** | Last Thursday of month | Once per month |
| **Quarterly** | Last Thursday of Mar/Jun/Sep/Dec | Quarterly |

---

## Appendix B: Option Chain Resource Links

| Resource | URL |
|----------|-----|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) |

---

> _End of OPTION_CHAIN.md — Option Chain Reference Document_