# Contract Specifications — Reference Document

> **Purpose:** Authoritative reference on NSE derivative contract specifications — structure, components, lifecycle, rules, and regulatory framework governing index and stock options and futures — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com/products-services/equity-derivatives-contract-specifications](https://www.nseindia.com/products-services/equity-derivatives-contract-specifications) (official NSE Contract Specifications)
> **Supporting Sources:** [https://www.nseclearing.in](https://www.nseclearing.in) (NSE Clearing), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-18

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Purpose of Contract Specifications](#2-purpose-of-contract-specifications)
3. [Contract Components](#3-contract-components)
4. [Underlying Asset](#4-underlying-asset)
5. [Trading Symbol](#5-trading-symbol)
6. [Expiry Structure](#6-expiry-structure)
7. [Weekly Contracts](#7-weekly-contracts)
8. [Monthly Contracts](#8-monthly-contracts)
9. [Long-Term Contracts](#9-long-term-contracts)
10. [Strike Prices](#10-strike-prices)
11. [Strike Intervals](#11-strike-intervals)
12. [Tick Size](#12-tick-size)
13. [Lot Size](#13-lot-size)
14. [Contract Multiplier](#14-contract-multiplier)
15. [Exercise Style](#15-exercise-style)
16. [Settlement Type](#16-settlement-type)
17. [Trading Unit](#17-trading-unit)
18. [Contract Lifecycle](#18-contract-lifecycle)
19. [Contract Listing Rules](#19-contract-listing-rules)
20. [Delisting Rules](#20-delisting-rules)
21. [Corporate Action Adjustments](#21-corporate-action-adjustments)
22. [Eligible Underlyings](#22-eligible-underlyings)
23. [Index Option Contracts](#23-index-option-contracts)
24. [Stock Option Contracts](#24-stock-option-contracts)
25. [Futures Contract Specifications](#25-futures-contract-specifications)
26. [Important NSE Circular References](#26-important-nse-circular-references)
27. [Common Misconceptions](#27-common-misconceptions)
28. [Practical Trading Implications](#28-practical-trading-implications)
29. [Best Practices](#29-best-practices)
30. [Stable Concepts](#30-stable-concepts)
31. [Dynamic Information](#31-dynamic-information)
32. [Official Resources](#32-official-resources)
33. [Cross References](#33-cross-references)
34. [Knowledge Graph Relationships](#34-knowledge-graph-relationships)
35. [AI Retrieval Keywords](#35-ai-retrieval-keywords)
36. [Metadata](#36-metadata)
37. [Version History](#37-version-history)
38. [Disclaimer](#38-disclaimer)
39. [Glossary](#39-glossary)
40. [FAQ](#40-faq)

---

## 1. Introduction

| Field | Value |
|-------|-------|
| **Document Domain** | Derivative Contract Specifications |
| **Primary Exchange** | National Stock Exchange of India (NSE) |
| **Regulator** | Securities and Exchange Board of India (SEBI) |
| **Clearing Corporation** | NSE Clearing Limited (formerly NSCCL) |
| **Product Categories** | Index Derivatives, Stock Derivatives |
| **Contract Types** | Futures, Options (Call & Put) |
| **Applicable Segment** | Futures & Options (F&O) Segment |

**Contract Specifications** are the official set of terms and conditions that define every aspect of a derivative contract traded on the exchange. They specify the underlying asset, contract size, expiry cycle, strike price intervals, tick size, settlement method, exercise style, and all other parameters that govern how the contract is traded, cleared, and settled.

Every derivative contract on NSE is defined by its contract specification. These specifications are established by the exchange in consultation with SEBI and are subject to change via official circulars. Traders must verify current specifications before trading, as parameters such as lot size, strike intervals, and eligible securities change periodically.

### Importance of Contract Specifications

| Aspect | Significance |
|--------|-------------|
| **Standardisation** | Ensures all contracts of the same type are identical and interchangeable |
| **Transparency** | All market participants have access to the same contract terms |
| **Risk Management** | Margins, position limits, and risk parameters are based on contract specifications |
| **Liquidity** | Standardised contracts concentrate liquidity in specific series |
| **Regulatory Compliance** | Specifications ensure compliance with SEBI regulations |
| **Operational Efficiency** | Clearing and settlement processes are standardised across contracts |

---

## 2. Purpose of Contract Specifications

### 2.1 Why Contract Specifications Exist

Contract specifications serve several critical functions in the derivatives market:

| Function | Description |
|----------|-------------|
| **Standardisation** | All contracts of the same type have identical terms, enabling fungibility and liquidity |
| **Legal Certainty** | Every traded contract has clearly defined rights and obligations |
| **Risk Parameter Definition** | Margins, position limits, and exposure are calculated based on specifications |
| **Market Integrity** | Prevents customised contracts that could create information asymmetry |
| **Operational Uniformity** | Clearing, settlement, and reporting processes are standardised |

### 2.2 Who Defines Contract Specifications

| Authority | Role |
|-----------|------|
| **SEBI** | Sets regulatory framework for contract design (eligibility, lot size rules, expiry structure) |
| **NSE** | Defines and publishes contract specifications for each underlying |
| **NSE Clearing** | Defines margin parameters and settlement rules based on contract specifications |

### 2.3 How Specifications Change

Contract specifications are not static. They change via:

- **SEBI Circulars**: Regulatory changes to lot size rules, expiry structure, eligibility criteria.
- **NSE Circulars**: Exchange-level changes to strike intervals, contract months, trading parameters.
- **Periodic Reviews**: Lot sizes and strike intervals are reviewed periodically based on market conditions.
- **Corporate Actions**: Adjustments to contract specifications due to stock splits, bonuses, mergers.

> **Important:** All changes to contract specifications are communicated through official NSE and SEBI circulars. Traders must monitor these circulars for updates.

---

## 3. Contract Components

### 3.1 Anatomy of a Derivative Contract

Every derivative contract on NSE is defined by the following components:

```
Derivative Contract Components:

┌─────────────────────────────────────────────────────────────┐
│                    DERIVATIVE CONTRACT                       │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  UNDERLYING ASSET                                    │    │
│  │  • Index (Nifty 50, Bank Nifty, etc.)                │    │
│  │  • Stock (Individual equity)                         │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  CONTRACT TYPE                                       │    │
│  │  • Futures                                           │    │
│  │  • Options (Call / Put)                              │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  EXPIRY                                              │    │
│  │  • Weekly (Thursday)                                 │    │
│  │  • Monthly (Last Thursday)                           │    │
│  │  • Quarterly / Half-Yearly                           │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  STRIKE PRICE (Options Only)                         │    │
│  │  • ATM / ITM / OTM strikes                           │    │
│  │  • Fixed intervals (50, 100, etc.)                   │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  LOT SIZE / MULTIPLIER                               │    │
│  │  • Number of units per contract                      │    │
│  │  • Determines contract value                         │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  EXERCISE STYLE                                       │    │
│  │  • European (Index Options)                          │    │
│  │  • American (Stock Options)                          │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  SETTLEMENT                                          │    │
│  │  • Cash Settlement (Index Derivatives)               │    │
│  │  • Physical Delivery (Stock Derivatives)             │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  TRADING PARAMETERS                                  │    │
│  │  • Tick Size (₹0.05)                                 │    │
│  │  • Trading Hours                                     │    │
│  │  • Price Bands                                       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 Component Summary Table

| Component | Description | Stable/Dynamic |
|-----------|-------------|----------------|
| **Underlying Asset** | The index or stock on which the derivative is based | Stable (concept) |
| **Contract Type** | Futures or Options (Call/Put) | Stable |
| **Expiry Date** | Date on which the contract ceases to exist | Dynamic (per series) |
| **Strike Price** | Predetermined price for option exercise | Dynamic (per series) |
| **Lot Size** | Number of units per contract | Dynamic (changes via circulars) |
| **Tick Size** | Minimum price movement | Stable (₹0.05) |
| **Exercise Style** | European or American | Stable (per product) |
| **Settlement Type** | Cash or Physical | Stable (per product) |
| **Trading Hours** | Market timings | Dynamic (subject to change) |

---

## 4. Underlying Asset

### 4.1 Definition

The **Underlying Asset** is the financial instrument on which a derivative contract is based. The value of the derivative is derived from the price movements of this underlying asset.

### 4.2 Types of Underlyings on NSE

| Type | Examples | Description |
|------|----------|-------------|
| **Indices** | Nifty 50, Bank Nifty, Nifty Financial Services, Nifty Midcap Select, Nifty IT, Nifty Next 50 | Baskets of stocks representing market segments |
| **Individual Stocks** | RELIANCE, TCS, HDFCBANK, INFY, ICICIBANK, etc. | Equity shares of companies meeting SEBI eligibility |

### 4.3 Index Underlyings

| Index | Type | Derivatives Available | Notes |
|-------|------|----------------------|-------|
| **Nifty 50** | Broad Market | Futures, Options (Weekly & Monthly) | Flagship index |
| **Bank Nifty** | Sectoral | Futures, Options (Weekly & Monthly) | Banking sector |
| **Nifty Financial Services** | Sectoral | Futures, Options (Weekly & Monthly) | Financial sector |
| **Nifty Midcap Select** | Sectoral | Futures, Options (Weekly & Monthly) | Midcap segment |
| **Nifty IT** | Sectoral | Futures, Options (Monthly) | IT sector |
| **Nifty Next 50** | Broad Market | Futures, Options (Monthly) | Next 50 companies |

### 4.4 Stock Underlyings

Individual stocks eligible for derivatives trading must meet SEBI's eligibility criteria, which include:

- **Liquidity**: Minimum average daily turnover and trading frequency.
- **Market Capitalisation**: Minimum free-float market capitalisation.
- **Derivative Volume**: Minimum average daily derivative turnover.
- **Surveillance**: No adverse surveillance actions.

> **Note:** The list of eligible stocks changes periodically via SEBI circulars. Verify the current list from official NSE sources.

---

## 5. Trading Symbol

### 5.1 Definition

The **Trading Symbol** is the unique identifier assigned to each derivative contract series on the exchange. It encodes the underlying, contract type, expiry month, and (for options) the strike price.

### 5.2 Symbol Structure

```
Futures Symbol Structure:
  UNDERLYING + EXPIRY + FUTURES

  Example: NIFTY24AUGFUT
    NIFTY   = Underlying (Nifty 50)
    24      = Year (2024)
    AUG     = Expiry Month (August)
    FUT     = Futures

Options Symbol Structure:
  UNDERLYING + EXPIRY + STRIKE + OPTION TYPE

  Example: NIFTY24AUG24500CE
    NIFTY   = Underlying (Nifty 50)
    24      = Year (2024)
    AUG     = Expiry Month (August)
    24500   = Strike Price
    CE      = Call European (CE) / PE = Put European

Stock Options Example:
  RELIANCE24AUG3000CE
    RELIANCE = Underlying Stock
    24       = Year (2024)
    AUG      = Expiry Month (August)
    3000     = Strike Price
    CE       = Call European
```

### 5.3 Symbol Components

| Component | Description | Example Values |
|-----------|-------------|----------------|
| **Underlying** | Ticker symbol of the index or stock | NIFTY, BANKNIFTY, RELIANCE, TCS |
| **Year** | Last two digits of the year | 24, 25, 26 |
| **Month** | Three-letter month abbreviation | JAN, FEB, MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC |
| **Strike (Options)** | Strike price in points | 24500, 50000, 3000 |
| **Option Type** | CE (Call European), PE (Put European) | CE, PE |
| **Contract Type** | FUT (Futures) | FUT |

### 5.4 Trading Symbol Examples

| Contract | Symbol |
|----------|--------|
| Nifty 50 Futures (August 2024) | NIFTY24AUGFUT |
| Nifty 50 Call Option (August 2024, Strike 24,500) | NIFTY24AUG24500CE |
| Bank Nifty Put Option (August 2024, Strike 50,000) | BANKNIFTY24AUG50000PE |
| Reliance Futures (August 2024) | RELIANCE24AUGFUT |
| Reliance Call Option (August 2024, Strike 3,000) | RELIANCE24AUG3000CE |

---

## 6. Expiry Structure

### 6.1 Definition

The **Expiry Structure** defines the schedule of expiration dates for derivative contracts. NSE offers a multi-layered expiry structure with weekly, monthly, and long-term contracts.

### 6.2 Expiry Hierarchy

```
Expiry Structure Hierarchy:

                    ┌─────────────────────┐
                    │    EXPIRY TYPES      │
                    └─────────────────────┘
                              │
            ┌─────────────────┼─────────────────┐
            │                 │                 │
            ▼                 ▼                 ▼
    ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
    │   WEEKLY     │  │   MONTHLY    │  │   LONG-TERM  │
    │  Expiry      │  │  Expiry      │  │  Expiry      │
    └──────────────┘  └──────────────┘  └──────────────┘
            │                 │                 │
            ▼                 ▼                 ▼
    ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
    │ Every Thursday│  │ Last Thursday│  │ Quarterly /  │
    │ (Weekly)     │  │ of Month     │  │ Half-Yearly  │
    └──────────────┘  └──────────────┘  └──────────────┘
```

### 6.3 Expiry Day Rules

| Rule | Description |
|------|-------------|
| **Standard Expiry Day** | Thursday |
| **Weekly Expiry** | Every Thursday (for eligible indices) |
| **Monthly Expiry** | Last Thursday of the month |
| **Holiday Rule** | If Thursday is a trading holiday, expiry is on the preceding trading day |
| **Trading Hours on Expiry** | Same as regular trading hours (9:15 AM – 3:30 PM) |
| **Final Settlement Price** | Based on the closing price of the underlying on expiry day |

### 6.4 Expiry Calendar Example

```
Illustrative Expiry Calendar (July 2026):

Week    Date        Day     Expiry Type
────    ────        ───     ───────────
Week 1  02-Jul-26   Thu     Weekly (Nifty, Bank Nifty, Fin Nifty, Midcap)
Week 2  09-Jul-26   Thu     Weekly
Week 3  16-Jul-26   Thu     Weekly
Week 4  23-Jul-26   Thu     Weekly
Week 5  30-Jul-26   Thu     Weekly + Monthly (Last Thursday)
```

> **Note:** The weekly expiry schedule is subject to change via NSE circulars. Verify current schedule from official sources.

---

## 7. Weekly Contracts

### 7.1 Definition

**Weekly Contracts** are derivative contracts that expire every Thursday. They provide short-term exposure and are the most actively traded contracts on NSE.

### 7.2 Weekly Contract Availability

| Index | Weekly Expiry Available | Since |
|-------|------------------------|-------|
| **Nifty 50** | Yes | 2017 |
| **Bank Nifty** | Yes | 2019 |
| **Nifty Financial Services** | Yes | 2021 |
| **Nifty Midcap Select** | Yes | 2022 |

### 7.3 Weekly Contract Specifications

| Parameter | Specification |
|-----------|---------------|
| **Expiry Day** | Thursday |
| **Trading Cycle** | 1 week (new series listed every Monday/Tuesday) |
| **Number of Weekly Series** | Typically 1–2 weekly series available simultaneously |
| **Settlement** | Cash settlement (index) |
| **Exercise Style** | European (index options) |

### 7.4 Weekly Contract Lifecycle

```
Weekly Contract Timeline:

Monday (T-10): New weekly series listed
    ↓
Tuesday-Friday: Trading in the series
    ↓
Monday-Tuesday: OI builds; gamma increases
    ↓
Wednesday: Gamma peaks; theta accelerates
    ↓
Thursday (Expiry): Final trading day; settlement
    ↓
Friday: New series begins for next week
```

### 7.5 Trading Implications of Weekly Contracts

| Implication | Description |
|-------------|-------------|
| **High Gamma** | Gamma is very high near weekly expiry (last 2 days) |
| **Fast Theta Decay** | Time decay accelerates significantly in the last week |
| **Low Vega** | Vega is very low for weekly options (3–7 DTE) |
| **OI Rollover** | Positions are rolled to the next weekly series every Thursday |
| **Expiry Day Volatility** | Increased volatility on expiry day due to position squaring |

---

## 8. Monthly Contracts

### 8.1 Definition

**Monthly Contracts** are derivative contracts that expire on the last Thursday of each month. They represent the primary contract series for longer-term positioning.

### 8.2 Monthly Contract Availability

| Instrument | Monthly Expiry Available |
|------------|------------------------|
| **Nifty 50** | Yes (Futures & Options) |
| **Bank Nifty** | Yes (Futures & Options) |
| **Nifty Financial Services** | Yes (Futures & Options) |
| **Nifty Midcap Select** | Yes (Futures & Options) |
| **Nifty IT** | Yes (Futures & Options) |
| **Nifty Next 50** | Yes (Futures & Options) |
| **All Eligible Stocks** | Yes (Futures & Options) |

### 8.3 Monthly Contract Specifications

| Parameter | Specification |
|-----------|---------------|
| **Expiry Day** | Last Thursday of the month |
| **Trading Cycle** | 1 month (3 monthly serial contracts available) |
| **Number of Monthly Series** | 3 serial months + 3 quarterly months |
| **Settlement** | Cash (index), Physical (stocks) |
| **Exercise Style** | European (index), American (stocks) |

### 8.4 Monthly Contract Lifecycle

```
Monthly Contract Timeline:

Day 1 (Expiry+1): New monthly series listed
    ↓
Week 1-2: OI builds; liquidity increases
    ↓
Week 3: Maximum OI and liquidity
    ↓
Week 4: Rollover begins; OI shifts to next month
    ↓
Last Thursday: Expiry; final settlement
    ↓
Next Day: New monthly series becomes near-month
```

### 8.5 Monthly vs. Weekly Comparison

| Aspect | Weekly | Monthly |
|--------|--------|---------|
| **Time to Expiry** | 1–7 days | 1–4 weeks |
| **Gamma** | Very high (near expiry) | Moderate |
| **Theta** | Very fast decay | Slower decay |
| **Vega** | Very low | Moderate |
| **Premium** | Lower absolute premium | Higher absolute premium |
| **Liquidity** | Very high (most active) | High |
| **Best For** | Short-term trading, scalping | Positional trading, hedging |

---

## 9. Long-Term Contracts

### 9.1 Definition

**Long-Term Contracts** are derivative contracts with expiry beyond the next three serial months. They include quarterly and half-yearly expiries.

### 9.2 Long-Term Contract Availability

| Contract Type | Availability |
|---------------|--------------|
| **Quarterly Futures** | Available for major indices and stocks |
| **Quarterly Options** | Available for major indices |
| **Half-Yearly Futures** | Available for major indices |
| **Half-Yearly Options** | Limited availability |

### 9.3 Long-Term Contract Specifications

| Parameter | Specification |
|-----------|---------------|
| **Expiry Cycle** | Quarterly (Mar, Jun, Sep, Dec) and Half-Yearly |
| **Trading Cycle** | Up to 3 quarterly + 2 half-yearly contracts |
| **Settlement** | Cash (index), Physical (stocks) |
| **Premium** | Higher absolute premium due to longer time to expiry |
| **Vega** | Higher vega (more sensitive to IV changes) |

### 9.4 Trading Implications of Long-Term Contracts

| Implication | Description |
|-------------|-------------|
| **Higher Vega** | Long-term options are more sensitive to IV changes |
| **Slower Theta** | Time decay is slower for long-term options |
| **Lower Liquidity** | Liquidity is lower than near-month contracts |
| **Wider Spreads** | Bid-ask spreads are wider for far-month contracts |
| **Portfolio Hedging** | Used for longer-term portfolio protection |

---

## 10. Strike Prices

### 10.1 Definition

The **Strike Price** (or exercise price) is the predetermined price at which the option holder can buy (call) or sell (put) the underlying asset upon exercise. It is a fixed component of the option contract.

### 10.2 Strike Price Types

| Type | Description | Example (Nifty 50) |
|------|-------------|-------------------|
| **ATM (At-the-Money)** | Strike closest to the current underlying price | 24,500 (if Nifty = 24,505) |
| **ITM (In-the-Money)** | Call: Strike below current price; Put: Strike above current price | Call: 24,400; Put: 24,600 |
| **OTM (Out-of-the-Money)** | Call: Strike above current price; Put: Strike below current price | Call: 24,600; Put: 24,400 |

### 10.3 Strike Price Availability

NSE lists strikes for each expiry based on the current underlying price:

```
Strike Generation Rule:

For each expiry, strikes are generated at fixed intervals
around the current underlying price.

Example (Nifty 50, Current Price = 24,505, Strike Interval = 50):

Available Strikes:
  24,000  24,050  24,100  24,150  24,200  24,250  24,300
  24,350  24,400  24,450  24,500  24,550  24,600  24,650
  24,700  24,750  24,800  24,850  24,900  24,950  25,000

  ATM: 24,500 (closest to 24,505)
  ITM Calls: 24,500 and below
  OTM Calls: 24,550 and above
  ITM Puts: 24,500 and above
  OTM Puts: 24,450 and below
```

### 10.4 Strike Addition Rules

| Rule | Description |
|------|-------------|
| **New Strikes Added** | When the underlying price moves significantly, new strikes are added |
| **Strike Range** | Typically ±3–5 standard deviations from the current price |
| **Weekly vs. Monthly** | Weekly expiries may have fewer strikes than monthly |
| **Stock Options** | Strike intervals vary by stock price range |

---

## 11. Strike Intervals

### 11.1 Definition

**Strike Interval** is the difference between consecutive strike prices for a given underlying. It determines the granularity of available strikes.

### 11.2 Strike Intervals by Instrument

| Instrument | Typical Strike Interval | Notes |
|------------|------------------------|-------|
| **Nifty 50** | 50 points | May increase for far OTM strikes |
| **Bank Nifty** | 100 points | May increase for far OTM strikes |
| **Nifty Financial Services** | 50 points | May increase for far OTM strikes |
| **Nifty Midcap Select** | 25 points | May increase for far OTM strikes |
| **Nifty IT** | 50 points | May increase for far OTM strikes |
| **Nifty Next 50** | 50 points | May increase for far OTM strikes |
| **Stock Options (High Price)** | ₹20–₹50 | Depends on stock price |
| **Stock Options (Medium Price)** | ₹10–₹20 | Depends on stock price |
| **Stock Options (Low Price)** | ₹2.50–₹5 | Depends on stock price |

> **Note:** Strike intervals are subject to change via NSE circulars. Verify current intervals from official sources.

### 11.3 Strike Interval Rules

| Rule | Description |
|------|-------------|
| **Base Interval** | Standard interval for ATM and near-ATM strikes |
| **Wider Intervals** | Intervals may double for far OTM strikes (to reduce number of illiquid strikes) |
| **Dynamic Adjustment** | Intervals may be adjusted based on underlying price and volatility |
| **New Series** | Strike intervals are set when a new series is introduced |

### 11.4 Trading Implications of Strike Intervals

| Implication | Description |
|-------------|-------------|
| **Granularity** | Smaller intervals provide more precise strike selection |
| **Liquidity Concentration** | Liquidity concentrates at round-number strikes |
| **Spread Costs** | Wider intervals may increase effective spreads for OTM options |
| **Gamma Exposure** | Strike intervals affect gamma distribution across strikes |

---

## 12. Tick Size

### 12.1 Definition

**Tick Size** (also called minimum price variation) is the smallest possible price increment by which the price of a derivative contract can change.

### 12.2 Tick Size by Instrument

| Segment | Instrument | Tick Size |
|---------|------------|-----------|
| **Index Derivatives** | Nifty 50 Futures & Options | 0.05 index points |
| **Index Derivatives** | Bank Nifty Futures & Options | 0.05 index points |
| **Index Derivatives** | Nifty Financial Services F&O | 0.05 index points |
| **Index Derivatives** | Nifty Midcap Select F&O | 0.05 index points |
| **Index Derivatives** | Nifty IT F&O | 0.05 index points |
| **Index Derivatives** | Nifty Next 50 F&O | 0.05 index points |
| **Stock Derivatives** | All stock futures & options | ₹0.05 |

> **Note:** Tick sizes are subject to change via NSE circulars. Verify current tick sizes from official sources.

### 12.3 Impact of Tick Size

| Impact | Description |
|--------|-------------|
| **Minimum Spread** | The minimum bid-ask spread is at least 1 tick (0.05) |
| **Price Precision** | Tick size determines the precision of price quotes |
| **Transaction Costs** | Tighter tick sizes can reduce transaction costs |
| **Order Book Depth** | Smaller ticks create more price levels |

---

## 13. Lot Size

### 13.1 Definition

**Lot Size** (also called contract multiplier) is the number of units of the underlying asset represented by one derivative contract. It determines the contract value and the monetary exposure per contract.

### 13.2 Lot Size Determination

Lot sizes are determined by SEBI based on the following formula:

```
Lot Size = Minimum Contract Value / Underlying Price

Where:
  Minimum Contract Value = As specified by SEBI (typically ₹5–10 lakhs)
  Underlying Price = Current market price of the underlying

Example:
  Nifty 50 = 24,500
  Minimum Contract Value = ₹5,00,000
  Lot Size = 5,00,000 / 24,500 = ~20.4 → Rounded to 25 (or as specified)
```

### 13.3 Lot Size Examples (Illustrative)

| Instrument | Typical Lot Size | Contract Value (Approx.) |
|------------|------------------|--------------------------|
| **Nifty 50** | 25–50 units | ₹6–12 lakhs |
| **Bank Nifty** | 15–25 units | ₹7–13 lakhs |
| **Nifty Financial Services** | 25–40 units | ₹5–10 lakhs |
| **Nifty Midcap Select** | 50–75 units | ₹5–10 lakhs |
| **Stock (High Price)** | 250–500 units | ₹5–15 lakhs |
| **Stock (Medium Price)** | 1,000–2,000 units | ₹5–10 lakhs |
| **Stock (Low Price)** | 3,000–7,000 units | ₹5–10 lakhs |

> **Important:** Lot sizes change periodically via NSE circulars. The values above are illustrative. Always verify current lot sizes from official NSE sources.

### 13.4 Lot Size Revision

Lot sizes are revised when:

- The underlying price changes significantly.
- SEBI revises the minimum contract value.
- Corporate actions (splits, bonuses) affect the stock price.

### 13.5 Trading Implications of Lot Size

| Implication | Description |
|-------------|-------------|
| **Capital Requirement** | Lot size determines the margin required per contract |
| **Position Sizing** | Lot size is the minimum trading unit; positions must be in multiples of lot size |
| **Risk Exposure** | Larger lot sizes mean higher monetary exposure per contract |
| **Retail Accessibility** | Smaller lot sizes make derivatives more accessible to retail traders |

---

## 14. Contract Multiplier

### 14.1 Definition

The **Contract Multiplier** (also called the lot size) is the number of units of the underlying asset that the derivative contract represents. It is used to calculate the contract value and settlement amounts.

### 14.2 Contract Value Calculation

```
Contract Value = Underlying Price × Contract Multiplier (Lot Size)

Example:
  Nifty 50 Futures Price = 24,500
  Lot Size = 25
  Contract Value = 24,500 × 25 = ₹6,12,500

For Options:
  Premium Paid/Received = Option Premium × Contract Multiplier

Example:
  Nifty 50 Call Premium = 100 points
  Lot Size = 25
  Total Premium = 100 × 25 = ₹2,500
```

### 14.3 Multiplier Usage

| Application | Calculation |
|-------------|-------------|
| **Contract Value** | Underlying Price × Multiplier |
| **Option Premium (Total)** | Premium Points × Multiplier |
| **Profit/Loss (Points)** | Point Change × Multiplier |
| **Margin Requirement** | Per-unit margin × Multiplier |
| **Settlement Amount** | Settlement Difference × Multiplier |

---

## 15. Exercise Style

### 15.1 Definition

**Exercise Style** defines when an option can be exercised. NSE offers two exercise styles depending on the underlying type.

### 15.2 Exercise Style by Instrument

| Instrument | Exercise Style | Description |
|------------|----------------|-------------|
| **Index Options** | European | Can be exercised only at expiry |
| **Stock Options** | American | Can be exercised at any time before expiry |

### 15.3 European Options (Index)

| Characteristic | Description |
|----------------|-------------|
| **Exercise** | Only on the expiry date |
| **Early Exercise** | Not permitted |
| **Settlement** | Cash settlement |
| **Black-Scholes Applicability** | Standard Black-Scholes model is appropriate |
| **NSE Index Options** | Nifty 50, Bank Nifty, Fin Nifty, Midcap Select, Nifty IT |

### 15.4 American Options (Stock)

| Characteristic | Description |
|----------------|-------------|
| **Exercise** | Any time before or at expiry |
| **Early Exercise** | Permitted (may be optimal for deep ITM puts) |
| **Settlement** | Physical delivery |
| **Black-Scholes Applicability** | Requires adjustment for early exercise premium |
| **NSE Stock Options** | All eligible stock options |

### 15.5 Auto-Exercise at Expiry

| Rule | Description |
|------|-------------|
| **ITM Options** | All ITM options are automatically exercised at expiry |
| **Exercise Threshold** | Options with positive intrinsic value above a minimum threshold are exercised |
| **Contra-side** | Short option holders are assigned randomly |

---

## 16. Settlement Type

### 16.1 Definition

**Settlement Type** defines how the obligations of a derivative contract are fulfilled at expiry. NSE uses two settlement methods depending on the underlying.

### 16.2 Settlement by Instrument

| Instrument | Settlement Type | Description |
|------------|----------------|-------------|
| **Index Futures** | Cash Settlement | Profit/loss settled in cash |
| **Index Options** | Cash Settlement | Intrinsic value paid in cash |
| **Stock Futures** | Physical Delivery | Actual shares delivered |
| **Stock Options** | Physical Delivery | Actual shares delivered upon exercise |

### 16.3 Cash Settlement (Index Derivatives)

```
Cash Settlement Process:

At Expiry:
  Final Settlement Price = Closing price of the underlying index

For Futures:
  Settlement Amount = (Final Price − Entry Price) × Lot Size
  Profit/Loss is credited/debited to the trading account in cash

For Options:
  If ITM: Settlement Amount = Intrinsic Value × Lot Size
  If OTM: Option expires worthless; no settlement
```

### 16.4 Physical Delivery (Stock Derivatives)

```
Physical Delivery Process:

At Expiry (Futures):
  Long holders receive shares; Short holders deliver shares
  Settlement Price = Final settlement price

Upon Exercise (Options):
  ITM options are exercised
  Call exercised: Holder receives shares at strike price
  Put exercised: Holder delivers shares at strike price

Delivery Timeline:
  T+1: Securities and funds pay-in/pay-out
  Through depositories (NSDL/CDSL)
```

### 16.5 Settlement Cycle

| Segment | Settlement Cycle |
|---------|-----------------|
| **Index Derivatives** | T+1 (cash settlement) |
| **Stock Derivatives** | T+1 (physical delivery) |

---

## 17. Trading Unit

### 17.1 Definition

The **Trading Unit** is the minimum quantity in which a derivative contract can be traded. On NSE, the trading unit is always **1 lot** (i.e., one contract).

### 17.2 Trading Unit Rules

| Rule | Description |
|------|-------------|
| **Minimum Trade** | 1 lot (1 contract) |
| **Order Quantity** | Must be in multiples of 1 lot |
| **Example** | If lot size = 25, minimum trade = 25 units; next = 50, 75, etc. |

### 17.3 Trading Unit vs. Lot Size

| Term | Definition |
|------|------------|
| **Trading Unit** | The minimum number of contracts per order (always 1) |
| **Lot Size** | The number of underlying units per contract |

---

## 18. Contract Lifecycle

### 18.1 Complete Lifecycle

```
Derivative Contract Lifecycle:

┌─────────────────────────────────────────────────────────────┐
│                    CONTRACT LIFECYCLE                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Phase 1: LISTING                                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ • New contract series introduced by the exchange     │    │
│  │ • Strike prices generated for options                │    │
│  │ • Contract specifications published                  │    │
│  │ • Trading begins on listing date                     │    │
│  └─────────────────────────────────────────────────────┘    │
│                           ↓                                  │
│  Phase 2: TRADING                                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ • Continuous trading during market hours             │    │
│  │ • OI builds as positions are opened                  │    │
│  │ • Liquidity increases as expiry approaches           │    │
│  │ • Rollover activity begins (last week)               │    │
│  └─────────────────────────────────────────────────────┘    │
│                           ↓                                  │
│  Phase 3: EXPIRY                                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ • Last trading day (Thursday)                        │    │
│  │ • Final settlement price determined                  │    │
│  │ • ITM options auto-exercised                         │    │
│  │ • OTM options expire worthless                       │    │
│  │ • Futures positions cash-settled or physically       │    │
│  │   delivered                                          │    │
│  └─────────────────────────────────────────────────────┘    │
│                           ↓                                  │
│  Phase 4: SETTLEMENT                                        │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ • Cash settlement: P&L credited/debited (T+1)        │    │
│  │ • Physical delivery: Shares transferred (T+1)        │    │
│  │ • Margins released                                   │    │
│  │ • Contract ceases to exist                           │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 18.2 Key Milestones

| Milestone | Timing | Description |
|-----------|--------|-------------|
| **Listing Date** | Varies | First day of trading for the contract series |
| **First Day of Trading** | Listing date | OI starts at zero; builds gradually |
| **Peak OI Period** | 1–2 weeks before expiry | Maximum open interest |
| **Rollover Period** | Last week before expiry | OI shifts to next series |
| **Expiry Day** | Thursday | Last trading day |
| **Settlement Day** | T+1 | Final settlement |

### 18.3 Contract Duration

| Contract Type | Typical Duration |
|---------------|------------------|
| **Weekly** | 1–7 days |
| **Monthly (Near)** | 1–4 weeks |
| **Monthly (Next)** | 1–2 months |
| **Monthly (Far)** | 2–3 months |
| **Quarterly** | 3–6 months |
| **Half-Yearly** | 6–12 months |

---

## 19. Contract Listing Rules

### 19.1 Definition

**Contract Listing Rules** govern when and how new derivative contract series are introduced by the exchange.

### 19.2 Listing Schedule

| Contract Type | Listing Frequency | New Series Introduced |
|---------------|-------------------|----------------------|
| **Weekly (Nifty)** | Every week | Monday/Tuesday before expiry |
| **Weekly (Bank Nifty)** | Every week | Monday/Tuesday before expiry |
| **Monthly (All)** | Every month | On expiry day (after settlement) |
| **Quarterly** | Every quarter | On expiry of previous quarterly |
| **New Stock Derivatives** | As eligible | When SEBI approves new stocks |

### 19.3 Listing Rules

| Rule | Description |
|------|-------------|
| **New Weekly Series** | Introduced typically 2–3 trading days before the current weekly expiry |
| **New Monthly Series** | Introduced on the expiry day of the current monthly series |
| **Strike Generation** | Strikes are generated based on the current underlying price at the time of listing |
| **Additional Strikes** | New strikes are added if the underlying price moves significantly |
| **Series Continuity** | At least one series must be available for trading at all times |

### 19.4 New Series Announcement

When a new series is introduced, the exchange publishes:

- Contract symbol and ISIN.
- Available strike prices (for options).
- Lot size.
- Expiry date.
- Any special trading parameters.

---

## 20. Delisting Rules

### 20.1 Definition

**Delisting Rules** govern when a derivative contract series is removed from trading. Delisting occurs naturally at expiry or may occur early due to corporate actions or regulatory changes.

### 20.2 Natural Delisting (Expiry)

```
Delisting at Expiry:

1. Trading stops at 3:30 PM on expiry day
2. Final settlement price is determined
3. All open positions are settled
4. Contract is delisted from the exchange
5. No further trading is possible
```

### 20.3 Early Delisting

| Reason | Description |
|--------|-------------|
| **Corporate Action** | Stock undergoes merger, delisting, or bankruptcy |
| **Regulatory Action** | SEBI suspends or removes the underlying from derivatives trading |
| **Low Liquidity** | Exceptionally rare; exchange may delist illiquid series |
| **Contract Adjustment** | Existing contracts may be adjusted and new series introduced |

### 20.4 Delisting Process

| Step | Description |
|------|-------------|
| **Announcement** | Exchange announces delisting via circular |
| **Last Trading Day** | Final day of trading specified |
| **Settlement** | All open positions settled at fair value determined by the exchange |
| **Margin Release** | Margins released after settlement |

---

## 21. Corporate Action Adjustments

### 21.1 Definition

**Corporate Action Adjustments** are modifications made to derivative contract specifications when the underlying stock undergoes a corporate event that affects its share price or capital structure.

### 21.2 Types of Corporate Actions

| Corporate Action | Adjustment Method | Impact on Contract |
|------------------|-------------------|-------------------|
| **Stock Split** | Strike and lot size adjusted | Strike ÷ Split Ratio; Lot Size × Split Ratio |
| **Bonus Issue** | Strike and lot size adjusted | Strike ÷ Bonus Ratio; Lot Size × Bonus Ratio |
| **Rights Issue** | Strike adjusted | Strike reduced by theoretical value of rights |
| **Merger/Acquisition** | Underlying replaced | Old stock replaced with new stock |
| **Dividend (Cash)** | Strike adjusted (for options) | Strike reduced by dividend amount |
| **Dividend (Stock)** | Strike and lot size adjusted | Similar to bonus adjustment |

### 21.3 Adjustment Formula

```
For Stock Splits and Bonuses:

Adjusted Strike = Old Strike / Adjustment Factor
Adjusted Lot Size = Old Lot Size × Adjustment Factor

Where:
  Adjustment Factor = (Number of shares after event) / (Number of shares before event)

Example (2:1 Stock Split):
  Old Strike = 3,000
  Adjustment Factor = 2
  New Strike = 3,000 / 2 = 1,500
  Old Lot Size = 1,000
  New Lot Size = 1,000 × 2 = 2,000
```

### 21.4 Adjustment Rules

| Rule | Description |
|------|-------------|
| **Futures** | Both strike and lot size adjusted to maintain contract value |
| **Options** | Strike, lot size, and sometimes premium adjusted |
| **Far-month contracts** | Adjusted similarly to near-month |
| **New Series** | New series after the event have standard specifications |
| **Index Derivatives** | Not adjusted for corporate actions (index automatically adjusts) |

### 21.5 Trading Implications

| Implication | Description |
|-------------|-------------|
| **Odd Lot Sizes** | Adjusted lot sizes may not be round numbers |
| **Price Discontinuity** | Adjusted strikes may not align with standard intervals |
| **Reduced Liquidity** | Adjusted contracts may have lower liquidity |
| **Confusion** | Traders must understand the adjustment to value positions correctly |

---

## 22. Eligible Underlyings

### 22.1 Definition

**Eligible Underlyings** are the indices and stocks that SEBI and NSE have approved for derivatives trading. Eligibility is based on specific criteria.

### 22.2 Index Eligibility

| Index | Eligible Since | Derivatives Available |
|-------|---------------|----------------------|
| **Nifty 50** | 2000 (Options), 2001 (Futures) | Futures, Options (Weekly & Monthly) |
| **Bank Nifty** | 2003 | Futures, Options (Weekly & Monthly) |
| **Nifty Financial Services** | 2021 | Futures, Options (Weekly & Monthly) |
| **Nifty Midcap Select** | 2022 | Futures, Options (Weekly & Monthly) |
| **Nifty IT** | 2003 | Futures, Options (Monthly) |
| **Nifty Next 50** | 2011 | Futures, Options (Monthly) |

### 22.3 Stock Eligibility Criteria

SEBI specifies the following criteria for a stock to be eligible for derivatives trading:

| Criterion | Requirement |
|-----------|-------------|
| **Median Quarter Sigma Order Size** | Minimum ₹75 lakhs (for inclusion) |
| **Average Daily Turnover (Cash)** | Minimum ₹10 crores |
| **Trading Frequency** | Traded on > 90% of trading days |
| **Free-Float Market Capitalisation** | Minimum ₹1,000 crores |
| **Derivative Turnover** | Minimum average daily turnover in derivative segment |

### 22.4 Stock Eligibility Process

```
Stock Eligibility Flow:

SEBI sets eligibility criteria
    ↓
NSE evaluates stocks against criteria
    ↓
Stocks meeting criteria are identified
    ↓
NSE submits list to SEBI for approval
    ↓
SEBI approves eligible stocks
    ↓
NSE introduces derivative contracts on approved stocks
    ↓
Periodic review (typically quarterly)
    ↓
New stocks added; non-compliant stocks removed
```

### 22.5 Current Eligible Stocks

> **Note:** The list of eligible stocks changes periodically. Verify the current list from official NSE sources at [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives).

---

## 23. Index Option Contracts

### 23.1 Overview

**Index Options** are option contracts where the underlying is a stock market index (e.g., Nifty 50, Bank Nifty). They are the most actively traded derivative products on NSE.

### 23.2 Index Option Specifications

| Parameter | Nifty 50 | Bank Nifty | Fin Nifty | Midcap Select |
|-----------|----------|------------|-----------|---------------|
| **Underlying** | Nifty 50 Index | Bank Nifty Index | Nifty Financial Services | Nifty Midcap Select |
| **Contract Type** | Call & Put | Call & Put | Call & Put | Call & Put |
| **Exercise Style** | European | European | European | European |
| **Settlement** | Cash | Cash | Cash | Cash |
| **Strike Interval** | 50 points | 100 points | 50 points | 25 points |
| **Tick Size** | 0.05 | 0.05 | 0.05 | 0.05 |
| **Expiry** | Weekly & Monthly | Weekly & Monthly | Weekly & Monthly | Weekly & Monthly |

### 23.2 Index Option Contract Value

```
Contract Value = Index Level × Lot Size

Example (Nifty 50):
  Nifty 50 = 24,500
  Lot Size = 25
  Contract Value = 24,500 × 25 = ₹6,12,500

Example (Bank Nifty):
  Bank Nifty = 52,000
  Lot Size = 15
  Contract Value = 52,000 × 15 = ₹7,80,000
```

### 23.3 Index Option Premium Calculation

```
Total Premium = Option Premium (in points) × Lot Size

Example:
  Nifty 50 Call Premium = 100 points
  Lot Size = 25
  Total Premium Paid = 100 × 25 = ₹2,500

  Nifty 50 Put Premium = 80 points
  Lot Size = 25
  Total Premium Received (if sold) = 80 × 25 = ₹2,000
```

### 23.4 Index Option Settlement

```
At Expiry (Cash Settlement):

If Option is ITM:
  Settlement Amount = Intrinsic Value × Lot Size
  Intrinsic Value (Call) = Max(0, Settlement Price − Strike)
  Intrinsic Value (Put)  = Max(0, Strike − Settlement Price)

If Option is OTM:
  Option expires worthless
  No settlement amount
  Premium paid is the loss (for buyer) or profit (for seller)

Example:
  Nifty 50 Call Option, Strike = 24,500
  Settlement Price = 24,650
  Intrinsic Value = 24,650 − 24,500 = 150 points
  Lot Size = 25
  Settlement Amount = 150 × 25 = ₹3,750 (credited to buyer)
```

---

## 24. Stock Option Contracts

### 24.1 Overview

**Stock Options** are option contracts where the underlying is an individual equity stock. They are American-style and settled through physical delivery.

### 24.2 Stock Option Specifications

| Parameter | Specification |
|-----------|---------------|
| **Underlying** | Individual equity stocks meeting SEBI eligibility |
| **Contract Type** | Call & Put |
| **Exercise Style** | American (exercisable any time before expiry) |
| **Settlement** | Physical delivery |
| **Expiry** | Monthly (last Thursday) |
| **Tick Size** | ₹0.05 |
| **Strike Interval** | Varies by stock price |

### 24.3 Stock Option Contract Value

```
Contract Value = Stock Price × Lot Size

Example (RELIANCE):
  RELIANCE Price = ₹3,000
  Lot Size = 250
  Contract Value = 3,000 × 250 = ₹7,50,000
```

### 24.4 Physical Settlement Process

```
Physical Settlement of Stock Options:

At Expiry (ITM Options Auto-Exercised):

Call Option (Holder):
  • Pays Strike Price × Lot Size
  • Receives shares in demat account

Put Option (Holder):
  • Delivers shares from demat account
  • Receives Strike Price × Lot Size

Call Option (Writer):
  • Delivers shares
  • Receives Strike Price × Lot Size

Put Option (Writer):
  • Pays Strike Price × Lot Size
  • Receives shares

Timeline:
  Expiry Day (Thursday): Positions determined
  T+1 (Friday): Pay-in and pay-out of funds and securities
```

### 24.5 Early Exercise (American Style)

| Aspect | Description |
|--------|-------------|
| **Early Exercise** | Option holder can exercise at any time before expiry |
| **Optimal Early Exercise** | Typically for deep ITM puts (capture interest on strike amount) |
| **Assignment** | Short option holders may be assigned at any time |
| **Process** | Exercise instruction through broker; random assignment |

---

## 25. Futures Contract Specifications

### 25.1 Overview

**Futures Contracts** are agreements to buy or sell an underlying asset at a predetermined price on a specified future date. NSE offers futures on both indices and stocks.

### 25.2 Index Futures Specifications

| Parameter | Nifty 50 | Bank Nifty | Fin Nifty | Midcap Select |
|-----------|----------|------------|-----------|---------------|
| **Underlying** | Nifty 50 Index | Bank Nifty Index | Nifty Financial Services | Nifty Midcap Select |
| **Settlement** | Cash | Cash | Cash | Cash |
| **Expiry** | Monthly | Monthly | Monthly | Monthly |
| **Tick Size** | 0.05 | 0.05 | 0.05 | 0.05 |
| **Trading Cycle** | 3 serial months | 3 serial months | 3 serial months | 3 serial months |

### 25.3 Stock Futures Specifications

| Parameter | Specification |
|-----------|---------------|
| **Underlying** | Individual equity stocks meeting SEBI eligibility |
| **Settlement** | Physical delivery |
| **Expiry** | Monthly (last Thursday) |
| **Tick Size** | ₹0.05 |
| **Trading Cycle** | 3 serial months |

### 25.4 Futures Pricing

```
Futures Price = Spot Price × e^(r × T) − Dividends (for stocks)

Where:
  r = Risk-free rate
  T = Time to expiry (in years)

Simplified:
  Futures Price ≈ Spot Price + (Interest Cost − Dividends)

Example (Nifty 50 Futures):
  Nifty 50 Spot = 24,500
  Risk-free Rate = 6.5%
  T = 30 days = 30/365 = 0.082 years
  Futures Price ≈ 24,500 × e^(0.065 × 0.082)
                ≈ 24,500 × 1.0053
                ≈ 24,630
```

### 25.5 Futures Margin Calculation

```
Initial Margin = SPAN Margin + Extreme Loss Margin (ELM)

SPAN Margin: Based on portfolio risk (price scan range, volatility scan range)
ELM: Fixed percentage of contract value (typically 3–5%)

Example:
  Nifty 50 Futures Contract Value = ₹6,12,500
  SPAN Margin = 8% = ₹49,000
  ELM = 3% = ₹18,375
  Total Initial Margin = ₹67,375
```

> **Note:** Margin rates change periodically via SEBI circulars. Verify current rates from official sources.

---

## 26. Important NSE Circular References

### 26.1 Purpose

NSE circulars are the official communication channel for all changes to contract specifications. Traders must monitor these circulars for updates.

### 26.2 Types of Circulars

| Circular Type | Content | Frequency |
|---------------|---------|-----------|
| **Derivative Circulars** | Lot size changes, strike interval changes, new products | Periodic |
| **SEBI Circulars** | Regulatory changes to contract specifications | Periodic |
| **Clearing Circulars** | Margin changes, settlement rule changes | Periodic |
| **Trading Parameters** | Tick size, price bands, operating range | Periodic |

### 26.3 How to Access Circulars

| Source | URL | Content |
|--------|-----|---------|
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) | All NSE circulars |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) | All SEBI circulars |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) | Clearing-related circulars |

### 26.4 Key Circular Topics to Monitor

| Topic | Why It Matters |
|-------|----------------|
| **Lot Size Changes** | Affects contract value and margin requirements |
| **Strike Interval Changes** | Affects available strikes and option granularity |
| **Eligible Stock List** | Determines which stocks can be traded in F&O |
| **Expiry Schedule** | Weekly expiry schedule changes |
| **Margin Parameters** | SPAN rates, ELM rates affect capital requirements |
| **Position Limits** | Market-wide and client-level position limits |
| **Corporate Action Adjustments** | Adjustment methodology for specific events |

---

## 27. Common Misconceptions

### 27.1 Myth: Lot Size is Fixed Forever

| Claim | Fact |
|-------|------|
| "Lot size never changes once set." | **False.** Lot sizes are revised periodically based on underlying price movements and SEBI guidelines. NSE issues circulars whenever lot sizes change. |

### 27.2 Myth: All Options are European on NSE

| Claim | Fact |
|-------|------|
| "All NSE options are European-style." | **False.** Index options are European (exercisable only at expiry), but stock options are American (exercisable any time before expiry). |

### 27.3 Myth: Strike Intervals are Always the Same

| Claim | Fact |
|-------|------|
| "Strike intervals are fixed and never change." | **False.** Strike intervals may change based on underlying price, volatility, and NSE circulars. Far OTM strikes may have wider intervals. |

### 27.4 Myth: All Stocks Have Weekly Options

| Claim | Fact |
|-------|------|
| "All F&O stocks have weekly options." | **False.** Weekly options are available only for select indices (Nifty 50, Bank Nifty, Fin Nifty, Midcap Select). Stock options are monthly only. |

### 27.5 Myth: Contract Specifications are the Same for All Exchanges

| Claim | Fact |
|-------|------|
| "NSE and BSE have identical contract specifications." | **False.** While similar, contract specifications may differ between exchanges. Always verify specifications for the specific exchange. |

### 27.6 Myth: Physical Settlement Means You Must Take Delivery

| Claim | Fact |
|-------|------|
| "If I hold a stock futures contract to expiry, I must take/give delivery." | **True for stock derivatives.** Stock futures and options are physically settled. Index derivatives are cash-settled. |

---

## 28. Practical Trading Implications

### 28.1 Impact of Lot Size on Trading

| Implication | Description |
|-------------|-------------|
| **Capital Requirement** | Lot size determines the minimum capital needed to trade a contract |
| **Position Sizing** | Positions must be in multiples of lot size; cannot trade fractional lots |
| **Risk Per Contract** | Each contract represents a fixed monetary exposure |
| **Scalability** | Larger accounts can trade multiple lots |

### 28.2 Impact of Expiry Structure on Trading

| Trading Style | Preferred Expiry | Reason |
|---------------|------------------|--------|
| **Intraday** | Weekly (current) | High gamma, fast theta decay |
| **Swing (2–5 days)** | Weekly (next) | Sufficient time, moderate gamma |
| **Positional (1–4 weeks)** | Monthly (near) | Balanced Greeks, good liquidity |
| **Long-term (months)** | Monthly (far) / Quarterly | Lower theta, higher vega |
| **Hedging** | Monthly (near/far) | Appropriate duration for portfolio hedge |

### 28.3 Impact of Strike Intervals on Option Selection

| Situation | Preferred Strike Interval |
|-----------|--------------------------|
| **Precise strike selection** | Smaller intervals (more choices) |
| **Wide profit zone** | Larger intervals (wider break-evens) |
| **Gamma scalping** | Smaller intervals (more precise delta management) |
| **Cost efficiency** | Standard intervals (better liquidity) |

### 28.4 Impact of Settlement Type

| Settlement Type | Trader Consideration |
|----------------|----------------------|
| **Cash Settlement (Index)** | No delivery concerns; P&L settled in cash |
| **Physical Delivery (Stock)** | Must have funds (for buyers) or shares (for sellers) at expiry |

---

## 29. Best Practices

### 29.1 Before Trading

| Practice | Description |
|----------|-------------|
| **Verify Lot Size** | Check current lot size from NSE circulars before trading |
| **Check Expiry Date** | Confirm the expiry date of the contract you are trading |
| **Review Strike Intervals** | Understand available strikes for your strategy |
| **Confirm Settlement Type** | Know whether the contract is cash-settled or physically delivered |
| **Check Margin Requirements** | Calculate margin required for the position |

### 29.2 During Trading

| Practice | Description |
|----------|-------------|
| **Monitor Circulars** | Subscribe to NSE circulars for specification changes |
| **Track Corporate Actions** | Monitor corporate actions that may affect stock derivatives |
| **Understand Rollover** | Plan rollover strategy for monthly positions |
| **Manage Expiry Risk** | Close or roll positions before expiry to avoid physical delivery (if not desired) |

### 29.3 Risk Management

| Practice | Description |
|----------|-------------|
| **Position Limits** | Ensure positions are within SEBI-mandated limits |
| **Lot Size Awareness** | Factor lot size into position sizing calculations |
| **Settlement Preparedness** | For stock derivatives, ensure funds/shares are available for settlement |
| **Circular Monitoring** | Regularly check for specification changes that may affect open positions |

---

## 30. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of contract specifications understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **Contract Specification** | Official terms defining every aspect of a derivative contract |
| 2 | **Underlying Asset** | The index or stock on which the derivative is based |
| 3 | **Contract Type** | Futures or Options (Call/Put) |
| 4 | **Expiry Date** | Date on which the contract ceases to exist |
| 5 | **Strike Price** | Predetermined price for option exercise |
| 6 | **Lot Size** | Number of units per contract |
| 7 | **Tick Size** | Minimum price movement (₹0.05) |
| 8 | **Exercise Style** | European (index) or American (stocks) |
| 9 | **Settlement Type** | Cash (index) or Physical (stocks) |
| 10 | **Trading Unit** | Minimum trade quantity (1 lot) |
| 11 | **Contract Value** | Underlying Price × Lot Size |
| 12 | **European Option** | Exercisable only at expiry |
| 13 | **American Option** | Exercisable any time before expiry |
| 14 | **Cash Settlement** | Profit/loss settled in cash |
| 15 | **Physical Delivery** | Actual shares delivered/received |
| 16 | **Weekly Expiry** | Every Thursday |
| 17 | **Monthly Expiry** | Last Thursday of the month |
| 18 | **Quarterly Expiry** | March, June, September, December |
| 19 | **ATM Strike** | Strike closest to current underlying price |
| 20 | **ITM Option** | Option with positive intrinsic value |
| 21 | **OTM Option** | Option with zero intrinsic value |
| 22 | **Strike Interval** | Difference between consecutive strikes |
| 23 | **Contract Multiplier** | Same as lot size |
| 24 | **Auto-Exercise** | ITM options automatically exercised at expiry |
| 25 | **Corporate Action Adjustment** | Modification of contract terms due to corporate events |
| 26 | **Eligible Underlying** | Index or stock approved for derivatives trading |
| 27 | **Contract Lifecycle** | Listing → Trading → Expiry → Settlement |
| 28 | **Trading Symbol** | Unique identifier for each contract series |
| 29 | **Index Derivatives** | Derivatives on stock market indices |
| 30 | **Stock Derivatives** | Derivatives on individual equity stocks |

---

## 31. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 31.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Lot Size (All Instruments)** | Periodic (NSE circular) | NSE Derivative Circulars |
| **Strike Intervals** | Periodic (NSE circular) | NSE Derivative Circulars |
| **Eligible Stock List** | Quarterly (SEBI review) | SEBI / NSE Circulars |
| **Weekly Expiry Schedule** | Periodic (NSE circular) | NSE Derivative Circulars |
| **Expiry Dates** | Weekly / Monthly | NSE Derivative Market Page |
| **Available Strikes** | Real-time (per series) | NSE Option Chain |
| **Contract Months** | Monthly | NSE Derivative Market Page |
| **Tick Size** | Rare (NSE circular) | NSE Circulars |
| **Margin Parameters** | Periodic (SEBI circular) | SEBI / NSE Clearing Circulars |
| **Position Limits** | Periodic (SEBI circular) | SEBI Circulars |
| **Corporate Action Adjustments** | As announced | NSE Corporate Action Circulars |
| **Trading Hours** | Rare (SEBI circular) | NSE Circulars |
| **Minimum Contract Value** | Periodic (SEBI circular) | SEBI Circulars |

### 31.2 Instructions for Verification

1. **Current Lot Sizes**: Check NSE derivative circulars at [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars).
2. **Current Strike Intervals**: Verify from NSE option chain at [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain).
3. **Eligible Stocks**: Visit [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives).
4. **Expiry Dates**: Available on NSE derivative market page at [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market).
5. **Contract Specifications**: Visit [https://www.nseindia.com/products-services/equity-derivatives-contract-specifications](https://www.nseindia.com/products-services/equity-derivatives-contract-specifications).
6. **Margin Rules**: Check SEBI circulars at [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/).

### 31.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **Lot Sizes** | Revised when underlying price changes significantly |
| **Strike Intervals** | May change based on market conditions and SEBI guidelines |
| **Eligible Stocks** | Added/removed quarterly based on SEBI criteria |
| **Expiry Structure** | SEBI may change weekly/monthly expiry framework |
| **Minimum Contract Value** | SEBI may revise the minimum contract value threshold |
| **Tick Size** | SEBI may introduce differential tick sizes |
| **Settlement Cycle** | Potential move to T+0 settlement |

---

## 32. Official Resources

### 32.1 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Contract Specifications** | [https://www.nseindia.com/products-services/equity-derivatives-contract-specifications](https://www.nseindia.com/products-services/equity-derivatives-contract-specifications) | Official contract specifications for all derivatives |
| **NSE Equity Derivatives** | [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives) | Equity derivatives product information |
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) | All exchange circulars |
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time option chain data |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | Derivatives market data |
| **NSE Trading Holidays** | [https://www.nseindia.com/resources/exchange-communication-holidays](https://www.nseindia.com/resources/exchange-communication-holidays) | Trading holiday calendar |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | Live market data |

### 32.2 Clearing Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) | Clearing and settlement information |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) | Clearing-related circulars |
| **NSE Clearing Risk Management** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) | Risk management framework |

### 32.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) | All SEBI circulars |
| **SEBI Regulations** | [https://www.sebi.gov.in/legal/regulations/](https://www.sebi.gov.in/legal/regulations/) | SEBI regulations |

### 32.4 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) | Index methodology documents |

---

## 33. Cross References

### 33.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism |
| **NIFTY.md** | `knowledge_base/indian_market/NIFTY.md` | Nifty 50 index, derivative products |
| **BANKNIFTY.md** | `knowledge_base/indian_market/BANKNIFTY.md` | Bank Nifty index, derivative products |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure, strike prices |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, contract-level OI |
| **PUT_CALL_RATIO.md** | `knowledge_base/indian_market/PUT_CALL_RATIO.md` | PCR analysis across contract series |
| **MAX_PAIN.md** | `knowledge_base/indian_market/MAX_PAIN.md` | Max Pain calculation, OI distribution |
| **IMPLIED_VOLATILITY.md** | `knowledge_base/indian_market/IMPLIED_VOLATILITY.md` | IV analysis, volatility regimes |
| **OPTION_GREEKS.md** | `knowledge_base/indian_market/OPTION_GREEKS.md` | Greeks, contract-level Greek exposure |
| **INDIA_VIX.md** | `knowledge_base/indian_market/INDIA_VIX.md` | India VIX, volatility index |
| **MARKET_MICROSTRUCTURE.md** | `knowledge_base/indian_market/MARKET_MICROSTRUCTURE.md` | Order execution, matching engine |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 33.2 Future Documents (Planned)

| Document | Path | Relevance |
|----------|------|-----------|
| **MARGIN.md** | `knowledge_base/indian_market/MARGIN.md` | Margin framework, SPAN margin calculation |
| **SETTLEMENT.md** | `knowledge_base/indian_market/SETTLEMENT.md` | Settlement process, physical delivery |

### 33.3 Key Connections to Existing Concepts

| Existing Concept | Contract Specifications Context |
|-----------------|--------------------------------|
| **NSE (MKT-001)** | Exchange defines and publishes contract specifications |
| **Option Chain (MKT-009)** | Option chain displays all available strikes and expiries |
| **Open Interest (MKT-010)** | OI is tracked per contract series (strike + expiry) |
| **Implied Volatility (VOL-001)** | IV varies by strike and expiry as defined by contract specs |
| **Max Pain (MKT-012)** | Max Pain is calculated using OI across all strikes |
| **Greeks (GRK-001)** | Greeks are calculated per contract based on specifications |
| **India VIX (MKT-013)** | VIX uses specific expiry selection rules |
| **Market Microstructure** | Contract specifications determine trading parameters |

---

## 34. Knowledge Graph Relationships

| Source Node | Relationship | Target Node |
|-------------|--------------|-------------|
| Contract Specification | defines | Derivative Contract |
| Derivative Contract | has | Underlying Asset |
| Derivative Contract | has | Contract Type |
| Derivative Contract | has | Expiry Date |
| Derivative Contract | has | Lot Size |
| Derivative Contract | has | Tick Size |
| Derivative Contract | has | Exercise Style |
| Derivative Contract | has | Settlement Type |
| Option Contract | has | Strike Price |
| Option Contract | has | Strike Interval |
| Index Option | is_a | Option Contract |
| Stock Option | is_a | Option Contract |
| Futures Contract | is_a | Derivative Contract |
| Index Futures | is_a | Futures Contract |
| Stock Futures | is_a | Futures Contract |
| European Option | is_a | Exercise Style |
| American Option | is_a | Exercise Style |
| Cash Settlement | is_a | Settlement Type |
| Physical Delivery | is_a | Settlement Type |
| Weekly Expiry | is_a | Expiry Type |
| Monthly Expiry | is_a | Expiry Type |
| Quarterly Expiry | is_a | Expiry Type |
| NSE | publishes | Contract Specification |
| SEBI | regulates | Contract Specification |
| NSE Clearing | clears | Derivative Contract |
| Lot Size | determines | Contract Value |
| Strike Price | determines | Option Moneyness |
| Expiry Date | determines | Time to Expiry |
| Corporate Action | adjusts | Contract Specification |
| Eligible Underlying | approved_for | Derivatives Trading |
| Trading Symbol | identifies | Derivative Contract |
| Contract Lifecycle | includes | Listing |
| Contract Lifecycle | includes | Trading |
| Contract Lifecycle | includes | Expiry |
| Contract Lifecycle | includes | Settlement |
| Nifty 50 | has_contract_spec | Nifty 50 Derivatives |
| Bank Nifty | has_contract_spec | Bank Nifty Derivatives |
| Stock | has_contract_spec | Stock Derivatives |

---

## 35. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Contract Specifications document.

### High Priority Keywords

```
contract specifications, nse contract specifications, derivative contract,
futures contract, options contract, index derivatives, stock derivatives,
lot size, contract multiplier, tick size, strike price, strike interval,
expiry date, weekly expiry, monthly expiry, quarterly expiry,
exercise style, european option, american option,
settlement type, cash settlement, physical delivery,
underlying asset, nifty 50 contract, bank nifty contract,
stock options, index options, futures specifications,
contract value, premium calculation, margin calculation,
contract lifecycle, listing rules, delisting rules,
corporate action adjustment, stock split adjustment, bonus adjustment,
eligible underlyings, sebi eligibility, f&o stocks,
trading symbol, contract naming convention,
nse circulars, contract specification changes
```

### Medium Priority Keywords

```
nse derivative contract, nse f&o contract, nse futures, nse options,
nifty 50 lot size, bank nifty lot size, nifty 50 strike interval,
bank nifty strike interval, nifty 50 expiry, bank nifty expiry,
weekly options nse, monthly options nse, quarterly futures,
contract months, serial months, far month contracts,
atm strike, itm option, otm option, strike generation,
contract value calculation, premium calculation formula,
physical settlement process, cash settlement process,
auto exercise, early exercise, assignment,
contract adjustment, corporate action adjustment formula,
stock split adjustment, bonus adjustment, rights adjustment,
eligible stocks f&o, sebi eligibility criteria,
minimum contract value, contract size determination,
trading unit, minimum trade quantity,
contract delisting, early delisting,
nse circular types, circular monitoring,
position limits, market wide position limits,
contract specifications faq, contract specifications glossary
```

### Low Priority (Contextual)

```
contract specifications for beginners, how to read contract specs,
understanding lot size, understanding strike intervals,
futures vs options contract specifications,
index vs stock contract differences,
weekly vs monthly contract comparison,
contract specifications and trading strategy,
lot size and position sizing, strike selection and intervals,
expiry selection for trading, settlement type and trading,
corporate actions and open positions,
contract specification changes impact,
nse circulars how to read, sebi circulars for derivatives,
contract specifications and risk management,
contract specifications and margin requirements,
contract specifications and option greeks,
contract specifications and implied volatility,
nse contract specifications history,
evolution of nse derivative contracts
```

### Semantic Search Terms

```
"nse derivative contract specifications"
"how to find lot size for nifty options"
"what is the strike interval for bank nifty"
"nifty 50 weekly expiry day"
"difference between european and american options nse"
"how is physical settlement done for stock options"
"what happens when lot size changes"
"how are corporate actions adjusted in derivatives"
"list of stocks eligible for f&o trading"
"nse contract specification circular"
"minimum contract value for derivatives"
"how to calculate contract value"
"nifty futures contract specifications"
"bank nifty options contract specifications"
"stock futures settlement process"
"option exercise and assignment process"
"nse trading symbol format"
"contract lifecycle from listing to settlement"
"sebi eligibility criteria for f&o stocks"
"how to verify current lot sizes on nse"
```

### AI Tags

```
contract-specifications, derivative-contracts, nse-fo, futures, options,
lot-size, tick-size, strike-price, expiry, settlement, exercise-style,
index-derivatives, stock-derivatives, corporate-actions, eligible-stocks,
trading-symbols, contract-lifecycle, nse-circulars, sebi-regulations
```

---

## 36. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | CONTRACTSPEC-REF-v1.0 |
| **Title** | Contract Specifications — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Category** | Derivative Contract Specifications |
| **Domain** | Derivatives / Exchange Operations / Trading Infrastructure |
| **Difficulty** | Beginner to Intermediate |
| **Prerequisites** | Understanding of basic derivatives, NSE operations |
| **Primary Source** | [https://www.nseindia.com/products-services/equity-derivatives-contract-specifications](https://www.nseindia.com/products-services/equity-derivatives-contract-specifications) |
| **Supporting Sources** | [https://www.nseclearing.in](https://www.nseclearing.in) (NSE Clearing), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices) |
| **Source Authority** | NSE Limited (primary); SEBI (regulator); NSE Clearing (settlement) |
| **Last Reviewed** | 2026-07-18 |
| **Review Cycle** | 6 months (or earlier when significant specification changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Contract Specifications / Derivatives Trading / Exchange Operations |
| **Stable Sections** | 1–5, 15–20, 27–30, 33–40 |
| **Dynamic Sections** | 6–14, 21–26, 31–32 |
| **Dependencies** | NSE.md, OPTION_CHAIN.md, OPEN_INTEREST.md |
| **Successor Documents** | MARGIN.md, SETTLEMENT.md |
| **Repository Path** | `knowledge_base/indian_market/CONTRACT_SPECIFICATIONS.md` |

---

## 37. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-18 | AI Trading KB | Initial creation. All sections populated from NSE, NSE Clearing, SEBI, and Nifty Indices official sources. |

---

## 38. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All contract specifications — including lot sizes, strike intervals, eligible securities, expiry schedules, margin parameters, and settlement rules — are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current contract specifications, lot sizes, and regulatory rules from the **official NSE website**, **NSE Clearing website**, and **SEBI website** before trading.
> 5. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.
> 6. Markets evolve. Dynamic information must always be verified from official NSE and SEBI publications before making trading decisions.

---

## 39. Glossary

| Term | Definition |
|------|------------|
| **American Option** | An option that can be exercised at any time before expiry |
| **ATM (At-the-Money)** | Option whose strike price is closest to the current underlying price |
| **Auto-Exercise** | Automatic exercise of ITM options at expiry by the clearing corporation |
| **Cash Settlement** | Settlement method where profit/loss is paid in cash without delivery of the underlying |
| **Contract Multiplier** | Number of underlying units per contract (same as lot size) |
| **Contract Value** | Underlying price multiplied by the lot size |
| **Corporate Action Adjustment** | Modification of contract terms due to stock splits, bonuses, mergers, etc. |
| **Eligible Underlying** | Index or stock approved for derivatives trading by SEBI |
| **European Option** | An option that can be exercised only at expiry |
| **Exercise Style** | Rules governing when an option can be exercised (European or American) |
| **Expiry Date** | The last day on which a derivative contract can be traded |
| **Futures Contract** | An agreement to buy or sell an asset at a predetermined price on a future date |
| **ITM (In-the-Money)** | Option with positive intrinsic value |
| **Lot Size** | Number of underlying units represented by one derivative contract |
| **Monthly Expiry** | Expiry occurring on the last Thursday of each month |
| **Option Contract** | A contract giving the right, but not the obligation, to buy/sell an asset |
| **OTM (Out-of-the-Money)** | Option with zero intrinsic value |
| **Physical Delivery** | Settlement method where actual shares are delivered/received |
| **Quarterly Expiry** | Expiry occurring in March, June, September, and December |
| **Settlement Type** | Method of fulfilling contract obligations (cash or physical) |
| **Strike Interval** | Difference between consecutive strike prices |
| **Strike Price** | Predetermined price at which an option can be exercised |
| **Tick Size** | Minimum price increment for a derivative contract |
| **Trading Symbol** | Unique identifier for each derivative contract series |
| **Trading Unit** | Minimum quantity for trading (1 lot) |
| **Weekly Expiry** | Expiry occurring every Thursday |

---

## 40. FAQ

### 40.1 General Questions

**Q: Where can I find the current contract specifications for NSE derivatives?**

A: The official source is the NSE Contract Specifications page at [https://www.nseindia.com/products-services/equity-derivatives-contract-specifications](https://www.nseindia.com/products-services/equity-derivatives-contract-specifications). Changes are communicated via NSE circulars.

**Q: How often do contract specifications change?**

A: Lot sizes change periodically (when underlying prices change significantly). Strike intervals may change. Eligible stock lists are reviewed quarterly. All changes are announced via official circulars.

**Q: What is the difference between weekly and monthly contracts?**

A: Weekly contracts expire every Thursday and have shorter time to expiry (1–7 days). Monthly contracts expire on the last Thursday of the month and have longer duration (1–4 weeks). Weekly contracts have higher gamma and faster theta decay.

### 40.2 Lot Size Questions

**Q: How is lot size determined?**

A: Lot size is determined by dividing the minimum contract value (set by SEBI) by the underlying price. The result is rounded to a standard lot size.

**Q: Can I trade less than one lot?**

A: No. The minimum trading unit is 1 lot. Orders must be in multiples of 1 lot.

**Q: What happens when lot size changes?**

A: NSE issues a circular announcing the change. Existing open positions are adjusted if necessary. New trades after the effective date use the new lot size.

### 40.3 Strike Price Questions

**Q: How are strike prices determined?**

A: Strikes are generated at fixed intervals around the current underlying price. The interval varies by instrument (e.g., 50 points for Nifty 50, 100 points for Bank Nifty).

**Q: Can I request a specific strike price to be added?**

A: No. Strike prices are determined by the exchange based on predefined rules. New strikes are added automatically when the underlying price moves.

**Q: Why are there fewer strikes for weekly expiries?**

A: Weekly expiries typically have a narrower range of strikes compared to monthly expiries because the shorter time frame requires fewer strikes to cover the expected price range.

### 40.4 Settlement Questions

**Q: What happens if I hold an ITM option at expiry?**

A: ITM options are automatically exercised. For index options, the intrinsic value is credited to your account in cash. For stock options, shares are delivered/received.

**Q: What happens if I hold an OTM option at expiry?**

A: OTM options expire worthless. The premium paid is lost (for buyers) or kept (for sellers).

**Q: Do I need to have shares in my demat account for stock futures expiry?**

A: If you are short stock futures, you must deliver shares at expiry. If you are long stock futures, you must have funds to pay for the shares.

### 40.5 Corporate Action Questions

**Q: What happens to my derivative position when a stock has a bonus or split?**

A: The contract specifications (strike price and lot size) are adjusted to ensure the contract value remains the same before and after the corporate action.

**Q: Are index derivatives affected by corporate actions?**

A: No. Index derivatives are not adjusted for corporate actions because the index itself automatically adjusts for corporate actions of its constituent stocks.

### 40.6 Eligibility Questions

**Q: How can I find out which stocks are eligible for F&O trading?**

A: The current list of eligible stocks is available on the NSE website at [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives).

**Q: Can a stock be removed from F&O trading?**

A: Yes. If a stock no longer meets SEBI's eligibility criteria, it may be removed from derivatives trading. The exchange announces such changes via circulars.

---

## Appendix A: Contract Specifications Quick Reference

### Index Derivatives Summary

| Index | Futures | Options Weekly | Options Monthly | Strike Interval | Exercise Style | Settlement |
|-------|---------|---------------|----------------|-----------------|----------------|------------|
| Nifty 50 | Yes | Yes | Yes | 50 | European | Cash |
| Bank Nifty | Yes | Yes | Yes | 100 | European | Cash |
| Fin Nifty | Yes | Yes | Yes | 50 | European | Cash |
| Midcap Select | Yes | Yes | Yes | 25 | European | Cash |
| Nifty IT | Yes | No | Yes | 50 | European | Cash |
| Nifty Next 50 | Yes | No | Yes | 50 | European | Cash |

### Stock Derivatives Summary

| Parameter | Stock Futures | Stock Options |
|-----------|---------------|---------------|
| **Settlement** | Physical Delivery | Physical Delivery |
| **Exercise Style** | N/A | American |
| **Expiry** | Monthly | Monthly |
| **Tick Size** | ₹0.05 | ₹0.05 |
| **Trading Cycle** | 3 serial months | 3 serial months |

### Key Parameters

| Parameter | Typical Value | Dynamic |
|-----------|---------------|---------|
| Tick Size | ₹0.05 / 0.05 points | Stable |
| Exercise Style (Index) | European | Stable |
| Exercise Style (Stock) | American | Stable |
| Settlement (Index) | Cash | Stable |
| Settlement (Stock) | Physical | Stable |
| Lot Size | Varies by instrument | **Dynamic** |
| Strike Interval | Varies by instrument | **Dynamic** |
| Eligible Stocks | Quarterly review | **Dynamic** |

---

## Appendix B: Official Resource Links

| Resource | URL |
|----------|-----|
| **NSE Contract Specifications** | [https://www.nseindia.com/products-services/equity-derivatives-contract-specifications](https://www.nseindia.com/products-services/equity-derivatives-contract-specifications) |
| **NSE Equity Derivatives** | [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives) |
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) |
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE Trading Holidays** | [https://www.nseindia.com/resources/exchange-communication-holidays](https://www.nseindia.com/resources/exchange-communication-holidays) |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) |
| **NSE Clearing Risk Management** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) |
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) |
| **SEBI Regulations** | [https://www.sebi.gov.in/legal/regulations/](https://www.sebi.gov.in/legal/regulations/) |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) |

---

> _End of CONTRACT_SPECIFICATIONS.md — Contract Specifications Reference Document_