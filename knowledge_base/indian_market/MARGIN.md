---
title: Margin
category: Indian Market
domain: Equity Derivatives
version: 1.0
status: Production
source_priority:
  - NSE Clearing
  - NSE
  - SEBI
stable_sections:
  - Margin Concepts
  - Margin Workflow
  - Risk Management Framework
dynamic_sections:
  - Margin Percentages
  - SPAN Parameters
  - Circular Updates
last_reviewed: 2026-07-18
authoritative_sources:
  - https://www.nseclearing.in/risk-management
  - https://www.nseclearing.in/risk-management/equity-derivatives
  - https://www.nseclearing.in/risk-management/span
  - https://www.nseindia.com/market-data/margins
  - https://www.sebi.gov.in/legal/circulars/
---

# Margin — Reference Document

> **Purpose:** Authoritative reference on the margin framework for Indian Equity Derivatives — covering margin types, calculation methodology, collection workflow, risk management objectives, and regulatory requirements — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) (official NSE Clearing Risk Management)
> **Supporting Sources:** [https://www.nseindia.com](https://www.nseindia.com) (NSE), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-18

---

## Table of Contents

1. [Introduction to Margin](#1-introduction-to-margin)
2. [Purpose of Margin](#2-purpose-of-margin)
3. [Margin Ecosystem](#3-margin-ecosystem)
4. [Why Exchanges Collect Margin](#4-why-exchanges-collect-margin)
5. [Risk Management Objectives](#5-risk-management-objectives)
6. [Clearing Corporation Responsibilities](#6-clearing-corporation-responsibilities)
7. [Margin Lifecycle](#7-margin-lifecycle)
8. [Initial Margin](#8-initial-margin)
9. [SPAN Margin](#9-span-margin)
10. [Exposure Margin](#10-exposure-margin)
11. [Extreme Loss Margin (ELM)](#11-extreme-loss-margin-elm)
12. [Mark-to-Market (MTM) Margin](#12-mark-to-market-mtm-margin)
13. [Peak Margin](#13-peak-margin)
14. [Delivery Margin](#14-delivery-margin)
15. [Additional Surveillance Margin (ASM)](#15-additional-surveillance-margin-asm)
16. [Special Margin](#16-special-margin)
17. [Portfolio Margin (Conceptual)](#17-portfolio-margin-conceptual)
18. [Cross Margining (Conceptual)](#18-cross-margining-conceptual)
19. [Margin Collection Workflow](#19-margin-collection-workflow)
20. [Margin Reporting](#20-margin-reporting)
21. [Margin Calls](#21-margin-calls)
22. [Margin Shortfall](#22-margin-shortfall)
23. [Margin Penalties](#23-margin-penalties)
24. [Corporate Action Impact on Margin](#24-corporate-action-impact-on-margin)
25. [Settlement vs. Margin Relationship](#25-settlement-vs-margin-relationship)
26. [Margin During Expiry](#26-margin-during-expiry)
27. [Margin for Futures](#27-margin-for-futures)
28. [Margin for Options Buyers](#28-margin-for-options-buyers)
29. [Margin for Options Sellers](#29-margin-for-options-sellers)
30. [Margin Reduction Scenarios](#30-margin-reduction-scenarios)
31. [Margin Increase Scenarios](#31-margin-increase-scenarios)
32. [Practical Trading Implications](#32-practical-trading-implications)
33. [Common Misconceptions](#33-common-misconceptions)
34. [Best Practices](#34-best-practices)
35. [Stable Concepts](#35-stable-concepts)
36. [Dynamic Information](#36-dynamic-information)
37. [Official Resources](#37-official-resources)
38. [Cross References](#38-cross-references)
39. [Knowledge Graph Relationships](#39-knowledge-graph-relationships)
40. [AI Retrieval Keywords](#40-ai-retrieval-keywords)
41. [Metadata](#41-metadata)
42. [Version History](#42-version-history)
43. [Disclaimer](#43-disclaimer)
44. [Glossary](#44-glossary)
45. [FAQ](#45-faq)
46. [Appendix: Official Resource Links](#46-appendix-official-resource-links)

---

## 1. Introduction to Margin

| Field | Value |
|-------|-------|
| **Full Name** | Margin for Derivative Contracts |
| **Domain** | Risk Management / Clearing & Settlement |
| **Primary Clearing Corporation** | NSE Clearing Limited (formerly NSCCL) |
| **Regulator** | Securities and Exchange Board of India (SEBI) |
| **Margin Framework** | SPAN (Standard Portfolio Analysis of Risk) |
| **Applicable Segments** | Index Derivatives, Stock Derivatives, Currency Derivatives |
| **Margin Types** | Initial Margin, SPAN Margin, Exposure Margin, ELM, MTM Margin, Peak Margin, Delivery Margin |

**Margin** is a financial guarantee deposited by market participants to cover potential losses that may arise from adverse price movements in their derivative positions. It is a cornerstone of the risk management framework that ensures the integrity and stability of the financial system.

In the Indian equity derivatives market, margin is calculated, collected, and managed by NSE Clearing Limited, the central counter-party (CCP) for all trades executed on NSE. The margin framework is designed to protect the CCP, clearing members, and the broader financial system from the risk of default.

**Source:** NSE Clearing risk management documentation.

### Importance of Margin

| Aspect | Significance |
|--------|-------------|
| **Default Protection** | Margins provide a buffer against member defaults |
| **Market Integrity** | Ensures that all trades can be settled even in volatile conditions |
| **Risk Absorption** | First line of defence in the CCP's default waterfall |
| **Discipline** | Prevents excessive risk-taking by market participants |
| **Systemic Safety** | Protects the financial system from cascading defaults |

---

## 2. Purpose of Margin

### 2.1 Why Margin Exists

Margin exists to manage the inherent risk in derivative trading. Unlike cash equity trading (where the full payment is required), derivatives involve leverage — a small upfront payment controls a large notional exposure. This leverage creates risk for both the trader and the clearing system.

### 2.2 Key Functions

| Function | Description |
|----------|-------------|
| **Risk Coverage** | Covers potential losses from adverse price movements |
| **Performance Guarantee** | Ensures that both parties fulfil their contractual obligations |
| **Leverage Control** | Limits the amount of leverage a trader can take |
| **Default Prevention** | Reduces the incentive to default by requiring upfront capital |
| **Systemic Protection** | Prevents a single default from cascading through the system |

### 2.3 Margin vs. Down Payment

```
Margin vs. Down Payment:

Down Payment (Equity):
  • Part of the purchase price
  • Reduces the amount borrowed
  • Not adjusted daily
  • Returned when asset is sold

Margin (Derivatives):
  • Performance guarantee, not a payment
  • Adjusted daily (MTM settlement)
  • Can increase or decrease (margin calls)
  • Returned when position is closed
```

**Source:** NSE Clearing margin documentation.

---

## 3. Margin Ecosystem

### 3.1 Ecosystem Diagram

```mermaid
graph TD
    A[SEBI - Regulator] --> B[NSE Clearing Limited - CCP]
    B --> C[Clearing Members]
    C --> D[Trading Members]
    D --> E[Investors]
    B --> F[Margin Collection System]
    F --> C
    C --> G[Margin Deposits]
    G --> H[Cash]
    G --> I[Bank Guarantees]
    G --> J[Securities]
    B --> K[Risk Monitoring]
    K --> C
    style A fill:#e1f5fe,stroke:#01579b
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#f3e5f5,stroke:#4a148c
    style D fill:#e8f5e9,stroke:#1b5e20
    style E fill:#fce4ec,stroke:#880e4f
    style F fill:#e1f5fe,stroke:#01579b
    style G fill:#fff3e0,stroke:#e65100
    style H fill:#f3e5f5,stroke:#4a148c
    style I fill:#f3e5f5,stroke:#4a148c
    style J fill:#f3e5f5,stroke:#4a148c
    style K fill:#e8f5e9,stroke:#1b5e20
```

### 3.2 Ecosystem Components

| Component | Role in Margin |
|-----------|----------------|
| **SEBI** | Sets regulatory framework for margin requirements |
| **NSE Clearing Limited** | Calculates, collects, and manages margins |
| **Clearing Members** | Deposit margins with NSE Clearing; collect from trading members |
| **Trading Members** | Collect margins from clients; deposit with clearing members |
| **Investors** | Provide margin to trading members |
| **Margin Collection System** | Automated system for margin calculation and collection |
| **Risk Monitoring** | Real-time monitoring of positions and margin adequacy |

**Source:** NSE Clearing risk management documentation.

---

## 4. Why Exchanges Collect Margin

### 4.1 Core Rationale

Exchanges and clearing corporations collect margin for the following fundamental reasons:

| Reason | Explanation |
|--------|-------------|
| **Counter-party Risk Mitigation** | Derivatives involve future obligations; margin ensures performance |
| **Leverage Management** | Derivatives offer high leverage; margin limits excessive risk |
| **Price Volatility Coverage** | Margin covers potential losses from adverse price moves |
| **Default Cost Coverage** | If a member defaults, margin covers the cost of closing positions |
| **Market Confidence** | A well-margined system inspires confidence among participants |

### 4.2 The Leverage-Margin Relationship

```
Leverage and Margin:

Leverage = Contract Value / Margin Required

Example:
  Nifty 50 Futures Contract Value = ₹6,12,500
  Margin Required = ₹67,375
  Leverage = 6,12,500 / 67,375 = ~9x

Higher leverage → Higher risk → Higher margin percentage
Lower leverage → Lower risk → Lower margin percentage
```

### 4.3 Margin as a Risk Buffer

Margin acts as a buffer that absorbs losses before they affect the CCP or other market participants. The size of the buffer is calibrated to cover potential losses under normal and extreme market conditions.

---

## 5. Risk Management Objectives

### 5.1 Core Objectives

NSE Clearing's risk management framework, including margin, is designed to achieve the following objectives:

| Objective | Description |
|-----------|-------------|
| **Cover Normal Market Moves** | Initial margin covers expected losses under normal conditions |
| **Cover Extreme Moves** | ELM covers losses under extreme but plausible scenarios |
| **Daily Settlement** | MTM settlement prevents loss accumulation |
| **Real-time Monitoring** | Continuous surveillance of positions and margin adequacy |
| **Default Waterfall** | Multiple layers of financial resources for default scenarios |

**Source:** NSE Clearing risk management documentation.

### 5.2 Risk Management Framework

```mermaid
graph TD
    A[Risk Management Framework] --> B[Margin System]
    A --> C[Position Limits]
    A --> D[Real-time Monitoring]
    A --> E[Stress Testing]
    A --> F[Default Waterfall]
    B --> G[SPAN Margin]
    B --> H[Exposure Margin]
    B --> I[ELM]
    B --> J[MTM Margin]
    B --> K[Peak Margin]
    style A fill:#e1f5fe,stroke:#01579b
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#f3e5f5,stroke:#4a148c
    style D fill:#e8f5e9,stroke:#1b5e20
    style E fill:#fce4ec,stroke:#880e4f
    style F fill:#e1f5fe,stroke:#01579b
```

---

## 6. Clearing Corporation Responsibilities

### 6.1 NSE Clearing's Role

NSE Clearing Limited is responsible for the entire margin framework, including:

| Responsibility | Description |
|----------------|-------------|
| **Margin Calculation** | Compute margin requirements for all positions using SPAN methodology |
| **Margin Collection** | Collect margins from clearing members in a timely manner |
| **Margin Monitoring** | Continuously monitor margin adequacy against open positions |
| **Margin Calls** | Issue margin calls when additional margin is required |
| **Default Management** | Utilise margins in the default waterfall if a member defaults |
| **Reporting** | Provide margin reports to members and regulators |

**Source:** NSE Clearing website.

### 6.2 Margin Calculation Authority

NSE Clearing calculates margin using the SPAN (Standard Portfolio Analysis of Risk) framework, licensed from the Chicago Mercantile Exchange (CME). SPAN evaluates the overall risk of a portfolio by simulating various market scenarios.

---

## 7. Margin Lifecycle

### 7.1 Complete Margin Lifecycle

```mermaid
graph LR
    A[Position Opened] --> B[Margin Calculated]
    B --> C[Margin Deposited]
    C --> D[Position Monitoring]
    D --> E[MTM Settlement]
    E --> F{Margin Adequate?}
    F -->|Yes| D
    F -->|No| G[Margin Call]
    G --> H[Additional Margin Deposited]
    H --> D
    D --> I[Position Closed]
    I --> J[Margin Released]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#f3e5f5
    style G fill:#fce4ec
    style H fill:#fce4ec
    style I fill:#e1f5fe
    style J fill:#e1f5fe
```

### 7.2 Lifecycle Stages

| Stage | Description | Timing |
|-------|-------------|--------|
| **1. Position Opened** | Trader enters a derivative position | Trade execution |
| **2. Margin Calculated** | SPAN and other margins computed | Real-time / EOD |
| **3. Margin Deposited** | Margin paid by clearing member | Before or at trade time |
| **4. Position Monitoring** | Continuous risk assessment | Throughout holding period |
| **5. MTM Settlement** | Daily profit/loss settlement | End of each trading day |
| **6. Margin Call** | Additional margin demanded if needed | As required |
| **7. Position Closed** | Trader exits the position | Trade execution |
| **8. Margin Released** | Margin returned after settlement | After position closure |

---

## 8. Initial Margin

### 8.1 Definition

**Initial Margin** is the upfront deposit required to open and maintain a derivative position. It is designed to cover potential losses that could occur over a specified time horizon (typically 1–2 days) under normal market conditions.

**Source:** NSE Clearing margin documentation.

### 8.2 Components of Initial Margin

```
Initial Margin = SPAN Margin + Exposure Margin (ELM)

Where:
  SPAN Margin = Risk-based margin covering normal market moves
  Exposure Margin (ELM) = Additional margin for extreme moves
```

### 8.3 Purpose

| Purpose | Description |
|---------|-------------|
| **Upfront Risk Coverage** | Ensures the CCP has funds before any losses occur |
| **Loss Absorption** | First layer of defence in the default waterfall |
| **Leverage Limitation** | Limits the amount of leverage a trader can use |
| **Performance Assurance** | Guarantees that the trader can meet obligations |

### 8.4 Initial Margin vs. MTM Margin

| Aspect | Initial Margin | MTM Margin |
|--------|---------------|------------|
| **Timing** | Collected upfront | Collected daily |
| **Purpose** | Cover future potential losses | Cover realised daily losses |
| **Amount** | Fixed (based on risk) | Variable (based on price change) |
| **Returned** | When position is closed | Not returned (settled P&L) |

---

## 9. SPAN Margin

### 9.1 Definition

**SPAN Margin** (Standard Portfolio Analysis of Risk) is the core margin calculation methodology used by NSE Clearing. It evaluates the overall risk of a portfolio by simulating the impact of various market scenarios on the portfolio's value.

**Source:** NSE Clearing SPAN framework documentation.

### 9.2 SPAN Methodology

```mermaid
graph TD
    A[Portfolio of Positions] --> B[SPAN Risk Array]
    B --> C[Scenario Analysis]
    C --> D[16 Scenarios]
    D --> E[Price Up]
    D --> F[Price Down]
    D --> G[Volatility Up]
    D --> H[Volatility Down]
    E --> I[Maximum Loss Scenario]
    F --> I
    G --> I
    H --> I
    I --> J[SPAN Margin Requirement]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#f3e5f5
    style G fill:#f3e5f5
    style H fill:#f3e5f5
    style I fill:#fce4ec
    style J fill:#fce4ec
```

### 9.3 SPAN Scenario Parameters

SPAN evaluates a portfolio across 16 scenarios that combine:

| Parameter | Values | Description |
|-----------|--------|-------------|
| **Price Scan Range** | Up/Down by specified % | Expected daily price movement |
| **Volatility Scan Range** | Up/Down by specified % | Expected change in implied volatility |
| **Scan Points** | 3 price + 3 volatility combinations | Specific scenario points |
| **Extreme Move** | 35% of price scan range | Additional scenario for tail risk |

### 9.4 SPAN Margin Calculation

```
SPAN Margin Calculation (Conceptual):

Step 1: For each position in the portfolio, calculate profit/loss
        under each of the 16 scenarios

Step 2: Sum the profits/losses across all positions for each scenario

Step 3: Identify the scenario with the maximum loss

Step 4: The SPAN margin is the absolute value of this maximum loss

Step 5: Apply inter-commodity spread credits (if applicable)

Step 6: Apply short option minimum margin (if applicable)

Example (Simplified):
  Portfolio: Long 1 Nifty Futures
  Price Scan Range: ±8%
  Worst-case scenario: Price down 8%
  Loss = 8% × Contract Value = 8% × ₹6,12,500 = ₹49,000
  SPAN Margin ≈ ₹49,000
```

**Source:** NSE Clearing SPAN methodology documentation.

### 9.5 SPAN Margin Benefits

| Benefit | Description |
|---------|-------------|
| **Portfolio-based** | Considers all positions together, not in isolation |
| **Scenario-driven** | Evaluates risk under multiple market conditions |
| **Offset Recognition** | Recognises hedges and offsets within the portfolio |
| **Risk-calibrated** | Margin is proportional to actual portfolio risk |

---

## 10. Exposure Margin

### 10.1 Definition

**Exposure Margin** (also called Extreme Loss Margin or ELM) is an additional margin collected over and above the SPAN margin to cover potential losses under extreme but plausible market conditions.

**Source:** NSE Clearing risk management documentation.

### 10.2 Purpose

| Purpose | Description |
|---------|-------------|
| **Extreme Move Coverage** | Covers losses beyond the SPAN price scan range |
| **Additional Buffer** | Provides an extra layer of protection |
| **No Offset** | Unlike SPAN, exposure margin is not reduced by hedges |
| **Fixed Percentage** | Typically a fixed percentage of contract value |

### 10.3 Exposure Margin Rates

> **Dynamic Information:** Exposure margin rates are set by SEBI and may change periodically. Verify current rates from official SEBI circulars.

| Instrument Type | Typical ELM Rate |
|----------------|------------------|
| **Index Futures** | 3–5% of contract value |
| **Index Options (Short)** | 3–5% of contract value |
| **Stock Futures** | 3–5% of contract value |
| **Stock Options (Short)** | 3–5% of contract value |

**Source:** SEBI circulars on margin requirements.

---

## 11. Extreme Loss Margin (ELM)

### 11.1 Definition

**Extreme Loss Margin (ELM)** is the same as Exposure Margin. It is the additional margin collected to cover losses under extreme market scenarios that go beyond the normal price scan range used in SPAN.

**Source:** NSE Clearing risk management documentation.

### 11.2 ELM Characteristics

| Characteristic | Description |
|----------------|-------------|
| **Calculation** | Fixed percentage of contract value |
| **Hedge Recognition** | Not reduced by hedges or offsetting positions |
| **Purpose** | Covers tail risk — extreme but plausible moves |
| **Collection** | Collected upfront along with SPAN margin |
| **Regulatory** | Set by SEBI; may vary by security |

### 11.3 ELM Example

```
ELM Calculation Example:

Nifty 50 Futures Contract Value = ₹6,12,500
ELM Rate = 3%

ELM = 3% × ₹6,12,500 = ₹18,375

Total Initial Margin = SPAN Margin + ELM
                     = ₹49,000 + ₹18,375
                     = ₹67,375
```

---

## 12. Mark-to-Market (MTM) Margin

### 12.1 Definition

**Mark-to-Market (MTM) Margin** is the daily settlement of profits and losses on futures positions. Unlike initial margin (which covers future potential losses), MTM margin settles realised daily gains and losses.

**Source:** NSE Clearing risk management documentation.

### 12.2 MTM Process

```
MTM Margin Process:

End of Each Trading Day:
  1. NSE Clearing computes the closing price for each futures contract
  2. For each open position, the daily P&L is calculated:
     Long: (Today's Close − Previous Close) × Lot Size × Lots
     Short: (Previous Close − Today's Close) × Lot Size × Lots
  3. Losses are debited from the clearing member's account
  4. Gains are credited to the clearing member's account
  5. If losses exceed available balance, a margin call is issued
```

### 12.3 MTM Example

```
MTM Margin Example — Nifty 50 Futures:

Day 1: Buy 1 lot @ 24,500
  Close @ 24,520: MTM Gain = +₹500 (credited)

Day 2: Close @ 24,480
  MTM Loss = −₹1,000 (debited)

Day 3: Close @ 24,510
  MTM Gain = +₹750 (credited)

Net MTM over 3 days: +₹250
```

### 12.4 MTM vs. Initial Margin

| Aspect | Initial Margin | MTM Margin |
|--------|---------------|------------|
| **When Collected** | Upfront (before trade) | Daily (after market close) |
| **Purpose** | Cover future potential losses | Settle realised daily P&L |
| **Amount** | Based on risk (SPAN + ELM) | Based on actual price change |
| **Returned** | Yes (when position closed) | No (it is P&L settlement) |
| **Applies To** | Futures and Options (sellers) | Futures only |

---

## 13. Peak Margin

### 13.1 Definition

**Peak Margin** is the highest margin requirement during a trading day, measured at multiple points throughout the day. SEBI mandates that peak margin requirements be collected from clients to ensure adequate coverage during intraday volatility.

**Source:** SEBI circulars on peak margin.

### 13.2 Peak Margin Calculation

```
Peak Margin Measurement:

NSE Clearing measures margin requirements at multiple points during the day:
  • Typically 4–6 snapshots
  • The highest margin requirement among these snapshots is the "peak margin"

Peak Margin = Max(Margin at Snapshot 1, Snapshot 2, ..., Snapshot N)

Example:
  Snapshot 1 (10:00 AM): Margin = ₹50,000
  Snapshot 2 (11:30 AM): Margin = ₹55,000
  Snapshot 3 (1:00 PM):  Margin = ₹48,000
  Snapshot 4 (2:30 PM):  Margin = ₹52,000

  Peak Margin = ₹55,000
```

### 13.3 Peak Margin Collection

| Requirement | Description |
|-------------|-------------|
| **Minimum Collection** | A specified percentage of peak margin must be collected upfront |
| **Balance Collection** | Remaining margin must be collected by a specified time |
| **Regulatory Mandate** | SEBI mandates peak margin collection to prevent intraday risk build-up |

> **Dynamic Information:** Peak margin collection percentages and timelines are subject to change via SEBI circulars. Verify current requirements from official sources.

---

## 14. Delivery Margin

### 14.1 Definition

**Delivery Margin** is an additional margin collected for physically settled stock derivatives (stock futures and stock options) as the expiry date approaches. It ensures that the clearing member has sufficient funds or securities to meet delivery obligations.

**Source:** NSE Clearing risk management documentation.

### 14.2 Purpose

| Purpose | Description |
|---------|-------------|
| **Delivery Assurance** | Ensures funds/securities are available for delivery |
| **Settlement Risk Reduction** | Reduces the risk of settlement failure |
| **Expiry Period Coverage** | Higher risk during the expiry period |

### 14.3 Delivery Margin Collection

```
Delivery Margin Timeline:

T-3 to T-1 (Before Expiry):
  • Additional delivery margin may be collected
  • Based on the value of positions likely to result in delivery

Expiry Day (T):
  • Final delivery obligations determined
  • Delivery margin adjusted

T+1 (Settlement Day):
  • Delivery margin released after successful settlement
```

> **Dynamic Information:** Delivery margin rates and collection timelines are subject to change via NSE Clearing circulars.

---

## 15. Additional Surveillance Margin (ASM)

### 15.1 Definition

**Additional Surveillance Margin (ASM)** is a special margin imposed by SEBI on securities that exhibit abnormal price movements or high volatility. It is designed to curb speculative activity and protect market integrity.

**Source:** SEBI circulars on ASM.

### 15.2 ASM Characteristics

| Characteristic | Description |
|----------------|-------------|
| **Trigger** | Abnormal price movement, high volatility, or low liquidity |
| **Rate** | Typically 100% of the normal margin (doubles the margin) |
| **Applicable To** | Specific securities identified by SEBI |
| **Duration** | Until the security is removed from the ASM list |
| **Purpose** | Curb speculation, protect investors |

### 15.3 ASM Implementation

```
ASM Implementation:

1. SEBI identifies securities with abnormal price/volume movements
2. NSE places these securities under ASM
3. Margin requirement for these securities is increased
   (typically 100% additional margin)
4. Position limits may also be reduced
5. Security is removed from ASM when conditions normalise
```

> **Dynamic Information:** The list of securities under ASM changes periodically. Verify the current list from official NSE/SEBI sources.

---

## 16. Special Margin

### 16.1 Definition

**Special Margin** is an additional margin that may be imposed by NSE Clearing or SEBI during periods of exceptional market volatility or for specific securities that pose elevated risk.

**Source:** NSE Clearing risk management documentation.

### 16.2 When Special Margin is Applied

| Scenario | Description |
|----------|-------------|
| **Extreme Volatility** | During periods of market stress (e.g., COVID-19) |
| **Concentrated Positions** | When a member has excessive concentration in a security |
| **Regulatory Action** | When SEBI mandates additional margins for specific securities |
| **Corporate Events** | Ahead of significant corporate actions (mergers, delistings) |

### 16.3 Special Margin vs. ASM

| Aspect | Special Margin | ASM |
|--------|---------------|-----|
| **Trigger** | Market-wide or member-specific | Security-specific |
| **Duration** | Temporary | Until conditions normalise |
| **Rate** | Determined by NSE Clearing/SEBI | Typically 100% |
| **Purpose** | Address specific risk events | Curb abnormal speculation |

---

## 17. Portfolio Margin (Conceptual)

### 17.1 Definition

**Portfolio Margin** is the concept of calculating margin requirements based on the overall risk of a portfolio rather than on individual positions in isolation. SPAN is a form of portfolio margining that recognises offsets and hedges within a portfolio.

**Source:** NSE Clearing SPAN documentation.

### 17.2 How Portfolio Margin Works

```
Portfolio Margin Concept:

Without Portfolio Margin (Position-by-Position):
  Position 1: Long 1 Nifty Futures → Margin = ₹50,000
  Position 2: Short 1 Nifty Futures → Margin = ₹50,000
  Total Margin = ₹1,00,000

With Portfolio Margin (SPAN):
  Position 1: Long 1 Nifty Futures
  Position 2: Short 1 Nifty Futures
  Net Risk: Zero (positions offset)
  SPAN Margin = ₹0 (or minimum charge)

Result: Portfolio margin recognises that the combined position
has lower risk than the sum of individual positions.
```

### 17.3 Benefits of Portfolio Margining

| Benefit | Description |
|---------|-------------|
| **Capital Efficiency** | Lower margin for hedged portfolios |
| **Risk Accuracy** | Margin reflects actual portfolio risk |
| **Offset Recognition** | Hedges and spreads reduce margin |
| **Encourages Hedging** | Lower margin cost for hedged positions |

---

## 18. Cross Margining (Conceptual)

### 18.1 Definition

**Cross Margining** is a risk management technique that allows margin requirements to be calculated across related products traded on different exchanges or clearing corporations. It recognises that positions in correlated products can offset each other.

**Source:** NSE Clearing risk management documentation.

### 18.2 Cross Margining Benefits

| Benefit | Description |
|---------|-------------|
| **Capital Efficiency** | Lower overall margin for correlated positions |
| **Risk Reduction** | Recognises natural hedges across products |
| **Cost Savings** | Reduces the cost of maintaining offsetting positions |

### 18.3 Cross Margining in India

In the Indian context, cross margining is primarily applicable between:

- **Index Futures and Index Options**: Offsetting positions in Nifty futures and Nifty options may receive cross-margin benefits.
- **Stock Futures and Stock Options**: Similar offsets for stock derivatives.

> **Note:** Cross margining benefits are subject to NSE Clearing's rules and may require specific account structures.

---

## 19. Margin Collection Workflow

### 19.1 Collection Process

```mermaid
graph TD
    A[NSE Clearing Calculates Margin] --> B[Margin Requirement Sent to CM]
    B --> C{CM Has Sufficient Balance?}
    C -->|Yes| D[Margin Debited from CM Account]
    C -->|No| E[Margin Call Issued]
    E --> F[CM Deposits Additional Margin]
    F --> D
    D --> G[Margin Held by NSE Clearing]
    G --> H[Position Monitoring Continues]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#fce4ec
    style G fill:#f3e5f5
    style H fill:#f3e5f5
```

### 19.2 Collection Timeline

| Time | Activity |
|------|----------|
| **Pre-Trade** | Initial margin must be available before trade execution |
| **Intraday** | Peak margin monitored; additional margin may be called |
| **End of Day (EOD)** | SPAN margin recalculated; MTM settled |
| **T+1 Morning** | Any shortfall from EOD must be covered |

### 19.3 Acceptable Forms of Margin

| Form | Description | Applicability |
|------|-------------|---------------|
| **Cash** | Direct cash deposit | All margin types |
| **Bank Guarantee** | Guarantee from a bank | Initial margin (limited) |
| **Securities** | Approved securities in demat form | Initial margin (limited) |
| **Fixed Deposits** | Bank fixed deposits | Initial margin (limited) |

**Source:** NSE Clearing margin acceptance policy.

---

## 20. Margin Reporting

### 20.1 Reports Generated

NSE Clearing generates various margin reports for clearing members and regulators:

| Report | Content | Frequency |
|--------|---------|-----------|
| **Margin Statement** | Detailed margin requirements by position | Daily |
| **SPAN Margin File** | SPAN margin calculation details | Daily |
| **MTM Statement** | Daily MTM settlement details | Daily |
| **Peak Margin Report** | Intraday peak margin measurements | Daily |
| **Margin Shortfall Report** | Any margin shortfalls and penalties | Daily |
| **Risk Report** | Portfolio risk metrics | Daily |

**Source:** NSE Clearing reporting documentation.

### 20.2 Margin Data Availability

| Data | Source | Availability |
|------|--------|--------------|
| **Current Margin Rates** | NSE Clearing | Real-time to members |
| **Historical Margins** | NSE Clearing | End of day |
| **SPAN Parameters** | NSE Clearing | Updated periodically |
| **Margin Reports** | NSE Clearing Member Portal | Daily |

---

## 21. Margin Calls

### 21.1 Definition

A **Margin Call** is a demand by the clearing corporation (or broker) for additional funds to cover a margin shortfall. It occurs when the margin deposited is insufficient to cover the current margin requirement.

**Source:** NSE Clearing risk management documentation.

### 21.2 When Margin Calls Occur

| Scenario | Description |
|----------|-------------|
| **Adverse Price Movement** | Position moves against the trader, increasing margin requirement |
| **Increased Volatility** | SPAN parameters increase due to higher volatility |
| **New Position Added** | Additional positions increase total margin requirement |
| **Expiry Approaching** | Delivery margin may be added for physical settlement |
| **Regulatory Change** | SEBI increases margin requirements |

### 21.3 Margin Call Process

```
Margin Call Process:

1. Shortfall Identified
   NSE Clearing detects that margin deposit < margin requirement

2. Notification
   Clearing member is notified of the shortfall

3. Deadline
   Additional margin must be deposited by the specified deadline
   (typically within 1–2 hours for intraday calls)

4. Compliance
   If margin is deposited: Normal trading continues
   If margin is NOT deposited: Position liquidation begins
```

### 21.4 Consequences of Unmet Margin Calls

| Consequence | Description |
|-------------|-------------|
| **Position Liquidation** | Open positions are closed by the broker/clearing member |
| **Trading Suspension** | Further trading may be prohibited |
| **Penalties** | Late payment fees and penalties |
| **Default Declaration** | Member may be declared in default |

---

## 22. Margin Shortfall

### 22.1 Definition

A **Margin Shortfall** occurs when the margin deposited by a clearing member is less than the margin required by NSE Clearing for the member's open positions.

**Source:** NSE Clearing risk management documentation.

### 22.2 Types of Shortfall

| Shortfall Type | Description |
|----------------|-------------|
| **Initial Margin Shortfall** | Upfront margin deposit is insufficient |
| **MTM Shortfall** | Daily losses exceed available balance |
| **Peak Margin Shortfall** | Intraday margin requirement exceeds deposit |
| **Delivery Margin Shortfall** | Additional margin for physical delivery not deposited |

### 22.3 Shortfall Resolution

```
Shortfall Resolution Process:

1. Shortfall Amount Determined
    ↓
2. Notification to Clearing Member
    ↓
3. Deadline for Payment
    ↓
4. If Paid: Normal operations resume
    ↓
5. If Not Paid:
   a. Position liquidation begins
   b. Penalties imposed
   c. Member may be declared defaulter
   d. Default waterfall activated if needed
```

---

## 23. Margin Penalties

### 23.1 Definition

**Margin Penalties** are financial charges imposed on clearing members who fail to deposit margin on time or maintain adequate margin levels.

**Source:** NSE Clearing circulars on penalties.

### 23.2 Types of Penalties

| Penalty Type | Description |
|--------------|-------------|
| **Late Payment Fee** | Interest charged on delayed margin payments |
| **Shortfall Penalty** | Fixed penalty for margin shortfall |
| **Peak Margin Violation** | Penalty for not maintaining peak margin |
| **Repeated Offence** | Higher penalties for repeated violations |

> **Dynamic Information:** Penalty rates and structures are subject to change via NSE Clearing circulars. Verify current penalties from official sources.

---

## 24. Corporate Action Impact on Margin

### 24.1 Overview

Corporate actions on underlying stocks can affect margin requirements for derivative positions. The margin framework adjusts to reflect the changed risk profile of the underlying.

**Source:** NSE Clearing corporate action documentation.

### 24.2 Impact by Corporate Action Type

| Corporate Action | Margin Impact |
|------------------|---------------|
| **Stock Split** | Margin adjusted proportionally (contract value unchanged) |
| **Bonus Issue** | Margin adjusted proportionally |
| **Merger** | Margin recalculated based on new underlying |
| **Dividend** | Minor impact (strike adjustment for options) |
| **Delisting** | Margin may increase significantly; early settlement possible |

### 24.3 Margin Adjustment Example

```
Corporate Action — Stock Split (2:1):

Before Split:
  Stock Futures: Lot Size = 1,000, Price = ₹3,000
  Contract Value = ₹30,00,000
  Margin (10%) = ₹3,00,000

After Split:
  Adjusted Lot Size = 2,000
  Adjusted Price = ₹1,500
  Contract Value = ₹30,00,000 (unchanged)
  Margin (10%) = ₹3,00,000 (unchanged)

Result: Margin remains the same because contract value is unchanged.
```

---

## 25. Settlement vs. Margin Relationship

### 25.1 Overview

Settlement and margin are closely linked in the derivatives market. Settlement activities directly affect margin requirements, and margin ensures that settlement can occur.

### 25.2 Relationship Diagram

```mermaid
graph TD
    A[Open Position] --> B[Margin Required]
    B --> C[Daily MTM Settlement]
    C --> D{Margin Adequate?}
    D -->|Yes| E[Position Maintained]
    D -->|No| F[Margin Call]
    F --> G[Additional Margin]
    G --> E
    E --> H[Expiry / Position Close]
    H --> I[Final Settlement]
    I --> J[Margin Released]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#fce4ec
    style G fill:#fce4ec
    style H fill:#e1f5fe
    style I fill:#e1f5fe
    style J fill:#e1f5fe
```

### 25.3 Key Relationships

| Relationship | Description |
|--------------|-------------|
| **MTM Settlement → Margin** | Daily MTM losses reduce available margin; may trigger margin calls |
| **Final Settlement → Margin** | After final settlement, margin is released |
| **Delivery → Margin** | Physical delivery requires delivery margin |
| **Margin → Settlement** | Adequate margin ensures settlement can occur |

---

## 26. Margin During Expiry

### 26.1 Overview

Margin requirements change as contracts approach expiry. The risk profile of near-expiry contracts differs from far-month contracts, and the margin framework adjusts accordingly.

**Source:** NSE Clearing risk management documentation.

### 26.2 Expiry Week Margin Changes

| Day | Margin Change | Reason |
|-----|---------------|--------|
| **T-5 to T-3** | Normal margin | Standard risk |
| **T-2** | May increase slightly | Higher gamma for options |
| **T-1** | Increased for physical delivery | Delivery margin added for stock derivatives |
| **Expiry Day** | Maximum margin | Final settlement risk |
| **T+1** | Margin released | After successful settlement |

### 26.3 Expiry and Options Margin

For options near expiry:

- **ATM options**: Very high gamma → large delta changes → higher margin for short options.
- **OTM options**: Low premium → low margin (but may become ITM).
- **ITM options**: High intrinsic value → higher margin for short positions.

---

## 27. Margin for Futures

### 27.1 Overview

Futures positions require both initial margin (SPAN + ELM) and daily MTM settlement. The margin is calculated based on the contract value and the risk parameters of the underlying.

**Source:** NSE Clearing margin documentation.

### 27.2 Futures Margin Components

```
Futures Margin = SPAN Margin + ELM + MTM Settlement

SPAN Margin:
  • Based on price scan range (typically 6–10% of contract value)
  • Scenario-based risk assessment
  • Portfolio offsets recognised

ELM (Exposure Margin):
  • Fixed percentage of contract value (typically 3–5%)
  • Not reduced by hedges

MTM Settlement:
  • Daily settlement of profit/loss
  • Not a pre-funded margin; settled from available balance
```

### 27.3 Futures Margin Example

```
Nifty 50 Futures Margin Example:

Contract: Nifty 50 Futures (1 lot = 25 units)
Futures Price: 24,500
Contract Value: 24,500 × 25 = ₹6,12,500

SPAN Margin (8%): ₹49,000
ELM (3%): ₹18,375
Total Initial Margin: ₹67,375

Leverage: ₹6,12,500 / ₹67,375 = ~9x
```

---

## 28. Margin for Options Buyers

### 28.1 Overview

**Option buyers** (long calls and long puts) have a unique margin treatment. Since the maximum loss for an option buyer is limited to the premium paid, no additional margin is required beyond the premium.

**Source:** NSE Clearing margin documentation.

### 28.2 Margin Requirement for Option Buyers

```
Option Buyer Margin:

Long Call / Long Put:
  Margin Required = Premium Paid (full amount)
  No additional initial margin or ELM

Reason: The buyer's maximum loss is the premium paid.
There is no further obligation beyond the premium.

Example:
  Buy 1 Nifty 50 Call Option (Strike 24,500)
  Premium = 100 points
  Lot Size = 25
  Total Premium = 100 × 25 = ₹2,500

  Margin Required = ₹2,500 (the premium itself)
  No additional margin
```

### 28.3 Important Note

While option buyers do not pay additional margin, they must have sufficient funds in their account to pay the premium. The premium is debited upfront when the trade is executed.

---

## 29. Margin for Options Sellers

### 29.1 Overview

**Option sellers** (short calls and short puts) have significant margin requirements because their potential loss is theoretically unlimited (for naked options). The margin for short options is calculated using SPAN, which considers the risk of adverse price movements.

**Source:** NSE Clearing margin documentation.

### 29.2 Options Seller Margin Components

```
Options Seller Margin = SPAN Margin + ELM + Net Option Premium

SPAN Margin:
  • Based on scenario analysis of the short option position
  • Higher for ATM options (high gamma)
  • Lower for deep OTM options (low risk of becoming ITM)

ELM (Exposure Margin):
  • Fixed percentage of contract value
  • Not reduced by hedges

Net Option Premium (NOP):
  • Premium received from selling the option
  • Held as margin by the clearing corporation
```

### 29.3 Options Seller Margin Example

```
Short Nifty 50 Call Option Margin Example:

Contract: Short 1 Nifty 50 Call (Strike 24,500)
Premium Received: 100 points
Lot Size: 25
Total Premium: ₹2,500

SPAN Margin: ₹35,000 (based on scenario analysis)
ELM (3% of contract value): ₹18,375
Net Option Premium: ₹2,500 (held as margin)

Total Margin Required: ₹35,000 + ₹18,375 = ₹53,375
(Plus the premium of ₹2,500 is also held)

Note: Margin for short options is significantly higher
than for long options because the risk is greater.
```

### 29.4 Margin Comparison: Buyer vs. Seller

| Aspect | Option Buyer | Option Seller |
|--------|-------------|---------------|
| **Maximum Loss** | Limited to premium | Potentially unlimited |
| **Margin Required** | Premium only | SPAN + ELM + Premium |
| **Margin Amount** | Low | High |
| **Risk Profile** | Defined risk | Open risk |

---

## 30. Margin Reduction Scenarios

### 30.1 When Margin Decreases

| Scenario | Reason |
|----------|--------|
| **Position Closed** | No open position → no margin required |
| **Hedge Added** | Offsetting position reduces portfolio risk |
| **Volatility Decreases** | Lower SPAN parameters → lower margin |
| **Expiry Passed** | Delivery margin released after settlement |
| **Price Moves Favorably** | For short options, OTM options require less margin |

### 30.2 Hedging and Margin Reduction

```
Hedging Reduces Margin:

Unhedged Position:
  Long 1 Nifty Futures: SPAN Margin = ₹49,000

Hedged Position:
  Long 1 Nifty Futures
  Short 1 Nifty Call Option (ATM)
  Combined SPAN Margin = Lower than individual sum
  (Because the short call partially offsets the long futures risk)
```

---

## 31. Margin Increase Scenarios

### 31.1 When Margin Increases

| Scenario | Reason |
|----------|--------|
| **Volatility Increases** | Higher SPAN parameters → higher margin |
| **Price Moves Against** | Short options become closer to ATM/ITM |
| **New Position Added** | More positions → more margin |
| **Expiry Approaching** | Delivery margin added for physical settlement |
| **Regulatory Change** | SEBI increases margin requirements |
| **ASM Imposed** | Additional surveillance margin applied |
| **Concentration Builds** | Higher margin for concentrated positions |

### 31.2 Volatility and Margin

```
Volatility Impact on Margin:

Low Volatility Environment:
  SPAN Price Scan Range: 6%
  SPAN Margin: Lower

High Volatility Environment:
  SPAN Price Scan Range: 10%
  SPAN Margin: Higher

Example:
  Normal Volatility: SPAN Margin = ₹49,000
  High Volatility: SPAN Margin = ₹75,000
  Increase: ₹26,000 (53% higher)
```

---

## 32. Practical Trading Implications

### 32.1 Capital Planning

| Implication | Action Required |
|-------------|----------------|
| **Margin blocks capital** | Factor margin into overall capital allocation |
| **Margin changes daily** | Monitor margin requirements regularly |
| **Peak margin requirement** | Ensure sufficient funds for intraday peaks |
| **Leverage management** | Higher margin = lower leverage |

### 32.2 Strategy Selection

| Strategy | Margin Consideration |
|----------|---------------------|
| **Futures Trading** | Moderate margin; daily MTM |
| **Option Buying** | Low margin (premium only) |
| **Option Selling** | High margin; significant capital required |
| **Spreads** | Lower margin than naked positions (portfolio offset) |
| **Iron Condor** | Defined risk; margin based on spread width |

### 32.3 Expiry Management

| Consideration | Description |
|---------------|-------------|
| **Margin increases near expiry** | Plan for higher margin requirements |
| **Delivery margin for stocks** | Additional margin for physical settlement |
| **Close before expiry** | Avoid delivery margin by closing positions |
| **Rollover costs** | Factor in margin requirements for new series |

### 32.4 Risk Management

| Practice | Description |
|----------|-------------|
| **Monitor margin utilisation** | Track used vs. available margin |
| **Maintain buffer** | Keep additional funds for margin calls |
| **Understand SPAN changes** | Be aware of factors that affect SPAN parameters |
| **Plan for volatility** | Higher volatility = higher margin |

---

## 33. Common Misconceptions

### 33.1 Myth: Margin is a Cost

| Claim | Fact |
|-------|------|
| "Margin is an expense that I lose." | **False.** Margin is a refundable deposit. It is returned when the position is closed (minus any losses). It is not a cost like brokerage or STT. |

### 33.2 Myth: Option Buyers Don't Need Margin

| Claim | Fact |
|-------|------|
| "Option buyers don't need to pay any margin." | **Partially true.** Option buyers do not pay additional margin beyond the premium, but they must have sufficient funds to pay the premium upfront. The premium itself acts as the margin. |

### 33.3 Myth: Margin is the Same for All Traders

| Claim | Fact |
|-------|------|
| "All traders pay the same margin percentage." | **False.** Margin depends on the specific position, portfolio composition, and risk. Hedged portfolios pay lower margin than unhedged ones. Different brokers may also have different margin policies. |

### 33.4 Myth: Margin Never Changes

| Claim | Fact |
|-------|------|
| "Once I deposit margin, it stays the same." | **False.** Margin requirements change daily based on price movements, volatility, and position changes. MTM settlement also affects the available margin balance. |

### 33.5 Myth: Higher Margin Means Higher Risk

| Claim | Fact |
|-------|------|
| "Higher margin means the trade is riskier." | **True.** Higher margin requirements reflect higher perceived risk. The SPAN framework calculates higher margin for positions with greater potential loss. |

### 33.6 Myth: Margin is Only for Derivatives

| Claim | Fact |
|-------|------|
| "Margin is only required for F&O trading." | **False.** Margin is also required for intraday trading in the cash equity segment (though the rules differ). Margin requirements apply to any leveraged trading. |

---

## 34. Best Practices

### 34.1 Before Trading

| Practice | Description |
|----------|-------------|
| **Understand Margin Requirements** | Know the margin for each instrument before trading |
| **Check SPAN Parameters** | Be aware of current SPAN rates for your instruments |
| **Plan Capital Allocation** | Ensure sufficient capital for margin requirements |
| **Factor in MTM** | Have additional funds for potential MTM losses |

### 34.2 During Trading

| Practice | Description |
|----------|-------------|
| **Monitor Margin Utilisation** | Track used vs. available margin in real-time |
| **Maintain Buffer** | Keep at least 20–30% additional margin capacity |
| **Avoid Over-leverage** | Do not use maximum available margin |
| **Track Peak Margin** | Be aware of intraday peak margin requirements |

### 34.3 Risk Management

| Practice | Description |
|----------|-------------|
| **Use Hedged Strategies** | Spreads and hedges reduce margin requirements |
| **Monitor Volatility** | Higher volatility increases margin |
| **Plan for Expiry** | Margin increases near expiry; plan accordingly |
| **Understand Margin Calls** | Have a plan for margin calls before they happen |

### 34.4 Regulatory Compliance

| Practice | Description |
|----------|-------------|
| **Maintain Peak Margin** | Ensure compliance with peak margin requirements |
| **Monitor Circulars** | Stay updated on margin rule changes |
| **Report Accurately** | Ensure accurate position reporting to broker |

---

## 35. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of margin understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **Margin** | Financial guarantee deposited to cover potential losses |
| 2 | **Initial Margin** | Upfront deposit required to open a position |
| 3 | **SPAN Margin** | Risk-based margin using scenario analysis |
| 4 | **Exposure Margin (ELM)** | Additional margin for extreme market moves |
| 5 | **MTM Margin** | Daily settlement of futures profits/losses |
| 6 | **Peak Margin** | Highest intraday margin requirement |
| 7 | **Delivery Margin** | Additional margin for physically settled contracts |
| 8 | **ASM** | Additional Surveillance Margin for abnormal securities |
| 9 | **Special Margin** | Temporary margin for exceptional conditions |
| 10 | **Margin Call** | Demand for additional margin |
| 11 | **Margin Shortfall** | Insufficient margin deposit |
| 12 | **Margin Penalty** | Charge for margin non-compliance |
| 13 | **Portfolio Margin** | Margin based on overall portfolio risk |
| 14 | **Cross Margining** | Margin offsets across related products |
| 15 | **SPAN** | Standard Portfolio Analysis of Risk |
| 16 | **Price Scan Range** | Expected daily price movement used in SPAN |
| 17 | **Volatility Scan Range** | Expected IV change used in SPAN |
| 18 | **Net Option Premium** | Premium held as margin for short options |
| 19 | **Margin Release** | Return of margin after position closure |
| 20 | **Leverage** | Ratio of contract value to margin |
| 21 | **Margin as Risk Buffer** | Margin absorbs losses before CCP is affected |
| 22 | **Margin and Settlement** | Margin ensures settlement can occur |
| 23 | **Margin and Volatility** | Higher volatility → higher margin |
| 24 | **Margin and Expiry** | Margin changes as expiry approaches |
| 25 | **Margin for Futures** | SPAN + ELM + MTM |
| 26 | **Margin for Option Buyers** | Premium only |
| 27 | **Margin for Option Sellers** | SPAN + ELM + Premium |
| 28 | **Margin Reduction** | Hedging reduces margin |
| 29 | **Margin Increase** | Volatility, new positions, expiry increase margin |
| 30 | **Default Waterfall** | Margin is the first layer of default protection |

---

## 36. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 36.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **SPAN Price Scan Range** | Periodic (NSE Clearing) | NSE Clearing SPAN documentation |
| **SPAN Volatility Scan Range** | Periodic (NSE Clearing) | NSE Clearing SPAN documentation |
| **ELM Rates** | Periodic (SEBI circular) | SEBI Circulars |
| **Peak Margin Percentage** | Periodic (SEBI circular) | SEBI Circulars |
| **ASM Security List** | Periodic (SEBI/NSE) | NSE / SEBI Circulars |
| **Special Margin Rates** | As needed | NSE Clearing Circulars |
| **Delivery Margin Rates** | Periodic | NSE Clearing Circulars |
| **Margin Penalty Rates** | Periodic | NSE Clearing Circulars |
| **Acceptable Collateral** | Periodic | NSE Clearing Circulars |
| **Position Limits** | Periodic (SEBI circular) | SEBI Circulars |
| **Cross Margining Rules** | Periodic | NSE Clearing Circulars |

### 36.2 Instructions for Verification

1. **Current SPAN Parameters**: Check NSE Clearing SPAN documentation at [https://www.nseclearing.in/risk-management/span](https://www.nseclearing.in/risk-management/span).
2. **ELM Rates**: Verify from SEBI circulars at [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/).
3. **Peak Margin Rules**: Check SEBI circulars for current peak margin requirements.
4. **ASM List**: Visit NSE website for the current list of securities under ASM.
5. **Margin Reports**: Available at [https://www.nseindia.com/market-data/margins](https://www.nseindia.com/market-data/margins).
6. **NSE Clearing Circulars**: Visit [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars).

### 36.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **SPAN Parameters** | Updated based on market volatility and risk assessment |
| **ELM Rates** | SEBI may revise ELM rates during volatile periods |
| **Peak Margin** | SEBI may change peak margin collection requirements |
| **ASM Framework** | SEBI may revise ASM criteria and margin rates |
| **Margin Penalties** | NSE Clearing may revise penalty structures |
| **Cross Margining** | Rules may be expanded to include more products |

---

## 37. Official Resources

### 37.1 NSE Clearing Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Clearing — Risk Management** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) | Risk management framework |
| **NSE Clearing — Equity Derivatives** | [https://www.nseclearing.in/risk-management/equity-derivatives](https://www.nseclearing.in/risk-management/equity-derivatives) | Equity derivative margin methodology |
| **NSE Clearing — SPAN** | [https://www.nseclearing.in/risk-management/span](https://www.nseclearing.in/risk-management/span) | SPAN margin framework |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) | Clearing-related circulars |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) | Main website |

### 37.2 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Equity Derivatives** | [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives) | Equity derivatives product information |
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) | All exchange circulars |
| **NSE Margin Reports** | [https://www.nseindia.com/market-data/margins](https://www.nseindia.com/market-data/margins) | Margin data and reports |

### 37.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) | All SEBI circulars |
| **SEBI Regulations** | [https://www.sebi.gov.in/legal/regulations/](https://www.sebi.gov.in/legal/regulations/) | SEBI regulations |

---

## 38. Cross References

### 38.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism |
| **CONTRACT_SPECIFICATIONS.md** | `knowledge_base/indian_market/CONTRACT_SPECIFICATIONS.md` | Contract specifications, lot sizes |
| **MARKET_MICROSTRUCTURE.md** | `knowledge_base/indian_market/MARKET_MICROSTRUCTURE.md` | Order execution, clearing workflow |
| **SETTLEMENT.md** | `knowledge_base/indian_market/SETTLEMENT.md` | Settlement process, margin-settlement relationship |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, position tracking |
| **IMPLIED_VOLATILITY.md** | `knowledge_base/indian_market/IMPLIED_VOLATILITY.md` | IV analysis, volatility regimes |
| **OPTION_GREEKS.md** | `knowledge_base/indian_market/OPTION_GREEKS.md` | Greeks, risk measurement |
| **INDIA_VIX.md** | `knowledge_base/indian_market/INDIA_VIX.md` | India VIX, volatility index |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 38.2 Future Documents (Planned)

| Document | Path | Relevance |
|----------|------|-----------|
| **RISK_MANAGEMENT.md** | `knowledge_base/indian_market/RISK_MANAGEMENT.md` | Broader risk management framework |
| **POSITION_SIZING.md** | `knowledge_base/indian_market/POSITION_SIZING.md` | Position sizing based on margin |
| **ORDER_EXECUTION.md** | `knowledge_base/indian_market/ORDER_EXECUTION.md` | Order execution considering margin |
| **PORTFOLIO_RISK.md** | `knowledge_base/indian_market/PORTFOLIO_RISK.md` | Portfolio-level risk management |
| **DECISION_ENGINE.md** | `knowledge_base/indian_market/DECISION_ENGINE.md` | Decision engine incorporating margin |

### 38.3 Key Connections to Existing Concepts

| Existing Concept | Margin Context |
|-----------------|----------------|
| **NSE (MKT-001)** | NSE Clearing manages the margin framework |
| **Contract Specifications** | Lot size and contract value determine margin amounts |
| **Market Microstructure** | Clearing and margin are critical risk management processes |
| **Settlement** | MTM settlement affects margin; delivery margin for physical settlement |
| **Implied Volatility** | Higher IV increases SPAN margin requirements |
| **Greeks** | Gamma affects margin for short options near expiry |
| **India VIX** | Higher VIX → higher SPAN parameters → higher margin |
| **Open Interest** | OI levels affect position limits and margin concentration charges |

---

## 39. Knowledge Graph Relationships

| Source Node | Relationship | Target Node |
|-------------|--------------|-------------|
| Margin | protects | Clearing System |
| Margin | calculated_by | NSE Clearing Limited |
| Margin | required_for | Derivative Position |
| Margin | depends_on | Risk |
| Margin | changes_with | Volatility |
| Margin | linked_to | Settlement |
| Initial Margin | is_a | Margin |
| SPAN Margin | is_a | Initial Margin |
| Exposure Margin | is_a | Initial Margin |
| ELM | is_a | Exposure Margin |
| MTM Margin | is_a | Margin |
| Peak Margin | is_a | Margin |
| Delivery Margin | is_a | Margin |
| ASM | is_a | Special Margin |
| SPAN | calculates | SPAN Margin |
| SPAN | uses | Price Scan Range |
| SPAN | uses | Volatility Scan Range |
| Position | requires | Margin |
| Portfolio | consumes | Margin |
| Clearing Member | deposits | Margin |
| NSE Clearing Limited | collects | Margin |
| NSE Clearing Limited | manages | Default Waterfall |
| Default Waterfall | includes | Margin |
| Margin Call | triggered_by | Margin Shortfall |
| Margin Shortfall | causes | Position Liquidation |
| Margin Penalty | imposed_for | Margin Shortfall |
| Settlement | influences | Margin Requirement |
| Expiry | increases | Margin Requirement |
| Volatility | increases | SPAN Margin |
| Hedge | reduces | Margin Requirement |
| Option Buyer | pays | Premium Only |
| Option Seller | pays | SPAN + ELM + Premium |
| Futures Trader | pays | SPAN + ELM + MTM |
| Corporate Action | adjusts | Margin Requirement |

---

## 40. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Margin document.

### High Priority Keywords

```
margin, initial margin, span margin, exposure margin, extreme loss margin, elm,
mtm margin, mark to market, peak margin, delivery margin, additional surveillance margin,
asm, special margin, portfolio margin, cross margining,
margin calculation, margin collection, margin call, margin shortfall, margin penalty,
span, standard portfolio analysis of risk, price scan range, volatility scan range,
margin for futures, margin for options, margin for option buyers, margin for option sellers,
net option premium, margin requirement, margin deposit, margin release,
clearing margin, risk management margin, nse clearing margin,
margin and volatility, margin and expiry, margin and settlement,
margin lifecycle, margin workflow, margin reporting,
margin reduction, margin increase, margin buffer, margin leverage
```

### Medium Priority Keywords

```
nse margin, nse clearing margin, sebi margin rules, margin framework india,
equity derivatives margin, f&o margin, futures margin, options margin,
span margin calculation, span margin example, span methodology,
exposure margin rate, elm rate, elm calculation,
mtm settlement process, mtm calculation, daily mtm,
peak margin requirement, peak margin collection, peak margin percentage,
delivery margin stock futures, delivery margin expiry,
asm list securities, asm margin rate, additional surveillance margin,
special margin volatile markets, special margin concentrated positions,
margin call process, margin call deadline, margin call consequences,
margin shortfall resolution, margin penalty rates,
margin acceptable collateral, cash margin, bank guarantee margin,
margin and hedging, margin and spreads, margin and iron condor,
margin for intraday trading, margin for positional trading,
margin and leverage, margin and contract value,
margin changes volatility, margin changes expiry,
margin best practices, margin risk management
```

### Low Priority (Contextual)

```
margin for beginners, how margin works, why margin is required,
difference between initial and mtm margin,
span margin explained simply, exposure margin explained,
what happens on margin call, how to avoid margin call,
margin and trading strategy, margin and position sizing,
margin and portfolio risk, margin and capital allocation,
margin history india, sebi margin reforms,
span margin vs portfolio margin, cross margining benefits,
margin in volatile markets, margin during covid,
margin for option strategies, margin for option spreads,
margin calculator, margin simulation,
nse clearing margin reports, margin data analysis
```

### Semantic Search Terms

```
"what is margin in derivatives trading"
"how is span margin calculated"
"difference between initial margin and mtm margin"
"what is exposure margin or extreme loss margin"
"what is peak margin and how is it collected"
"margin requirement for option sellers"
"margin requirement for option buyers"
"why do margins increase in volatile markets"
"what happens if margin is not deposited"
"how does hedging reduce margin requirements"
"margin for stock futures at expiry"
"delivery margin for physical settlement"
"additional surveillance margin asm explained"
"nse clearing margin collection process"
"span margin scenario analysis"
"margin call process and consequences"
"margin penalty for shortfall"
"margin and leverage relationship"
"how to calculate margin for futures"
"sebi margin rules for equity derivatives"
```

### AI Tags

```
margin, initial-margin, span-margin, exposure-margin, elm, mtm-margin,
peak-margin, delivery-margin, asm, margin-call, margin-shortfall,
risk-management, clearing, nse-clearing, sebi, span, portfolio-margin
```

---

## 41. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | MARGIN-REF-v1.0 |
| **Title** | Margin — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Category** | Risk Management / Margin Framework |
| **Domain** | Derivatives / Clearing & Settlement / Risk Management |
| **Difficulty** | Intermediate |
| **Prerequisites** | Understanding of basic derivatives, contract specifications, settlement |
| **Primary Source** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) |
| **Supporting Sources** | [https://www.nseindia.com](https://www.nseindia.com) (NSE), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI) |
| **Source Authority** | NSE Clearing (primary); NSE (exchange); SEBI (regulator) |
| **Last Reviewed** | 2026-07-18 |
| **Review Cycle** | 6 months (or earlier when significant regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Risk Management / Margin / Clearing |
| **Stable Sections** | 1–9, 17–19, 25–30, 33–35, 37–46 |
| **Dynamic Sections** | 10–16, 20–24, 31–32, 36 |
| **Parent Documents** | NSE.md, CONTRACT_SPECIFICATIONS.md, SETTLEMENT.md |
| **Child Documents** | RISK_MANAGEMENT.md (future), POSITION_SIZING.md (future) |
| **Related Documents** | MARKET_MICROSTRUCTURE.md, OPTION_CHAIN.md, IMPLIED_VOLATILITY.md, OPTION_GREEKS.md |
| **Repository Path** | `knowledge_base/indian_market/MARGIN.md` |

---

## 42. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-18 | AI Trading KB | Initial creation. All sections populated from NSE Clearing, NSE, and SEBI official sources. |

---

## 43. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All margin rates, SPAN parameters, ELM rates, peak margin requirements, and regulatory rules are **subject to change** at any time via SEBI or NSE Clearing circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current margin requirements, SPAN parameters, and regulatory rules from the **official NSE Clearing website**, **NSE website**, and **SEBI website** before trading.
> 5. Derivative trading involves **substantial risk** and is not suitable for all investors. Margin requirements can change rapidly, and traders may be required to deposit additional funds on short notice.
> 6. Past performance is not indicative of future results. Margin requirements are risk-based and may increase during volatile market conditions.
> 7. Markets evolve. Dynamic information must always be verified from official NSE Clearing, NSE, and SEBI publications before making trading decisions.

---

## 44. Glossary

| Term | Definition |
|------|------------|
| **Additional Surveillance Margin (ASM)** | Special margin imposed on securities with abnormal price movements |
| **Central Counter-Party (CCP)** | Entity that interposes itself between buyers and sellers, guaranteeing settlement |
| **Cross Margining** | Margin offsets across related products traded on different exchanges |
| **Default Waterfall** | Hierarchy of financial resources used to cover losses if a member defaults |
| **Delivery Margin** | Additional margin collected for physically settled contracts near expiry |
| **Exposure Margin** | Additional margin for extreme market moves (same as ELM) |
| **Extreme Loss Margin (ELM)** | Additional margin for extreme but plausible market scenarios |
| **Initial Margin** | Upfront deposit required to open and maintain a derivative position |
| **Leverage** | Ratio of contract value to margin required |
| **Margin** | Financial guarantee deposited to cover potential losses |
| **Margin Call** | Demand for additional margin when deposited margin is insufficient |
| **Margin Penalty** | Financial charge for margin non-compliance |
| **Margin Shortfall** | Situation where deposited margin is less than required margin |
| **Mark-to-Market (MTM)** | Daily settlement of futures profits and losses |
| **Net Option Premium (NOP)** | Premium collected from short options, held as margin |
| **NSE Clearing Limited** | The central counter-party for all trades executed on NSE |
| **Peak Margin** | Highest margin requirement during a trading day |
| **Portfolio Margin** | Margin calculated based on overall portfolio risk |
| **Price Scan Range** | Expected daily price movement used in SPAN scenario analysis |
| **SPAN** | Standard Portfolio Analysis of Risk — margin calculation methodology |
| **SPAN Margin** | Risk-based margin calculated using scenario analysis |
| **Special Margin** | Temporary margin imposed during exceptional market conditions |
| **Volatility Scan Range** | Expected change in implied volatility used in SPAN |

---

## 45. FAQ

### 45.1 General Margin Questions

**Q: What is margin in derivatives trading?**

A: Margin is a financial guarantee deposited by traders to cover potential losses from adverse price movements. It is not a cost or payment — it is a refundable deposit that is returned when the position is closed.

**Q: Who calculates margin requirements?**

A: NSE Clearing Limited calculates margin requirements using the SPAN (Standard Portfolio Analysis of Risk) methodology. SEBI sets the regulatory framework for margin requirements.

**Q: Is margin the same for all instruments?**

A: No. Margin varies by instrument based on risk. Index derivatives typically have lower margin than stock derivatives. More volatile instruments have higher margin requirements.

### 45.2 Margin Types Questions

**Q: What is the difference between SPAN margin and ELM?**

A: SPAN margin covers potential losses under normal market conditions using scenario analysis. ELM (Extreme Loss Margin) is an additional fixed percentage to cover extreme but plausible market moves. Both are part of the initial margin.

**Q: What is peak margin?**

A: Peak margin is the highest margin requirement during a trading day, measured at multiple snapshots. SEBI mandates that a specified percentage of peak margin be collected upfront from clients.

**Q: What is delivery margin?**

A: Delivery margin is additional margin collected for physically settled stock derivatives as expiry approaches. It ensures that the clearing member has sufficient funds or securities to meet delivery obligations.

### 45.3 Margin for Different Positions

**Q: How much margin do option buyers need?**

A: Option buyers only need to pay the premium. No additional margin is required because the maximum loss is limited to the premium paid.

**Q: Why do option sellers need higher margin?**

A: Option sellers have potentially unlimited risk (for naked options). The margin covers the cost of buying back the option if the market moves against the position. SPAN calculates the worst-case loss across multiple scenarios.

**Q: Do futures and options have the same margin requirements?**

A: No. Futures require SPAN margin + ELM + daily MTM settlement. Option sellers require SPAN margin + ELM + Net Option Premium. Option buyers only pay the premium.

### 45.4 Margin Changes Questions

**Q: Why do margins increase during volatile markets?**

A: Higher volatility increases the SPAN price scan range and volatility scan range, which increases the calculated worst-case loss. This results in higher margin requirements.

**Q: Can margin requirements change during the day?**

A: Yes. Margin requirements are recalculated in real-time as prices move. Peak margin is measured at multiple points during the day to capture intraday risk.

**Q: What happens to margin when I add a hedge?**

A: Adding a hedge typically reduces the overall margin requirement because the SPAN framework recognises offsets. A hedged portfolio has lower risk than an unhedged one.

### 45.5 Margin Calls and Shortfall

**Q: What happens if I don't have enough margin?**

A: A margin call is issued. You must deposit additional margin by the specified deadline. If you fail to do so, your positions may be liquidated, and penalties may be imposed.

**Q: How quickly do I need to meet a margin call?**

A: The deadline depends on the type of margin call. Intraday margin calls typically require payment within 1–2 hours. End-of-day shortfalls must be covered by the next morning.

**Q: What are the penalties for margin shortfall?**

A: Penalties include late payment fees, fixed shortfall penalties, and higher penalties for repeated violations. In severe cases, the member may be declared in default.

### 45.6 Practical Questions

**Q: Can I use securities as margin?**

A: Yes. NSE Clearing accepts certain forms of collateral including cash, bank guarantees, approved securities, and fixed deposits. However, cash is the most commonly used form.

**Q: How can I reduce my margin requirement?**

A: You can reduce margin by using hedged strategies (spreads, iron condors), closing positions, or trading less volatile instruments. Adding offsetting positions reduces portfolio risk and margin.

**Q: Is margin returned after I close my position?**

A: Yes. Margin is released after the position is closed and settled. For futures, the final MTM is settled, and the remaining margin is returned. For options, the premium is retained (if the option was bought) or released (if the option was sold and expired worthless).

---

## 46. Appendix: Official Resource Links

| Resource | URL |
|----------|-----|
| **NSE Clearing — Risk Management** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) |
| **NSE Clearing — Equity Derivatives** | [https://www.nseclearing.in/risk-management/equity-derivatives](https://www.nseclearing.in/risk-management/equity-derivatives) |
| **NSE Clearing — SPAN** | [https://www.nseclearing.in/risk-management/span](https://www.nseclearing.in/risk-management/span) |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) |
| **NSE Equity Derivatives** | [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives) |
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) |
| **NSE Margin Reports** | [https://www.nseindia.com/market-data/margins](https://www.nseindia.com/market-data/margins) |
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) |
| **SEBI Regulations** | [https://www.sebi.gov.in/legal/regulations/](https://www.sebi.gov.in/legal/regulations/) |

---

> _End of MARGIN.md — Margin Reference Document_