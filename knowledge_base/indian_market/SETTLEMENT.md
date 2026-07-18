---
title: Settlement
category: Indian Market
domain: Equity Derivatives
version: 1.0
status: Production
source_priority:
  - NSE
  - NSE Clearing
  - SEBI
stable_sections:
  - Settlement Concepts
  - Settlement Workflow
  - Clearing Process
  - Exercise and Assignment
dynamic_sections:
  - Settlement Calendar
  - Regulatory Changes
  - Expiry Schedule
last_reviewed: 2026-07-18
authoritative_sources:
  - https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism
  - https://www.nseclearing.in/clearing-settlement
  - https://www.nseclearing.in/risk-management
  - https://www.nseclearing.in/risk-management/default-waterfall
  - https://www.sebi.gov.in/legal/circulars/
---

# Settlement — Reference Document

> **Purpose:** Authoritative reference on the settlement of NSE-traded derivative contracts — covering clearing workflows, settlement processes, exercise and assignment, delivery obligations, risk controls, and the roles of NSE Clearing Limited — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism](https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism) (official NSE Settlement Mechanism)
> **Supporting Sources:** [https://www.nseclearing.in](https://www.nseclearing.in) (NSE Clearing), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-18

---

## Table of Contents

1. [Introduction to Settlement](#1-introduction-to-settlement)
2. [Purpose of Settlement](#2-purpose-of-settlement)
3. [Settlement Ecosystem](#3-settlement-ecosystem)
4. [Participants in Settlement](#4-participants-in-settlement)
5. [NSE Clearing Responsibilities](#5-nse-clearing-responsibilities)
6. [Clearing Members](#6-clearing-members)
7. [Custodians](#7-custodians)
8. [Trading Members](#8-trading-members)
9. [Investors](#9-investors)
10. [Trade Lifecycle](#10-trade-lifecycle)
11. [Trade Date (T)](#11-trade-date-t)
12. [Clearing Process](#12-clearing-process)
13. [Settlement Process](#13-settlement-process)
14. [Settlement Cycle](#14-settlement-cycle)
15. [Expiry Day Settlement](#15-expiry-day-settlement)
16. [Daily Mark-to-Market Settlement](#16-daily-mark-to-market-settlement)
17. [Final Settlement](#17-final-settlement)
18. [Cash Settlement](#18-cash-settlement)
19. [Physical Settlement](#19-physical-settlement)
20. [Exercise Process](#20-exercise-process)
21. [Assignment Process](#21-assignment-process)
22. [Index Option Settlement](#22-index-option-settlement)
23. [Stock Option Settlement](#23-stock-option-settlement)
24. [Index Futures Settlement](#24-index-futures-settlement)
25. [Stock Futures Settlement](#25-stock-futures-settlement)
26. [Delivery Obligations](#26-delivery-obligations)
27. [Corporate Action Adjustments](#27-corporate-action-adjustments)
28. [Settlement Risks](#28-settlement-risks)
29. [Settlement Failures](#29-settlement-failures)
30. [Default Waterfall](#30-default-waterfall)
31. [Risk Controls](#31-risk-controls)
32. [Important NSE & SEBI Rules](#32-important-nse--sebi-rules)
33. [Practical Trading Implications](#33-practical-trading-implications)
34. [Common Misconceptions](#34-common-misconceptions)
35. [Best Practices](#35-best-practices)
36. [Stable Concepts](#36-stable-concepts)
37. [Dynamic Information](#37-dynamic-information)
38. [Official Resources](#38-official-resources)
39. [Cross References](#39-cross-references)
40. [Knowledge Graph Relationships](#40-knowledge-graph-relationships)
41. [AI Retrieval Keywords](#41-ai-retrieval-keywords)
42. [Metadata](#42-metadata)
43. [Version History](#43-version-history)
44. [Disclaimer](#44-disclaimer)
45. [Glossary](#45-glossary)
46. [FAQ](#46-faq)
47. [Appendix: Official Resource Links](#47-appendix-official-resource-links)

---

## 1. Introduction to Settlement

| Field | Value |
|-------|-------|
| **Full Name** | Settlement of Derivative Contracts |
| **Domain** | Post-Trade Processing |
| **Primary Clearing Corporation** | NSE Clearing Limited (formerly NSCCL) |
| **Regulator** | Securities and Exchange Board of India (SEBI) |
| **Applicable Segments** | Index Derivatives, Stock Derivatives, Currency Derivatives, Interest Rate Derivatives |
| **Settlement Types** | Cash Settlement, Physical Delivery |
| **Settlement Cycle** | T+1 (standard) |

**Settlement** is the process by which the obligations arising from a traded derivative contract are fulfilled. It represents the final stage of the trade lifecycle, following execution and clearing. Settlement ensures that:

- **For cash-settled contracts**: The net profit or loss is transferred between buyers and sellers.
- **For physically delivered contracts**: The underlying securities are delivered and the corresponding payment is made.

NSE Clearing Limited (NCL), the central counter-party (CCP) for all trades executed on NSE, guarantees the settlement of every trade. This guarantee is a cornerstone of market integrity — it ensures that even if one party defaults, the other party's settlement is protected.

**Source:** NSE Settlement Mechanism documentation.

### Importance of Settlement

| Aspect | Significance |
|--------|-------------|
| **Finality** | Settlement provides legal finality to trades |
| **Risk Mitigation** | The CCP guarantee eliminates counter-party risk |
| **Market Confidence** | Reliable settlement infrastructure underpins market trust |
| **Capital Efficiency** | Netting reduces the volume of payments and deliveries |
| **Regulatory Compliance** | Settlement processes comply with SEBI regulations |

---

## 2. Purpose of Settlement

### 2.1 Why Settlement Exists

Settlement fulfils the contractual obligations created when a derivative trade is executed. Every derivative contract represents a promise — to pay cash differences (futures), to deliver securities (physically settled contracts), or to exchange the underlying at a predetermined price (options).

### 2.2 Key Functions

| Function | Description |
|----------|-------------|
| **Obligation Fulfilment** | Ensures that all parties meet their contractual commitments |
| **Counter-party Risk Elimination** | The CCP interposes itself between buyer and seller, guaranteeing settlement |
| **Netting** | Offsetting positions are netted to reduce the number and value of payments |
| **Finality** | Once settled, a trade is legally final and cannot be reversed |
| **Record Keeping** | Settlement records provide an audit trail for all transactions |

### 2.3 Settlement vs. Clearing

```
Clearing vs. Settlement:

┌─────────────────────────────────────────────────────┐
│                    TRADE EXECUTION                    │
└─────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────┐
│                    CLEARING                           │
│  • Trade novation (CCP becomes counter-party)        │
│  • Position determination                            │
│  • Margin calculation and collection                 │
│  • Net obligation computation                        │
│  • Risk monitoring                                   │
└─────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────┐
│                    SETTLEMENT                         │
│  • Cash settlement (P&L transfer)                    │
│  • Physical delivery (securities transfer)           │
│  • Finality of obligations                           │
│  • Margin release                                    │
└─────────────────────────────────────────────────────┘
```

**Source:** NSE Clearing documentation.

---

## 3. Settlement Ecosystem

### 3.1 Ecosystem Diagram

```mermaid
graph TD
    A[Trade Execution] --> B[NSE Clearing Limited]
    B --> C[Clearing Members]
    C --> D[Trading Members]
    D --> E[Investors]
    B --> F[Settlement Banks]
    B --> G[Depositories: NSDL / CDSL]
    C --> F
    C --> G
    style A fill:#e1f5fe,stroke:#01579b
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#f3e5f5,stroke:#4a148c
    style D fill:#e8f5e9,stroke:#1b5e20
    style E fill:#fce4ec,stroke:#880e4f
```

### 3.2 Ecosystem Components

| Component | Role |
|-----------|------|
| **NSE** | Trade execution and trade data transmission |
| **NSE Clearing Limited** | Central counter-party, clearing, risk management, settlement guarantee |
| **Clearing Members** | Direct members of NSE Clearing; settle trades on behalf of trading members |
| **Trading Members** | Brokers who execute trades; must have clearing arrangements |
| **Investors** | End clients (retail, institutional) who buy/sell derivatives |
| **Settlement Banks** | Facilitate funds settlement (pay-in/pay-out) |
| **Depositories (NSDL/CDSL)** | Facilitate securities settlement (delivery/receipt of shares) |

**Source:** NSE Clearing website.

---

## 4. Participants in Settlement

### 4.1 Participant Categories

| Participant | Role in Settlement | Obligations |
|-------------|-------------------|-------------|
| **NSE Clearing Limited** | CCP; guarantees settlement; manages risk | Novation, margin collection, netting, settlement guarantee |
| **Clearing Member** | Direct member of NSE Clearing | Margin deposits, settlement pay-in/pay-out, default fund contribution |
| **Trading Member** | Executes trades; must clear through a CM | Order execution, client margin collection |
| **Custodian** | Holds securities on behalf of institutional clients | Facilitates delivery of securities |
| **Investor** | End beneficiary | Pays/receives funds and securities |
| **Settlement Bank** | Handles fund transfers | Pay-in/pay-out of funds |
| **Depository** | Handles securities transfers | Movement of shares between demat accounts |

**Source:** NSE Clearing participant documentation.

### 4.2 Participant Hierarchy

```
Participant Hierarchy:

NSE Clearing Limited (CCP)
    │
    ├── Clearing Member A
    │       ├── Trading Member A1
    │       │       ├── Client 1 (Retail)
    │       │       ├── Client 2 (Institutional)
    │       │       └── Client 3 (Proprietary)
    │       ├── Trading Member A2
    │       └── Trading Member A3 (Proprietary)
    │
    ├── Clearing Member B
    │       └── Trading Member B1
    │
    └── Clearing Member C (Self-clearing)
            └── Trading Member C (Proprietary)
```

---

## 5. NSE Clearing Responsibilities

### 5.1 Overview

NSE Clearing Limited (NCL) is the central counter-party (CCP) for all trades executed on NSE. As a CCP, it interposes itself between every buyer and every seller, becoming the buyer to every seller and the seller to every buyer.

**Source:** NSE Clearing website.

### 5.2 Core Responsibilities

| Responsibility | Description |
|----------------|-------------|
| **Trade Novation** | Interposes itself between buyer and seller after trade execution |
| **Position Determination** | Computes net open positions for each clearing member |
| **Margin Collection** | Calculates and collects initial margin, ELM, and MTM margins |
| **Settlement Guarantee** | Guarantees settlement of all trades even if a member defaults |
| **Netting** | Computes net settlement obligations for each clearing member |
| **Default Management** | Manages member defaults according to the default waterfall |
| **Risk Monitoring** | Continuously monitors positions, margins, and exposure |

### 5.3 Trade Novation

Trade novation is the process by which the CCP replaces the original counter-parties:

```
Before Novation:
  Buyer ←—— Trade ——→ Seller
  (Counter-party risk exists between buyer and seller)

After Novation:
  Buyer ←—— Trade ——→ NSE Clearing (CCP) ←—— Trade ——→ Seller
  (CCP is counter-party to both; original counter-party risk eliminated)
```

**Source:** NSE Clearing documentation.

---

## 6. Clearing Members

### 6.1 Definition

A **Clearing Member (CM)** is a member of NSE Clearing Limited who is responsible for clearing and settling trades executed on NSE. Clearing members are the direct counter-parties of the CCP.

**Source:** NSE Clearing membership rules.

### 6.2 Types of Clearing Members

| Type | Description |
|------|-------------|
| **Trading Member — Clearing Member (TM-CM)** | Clears its own proprietary trades and client trades |
| **Professional Clearing Member (PCM)** | Clears trades for other trading members (no proprietary trading) |
| **Self-Clearing Member** | Clears only its own proprietary trades |

### 6.3 Clearing Member Obligations

| Obligation | Description |
|------------|-------------|
| **Margin Deposit** | Deposit initial margin, ELM, and additional margins as required |
| **Settlement Pay-in** | Pay funds/securities as per settlement obligations |
| **Default Fund Contribution** | Contribute to the default fund maintained by NSE Clearing |
| **Compliance** | Adhere to NSE Clearing rules and SEBI regulations |

---

## 7. Custodians

### 7.1 Definition

A **Custodian** is a SEBI-registered entity that holds securities on behalf of institutional clients (FPIs, mutual funds, insurance companies). Custodians facilitate the settlement process by managing the delivery and receipt of securities.

### 7.2 Role in Settlement

| Function | Description |
|----------|-------------|
| **Securities Holding** | Holds securities in demat accounts on behalf of clients |
| **Delivery Facilitation** | Arranges delivery of securities for physical settlement |
| **Funds Management** | Manages funds pay-in/pay-out for institutional clients |
| **Corporate Actions** | Manages corporate action entitlements |

**Source:** SEBI regulations on custodians.

---

## 8. Trading Members

### 8.1 Definition

A **Trading Member (TM)** is a member of NSE who executes trades on the exchange. Trading members must have a clearing arrangement with a clearing member to settle their trades.

**Source:** NSE membership rules.

### 8.2 Clearing Arrangements

```
Trading Member Clearing Arrangements:

Trading Member
    │
    ├── Arrangement Type 1: Self-Clearing
    │   (TM is also a CM)
    │
    ├── Arrangement Type 2: Through a CM
    │   (TM has an agreement with a Professional CM)
    │
    └── Arrangement Type 3: Through a TM-CM
        (TM uses another TM that is also a CM)
```

---

## 9. Investors

### 9.1 Definition

**Investors** are the end clients who trade through trading members. They may be retail individuals, domestic institutions, foreign portfolio investors, or proprietary traders.

### 9.2 Settlement Responsibilities

| Investor Type | Settlement Responsibility |
|---------------|--------------------------|
| **Retail** | Ensure sufficient funds/margin in trading account |
| **Institutional** | Instruct custodian for delivery and payment |
| **Proprietary** | Directly responsible through trading member |

---

## 10. Trade Lifecycle

### 10.1 Complete Trade Lifecycle

```mermaid
graph LR
    A[Order Placement] --> B[Order Matching]
    B --> C[Trade Execution]
    C --> D[Trade Reporting]
    D --> E[Clearing]
    E --> F[Settlement]
    F --> G[Trade Finality]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#e1f5fe
    style D fill:#fff3e0
    style E fill:#fff3e0
    style F fill:#f3e5f5
    style G fill:#f3e5f5
```

### 10.2 Lifecycle Stages

| Stage | Description | Responsible Entity |
|-------|-------------|-------------------|
| **1. Order Placement** | Investor places order with trading member | Investor |
| **2. Order Matching** | Order matched on NSE trading system | NSE |
| **3. Trade Execution** | Trade executed and confirmed | NSE |
| **4. Trade Reporting** | Trade details sent to NSE Clearing | NSE |
| **5. Clearing** | Novation, margin calculation, netting | NSE Clearing |
| **6. Settlement** | Funds and securities transfer | NSE Clearing, CMs, Banks, Depositories |
| **7. Trade Finality** | Settlement confirmed; obligations fulfilled | NSE Clearing |

**Source:** NSE Clearing lifecycle documentation.

---

## 11. Trade Date (T)

### 11.1 Definition

**Trade Date (T)** is the date on which a trade is executed on the exchange. All subsequent clearing and settlement activities are measured relative to this date.

### 11.2 Timeline Reference

```
Timeline Reference:

T (Trade Date): Trade executed on exchange
    ↓
T+1: Settlement (pay-in/pay-out of funds and securities)
    ↓
T+1 (EOD): Settlement confirmation
```

### 11.3 Importance of Trade Date

| Aspect | Significance |
|--------|-------------|
| **Settlement Cycle** | Determines when settlement occurs (T+1) |
| **Margin Calculation** | Margins are calculated based on T day positions |
| **MTM Settlement** | Daily MTM is calculated from T day closing prices |
| **Record Keeping** | Trade date is the primary reference for all post-trade processing |

---

## 12. Clearing Process

### 12.1 Definition

**Clearing** is the process that occurs between trade execution and final settlement. It involves trade novation, position determination, margin calculation, and net obligation computation.

**Source:** NSE Clearing documentation.

### 12.2 Clearing Process Flow

```mermaid
graph TD
    A[Trade Data Received from NSE] --> B[Trade Validation]
    B --> C[Trade Novation]
    C --> D[Position Determination]
    D --> E[Margin Calculation]
    E --> F[Margin Collection]
    F --> G[Net Obligation Computation]
    G --> H[Settlement Files Generation]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#fff3e0
    style F fill:#f3e5f5
    style G fill:#f3e5f5
    style H fill:#f3e5f5
```

### 12.3 Key Clearing Activities

| Activity | Description | Timing |
|----------|-------------|--------|
| **Trade Validation** | Verify trade details match between buyer and seller | T day (real-time) |
| **Trade Novation** | CCP becomes counter-party to every trade | T day (real-time) |
| **Position Determination** | Compute net open positions per clearing member | T day (EOD) |
| **Margin Calculation** | Compute SPAN margin, ELM, MTM | T day (EOD) |
| **Margin Collection** | Collect margins from clearing members | T day (EOD) / T+1 |
| **Net Obligation** | Compute net settlement amounts | T day (EOD) |
| **Settlement Files** | Generate files for settlement banks and depositories | T day (EOD) |

---

## 13. Settlement Process

### 13.1 Definition

**Settlement** is the final stage of the trade lifecycle where the net obligations determined during clearing are fulfilled through the transfer of funds and/or securities.

**Source:** NSE Settlement Mechanism documentation.

### 13.2 Settlement Process Flow

```mermaid
graph TD
    A[Settlement Files from Clearing] --> B[Pay-in: Funds]
    A --> C[Pay-in: Securities]
    B --> D[Pay-out: Funds]
    C --> E[Pay-out: Securities]
    D --> F[Settlement Confirmation]
    E --> F
    style A fill:#e1f5fe
    style B fill:#fff3e0
    style C fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#f3e5f5
    style F fill:#f3e5f5
```

### 13.3 Settlement Steps

| Step | Description | Timing |
|------|-------------|--------|
| **1. Pay-in of Funds** | Clearing members deposit funds owed | T+1 (morning) |
| **2. Pay-in of Securities** | Clearing members deposit securities owed | T+1 (morning) |
| **3. Pay-out of Funds** | Clearing members receive funds due | T+1 (afternoon) |
| **4. Pay-out of Securities** | Clearing members receive securities due | T+1 (afternoon) |
| **5. Confirmation** | Settlement confirmed by NSE Clearing | T+1 (EOD) |

---

## 14. Settlement Cycle

### 14.1 Definition

The **Settlement Cycle** is the period between trade execution (T) and the final settlement of obligations. NSE operates a T+1 settlement cycle for equity derivatives.

**Source:** SEBI circulars on settlement cycles.

### 14.2 Settlement Cycle by Segment

| Segment | Settlement Cycle | Settlement Type |
|---------|-----------------|-----------------|
| **Index Derivatives** | T+1 | Cash Settlement |
| **Stock Derivatives** | T+1 | Physical Delivery |
| **Equity Cash (Default)** | T+1 | Delivery vs. Payment |
| **Equity Cash (Select)** | T+0 | Delivery vs. Payment |
| **Currency Derivatives** | T+1 | Cash Settlement |
| **Interest Rate Derivatives** | T+1 | Cash Settlement |

> **Note:** Settlement cycles are subject to change via SEBI circulars. Verify current cycles from official sources.

### 14.3 Settlement Timeline

```
T+0 (Trade Date):
  9:15 AM – 3:30 PM: Trading
  3:30 PM – 5:00 PM: Post-trade processing
  5:00 PM – 8:00 PM: Clearing (novation, margins, netting)
  8:00 PM onwards: Settlement files generated

T+1 (Settlement Date):
  8:00 AM – 10:00 AM: Funds pay-in
  10:00 AM – 11:00 AM: Securities pay-in
  11:00 AM – 1:00 PM: Funds pay-out
  1:00 PM – 2:00 PM: Securities pay-out
  2:00 PM onwards: Settlement confirmation
```

> **Note:** Timings are indicative and subject to change. Verify current timings from official NSE Clearing circulars.

---

## 15. Expiry Day Settlement

### 15.1 Overview

**Expiry Day Settlement** is the final settlement of derivative contracts on their expiration date. All open positions are settled based on the final settlement price determined by the exchange.

**Source:** NSE Settlement Mechanism documentation.

### 15.2 Expiry Day Timeline

```
Expiry Day (Thursday):

9:15 AM – 3:30 PM: Final trading day
3:30 PM: Trading stops for expiring series
3:30 PM – 4:00 PM: Final settlement price determination
4:00 PM onwards: Settlement processing begins

For Index Derivatives:
  - Final settlement price = Closing index value
  - Cash settlement (T+1)

For Stock Derivatives:
  - Final settlement price = Closing stock price
  - Physical delivery (T+1)
```

### 15.3 Final Settlement Price Determination

| Instrument | Final Settlement Price |
|------------|------------------------|
| **Nifty 50 Futures/Options** | Closing value of Nifty 50 index |
| **Bank Nifty Futures/Options** | Closing value of Bank Nifty index |
| **Stock Futures/Options** | Closing price of the stock (as per NSE closing price methodology) |

**Source:** NSE derivative settlement mechanism.

---

## 16. Daily Mark-to-Market Settlement

### 16.1 Definition

**Daily Mark-to-Market (MTM) Settlement** is the process by which profits and losses on futures positions are settled in cash at the end of each trading day. This ensures that all futures positions are always valued at current market prices.

**Source:** NSE Clearing risk management documentation.

### 16.2 MTM Calculation

```
Daily MTM Settlement Calculation:

For Long Futures:
  MTM Gain/Loss = (Today's Closing Price − Previous Day's Closing Price) × Lot Size × Number of Lots

For Short Futures:
  MTM Gain/Loss = (Previous Day's Closing Price − Today's Closing Price) × Lot Size × Number of Lots

Example (Nifty 50 Futures):
  Previous Close: 24,500
  Today's Close: 24,550
  Long Position: 1 lot (lot size = 25)
  MTM Gain = (24,550 − 24,500) × 25 = ₹1,250 credited to account
```

### 16.3 MTM Settlement Process

```
MTM Settlement Process:

End of Day:
  1. NSE Clearing computes MTM for each futures position
  2. Losses are debited from clearing member's account
  3. Gains are credited to clearing member's account

Next Day Morning:
  4. Clearing members must have sufficient funds for MTM losses
  5. MTM gains are available for withdrawal

At Expiry:
  6. Final settlement replaces daily MTM on expiry day
```

---

## 17. Final Settlement

### 17.1 Definition

**Final Settlement** is the last settlement for a derivative contract, occurring on its expiry date. It replaces the daily MTM settlement for futures and determines the final value for options.

**Source:** NSE Settlement Mechanism documentation.

### 17.2 Final Settlement by Contract Type

| Contract Type | Final Settlement |
|---------------|------------------|
| **Index Futures** | Cash settlement based on final settlement price |
| **Index Options** | Cash settlement of intrinsic value (if ITM) |
| **Stock Futures** | Physical delivery of underlying shares |
| **Stock Options** | Physical delivery upon exercise |

### 17.3 Final Settlement Example

```
Final Settlement — Nifty 50 Futures:

Contract: Nifty 50 Futures (Monthly)
Entry Price: 24,500
Final Settlement Price: 24,650
Lot Size: 25
Position: Long 1 lot

Settlement Amount = (24,650 − 24,500) × 25 = ₹3,750 (credited)

Note: Daily MTM has already been settled during the holding period.
The final settlement settles only the difference between the
previous day's close and the final settlement price.
```

---

## 18. Cash Settlement

### 18.1 Definition

**Cash Settlement** is the settlement method where the net profit or loss from a derivative contract is paid in cash, without the delivery of the underlying asset. Cash settlement is used for all index derivatives and currency derivatives on NSE.

**Source:** NSE Settlement Mechanism documentation.

### 18.2 Cash Settlement Flow

```mermaid
graph TD
    A[Expiry / MTM] --> B[Compute Net Obligation]
    B --> C[Clearing Member Pay-in]
    B --> D[Clearing Member Pay-out]
    C --> E[NSE Clearing - CCP]
    D --> E
    E --> F[Settlement Finality]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#f3e5f5
    style F fill:#f3e5f5
```

### 18.3 Cash Settlement Process

```
Cash Settlement Process:

Step 1: Obligation Computation
  NSE Clearing computes net payable/receivable for each clearing member

Step 2: Pay-in
  Clearing members with net pay-in obligations transfer funds
  to NSE Clearing's settlement account

Step 3: Pay-out
  NSE Clearing transfers funds to clearing members with
  net pay-out entitlements

Step 4: Confirmation
  Settlement confirmed by NSE Clearing
  Funds available for withdrawal by beneficiaries
```

### 18.4 Instruments Settled in Cash

| Instrument | Settlement |
|------------|------------|
| **Nifty 50 Futures** | Cash (daily MTM + final) |
| **Nifty 50 Options (ITM)** | Cash (intrinsic value at expiry) |
| **Bank Nifty Futures** | Cash (daily MTM + final) |
| **Bank Nifty Options (ITM)** | Cash (intrinsic value at expiry) |
| **Fin Nifty Derivatives** | Cash |
| **Midcap Select Derivatives** | Cash |
| **Nifty IT Derivatives** | Cash |
| **Nifty Next 50 Derivatives** | Cash |

---

## 19. Physical Settlement

### 19.1 Definition

**Physical Settlement** (also called physical delivery) is the settlement method where the underlying securities are actually delivered and received between buyers and sellers. Physical settlement is used for stock futures and stock options on NSE.

**Source:** NSE Settlement Mechanism documentation.

### 19.2 Physical Settlement Flow

```mermaid
graph TD
    A[Expiry Day] --> B[Position Determination]
    B --> C[Long Holders: Pay Funds]
    B --> D[Short Holders: Deliver Shares]
    C --> E[Shares Received by Long]
    D --> F[Funds Received by Short]
    E --> G[Settlement Finality]
    F --> G
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#f3e5f5
    style G fill:#f3e5f5
```

### 19.3 Physical Settlement Process

```
Physical Settlement Process:

For Stock Futures at Expiry:

Step 1: Open Positions Determined
  All open futures positions at end of expiry day

Step 2: Delivery Obligations
  Long positions: Obligated to take delivery and pay
  Short positions: Obligated to deliver shares

Step 3: Pay-in (T+1)
  Long CMs: Pay funds = Settlement Price × Lot Size × Number of Lots
  Short CMs: Deliver shares to depositories

Step 4: Pay-out (T+1)
  Long CMs: Receive shares in demat accounts
  Short CMs: Receive funds = Settlement Price × Lot Size × Number of Lots

Step 5: Settlement Confirmation
```

### 19.4 Instruments Subject to Physical Settlement

| Instrument | Settlement |
|------------|------------|
| **Stock Futures** | Physical delivery of underlying shares |
| **Stock Options (exercised ITM)** | Physical delivery of underlying shares |

---

## 20. Exercise Process

### 20.1 Definition

**Exercise** is the action by which an option holder invokes their right to buy (call) or sell (put) the underlying asset at the strike price. The exercise process differs for European-style (index) and American-style (stock) options.

**Source:** NSE Clearing documentation.

### 20.2 Exercise Process Flow

```mermaid
graph TD
    A[Expiry Day / Exercise Request] --> B{Exercise Type}
    B -->|European| C[Auto-Exercise of ITM Options]
    B -->|American| D[Voluntary Exercise by Holder]
    C --> E[Exercise Confirmation]
    D --> E
    E --> F[Obligation Generated]
    F --> G[Assignment Process]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#f3e5f5
    style G fill:#f3e5f5
```

### 20.3 European Option Exercise (Index)

| Aspect | Description |
|--------|-------------|
| **Exercise Style** | Automatic (no action required by holder) |
| **Eligibility** | All ITM options at expiry |
| **Threshold** | Options with intrinsic value above a minimum threshold |
| **Process** | NSE Clearing automatically exercises all eligible ITM options |
| **Result** | Cash settlement of intrinsic value |

### 20.4 American Option Exercise (Stock)

| Aspect | Description |
|--------|-------------|
| **Exercise Style** | Voluntary (holder must instruct exercise) |
| **Timing** | Any time before or at expiry |
| **Process** | Holder instructs broker; broker submits exercise notice to NSE Clearing |
| **At Expiry** | Auto-exercise applies (similar to European) |
| **Result** | Physical delivery of shares |

**Source:** NSE Clearing stock options documentation.

---

## 21. Assignment Process

### 21.1 Definition

**Assignment** is the process by which the short (writer) position is selected to fulfil the obligations arising from the exercise of an option. The CCP assigns exercised options to short position holders on a random basis.

**Source:** NSE Clearing documentation.

### 21.2 Assignment Process Flow

```mermaid
graph TD
    A[Exercise Confirmed] --> B[CCP Identifies Short Positions]
    B --> C[Random Assignment]
    C --> D[Assigned Short Holder Notified]
    D --> E[Delivery Obligation Created]
    E --> F[Settlement Process]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#f3e5f5
```

### 21.3 Assignment Rules

| Rule | Description |
|------|-------------|
| **European Options** | Assigned only at expiry (auto-exercise) |
| **American Options** | Can be assigned at any time before expiry |
| **Selection Method** | Random allocation among short position holders |
| **Notification** | Assigned members are notified by NSE Clearing on T+1 |

### 21.4 Assignment Example

```
Assignment Example — Nifty 50 Put Option:

Outstanding Short Positions at Strike 24,500:
  Clearing Member A: Short 500 lots
  Clearing Member B: Short 300 lots
  Clearing Member C: Short 200 lots

Options Exercised (ITM): 400 lots

Assignment:
  Random selection from total 1,000 lots short
  Example result:
    CM A: Assigned 200 lots
    CM B: Assigned 120 lots
    CM C: Assigned 80 lots
```

---

## 22. Index Option Settlement

### 22.1 Overview

**Index Options** are cash-settled European-style options. Settlement occurs only at expiry, and the settlement amount is the intrinsic value of the option.

**Source:** NSE Settlement Mechanism documentation.

### 22.2 Settlement Calculation

```
Index Option Settlement:

At Expiry:
  Final Settlement Price = Closing value of the underlying index

For ITM Call:
  Settlement Amount = Max(0, Settlement Price − Strike Price) × Lot Size

For ITM Put:
  Settlement Amount = Max(0, Strike Price − Settlement Price) × Lot Size

For OTM Options:
  Expire worthless; no settlement amount

Example — Nifty 50 Call Option (Strike 24,500):
  Final Settlement Price = 24,650
  Intrinsic Value = 24,650 − 24,500 = 150 points
  Lot Size = 25
  Settlement Amount = 150 × 25 = ₹3,750 (credited to buyer)
```

### 22.3 Settlement Timeline

| Event | Timing |
|-------|--------|
| Expiry trading ends | 3:30 PM on expiry Thursday |
| Final settlement price determined | 3:30 PM – 4:00 PM |
| Auto-exercise of ITM options | After settlement price determination |
| Cash settlement (T+1) | Next business day |

---

## 23. Stock Option Settlement

### 23.1 Overview

**Stock Options** are American-style options settled through physical delivery. Upon exercise, the underlying shares are delivered/received at the strike price.

**Source:** NSE Settlement Mechanism documentation.

### 23.2 Settlement Process

```
Stock Option Settlement Upon Exercise:

Call Option Exercised (Holder):
  - Pays Strike Price × Lot Size
  - Receives shares in demat account

Put Option Exercised (Holder):
  - Delivers shares from demat account
  - Receives Strike Price × Lot Size

Call Option Assigned (Writer):
  - Delivers shares from demat account
  - Receives Strike Price × Lot Size

Put Option Assigned (Writer):
  - Pays Strike Price × Lot Size
  - Receives shares in demat account
```

### 23.3 Settlement Timeline

| Event | Timing |
|-------|--------|
| Exercise instruction | Any time before expiry |
| Expiry auto-exercise | Expiry day after settlement price |
| Pay-in (funds and securities) | T+1 morning |
| Pay-out (funds and securities) | T+1 afternoon |

---

## 24. Index Futures Settlement

### 24.1 Overview

**Index Futures** are cash-settled contracts. They have two types of settlement: daily MTM settlement and final settlement at expiry.

**Source:** NSE Settlement Mechanism documentation.

### 24.2 Daily MTM Settlement

```
Daily MTM Settlement — Nifty 50 Futures:

Day 1: Buy 1 lot Nifty Futures @ 24,500
  Close @ 24,520: MTM gain = (24,520 − 24,500) × 25 = +₹500

Day 2: Close @ 24,480
  MTM loss = (24,480 − 24,520) × 25 = −₹1,000

Day 3: Close @ 24,510
  MTM gain = (24,510 − 24,480) × 25 = +₹750

Net P&L over 3 days: +₹250
```

### 24.3 Final Settlement

```
Final Settlement — Nifty 50 Futures (Monthly):

Last MTM Price (Day before expiry): 24,510
Final Settlement Price: 24,550
Position: Long 1 lot (25 units)

Final Settlement = (24,550 − 24,510) × 25 = ₹1,000

Note: This is in addition to the daily MTM already settled.
Total P&L = Sum of daily MTM + Final Settlement
```

---

## 25. Stock Futures Settlement

### 25.1 Overview

**Stock Futures** are physically settled contracts. Like index futures, they have daily MTM settlement. At expiry, instead of cash settlement, actual shares are delivered.

**Source:** NSE Settlement Mechanism documentation.

### 25.2 Settlement Process

```
Stock Futures Settlement:

During Contract Life:
  Daily MTM settlement (similar to index futures)

At Expiry:
  Long holders: Must pay for and receive shares
  Short holders: Must deliver shares

Example — RELIANCE Futures:
  Lot Size: 250
  Settlement Price: ₹3,000
  Long Position: 1 lot

  Long Holder:
    Pays: 250 × ₹3,000 = ₹7,50,000
    Receives: 250 shares of RELIANCE

  Short Holder:
    Delivers: 250 shares of RELIANCE
    Receives: ₹7,50,000
```

### 25.3 Important Considerations

| Consideration | Description |
|---------------|-------------|
| **Funds Required** | Long holders must have sufficient funds for delivery |
| **Shares Required** | Short holders must have shares in demat account |
| **Short Delivery** | Failure to deliver shares results in auction and penalties |
| **Auction Process** | NSE Clearing conducts an auction to procure undelivered shares |

---

## 26. Delivery Obligations

### 26.1 Definition

**Delivery Obligations** are the commitments of short position holders to deliver underlying shares (for physically settled contracts) and long position holders to pay for and receive those shares.

**Source:** NSE Clearing documentation.

### 26.2 Delivery Process

```mermaid
graph TD
    A[Expiry Positions Determined] --> B[Delivery Obligations Created]
    B --> C[Short: Authorise Share Block]
    B --> D[Long: Ensure Funds Available]
    C --> E[Pay-in: Shares Transferred to Clearing]
    D --> F[Pay-in: Funds Transferred to Clearing]
    E --> G[Pay-out: Funds to Short Sellers]
    F --> H[Pay-out: Shares to Long Buyers]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#f3e5f5
    style G fill:#f3e5f5
    style H fill:#f3e5f5
```

### 26.3 Delivery Timelines

| Step | Timing | Description |
|------|--------|-------------|
| **Obligation Determination** | Expiry day EOD | NSE Clearing determines who delivers/receives |
| **Pay-in (Shares)** | T+1 morning | Short sellers transfer shares to clearing corporation |
| **Pay-in (Funds)** | T+1 morning | Long buyers transfer funds to clearing corporation |
| **Pay-out (Shares)** | T+1 afternoon | Long buyers receive shares in demat |
| **Pay-out (Funds)** | T+1 afternoon | Short sellers receive funds |

### 26.4 Failure to Deliver

| Scenario | Consequence |
|----------|-------------|
| **Short fails to deliver shares** | Auction conducted by NSE Clearing; short seller bears cost |
| **Long fails to pay funds** | Position closed; penalties apply |
| **Auction** | NSE Clearing buys shares in auction;差额 recovered from defaulter |

**Source:** NSE Clearing default management documentation.

---

## 27. Corporate Action Adjustments

### 27.1 Overview

**Corporate Action Adjustments** modify the settlement terms of derivative contracts when the underlying stock undergoes a corporate event that changes its capital structure.

**Source:** NSE circulars on corporate action adjustments.

### 27.2 Impact on Settlement

| Corporate Action | Settlement Impact |
|------------------|-------------------|
| **Stock Split** | Strike and lot size adjusted; settlement uses adjusted values |
| **Bonus Issue** | Strike and lot size adjusted |
| **Merger** | Underlying replaced with new security |
| **Dividend (Cash)** | Strike price adjusted downward |
| **Delisting** | Early settlement at fair value determined by exchange |

### 27.3 Adjustment Example

```
Corporate Action Adjustment — Stock Split:

Before Split (2:1):
  Stock Futures: Lot Size = 1,000, Price = ₹3,000
  Contract Value = 1,000 × ₹3,000 = ₹30,00,000

After Split:
  Adjusted Lot Size = 1,000 × 2 = 2,000
  Adjusted Price = ₹3,000 / 2 = ₹1,500
  Contract Value = 2,000 × ₹1,500 = ₹30,00,000

Result: Contract value remains unchanged.
Settlement uses adjusted lot size and strike/price.
```

**Source:** NSE circulars on corporate action adjustments for derivatives.

---

## 28. Settlement Risks

### 28.1 Overview

**Settlement Risk** is the risk that one party to a trade fails to meet its settlement obligations. NSE Clearing Limited manages these risks through its CCP framework and risk management systems.

**Source:** NSE Clearing risk management documentation.

### 28.2 Types of Settlement Risk

| Risk Type | Description | Mitigation |
|-----------|-------------|------------|
| **Counter-party Risk** | Risk that the other party defaults | CCP novation eliminates this |
| **Liquidity Risk** | Risk that funds are not available for settlement | Margin collection, real-time monitoring |
| **Operational Risk** | Risk of system failures or errors | Redundant systems, disaster recovery |
| **Legal Risk** | Risk of legal challenges to settlement | Clear legal framework, SEBI regulations |
| **Custodial Risk** | Risk of depository or custodian failure | Multiple depositories (NSDL, CDSL) |

### 28.3 How NSE Clearing Mitigates Settlement Risk

| Mitigation | Description |
|------------|-------------|
| **Trade Novation** | CCP becomes counter-party to all trades |
| **Initial Margin** | Collected upfront to cover potential future exposure |
| **Daily MTM** | Losses collected daily; positions cannot accumulate losses |
| **Extreme Loss Margin** | Additional margin for extreme market moves |
| **Default Fund** | Pool of funds to cover losses if member defaults |
| **Stress Testing** | Regular stress tests of member positions |

---

## 29. Settlement Failures

### 29.1 Definition

A **Settlement Failure** occurs when a clearing member fails to meet its settlement obligations (funds or securities) on the scheduled settlement date.

**Source:** NSE Clearing default management documentation.

### 29.2 Types of Settlement Failures

| Failure Type | Description |
|--------------|-------------|
| **Funds Shortfall** | Clearing member does not have sufficient funds for pay-in |
| **Securities Shortfall** | Clearing member does not have required securities for delivery |
| **Margin Shortfall** | Clearing member fails to meet margin calls |

### 29.3 Consequences of Settlement Failure

```
Settlement Failure Process:

1. Shortfall Identified (Settlement Day)
    ↓
2. Notification to Clearing Member
    ↓
3. Grace Period (if applicable)
    ↓
4. Default Declaration (if not rectified)
    ↓
5. Position Liquidation
    ↓
6. Default Fund Utilisation (if member's margin insufficient)
    ↓
7. Legal Action / Member Termination
```

### 29.4 Auction Process for Delivery Failure

```
Auction Process (Shares Not Delivered):

Step 1: NSE Clearing announces auction for the undelivered shares
Step 2: Clearing members submit sell orders for the auction
Step 3: Auction executed at the best available price
Step 4: Shortfall between auction price and settlement price
       recovered from the defaulting member

Example:
  Settlement Price: ₹100
  Auction Price: ₹105 (NSE Clearing had to pay more to buy shares)
  Short Seller Pays: (₹105 − ₹100) × Quantity = penalty
```

**Source:** NSE Clearing auction process documentation.

---

## 30. Default Waterfall

### 30.1 Definition

The **Default Waterfall** is the sequence of financial resources used to cover losses when a clearing member defaults on its obligations. It represents the CCP's financial safeguard structure.

**Source:** NSE Clearing default waterfall documentation.

### 30.2 Default Waterfall Structure

```mermaid
graph TD
    A[Defaulting Member's Margin] --> B[Defaulting Member's Contribution]
    B --> C[NSE Clearing Capital Contribution]
    C --> D[Default Fund - Other Members]
    D --> E[Additional Assessment Powers]
    E --> F[CCP Guarantee / Insurance]
    style A fill:#e1f5fe
    style B fill:#fff3e0
    style C fill:#f3e5f5
    style D fill:#fce4ec
    style E fill:#f3e5f5
    style F fill:#ffccbc
```

### 30.3 Waterfall Layers

| Layer | Description | Order |
|-------|-------------|-------|
| **1. Defaulting Member's Margin** | Initial margin, ELM, MTM margin of the defaulting member | 1st |
| **2. Defaulting Member's Default Fund Contribution** | The defaulter's contribution to the default fund | 2nd |
| **3. NSE Clearing's Capital Contribution** | NSE Clearing's own capital set aside for defaults | 3rd |
| **4. Other Members' Default Fund Contributions** | Pooled contributions from all other clearing members | 4th |
| **5. Assessment Powers** | NSE Clearing's right to demand additional contributions | 5th |
| **6. CCP Guarantee / Insurance** | Additional financial backstops | 6th |

**Source:** NSE Clearing default waterfall documentation.

### 30.4 Purpose of the Default Waterfall

| Purpose | Description |
|---------|-------------|
| **Loss Absorption** | Provides a clear hierarchy of loss absorption |
| **Moral Hazard** | Members bear losses before mutualised resources are used |
| **Market Confidence** | Demonstrates robust risk management to market participants |
| **Systemic Risk Protection** | Prevents a single default from cascading through the system |

---

## 31. Risk Controls

### 31.1 Overview

NSE Clearing employs a comprehensive set of risk controls to ensure the integrity of the settlement process. These controls operate in real-time and at end-of-day.

**Source:** NSE Clearing risk management documentation.

### 31.2 Key Risk Controls

| Control | Description |
|---------|-------------|
| **SPAN Margin** | Portfolio-based margin covering potential losses over a specified time horizon |
| **Extreme Loss Margin (ELM)** | Additional margin for extreme but plausible market moves |
| **Net Option Premium** | Upfront collection of option premiums from short writers |
| **Daily MTM Settlement** | Daily settlement of futures profits/losses |
| **Position Limits** | Maximum open positions per member and per client |
| **Real-time Monitoring** | Continuous monitoring of positions and margins |
| **Stress Testing** | Regular stress tests of member portfolios |
| **Concentration Monitoring** | Monitoring of concentrated positions in specific securities |

### 31.3 Margin Framework

```
Margin Framework for Derivatives:

Total Margin = SPAN Margin + ELM + Net Option Premium + Additional Margins

SPAN Margin:
  • Scenario-based risk assessment
  • Covers 1-2 day price movement under normal conditions
  • Portfolio offset benefits included

Extreme Loss Margin (ELM):
  • Fixed percentage of contract value
  • Not reduced by hedges or offsets
  • Typically 3–5% for index derivatives

Net Option Premium (NOP):
  • Premium on short option positions
  • Collected upfront from option writers
```

**Source:** NSE Clearing margin framework documentation.

---

## 32. Important NSE & SEBI Rules

### 32.1 Regulatory Framework

Settlement of derivative contracts on NSE is governed by:

- **SEBI (Stock Brokers and Sub-Brokers) Regulations, 1992**
- **SEBI (Depositories and Participants) Regulations, 2018**
- **NSE Clearing Limited — Rules, Bye-laws and Regulations**
- **SEBI circulars on settlement cycles, physical settlement, and risk management**

**Source:** SEBI regulations; NSE Clearing rules.

### 32.2 Key Rules

| Rule | Description | Source |
|------|-------------|--------|
| **T+1 Settlement** | All equity derivatives settle on T+1 | SEBI circular |
| **Physical Settlement for Stocks** | Stock derivatives settled through physical delivery | SEBI circular |
| **Cash Settlement for Indices** | Index derivatives settled in cash | SEBI circular |
| **Auto-Exercise of ITM Options** | All ITM options automatically exercised at expiry | NSE Clearing rules |
| **Random Assignment** | Short positions assigned randomly | NSE Clearing rules |
| **Auction for Failed Deliveries** | Auction conducted if shares not delivered | NSE Clearing rules |

### 32.3 Monitoring Circulars

Traders and clearing members must monitor the following circulars for changes to settlement rules:

| Circular Type | Source |
|---------------|--------|
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) |
| **NSE Derivative Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) |

---

## 33. Practical Trading Implications

### 33.1 Cash Settlement (Index Derivatives)

| Implication | Action Required |
|-------------|----------------|
| **No delivery concerns** | No need to arrange shares for settlement |
| **MTM losses must be funded** | Ensure sufficient funds in trading account for daily MTM |
| **Expiry day** | Positions closed or settled automatically |
| **Tax treatment** | P&L treated as business income or capital gains |

### 33.2 Physical Settlement (Stock Derivatives)

| Implication | Action Required |
|-------------|----------------|
| **Delivery obligation** | Short sellers must have shares in demat account |
| **Payment obligation** | Long holders must have funds for delivery |
| **Expiry awareness** | Close or roll positions before expiry if delivery not desired |
| **Short delivery penalties** | Failure to deliver results in auction and penalty costs |
| **Auction risk** | Auction may be at unfavourable prices |

### 33.3 Expiry Day Trading

| Consideration | Description |
|---------------|-------------|
| **Position Squaring** | High volatility on expiry day as positions are closed |
| **Auto-Exercise** | ITM options are automatically exercised |
| **Pin Risk** | Risk of unexpected assignment near the strike price |
| **Final Settlement Price** | Determined by closing index/stock price |

### 33.4 Settlement Calendar Awareness

| Event | Impact |
|-------|--------|
| **Expiry Thursday** | All open positions settled; new series become near-month |
| **Monthly Expiry** | Higher volume; potential volatility |
| **Holidays** | Settlement dates shift if expiry falls on a holiday |

---

## 34. Common Misconceptions

### 34.1 Myth: Settlement is Instantaneous

| Claim | Fact |
|-------|------|
| "Settlement happens immediately after trade execution." | **False.** Settlement occurs on T+1. Between trade execution (T) and settlement (T+1), the trade goes through clearing (novation, margining, netting). |

### 34.2 Myth: All Derivatives are Cash-Settled

| Claim | Fact |
|-------|------|
| "All F&O contracts are cash-settled." | **False.** Index derivatives are cash-settled, but stock derivatives (futures and options) are physically settled. Buyers must take delivery of shares and sellers must deliver shares. |

### 34.3 Myth: You Can Avoid Physical Delivery by Closing Before Expiry

| Claim | Fact |
|-------|------|
| "I can always close my stock futures position before expiry to avoid delivery." | **True.** If you close your position before the end of the expiry day, you will not have any delivery obligation. However, if you hold through the close, you must settle. |

### 34.4 Myth: Option Exercise Requires Manual Action

| Claim | Fact |
|-------|------|
| "I must manually exercise my ITM options." | **False for index options.** Index options (European) are automatically exercised if ITM. Stock options are also auto-exercised at expiry but may be voluntarily exercised earlier. |

### 34.5 Myth: The CCP Never Loses Money

| Claim | Fact |
|-------|------|
| "The CCP always has enough resources to cover any default." | The CCP has a robust default waterfall (member margins, default fund, CCP capital), but no financial system is entirely risk-free. The waterfall is designed to absorb extreme but plausible stress scenarios. |

---

## 35. Best Practices

### 35.1 Before Trading

| Practice | Description |
|----------|-------------|
| **Understand Settlement Type** | Know whether your contract is cash-settled or physically delivered |
| **Check Expiry Date** | Confirm the expiry date and plan accordingly |
| **Review Lot Size** | Understand the monetary value of each contract |
| **Assess Capital Requirement** | Ensure sufficient funds for margin and potential MTM losses |

### 35.2 During Trading

| Practice | Description |
|----------|-------------|
| **Monitor MTM** | Track daily MTM settlements for futures positions |
| **Plan Expiry Exit** | Decide whether to close, roll, or settle positions before expiry |
| **Manage Pin Risk** | Be aware of potential assignment near the strike price |
| **Track Corporate Actions** | Monitor events that may affect settlement terms |

### 35.3 Managing Physical Settlement

| Practice | Description |
|----------|-------------|
| **Shares in Demat** | If short stock futures, ensure shares are in demat account before expiry |
| **Funds in Account** | If long stock futures, ensure sufficient funds for delivery |
| **Close Unwanted Positions** | Close positions before expiry if physical delivery is not desired |
| **Understand Auction Risk** | Failed deliveries result in auction and additional costs |

### 35.4 Risk Management

| Practice | Description |
|----------|-------------|
| **Position Limits** | Ensure positions within SEBI-mandated limits |
| **Diversification** | Avoid concentration in single stock derivatives approaching expiry |
| **Stop-loss Planning** | Have a plan for adverse price movements near expiry |
| **Circular Monitoring** | Regularly check NSE Clearing and SEBI circulars for rule changes |

---

## 36. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of settlement understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **Settlement** | Final fulfilment of trade obligations |
| 2 | **Clearing** | Process between trade execution and settlement |
| 3 | **Trade Novation** | CCP becomes counter-party to all trades |
| 4 | **Central Counter-Party (CCP)** | Entity that guarantees settlement |
| 5 | **NSE Clearing Limited** | CCP for all NSE trades |
| 6 | **Cash Settlement** | Settlement through cash transfer |
| 7 | **Physical Delivery** | Settlement through share delivery |
| 8 | **Settlement Cycle** | T+1 (standard) |
| 9 | **Trade Date (T)** | Date of trade execution |
| 10 | **Settlement Date** | Date of settlement (T+1) |
| 11 | **Daily MTM** | Daily settlement of futures P&L |
| 12 | **Final Settlement** | Final settlement at expiry |
| 13 | **Auto-Exercise** | Automatic exercise of ITM options |
| 14 | **Assignment** | Random allocation of exercised options to short holders |
| 15 | **Exercise** | Option holder invokes their right |
| 16 | **Clearing Member** | Member of NSE Clearing responsible for settlement |
| 17 | **Trading Member** | Broker who executes trades |
| 18 | **Default Waterfall** | Hierarchy of loss absorption |
| 19 | **SPAN Margin** | Portfolio-based risk margin |
| 20 | **Extreme Loss Margin** | Additional margin for extreme moves |
| 21 | **Net Option Premium** | Upfront margin for short options |
| 22 | **Pay-in** | Transfer of funds/securities to CCP |
| 23 | **Pay-out** | Transfer of funds/securities from CCP |
| 24 | **Delivery Obligation** | Commitment to deliver shares |
| 25 | **Auction Process** | Mechanism to cover failed deliveries |
| 26 | **Settlement Bank** | Bank facilitating funds settlement |
| 27 | **Depository (NSDL/CDSL)** | Entity holding securities in demat form |
| 28 | **Settlement Guarantee** | CCP's guarantee of trade settlement |
| 29 | **Netting** | Offsetting positions to reduce settlement volume |
| 30 | **Settlement Finality** | Legal finality of settled trades |

---

## 37. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 37.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Settlement Cycle** | Rare (SEBI circular) | SEBI Circulars |
| **Settlement Timings** | Periodic (NSE Clearing circular) | NSE Clearing Circulars |
| **Eligible Securities for Physical Settlement** | Quarterly (SEBI review) | SEBI / NSE Circulars |
| **Expiry Dates** | Weekly / Monthly | NSE Derivative Market Page |
| **Lot Sizes** | Periodic (NSE circular) | NSE Derivative Circulars |
| **Margin Rates (SPAN)** | Periodic (SEBI circular) | SEBI / NSE Clearing |
| **ELM Rates** | Periodic (SEBI circular) | SEBI Circulars |
| **Default Fund Contribution Amounts** | Periodic | NSE Clearing |
| **Auction Timelines** | Periodic | NSE Clearing Circulars |
| **Corporate Action Adjustments** | As announced | NSE Corporate Action Circulars |
| **Trading Holidays** | Annual | NSE Trading Holiday Calendar |
| **Clearing Member Eligibility** | Periodic | NSE Clearing Rules |

### 37.2 Instructions for Verification

1. **Current Settlement Cycle**: Check SEBI circulars at [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/).
2. **Settlement Timings**: Verify from NSE Clearing circulars at [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars).
3. **Expiry Dates**: Available on NSE derivative market page at [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market).
4. **Lot Sizes**: Check NSE derivative circulars at [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars).
5. **Margin/ELM Rates**: Check SEBI circulars and NSE Clearing circulars.
6. **Trading Holidays**: Visit [https://www.nseindia.com/resources/exchange-communication-holidays](https://www.nseindia.com/resources/exchange-communication-holidays).
7. **Corporate Action Adjustments**: Monitor NSE corporate action circulars.

### 37.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **Settlement Cycle** | SEBI may change T+1 cycle in the future |
| **Physical Settlement Rules** | SEBI may revise physical settlement framework |
| **Margin Framework** | SPAN parameters, ELM rates updated periodically |
| **Default Fund** | Contribution amounts may be revised |
| **Eligible Stocks** | List of stocks eligible for derivatives changes quarterly |
| **Expiry Structure** | Weekly expiry schedule may change |

---

## 38. Official Resources

### 38.1 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Settlement Mechanism** | [https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism](https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism) | Official settlement documentation |
| **NSE Equity Derivatives** | [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives) | Equity derivatives product information |
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) | All exchange circulars |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | Derivatives market data |
| **NSE Trading Holidays** | [https://www.nseindia.com/resources/exchange-communication-holidays](https://www.nseindia.com/resources/exchange-communication-holidays) | Trading holiday calendar |

### 38.2 NSE Clearing Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) | Clearing and settlement information |
| **NSE Clearing — Clearing & Settlement** | [https://www.nseclearing.in/clearing-settlement](https://www.nseclearing.in/clearing-settlement) | Settlement process documentation |
| **NSE Clearing — Risk Management** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) | Risk management framework |
| **NSE Clearing — Default Waterfall** | [https://www.nseclearing.in/risk-management/default-waterfall](https://www.nseclearing.in/risk-management/default-waterfall) | Default waterfall structure |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) | Clearing-related circulars |

### 38.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) | All SEBI circulars |
| **SEBI Regulations** | [https://www.sebi.gov.in/legal/regulations/](https://www.sebi.gov.in/legal/regulations/) | SEBI regulations |

---

## 39. Cross References

### 39.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism |
| **CONTRACT_SPECIFICATIONS.md** | `knowledge_base/indian_market/CONTRACT_SPECIFICATIONS.md` | Contract specifications, lot sizes, expiry structure |
| **MARKET_MICROSTRUCTURE.md** | `knowledge_base/indian_market/MARKET_MICROSTRUCTURE.md` | Order execution, clearing workflow overview |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, contract-level OI |
| **PUT_CALL_RATIO.md** | `knowledge_base/indian_market/PUT_CALL_RATIO.md` | PCR analysis |
| **MAX_PAIN.md** | `knowledge_base/indian_market/MAX_PAIN.md` | Max Pain theory, settlement at expiry |
| **IMPLIED_VOLATILITY.md** | `knowledge_base/indian_market/IMPLIED_VOLATILITY.md` | IV analysis, volatility regimes |
| **OPTION_GREEKS.md** | `knowledge_base/indian_market/OPTION_GREEKS.md` | Greeks, gamma near expiry |
| **INDIA_VIX.md** | `knowledge_base/indian_market/INDIA_VIX.md` | India VIX, volatility index |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 39.2 Future Documents (Planned)

| Document | Path | Relevance |
|----------|------|-----------|
| **MARGIN.md** | `knowledge_base/indian_market/MARGIN.md` | Margin framework, SPAN margin calculation |
| **RISK_MANAGEMENT.md** | `knowledge_base/indian_market/RISK_MANAGEMENT.md` | Broader risk management framework |

### 39.3 Key Connections to Existing Concepts

| Existing Concept | Settlement Context |
|-----------------|--------------------|
| **NSE (MKT-001)** | Settlement is the final stage of the NSE trading lifecycle |
| **Contract Specifications** | Settlement type and rules are defined in contract specifications |
| **Market Microstructure** | Clearing and settlement are critical post-trade processes |
| **Option Chain** | OI and strike data are used for settlement processing |
| **Open Interest** | OI determines settlement obligations at expiry |
| **Max Pain** | Max Pain theory relates to expiry settlement levels |
| **Greeks** | Gamma and theta affect behaviour near settlement |
| **India VIX** | VIX levels influence expected move at settlement |

---

## 40. Knowledge Graph Relationships

| Source Node | Relationship | Target Node |
|-------------|--------------|-------------|
| Settlement | completes | Trade Lifecycle |
| Settlement | follows | Clearing |
| Settlement | requires | Margin |
| Settlement | guaranteed_by | NSE Clearing Limited |
| Settlement | has_type | Cash Settlement |
| Settlement | has_type | Physical Delivery |
| Trade | cleared_by | NSE Clearing Limited |
| Trade | settles_on | Settlement Date |
| Clearing | includes | Trade Novation |
| Clearing | includes | Position Determination |
| Clearing | includes | Margin Calculation |
| Clearing | includes | Net Obligation Computation |
| NSE Clearing Limited | acts_as | Central Counter-Party |
| NSE Clearing Limited | manages | Default Waterfall |
| NSE Clearing Limited | collects | Margin |
| NSE Clearing Limited | guarantees | Settlement |
| Cash Settlement | used_for | Index Derivatives |
| Physical Delivery | used_for | Stock Derivatives |
| Exercise | triggers | Assignment |
| Assignment | allocates_to | Short Option Holder |
| Delivery Obligation | created_by | Stock Futures Expiry |
| Delivery Obligation | created_by | Option Exercise |
| Default Waterfall | protects | Market Integrity |
| Default Waterfall | includes | Member Margin |
| Default Waterfall | includes | Default Fund |
| Default Waterfall | includes | CCP Capital |
| Clearing Member | responsible_for | Settlement Pay-in |
| Clearing Member | responsible_for | Settlement Pay-out |
| Trading Member | clears_through | Clearing Member |
| Depository | holds | Securities |
| Settlement Bank | processes | Funds Transfer |
| Daily MTM | settles | Futures Profit/Loss |
| Final Settlement | occurs_at | Expiry |
| Auto-Exercise | applies_to | ITM Options |
| Auction Process | covers | Failed Delivery |
| Corporate Action | adjusts | Settlement Terms |

---

## 41. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Settlement document.

### High Priority Keywords

```
settlement, trade settlement, nse settlement, nse clearing, clearing process,
cash settlement, physical settlement, physical delivery, delivery settlement,
t+1 settlement, trade date, settlement date, settlement cycle,
trade lifecycle, post trade processing, clearing corporation,
central counter party, ccp, nse clearing limited, nscl,
trade novation, margin calculation, net obligation, pay in, pay out,
daily mtm, mark to market, final settlement, expiry settlement,
exercise, option exercise, auto exercise, assignment, random assignment,
delivery obligation, share delivery, auction process, failed delivery,
default waterfall, settlement risk, counter party risk,
index settlement, stock settlement, futures settlement, options settlement,
index options settlement, stock options settlement, index futures settlement,
stock futures settlement, physical delivery process, cash settlement process,
clearing member, trading member, custodian, settlement bank,
depository, nsdl, cdsl, settlement guarantee
```

### Medium Priority Keywords

```
equity derivatives settlement, derivative settlement, f&o settlement,
nifty settlement, bank nifty settlement, stock derivative settlement,
t+1 settlement cycle, settlement timeline, settlement calendar,
expiry day settlement, settlement price, final settlement price,
closing price determination, mtm calculation, mtm process,
intrinsic value settlement, option premium settlement,
exercise process european, exercise process american,
assignment notification, assignment rules,
short delivery, delivery failure, auction penalty,
margin shortfall, funds shortfall, securities shortfall,
default management, member default, default procedures,
stress testing settlement, risk controls settlement,
span margin settlement, elm settlement, net option premium,
sebi settlement rules, nse clearing rules,
settlement for retail investors, settlement for institutional investors,
physical settlement preparation, avoiding physical delivery,
rolling futures positions, closing before expiry,
settlement and taxes, settlement and accounting
```

### Low Priority (Contextual)

```
settlement for beginners, how settlement works,
what happens after trade execution, trade to settlement timeline,
difference between clearing and settlement,
cash vs physical settlement explained,
what happens on expiry day, how options are exercised,
how futures are settled, what is trade novation,
role of ccp in settlement, how default fund works,
what happens if delivery fails, auction process explained,
settlement and risk management, settlement best practices,
settlement common mistakes, settlement faq,
nse settlement history, evolution of settlement in india,
sebi settlement reforms, t+1 vs t+0 settlement,
international settlement comparison, nse vs international ccp
```

### Semantic Search Terms

```
"how does settlement work on nse"
"difference between cash and physical settlement"
"what happens on expiry day for options"
"how are index futures settled"
"how are stock options settled physically"
"what is trade novation and why does it matter"
"what happens if a clearing member defaults"
"nse clearing limited default waterfall"
"daily mark to market process for futures"
"auto exercise of itm options at expiry"
"random assignment of option exercise"
"delivery obligation for stock futures"
"auction process for failed share delivery"
"settlement cycle for equity derivatives"
"role of nse clearing in trade settlement"
"how to prepare for physical settlement"
"closing futures positions before expiry"
"understanding t plus 1 settlement"
"settlement bank and depository role"
"sebi rules for derivative settlement"
```

### AI Tags

```
settlement, clearing, post-trade, nse-clearing, ccp, cash-settlement,
physical-delivery, trade-lifecycle, exercise, assignment, margin,
default-waterfall, risk-management, depositories, settlement-cycle
```

---

## 42. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | SETTLEMENT-REF-v1.0 |
| **Title** | Settlement — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Category** | Post-Trade Processing / Settlement |
| **Domain** | Derivatives / Clearing & Settlement |
| **Difficulty** | Intermediate |
| **Prerequisites** | Understanding of basic derivatives, contract specifications |
| **Primary Source** | [https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism](https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism) |
| **Supporting Sources** | [https://www.nseclearing.in](https://www.nseclearing.in) (NSE Clearing), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI) |
| **Source Authority** | NSE Limited (primary); NSE Clearing (settlement); SEBI (regulator) |
| **Last Reviewed** | 2026-07-18 |
| **Review Cycle** | 6 months (or earlier when significant regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Post-Trade Processing / Settlement / Clearing |
| **Stable Sections** | 1–13, 18–21, 26–31, 34–36, 38–47 |
| **Dynamic Sections** | 14, 22–25, 32–33, 37 |
| **Parent Documents** | NSE.md, CONTRACT_SPECIFICATIONS.md |
| **Child Documents** | MARGIN.md (future), RISK_MANAGEMENT.md (future) |
| **Related Documents** | MARKET_MICROSTRUCTURE.md, OPTION_CHAIN.md, OPEN_INTEREST.md |
| **Repository Path** | `knowledge_base/indian_market/SETTLEMENT.md` |

---

## 43. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-18 | AI Trading KB | Initial creation. All sections populated from NSE, NSE Clearing, and SEBI official sources. |

---

## 44. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All settlement rules, timelines, margin parameters, and regulatory requirements are **subject to change** at any time via SEBI or NSE Clearing circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current settlement rules, timelines, and regulatory requirements from the **official NSE website**, **NSE Clearing website**, and **SEBI website** before trading.
> 5. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.
> 6. Markets evolve. Dynamic information must always be verified from official NSE, NSE Clearing, and SEBI publications before making trading decisions.
> 7. Physical settlement of stock derivatives involves delivery obligations. Ensure you understand and can meet these obligations before trading stock futures or options.

---

## 45. Glossary

| Term | Definition |
|------|------------|
| **Assignment** | The process by which short option positions are selected to fulfil exercise obligations |
| **Auction Process** | Mechanism by which NSE Clearing procures undelivered shares when a short seller fails to deliver |
| **Auto-Exercise** | Automatic exercise of in-the-money options at expiry by the clearing corporation |
| **Cash Settlement** | Settlement method where profit/loss is paid in cash without delivery of the underlying |
| **Central Counter-Party (CCP)** | Entity that interposes itself between buyers and sellers, guaranteeing settlement |
| **Clearing** | The process between trade execution and settlement involving novation, margining, and netting |
| **Clearing Member** | A member of NSE Clearing responsible for settling trades |
| **Default Waterfall** | The hierarchy of financial resources used to cover losses if a member defaults |
| **Delivery Obligation** | The commitment to deliver underlying shares arising from physically settled contracts |
| **Depository** | Institution (NSDL or CDSL) that holds securities in electronic (demat) form |
| **Exercise** | The action by which an option holder invokes their right to buy or sell the underlying |
| **Extreme Loss Margin (ELM)** | Additional margin collected to cover extreme but plausible market moves |
| **Final Settlement** | The last settlement for a derivative contract, occurring on expiry |
| **Mark-to-Market (MTM)** | Daily settlement of futures profits and losses based on closing prices |
| **Net Option Premium (NOP)** | Upfront margin collected from short option writers |
| **Netting** | Offsetting positions to reduce the volume of settlement obligations |
| **NSE Clearing Limited** | The central counter-party for all trades executed on NSE |
| **Pay-in** | Transfer of funds or securities to the clearing corporation |
| **Pay-out** | Transfer of funds or securities from the clearing corporation |
| **Physical Delivery** | Settlement method where actual shares are delivered/received |
| **Settlement** | The final stage of the trade lifecycle where obligations are fulfilled |
| **Settlement Bank** | Bank that facilitates the transfer of funds for settlement |
| **Settlement Cycle** | The period between trade execution and settlement (T+1) |
| **Settlement Date** | The date on which settlement occurs |
| **SPAN Margin** | Portfolio-based margin calculated using scenario analysis |
| **T+1** | Trade date plus one business day (standard settlement cycle) |
| **Trade Date (T)** | The date on which a trade is executed |
| **Trade Novation** | The process by which the CCP becomes counter-party to every trade |
| **Trading Member** | A broker who executes trades on the exchange |

---

## 46. FAQ

### 46.1 General Settlement Questions

**Q: What is the difference between clearing and settlement?**

A: Clearing is the intermediate process that occurs after trade execution — it includes trade novation, margin calculation, and netting. Settlement is the final process where funds and/or securities are actually transferred. Clearing determines what is owed; settlement fulfils those obligations.

**Q: How long does it take for a derivative trade to settle?**

A: Derivative trades on NSE settle on T+1 (trade date plus one business day). Daily MTM for futures is settled at the end of each trading day.

**Q: Who guarantees that my trade will settle?**

A: NSE Clearing Limited, the central counter-party (CCP), guarantees the settlement of every trade executed on NSE. It interposes itself between every buyer and seller.

### 46.2 Cash Settlement Questions

**Q: How does cash settlement work for index options?**

A: At expiry, ITM index options are automatically exercised. The intrinsic value (difference between settlement price and strike price) multiplied by the lot size is credited to the option holder's account in cash. OTM options expire worthless.

**Q: Do I need to do anything for cash settlement?**

A: No. Cash settlement is automatic. For index options, ITM options are auto-exercised, and the P&L is credited/debited to your trading account.

### 46.3 Physical Settlement Questions

**Q: What happens if I hold a stock futures contract to expiry?**

A: If you are long, you must pay the settlement amount and will receive the underlying shares. If you are short, you must deliver the underlying shares from your demat account.

**Q: What if I don't have the shares to deliver for a short stock futures position?**

A: NSE Clearing will conduct an auction to procure the shares, and the shortfall (difference between auction price and settlement price) will be recovered from you, along with any applicable penalties.

**Q: Can I avoid physical delivery?**

A: Yes. Close your position before the end of the expiry trading session. If you have no open position at expiry, there is no delivery obligation.

### 46.4 Exercise and Assignment Questions

**Q: Do I need to manually exercise my ITM options?**

A: For index options (European), no — they are automatically exercised if ITM. For stock options (American), auto-exercise applies at expiry, but voluntary exercise is possible before expiry.

**Q: How are assigned options allocated?**

A: Exercise assignments are allocated randomly among short position holders by NSE Clearing.

**Q: What is pin risk?**

A: Pin risk is the uncertainty about whether an option will be ITM or OTM when the underlying price is very close to the strike price at expiry. This creates uncertainty about exercise and assignment.

### 46.5 Risk and Default Questions

**Q: What happens if a clearing member defaults?**

A: The default waterfall is activated. Losses are covered first by the defaulting member's own margin, then their default fund contribution, then NSE Clearing's capital, and finally by other members' default fund contributions.

**Q: How does NSE Clearing manage settlement risk?**

A: Through multiple mechanisms: trade novation (CCP becomes counter-party), upfront margin collection, daily MTM settlement, extreme loss margin, position limits, real-time monitoring, and the default waterfall.

### 46.6 Practical Trading Questions

**Q: When should I close my futures position before expiry?**

A: If you do not want physical delivery (for stock futures), close before 3:30 PM on expiry Thursday. For index futures, there is no delivery concern, but you may want to close or roll to avoid expiry-related volatility.

**Q: What is the settlement price based on?**

A: For index derivatives, the final settlement price is the closing value of the underlying index. For stock derivatives, it is the closing price of the stock as per NSE's closing price methodology.

**Q: Do I need a demat account for trading derivatives?**

A: For index derivatives, no — they are cash-settled. For stock derivatives, you need a demat account if you hold positions to expiry (to receive or deliver shares). If you always close before expiry, a demat account may not be required for trading stock derivatives.

---

## 47. Appendix: Official Resource Links

| Resource | URL |
|----------|-----|
| **NSE Settlement Mechanism** | [https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism](https://www.nseindia.com/products-services/equity-derivatives-settlement-mechanism) |
| **NSE Equity Derivatives** | [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives) |
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) |
| **NSE Trading Holidays** | [https://www.nseindia.com/resources/exchange-communication-holidays](https://www.nseindia.com/resources/exchange-communication-holidays) |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) |
| **NSE Clearing — Clearing & Settlement** | [https://www.nseclearing.in/clearing-settlement](https://www.nseclearing.in/clearing-settlement) |
| **NSE Clearing — Risk Management** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) |
| **NSE Clearing — Default Waterfall** | [https://www.nseclearing.in/risk-management/default-waterfall](https://www.nseclearing.in/risk-management/default-waterfall) |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) |
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) |
| **SEBI Regulations** | [https://www.sebi.gov.in/legal/regulations/](https://www.sebi.gov.in/legal/regulations/) |
| **NSDL** | [https://www.nsdl.co.in](https://www.nsdl.co.in) |
| **CDSL** | [https://www.cdslindia.com](https://www.cdslindia.com) |

---

> _End of SETTLEMENT.md — Settlement Reference Document_