# Market Microstructure — Reference Document

> **Purpose:** Authoritative reference on market microstructure — exchange architecture, order execution, matching engine, liquidity dynamics, price discovery, and trading mechanisms in the Indian securities market — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com](https://www.nseindia.com) (official NSE website)
> **Supporting Sources:** [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), [https://www.nseclearing.in](https://www.nseclearing.in) (NSE Clearing), [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-18

---

## Table of Contents

1. [Overview](#1-overview)
2. [What is Market Microstructure?](#2-what-is-market-microstructure)
3. [Objectives](#3-objectives)
4. [Exchange Architecture](#4-exchange-architecture)
5. [Market Participants](#5-market-participants)
6. [Trading Sessions](#6-trading-sessions)
7. [Order Lifecycle](#7-order-lifecycle)
8. [Order Types](#8-order-types)
9. [Price-Time Priority](#9-price-time-priority)
10. [Order Matching Engine](#10-order-matching-engine)
11. [Continuous Matching Process](#11-continuous-matching-process)
12. [Auction Market](#12-auction-market)
13. [Pre-Open Market](#13-pre-open-market)
14. [Post-Close Market](#14-post-close-market)
15. [Block Deal Window](#15-block-deal-window)
16. [Bulk Deal Window](#16-bulk-deal-window)
17. [Circuit Breakers](#17-circuit-breakers)
18. [Price Bands](#18-price-bands)
19. [Tick Size](#19-tick-size)
20. [Bid-Ask Spread](#20-bid-ask-spread)
21. [Market Depth](#21-market-depth)
22. [Liquidity](#22-liquidity)
23. [Order Book Structure](#23-order-book-structure)
24. [Order Queue](#24-order-queue)
25. [Queue Position](#25-queue-position)
26. [Partial Fills](#26-partial-fills)
27. [Trade Execution](#27-trade-execution)
28. [Trade Confirmation](#28-trade-confirmation)
29. [Trade Reporting](#29-trade-reporting)
30. [Clearing Workflow (Overview)](#30-clearing-workflow-overview)
31. [Settlement Workflow (Overview)](#31-settlement-workflow-overview)
32. [Market Impact](#32-market-impact)
33. [Slippage](#33-slippage)
34. [Transaction Costs](#34-transaction-costs)
35. [High Frequency Trading](#35-high-frequency-trading)
36. [Algorithmic Trading](#36-algorithmic-trading)
37. [Smart Order Routing](#37-smart-order-routing)
38. [Institutional Trading](#38-institutional-trading)
39. [Retail Trading](#39-retail-trading)
40. [Market Efficiency](#40-market-efficiency)
41. [Information Asymmetry](#41-information-asymmetry)
42. [Adverse Selection](#42-adverse-selection)
43. [Inventory Risk](#43-inventory-risk)
44. [Bid-Ask Spread Components](#44-bid-ask-spread-components)
45. [Volatility and Liquidity Relationship](#45-volatility-and-liquidity-relationship)
46. [Market Quality Metrics](#46-market-quality-metrics)
47. [Stable Concepts](#47-stable-concepts)
48. [Dynamic Information](#48-dynamic-information)
49. [Official Resources](#49-official-resources)
50. [Cross References](#50-cross-references)
51. [Knowledge Graph Relationships](#51-knowledge-graph-relationships)
52. [AI Retrieval Keywords](#52-ai-retrieval-keywords)
53. [Metadata](#53-metadata)
54. [Version History](#54-version-history)
55. [Disclaimer](#55-disclaimer)

---

## 1. Overview

| Field | Value |
|-------|-------|
| **Full Name** | Market Microstructure |
| **Domain** | Financial Market Structure / Exchange Operations |
| **Primary Exchange** | National Stock Exchange of India (NSE) |
| **Regulator** | Securities and Exchange Board of India (SEBI) |
| **Clearing Corporation** | NSE Clearing Limited (formerly NSCCL) |
| **Trading System** | NEAT (National Exchange for Automated Trading) |
| **Matching Engine** | Fully automated, order-driven, price-time priority |
| **Market Type** | Pure order-driven market (no designated market makers) |

**Market Microstructure** is the study of the processes and mechanisms that govern how financial markets operate at the most granular level. It examines how orders arrive, how they are matched, how prices are formed, how trades are executed, and how information is incorporated into prices.

In the context of the Indian securities market, market microstructure encompasses the NSE's NEAT trading system, the order matching engine, the price-time priority algorithm, the pre-open and continuous trading sessions, circuit breakers, and the entire lifecycle of an order from placement to settlement.

Understanding market microstructure is essential for:

- **Traders**: To minimise execution costs, reduce slippage, and understand market impact.
- **Algorithmic Traders**: To design execution algorithms that interact optimally with the order book.
- **Risk Managers**: To understand liquidity risk and market dynamics during stressed conditions.
- **Quantitative Analysts**: To model price formation, order flow, and market impact.
- **Regulators**: To design rules that ensure fair, transparent, and efficient markets.

### Key Characteristics (Stable Concepts)

- **Order-driven market**: NSE operates a pure order-driven market where all orders interact directly without designated market makers.
- **Price-time priority**: Orders are matched based on best price first, then earliest arrival time.
- **Centralised limit order book**: All buy and sell orders are consolidated in a single electronic book.
- **Anonymous trading**: Counterparties are not revealed until after trade execution.
- **Automated matching**: The matching engine operates electronically with no human intervention.
- **Continuous trading with call auctions**: Continuous matching during regular hours; call auctions during pre-open and post-close.
- **Real-time trade reporting**: All trades are reported and disseminated in real-time.
- **Central counter-party (CCP)**: NSE Clearing Limited acts as the CCP, guaranteeing settlement.

### Importance in Trading

| Aspect | Significance |
|--------|-------------|
| **Execution Quality** | Understanding microstructure improves order placement and reduces costs |
| **Algorithm Design** | Microstructure knowledge is essential for designing execution algorithms |
| **Liquidity Assessment** | Market depth and order book dynamics reveal true liquidity |
| **Price Discovery** | The matching process determines how prices are formed |
| **Transaction Cost Analysis** | Microstructure provides the framework for measuring execution costs |
| **Regulatory Compliance** | Many regulations govern market microstructure (circuit breakers, price bands) |

---

## 2. What is Market Microstructure?

### 2.1 Definition

Market microstructure is the branch of financial economics that studies the process by which prices are formed in financial markets. It examines the specific trading mechanisms, rules, and procedures that govern the exchange of assets between buyers and sellers.

### 2.2 Key Questions Answered

Market microstructure addresses the following fundamental questions:

| Question | Description |
|----------|-------------|
| **How do orders arrive?** | What determines the flow of buy and sell orders to the market? |
| **How are orders matched?** | What rules govern the matching of buyers and sellers? |
| **How are prices formed?** | What is the process by which transaction prices are determined? |
| **How is information reflected in prices?** | How quickly and completely does new information get incorporated into prices? |
| **What are the costs of trading?** | What costs do traders face (spreads, fees, market impact)? |
| **How does market design affect outcomes?** | How do trading rules affect liquidity, volatility, and efficiency? |

### 2.3 Components of Market Microstructure

```
Market Microstructure Components:

┌──────────────────────────────────────────────┐
│           Market Structure                    │
│  • Exchange Type (Order-driven vs. Quote)     │
│  • Trading Sessions                           │
│  • Listing Requirements                       │
├──────────────────────────────────────────────┤
│           Order Handling                      │
│  • Order Types                                │
│  • Order Book Structure                       │
│  • Queue Priority Rules                       │
├──────────────────────────────────────────────┤
│           Matching Engine                     │
│  • Price-Time Priority                        │
│  • Continuous Matching                        │
│  • Call Auctions                              │
├──────────────────────────────────────────────┤
│           Price Discovery                     │
│  • Bid-Ask Spread                             │
│  • Market Depth                               │
│  • Price Impact                               │
├──────────────────────────────────────────────┤
│           Market Participants                 │
│  • Retail vs. Institutional                   │
│  • Algorithmic Traders                        │
│  • Market Makers                              │
├──────────────────────────────────────────────┤
│           Post-Trade                          │
│  • Clearing                                   │
│  • Settlement                                 │
│  • Trade Reporting                            │
└──────────────────────────────────────────────┘
```

### 2.4 Why Microstructure Matters for Traders

| Trader Type | Why Microstructure Matters |
|-------------|---------------------------|
| **Retail** | Understanding spreads and slippage improves execution quality |
| **Swing/Positional** | Market impact affects large order execution |
| **Intraday** | Order book dynamics provide short-term trading signals |
| **Algorithmic** | Microstructure is the foundation of execution algorithm design |
| **Institutional** | Minimising market impact is critical for large block orders |
| **Options** | Understanding underlying microstructure informs options pricing |

---

## 3. Objectives

### 3.1 Core Objectives of Market Microstructure Analysis

| Objective | Description |
|-----------|-------------|
| **Understand Price Formation** | Explain how transaction prices are determined from the order book |
| **Measure Trading Costs** | Quantify explicit and implicit costs of trading |
| **Assess Market Quality** | Evaluate liquidity, transparency, and fairness of markets |
| **Design Optimal Execution** | Develop algorithms and strategies to minimise execution costs |
| **Model Order Flow** | Understand the statistical properties of order arrivals and cancellations |
| **Evaluate Regulatory Impact** | Assess how rules affect market behaviour and outcomes |
| **Improve Market Design** | Inform exchange and regulatory decisions on market structure |

### 3.2 Use Cases

| Use Case | Application |
|----------|-------------|
| **Transaction Cost Analysis (TCA)** | Measure and analyse the cost of executing trades |
| **Execution Algorithm Design** | Develop VWAP, TWAP, Implementation Shortfall algorithms |
| **Liquidity Monitoring** | Track market depth and spread dynamics in real-time |
| **Market Surveillance** | Detect market manipulation and abnormal trading patterns |
| **Risk Management** | Assess liquidity risk under normal and stressed conditions |
| **Regulatory Policy** | Design circuit breakers, position limits, and market-wide safeguards |

---

## 4. Exchange Architecture

### 4.1 NSE Architecture Overview

```
NSE Trading System Architecture:

┌─────────────────────────────────────────────────────┐
│                    NSE Limited                       │
├─────────────────────────────────────────────────────┤
│                                                      │
│  ┌──────────────────────────────────────────┐       │
│  │         NEAT Trading System              │       │
│  │  (National Exchange for Automated        │       │
│  │           Trading)                       │       │
│  │                                          │       │
│  │  ┌──────────────┐  ┌──────────────┐     │       │
│  │  │  Order Entry  │  │  Matching    │     │       │
│  │  │  Gateway      │  │  Engine      │     │       │
│  │  └──────────────┘  └──────────────┘     │       │
│  │                                          │       │
│  │  ┌──────────────┐  ┌──────────────┐     │       │
│  │  │  Market Data  │  │  Trade       │     │       │
│  │  │  Feed         │  │  Reporting   │     │       │
│  │  └──────────────┘  └──────────────┘     │       │
│  └──────────────────────────────────────────┘       │
│                                                      │
│  ┌──────────────────────────────────────────┐       │
│  │         NSE Clearing Limited              │       │
│  │  ┌──────────────┐  ┌──────────────┐     │       │
│  │  │  Clearing     │  │  Risk        │     │       │
│  │  │  Engine       │  │  Management  │     │       │
│  │  └──────────────┘  └──────────────┘     │       │
│  └──────────────────────────────────────────┘       │
│                                                      │
│  ┌──────────────────────────────────────────┐       │
│  │        Depositories                       │       │
│  │  ┌──────────────┐  ┌──────────────┐     │       │
│  │  │  NSDL         │  │  CDSL        │     │       │
│  │  └──────────────┘  └──────────────┘     │       │
│  └──────────────────────────────────────────┘       │
│                                                      │
└─────────────────────────────────────────────────────┘
```

### 4.2 Key Components

| Component | Function | Description |
|-----------|----------|-------------|
| **NEAT Trading System** | Order entry, matching, market data | Core electronic trading platform of NSE |
| **Order Entry Gateway** | Order acceptance and validation | Receives orders from trading members, validates, and forwards to matching engine |
| **Matching Engine** | Order matching | Matches buy and sell orders based on price-time priority |
| **Market Data Feed** | Real-time data dissemination | Broadcasts trades, quotes, and order book updates to market participants |
| **Trade Reporting** | Trade confirmation | Generates trade confirmations and reports to clearing corporation |
| **Clearing Engine** | Risk management, netting | Computes net obligations, collects margins, manages default risk |
| **Surveillance System** | Market monitoring | Monitors trading activity for manipulation, insider trading, and rule violations |

### 4.3 NEAT System Specifications

| Parameter | Description |
|-----------|-------------|
| **System Name** | NEAT (National Exchange for Automated Trading) |
| **Introduced** | 1994 |
| **Matching Algorithm** | Price-time priority |
| **Order Types Supported** | Market, Limit, Stop-Loss, Stop-Loss Market, IOC |
| **Market Type** | Order-driven (no designated market makers) |
| **Latency** | Milliseconds (system is continuously upgraded) |
| **Capacity** | Millions of orders per day |
| **Disaster Recovery** | Full redundancy with DR site |

> **Note:** NEAT system specifications, latency, and capacity are subject to continuous upgrades. Verify current specifications from official NSE publications.

---

## 5. Market Participants

### 5.1 Participant Categories

| Participant Type | Description | Regulation |
|-----------------|-------------|------------|
| **Trading Members (Brokers)** | Execute trades on behalf of clients or their own account | SEBI Registration, NSE Membership |
| **Clearing Members** | Clear and settle trades; manage risk and margin | NSE Clearing Rules |
| **Trading Members (Proprietary)** | Trade on own account using firm capital | SEBI Registration |
| **Foreign Portfolio Investors (FPI)** | Invest in Indian securities from outside India | SEBI (FPI) Regulations |
| **Domestic Institutional Investors** | Mutual funds, insurance companies, pension funds | Respective regulators (SEBI, IRDA, PFRDA) |
| **Retail Investors** | Individual investors trading for personal accounts | KYC compliance, SEBI norms |
| **Algorithmic Traders** | Use automated systems to generate and submit orders | SEBI algo trading regulations |
| **Market Makers** | Provide liquidity in specific securities (limited on NSE) | Exchange-specific agreements |

### 5.2 Participant Interaction

```
Order Flow Based on Participant Type:

         ┌─────────────┐
         │  Retail      │─────┐
         │  Investor    │     │
         └─────────────┘     │
                              │
         ┌─────────────┐     │
         │  FII / FPI   │─────┤
         └─────────────┘     │     ┌──────────────┐     ┌──────────────┐
                              ├────►│  Trading     │─────►│  Matching    │
         ┌─────────────┐     │     │  Member      │     │  Engine      │
         │  DII         │─────┤     │  (Broker)    │     │              │
         └─────────────┘     │     └──────────────┘     └──────┬───────┘
                              │                                │
         ┌─────────────┐     │                                │
         │  Proprietary│─────┘                                │
         │  Trader     │                                      │
         └─────────────┘                                      │
                                                              ▼
                                                      ┌──────────────┐
                                                      │  NSE         │
                                                      │  Clearing    │
                                                      │  Limited     │
                                                      └──────────────┘
```

### 5.3 Participant Roles in Order Book

| Participant | Typical Role | Order Book Behaviour |
|-------------|--------------|---------------------|
| **Retail** | Price takers | Submit market orders; add to order flow |
| **Institutional** | Price takers (mostly) | Large orders broken into smaller pieces |
| **Proprietary** | Price makers and takers | May provide liquidity or take it |
| **Algorithmic** | Both | Statistical arbitrage, market making, execution |
| **Market Makers** | Price makers (limited) | Provide two-way quotes in specific securities |

---

## 6. Trading Sessions

### 6.1 Session Overview

| Session | Time (IST) | Duration | Activity |
|---------|------------|----------|----------|
| **Pre-Open Session** | 9:00 AM – 9:15 AM | 15 minutes | Order entry, modification, cancellation; price discovery |
| **Pre-Open Order Entry** | 9:00 AM – 9:08 AM | 8 minutes | Orders entered but not matched |
| **Pre-Open Order Matching** | 9:08 AM – 9:12 AM | 4 minutes | Price discovery via equilibrium |
| **Pre-Open Buffer** | 9:12 AM – 9:15 AM | 3 minutes | No new orders; pre-open trades executed |
| **Continuous Trading** | 9:15 AM – 3:30 PM | 6 hours 15 minutes | Continuous order matching |
| **Closing Session** | 3:30 PM – 3:40 PM | ~10 minutes | Closing price determination |
| **Post-Close / End of Day** | After 3:40 PM | — | End-of-day processing |

> **Note:** Trading session timings are subject to change by SEBI/NSE. Current timings should be verified from official NSE circulars.

### 6.2 Session Flow Diagram

```
Trading Session Flow:

 9:00 AM ─────────────────► 9:15 AM ────────────────────► 3:30 PM ───────► 3:40 PM
  │                          │                              │               │
  ▼                          ▼                              ▼               ▼
┌──────────┐            ┌──────────────┐             ┌──────────┐    ┌──────────┐
│Pre-Open  │            │  Continuous  │             │ Closing  │    │Post-Close│
│Session   │───────────►│  Trading     │────────────►│ Session  │───►│          │
│(15 min)  │            │  (6h 15m)    │             │ (10 min) │    │          │
└──────────┘            └──────────────┘             └──────────┘    └──────────┘
     │                                                                    │
     │  Order Entry (9:00-9:08)                                           │
     │  Price Discovery (9:08-9:12)                                       │
     │  Buffer (9:12-9:15)                                                │
     │                                                                    │
     │                                                                    ▼
     │                                                             ┌──────────┐
     │                                                             │ End of   │
     └─────────────────────────────────────────────────────────────►│ Day      │
                                                                    │Processing│
                                                                    └──────────┘
```

---

## 7. Order Lifecycle

### 7.1 Complete Order Lifecycle

```
Order Lifecycle from Placement to Settlement:

Step 1: Order Creation
  ┌────────────────────────────────────────────┐
  │ Trader decides to buy/sell a security       │
  │ Selects order type (Market, Limit, SL, etc.)│
  │ Specifies quantity, price (if Limit),       │
  │ validity (Day, IOC)                         │
  └────────────────────────────────────────────┘
                      ↓
Step 2: Order Transmission
  ┌────────────────────────────────────────────┐
  │ Order sent from trading terminal            │
  │ → Broker's trading server                   │
  │ → NSE's Order Entry Gateway (NEAT)          │
  └────────────────────────────────────────────┘
                      ↓
Step 3: Order Validation
  ┌────────────────────────────────────────────┐
  │ NSE validates:                              │
  │ • Security is tradeable                     │
  │ • Price within operating range              │
  │ • Quantity meets lot size requirements      │
  │ • Trading member has sufficient margin      │
  └────────────────────────────────────────────┘
                      ↓
Step 4: Order Entry into Order Book
  ┌────────────────────────────────────────────┐
  │ Valid order enters the limit order book    │
  │ Assigned a timestamp (unique order ID)     │
  │ Placed in the appropriate price queue      │
  └────────────────────────────────────────────┘
                      ↓
Step 5: Order Matching
  ┌────────────────────────────────────────────┐
  │ Matching engine attempts to match order    │
  │ • Checks for contra-side orders at same    │
  │   or better price                           │
  │ • Applies price-time priority               │
  │ • Executes full or partial fill             │
  └────────────────────────────────────────────┘
                      ↓
Step 6: Trade Execution
  ┌────────────────────────────────────────────┐
  │ If matched:                                 │
  │ • Trade is executed                         │
  │ • Trade confirmation generated              │
  │ • Order book updated                        │
  │ • Market data feed updated                  │
  │                                              │
  │ If not matched:                              │
  │ • Order remains in the book                  │
  │ • Visible in market depth                    │
  └────────────────────────────────────────────┘
                      ↓
Step 7: Trade Reporting
  ┌────────────────────────────────────────────┐
  │ Trade details sent to:                      │
  │ • Trading members (brokers)                 │
  │ • NSE Clearing Limited                      │
  │ • Market data feed                          │
  └────────────────────────────────────────────┘
                      ↓
Step 8: Clearing
  ┌────────────────────────────────────────────┐
  │ NSE Clearing Limited:                       │
  │ • Computes net obligations                  │
  │ • Collects margins                          │
  │ • Manages counter-party risk                │
  └────────────────────────────────────────────┘
                      ↓
Step 9: Settlement
  ┌────────────────────────────────────────────┐
  │ Funds and securities transferred:           │
  │ • T+1 settlement (default)                  │
  │ • Delivery vs. Payment (DvP)                │
  │ • Through depositories (NSDL/CDSL)          │
  └────────────────────────────────────────────┘
```

### 7.2 Order States

| State | Description |
|-------|-------------|
| **Pending New** | Order received by the system, awaiting validation |
| **New (Active)** | Order accepted and placed in the order book |
| **Partially Filled** | Order partially executed; remaining quantity still in the book |
| **Filled** | Order fully executed |
| **Cancelled** | Order cancelled by the trader before execution |
| **Rejected** | Order rejected by the system (invalid price, insufficient margin, etc.) |
| **Expired** | Order expired at end of trading session (Day orders) |
| **Triggered** | Stop-loss order trigger price reached; order becomes market/limit order |

---

## 8. Order Types

### 8.1 Standard Order Types on NSE

| Order Type | Abbreviation | Description | Execution |
|------------|-------------|-------------|-----------|
| **Market Order** | MKT | Order to buy/sell at the best available price immediately | Immediate execution at current market price(s) |
| **Limit Order** | L | Order to buy/sell at a specified price or better | Executes only at the limit price or better |
| **Stop-Loss (SL) Limit** | SL | Becomes a limit order when the trigger price is reached | Triggered → becomes limit order at specified price |
| **Stop-Loss Market** | SL-M | Becomes a market order when the trigger price is reached | Triggered → becomes market order |
| **Immediate or Cancel** | IOC | Any unexecuted portion is cancelled immediately | Partial fills possible; remainder cancelled |

### 8.2 Order Characteristics

| Characteristic | Market Order | Limit Order | SL Limit | SL Market | IOC |
|----------------|--------------|-------------|----------|-----------|-----|
| **Price Guarantee** | No | Yes | Partial | No | Yes (if filled) |
| **Execution Guarantee** | Yes | No | No | Yes (if triggered) | Partial |
| **Queue Priority** | Highest (price) | Price-dependent | N/A (triggered) | N/A (triggered) | No queue (IOC) |
| **Slippage Risk** | High | None | None (limit) | High (market) | Low |
| **Partial Fills** | Possible | Possible | Possible | Possible | Possible (remainder cancelled) |

### 8.3 Validity Options

| Validity | Meaning | Availability |
|----------|---------|-------------|
| **Day** | Order valid only for the current trading session | All order types |
| **IOC (Immediate or Cancel)** | Any unexecuted portion cancelled immediately | Market, Limit |

> **Note:** Good-Til-Cancelled (GTC) orders are not available on NSE equity and derivatives segments. All orders are Day orders by default.

### 8.4 Special Order Features

| Feature | Description | Notes |
|---------|-------------|-------|
| **Spread Order** | Simultaneous entry of a buy and sell order in different contract months | Available in F&O segment |
| **Cover Order** | Order with a compulsory stop-loss; available through SEBI-approved brokers | Implemented at broker level |
| **Bracket Order** | Order with target and stop-loss; multiple legs managed as one | Implemented at broker level |
| **After Market Order (AMO)** | Orders placed after market hours for processing next trading day | Available through most brokers |

> **Note:** Cover Orders and Bracket Orders are not native NSE order types. They are implemented by individual brokers within SEBI regulations. Verify availability with your broker.

---

## 9. Price-Time Priority

### 9.1 Definition

**Price-Time Priority** is the fundamental order matching rule used by the NSE trading system. It states that orders are matched based on two criteria:

1. **Price Priority**: Orders with better prices (higher bids for buys, lower offers for sells) get priority.
2. **Time Priority**: Among orders at the same price, the earliest entered order gets priority.

### 9.2 Priority Rules

```
Price-Time Priority Algorithm:

                  ┌──────────────────────┐
                  │  Incoming Order       │
                  └──────────────────────┘
                           ↓
              ┌──────────────────────────┐
              │ Can order be matched      │
              │ at current best price?    │
              └──────────────────────────┘
               Yes                  No
                ↓                    ↓
        ┌─────────────────┐   ┌─────────────────┐
        │ Match with        │   │ Add order to     │
        │ earliest order     │   │ order book at    │
        │ at best price      │   │ its price level  │
        └─────────────────┘   └─────────────────┘
                ↓                    ↓
        ┌─────────────────┐   ┌─────────────────┐
        │ Remove filled     │   │ Assign timestamp │
        │ order(s)          │   │ Place at end of  │
        │ Update book       │   │ price queue      │
        └─────────────────┘   └─────────────────┘
```

### 9.3 Example — Price Priority

```
Order Book Before:

Bids (Buys)              Offers (Sells)
Price    Qty    Time     Price    Qty    Time
─────    ───    ────     ─────    ───    ────
24,505   100    10:02    24,510   200    10:01
24,500   200    09:45    24,515   150    10:03
24,495   150    10:00    24,520   300    09:50

Incoming Sell Market Order: Sell 150 shares

Matching Logic:
  Priority 1: Match at best bid (highest buy price)
  Best bid = 24,505 (100 shares)
  Match 100 shares at 24,505

  Priority 2: Next best bid = 24,500 (200 shares)
  Match remaining 50 shares at 24,500

  Result: 100 shares @ 24,505 + 50 shares @ 24,500
```

### 9.4 Example — Time Priority

```
Order Book Before:

Bids (Buys) at 24,500
───────    ───    ────
            Qty    Time
            100    09:45 (Earliest)
            200    09:50
            150    10:00 (Latest)

Incoming Sell Market Order: Sell 100 shares at market

Matching Logic:
  Priority 1: All orders are at the same price (24,500)
  Priority 2: Time priority — earliest order gets filled first

  Match 100 shares with the 09:45 order (100 shares)
  
  Result: 100 shares @ 24,500
  Remaining orders: 200 @ 09:50, 150 @ 10:00
```

### 9.5 Implications of Price-Time Priority

| Implication | Description |
|-------------|-------------|
| **Competitive pricing** | Traders must offer competitive prices to get priority |
| **Queue position matters** | Being first in the queue at a given price has value |
| **Quote matching** | Large spreads can be narrowed by undercutting existing quotes |
| **Sniping risk** | Fast traders can react to news before slower traders |
| **Latency importance** | For HFT, every microsecond of delay affects queue position |

---

## 10. Order Matching Engine

### 10.1 Function

The order matching engine is the core component of the NEAT trading system. It receives incoming orders, validates them, and matches them against contra-side orders in the limit order book based on the price-time priority algorithm.

### 10.2 Matching Engine Logic

```
Matching Engine Decision Flow:

                    ┌──────────────────┐
                    │ Incoming Order    │
                    └──────────────────┘
                            │
                            ▼
                    ┌──────────────────┐
                    │ Identify order    │
                    │ type              │
                    └──────────────────┘
                   /        |        \
           Market Order  Limit Order  Stop Order
                │           │           │
                ▼           ▼           ▼
        ┌────────────┐ ┌──────────┐ ┌──────────┐
        │ Find best   │ │ Check if │ │ Check if │
        │ contra-side │ │ limit    │ │ trigger  │
        │ price       │ │ price ≥  │ │ price    │
        │             │ │ best     │ │ reached  │
        │             │ │ contra   │ │          │
        └────────────┘ └──────────┘ └──────────┘
               │          │     │       │
               ▼          ▼     ▼       ▼
        ┌─────────────────────────────────────┐
        │ Match at price-time priority         │
        │ Execute full or partial fills        │
        │ Update order book and market data    │
        │ Generate trade confirmation          │
        └─────────────────────────────────────┘
```

### 10.3 Matching Scenarios

| Scenario | Buy Order | Sell Order | Result |
|----------|-----------|------------|--------|
| **Immediate Match** | Market buy | Limit sell at or below market | Full execution at limit price(s) |
| **Limit Buy ≥ Best Ask** | Limit buy at 24,510 | Best ask at 24,500 | Match at 24,500 (best ask) |
| **Limit Buy < Best Ask** | Limit buy at 24,490 | Best ask at 24,510 | No match; order enters the book |
| **Market Order** | Market buy | Multiple limit sells | Fills against best asks until filled |
| **Partial Fill** | Market buy (1,000 qty) | Best ask (300 qty) | Fills 300; remaining 700 continues |

### 10.4 Matching Engine Performance

| Metric | Description |
|--------|-------------|
| **Order Processing Capacity** | Millions of orders per trading session |
| **Latency** | Milliseconds (order entry to trade confirmation) |
| **Peak Throughput** | Thousands of orders per second |
| **Availability** | >99.9% uptime with full disaster recovery |

> **Note:** Performance metrics are subject to continuous upgrades. Verify current specifications from official NSE publications.

---

## 11. Continuous Matching Process

### 11.1 Definition

Continuous matching is the process by which the trading engine matches incoming orders against existing orders in the limit order book throughout the trading session. Unlike call auctions (which batch orders for periodic matching), continuous matching executes trades as soon as matching conditions are met.

### 11.2 Process Flow

```
Continuous Matching Process:

        Time → 9:15 AM to 3:30 PM (Continuous)
        
        ┌────────────────────────────────────────────┐
        │                                            │
        │   Incoming Order ──► Validate ──► Match    │
        │        │                       │           │
        │        │                       ▼           │
        │        │               ┌──────────────┐    │
        │        │               │ Matched?      │    │
        │        │               └──────────────┘    │
        │        │                  │        │        │
        │        │               Yes        No       │
        │        │                  │        │        │
        │        │                  ▼        ▼        │
        │        │           ┌────────┐ ┌────────┐   │
        │        │           │Execute │ │Add to  │   │
        │        │           │ Trade  │ │ Book   │   │
        │        │           └────────┘ └────────┘   │
        │        │                       │           │
        │        │                       ▼           │
        │        │               ┌──────────────┐    │
        │        │               │ Update Market │   │
        │        │               │ Data Feed     │   │
        │        │               └──────────────┘    │
        │                                            │
        └────────────────────────────────────────────┘
        
        The above process repeats for every incoming order.
```

### 11.3 Characteristics of Continuous Matching

| Characteristic | Description |
|----------------|-------------|
| **Immediate execution** | Trades execute as soon as matching conditions are met |
| **Price-time priority** | Maintained continuously throughout the session |
| **Real-time book updates** | Order book is updated after every trade and order entry |
| **Transparent** | All market participants see the same order book data |
| **No batching** | Unlike call auctions, there is no waiting period for execution |

### 11.4 Continuous Matching vs. Call Auction

| Aspect | Continuous Matching | Call Auction |
|--------|---------------------|--------------|
| **Timing** | Throughout trading session | Pre-open, post-close (specific times) |
| **Matching Frequency** | Every order arrival | Single match at end of auction period |
| **Price Discovery** | Sequential | Equilibrium-based (single clearing price) |
| **Order Visibility** | Immediate | Orders hidden during order entry period |
| **Best For** | Liquid securities, normal trading | Illiquid securities, opening/closing prices |

---

## 12. Auction Market

### 12.1 Definition

An auction market (also called a call auction) is a trading mechanism where orders are collected over a specified period and then matched at a single clearing price that maximises the volume traded. Unlike continuous matching, orders are batched and executed simultaneously.

### 12.2 How a Call Auction Works

```
Call Auction Process:

Phase 1: Order Entry Period (e.g., 8 minutes)
  ┌────────────────────────────────────────────┐
  │ Orders enter the system but are NOT         │
  │ displayed in the order book.                │
  │ Traders can enter, modify, or cancel orders. │
  │ No trades occur during this period.          │
  └────────────────────────────────────────────┘
                      ↓
Phase 2: Price Discovery (e.g., 4 minutes)
  ┌────────────────────────────────────────────┐
  │ System calculates the equilibrium price     │
  │ that maximises traded volume.               │
  │ Indicative equilibrium price and volume     │
  │ may be displayed to participants.            │
  └────────────────────────────────────────────┘
                      ↓
Phase 3: Trade Execution
  ┌────────────────────────────────────────────┐
  │ All orders are matched at the equilibrium   │
  │ clearing price.                              │
  │ All executable orders trade at the same      │
  │ price.                                       │
  │ Unmatched orders expire or roll to           │
  │ continuous trading.                          │
  └────────────────────────────────────────────┘
```

### 12.3 Equilibrium Price Determination

The auction system determines the single clearing price that:

1. **Maximises traded volume** — the highest number of shares that can be matched.
2. **Minimises surplus** — the difference between buy and sell quantities at the clearing price.
3. **Uses price-time priority** — if multiple prices yield the same volume, the price closest to the previous close (or a reference price) is selected.

```
Equilibrium Price Example:

Price     Buy Qty   Sell Qty   Matched Qty   Surplus
─────     ───────   ────────   ───────────   ───────
24,520    1,000     500        500           500 (buys)
24,510    1,500     800        800           700 (buys)
24,500    2,000     1,500      1,500*        500 (buys)
24,490    2,500     2,500      2,500*        0 (balanced)
24,480    2,800     3,500      2,800         700 (sells)

Result: Equilibrium price = 24,490 (maximum matched = 2,500, zero surplus)
```

### 12.4 Call Auction Use Cases on NSE

| Use Case | Timing | Purpose |
|----------|--------|---------|
| **Pre-Open Auction** | 9:00 AM – 9:15 AM | Determine opening price for the day |
| **Post-Close Auction** | 3:30 PM – 3:40 PM | Determine closing price |
| **Volatility Auctions** | As needed | When price moves outside operating range |

---

## 13. Pre-Open Market

### 13.1 Purpose

The pre-open session is a call auction conducted before the start of continuous trading. Its purpose is to:

- Determine a fair opening price based on accumulated overnight supply and demand.
- Prevent excessive volatility at the market open.
- Provide price discovery after overnight news and events.

### 13.2 Session Timeline

| Time (IST) | Phase | Activity |
|------------|-------|----------|
| **9:00 AM – 9:08 AM** | Order Entry | Members can enter, modify, or cancel orders |
| **9:08 AM – 9:12 AM** | Order Matching | System determines equilibrium price; indicative price displayed |
| **9:12 AM – 9:15 AM** | Buffer Period | No new orders; pre-open trades executed; orders transition to continuous |
| **9:15 AM** | Market Opens | Continuous trading begins |

### 13.3 Order Entry Rules

| Rule | Description |
|------|-------------|
| **Order Types** | Limit orders only (no market orders) |
| **Price Range** | Orders must be within the pre-open price band (typically ±20% of previous close) |
| **Cancellation** | Orders can be cancelled during the order entry period (9:00–9:08) |
| **Modification** | Orders can be modified during the order entry period |
| **Visibility** | Orders are not visible during the order entry period; only indicative equilibrium price is shown |

### 13.4 Opening Price Determination

```
Pre-Open Opening Price Calculation:

Step 1: Collect all buy and sell orders (9:00-9:08)

Step 2: Build demand and supply schedules
  For each price level:
    • Cumulative buy quantity = sum of all buy orders at or above that price
    • Cumulative sell quantity = sum of all sell orders at or below that price

Step 3: Find the equilibrium price
  • Price that maximises traded quantity
  • If multiple prices, choose price closest to previous close
  • If still multiple, choose the higher price

Step 4: Execute all matched orders at the equilibrium price

Step 5: Unmatched orders roll to continuous trading (9:15 AM)
```

---

## 14. Post-Close Market

### 14.1 Purpose

The post-close session is a call auction conducted at the end of the trading day to determine the official closing price of securities.

### 14.2 Session Timeline

| Time (IST) | Phase | Activity |
|------------|-------|----------|
| **3:30 PM – 3:40 PM** | Post-Close Auction | Closing price determination |
| **After 3:40 PM** | End of Day | Final closing price published |

### 14.3 Closing Price Determination

The official closing price for each security is determined as:

```
For highly liquid securities:
  Closing Price = Time-weighted average of traded prices
                  during the last 30 minutes (3:00 PM – 3:30 PM)

For less liquid securities:
  Closing Price = Determined through the post-close call auction
```

### 14.4 Post-Close Auction Rules

| Rule | Description |
|------|-------------|
| **Eligibility** | Securities that do not have sufficient trades in the last 30 minutes |
| **Order Types** | Limit orders only |
| **Duration** | ~10 minutes (3:30 PM – 3:40 PM) |
| **Price Range** | Orders within a specified band around the last traded price |

---

## 15. Block Deal Window

### 15.1 Definition

A **Block Deal** is a large single trade of a minimum specified quantity executed through a separate window on the exchange. Block deals are typically used by institutional investors to execute large transactions with minimal market impact.

### 15.2 Block Deal Specifications

| Parameter | Specification |
|-----------|---------------|
| **Minimum Quantity** | 500,000 shares OR minimum value as specified by SEBI |
| **Trading Window** | Pre-defined window during market hours (typically 9:15 AM – 9:30 AM) |
| **Price Range** | Within ±1% of the previous day's closing price (or as specified) |
| **Execution** | Negotiated trade; reported to the exchange |
| **Reporting** | Immediately reported to the exchange and disseminated to the market |

> **Note:** Block deal specifications are subject to change via SEBI circulars. Verify current parameters from official sources.

### 15.3 Block Deal Workflow

```
Block Deal Process:

Step 1: Buyer and Seller agree on price and quantity
           ↓
Step 2: Order entered into the block deal window
           ↓
Step 3: Exchange validates the trade
           ↓
Step 4: Trade executed at the agreed price
           ↓
Step 5: Trade reported and disseminated
           ↓
Step 6: Cleared and settled through normal clearing process
```

---

## 16. Bulk Deal Window

### 16.1 Definition

A **Bulk Deal** is a transaction where the total quantity of shares bought or sold by a participant in a single trading session exceeds a specified threshold (typically 0.5% of the company's equity). Bulk deals are executed through the normal trading mechanism but are separately reported.

### 16.2 Bulk Deal Reporting

| Parameter | Specification |
|-----------|---------------|
| **Threshold** | > 0.5% of the company's paid-up equity capital |
| **Execution** | Through normal trading (not a separate window) |
| **Reporting** | Exchange publishes bulk deal details after market hours |
| **Disclosure** | Includes name of entity, buy/sell quantity, price |

### 16.3 Bulk Deal vs. Block Deal

| Aspect | Bulk Deal | Block Deal |
|--------|-----------|------------|
| **Execution** | Normal trading | Separate window |
| **Minimum Size** | > 0.5% of equity | Specific minimum quantity/value |
| **Price Range** | Market price | Within ±1% of previous close |
| **Reporting** | End of day | Immediate |
| **Participants** | Any | Institutional typically |

---

## 17. Circuit Breakers

### 17.1 Definition

Circuit breakers are regulatory mechanisms that temporarily halt trading in a security or the entire market when prices move beyond predefined thresholds. They are designed to:

- Prevent excessive volatility and panic selling/buying.
- Allow time for information dissemination and冷静 reflection.
- Maintain orderly markets during extreme conditions.

### 17.2 Market-Wide Circuit Breakers

NSE implements market-wide circuit breakers based on the movement of the Nifty 50 index:

```
Market-Wide Circuit Breaker Levels:

Index Movement   Halt Duration         Trigger
─────────────    ─────────────         ───────
10% (before 1 PM)   45 minutes         Movement from previous close
10% (1 PM – 2:30 PM)   15 minutes      Movement from previous close
10% (after 2:30 PM)   No halt          Continue trading
15% (any time)   45 minutes            Movement from previous close
20% (any time)   Remainder of day      Movement from previous close

If the 10% threshold is triggered at any time, trading halts.
If the 15% threshold is triggered, trading halts for 45 minutes.
If the 20% threshold is triggered, trading halts for the remainder of the day.
```

> **Note:** Circuit breaker levels and durations are subject to change via SEBI circulars. Verify current parameters from official sources.

### 17.3 Security-Specific Price Bands

Individual securities have daily price bands that limit how much the price can move in a single trading session:

| Band Type | Range | Applicable To |
|-----------|-------|---------------|
| **No Band (No Circuit)** | No limit | Index derivatives, select highly liquid stocks |
| **20% Band** | ±20% | Most equities in F&O segment |
| **10% Band** | ±10% | Less liquid equities |
| **5% Band** | ±5% | Illiquid securities |
| **2% Band** | ±2% | Very illiquid securities |

### 17.4 Circuit Breaker Process

```
Circuit Breaker Trigger Process:

    Normal Trading
         │
         ▼
┌─────────────────────┐
│ Price reaches circuit │
│ limit threshold       │
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│ Trading halted       │
│ Cooling-off period   │
│ begins               │
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│ Call Auction         │
│ (pre-open style)     │
│ to determine         │
│ reopening price      │
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│ Trading resumes      │
│ with new price       │
│ band (may be         │
│ expanded)            │
└─────────────────────┘
```

---

## 18. Price Bands

### 18.1 Definition

Price bands are pre-defined upper and lower limits within which a security can trade during a single trading session. They are designed to prevent excessive short-term volatility and potential manipulation.

### 18.2 Types of Price Bands on NSE

| Band Type | Range | Purpose |
|-----------|-------|---------|
| **Operating Range (Derivatives)** | Dynamic range based on underlying | Prevents orders at unrealistic prices |
| **Daily Price Band (Equities)** | Fixed % of previous close | Limits daily price movement |
| **Pre-Open Band** | Typically ±20% of previous close | Prevents unrealistic opening prices |
| **Index Circuit Band** | 10/15/20% of previous close | Market-wide halt trigger |

### 18.3 Price Band Mechanics

```
Price Band Example:

Previous Close: ₹100
Daily Price Band: ±20%

Upper Band: ₹120 (100 × 1.20)
Lower Band: ₹80  (100 × 0.80)

Orders placed above ₹120 or below ₹80 are rejected.
Trades continue normally within this range.

If the price hits ₹120 or ₹80:
  - For securities with circuit breakers: Trading halts
  - For securities without circuit breakers: Trading continues
    at ₹120/₹80 but no new orders outside the band
```

### 18.4 Special Cases

| Case | Description |
|------|-------------|
| **F&O Stocks** | Typically have wider bands (20%) or no bands |
| **Index Derivatives** | No fixed bands; operating range based on model |
| **IPOs** | Special price bands on listing day |
| **Rights Issues** | Adjusted bands during corporate actions |

> **Note:** Price bands are subject to change via SEBI and NSE circulars. Verify current bands from official sources.

---

## 19. Tick Size

### 19.1 Definition

**Tick Size** (also called minimum price variation) is the smallest possible price increment by which the price of a security can change. It determines the granularity of the order book.

### 19.2 NSE Tick Size Rules

| Segment | Instrument | Tick Size |
|---------|------------|-----------|
| **Equity (Cash)** | All stocks | ₹0.05 |
| **Index Derivatives** | Nifty 50 Options/Futures | 0.05 index points |
| **Index Derivatives** | Bank Nifty Options/Futures | 0.05 index points |
| **Stock Derivatives** | Individual stocks | ₹0.05 |

> **Note:** Tick sizes are subject to change via NSE circulars. Verify current tick sizes from official sources.

### 19.3 Impact of Tick Size

| Impact | Description |
|--------|-------------|
| **Bid-Ask Spread** | Minimum spread is at least one tick (0.05) |
| **Market Depth** | Smaller ticks allow more price levels, deeper order book |
| **Queue Priority** | Smaller ticks create more price levels, affecting queue position strategy |
| **Transaction Costs** | Tighter tick sizes can reduce transaction costs for liquid securities |

### 19.4 Tick Size and Liquidity

| Liquidity | Tick Size Impact |
|-----------|-----------------|
| **High Liquidity** | Tick size of 0.05 allows tight spreads (often 0.05–0.10) |
| **Low Liquidity** | Effective spread is wider than tick size due to limited competition |

---

## 20. Bid-Ask Spread

### 20.1 Definition

The **Bid-Ask Spread** is the difference between the highest price a buyer is willing to pay (best bid) and the lowest price a seller is willing to accept (best ask). It represents the cost of executing a round-trip trade (buy and sell).

```
Bid-Ask Spread = Best Ask − Best Bid

Example:
  Best Bid: 24,500.00
  Best Ask: 24,500.05
  Spread: 0.05 points

  In percentage terms:
  Spread % = (24,500.05 − 24,500.00) / 24,500.00 × 100
           = 0.0002%
```

### 20.2 Determinants of Spread

| Determinant | Relationship | Explanation |
|-------------|--------------|-------------|
| **Liquidity** | Higher liquidity → tighter spreads | More competition narrows the spread |
| **Volatility** | Higher volatility → wider spreads | Uncertainty increases spread |
| **Tick Size** | Minimum spread ≥ 1 tick | Tick size is a floor for the spread |
| **Trading Volume** | Higher volume → tighter spreads | Active trading narrows spreads |
| **Information Asymmetry** | Higher asymmetry → wider spreads | Adverse selection risk increases spread |
| **Time of Day** | Wider at open/close, tighter midday | Liquidity varies through the day |
| **News/Events** | Wider before events, narrows after | Uncertainty before known events |

### 20.3 Spread Components

The bid-ask spread consists of three main components:

```
Spread = Order Processing Cost + Inventory Cost + Adverse Selection Cost

1. Order Processing Cost: Cost of processing the trade (exchange fees, clearing fees)
2. Inventory Cost: Cost of holding inventory (risk of adverse price movement)
3. Adverse Selection Cost: Cost of trading against informed traders
```

### 20.4 Typical Spreads on NSE

| Instrument | Typical Spread | Comment |
|------------|---------------|---------|
| **Nifty 50 Futures** | 0.05–0.10 points | Very tight; highly liquid |
| **Nifty 50 Options (ATM)** | 0.05–0.50 points | Depends on IV and liquidity |
| **Bank Nifty Futures** | 0.05–0.15 points | Very tight |
| **Bank Nifty Options (ATM)** | 0.05–0.50 points | Depends on IV and liquidity |
| **Liquid Stocks (F&O)** | 0.05–0.25 | Tight for large-cap stocks |
| **Illiquid Stocks** | Variable | Can be very wide |

---

## 21. Market Depth

### 21.1 Definition

**Market Depth** refers to the quantity of buy and sell orders available at each price level in the order book. It shows the capacity of the market to absorb large orders without significant price impact.

### 21.2 Depth Display

```
Market Depth Example (Level 2 Data):

Buy Side (Bids)                     Sell Side (Offers)
─────────────                       ────────────────
Price      Qty    Cumulative        Price      Qty    Cumulative
─────      ───    ──────────        ─────      ───    ──────────
24,499.95   500      500            24,500.05   800      800
24,499.90   300      800            24,500.10   600    1,400
24,499.85   200    1,000            24,500.15   400    1,800
24,499.80   150    1,150            24,500.20   300    2,100
24,499.75   100    1,250            24,500.25   200    2,300

Current Price (Last Trade): 24,500.00
Bid-Ask Spread: 0.10 points
```

### 21.3 Interpreting Market Depth

| Depth Characteristic | Interpretation |
|----------------------|----------------|
| **Deep on both sides** | High liquidity; large orders can be executed with minimal impact |
| **Shallow on one side** | Imbalance; price may move in that direction |
| **Large block at a price level** | Support (buy block) or resistance (sell block) |
| **Walls of liquidity** | Very large orders at specific levels (often psychological) |
| **Gaps in depth** | No orders at certain price levels; price may jump |

### 21.4 Market Depth and Order Size

```
Impact of Order Size on Average Execution Price:

Buy Order Size   Best Ask Price   Quantity   Execution Price
──────────────   ──────────────   ────────   ───────────────
100              24,500.05        100        24,500.05
500              24,500.05        500        24,500.05
1,000            24,500.05        800        24,500.05
                 24,500.10        200        24,500.10
                 Average price for 1,000: 24,500.06

Average execution price worsens as order size increases
due to walking up the order book.
```

---

## 22. Liquidity

### 22.1 Definition

**Liquidity** is the ability to buy or sell a security quickly, in large quantity, at a low cost, and with minimal price impact. A liquid market has:

- Tight bid-ask spreads.
- Deep market depth.
- High trading volume.
- Low price impact for large orders.

### 22.2 Dimensions of Liquidity

| Dimension | Description | Measure |
|-----------|-------------|---------|
| **Tightness** | Cost of executing a round-trip trade | Bid-ask spread |
| **Depth** | Volume available at each price level | Order book depth |
| **Resilience** | Speed at which prices revert after a large trade | Recovery time |
| **Immediacy** | Speed of execution | Order execution time |
| **Breadth** | Number of market participants | Trading volume, unique participants |

### 22.3 Liquidity on NSE by Instrument

| Instrument | Liquidity Level | Typical Daily Volume (Contracts) |
|------------|----------------|----------------------------------|
| **Nifty 50 Futures** | Very High | Millions |
| **Nifty 50 Options** | Very High | Tens of millions |
| **Bank Nifty Futures** | Very High | Millions |
| **Bank Nifty Options** | High | Tens of millions |
| **Stock Futures (Liquid)** | High | Hundreds of thousands |
| **Stock Options (Liquid)** | Moderate to High | Hundreds of thousands |
| **Less Liquid Stocks** | Low | Thousands |

> **Note:** Volume figures change over time. Verify current liquidity from official NSE data.

### 22.4 Liquidity and Trading Strategy

| Liquidity Level | Suitable Strategies | Risks |
|-----------------|---------------------|-------|
| **Very High** | Any strategy; large positions | Low |
| **High** | Most strategies; moderate positions | Moderate slippage for large orders |
| **Moderate** | Careful position sizing; limit orders | Wider spreads, higher impact |
| **Low** | Small positions; patient execution | Significant impact, wide spreads |

---

## 23. Order Book Structure

### 23.1 Definition

The **Limit Order Book (LOB)** is the central electronic list of all outstanding buy and sell orders for a security. It is the core data structure that drives price discovery and trade execution.

### 23.2 Order Book Structure

```
Limit Order Book Structure:

Level   Buy Side (Bids)              Sell Side (Offers)
─────   ───────────────              ─────────────────
        Price     Qty     Time       Price     Qty     Time
L1      24,500.00  1,000   09:45     24,500.05  800    09:46
L2      24,499.95    500   09:47     24,500.10  600    09:48
L3      24,499.90    300   09:44     24,500.15  400    09:49
L4      24,499.85    200   09:50     24,500.20  300    09:45
L5      24,499.80    150   09:51     24,500.25  200    09:52

Each level includes:
  • Price: The limit price of orders at this level
  • Qty: Total quantity of all orders at this price
  • Time: Time of the earliest order at this price

Best Bid (L1 Buy): 24,500.00 (highest buy price)
Best Ask (L1 Sell): 24,500.05 (lowest sell price)
Mid Price: (24,500.00 + 24,500.05) / 2 = 24,500.025
Spread: 0.05 points
```

### 23.3 Order Book Data Levels

| Level | Data Available | Typical Users |
|-------|---------------|---------------|
| **Level 1 (L1)** | Best bid and best ask (price and quantity) | Retail traders, basic feeds |
| **Level 2 (L2)** | Top 5 bid and ask levels | Active traders, institutional |
| **Level 3 (L3)** | Full order book (all price levels) | Algorithmic traders, HFTs |
| **Full Tick** | Every order and trade (anonymised) | Quantitative researchers, surveillance |

### 23.4 Order Book Dynamics

| Event | Impact on Order Book |
|-------|---------------------|
| **New Limit Order** | Added to appropriate price level; increases depth |
| **New Market Order** | Consumes liquidity from best price level(s) |
| **Cancellation** | Removed from the book; decreases depth |
| **Modification** | Order removed and re-added (loses time priority) |
| **Trade Execution** | Quantity reduced at the traded price level |
| **Expiry** | Day orders removed at end of session |

---

## 24. Order Queue

### 24.1 Definition

The **Order Queue** is the sequence of orders at a specific price level in the order book. Orders are arranged in the queue based on their arrival time (time priority).

### 24.2 Queue Structure

```
Order Queue at Price 24,500.00 (Bids):

Position   Order ID   Quantity   Entry Time   Status
────────   ────────   ────────   ──────────   ──────
1          001        500        09:45:00     First to fill
2          002        200        09:46:30     Second to fill
3          003        300        09:48:15     Third to fill

Total at this price: 1,000 shares

New limit buy at 24,500.00 enters at position 4
(to fill after positions 1-3)
```

### 24.3 Queue Dynamics

```
Queue Behaviour:

Scenario 1: Market sell order of 400 shares arrives
  → Fills position 1 (500 shares) partially
  → Position 1 remaining: 100 shares
  → Queue position 1 still holds (partially filled)

Scenario 2: Market sell order of 800 shares arrives
  → Fills position 1 (500 shares) completely
  → Fills position 2 (200 shares) completely
  → Fills position 3 (300 shares) partially (100 shares)
  → Position 3 remaining: 200 shares at front of queue

Scenario 3: Cancel order for position 2
  → Position 2 (200 shares) removed from queue
  → Position 3 moves up to position 2
```

### 24.4 Queue Position Value

| Queue Position | Value | Description |
|----------------|-------|-------------|
| **Front (Position 1)** | Highest | Will be filled first when orders arrive |
| **Middle** | Moderate | Will be filled after higher positions |
| **Back** | Lowest | Least likely to be filled; may not fill in fast markets |

In liquid markets, queue position is valuable — being at the front means higher probability of execution. This creates competition to place orders early.

---

## 25. Queue Position

### 25.1 Significance

Queue position determines the order in which orders at the same price level are executed. Being earlier in the queue provides:

- Higher probability of execution.
- Better fill ratio.
- Priority over later orders during volatile periods.

### 25.2 Factors Affecting Queue Position

| Factor | Impact |
|--------|--------|
| **Arrival Time** | Earlier orders are ahead in the queue |
| **Order Size** | Larger orders take longer to fill but stay in queue longer |
| **Cancellations** | Orders ahead may cancel, improving position |
| **Partial Fills** | Partially filled orders remain at their queue position |
| **Modifications** | Modifying an order loses time priority (re-entered at end of queue) |

### 25.3 Queue Position Trading Strategies

| Strategy | Description |
|----------|-------------|
| **Early Entry** | Place limit orders early (pre-open or market open) to secure queue position |
| **Quote Matching** | Match the best bid/ask to get in queue without improving price |
| **Price Improvement** | Improve price by 1 tick to jump ahead of the entire queue |
| **Queue Jumping** | Cancel and re-enter at a better price to get priority |
| **Iceberg Orders** | Hide true size to avoid revealing large positions |

### 25.4 Queue Position and High-Frequency Trading

In modern electronic markets, queue position is a critical resource that HFT firms compete for:

- **Latency arbitrage**: Firms with faster connections can place orders ahead of slower participants.
- **Queue priority value**: Being first in the queue at the best price has tangible monetary value.
- **Order anticipation**: Some algorithms attempt to detect large orders in the queue and trade ahead of them.

---

## 26. Partial Fills

### 26.1 Definition

A **Partial Fill** occurs when an order is only partially executed because there is insufficient quantity on the contra-side at the desired price level. The unfilled portion remains in the order book (for non-IOC orders) and continues to await execution.

### 26.2 Partial Fill Example

```
Example: Buy Market Order for 1,000 shares

Order Book:
  Best Ask: 24,500.05 — 300 shares
  Next Ask: 24,500.10 — 400 shares
  Next Ask: 24,500.15 — 300 shares

Execution:
  Fill 1: 300 shares @ 24,500.05
  Fill 2: 400 shares @ 24,500.10
  Fill 3: 300 shares @ 24,500.15

Result: Fully filled (3 partial fills)
Average price: (300×24,500.05 + 400×24,500.10 + 300×24,500.15) / 1,000
             = 24,500.10
```

### 26.3 Partial Fill Scenarios

| Order Type | Partial Fill Behaviour |
|------------|----------------------|
| **Market Order** | Fills at multiple price levels until fully executed or order book exhausted |
| **Limit Order** | Fills at the limit price until quantity exhausted or contra-side depleted |
| **IOC Order** | Fills immediately; any unfilled portion is cancelled |
| **Stop-Loss (Triggered)** | Becomes market or limit order; partial fills possible |

### 26.4 Impact of Partial Fills

| Impact | Description |
|--------|-------------|
| **Price Deterioration** | Large market orders walk up/down the book, getting worse prices |
| **Average Price** | Execution price is the weighted average of all partial fills |
| **Fill Risk** | Unfilled portion may not execute if market moves away |
| **Tracking Error** | For algorithmic trading, partial fills cause tracking error vs. target |

---

## 27. Trade Execution

### 27.1 Execution Process

When a matching condition is met, the following sequence occurs:

```
Trade Execution Sequence:

1. Match Detection
   ┌─────────────────────────────────────────┐
   │ Matching engine identifies that an       │
   │ incoming order can be matched with an    │
   │ existing order in the book               │
   └─────────────────────────────────────────┘
                     ↓
2. Trade Price Determination
   ┌─────────────────────────────────────────┐
   │ For market orders: Best available price  │
   │ For limit orders: Limit price or better  │
   │ Trade occurs at the resting order's price│
   └─────────────────────────────────────────┘
                     ↓
3. Trade Execution
   ┌─────────────────────────────────────────┐
   │ Both orders are executed                 │
   │ Quantities are reduced                   │
   │ Trade record is created                  │
   └─────────────────────────────────────────┘
                     ↓
4. Order Book Update
   ┌─────────────────────────────────────────┐
   │ Partially filled orders stay in book     │
   │ Fully filled orders are removed          │
   │ Order book levels are updated            │
   └─────────────────────────────────────────┘
                     ↓
5. Market Data Dissemination
   ┌─────────────────────────────────────────┐
   │ Trade details sent to market data feed   │
   │ Updated bid/ask published                │
   │ Last traded price updated                │
   └─────────────────────────────────────────┘
```

### 27.2 Trade Price Determination Rules

| Matching Scenario | Trade Price |
|-------------------|-------------|
| **Buy Market vs. Sell Limit** | Limit order price (resting order) |
| **Sell Market vs. Buy Limit** | Limit order price (resting order) |
| **Buy Limit vs. Sell Limit** | Price of the earlier order (resting order) |
| **Buy Market vs. Sell Market** | Last traded price or indicative price |

### 27.3 Trade Attributes

| Attribute | Description |
|-----------|-------------|
| **Trade ID** | Unique identifier for the trade |
| **Timestamp** | Time of execution (millisecond precision) |
| **Security** | Traded instrument |
| **Quantity** | Number of shares/contracts traded |
| **Price** | Execution price |
| **Buyer** | Buying trading member (anonymised) |
| **Seller** | Selling trading member (anonymised) |
| **Trade Type** | Normal, block, negotiated, etc. |

---

## 28. Trade Confirmation

### 28.1 Definition

A **Trade Confirmation** is the official record of an executed trade sent by the exchange to the trading members (brokers) involved. It serves as the binding record of the transaction.

### 28.2 Confirmation Flow

```
Trade Confirmation Flow:

    Exchange (NSE)
         │
         ├─────► Trading Member A (Buyer's Broker)
         │         │
         │         └─────► Client A (Buyer)
         │
         ├─────► Trading Member B (Seller's Broker)
         │         │
         │         └─────► Client B (Seller)
         │
         └─────► NSE Clearing Limited (CCP)
                     │
                     ├─────► Clearing Member A
                     └─────► Clearing Member B
```

### 28.3 Confirmation Content

| Field | Description |
|-------|-------------|
| **Trade Reference Number** | Unique trade identifier |
| **Trade Date** | Date of execution |
| **Settlement Date** | Date of settlement (T+1 for equities) |
| **Security** | Traded instrument |
| **Buy/Sell Indicator** | Buy or sell |
| **Quantity** | Number of shares/contracts |
| **Price** | Execution price |
| **Total Consideration** | Quantity × Price |
| **Brokerage** | Broker's commission |
| **Net Amount** | Total payable/receivable |
| **Clearing Member** | Clearing member responsible for settlement |

---

## 29. Trade Reporting

### 29.1 Definition

**Trade Reporting** is the process by which executed trades are reported to the exchange, clearing corporation, and market data feeds. NSE operates a real-time trade reporting system.

### 29.2 Reports Generated

| Report | Content | Frequency |
|--------|---------|-----------|
| **Real-Time Trade Feed** | Every trade as it occurs | Continuous |
| **Daily Trade Report (Bhavcopy)** | All trades for the day | End of day |
| **F&O Bhavcopy** | All derivative trades | End of day |
| **Block Deal Report** | Block deal transactions | As executed |
| **Bulk Deal Report** | Bulk deal disclosures | End of day |
| **Short Sale Report** | Short sale transactions | End of day |

### 29.3 Bhavcopy Structure (Equity)

```
Daily Bhavcopy Fields:

Field           Description
─────           ───────────
SYMBOL          Security symbol
SERIES          Equity series (EQ, BE, etc.)
OPEN            Opening price
HIGH            Highest price of the day
LOW             Lowest price of the day
CLOSE           Closing price
LAST            Last traded price
PREVCLOSE       Previous day's closing price
TOTTRDQTY       Total traded quantity
TOTTRDVOL       Total traded value (₹)
TIMESTAMP       Trade date
```

### 29.4 Trade Reporting Transparency

| Aspect | NSE Practice |
|--------|-------------|
| **Pre-Trade Transparency** | Limit order book visible (Level 1, 2, 3 depending on data feed) |
| **Post-Trade Transparency** | All trades reported in real-time |
| **Anonymity** | Counterparty identities not revealed during trading |
| **Time Lag** | Trade reports disseminated within milliseconds |

---

## 30. Clearing Workflow (Overview)

### 30.1 Definition

**Clearing** is the process by which trade obligations are calculated and managed between the trade execution and final settlement. NSE Clearing Limited acts as the central counter-party (CCP) for all trades executed on NSE.

### 30.2 Clearing Process Flow

```
Clearing Workflow:

              Trade Execution
                    │
                    ▼
     ┌────────────────────────────┐
     │ Trade Submitted to NSE      │
     │ Clearing Limited            │
     └────────────────────────────┘
                    │
                    ▼
     ┌────────────────────────────┐
     │ Trade Novation              │
     │ CCP becomes buyer to every  │
     │ seller and seller to every  │
     │ buyer                       │
     └────────────────────────────┘
                    │
                    ▼
     ┌────────────────────────────┐
     │ Position Determination      │
     │ Net obligations calculated  │
     │ for each clearing member    │
     └────────────────────────────┘
                    │
                    ▼
     ┌────────────────────────────┐
     │ Margin Collection           │
     │ • SPAN Margin               │
     │ • Extreme Loss Margin       │
     │ • Net Option Premium        │
     │ • Additional Margins        │
     └────────────────────────────┘
                    │
                    ▼
     ┌────────────────────────────┐
     │ Settlement Obligations      │
     │ Final net pay-in/pay-out    │
     │ for funds and securities    │
     └────────────────────────────┘
```

### 30.3 Role of CCP (NSE Clearing Limited)

| Function | Description |
|----------|-------------|
| **Trade Novation** | CCP interposes itself between buyer and seller |
| **Risk Management** | Monitors positions and collects margins in real-time |
| **Netting** | Computes net obligations for each clearing member |
| **Guarantee** | Guarantees settlement of all trades |
| **Default Management** | Manages member defaults according to rules |

---

## 31. Settlement Workflow (Overview)

### 31.1 Definition

**Settlement** is the process by which the ownership of securities and the payment of funds are transferred between buyers and sellers. NSE operates a T+1 settlement cycle for equities.

### 31.2 Settlement Cycle

| Segment | Settlement Cycle | Type |
|---------|-----------------|------|
| **Equity (Default)** | T+1 | Rolling settlement |
| **Equity (Select)** | T+0 | Rolling settlement (optional) |
| **Index Derivatives** | T+1 | Cash settlement |
| **Stock Derivatives** | T+1 | Physical delivery |
| **Currency Derivatives** | T+1 | Cash settlement |

> **Note:** Settlement cycles are subject to change via SEBI circulars. Verify current cycles from official sources.

### 31.3 Settlement Process Flow

```
Settlement Process:

T Day: Trade Execution
  ┌────────────────────────────────────┐
  │ Trades executed on the exchange     │
  │ Trade data sent to clearing corp    │
  └────────────────────────────────────┘
              ↓
T Day (EOD): Clearing
  ┌────────────────────────────────────┐
  │ Net obligations computed            │
  │ Margins collected                   │
  │ Final settlement files generated    │
  └────────────────────────────────────┘
              ↓
T+1 Day: Settlement
  ┌────────────────────────────────────┐
  │ Securities pay-in (sellers deliver) │
  │ Funds pay-in (buyers pay)          │
  │ Securities pay-out (buyers receive) │
  │ Funds pay-out (sellers receive)    │
  │                                    │
  │ Delivery vs. Payment (DvP) ensures  │
  │ simultaneous transfer               │
  └────────────────────────────────────┘
              ↓
T+1 Day (EOD): Settlement Confirmation
  ┌────────────────────────────────────┐
  │ Settlement confirmed                │
  │ Discrepancies resolved              │
  │ Reports generated                   │
  └────────────────────────────────────┘
```

### 31.4 Settlement Mechanism

| Mechanism | Description |
|-----------|-------------|
| **Delivery vs. Payment (DvP)** | Securities and funds are exchanged simultaneously |
| **Netting** | Only net obligations are settled (not gross) |
| **Depository Transfer** | Securities moved through NSDL/CDSL |
| **Funds Transfer** | Funds moved through clearing bank accounts |

---

## 32. Market Impact

### 32.1 Definition

**Market Impact** (also called price impact) is the change in the market price of a security caused by a trade. It represents the cost of demanding liquidity from the market.

### 32.2 Components of Market Impact

```
Market Impact = Temporary Impact + Permanent Impact

Temporary Impact:
  • Price concession paid to attract liquidity
  • Reverses after the trade is completed
  • Related to bid-ask spread and order book depth

Permanent Impact:
  • Information conveyed by the trade
  • Does not reverse after the trade
  • Related to the information content of the order
```

### 32.3 Market Impact Models

| Model | Description | Formula (Simplified) |
|-------|-------------|---------------------|
| **Linear Impact** | Impact proportional to order size | Impact = α × (Order Size / Volume) |
| **Square Root** | Impact proportional to square root of order size | Impact = α × √(Order Size / Volume) |
| **Almgren-Chriss** | Decomposes impact into temporary and permanent | Multi-variable model |
| **Kyle's Lambda** | Price impact per unit of order flow | λ = ΔPrice / Order Flow |

### 32.4 Factors Affecting Market Impact

| Factor | Relationship |
|--------|-------------|
| **Order Size** | Larger orders → higher impact |
| **Liquidity** | Higher liquidity → lower impact |
| **Volatility** | Higher volatility → higher impact |
| **Time Horizon** | Longer execution → lower impact |
| **Market Conditions** | Stressed markets → higher impact |
| **Order Type** | Market orders → higher impact; Limit orders → lower impact |
| **Visibility** | Hidden orders → lower impact |

### 32.5 Market Impact Example

```
Example: Buying 10,000 shares of a stock

Current Market Depth:
  Level   Ask Price   Quantity
  ─────   ─────────   ────────
  1       100.00      1,000
  2       100.05      2,000
  3       100.10      3,000
  4       100.15      4,000
  5       100.20      5,000

Using Market Order:
  Fill 1: 1,000 @ 100.00
  Fill 2: 2,000 @ 100.05
  Fill 3: 3,000 @ 100.10
  Fill 4: 4,000 @ 100.15
  
  Average Price: 100.11
  Market Impact: 0.11 points (or 0.11%)

Using Limit Order @ 100.00:
  May not fill fully; risk of partial execution
  Lower impact but higher execution uncertainty
```

---

## 33. Slippage

### 33.1 Definition

**Slippage** is the difference between the expected price of a trade and the actual price at which the trade is executed. It is a form of implicit transaction cost.

```
Slippage = Actual Execution Price − Expected Price

For a buy order:
  Positive slippage = bought at a worse (higher) price than expected
  Negative slippage = bought at a better (lower) price than expected

For a sell order:
  Positive slippage = sold at a worse (lower) price than expected
  Negative slippage = sold at a better (higher) price than expected
```

### 33.2 Sources of Slippage

| Source | Description |
|--------|-------------|
| **Market Impact** | Large order moves the market |
| **Bid-Ask Spread** | Market orders cross the spread |
| **Latency** | Price changes between order decision and execution |
| **Thin Markets** | Insufficient liquidity to fill at desired price |
| **Volatility** | Rapid price movements during execution |
| **Order Type** | Market orders face more slippage than limit orders |

### 33.3 Slippage Example

```
Example: Buy 1,000 shares using market order

At decision time (Time T):
  Best Ask: 100.00 (1,000 shares)

Expected price: 100.00

Actual execution (Time T + 2 seconds):
  Best Ask: 100.05 (500 shares)
  Next Ask: 100.10 (800 shares)

  Fill 1: 500 @ 100.05
  Fill 2: 500 @ 100.10

  Average price: 100.075
  Slippage: 100.075 − 100.00 = 0.075 points (0.075%)
```

### 33.4 Reducing Slippage

| Technique | Description |
|-----------|-------------|
| **Use Limit Orders** | Specify maximum price you are willing to pay |
| **Time Execution** | Trade during liquid periods (avoid open/close) |
| **Break Up Orders** | Divide large orders into smaller pieces |
| **Use Algorithms** | VWAP, TWAP, Implementation Shortfall |
| **Avoid News Events** | Avoid trading during high-uncertainty periods |

---

## 34. Transaction Costs

### 34.1 Definition

**Transaction Costs** are all costs incurred when buying or selling a security. They consist of both explicit costs (direct fees) and implicit costs (indirect costs from the trading process).

### 34.2 Components of Transaction Costs

```
Total Transaction Cost = Explicit Costs + Implicit Costs

Explicit Costs:
  • Brokerage / Commission
  • Securities Transaction Tax (STT)
  • Exchange Transaction Charges
  • Clearing Charges
  • SEBI Turnover Fees
  • GST on Brokerage
  • Stamp Duty
  • Depository Charges

Implicit Costs:
  • Bid-Ask Spread
  • Market Impact
  • Slippage
  • Opportunity Cost (unfilled orders)
  • Delay Cost (price movement during execution)
  • Timing Cost (adverse price movement)
```

### 34.3 Cost Breakdown Example (Equity)

```
Transaction Cost Example — Buy ₹1,00,000 worth of Equity:

Explicit Costs:
  Brokerage (0.01%)                      ₹10.00
  STT (0.1% on buy)                     ₹100.00
  Exchange Transaction Charges (0.003%)   ₹3.00
  Clearing Charges (0.001%)               ₹1.00
  SEBI Turnover Fees (0.0002%)            ₹0.20
  GST (18% on brokerage)                  ₹1.80
  Stamp Duty (0.015%)                    ₹15.00
  ─────────────────────────────────────────────
  Total Explicit:                        ₹131.00 (0.131%)

Implicit Costs (Estimated):
  Bid-Ask Spread (0.05%)                 ₹50.00
  Market Impact (0.02%)                  ₹20.00
  Slippage (0.01%)                       ₹10.00
  ─────────────────────────────────────────────
  Total Implicit:                        ₹80.00 (0.08%)

Total Transaction Cost:                  ₹211.00 (0.211%)
```

> **Note:** Cost components and rates are subject to change via SEBI, government, and NSE circulars. Verify current rates from official sources.

### 34.4 Transaction Cost by Instrument

| Instrument | Typical Round-Trip Cost | Comments |
|------------|------------------------|----------|
| **Equity (Cash)** | 0.2–0.5% | Includes STT, brokerage, spread |
| **Index Futures** | 0.02–0.05% | Lower cost; no STT on buy |
| **Index Options** | 0.05–0.15% | Premium-based; STT on premium |
| **Stock Futures** | 0.03–0.08% | Similar to index futures |
| **Stock Options** | 0.10–0.30% | Higher than index options |

---

## 35. High Frequency Trading

### 35.1 Definition

**High Frequency Trading (HFT)** is a form of algorithmic trading characterised by extremely high speed, high turnover, and low latency. HFT firms use sophisticated technology to trade in milliseconds or microseconds, often holding positions for very short periods.

### 35.2 HFT Strategies

| Strategy | Description |
|----------|-------------|
| **Market Making** | Provide liquidity by posting limit orders on both sides; profit from spread |
| **Latency Arbitrage** | Exploit price discrepancies across venues faster than competitors |
| **Statistical Arbitrage** | Trade based on short-term statistical mispricings |
| **Momentum Ignition** | Trigger and trade on short-term price momentum |
| **Order Anticipation** | Detect large orders and trade ahead of them (controversial) |
| **Rebate Trading** | Collect exchange rebates for providing liquidity |

### 35.3 HFT in Indian Markets

| Aspect | Status |
|--------|--------|
| **Regulation** | SEBI regulates algo trading; brokers must register algo strategies |
| **Co-location** | NSE offers co-location services for low-latency access |
| **Minimum Rest Time** | SEBI mandates minimum rest time between order modifications |
| **Order to Trade Ratio** | Regulators monitor and may impose limits |
| **Market Share** | HFT accounts for a significant portion of daily volumes |

### 35.4 HFT and Market Quality

| Aspect | Positive Impact | Negative Impact |
|--------|----------------|----------------|
| **Liquidity** | Increased quote volume, tighter spreads | Phantom liquidity (orders cancelled quickly) |
| **Volatility** | May reduce short-term volatility | May exacerbate flash crashes |
| **Spreads** | Narrower spreads due to competition | May widen in stressed conditions |
| **Price Discovery** | Faster price adjustment to news | Potential for manipulative strategies |

---

## 36. Algorithmic Trading

### 36.1 Definition

**Algorithmic Trading** refers to the use of computer programs to automatically execute trades based on pre-defined rules. Algorithms can be used for both execution (minimising costs) and generation (finding trading opportunities).

### 36.2 Types of Algorithms

#### Execution Algorithms

| Algorithm | Description | Best For |
|-----------|-------------|----------|
| **VWAP (Volume Weighted Average Price)** | Executes orders to match the volume-weighted average price over a period | Minimising market impact |
| **TWAP (Time Weighted Average Price)** | Splits orders evenly over time | Simple execution, predictable |
| **Implementation Shortfall** | Balances market impact and timing risk | Urgent orders, large orders |
| **Percentage of Volume (POV)** | Trades a specified percentage of market volume | Adapting to market conditions |
| **Iceberg / Hidden Orders** | Shows only a small portion of total order size | Large orders, reducing visibility |
| **Arrival Price** | Targets the price at order arrival | Minimising slippage |

#### Signal Generation Algorithms

| Type | Description |
|------|-------------|
| **Trend Following** | Buy in uptrends, sell in downtrends |
| **Mean Reversion** | Buy oversold, sell overbought |
| **Statistical Arbitrage** | Trade pairs or baskets based on statistical relationships |
| **Machine Learning** | Use ML models to predict price movements |
| **Market Microstructure** | Trade based on order book dynamics and order flow |

### 36.3 Algorithmic Trading Workflow

```
Algo Trading System Architecture:

┌───────────────────┐
│ Market Data Feed   │
│ (Prices, Trades,   │
│  Order Book)       │
└───────────────────┘
         │
         ▼
┌───────────────────┐
│ Algo Engine         │
│ (Strategy Logic)    │
│ • Signal Generation │
│ • Risk Management   │
│ • Order Generation  │
└───────────────────┘
         │
         ▼
┌───────────────────┐
│ Order Management    │
│ System (OMS)        │
│ • Order Routing     │
│ • Smart Order       │
│   Routing (SOR)     │
│ • Fill Management   │
└───────────────────┘
         │
         ▼
┌───────────────────┐
│ Exchange Gateway    │
│ (NEAT Interface)    │
│ • Order Entry       │
│ • Order Status      │
│ • Trade Reports     │
└───────────────────┘
         │
         ▼
┌───────────────────┐
│ NSE NEAT System     │
│ (Matching Engine)   │
└───────────────────┘
```

### 36.4 SEBI Regulations for Algo Trading

| Regulation | Description |
|------------|-------------|
| **Registration** | Algo strategies must be registered with brokers and exchanges |
| **Testing** | Algorithms must be tested in a simulated environment before live deployment |
| **Risk Controls** | Pre-defined risk limits, kill switches, and circuit breakers |
| **Minimum Rest Time** | Minimum time between order modifications or cancellations |
| **Order Tagging** | All algo orders must be tagged for identification |
| **Audit Trail** | Complete audit trail of all algo trading activity |

> **Note:** Algo trading regulations are subject to change via SEBI circulars. Verify current regulations from official sources.

---

## 37. Smart Order Routing

### 37.1 Definition

**Smart Order Routing (SOR)** is a system that automatically routes orders to different trading venues to achieve the best possible execution price. While NSE is the dominant exchange in India, SOR is relevant for securities listed on multiple exchanges (NSE and BSE).

### 37.2 SOR Logic

```
Smart Order Routing Decision Flow:

        ┌───────────────────────┐
        │ Incoming Order         │
        └───────────────────────┘
                    │
                    ▼
        ┌───────────────────────┐
        │ Check all available    │
        │ venues for best price  │
        └───────────────────────┘
                    │
                    ▼
        ┌───────────────────────┐
        │ Primary criteria:       │
        │ • Best price            │
        │ • Available quantity    │
        │ • Lowest cost           │
        └───────────────────────┘
                    │
                    ▼
        ┌───────────────────────┐
        │ Secondary criteria:     │
        │ • Fill probability      │
        │ • Latency               │
        │ • Rebate structure      │
        └───────────────────────┘
                    │
                    ▼
        ┌───────────────────────┐
        │ Route order to          │
        │ selected venue          │
        └───────────────────────┘
                    │
                    ▼
        ┌───────────────────────┐
        │ If unfilled: Route      │
        │ remainder to next best  │
        │ venue                   │
        └───────────────────────┘
```

### 37.3 Benefits of SOR

| Benefit | Description |
|---------|-------------|
| **Best Price** | Ensures execution at the best available price across venues |
| **Cost Reduction** | Reduces implicit transaction costs |
| **Fill Rates** | Improves probability of execution |
| **Efficiency** | Automates the process of venue selection |

---

## 38. Institutional Trading

### 38.1 Characteristics

Institutional trading (by mutual funds, pension funds, insurance companies, FPIs) differs significantly from retail trading:

| Characteristic | Institutional | Retail |
|----------------|---------------|--------|
| **Order Size** | Very large (crores) | Small (thousands) |
| **Market Impact** | Significant concern | Minimal concern |
| **Execution Horizon** | Hours to days | Seconds to minutes |
| **Execution Strategy** | Algorithmic (VWAP, TWAP) | Market/limit orders |
| **Broker Relationship** | Dedicated, negotiated rates | Standard retail brokerage |
| **Reporting** | Detailed TCA | Minimal |

### 38.2 Institutional Order Handling

```
Institutional Order Execution Process:

Step 1: Decision to Trade
  ┌────────────────────────────────────────────┐
  │ Fund manager decides to buy/sell            │
  │ Specifies: security, quantity, urgency      │
  └────────────────────────────────────────────┘
                      ↓
Step 2: Broker/Desk Review
  ┌────────────────────────────────────────────┐
  │ Execution desk assesses:                    │
  │ • Market conditions                         │
  │ • Liquidity                                 │
  │ • Optimal execution strategy                │
  │ • Expected market impact                    │
  └────────────────────────────────────────────┘
                      ↓
Step 3: Strategy Selection
  ┌────────────────────────────────────────────┐
  │ Select execution algorithm:                 │
  │ • VWAP for low urgency                      │
  │ • TWAP for medium urgency                   │
  │ • Implementation Shortfall for high urgency │
  └────────────────────────────────────────────┘
                      ↓
Step 4: Execution
  ┌────────────────────────────────────────────┐
  │ Algorithm executes the order over           │
  │ the selected time horizon                   │
  │ Monitors market conditions and adjusts      │
  └────────────────────────────────────────────┘
                      ↓
Step 5: Post-Trade Analysis
  ┌────────────────────────────────────────────┐
  │ Transaction Cost Analysis (TCA)             │
  │ • Actual vs. expected costs                 │
  │ • Market impact measurement                 │
  │ • Benchmark comparison (VWAP, arrival)      │
  └────────────────────────────────────────────┘
```

### 38.3 Institutional Trading Challenges

| Challenge | Description | Mitigation |
|-----------|-------------|------------|
| **Market Impact** | Large orders move prices | Use algorithms, break up orders |
| **Information Leakage** | Others may detect and front-run | Use hidden/iceberg orders |
| **Timing Risk** | Adverse price movement during execution | Implementation shortfall strategy |
| **Liquidity Constraints** | Not enough volume to fill order | Patient execution, dark pools |
| **Opportunity Cost** | Not executing quickly enough | Balance impact vs. timing risk |

---

## 39. Retail Trading

### 39.1 Characteristics

Retail trading refers to individuals trading for their own accounts, typically through a broker. Key characteristics include:

| Characteristic | Description |
|----------------|-------------|
| **Order Size** | Small (retail lots, typically 1–100 lots in derivatives) |
| **Market Impact** | Negligible for most retail orders |
| **Execution** | Primarily via mobile apps or trading platforms |
| **Order Types** | Market orders, limit orders, stop-loss |
| **Time Horizon** | Variable (intraday to long-term) |

### 39.2 Retail Order Flow

```
Retail Order Flow:

     Retail Investor
          │
          ▼
  ┌─────────────────┐
  │  Trading App /   │
  │  Broker Platform │
  └─────────────────┘
          │
          ▼
  ┌─────────────────┐
  │  Broker's Server │
  │  (May aggregate  │
  │   with other      │
  │   retail orders)  │
  └─────────────────┘
          │
          ▼
  ┌─────────────────┐
  │  NSE NEAT        │
  │  (Exchange)      │
  └─────────────────┘
```

### 39.3 Retail Best Execution Practices

| Practice | Benefit |
|----------|---------|
| **Use limit orders** | Avoid paying the spread on small orders |
| **Trade during liquid periods** | Better fills, tighter spreads |
| **Avoid market open and close** | Higher volatility and wider spreads |
| **Use stop-loss orders** | Risk management for open positions |
| **Understand transaction costs** | Factor in all costs when calculating profitability |

---

## 40. Market Efficiency

### 40.1 Definition

**Market Efficiency** refers to the degree to which market prices reflect all available information. In an efficient market, prices adjust quickly and accurately to new information, making it difficult to consistently earn excess returns.

### 40.2 Forms of Market Efficiency

| Form | Description | Implication for Trading |
|------|-------------|------------------------|
| **Weak Form** | Prices reflect all historical price data | Technical analysis cannot consistently beat the market |
| **Semi-Strong Form** | Prices reflect all publicly available information | Fundamental analysis cannot consistently beat the market |
| **Strong Form** | Prices reflect all information (including private) | No one can consistently beat the market |

### 40.3 Market Microstructure and Efficiency

Market microstructure affects efficiency through:

| Factor | Impact on Efficiency |
|--------|---------------------|
| **Tick Size** | Smaller ticks allow more precise price discovery |
| **Spread** | Tighter spreads reduce transaction costs, improving efficiency |
| **Latency** | Faster price adjustment to new information |
| **Transparency** | More transparency improves information dissemination |
| **Liquidity** | Higher liquidity improves price discovery |

---

## 41. Information Asymmetry

### 41.1 Definition

**Information Asymmetry** occurs when some market participants have access to information that others do not. In financial markets, this typically means that informed traders know more about the true value of a security than uninformed traders (liquidity traders).

### 41.2 Types of Information Asymmetry

| Type | Description |
|------|-------------|
| **Private Information** | Material non-public information (illegal to trade on) |
| **Superior Analysis** | Better ability to interpret public information |
| **Speed Advantage** | Faster access to public information (latency) |
| **Order Flow Information** | Seeing order flow reveals others' intentions |

### 41.3 Impact on Market Microstructure

| Impact | Description |
|--------|-------------|
| **Wider Spreads** | Market makers widen spreads to protect against informed traders |
| **Adverse Selection** | Liquidity providers lose to informed traders on average |
| **Reduced Liquidity** | Asymmetric information reduces willingness to provide liquidity |
| **Price Impact** | Large trades have higher impact when information asymmetry is high |

---

## 42. Adverse Selection

### 42.1 Definition

**Adverse Selection** in market microstructure refers to the risk that a market participant (typically a liquidity provider) trades with a better-informed counterparty. The informed trader has an advantage, and the liquidity provider loses on average when trading with them.

### 42.2 Adverse Selection in Practice

```
Adverse Selection Example:

Scenario: Market maker posts bid/ask at 100.00 / 100.05

Case 1: Trade with uninformed (liquidity) trader
  • MM buys at 100.00, sells at 100.05
  • MM profits = spread (0.05)
  • This is how MMs normally profit

Case 2: Trade with informed trader
  • Informed trader has positive news
  • Buys from MM at 100.05
  • Price rises to 100.15
  • MM lost: sold at 100.05, now worth 100.15
  • MM loss = 0.10

Result: MM must earn enough from Case 1 to cover losses from Case 2
This is why spreads exist — to compensate for adverse selection risk.
```

### 42.3 Managing Adverse Selection

| Method | Description |
|--------|-------------|
| **Widen Spreads** | Increase compensation for taking the other side |
| **Reduce Quote Size** | Limit the quantity offered at the best price |
| **Monitor Order Flow** | Detect and avoid potentially informed flow |
| **Price Impact Modeling** | Adjust quotes based on order size and history |
| **Speed** | Faster reaction to news reduces adverse selection |

---

## 43. Inventory Risk

### 43.1 Definition

**Inventory Risk** is the risk faced by a market maker or liquidity provider that the value of their inventory of securities will change adversely before they can unwind their position.

### 43.2 Sources of Inventory Risk

| Source | Description |
|--------|-------------|
| **Price Movement** | Adverse price moves reduce inventory value |
| **Volatility** | Higher volatility increases inventory risk |
| **Holding Period** | Longer holding periods increase exposure |
| **Correlation** | Correlated positions amplify risk |
| **Funding** | Cost of financing the inventory |

### 43.3 Inventory Management

```
Market Maker Inventory Management:

    ┌──────────────────┐
    │ Market Maker       │
    │ Posts Quotes       │
    └──────────────────┘
              │
              ▼
    ┌──────────────────┐
    │ Trades occur       │
    │ Inventory changes  │
    └──────────────────┘
              │
              ▼
    ┌──────────────────┐
    │ Assess Inventory   │
    │ Position           │
    │ • Net long/short   │
    │ • Risk exposure    │
    └──────────────────┘
              │
     ┌────────┴────────┐
     │                 │
     ▼                 ▼
┌──────────────┐ ┌──────────────┐
│ Inventory    │ │ Inventory    │
│ Too Long     │ │ Too Short    │
└──────────────┘ └──────────────┘
     │                 │
     ▼                 ▼
┌──────────────┐ ┌──────────────┐
│ Lower bids    │ │ Lower asks   │
│ Raise offers  │ │ Raise bids   │
│ to attract    │ │ to attract   │
| sellers       │ │ buyers       │
└──────────────┘ └──────────────┘
     │                 │
     └──────┬──────────┘
            ▼
    ┌──────────────────┐
    │ Inventory         │
    │ Rebalanced        │
    │ Quotes Normalised │
    └──────────────────┘
```

### 43.4 Inventory Risk and Spreads

The bid-ask spread includes a component to compensate for inventory risk:

```
Spread Component from Inventory Risk:

When a market maker takes on inventory:
  • Long position: Risk of price decline
  • Short position: Risk of price increase

To compensate:
  • MM widens spread on the side that adds to inventory
  • MM narrows spread on the side that reduces inventory

Example:
  MM is net long: Lowers ask (wants to sell), raises bid (doesn't want to buy more)
  MM is net short: Raises bid (wants to buy), lowers ask (doesn't want to sell more)
```

---

## 44. Bid-Ask Spread Components

### 44.1 Three-Component Model

The bid-ask spread can be decomposed into three components based on the costs faced by liquidity providers:

```
Spread = Order Processing Cost + Inventory Cost + Adverse Selection Cost

Where:
  Order Processing Cost = Cost of executing the trade (exchange fees, clearing, etc.)
  Inventory Cost = Compensation for holding inventory (price risk)
  Adverse Selection Cost = Compensation for trading against informed traders
```

### 44.2 Component Analysis

| Component | Description | Typical Share of Spread |
|-----------|-------------|------------------------|
| **Order Processing Cost** | Fixed cost per trade; relatively stable | 30–50% for liquid stocks |
| **Inventory Cost** | Varies with volatility and holding period | 20–30% for liquid stocks |
| **Adverse Selection Cost** | Varies with information asymmetry | 20–40% for liquid stocks |

### 44.3 Component Breakdown by Security

| Security Type | Order Processing | Inventory | Adverse Selection |
|---------------|------------------|-----------|------------------|
| **Highly liquid (Nifty 50)** | 40–50% | 20–25% | 25–35% |
| **Moderate liquidity** | 30–40% | 25–30% | 30–40% |
| **Low liquidity** | 20–30% | 30–35% | 35–50% |

### 44.4 Estimating Spread Components

Researchers and practitioners use various methods to decompose the spread:

| Method | Approach |
|--------|----------|
| **Roll Model** | Uses serial covariance of price changes |
| **Glosten-Milgrom Model** | Information-based model of the spread |
| **Madhavan-Richardson-Roomans** | Trade indicator model |
| **Huang-Stoll Model** | Decomposes spread into three components |
| **Realized Spread** | Actual spread earned after price reversal |

---

## 45. Volatility and Liquidity Relationship

### 45.1 Overview

Volatility and liquidity have a well-established inverse relationship in financial markets. When volatility increases, liquidity typically deteriorates, and vice versa.

### 45.2 The Relationship

```
Volatility-Liquidity Relationship:

High Volatility:
  • Wider bid-ask spreads
  • Reduced market depth
  • Higher market impact
  • Lower trading volumes (in some cases)
  • Higher adverse selection risk

Low Volatility:
  • Tighter bid-ask spreads
  • Deeper market depth
  • Lower market impact
  • Higher trading volumes
  • Lower adverse selection risk
```

### 45.3 Mechanism

| Factor | Explanation |
|--------|-------------|
| **Inventory Risk** | Higher volatility increases the risk of holding inventory → wider spreads |
| **Adverse Selection** | Higher volatility often coincides with information events → higher adverse selection |
| **Risk Aversion** | Market participants reduce risk-taking in volatile periods → less liquidity provision |
| **Margin Requirements** | Higher volatility increases margin requirements → reduces ability to provide liquidity |

### 45.4 Empirical Evidence

| Observation | Description |
|-------------|-------------|
| **Spreads widen in volatile periods** | During market stress, spreads can widen 2–5x normal levels |
| **Depth decreases** | Order book depth can decline significantly during volatility spikes |
| **Rebounds after volatility** | Liquidity typically recovers as volatility subsides |
| **Asymmetric effect** | Volatility increases have a stronger impact on liquidity than volatility decreases |

### 45.5 Practical Implications

| Implication | Action |
|-------------|--------|
| **Trade during low volatility** | Lower transaction costs |
| **Adjust order size in volatile periods** | Reduce size to manage impact |
| **Use limit orders in volatile periods** | Avoid paying wide spreads |
| **Monitor VIX/IV for liquidity regimes** | Higher VIX → lower liquidity |

---

## 46. Market Quality Metrics

### 46.1 Definition

**Market Quality** refers to the overall health and effectiveness of a financial market. Various metrics are used to assess market quality from different perspectives (traders, issuers, regulators).

### 46.2 Key Market Quality Metrics

| Metric | Description | Formula / Measurement |
|--------|-------------|---------------------|
| **Bid-Ask Spread** | Cost of immediate execution | Ask − Bid (absolute or relative) |
| **Market Depth** | Volume available at each price level | Quantity at best bid/ask and beyond |
| **Trading Volume** | Total shares/contracts traded | Daily turnover (value and quantity) |
| **Turnover Ratio** | Volume relative to market capitalisation | Volume / Market Cap |
| **Price Impact** | Price change per unit of order flow | ΔPrice / Order Size |
| **Volatility** | Standard deviation of returns | Daily, weekly, monthly σ |
| **Resilience** | Speed of price recovery after a trade | Time to revert to pre-trade price |
| **Liquidity Ratio** | Volume needed to move price by 1% | ₹ Volume / % Price Change |
| **Amihud Illiquidity** | Price impact per rupee of volume | |Return| / (Price × Volume) |
| **Quoted Spread** | Posted bid-ask spread | (Ask − Bid) / Mid Price |
| **Effective Spread** | Actual spread paid | 2 × |Trade Price − Mid Price| |
| **Realised Spread** | Spread earned by liquidity provider | 2 × (Trade Price − Post-Trade Mid) |

### 46.3 Market Quality Metrics Table

| Metric | What It Measures | Good Market | Bad Market |
|--------|-----------------|-------------|------------|
| **Bid-Ask Spread** | Transaction cost | Low spread | High spread |
| **Market Depth** | Order book resilience | Deep book | Shallow book |
| **Volume** | Market activity | High volume | Low volume |
| **Price Impact** | Cost of trading | Low impact | High impact |
| **Volatility** | Price stability | Moderate | Extreme (high or low) |
| **Resilience** | Recovery speed | Fast recovery | Slow recovery |
| **Amihud Ratio** | Price impact per volume | Low ratio | High ratio |

### 46.4 Using Market Quality Metrics

| User | How Metrics Are Used |
|------|---------------------|
| **Traders** | Assess execution costs; choose when and how to trade |
| **Exchanges** | Monitor market performance; design rules |
| **Regulators** | Evaluate market fairness and efficiency |
| **Issuers** | Determine listing decisions; cost of capital |
| **Researchers** | Study market structure and behaviour |

---

## 47. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of market microstructure understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **Market Microstructure** | Study of processes and mechanisms that govern financial market operations |
| 2 | **Order-Driven Market** | NSE operates a pure order-driven market without designated market makers |
| 3 | **Price-Time Priority** | Orders matched by best price first, then earliest arrival time |
| 4 | **Limit Order Book** | Central electronic list of all outstanding buy and sell orders |
| 5 | **Bid-Ask Spread** | Difference between best bid and best ask |
| 6 | **Market Depth** | Quantity available at each price level in the order book |
| 7 | **Liquidity** | Ability to trade quickly, in size, at low cost, with minimal impact |
| 8 | **Market Impact** | Price change caused by a trade |
| 9 | **Slippage** | Difference between expected and actual execution price |
| 10 | **Transaction Costs** | All costs incurred when trading (explicit + implicit) |
| 11 | **Continuous Matching** | Orders matched as they arrive during continuous trading |
| 12 | **Call Auction** | Orders batched and matched at a single clearing price |
| 13 | **Pre-Open Session** | Call auction to determine the opening price |
| 14 | **Post-Close Session** | Call auction to determine the closing price |
| 15 | **Circuit Breakers** | Trading halts triggered by excessive price movements |
| 16 | **Price Bands** | Daily limits on how much a security's price can move |
| 17 | **Tick Size** | Minimum price increment (₹0.05 on NSE) |
| 18 | **Order Queue** | Sequence of orders at a specific price level |
| 19 | **Queue Position** | An order's position in the queue determines fill priority |
| 20 | **Partial Fill** | Order only partially executed; remainder stays in the book |
| 21 | **Trade Novation** | CCP becomes counter-party to every trade |
| 22 | **Central Counter-Party (CCP)** | Entity that guarantees settlement of all trades |
| 23 | **Clearing** | Process of calculating and managing trade obligations |
| 24 | **Settlement** | Transfer of securities and funds between buyers and sellers |
| 25 | **T+1 Settlement** | Settlement occurs one business day after trade date |
| 26 | **Delivery vs. Payment (DvP)** | Simultaneous exchange of securities and funds |
| 27 | **Adverse Selection** | Risk of trading against a better-informed counterparty |
| 28 | **Inventory Risk** | Risk of holding a position that may move adversely |
| 29 | **Information Asymmetry** | Some participants have more information than others |
| 30 | **Market Efficiency** | Degree to which prices reflect all available information |
| 31 | **Algorithmic Trading** | Computer programs executing trades based on pre-defined rules |
| 32 | **High Frequency Trading** | Ultra-fast algorithmic trading with short holding periods |
| 33 | **Smart Order Routing** | Automated routing of orders to the best venue |
| 34 | **Transaction Cost Analysis (TCA)** | Measurement and analysis of trading costs |
| 35 | **Market Quality** | Overall health and effectiveness of a financial market |

---

## 48. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 48.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Trading Session Timings** | Rare (SEBI circular) | NSE Circulars |
| **Circuit Breaker Levels** | Rare (SEBI circular) | SEBI / NSE Circulars |
| **Price Bands** | Periodic | SEBI / NSE Circulars |
| **Tick Size** | Rare (NSE circular) | NSE Circulars |
| **Lot Sizes** | Periodic (NSE circular) | NSE Circulars |
| **Transaction Charges** | Periodic (NSE circular) | NSE Circulars |
| **STT Rates** | Government budget | CBDT / SEBI |
| **Settlement Cycle** | Rare (SEBI circular) | SEBI Circulars |
| **Margin Rules** | Periodic (SEBI circular) | SEBI / NSE Clearing |
| **Position Limits** | Periodic (SEBI circular) | SEBI Circulars |
| **Algo Trading Regulations** | Periodic (SEBI circular) | SEBI Circulars |
| **Minimum Rest Time** | Periodic (SEBI circular) | SEBI Circulars |
| **Block Deal Parameters** | Periodic (SEBI circular) | SEBI / NSE Circulars |

### 48.2 Instructions for Verification

1. **Trading Timings**: Check NSE circulars at [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing).
2. **Circuit Breakers**: Verify from SEBI circulars at [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars).
3. **Price Bands**: Check NSE equity segment circulars for current band classifications.
4. **Tick Size**: Verify from NSE trading parameters circular.
5. **Lot Sizes**: Check NSE derivative circulars for current lot sizes.
6. **Transaction Charges**: Visit [https://www.nseindia.com](https://www.nseindia.com) for current fee structure.
7. **STT Rates**: Check government budget documents or SEBI circulars.
8. **Settlement Cycle**: Verify from SEBI circulars.
9. **Margin Rules**: Check SEBI circulars and NSE Clearing circulars.

### 48.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **Market Timings** | SEBI may extend or change trading hours |
| **Circuit Breaker Framework** | SEBI may update circuit breaker thresholds |
| **Settlement Cycle** | Potential move from T+1 to T+0 for all securities |
| **Transaction Costs** | Government may change STT rates in budget |
| **Algo Trading Rules** | SEBI regularly updates algo trading regulations |
| **Lot Sizes** | NSE changes lot sizes periodically for derivatives |
| **Margin Framework** | SPAN parameters updated by exchanges periodically |

---

## 49. Official Resources

### 49.1 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Main Website** | [https://www.nseindia.com](https://www.nseindia.com) | All market data, rules, circulars |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | Live equity market data |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | Derivatives segment data |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical data downloads |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | Official circulars |
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Option chain data |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) | Clearing rules, circulars |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) | Clearing circulars |

### 49.2 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | All SEBI circulars |
| **SEBI Market Data** | [https://www.sebi.gov.in/statistics](https://www.sebi.gov.in/statistics) | Market statistics |

### 49.3 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) | Index methodology |

### 49.4 Depository Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSDL** | [https://www.nsdl.co.in](https://www.nsdl.co.in) | Depository services |
| **CDSL** | [https://www.cdslindia.com](https://www.cdslindia.com) | Depository services |

---

## 50. Cross References

### 50.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism, derivative products |
| **NIFTY.md** | `knowledge_base/indian_market/NIFTY.md` | Nifty 50 index, derivative products |
| **BANKNIFTY.md** | `knowledge_base/indian_market/BANKNIFTY.md` | Bank Nifty index |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, market participation |
| **PUT_CALL_RATIO.md** | `knowledge_base/indian_market/PUT_CALL_RATIO.md` | PCR as a sentiment indicator |
| **MAX_PAIN.md** | `knowledge_base/indian_market/MAX_PAIN.md` | Max Pain theory, OI distribution |
| **IMPLIED_VOLATILITY.md** | `knowledge_base/indian_market/IMPLIED_VOLATILITY.md` | IV analysis, volatility regimes |
| **OPTION_GREEKS.md** | `knowledge_base/indian_market/OPTION_GREEKS.md` | Greeks, delta hedging, gamma scalping |
| **INDIA_VIX.md** | `knowledge_base/indian_market/INDIA_VIX.md` | India VIX, volatility index |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 50.2 Future Documents (Planned)

| Document | Path | Relevance |
|----------|------|-----------|
| **MARGIN.md** | `knowledge_base/indian_market/MARGIN.md` | Margin framework, SPAN margin |
| **SETTLEMENT.md** | `knowledge_base/indian_market/SETTLEMENT.md` | Settlement process, clearing |

### 50.3 Key Connections to Existing Concepts

| Existing Concept | Market Microstructure Context |
|-----------------|-------------------------------|
| **NSE (MKT-001)** | Exchange architecture, NEAT system, trading mechanism |
| **Option Chain (MKT-009)** | Market data feed, order book structure |
| **Open Interest (MKT-010)** | Participation, liquidity, institutional activity |
| **Implied Volatility (VOL-001)** | Volatility-liquidity relationship, market quality |
| **India VIX (MKT-013)** | Market volatility regimes, circuit breaker context |
| **Delta Hedging (STR-020)** | Market impact of hedging, execution algorithms |
| **Position Sizing (RSK-010)** | Market impact consideration, liquidity assessment |
| **Risk Management (RSK)** | Inventory risk, adverse selection, settlement risk |

---

## 51. Knowledge Graph Relationships

| Source Node | Relationship | Target Node |
|-------------|--------------|-------------|
| Market Microstructure | is_a | Field of Study |
| Market Microstructure | studied_in | Financial Economics |
| NSE | operates | NEAT Trading System |
| NEAT Trading System | uses | Price-Time Priority |
| Price-Time Priority | matches | Orders |
| Limit Order Book | stores | Orders |
| Order | has_type | Market Order |
| Order | has_type | Limit Order |
| Order | has_type | Stop-Loss Order |
| Order | has_state | New |
| Order | has_state | Filled |
| Order | has_state | Cancelled |
| Order | has_state | Partially Filled |
| Trade Execution | produces | Trade Confirmation |
| Trade Confirmation | sent_to | Clearing Corporation |
| Clearing Corporation | performs | Trade Novation |
| Trade Novation | creates | Central Counter-Party |
| Central Counter-Party | guarantees | Settlement |
| Settlement | follows | T+1 Cycle |
| Bid-Ask Spread | composed_of | Order Processing Cost |
| Bid-Ask Spread | composed_of | Inventory Cost |
| Bid-Ask Spread | composed_of | Adverse Selection Cost |
| Market Impact | caused_by | Large Orders |
| Market Impact | increases | Slippage |
| Liquidity | characterized_by | Tightness |
| Liquidity | characterized_by | Depth |
| Liquidity | characterized_by | Resilience |
| Circuit Breaker | triggered_by | Extreme Price Movement |
| Circuit Breaker | halts | Trading |
| Price Band | limits | Daily Price Movement |
| Tick Size | determines | Minimum Price Variation |
| Algorithmic Trading | uses | Execution Algorithms |
| Execution Algorithms | includes | VWAP |
| Execution Algorithms | includes | TWAP |
| Execution Algorithms | includes | Implementation Shortfall |
| High Frequency Trading | requires | Low Latency |
| Smart Order Routing | selects | Best Venue |
| Information Asymmetry | causes | Adverse Selection |
| Inventory Risk | managed_by | Quote Adjustment |
| Market Quality | measured_by | Bid-Ask Spread |
| Market Quality | measured_by | Market Depth |
| Market Quality | measured_by | Price Impact |
| Volatility | affects | Liquidity |
| NSE Clearing Limited | acts_as | Central Counter-Party |
| Pre-Open Session | determines | Opening Price |
| Post-Close Session | determines | Closing Price |
| Transaction Costs | includes | Explicit Costs |
| Transaction Costs | includes | Implicit Costs |

---

## 52. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Market Microstructure document.

### High Priority Keywords

```
market microstructure, nse market structure, neat trading system,
order matching engine, price time priority, limit order book,
order book structure, market depth, bid ask spread, liquidity,
market impact, slippage, transaction costs, explicit costs, implicit costs,
order types nse, market order, limit order, stop loss, ioc order,
trade execution, trade confirmation, partial fill, order queue, queue position,
pre open market, post close market, call auction, continuous matching,
circuit breaker, price band, tick size, trading sessions,
clearing, settlement, t+1 settlement, delivery versus payment,
central counter party, ccp, novation, nse clearing,
market participants, retail trading, institutional trading,
algorithmic trading, high frequency trading, smart order routing,
adverse selection, inventory risk, information asymmetry,
market quality, market efficiency, price discovery,
vwap, twap, implementation shortfall, execution algorithms,
nse architecture, exchange operations, order lifecycle
```

### Medium Priority Keywords

```
market microstructure india, nse trading mechanism, nse order book,
nse matching engine, nse trading hours, pre open session nse,
post close session nse, opening price determination, closing price determination,
block deal, bulk deal, block deal window, bulk deal reporting,
nse circuit breakers, market wide circuit breakers, index circuit breakers,
security price bands, daily price limits, operating range,
tick size nse, minimum price variation, minimum lot size,
order validation, order rejection, order modification, order cancellation,
trade reporting, trade dissemination, bhavcopy, fno bhavcopy,
spread components, order processing cost, inventory cost,
market making, liquidity provision, liquidity demand,
retail order flow, institutional order flow, fii trading, dii trading,
hft strategies, market making hft, latency arbitrage,
algo trading regulations sebi, co location nse,
transaction cost analysis, tca, implementation shortfall model,
kyle lambda, amihud illiquidity, market quality metrics,
resilience, tightness, depth, breadth,
volatility liquidity relationship, liquidity crisis,
order anticipation, front running, market manipulation,
sebi circulars market microstructure, nse circulars
```

### Low Priority (Contextual)

```
microstructure for beginners, how nse works, how orders are matched,
how stock exchange works, exchange explained,
order book dynamics, order flow analysis,
tape reading, time and sales, market profile,
microstructure trading strategies, order flow trading,
volume profile, market microstructure noise,
microstructure and volatility, microstructure and options,
microstructure and futures, microstructure and derivatives,
high frequency trading india, algorithmic trading india,
dark pools, alternative trading systems,
payment for order flow, exchange rebates,
maker taker model, fee structure nse,
stt calculation, transaction charges nse, brokerage comparison,
clearing process explained, settlement process explained,
risk management exchange, default management,
market surveillance, market manipulation detection,
insider trading, front running, circular trading,
wash trade, spoofing, layering,
regulatory framework market microstructure, sebi market structure reforms
```

### Natural Language Retrieval Phrases

```
"how does the nse order matching engine work"
"what is price time priority in stock trading"
"how are opening prices determined on nse"
"what is the difference between market order and limit order"
"how does a circuit breaker work in indian stock market"
"what is market impact and how to calculate it"
"what is slippage in trading"
"how do institutional investors execute large orders"
"what is the role of a central counter party"
"how does t+1 settlement work"
"what is the bid ask spread and what determines it"
"how to read market depth on nse"
"what is algorithmic trading and how does it work"
"what is high frequency trading in india"
"how do execution algorithms like vwap work"
"what is adverse selection in financial markets"
"what is inventory risk for market makers"
"how does volatility affect liquidity"
"what are the components of transaction costs"
"how does the pre open session determine opening price"
```

### Question-Answer Retrieval Phrases

```
"what order types are available on nse"
"how does price time priority determine trade execution"
"what happens when a circuit breaker is triggered"
"what is the tick size for nifty options"
"how are closing prices calculated on nse"
"what is the difference between block deal and bulk deal"
"how does trade novation work"
"what are the three components of the bid ask spread"
"how do market makers manage inventory risk"
"what is the settlement cycle for equity trades"
"how do execution algorithms reduce market impact"
"what is smart order routing"
"what is the difference between explicit and implicit transaction costs"
"how does information asymmetry affect market quality"
"what is the role of nse clearing limited"
"how are partial fills handled in the order book"
"what determines queue position in the order book"
"how do price bands work on nse"
"what is the minimum rest time for algo trading"
"how does the volatility liquidity relationship affect trading"
```

### Knowledge Graph Nodes

```
Market Microstructure, NSE, NEAT Trading System, Price-Time Priority,
Limit Order Book, Order Book, Market Depth, Bid-Ask Spread,
Order Types, Market Order, Limit Order, Stop-Loss Order, IOC Order,
Trade Execution, Trade Confirmation, Partial Fill, Order Queue,
Pre-Open Session, Post-Close Session, Call Auction, Continuous Matching,
Circuit Breaker, Price Band, Tick Size, Trading Session,
Clearing, Settlement, T+1 Settlement, Delivery vs Payment,
Central Counter-Party, Trade Novation, NSE Clearing Limited,
Market Participants, Retail Trader, Institutional Trader,
Algorithmic Trading, High Frequency Trading, Smart Order Routing,
Execution Algorithms, VWAP, TWAP, Implementation Shortfall,
Liquidity, Market Impact, Slippage, Transaction Costs,
Explicit Costs, Implicit Costs, Bid-Ask Spread Components,
Order Processing Cost, Inventory Cost, Adverse Selection Cost,
Adverse Selection, Information Asymmetry, Inventory Risk,
Market Quality, Market Efficiency, Price Discovery,
Volatility, Liquidity Crisis,
Block Deal, Bulk Deal,
Transaction Cost Analysis, Amihud Illiquidity, Kyle Lambda
```

---

## 53. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | MICROSTRUCTURE-REF-v1.0 |
| **Title** | Market Microstructure — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Category** | Market Structure / Exchange Operations |
| **Domain** | Financial Markets / Trading Infrastructure |
| **Difficulty** | Intermediate to Advanced |
| **Prerequisites** | Understanding of basic trading mechanics, NSE operations |
| **Primary Source** | [https://www.nseindia.com](https://www.nseindia.com) (official NSE website) |
| **Supporting Sources** | [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), [https://www.nseclearing.in](https://www.nseclearing.in) (NSE Clearing), [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices) |
| **Source Authority** | NSE Limited (primary); SEBI (regulator); NSE Clearing (settlement) |
| **Last Reviewed** | 2026-07-18 |
| **Review Cycle** | 6 months (or earlier when significant market structure or regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Market Structure / Exchange Operations / Trading Infrastructure |
| **Dependencies** | NSE.md |
| **Successor Documents** | MARGIN.md, SETTLEMENT.md |
| **Repository Path** | `knowledge_base/indian_market/MARKET_MICROSTRUCTURE.md` |

---

## 54. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-18 | AI Trading KB | Initial creation. All sections populated from NSE, SEBI, NSE Clearing, and Nifty Indices official sources. |

---

## 55. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All market microstructure parameters — including trading timings, circuit breaker levels, price bands, tick sizes, transaction charges, settlement cycles, and regulatory rules — are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current market parameters, trading rules, and regulatory requirements from the **official NSE website**, **SEBI website**, and **NSE Clearing website** before trading.
> 5. Market microstructure concepts are **analytical tools** that describe market behaviour — they are not predictive indicators.
> 6. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.
> 7. Markets evolve. Dynamic information must always be verified from official NSE and SEBI publications before making trading decisions.

---

## Appendix A: Market Microstructure — Quick Reference

### Order Matching Priority

| Priority | Rule | Description |
|----------|------|-------------|
| **1st** | Price Priority | Better prices (higher bids, lower offers) get priority |
| **2nd** | Time Priority | At the same price, earliest order gets priority |

### Trading Session Summary

| Session | Time (IST) | Duration | Type |
|---------|------------|----------|------|
| Pre-Open | 9:00 – 9:15 AM | 15 min | Call Auction |
| Continuous | 9:15 AM – 3:30 PM | 6h 15m | Continuous Matching |
| Post-Close | 3:30 – 3:40 PM | 10 min | Call Auction |

### Key Parameters

| Parameter | Typical Value | Dynamic |
|-----------|---------------|---------|
| Tick Size | ₹0.05 | Yes |
| Settlement | T+1 (Equity) | Yes |
| Market-wide Circuit | 10/15/20% | Yes |
| Order Types | MKT, L, SL, SL-M, IOC | Stable |

---

## Appendix B: Official Resource Links

| Resource | URL |
|----------|-----|
| **NSE Main Website** | [https://www.nseindia.com](https://www.nseindia.com) |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) |
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) |
| **NSDL** | [https://www.nsdl.co.in](https://www.nsdl.co.in) |
| **CDSL** | [https://www.cdslindia.com](https://www.cdslindia.com) |

---

> _End of MARKET_MICROSTRUCTURE.md — Market Microstructure Reference Document_