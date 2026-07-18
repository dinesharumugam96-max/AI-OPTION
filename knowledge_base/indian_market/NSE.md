# National Stock Exchange of India (NSE) — Reference Document

> **Purpose:** Authoritative reference on the National Stock Exchange of India (NSE) market structure, trading mechanism, derivative products, and data concepts — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com](https://www.nseindia.com) (official website)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-16

---

## Table of Contents

1. [Overview](#1-overview)
2. [Market Structure](#2-market-structure)
3. [Market Segments](#3-market-segments)
4. [Derivative Products](#4-derivative-products)
5. [Major Indices](#5-major-indices)
6. [Trading Sessions](#6-trading-sessions)
7. [Order Types](#7-order-types)
8. [Trading Mechanism](#8-trading-mechanism)
9. [Contract Specifications (Overview)](#9-contract-specifications-overview)
10. [Clearing & Settlement (Overview)](#10-clearing--settlement-overview)
11. [Margin Framework (Overview)](#11-margin-framework-overview)
12. [Market Data Concepts](#12-market-data-concepts)
13. [Official Resources](#13-official-resources)
14. [Cross References](#14-cross-references)
15. [AI Retrieval Keywords](#15-ai-retrieval-keywords)
16. [Metadata](#16-metadata)

---

## 1. Overview

| Field | Value |
|-------|-------|
| **Full Name** | National Stock Exchange of India Limited |
| **Established** | 1992 |
| **Commenced Trading** | 1994 |
| **Location** | Mumbai, Maharashtra, India |
| **Regulator** | Securities and Exchange Board of India (SEBI) |
| **Clearing Corporation** | NSE Clearing Limited (formerly NSCCL) |
| **Website** | [https://www.nseindia.com](https://www.nseindia.com) |
| **Trading System** | Fully automated electronic order-driven market |

The NSE is India's largest financial exchange by turnover and market capitalisation. It operates a fully automated screen-based trading system and has been a pioneer in introducing electronic trading, derivative products, and index services to the Indian capital market. As of 2026, NSE is consistently ranked among the world's largest derivatives exchanges by number of contracts traded.

### Key Characteristics (Stable Concepts)

- **Demutualised entity**: Ownership separated from trading rights.
- **Order-driven market**: No designated market makers; all orders interact on a price-time priority basis.
- **Central counter-party (CCP)**: NSE Clearing Limited acts as the CCP for all trades, guaranteeing settlement.
- **Regulatory oversight**: All products, rules, and margin methodologies are subject to SEBI approval.
- **Risk management**: NSE employs a real-time risk management system with position limits, margin collection, and automated position squaring.

---

## 2. Market Structure

The NSE operates as a fully integrated exchange with multiple market segments, each governed by distinct trading rules, membership requirements, and regulatory frameworks.

### 2.1 Exchange Architecture

```
NSE Limited
├── Capital Market (Equity) Segment
│   ├── Cash/spot trading
│   ├── T+1 settlement (rolling)
│   └── T+0 settlement (select scrips)
├── Futures & Options (F&O) Segment
│   ├── Index derivatives
│   ├── Stock derivatives
│   └── Weekly / Monthly expiry contracts
├── Currency Derivatives (CDS) Segment
│   ├── USD/INR, EUR/INR, GBP/INR, JPY/INR
│   └── Futures & Options
├── Interest Rate Derivatives (IRD) Segment
│   └── Futures on government securities
├── Debt / Wholesale Debt Market (WDM) Segment
│   └── Corporate and government bonds
├── Mutual Fund Service System (MFSS)
└── Electronic Debt Bidding Platform (EDB)
```

### 2.2 Participants

| Participant Type | Role | Regulation |
|------------------|------|------------|
| Trading Members (BROKERS) | Execute trades on behalf of clients | SEBI Registration |
| Clearing Members | Clear and settle trades | NSE Clearing Rules |
| Trading Members (PROPRIETARY) | Trade on own account | SEBI Registration |
| Foreign Portfolio Investors (FPI) | Invest in Indian securities | SEBI (FPI) Regulations |
| Domestic Institutional Investors | Mutual funds, insurance, pension funds | Respective regulators |
| Retail Investors | Individual investors | KYC compliance, SEBI norms |

### 2.3 Regulatory Framework (Subject to Change)

- **Primary Regulator**: SEBI — sets market rules, investor protection norms, margin requirements.
- **Exchange Rules**: NSE by-laws, trading regulations, and circulars (published on nseindia.com).
- **Clearing Rules**: NSE Clearing Limited — margin rules, settlement schedules, default procedures.
- **Key Regulations** (subject to amendment):
  - SEBI (Stock Brokers) Regulations, 1992
  - SEBI (Foreign Portfolio Investors) Regulations, 2019
  - SEBI (Depositories and Participants) Regulations, 2018
  - SEBI (Prohibition of Insider Trading) Regulations, 2015

> **Note on Volatility:** Regulations, lot sizes, contract specifications, and applicable margins change frequently via SEBI and NSE circulars. Always verify current parameters from official sources.

---

## 3. Market Segments

### 3.1 Capital Market (Equity) Segment

- **Instruments**: Equities (common stock), Exchange Traded Funds (ETFs), Real Estate Investment Trusts (REITs), Infrastructure Investment Trusts (InvITs), Units of mutual funds.
- **Settlement**: T+1 rolling settlement (default). T+0 settlement available for select liquid scrips.
- **Trading hours**: 9:15 AM to 3:30 PM (Monday to Friday).
- **Price bands**: Automatic circuit filters; varies by scrip liquidity.

### 3.2 Futures & Options (F&O) Segment

- **Instruments**: Index futures, Index options, Stock futures, Stock options.
- **Underlying indices**: Nifty 50, Bank Nifty, Nifty Financial Services, Nifty Midcap Select, Nifty IT (and others as introduced by NSE).
- **Underlying stocks**: Select equity stocks meeting SEBI eligibility criteria (liquidity, market cap, etc.).
- **Expiry cycle**: Weekly and Monthly contracts.
- **Settlement**: Cash settlement (indices), Physical settlement (stock derivatives as per SEBI framework).

### 3.3 Currency Derivatives (CDS) Segment

- **Instruments**: Currency futures and options.
- **Currency pairs**: USD/INR, EUR/INR, GBP/INR, JPY/INR.
- **Trading hours**: 9:00 AM to 5:00 PM (subject to change).
- **Settlement**: Cash settlement in INR.

### 3.4 Interest Rate Derivatives (IRD) Segment

- **Instruments**: Interest rate futures.
- **Underlying**: Government of India securities (notional bonds).
- **Settlement**: Cash settlement; delivery available on certain contracts.

### 3.5 Wholesale Debt Market (WDM) Segment

- **Instruments**: Government securities, corporate bonds, commercial paper, certificates of deposit.
- **Participants**: Institutional investors, banks, primary dealers.
- **Trading hours**: 9:00 AM to 5:00 PM.

---

## 4. Derivative Products

> **Scope:** This section focuses exclusively on derivative products relevant to options trading and market structure. For detailed options theory, refer to the `books/` knowledge base (e.g., Natenberg, Sinclair).

### 4.1 Index Futures

| Feature | Details |
|---------|---------|
| **Underlying** | Nifty 50, Bank Nifty, Nifty Financial Services, Nifty Midcap Select, etc. |
| **Contract Type** | Futures |
| **Settlement** | Cash settlement |
| **Expiry** | Last Thursday of the month (monthly); Thursday of expiry week (weekly) |
| **Trading cycle** | Up to 3 monthly expiries available |
| **Price step (tick size)** | 0.05 index points |
| **Position limits** | Set by SEBI; varies by index |

### 4.2 Index Options

| Feature | Details |
|---------|---------|
| **Underlying** | Nifty 50, Bank Nifty, Nifty Financial Services, Nifty Midcap Select, etc. |
| **Contract Type** | European-style options (exercise only at expiry) |
| **Settlement** | Cash settlement |
| **Strike Price Intervals** | Varies by index (e.g., Nifty 50: 50 points; Bank Nifty: 100 points) |
| **Expiry** | Weekly (Thursday) and Monthly (last Thursday) |
| **Trading cycle** | Weekly and monthly contracts available |
| **Price step (tick size)** | Minimum 0.05 index points |
| **Exercise style** | European |
| **Premium** | Paid upfront by buyer |

> **Key Distinction:** NSE index options are European-style, meaning they can be exercised only on the expiry date. This differs from American-style options (exercisable any time before expiry) traded on some other exchanges.

### 4.3 Stock Futures

| Feature | Details |
|---------|---------|
| **Underlying** | Select equity stocks meeting SEBI eligibility |
| **Contract Type** | Futures |
| **Settlement** | Physical delivery (as per SEBI framework) |
| **Expiry** | Last Thursday of the month |
| **Lot size** | Varies by stock (determined by price and liquidity) |

### 4.4 Stock Options

| Feature | Details |
|---------|---------|
| **Underlying** | Select equity stocks meeting SEBI eligibility |
| **Contract Type** | American-style options |
| **Settlement** | Physical delivery |
| **Expiry** | Last Thursday of the month |
| **Strike Price Intervals** | Varies by stock price and liquidity |
| **Exercise style** | American |

> **Key Distinction:** Stock options on NSE are American-style, allowing exercise at any time before expiry. Physical settlement means option holders may be required to deliver/take delivery of the underlying shares upon assignment.

### 4.5 Currency Derivatives

| Feature | Details |
|---------|---------|
| **Instruments** | USD/INR Futures & Options, EUR/INR Futures & Options, GBP/INR Futures & Options, JPY/INR Futures & Options |
| **Option Style** | European |
| **Settlement** | Cash settlement |
| **Trading hours** | 9:00 AM to 5:00 PM |

---

## 5. Major Indices

> **Note:** Index composition, weighting, and calculation methodology change periodically via rebalancing. Always verify current index constituents on the official NSE website.

### 5.1 Nifty 50

| Field | Value |
|-------|-------|
| **Full Name** | Nifty 50 |
| **Base Year** | 1995 |
| **Base Value** | 1000 |
| **Number of Constituents** | 50 |
| **Weighting Method** | Free-float market capitalisation |
| **Rebalancing** | Semi-annual (March and September) |
| **Sector Representation** | Diversified across 13+ sectors |
| **Derivatives** | Futures & Options available (weekly & monthly) |

The Nifty 50 is the flagship index of NSE, representing approximately 65% of the free-float market capitalisation of all stocks listed on NSE.

### 5.2 Nifty Bank

| Field | Value |
|-------|-------|
| **Full Name** | Nifty Bank |
| **Base Year** | 2000 |
| **Base Value** | 1000 |
| **Number of Constituents** | 12 (banking stocks) |
| **Weighting Method** | Free-float market capitalisation |
| **Derivatives** | Futures & Options available (weekly & monthly) |

### 5.3 Nifty Financial Services

| Field | Value |
|-------|-------|
| **Full Name** | Nifty Financial Services |
| **Base Year** | 2005 |
| **Base Value** | 1000 |
| **Constituents** | Financial institutions including banks, insurance, NBFCs, asset management |
| **Derivatives** | Futures & Options available (weekly & monthly) |

### 5.4 Nifty Midcap Select

| Field | Value |
|-------|-------|
| **Full Name** | Nifty Midcap Select |
| **Derivatives** | Futures & Options available (weekly & monthly) |

### 5.5 Nifty Next 50

| Field | Value |
|-------|-------|
| **Full Name** | Nifty Next 50 |
| **Derivatives** | Futures & Options available (monthly) |

### 5.6 Nifty IT

| Field | Value |
|-------|-------|
| **Full Name** | Nifty IT |
| **Derivatives** | Futures & Options available (monthly) |

### 5.7 India VIX

| Field | Value |
|-------|-------|
| **Full Name** | India Volatility Index (India VIX) |
| **Calculation Methodology** | Based on the Nifty 50 option prices (similar to CBOE VIX methodology) |
| **Interpretation** | Expected annualised volatility of Nifty 50 over the next 30 calendar days |
| **Expressed As** | Percentage (e.g., India VIX = 15 implies ~15% expected annualised volatility) |

> **Note on Volatility:** India VIX calculation methodology is publicly available on the NSE website. The index composition, strike selection, and calculation methodology may be updated by NSE.

---

## 6. Trading Sessions

> **Note:** Trading session timings are subject to change by SEBI/exchange. Current timings as of 2026.

### 6.1 Normal Trading Days (Monday to Friday)

| Session | Time (IST) | Duration | Activity |
|---------|------------|----------|----------|
| **Pre-Open Session** | 9:00 AM – 9:15 AM | 15 minutes | Order entry, modification, cancellation |
| └ Order Entry Period | 9:00 AM – 9:08 AM | | Orders entered but not matched |
| └ Order Matching | 9:08 AM – 9:12 AM | | Price discovery via equilibrium |
| └ Buffer Period | 9:12 AM – 9:15 AM | | No new orders; pre-open trades executed |
| **Continuous Trading** | 9:15 AM – 3:30 PM | 6 hours 15 minutes | Continuous order matching |
| **Closing Session** | 3:30 PM – 3:40 PM | ~10 minutes | Closing price determination |
| **Post-Close / End of Day** | After 3:40 PM | | End-of-day processing |

### 6.2 Weekly Expiry Day (Thursday) — Derivatives

On Thursday weekly expiry days, the F&O segment follows the same trading hours as regular days with the exception of the **expiry closing time**:

- **Index options expiry**: Position limits and volatility may increase near expiry.
- **Final settlement price**: Calculated as per NSE's settlement price methodology (based on the closing price of the underlying index).

### 6.3 Monthly Expiry (Last Thursday of the Month)

- All monthly derivative contracts expire on the last Thursday of the month.
- If the last Thursday is a trading holiday, expiry is on the preceding trading day.
- Higher volumes and volatility typically observed on monthly expiry days.

---

## 7. Order Types

> These order types apply to the F&O segment unless otherwise noted.

| Order Type | Description | Validity Options |
|------------|-------------|------------------|
| **Market Order (MKT)** | Executes immediately at the best available price(s). No price limit specified. | Day |
| **Limit Order (L)** | Executes only at the specified price or better. | Day, IOC, GTC* |
| **Stop-Loss (SL)** | Becomes a Limit Order when the trigger price is reached. | Day, IOC |
| **Stop-Loss Market (SL-M)** | Becomes a Market Order when the trigger price is reached. | Day, IOC |
| **Immediate or Cancel (IOC)** | Any unexecuted portion of the order is cancelled immediately. | (Validity type, not a separate order) |

**Validity Options:**

| Validity | Meaning |
|----------|---------|
| **Day** | Order valid only for the current trading session. Cancelled if not executed by session end. |
| **IOC** | Immediate or Cancel — any unexecuted portion is cancelled. |
| **GTC (Good-Til-Cancelled)** | **Note:** GTC is **not** available for NSE equity/derivatives. All orders are Day orders. |

> **Note:** GTC orders are not available in the NSE cash and derivatives segments. All orders placed are Day orders by default.

### Additional Order Features

- **Spread Orders**: Available in the F&O segment for entering simultaneous long/short positions in different contract months.
- **Bracket Orders**: Available through certain brokers (not a NSE-native order type; implemented at broker level).
- **Cover Orders**: Available through SEBI-approved broker systems for automatic stop-loss.
- **After Market Orders (AMO)**: Orders placed after market hours for processing the next trading day.

---

## 8. Trading Mechanism

### 8.1 System Architecture

| Component | Description |
|-----------|-------------|
| **Trading System** | NEAT (National Exchange for Automated Trading) |
| **Matching Engine** | Fully automated, order-driven |
| **Order Matching Rule** | Price-time priority |
| **Order Book** | Centralised electronic limit order book |
| **Market Type** | Pure order-driven (no designated market makers on normal contracts) |

### 8.2 Order Matching Logic

1. **Price Priority**: Orders with better prices (higher bids / lower offers) get priority.
2. **Time Priority**: Among orders at the same price, the earliest entered order gets priority.
3. **Order types interact**: Market orders get priority over limit orders at the same price level.

**Example — Price-Time Priority:**
```
Bids (Buys)          —  Price  —  Offers (Sells)
Buy 100 @ 18550.00   — 18550  —  Sell 50  @ 18550.05
Buy 200 @ 18549.95   — 18549  —  Sell 100 @ 18550.10
```
At the best bid (18550.00), the order entered earliest will execute first. At the best offer (18550.05), the order entered earliest will execute first.

### 8.3 Market Phases

| Phase | Description |
|-------|-------------|
| **No Market / Pre-Open** | Order entry for pre-open session. Trade execution occurs after equilibrium price determination. |
| **Continuous Trading** | Continuous matching of buy and sell orders. Market orders, limit orders, and stop-loss orders interact in real time. |
| **Closing** | Closing price determined based on time-weighted average price methodology. |
| **Post Close** | End-of-day processing; no new trades. |

### 8.4 Price Limits and Circuit Breakers

| Mechanism | Description |
|-----------|-------------|
| **Index Circuit Breakers** | Market-wide circuit breakers applied at 10%, 15%, 20% movement (trigger trading halt) |
| **Stock Price Bands** | Daily price band (upper and lower) for individual securities |
| **Derivative Price Limits** | Dynamic price bands derived from the underlying security/index |
| **Operating Range** | For F&O: orders outside a specified operating range are rejected |

---

## 9. Contract Specifications (Overview)

> **WARNING:** Contract specifications — including lot sizes, strike intervals, and expiry cycles — change periodically via NSE circulars. The values below are illustrative and subject to change. Always verify current specifications from the official NSE website.

### 9.1 Nifty 50 Options

| Parameter | Typical Value (Illustrative) |
|-----------|------------------------------|
| **Underlying** | Nifty 50 Index |
| **Multiplier / Lot Size** | Varies (historically ~25–75 units per lot) |
| **Contract Months** | 3 monthly serial, 3 quarterly |
| **Strike Intervals** | 50 points (may increase for OTM strikes) |
| **Expiry Day** | Thursday (weekly), Last Thursday (monthly) |
| **Settlement** | Cash settlement |
| **Exercise Style** | European |
| **Trading Hours** | 9:15 AM – 3:30 PM |

### 9.2 Bank Nifty Options

| Parameter | Typical Value (Illustrative) |
|-----------|------------------------------|
| **Underlying** | Nifty Bank Index |
| **Multiplier / Lot Size** | Varies (historically ~15–40 units per lot) |
| **Contract Months** | 3 monthly serial, 3 quarterly |
| **Strike Intervals** | 100 points (may increase for OTM strikes) |
| **Expiry Day** | Thursday (weekly), Last Thursday (monthly) |
| **Settlement** | Cash settlement |
| **Exercise Style** | European |

### 9.3 Stock Options (Illustrative)

| Parameter | Typical Value |
|-----------|---------------|
| **Underlying** | Individual equity stocks |
| **Lot Size** | Varies by stock (determined by price) |
| **Expiry** | Last Thursday of the month |
| **Strike Intervals** | Based on stock price range |
| **Settlement** | Physical delivery |
| **Exercise Style** | American |

### 9.4 Weekly Contracts

| Feature | Detail |
|---------|--------|
| **Availability** | Nifty 50, Bank Nifty, Nifty Financial Services, Nifty Midcap Select |
| **Expiry** | Every Thursday |
| **Purpose** | Enables precise short-term hedging and speculation |
| **Risk** | Higher gamma and time decay near expiry |

---

## 10. Clearing & Settlement (Overview)

> **Scope:** This section provides an overview of the settlement process. For detailed clearing rules, position limits, and settlement procedures, refer to NSE Clearing Limited circulars and the NSE website.

Clearing and settlement for all NSE trades is performed by **NSE Clearing Limited** (formerly NSCCL), which acts as the central counter-party (CCP) to every trade.

### 10.1 Settlement Cycle

| Segment | Settlement Cycle | Settlement Type |
|---------|-----------------|-----------------|
| **Equity (Capital Market)** | T+1 (default) | Delivery vs. Payment |
| **Equity (Select Scrips)** | T+0 (optional) | Delivery vs. Payment |
| **Index Derivatives** | T+1 | Cash settlement |
| **Stock Derivatives** | T+1 | Physical delivery |
| **Currency Derivatives** | T+1 | Cash settlement |

### 10.2 Derivatives Settlement

- **Index Options**: Exercised in-the-money (ITM) options are automatically exercised at expiry. Settlement is in cash (difference between strike and settlement price).
- **Index Futures**: Cash-settled at the final settlement price on expiry.
- **Stock Options (ITM)**: Physically settled — the option holder's account receives/delivers the underlying shares.
- **Stock Futures**: Physically settled — all open positions result in delivery of underlying shares.
- **Auto Exercise**: All ITM options at expiry are automatically exercised (with exceptions as per NSE rules for small differences).

### 10.3 Key Settlement Concepts

| Concept | Description |
|---------|-------------|
| **Final Settlement Price** | Calculated based on the closing price of the underlying index/stock on expiry day |
| **Exercise** | Only at expiry for European options; any time before expiry for American options |
| **Assignment** | Random allocation among short option holders |
| **Pay-in/Pay-out** | Funds/securities are debited/credited on settlement day |

---

## 11. Margin Framework (Overview)

> **WARNING:** Margin rules change frequently via SEBI and NSE circulars. This section provides an overview of the margin framework. Always verify current margin parameters from official sources.

### 11.1 Derivatives Margin Components (Stable Concepts)

| Margin Type | Description | Applicable To |
|-------------|-------------|---------------|
| **SPAN Margin** | Minimum risk margin based on portfolio risk (Standard Portfolio Analysis of Risk) | All F&O positions |
| **Extreme Loss Margin (ELM)** | Additional margin to cover extreme market moves | All F&O positions |
| **Net Option Premium (NOP)** | Margin equal to the total premium of short options | Short option positions |
| **Mark-to-Market (MTM)** | Daily settlement of profit/loss | Futures positions |
| **Additional / Special Margin** | Imposed during periods of high volatility or concentration | As directed by SEBI/NSE |

### 11.2 SPAN Margin Framework

SPAN (Standard Portfolio Analysis of Risk) is a risk-based margin system licensed from the Chicago Mercantile Exchange (CME). It evaluates the overall risk of a portfolio by simulating various market scenarios.

**Key SPAN Parameters:**

| Parameter | Description |
|-----------|-------------|
| **Price Scan Range** | Expected daily price movement used in scenario analysis |
| **Volatility Scan Range** | Expected change in implied volatility |
| **Scan Points** | Specific movements of underlying price and volatility considered |
| **Inter-commodity Spread Credits** | Reduces margin for offsetting positions across correlated products |
| **Short Option Minimum** | Minimum charge for short options |

### 11.3 ELM (Extreme Loss Margin)

- Applied as a fixed percentage of contract value.
- SEBI sets the ELM percentage based on market conditions.
- ELM is separate from SPAN margin and is not reduced by hedges/offsets.

### 11.4 Position Limits

| Segment | Limit Type | Description |
|---------|------------|-------------|
| **Index Derivatives** | Market-wide position limit | Maximum open interest across all expiry months |
| | Client-level limit | Per client based on net worth / exposure |
| **Stock Derivatives** | Market-wide position limit | Percentage of free-float shares |
| | Client-level limit | Based on stock liquidity classification |

Position limits are set by SEBI and may be updated via circulars.

---

## 12. Market Data Concepts

### 12.1 Option Chain

The **Option Chain** is the primary data structure for options trading on NSE. It displays all available strike prices for a given underlying instrument across all available expiry dates.

**Standard Option Chain Structure (NSE):**

| Field | Description |
|-------|-------------|
| **Strike Price** | The predetermined price at which the option can be exercised |
| **Expiry Date** | The date on which the option contract expires |
| **Underlying Price** | Current market price of the underlying index/stock |
| **Calls Bid/Ask** | Best bid and ask prices for call options at each strike |
| **Puts Bid/Ask** | Best bid and ask prices for put options at each strike |
| **Calls Open Interest** | Total outstanding call option contracts (not yet closed/expired) |
| **Puts Open Interest** | Total outstanding put option contracts (not yet closed/expired) |
| **Calls Volume** | Number of call option contracts traded in the current session |
| **Puts Volume** | Number of put option contracts traded in the current session |
| **Last Price** | Last traded price (LTP) for each strike |
| **Implied Volatility** | Implied volatility derived from option prices |
| **Greeks** | Delta, Gamma, Vega, Theta (available via NSE data feed / broker platforms) |

**Usage in Trading:**

- **Strike selection**: Traders select strikes based on market view, risk tolerance, and strategy.
- **OI analysis**: Changes in open interest indicate flow of money and positioning.
- **PCR Analysis**: Put-Call Ratio (Volume and OI) indicates market sentiment.
- **IV Analysis**: Implied volatility levels across strikes help identify relative value.

### 12.2 Open Interest (OI)

| Concept | Description |
|---------|-------------|
| **Definition** | Total number of outstanding option or futures contracts that have not been closed, exercised, or expired |
| **Significance** | Indicates market participation, depth, and positioning |
| **Distinction** | Unlike volume (which counts total trades), OI counts the net number of open positions |
| **Change in OI** | +OI = new positions being opened; -OI = positions being closed |
| **OI Building** | Typically indicates conviction in the prevailing trend |
| **OI Declining** | Typically indicates position unwinding or uncertainty |

**OI Sentiment Interpretation:**

| Price Action | OI Change | Interpretation |
|-------------|-----------|----------------|
| Price ↑ | OI ↑ | Strong bullish — new long positions |
| Price ↑ | OI ↓ | Bullish exhaustion — shorts covering |
| Price ↓ | OI ↑ | Strong bearish — new short positions |
| Price ↓ | OI ↓ | Bearish exhaustion — longs liquidating |
| Price Rangebound | OI ↑ | Accumulation / distribution |

### 12.3 Put-Call Ratio (PCR)

| Field | Description |
|-------|-------------|
| **PCR Volume** | Total put volume ÷ Total call volume for a given period |
| **PCR OI** | Total put OI ÷ Total call OI |
| **PCR (Strike-wise)** | Put OI ÷ Call OI at each individual strike |
| **Interpretation** | > 1.0 = bearish bias (more puts); < 0.7 = bullish bias (more calls) |
| **Contrarian Use** | Extreme PCR values can signal market tops (very high PCR) or bottoms (very low PCR) |

> **Note:** PCR is a sentiment indicator, not a definitive trading signal. It should be used in conjunction with other analysis.

### 12.4 Max Pain (Maximum Pain)

| Concept | Description |
|---------|-------------|
| **Definition** | The strike price at which the total value of all outstanding options (calls + puts) is minimised — i.e., the price where option buyers collectively lose the most money |
| **Calculation** | Sum of (Call OI × (Underlying − Strike)) + (Put OI × (Strike − Underlying)) for each strike; the strike with the minimum total is "Max Pain" |
| **Market Relevance** | Some traders believe the underlying price is "pinned" toward Max Pain near expiry |

> **Note:** Max Pain is a market observation, not a guaranteed outcome. It is more relevant near expiry for high-OI underlying contracts.

### 12.5 India VIX (Detailed)

| Field | Description |
|-------|-------------|
| **Full Name** | India Volatility Index |
| **Introduced** | 2008 (re-launched with new methodology in 2014) |
| **Methodology** | Based on the CBOE VIX methodology — uses Nifty 50 option bid/ask prices for near- and next-term expiries |
| **Calculation** | Weighted average of implied volatilities across a range of strike prices for two consecutive expiries |
| **Interpretation** | Expected annualised percentage movement in Nifty 50 over the next 30 calendar days |
| **Range** | Historically 10–40 (normal); can exceed 50 during crisis |
| **Trading Hours** | Published real-time during market hours |
| **No Derivative** | As of 2026, India VIX futures/options are not available on NSE (subject to change) |

**India VIX Interpretation Guide:**

| India VIX Range | Market Perception |
|-----------------|-------------------|
| < 15 | Low expected volatility; complacent market |
| 15 – 25 | Normal volatility range |
| 25 – 35 | Elevated volatility; uncertainty priced in |
| > 35 | High fear/stress; crisis-level volatility |

> **Note on Volatility:** India VIX levels should be interpreted relative to recent history. Regime identification (low, normal, high) depends on percentile rank vs. trailing 6–12 months, not absolute values.

### 12.6 Option Greeks (at NSE)

Greeks are available through NSE's market data feed and most broker platforms. For the underlying theory of Greeks, refer to the `books/` knowledge base.

| Greek | NSE Data Availability |
|-------|-----------------------|
| **Delta** | Available in option chain data feed |
| **Gamma** | Available in option chain data feed |
| **Theta** | Available in option chain data feed |
| **Vega** | Available in option chain data feed |
| **Rho** | Less commonly provided (small impact for short-dated options) |

---

## 13. Official Resources

### 13.1 NSE Websites

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Main Website** | [https://www.nseindia.com](https://www.nseindia.com) | All market data, rules, circulars |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | Live equity data |
| **Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time option chain data |
| **India VIX** | [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix) | India VIX data |
| **F&O (Derivatives)** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | F&O segment data |
| **Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical price data downloads |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) (or `/circulars`) | Official circulars (rules, lot size, margining) |
| **NSE Clearing** | [https://www.nseindia.com/regulations/clearing-corporation](https://www.nseindia.com/regulations/clearing-corporation) | Clearing rules and circulars |

### 13.2 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars, investor protection |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | All SEBI regulatory circulars |
| **Depositories** | [https://www.nsdl.co.in](https://www.nsdl.co.in) (NSDL) / [https://www.cdslindia.com](https://www.cdslindia.com) (CDSL) | Dematerialised securities |

### 13.3 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Index Methodology** | [https://www.niftyindices.com](https://www.niftyindices.com) | Index methodology, composition, rebalancing |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |

### 13.4 Data APIs

| Resource | URL | Content |
|----------|-----|---------|
| **NSE APIs** | Various (documented on nseindia.com) | Public market data endpoints (used by third-party tools) |

> **Note:** NSE does not officially publish a public REST API. Third-party libraries exist but may not be stable. For programmatic access, consider: NSE's data feed vendors, Bloomberg Terminal, Reuters, or SEBI-registered data vendors.

---

## 14. Cross References

### 14.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 14.2 Book-Based Concepts (Options Theory)

For the theoretical foundations of options trading that apply to NSE products, refer to these book knowledge bases:

| Book | Applies To |
|------|------------|
| **Natenberg** (Option Volatility & Pricing) | Option pricing, Greeks, volatility, spreads, strategies |
| **Sinclair OTP** (Option Trading) | Pricing models, volatility dynamics, risk management |
| **Sinclair PO** (Positional Option Trading) | Trade structuring, sizing, exit rules |
| **Sinclair VT** (Volatility Trading) | Volatility surface, regime identification, vega strategies |
| **Macmillan** (Options as a Strategic Investment) | Comprehensive options strategies, advanced structures |

### 14.3 Key Connections to Existing Concepts

| Existing Concept | NSE Context |
|-----------------|-------------|
| **Implied Volatility (VOL-001)** | India VIX; Option chain IV data |
| **Option Pricing (CPT-001)** | European (index) vs. American (stock) exercise styles matter for pricing |
| **Delta Hedging (STR-020)** | Weekly expiry requires dynamic gamma management |
| **Volatility Skew (VOL-004)** | Observable in NSE option chain; skew tends to be more pronounced in Indian markets |
| **Time Decay / Theta (GRK-004)** | Weekly expiry accelerates theta decay near close on expiry Thursday |
| **Position Sizing (RSK-010)** | Lot size restrictions; index vs. stock sizing considerations |
| **Risk Management (RSK)** | SPAN margin framework; ELM; physical settlement risk for stock options |

---

## 15. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the NSE document.

### High Priority Keywords

```
nse, nse india, national stock exchange, indian stock market, options trading india,
futures and options, f&o, nifty 50, bank nifty, nifty financial services, nifty midcap select,
india vix, option chain, open interest, put call ratio, pcr, max pain, span margin,
nse clearing, settlement india, derivate contract spec, nse lot size, nse expiry,
weekly expiry, monthly expiry, pre-open session, continuous trading, price-time priority,
neat trading system, order types nse, market order, limit order, stop loss, european option,
american option, index option, stock option
```

### Medium Priority Keywords

```
nse market segments, capital market, currency derivatives, interest rate derivatives,
wholesale debt market, nse trading hours, nse trading mechanism, index circuit breaker,
price band, position limit, exercise style, cash settlement, physical delivery,
final settlement price, extreme loss margin, elm, net option premium, nop,
mark to market, mtm, option greeks nse, implied volatility nse, stock futures,
stock options india, nse data, nse api, nse resources, trading session nse
```

### Low Priority (Contextual)

```
nse history, nse established, sebi regulations, fpi regulations, insider trading rules,
t+1 settlement, t+0 settlement, circuit filter, after market order, amo, spread order,
bracket order, cover order, trading member, clearing member, retail investor,
domestic institutional investor, foreign portfolio investor
```

---

## 16. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | NSE-REF-v1.0 |
| **Title** | National Stock Exchange of India (NSE) — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Primary Source** | [https://www.nseindia.com](https://www.nseindia.com) (official NSE website) |
| **Supporting Sources** | SEBI circulars (sebi.gov.in), NSE Clearing circulars, Nifty Indices methodology documents |
| **Source Authority** | NSE Limited (official); SEBI (regulatory) |
| **Last Reviewed** | 2026-07-16 |
| **Review Cycle** | 6 months (or earlier when significant regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Market Structure / Derivative Products / Data Concepts |
| **Preceding Documents** | None (first NSE document in repository) |
| **Successor Documents** | None planned |

### Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-16 | AI Trading KB | Initial creation. All sections populated from NSE website and official sources. |

---

## Appendix A: Quick Reference Table

### Index Derivative Contracts at NSE (Illustrative — Verify Current Specifications)

| Index | Futures | Options Weekly | Options Monthly | Exercise Style |
|-------|---------|---------------|----------------|----------------|
| Nifty 50 | YES | YES | YES | European |
| Nifty Bank | YES | YES | YES | European |
| Nifty Financial Services | YES | YES | YES | European |
| Nifty Midcap Select | YES | YES | YES | European |
| Nifty Next 50 | YES | NO | YES | European |
| Nifty IT | YES | NO | YES | European |

### Weekly Expiry Schedule (Illustrative)

| Index | Weekly Expiry Day |
|-------|-------------------|
| Nifty 50 | Thursday |
| Nifty Bank | Thursday |
| Nifty Financial Services | Thursday |
| Nifty Midcap Select | Thursday |

---

## Appendix B: Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All contract specifications, margin rules, position limits, and regulatory details are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current specifications, margin requirements, and regulatory rules from the **official NSE website** and **SEBI circulars** before trading.
> 5. Derivative trading involves **substantial risk** and is not suitable for all investors.

---

> _End of NSE.md — National Stock Exchange of India Reference Document_