---
title: Risk Management
category: Indian Market
domain: Equity Derivatives
version: 1.0
status: Production
source_priority:
  - NSE Clearing
  - NSE
  - SEBI
stable_sections:
  - Risk Framework
  - Risk Types
  - Risk Concepts
dynamic_sections:
  - Position Limits
  - Regulatory Updates
  - Surveillance Rules
last_reviewed: 2026-07-18
authoritative_sources:
  - https://www.nseclearing.in/risk-management
  - https://www.nseclearing.in/risk-management/default-waterfall
  - https://www.nseindia.com/products-services/equity-derivatives
  - https://www.sebi.gov.in/legal/circulars/
---

# Risk Management — Reference Document

> **Purpose:** Authoritative reference on the risk management framework for the Indian Equity Derivatives Market — covering exchange-level and portfolio-level risk, clearing corporation safeguards, surveillance mechanisms, and regulatory risk controls — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) (official NSE Clearing Risk Management)
> **Supporting Sources:** [https://www.nseindia.com](https://www.nseindia.com) (NSE), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-18

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Purpose of Risk Management](#2-purpose-of-risk-management)
3. [Risk Management Framework](#3-risk-management-framework)
4. [Risk Governance](#4-risk-governance)
5. [Market Risk](#5-market-risk)
6. [Price Risk](#6-price-risk)
7. [Volatility Risk](#7-volatility-risk)
8. [Liquidity Risk](#8-liquidity-risk)
9. [Counterparty Risk](#9-counterparty-risk)
10. [Settlement Risk](#10-settlement-risk)
11. [Operational Risk](#11-operational-risk)
12. [Regulatory Risk](#12-regulatory-risk)
13. [Systemic Risk](#13-systemic-risk)
14. [Concentration Risk](#14-concentration-risk)
15. [Gap Risk](#15-gap-risk)
16. [Tail Risk](#16-tail-risk)
17. [Event Risk](#17-event-risk)
18. [Correlation Risk](#18-correlation-risk)
19. [Portfolio Risk](#19-portfolio-risk)
20. [Position Risk](#20-position-risk)
21. [Position Limits](#21-position-limits)
22. [Exposure Monitoring](#22-exposure-monitoring)
23. [Stress Testing](#23-stress-testing)
24. [Scenario Analysis](#24-scenario-analysis)
25. [Risk Controls](#25-risk-controls)
26. [Clearing Corporation Risk Controls](#26-clearing-corporation-risk-controls)
27. [Exchange Surveillance](#27-exchange-surveillance)
28. [Default Waterfall](#28-default-waterfall)
29. [Risk Monitoring](#29-risk-monitoring)
30. [Risk Reporting](#30-risk-reporting)
31. [Risk Escalation](#31-risk-escalation)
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

## 1. Introduction

| Field | Value |
|-------|-------|
| **Full Name** | Risk Management Framework for Equity Derivatives |
| **Domain** | Financial Market Risk / Clearing & Settlement |
| **Primary Clearing Corporation** | NSE Clearing Limited (formerly NSCCL) |
| **Regulator** | Securities and Exchange Board of India (SEBI) |
| **Primary Exchange** | National Stock Exchange of India (NSE) |
| **Risk Framework** | Multi-layered (Exchange → Clearing → Member → Client) |
| **Core Principle** | Risk is managed at the source, monitored in real-time, and mitigated through multiple defence layers |

**Risk Management** in the context of the Indian equity derivatives market refers to the comprehensive framework of rules, processes, systems, and financial safeguards designed to identify, measure, monitor, and mitigate the various risks that arise from trading, clearing, and settling derivative contracts.

The risk management framework operates at multiple levels:

- **Exchange Level**: NSE manages trading risks through price bands, circuit breakers, and surveillance.
- **Clearing Level**: NSE Clearing Limited manages counter-party risk through margining, the default waterfall, and real-time monitoring.
- **Member Level**: Clearing and trading members manage their own and their clients' risks.
- **Regulatory Level**: SEBI sets the overarching risk management framework.

**Source:** NSE Clearing risk management documentation.

### Importance of Risk Management

| Aspect | Significance |
|--------|-------------|
| **Market Integrity** | Ensures fair and orderly markets |
| **Default Prevention** | Prevents member defaults from cascading |
| **Systemic Safety** | Protects the broader financial system |
| **Investor Protection** | Safeguards client assets and positions |
| **Regulatory Compliance** | Ensures adherence to SEBI regulations |

---

## 2. Purpose of Risk Management

### 2.1 Why Risk Management Exists

Risk management exists because derivative trading involves leverage, future obligations, and interconnected counter-parties. Without a robust risk management framework, a single default could cascade through the system, causing widespread financial disruption.

### 2.2 Key Objectives

| Objective | Description |
|-----------|-------------|
| **Identify Risks** | Recognise and categorise all sources of risk in the trading ecosystem |
| **Measure Risks** | Quantify risk exposure using appropriate metrics and models |
| **Monitor Risks** | Continuously track risk levels in real-time |
| **Mitigate Risks** | Implement controls to reduce risk to acceptable levels |
| **Report Risks** | Provide transparent risk information to stakeholders and regulators |

### 2.3 Risk Management vs. Risk Avoidance

```
Risk Management vs. Risk Avoidance:

Risk Avoidance:
  • Do not trade derivatives → No derivative risk
  • Not practical for market participants

Risk Management:
  • Trade derivatives with appropriate controls
  • Measure and monitor risk continuously
  • Maintain capital buffers for adverse scenarios
  • Use hedging to reduce unwanted exposures
```

**Source:** NSE Clearing risk management documentation.

---

## 3. Risk Management Framework

### 3.1 Framework Overview

```mermaid
graph TD
    A[Risk Management Framework] --> B[Risk Identification]
    A --> C[Risk Measurement]
    A --> D[Risk Monitoring]
    A --> E[Risk Mitigation]
    A --> F[Risk Reporting]
    B --> G[Market Risk]
    B --> H[Credit Risk]
    B --> I[Liquidity Risk]
    B --> J[Operational Risk]
    C --> K[VaR / SPAN]
    C --> L[Stress Testing]
    C --> M[Exposure Limits]
    D --> N[Real-time Monitoring]
    D --> O[Position Tracking]
    D --> P[Margin Adequacy]
    E --> Q[Margining]
    E --> R[Position Limits]
    E --> S[Default Waterfall]
    F --> T[Regulatory Reports]
    F --> U[Internal Reports]
    style A fill:#e1f5fe,stroke:#01579b
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#fff3e0,stroke:#e65100
    style D fill:#fff3e0,stroke:#e65100
    style E fill:#fff3e0,stroke:#e65100
    style F fill:#fff3e0,stroke:#e65100
```

### 3.2 Framework Layers

| Layer | Description | Responsible Entity |
|-------|-------------|-------------------|
| **Regulatory Layer** | Sets rules, position limits, margin framework | SEBI |
| **Exchange Layer** | Trading rules, circuit breakers, surveillance | NSE |
| **Clearing Layer** | Margining, default waterfall, settlement guarantee | NSE Clearing |
| **Member Layer** | Client risk management, margin collection | Clearing/Trading Members |
| **Client Layer** | Position management, stop-losses, diversification | Investors |

**Source:** NSE Clearing risk management documentation.

---

## 4. Risk Governance

### 4.1 Governance Structure

```mermaid
graph TD
    A[SEBI - Regulator] --> B[NSE - Exchange]
    A --> C[NSE Clearing - CCP]
    B --> D[Risk Management Committee]
    C --> D
    D --> E[Clearing Members]
    D --> F[Trading Members]
    E --> G[Risk Policies]
    F --> G
    G --> H[Implementation]
    H --> I[Monitoring & Reporting]
    style A fill:#e1f5fe,stroke:#01579b
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#fff3e0,stroke:#e65100
    style D fill:#f3e5f5,stroke:#4a148c
    style E fill:#e8f5e9,stroke:#1b5e20
    style F fill:#e8f5e9,stroke:#1b5e20
```

### 4.2 Governance Responsibilities

| Entity | Risk Governance Role |
|--------|---------------------|
| **SEBI** | Sets regulatory risk framework; approves risk policies |
| **NSE** | Implements trading risk controls; operates surveillance |
| **NSE Clearing** | Manages clearing risk; operates default waterfall |
| **Risk Management Committee** | Oversees risk policies and framework |
| **Clearing Members** | Implement risk controls for their clients |
| **Trading Members** | Manage client risk; ensure margin compliance |

**Source:** NSE Clearing governance documentation.

---

## 5. Market Risk

### 5.1 Definition

**Market Risk** is the risk of losses arising from adverse movements in market prices, including changes in underlying asset prices, interest rates, volatility, and other market factors.

**Source:** NSE Clearing risk management documentation.

### 5.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of losses from adverse market price movements |
| **Source** | Changes in underlying prices, volatility, interest rates |
| **Primary Cause** | Market movements, economic events, news |
| **Managed By** | NSE Clearing (margining), Traders (hedging) |
| **Detection Method** | SPAN margin, MTM settlement, VaR |
| **Mitigation Method** | Initial margin, ELM, position limits, hedging |
| **Related Documents** | MARGIN.md, IMPLIED_VOLATILITY.md |
| **Stable/Dynamic** | Stable (concept), Dynamic (parameters) |

### 5.3 Market Risk Sub-Types

| Sub-Type | Description |
|----------|-------------|
| **Price Risk** | Risk of losses from changes in underlying asset prices |
| **Volatility Risk** | Risk of losses from changes in implied volatility |
| **Interest Rate Risk** | Risk of losses from changes in interest rates |
| **Basis Risk** | Risk of divergence between spot and futures prices |

### 5.4 Market Risk Example

```
Market Risk Example:

Scenario: Nifty 50 drops 5% in a single day

Impact:
  • Long futures positions: Significant losses
  • Short put options: Significant losses
  • Long call options: Premium erosion
  • Short futures positions: Gains

Mitigation:
  • SPAN margin covers expected losses (price scan range)
  • ELM covers extreme moves beyond scan range
  • Daily MTM settles losses before they accumulate
```

---

## 6. Price Risk

### 6.1 Definition

**Price Risk** is the risk of financial loss due to adverse movements in the price of the underlying asset. It is the most fundamental risk in derivatives trading.

**Source:** NSE risk management documentation.

### 6.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of loss from adverse price movements in the underlying |
| **Source** | Market supply and demand, news, economic data |
| **Primary Cause** | Directional price movement against position |
| **Managed By** | SPAN margin, stop-losses, hedging |
| **Detection Method** | Real-time P&L tracking, MTM settlement |
| **Mitigation Method** | Initial margin, position limits, delta hedging |
| **Related Documents** | MARGIN.md, OPTION_GREEKS.md |
| **Stable/Dynamic** | Stable |

### 6.3 Price Risk by Position Type

| Position | Price Risk | Direction |
|----------|------------|-----------|
| **Long Futures** | Price decline | Downside |
| **Short Futures** | Price increase | Upside |
| **Long Call** | Price decline or insufficient rise | Downside / Sideways |
| **Long Put** | Price increase or insufficient fall | Upside / Sideways |
| **Short Call** | Price increase | Upside |
| **Short Put** | Price decline | Downside |

---

## 7. Volatility Risk

### 7.1 Definition

**Volatility Risk** is the risk of financial loss due to adverse changes in implied volatility. It primarily affects option positions and is measured by Vega.

**Source:** IMPLIED_VOLATILITY.md, OPTION_GREEKS.md.

### 7.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of loss from changes in implied volatility |
| **Source** | Market uncertainty, events, fear/greed |
| **Primary Cause** | IV increase (short options), IV decrease (long options) |
| **Managed By** | Vega hedging, volatility trading strategies |
| **Detection Method** | Vega measurement, IV rank/percentile monitoring |
| **Mitigation Method** | Vega-neutral positioning, defined-risk strategies |
| **Related Documents** | IMPLIED_VOLATILITY.md, OPTION_GREEKS.md |
| **Stable/Dynamic** | Stable |

### 7.3 Volatility Risk by Position

| Position | Volatility Risk | IV Increase Impact | IV Decrease Impact |
|----------|----------------|-------------------|-------------------|
| **Long Option** | IV decrease | Loss | Gain |
| **Short Option** | IV increase | Loss | Gain |
| **Long Straddle** | IV decrease | Loss | Gain |
| **Short Straddle** | IV increase | Loss | Gain |

---

## 8. Liquidity Risk

### 8.1 Definition

**Liquidity Risk** is the risk that a trader cannot execute a trade at the desired price due to insufficient market depth or that a large position cannot be closed without significant price impact.

**Source:** MARKET_MICROSTRUCTURE.md.

### 8.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of inability to trade at fair price due to low market depth |
| **Source** | Low trading volume, wide bid-ask spreads, market stress |
| **Primary Cause** | Illiquid instruments, large order size, market disruption |
| **Managed By** | Order splitting, limit orders, execution algorithms |
| **Detection Method** | Bid-ask spread monitoring, market depth analysis |
| **Mitigation Method** | Trade liquid instruments, use limit orders, avoid illiquid expiries |
| **Related Documents** | MARKET_MICROSTRUCTURE.md |
| **Stable/Dynamic** | Stable |

### 8.3 Liquidity Risk by Instrument

| Instrument | Liquidity Level | Liquidity Risk |
|------------|----------------|----------------|
| **Nifty 50 Futures** | Very High | Very Low |
| **Nifty 50 Options (ATM)** | Very High | Very Low |
| **Bank Nifty Futures** | Very High | Very Low |
| **Stock Futures (Liquid)** | High | Low |
| **Stock Options (Illiquid)** | Low | High |
| **Far-month Contracts** | Low | High |

---

## 9. Counterparty Risk

### 9.1 Definition

**Counterparty Risk** (also called credit risk) is the risk that the other party to a trade defaults on its obligations before the trade is settled.

**Source:** NSE Clearing risk management documentation.

### 9.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk that a trading counter-party defaults on obligations |
| **Source** | Counter-party financial distress, default |
| **Primary Cause** | Member insolvency, settlement failure |
| **Managed By** | NSE Clearing (CCP), margining |
| **Detection Method** | Credit monitoring, margin shortfall detection |
| **Mitigation Method** | Trade novation, initial margin, default waterfall |
| **Related Documents** | SETTLEMENT.md, MARGIN.md |
| **Stable/Dynamic** | Stable |

### 9.3 How CCP Eliminates Counterparty Risk

```
Counterparty Risk Elimination:

Without CCP:
  Buyer ←—— Trade ——→ Seller
  (Buyer bears seller's default risk)
  (Seller bears buyer's default risk)

With CCP (NSE Clearing):
  Buyer ←—— Trade ——→ NSE Clearing ←—— Trade ——→ Seller
  (CCP is counterparty to both)
  (Original counterparty risk eliminated)
  (Replaced by CCP's settlement guarantee)
```

**Source:** NSE Clearing documentation.

---

## 10. Settlement Risk

### 10.1 Definition

**Settlement Risk** is the risk that one party fails to deliver funds or securities on the settlement date, causing the other party to not receive what they are owed.

**Source:** SETTLEMENT.md, NSE Clearing documentation.

### 10.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of failure in the settlement process |
| **Source** | Funds shortfall, securities shortfall, operational failure |
| **Primary Cause** | Member default, insufficient funds/shares |
| **Managed By** | NSE Clearing, delivery margin, auction process |
| **Detection Method** | Pay-in monitoring, shortfall detection |
| **Mitigation Method** | Delivery margin, auction process, default waterfall |
| **Related Documents** | SETTLEMENT.md, MARGIN.md |
| **Stable/Dynamic** | Stable |

### 10.3 Settlement Risk Mitigation

| Mitigation | Description |
|------------|-------------|
| **Delivery Margin** | Additional margin collected before physical settlement |
| **Auction Process** | Mechanism to cover failed deliveries |
| **CCP Guarantee** | NSE Clearing guarantees settlement |
| **Default Waterfall** | Financial resources to cover settlement failures |

---

## 11. Operational Risk

### 11.1 Definition

**Operational Risk** is the risk of loss resulting from inadequate or failed internal processes, people, systems, or external events.

**Source:** NSE operational risk management documentation.

### 11.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of loss from failed processes, systems, or human error |
| **Source** | System failures, human errors, fraud, external events |
| **Primary Cause** | Technology failure, processing errors, cyber attacks |
| **Managed By** | NSE, NSE Clearing, Members |
| **Detection Method** | System monitoring, audits, incident reporting |
| **Mitigation Method** | Redundant systems, disaster recovery, internal controls |
| **Related Documents** | MARKET_MICROSTRUCTURE.md |
| **Stable/Dynamic** | Stable |

### 11.3 Operational Risk Categories

| Category | Examples |
|----------|----------|
| **Technology Risk** | Trading system outage, network failure, data corruption |
| **Human Error** | Incorrect order entry, miscommunication |
| **Process Risk** | Failed reconciliation, settlement processing errors |
| **External Risk** | Natural disasters, cyber attacks, power outages |
| **Legal Risk** | Contract disputes, regulatory non-compliance |

---

## 12. Regulatory Risk

### 12.1 Definition

**Regulatory Risk** is the risk that changes in regulations or regulatory actions adversely affect a market participant's operations, positions, or profitability.

**Source:** SEBI regulations.

### 12.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of loss from regulatory changes or actions |
| **Source** | SEBI circulars, government policy changes |
| **Primary Cause** | New regulations, amended rules, enforcement actions |
| **Managed By** | Compliance departments, legal teams |
| **Detection Method** | Regulatory monitoring, circular tracking |
| **Mitigation Method** | Compliance frameworks, legal review, industry engagement |
| **Related Documents** | NSE.md |
| **Stable/Dynamic** | Dynamic |

### 12.3 Regulatory Risk Examples

| Example | Impact |
|---------|--------|
| **Lot Size Change** | Affects contract value and margin requirements |
| **Expiry Structure Change** | Affects trading strategies and rollover |
| **Margin Rule Change** | Affects capital requirements |
| **Position Limit Change** | Affects maximum position size |
| **New Reporting Requirement** | Affects operational processes |

---

## 13. Systemic Risk

### 13.1 Definition

**Systemic Risk** is the risk that the failure of a single market participant or a disruption in a market segment cascades through the financial system, causing widespread instability or collapse.

**Source:** NSE Clearing risk management documentation.

### 13.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of cascading failure through the financial system |
| **Source** | Interconnectedness of market participants |
| **Primary Cause** | Major member default, market crash, clearing failure |
| **Managed By** | SEBI, NSE Clearing, RBI |
| **Detection Method** | Systemic stress tests, cross-market monitoring |
| **Mitigation Method** | CCP framework, default waterfall, circuit breakers |
| **Related Documents** | NSE.md, MARKET_MICROSTRUCTURE.md |
| **Stable/Dynamic** | Stable |

### 13.3 Systemic Risk Protection

| Protection Layer | Description |
|-----------------|-------------|
| **CCP Novation** | Prevents cascading defaults by interposing the CCP |
| **Default Waterfall** | Multiple layers of financial resources |
| **Circuit Breakers** | Prevent panic selling/buying |
| **Position Limits** | Limit concentration and exposure |
| **Margin Framework** | Ensures adequate collateral for all positions |

---

## 14. Concentration Risk

### 14.1 Definition

**Concentration Risk** is the risk of loss arising from excessive exposure to a single asset, sector, or counter-party. It arises when a portfolio or clearing member has too large a position in a single instrument.

**Source:** NSE Clearing risk management documentation.

### 14.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk from excessive exposure to a single instrument or sector |
| **Source** | Large positions in few instruments |
| **Primary Cause** | Lack of diversification, large directional bets |
| **Managed By** | Position limits, diversification requirements |
| **Detection Method** | Concentration ratio monitoring, position reporting |
| **Mitigation Method** | Position limits, additional margin for concentrated positions |
| **Related Documents** | CONTRACT_SPECIFICATIONS.md |
| **Stable/Dynamic** | Stable (concept), Dynamic (limits) |

### 14.3 Concentration Risk Management

| Measure | Description |
|---------|-------------|
| **Market-wide Position Limits** | Maximum open interest per instrument across all members |
| **Client-level Position Limits** | Maximum position per client per instrument |
| **Concentration Margin** | Additional margin for large concentrated positions |
| **Diversification Requirements** | Encourages spreading risk across instruments |

---

## 15. Gap Risk

### 15.1 Definition

**Gap Risk** is the risk that the price of an asset moves sharply from one level to another without trading at intermediate prices, typically occurring between market close and open (overnight gap) or during circuit breaker halts.

**Source:** MARKET_MICROSTRUCTURE.md.

### 15.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of sharp price movement without intermediate prices |
| **Source** | Overnight news, earnings, global events |
| **Primary Cause** | Information released when market is closed |
| **Managed By** | SPAN margin (covers gap risk), stop-losses |
| **Detection Method** | Pre-open price discovery, gap analysis |
| **Mitigation Method** | ELM, circuit breakers, pre-open session |
| **Related Documents** | MARKET_MICROSTRUCTURE.md, MARGIN.md |
| **Stable/Dynamic** | Stable |

### 15.2 Gap Risk Example

```
Gap Risk Example:

Scenario: Company announces earnings after market close

Pre-Close: Stock at ₹1,000
Next Day Open: Stock at ₹900 (10% gap down)

Impact:
  • Long futures: 10% loss (gap cannot be avoided)
  • Short put options: Significant loss
  • Stop-loss orders: Not triggered (gap through stop price)

Mitigation:
  • ELM covers extreme moves
  • SPAN margin includes gap risk scenario
  • Pre-open session discovers fair price after gap
```

---

## 16. Tail Risk

### 16.1 Definition

**Tail Risk** is the risk of extreme market movements that occur with low probability but have severe financial consequences. These events are in the "tails" of the probability distribution.

**Source:** IMPLIED_VOLATILITY.md.

### 16.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of extreme, low-probability market events |
| **Source** | Black swan events, crises, crashes |
| **Primary Cause** | Unforeseen events, market dislocations |
| **Managed By** | ELM, stress testing, tail risk hedging |
| **Detection Method** | Stress testing, scenario analysis, IV skew monitoring |
| **Mitigation Method** | ELM, default waterfall, out-of-the-money put options |
| **Related Documents** | IMPLIED_VOLATILITY.md, MARGIN.md |
| **Stable/Dynamic** | Stable |

### 16.3 Tail Risk Mitigation

| Method | Description |
|--------|-------------|
| **Extreme Loss Margin (ELM)** | Additional margin for extreme moves |
| **Stress Testing** | Simulates extreme scenarios |
| **Tail Risk Hedging** | Buying OTM puts for portfolio protection |
| **Default Waterfall** | Multiple layers of loss absorption |

---

## 17. Event Risk

### 17.1 Definition

**Event Risk** is the risk of significant price movements caused by specific known or unknown events such as earnings announcements, central bank decisions, budget announcements, or geopolitical events.

**Source:** IMPLIED_VOLATILITY.md.

### 17.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of price movement from specific events |
| **Source** | Earnings, RBI policy, budget, elections, geopolitical events |
| **Primary Cause** | Information release, uncertainty resolution |
| **Managed By** | IV-based position sizing, event premium analysis |
| **Detection Method** | Event calendar monitoring, IV spike detection |
| **Mitigation Method** | Reduce position size before events, avoid short options before events |
| **Related Documents** | IMPLIED_VOLATILITY.md |
| **Stable/Dynamic** | Stable |

### 17.3 Event Risk by Event Type

| Event Type | Typical IV Impact | Risk Level |
|------------|------------------|------------|
| **Earnings (Stock)** | IV rises 20–40% before, collapses after | High |
| **RBI Policy** | IV rises 15–30% before, collapses after | High |
| **Government Budget** | IV rises 20–40% before, collapses after | High |
| **Global Events** | IV spikes sharply | Very High |

---

## 18. Correlation Risk

### 18.1 Definition

**Correlation Risk** is the risk that the expected correlation between assets changes adversely, affecting the performance of hedging strategies, spread trades, or portfolio diversification.

**Source:** OPTION_GREEKS.md.

### 18.2 Risk Classification Matrix

| Attribute | Description |
|-----------|-------------|
| **Definition** | Risk of adverse changes in asset correlations |
| **Source** | Changing market regimes, crisis periods |
| **Primary Cause** | Correlations increase during crises (diversification failure) |
| **Managed By** | Dynamic hedging, correlation monitoring |
| **Detection Method** | Correlation matrix monitoring, rolling correlation analysis |
| **Mitigation Method** | Diversification across uncorrelated assets, dynamic hedging |
| **Related Documents** | OPTION_GREEKS.md |
| **Stable/Dynamic** | Stable |

### 18.3 Correlation Risk Example

```
Correlation Risk Example:

Scenario: During a market crash

Normal Times:
  • Nifty 50 and Bank Nifty: High positive correlation (~0.85)
  • Nifty 50 and Gold: Low correlation (~0.10)
  • Diversification works as expected

During Crisis:
  • All correlations tend toward +1.0
  • Diversification benefits disappear
  • Hedging strategies may fail
  • Spread positions may behave unexpectedly
```

---

## 19. Portfolio Risk

### 19.1 Definition

**Portfolio Risk** is the overall risk of a portfolio of positions, considering the interactions and correlations between individual positions. It is not simply the sum of individual position risks.

**Source:** OPTION_GREEKS.md.

### 19.2 Portfolio Risk Relationships

```mermaid
graph TD
    A[Portfolio] --> B[Position 1]
    A --> C[Position 2]
    A --> D[Position 3]
    B --> E[Market Risk]
    C --> E
    D --> E
    B --> F[Volatility Risk]
    C --> F
    D --> F
    E --> G[Portfolio Market Risk]
    F --> H[Portfolio Volatility Risk]
    G --> I[Total Portfolio Risk]
    H --> I
    style A fill:#e1f5fe,stroke:#01579b
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#fff3e0,stroke:#e65100
    style D fill:#fff3e0,stroke:#e65100
    style I fill:#f3e5f5,stroke:#4a148c
```

### 19.3 Portfolio Risk Measurement

| Metric | Description |
|--------|-------------|
| **Portfolio Delta** | Net directional exposure across all positions |
| **Portfolio Gamma** | Net convexity exposure |
| **Portfolio Vega** | Net volatility exposure |
| **Portfolio Theta** | Net time decay |
| **Value at Risk (VaR)** | Statistical measure of potential loss |
| **Stress Loss** | Loss under specific adverse scenarios |

### 19.4 Portfolio Risk Example

```
Portfolio Risk Example:

Portfolio:
  • Long 2 Nifty Futures (Δ = +2.0)
  • Short 1 Nifty Call (Δ = −0.5)
  • Long 1 Nifty Put (Δ = −0.5)

Portfolio Delta = +2.0 − 0.5 − 0.5 = +1.0
  (Net long 1.0 delta)

Portfolio Vega = 0 (futures) − 28 (short call) + 28 (long put) = 0
  (Vega neutral)

Portfolio Theta = 0 (futures) + 12 (short call) − 12 (long put) = 0
  (Theta neutral)

Result: Directional bias with no volatility or time exposure.
```

---

## 20. Position Risk

### 20.1 Definition

**Position Risk** is the risk associated with a single trading position, including its directional exposure, volatility sensitivity, time decay, and other Greek exposures.

**Source:** OPTION_GREEKS.md.

### 20.2 Position Risk Components

| Component | Description | Measured By |
|-----------|-------------|-------------|
| **Directional Risk** | Risk from price movement | Delta |
| **Convexity Risk** | Risk from delta changes | Gamma |
| **Time Decay Risk** | Risk from time passage | Theta |
| **Volatility Risk** | Risk from IV changes | Vega |
| **Rate Risk** | Risk from interest rate changes | Rho |

### 20.3 Position Risk Assessment

```
Position Risk Assessment Checklist:

□ What is the delta exposure? (Directional risk)
□ What is the gamma exposure? (Convexity risk)
□ What is the vega exposure? (Volatility risk)
□ What is the theta exposure? (Time decay)
□ What is the maximum loss scenario?
□ What is the probability of max loss?
□ What events could affect this position?
□ What is the liquidity of the instrument?
□ What is the margin requirement?
□ What is the stop-loss level?
```

---

## 21. Position Limits

### 21.1 Definition

**Position Limits** are the maximum number of contracts or the maximum open interest that a person or entity can hold in a derivative contract. They are designed to prevent market manipulation and excessive concentration.

**Source:** SEBI circulars on position limits.

### 21.2 Types of Position Limits

| Limit Type | Description | Set By |
|------------|-------------|--------|
| **Market-wide Position Limit (MWPL)** | Maximum total open interest across all market participants | SEBI / Exchange |
| **Client-level Position Limit** | Maximum position per client per instrument | SEBI |
| **Member-level Position Limit** | Maximum position per trading/clearing member | Exchange |

### 21.3 Position Limit Examples

> **Dynamic Information:** Position limits are subject to change via SEBI circulars. Verify current limits from official sources.

| Instrument | Typical Limit |
|------------|---------------|
| **Nifty 50 Futures** | Higher limits (liquid index) |
| **Bank Nifty Futures** | Higher limits (liquid index) |
| **Stock Futures (Liquid)** | Moderate limits |
| **Stock Futures (Illiquid)** | Lower limits |

### 21.4 Position Limit Monitoring

```
Position Limit Monitoring:

1. NSE Clearing tracks positions in real-time
2. Alerts generated when positions approach limits
3. Members must reduce positions if limits are breached
4. Penalties for exceeding position limits
5. Limits may be reduced during ASM periods
```

---

## 22. Exposure Monitoring

### 22.1 Definition

**Exposure Monitoring** is the continuous surveillance of market participants' positions, margins, and risk metrics to ensure they remain within acceptable parameters.

**Source:** NSE Clearing risk management documentation.

### 22.2 Monitoring Parameters

| Parameter | Description | Frequency |
|-----------|-------------|-----------|
| **Margin Utilisation** | Used vs. available margin | Real-time |
| **Position Limits** | Current vs. maximum positions | Real-time |
| **Concentration** | % of total OI held by single entity | Real-time |
| **MTM Losses** | Daily profit/loss | End of day |
| **Margin Shortfall** | Any margin deficit | Real-time |
| **Peak Margin** | Highest intraday margin | Intraday snapshots |

### 22.3 Monitoring Process

```mermaid
graph TD
    A[Real-time Position Data] --> B[Risk System]
    B --> C{Within Limits?}
    C -->|Yes| D[Normal Monitoring]
    C -->|No| E[Alert Generated]
    E --> F[Risk Team Notified]
    F --> G{Action Required?}
    G -->|Yes| H[Member Contacted]
    H --> I[Position Reduced / Margin Added]
    G -->|No| J[Monitoring Continues]
    style A fill:#e1f5fe
    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#fce4ec
    style F fill:#fce4ec
```

---

## 23. Stress Testing

### 23.1 Definition

**Stress Testing** is the process of evaluating the potential impact of extreme but plausible market scenarios on a portfolio, clearing member, or the entire clearing system.

**Source:** NSE Clearing risk management documentation.

### 23.2 Stress Testing Framework

| Component | Description |
|-----------|-------------|
| **Scenario Definition** | Define extreme market scenarios (e.g., 2008 crisis, COVID-19) |
| **Portfolio Impact** | Calculate losses under each scenario |
| **Margin Adequacy** | Assess whether margins cover stress losses |
| **Default Waterfall Adequacy** | Assess whether waterfall resources cover extreme defaults |
| **Reverse Stress Testing** | Identify scenarios that would break the system |

### 23.3 Stress Testing Scenarios

| Scenario Type | Description | Typical Impact |
|---------------|-------------|----------------|
| **Historical Scenario** | Repeat of past crisis (2008, 2020) | 20–40% market decline |
| **Hypothetical Scenario** | Plausible future crisis | 15–30% market decline |
| **Worst-case Scenario** | Most extreme plausible move | 30–50% market decline |
| **Volatility Shock** | Sudden IV spike | 50–100% IV increase |

**Source:** NSE Clearing stress testing documentation.

---

## 24. Scenario Analysis

### 24.1 Definition

**Scenario Analysis** is the evaluation of portfolio performance under specific hypothetical market conditions. Unlike stress testing (which focuses on extreme events), scenario analysis covers a broader range of possible outcomes.

**Source:** NSE Clearing risk management documentation.

### 24.2 Scenario Types

| Scenario Type | Description | Use Case |
|---------------|-------------|----------|
| **Base Case** | Expected market conditions | Normal risk assessment |
| **Bull Case** | Market rallies significantly | Upside risk assessment |
| **Bear Case** | Market declines significantly | Downside risk assessment |
| **Volatility Scenario** | IV changes significantly | Options risk assessment |
| **Correlation Scenario** | Correlations change | Spread/hedge risk assessment |

### 24.3 Scenario Analysis Example

```
Scenario Analysis — Nifty 50 Portfolio:

Current Portfolio: Long 1 Nifty Futures, Short 1 ATM Call

Scenario 1: Nifty up 5%
  Futures gain: +₹30,625
  Short call loss: −₹15,000 (approx.)
  Net P&L: +₹15,625

Scenario 2: Nifty down 5%
  Futures loss: −₹30,625
  Short call gain: +₹5,000 (approx.)
  Net P&L: −₹25,625

Scenario 3: Nifty unchanged, IV up 20%
  Futures P&L: ₹0
  Short call loss: −₹5,600 (vega impact)
  Net P&L: −₹5,600
```

---

## 25. Risk Controls

### 25.1 Definition

**Risk Controls** are the specific mechanisms, rules, and systems used to identify, measure, monitor, and mitigate risk in the derivatives market.

**Source:** NSE Clearing risk management documentation.

### 25.2 Risk Control Categories

| Category | Controls | Purpose |
|----------|----------|---------|
| **Pre-Trade Controls** | Order validation, price band checks, margin checks | Prevent risky orders from entering the system |
| **Trading Controls** | Circuit breakers, price bands, position limits | Manage risk during trading |
| **Post-Trade Controls** | Margin collection, MTM settlement, reporting | Ensure obligations are met |
| **Clearing Controls** | SPAN margining, default waterfall, stress testing | Protect the clearing system |
| **Surveillance Controls** | Real-time monitoring, alerts, investigations | Detect and prevent market abuse |

### 25.3 Key Risk Controls Summary

| Control | Type | Description |
|---------|------|-------------|
| **SPAN Margin** | Pre-trade / Post-trade | Risk-based margin covering potential losses |
| **ELM** | Pre-trade | Additional margin for extreme moves |
| **Price Bands** | Pre-trade | Limits on daily price movement |
| **Circuit Breakers** | Trading | Trading halts during extreme volatility |
| **Position Limits** | Pre-trade / Trading | Maximum position size |
| **MTM Settlement** | Post-trade | Daily settlement of futures P&L |
| **Default Waterfall** | Post-trade | Loss absorption hierarchy |

---

## 26. Clearing Corporation Risk Controls

### 26.1 Overview

NSE Clearing Limited operates a comprehensive set of risk controls to protect the clearing system and ensure settlement of all trades.

**Source:** NSE Clearing risk management documentation.

### 26.2 NSE Clearing Risk Controls

```mermaid
graph TD
    A[NSE Clearing Risk Controls] --> B[Margin System]
    A --> C[Position Monitoring]
    A --> D[Member Default Management]
    A --> E[Settlement Guarantee]
    A --> F[Stress Testing]
    B --> G[SPAN Margin]
    B --> H[ELM]
    B --> I[MTM Settlement]
    B --> J[Peak Margin]
    C --> K[Real-time Monitoring]
    C --> L[Limit Checks]
    C --> M[Concentration Monitoring]
    D --> N[Default Waterfall]
    D --> O[Auction Process]
    E --> P[CCP Guarantee]
    E --> Q[Settlement Finality]
    style A fill:#e1f5fe,stroke:#01579b
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#fff3e0,stroke:#e65100
    style D fill:#f3e5f5,stroke:#4a148c
    style E fill:#f3e5f5,stroke:#4a148c
    style F fill:#e8f5e9,stroke:#1b5e20
```

### 26.3 Key Clearing Controls

| Control | Description | Source |
|---------|-------------|--------|
| **Trade Novation** | CCP becomes counterparty to all trades | NSE Clearing |
| **SPAN Margining** | Portfolio-based risk margin | NSE Clearing |
| **Daily MTM** | Daily settlement of futures P&L | NSE Clearing |
| **Default Waterfall** | Multi-layer loss absorption | NSE Clearing |
| **Stress Testing** | Regular stress tests of member positions | NSE Clearing |
| **Real-time Monitoring** | Continuous surveillance of positions | NSE Clearing |

---

## 27. Exchange Surveillance

### 27.1 Definition

**Exchange Surveillance** is the process by which the exchange monitors trading activity to detect and prevent market manipulation, insider trading, and other violations of exchange rules.

**Source:** NSE market surveillance documentation.

### 27.2 Surveillance Functions

| Function | Description |
|----------|-------------|
| **Real-time Trade Monitoring** | Monitor all trades for unusual patterns |
| **Order Book Analysis** | Detect spoofing, layering, and quote stuffing |
| **Position Monitoring** | Track positions for limit breaches |
| **Price Movement Analysis** | Detect abnormal price movements |
| **Insider Trading Detection** | Identify trading before material news |
| **Market Manipulation Detection** | Detect circular trading, wash trades |

### 27.3 Surveillance Actions

| Action | Description |
|--------|-------------|
| **Alert Generation** | System generates alerts for suspicious activity |
| **Investigation** | Exchange investigates the alert |
| **Member Query** | Exchange queries the member about the activity |
| **Position Reduction** | Member is asked to reduce positions |
| **Trading Suspension** | Member or security is suspended |
| **Regulatory Referral** | Case referred to SEBI for enforcement |

---

## 28. Default Waterfall

### 28.1 Definition

The **Default Waterfall** is the hierarchy of financial resources used to cover losses when a clearing member defaults on its obligations. It is the ultimate safeguard of the clearing system.

**Source:** NSE Clearing default waterfall documentation.

### 28.2 Default Waterfall Structure

```mermaid
graph TD
    A[Defaulting Member's Margin] --> B[Defaulting Member's DF Contribution]
    B --> C[NSE Clearing Capital Contribution]
    C --> D[Other Members' DF Contributions]
    D --> E[Assessment Powers]
    E --> F[Additional Financial Resources]
    style A fill:#e1f5fe,stroke:#01579b
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#f3e5f5,stroke:#4a148c
    style D fill:#e8f5e9,stroke:#1b5e20
    style E fill:#fce4ec,stroke:#880e4f
    style F fill:#ffccbc,stroke:#bf360c
```

### 28.3 Waterfall Layers

| Layer | Description | Order |
|-------|-------------|-------|
| **1. Defaulting Member's Margin** | SPAN margin, ELM, MTM margin of the defaulter | 1st |
| **2. Defaulting Member's Default Fund Contribution** | The defaulter's contribution to the default fund | 2nd |
| **3. NSE Clearing's Capital Contribution** | NSE Clearing's own capital set aside for defaults | 3rd |
| **4. Other Members' Default Fund Contributions** | Pooled contributions from all other clearing members | 4th |
| **5. Assessment Powers** | NSE Clearing's right to demand additional contributions | 5th |
| **6. Additional Financial Resources** | Insurance, guarantees, or other backstops | 6th |

**Source:** NSE Clearing default waterfall documentation.

### 28.4 Purpose of the Default Waterfall

| Purpose | Description |
|---------|-------------|
| **Loss Absorption** | Provides a clear hierarchy of loss absorption |
| **Moral Hazard** | Members bear losses before mutualised resources are used |
| **Market Confidence** | Demonstrates robust risk management |
| **Systemic Risk Protection** | Prevents a single default from cascading |

---

## 29. Risk Monitoring

### 29.1 Definition

**Risk Monitoring** is the continuous process of tracking risk metrics, positions, and market conditions to identify potential issues before they become critical.

**Source:** NSE Clearing risk management documentation.

### 29.2 Monitoring Frequency

| Monitoring Type | Frequency | Description |
|----------------|-----------|-------------|
| **Real-time Monitoring** | Continuous | Positions, margins, market data |
| **Intraday Monitoring** | Multiple snapshots | Peak margin, concentration |
| **End-of-Day Monitoring** | Daily | MTM settlement, margin adequacy |
| **Weekly Monitoring** | Weekly | Position limit utilisation |
| **Monthly Monitoring** | Monthly | Stress testing, risk reports |
| **Quarterly Monitoring** | Quarterly | Default fund adequacy review |

### 29.3 Monitoring Metrics

| Metric | Description | Threshold |
|--------|-------------|-----------|
| **Margin Utilisation** | % of available margin used | < 80% (warning) |
| **Position Limit Utilisation** | % of position limit used | < 70% (warning) |
| **Concentration Ratio** | % of total OI by top members | < 30% (warning) |
| **MTM Loss** | Daily P&L as % of margin | < 20% (warning) |
| **Margin Shortfall** | Any deficit | Zero tolerance |

---

## 30. Risk Reporting

### 30.1 Definition

**Risk Reporting** is the process of communicating risk information to stakeholders, including regulators, senior management, clearing members, and other market participants.

**Source:** NSE Clearing reporting documentation.

### 30.2 Reports Generated

| Report | Content | Frequency | Audience |
|--------|---------|-----------|----------|
| **Daily Risk Report** | Margin utilisation, MTM, position limits | Daily | Members |
| **Member Risk Report** | Individual member risk metrics | Daily | Each member |
| **Stress Test Report** | Scenario analysis results | Monthly | Risk committee |
| **Default Fund Report** | Default fund adequacy | Quarterly | Regulators |
| **Regulatory Report** | Compliance with SEBI rules | As required | SEBI |
| **Annual Risk Report** | Annual risk review | Yearly | Public |

### 30.3 Reporting Standards

| Standard | Description |
|----------|-------------|
| **Timeliness** | Reports must be delivered by specified deadlines |
| **Accuracy** | Data must be verified and accurate |
| **Completeness** | All required information must be included |
| **Confidentiality** | Member-specific data is confidential |

---

## 31. Risk Escalation

### 31.1 Definition

**Risk Escalation** is the process by which risk issues are communicated to higher levels of management or authority when they exceed predefined thresholds.

**Source:** NSE Clearing risk management documentation.

### 31.2 Escalation Levels

```mermaid
graph TD
    A[Normal Monitoring] --> B{Issue Detected?}
    B -->|Level 1| C[Risk Team Notified]
    B -->|Level 2| D[Risk Management Committee]
    B -->|Level 3| E[Board / Regulator]
    C --> F[Issue Resolved]
    D --> F
    E --> F
    style A fill:#e1f5fe
    style B fill:#fff3e0
    style C fill:#f3e5f5
    style D fill:#fce4ec
    style E fill:#ffccbc
```

### 31.3 Escalation Triggers

| Level | Trigger | Action | Responsible |
|-------|---------|--------|-------------|
| **Level 1** | Margin utilisation > 80% | Notify risk team | Risk Analyst |
| **Level 2** | Member margin shortfall | Notify Risk Committee | Risk Manager |
| **Level 3** | Member default / systemic event | Notify Board / SEBI | CEO / Board |

---

## 32. Practical Trading Implications

### 32.1 Risk Awareness

| Implication | Action Required |
|-------------|----------------|
| **All trading involves risk** | Understand the risks before trading |
| **Leverage amplifies risk** | Use leverage conservatively |
| **Markets can gap** | Use stop-losses, but understand gap risk |
| **Volatility changes risk** | Adjust position size for volatility |

### 32.2 Risk Management for Traders

| Practice | Description |
|----------|-------------|
| **Know Your Risk** | Understand delta, gamma, vega, theta exposure |
| **Set Stop-losses** | Define maximum acceptable loss before entering trade |
| **Diversify** | Avoid concentration in single instrument |
| **Monitor Positions** | Track positions and risk metrics regularly |
| **Understand Margin** | Know margin requirements and maintain buffer |

### 32.3 Risk and Strategy Selection

| Strategy | Primary Risk | Risk Level |
|----------|-------------|------------|
| **Futures Trading** | Price risk | High |
| **Option Buying** | Time decay, IV contraction | Moderate |
| **Option Selling** | Price risk, IV expansion | High |
| **Spreads** | Directional risk (reduced) | Moderate |
| **Iron Condor** | Tail risk | Low-Moderate |

### 32.4 Regulatory Risk Awareness

| Consideration | Description |
|---------------|-------------|
| **Monitor Circulars** | Stay updated on regulatory changes |
| **Compliance** | Ensure trading complies with SEBI rules |
| **Position Limits** | Stay within prescribed limits |
| **Reporting** | Ensure accurate position reporting |

---

## 33. Common Misconceptions

### 33.1 Myth: Risk Management is Only for Institutions

| Claim | Fact |
|-------|------|
| "Risk management is only for large institutions." | **False.** Every trader, regardless of size, faces the same market risks. Retail traders need risk management just as much as institutions. |

### 33.2 Myth: Stop-Losses Eliminate Risk

| Claim | Fact |
|-------|------|
| "A stop-loss order guarantees my maximum loss." | **False.** Stop-losses can fail during gap openings or fast markets. The actual fill price may be significantly worse than the stop price. |

### 33.3 Myth: Hedging Eliminates All Risk

| Claim | Fact |
|-------|------|
| "A hedged position has no risk." | **False.** Hedging reduces specific risks but introduces others (basis risk, correlation risk, execution risk). No position is completely risk-free. |

### 33.4 Myth: The CCP Never Fails

| Claim | Fact |
|-------|------|
| "The CCP guarantees that I will never lose money due to a default." | The CCP guarantees settlement, not profits. The CCP's default waterfall is designed to absorb extreme losses, but no system is entirely risk-free. |

### 33.5 Myth: More Leverage Means More Profit

| Claim | Fact |
|-------|------|
| "Higher leverage means higher returns." | **False.** Leverage amplifies both gains and losses. Higher leverage increases the risk of complete capital loss. Risk management requires appropriate leverage levels. |

### 33.6 Myth: Diversification Always Reduces Risk

| Claim | Fact |
|-------|------|
| "Diversification always reduces portfolio risk." | **False.** During crises, correlations tend toward +1, reducing the benefits of diversification. This is called "diversification failure." |

---

## 34. Best Practices

### 34.1 Before Trading

| Practice | Description |
|----------|-------------|
| **Understand the Instrument** | Know how the instrument behaves under different conditions |
| **Assess Risk Tolerance** | Know your capacity to withstand losses |
| **Set Risk Limits** | Define maximum position size, maximum loss per trade |
| **Plan Exit Strategy** | Know when and how you will exit the position |

### 34.2 During Trading

| Practice | Description |
|----------|-------------|
| **Monitor Positions** | Track open positions and risk metrics |
| **Use Stop-Losses** | Set stop-losses for every position |
| **Manage Leverage** | Do not use maximum available margin |
| **Stay Informed** | Monitor news and events that could affect positions |

### 34.3 Risk Measurement

| Practice | Description |
|----------|-------------|
| **Track Greeks** | Monitor delta, gamma, vega, theta for options |
| **Calculate VaR** | Understand potential loss under normal conditions |
| **Run Scenarios** | Evaluate positions under different market scenarios |
| **Stress Test** | Assess impact of extreme events |

### 34.4 Portfolio Management

| Practice | Description |
|----------|-------------|
| **Diversify** | Spread risk across uncorrelated instruments |
| **Monitor Correlations** | Be aware of changing correlations |
| **Rebalance** | Adjust positions as market conditions change |
| **Review Performance** | Analyse P&L by source (direction, volatility, time) |

---

## 35. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of risk management understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **Market Risk** | Risk of losses from adverse market price movements |
| 2 | **Price Risk** | Risk from changes in underlying asset prices |
| 3 | **Volatility Risk** | Risk from changes in implied volatility |
| 4 | **Liquidity Risk** | Risk of inability to trade at fair price |
| 5 | **Counterparty Risk** | Risk that a trading party defaults |
| 6 | **Settlement Risk** | Risk of settlement failure |
| 7 | **Operational Risk** | Risk from failed processes or systems |
| 8 | **Regulatory Risk** | Risk from regulatory changes |
| 9 | **Systemic Risk** | Risk of cascading failure through the system |
| 10 | **Concentration Risk** | Risk from excessive exposure to single instrument |
| 11 | **Gap Risk** | Risk of sharp price movement without intermediate prices |
| 12 | **Tail Risk** | Risk of extreme, low-probability events |
| 13 | **Event Risk** | Risk from specific known or unknown events |
| 14 | **Correlation Risk** | Risk of adverse changes in asset correlations |
| 15 | **Portfolio Risk** | Overall risk of a portfolio of positions |
| 16 | **Position Risk** | Risk associated with a single trading position |
| 17 | **Position Limits** | Maximum allowable position size |
| 18 | **Stress Testing** | Evaluation of impact of extreme scenarios |
| 19 | **Scenario Analysis** | Evaluation under hypothetical market conditions |
| 20 | **Default Waterfall** | Hierarchy of loss absorption resources |
| 21 | **Trade Novation** | CCP becomes counterparty to all trades |
| 22 | **CCP Guarantee** | Clearing corporation guarantees settlement |
| 23 | **Exchange Surveillance** | Monitoring for market manipulation |
| 24 | **Risk Monitoring** | Continuous tracking of risk metrics |
| 25 | **Risk Reporting** | Communication of risk information |
| 26 | **Risk Escalation** | Process for communicating critical risk issues |
| 27 | **Margin as Risk Control** | Margin is the primary risk mitigation tool |
| 28 | **Circuit Breakers** | Trading halts during extreme volatility |
| 29 | **Price Bands** | Limits on daily price movement |
| 30 | **Diversification** | Spreading risk across multiple instruments |

---

## 36. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 36.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Position Limits (MWPL)** | Periodic (SEBI circular) | SEBI / NSE Circulars |
| **Client-level Position Limits** | Periodic (SEBI circular) | SEBI Circulars |
| **SPAN Parameters** | Periodic (NSE Clearing) | NSE Clearing SPAN documentation |
| **ELM Rates** | Periodic (SEBI circular) | SEBI Circulars |
| **Peak Margin Requirements** | Periodic (SEBI circular) | SEBI Circulars |
| **ASM Security List** | Periodic (SEBI/NSE) | NSE / SEBI Circulars |
| **Circuit Breaker Levels** | Rare (SEBI circular) | SEBI Circulars |
| **Price Bands** | Periodic | NSE Circulars |
| **Default Fund Contributions** | Periodic | NSE Clearing |
| **Surveillance Rules** | Periodic | SEBI / NSE |
| **Risk Control Measures** | As needed | SEBI / NSE Clearing |

### 36.2 Instructions for Verification

1. **Position Limits**: Check SEBI circulars at [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/).
2. **SPAN Parameters**: Visit [https://www.nseclearing.in/risk-management/span](https://www.nseclearing.in/risk-management/span).
3. **ASM List**: Check NSE website for current securities under ASM.
4. **Circuit Breakers**: Verify from SEBI circulars.
5. **Default Waterfall**: Refer to NSE Clearing documentation at [https://www.nseclearing.in/risk-management/default-waterfall](https://www.nseclearing.in/risk-management/default-waterfall).

### 36.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **Position Limits** | SEBI may revise limits based on market conditions |
| **SPAN Parameters** | Updated based on market volatility |
| **ASM Framework** | SEBI may revise ASM criteria |
| **Circuit Breakers** | May be updated after market events |
| **Default Fund** | Contribution amounts may be revised |

---

## 37. Official Resources

### 37.1 NSE Clearing Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Clearing — Risk Management** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) | Risk management framework |
| **NSE Clearing — Equity Derivatives** | [https://www.nseclearing.in/risk-management/equity-derivatives](https://www.nseclearing.in/risk-management/equity-derivatives) | Equity derivative risk management |
| **NSE Clearing — SPAN** | [https://www.nseclearing.in/risk-management/span](https://www.nseclearing.in/risk-management/span) | SPAN margin framework |
| **NSE Clearing — Default Waterfall** | [https://www.nseclearing.in/risk-management/default-waterfall](https://www.nseclearing.in/risk-management/default-waterfall) | Default waterfall structure |
| **NSE Clearing — Clearing & Settlement** | [https://www.nseclearing.in/clearing-settlement](https://www.nseclearing.in/clearing-settlement) | Settlement process |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) | Clearing-related circulars |

### 37.2 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Equity Derivatives** | [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives) | Equity derivatives product information |
| **NSE Contract Specifications** | [https://www.nseindia.com/products-services/equity-derivatives-contract-specifications](https://www.nseindia.com/products-services/equity-derivatives-contract-specifications) | Contract specifications |
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) | All exchange circulars |
| **NSE Market Data** | [https://www.nseindia.com/market-data](https://www.nseindia.com/market-data) | Market data |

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
| **MARKET_MICROSTRUCTURE.md** | `knowledge_base/indian_market/MARKET_MICROSTRUCTURE.md` | Order execution, market impact, liquidity |
| **CONTRACT_SPECIFICATIONS.md** | `knowledge_base/indian_market/CONTRACT_SPECIFICATIONS.md` | Contract specifications, position limits |
| **SETTLEMENT.md** | `knowledge_base/indian_market/SETTLEMENT.md` | Settlement risk, delivery obligations |
| **MARGIN.md** | `knowledge_base/indian_market/MARGIN.md` | Margin framework, SPAN, ELM, margin calls |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, concentration monitoring |
| **IMPLIED_VOLATILITY.md** | `knowledge_base/indian_market/IMPLIED_VOLATILITY.md` | Volatility risk, IV crush, event risk |
| **OPTION_GREEKS.md** | `knowledge_base/indian_market/OPTION_GREEKS.md` | Greeks, position risk, portfolio risk |
| **INDIA_VIX.md** | `knowledge_base/indian_market/INDIA_VIX.md` | India VIX, volatility regimes |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 38.2 Future Documents (Planned)

| Document | Path | Relevance |
|----------|------|-----------|
| **POSITION_SIZING.md** | `knowledge_base/indian_market/POSITION_SIZING.md` | Position sizing based on risk |
| **PORTFOLIO_RISK.md** | `knowledge_base/indian_market/PORTFOLIO_RISK.md` | Portfolio-level risk analytics |
| **DECISION_ENGINE.md** | `knowledge_base/indian_market/DECISION_ENGINE.md` | Decision engine incorporating risk |
| **STRATEGY_ENGINE.md** | `knowledge_base/indian_market/STRATEGY_ENGINE.md` | Strategy engine with risk controls |

### 38.3 Key Connections to Existing Concepts

| Existing Concept | Risk Management Context |
|-----------------|------------------------|
| **NSE (MKT-001)** | Exchange-level risk controls, surveillance |
| **Market Microstructure** | Liquidity risk, market impact, gap risk |
| **Contract Specifications** | Position limits, contract-level risk |
| **Settlement** | Settlement risk, delivery risk |
| **Margin** | Margin as primary risk mitigation tool |
| **Implied Volatility** | Volatility risk, event risk, tail risk |
| **Greeks** | Position risk measurement (delta, gamma, vega) |
| **India VIX** | Market volatility regime, systemic risk indicator |

---

## 39. Knowledge Graph Relationships

| Source Node | Relationship | Target Node |
|-------------|--------------|-------------|
| Risk Management | protects | Market Integrity |
| Risk Management | includes | Risk Identification |
| Risk Management | includes | Risk Measurement |
| Risk Management | includes | Risk Monitoring |
| Risk Management | includes | Risk Mitigation |
| Market Risk | is_a | Risk Type |
| Price Risk | is_a | Market Risk |
| Volatility Risk | is_a | Market Risk |
| Liquidity Risk | is_a | Risk Type |
| Counterparty Risk | is_a | Risk Type |
| Settlement Risk | is_a | Risk Type |
| Operational Risk | is_a | Risk Type |
| Regulatory Risk | is_a | Risk Type |
| Systemic Risk | is_a | Risk Type |
| Concentration Risk | is_a | Risk Type |
| Gap Risk | is_a | Market Risk |
| Tail Risk | is_a | Market Risk |
| Event Risk | is_a | Market Risk |
| Correlation Risk | is_a | Risk Type |
| Portfolio Risk | is_a | Risk Type |
| Position Risk | is_a | Risk Type |
| NSE Clearing Limited | manages | Clearing Risk |
| NSE Clearing Limited | operates | Default Waterfall |
| NSE Clearing Limited | collects | Margin |
| NSE | operates | Exchange Surveillance |
| SEBI | regulates | Risk Framework |
| Margin | mitigates | Counterparty Risk |
| Margin | mitigates | Market Risk |
| Default Waterfall | absorbs | Default Losses |
| Position Limits | controls | Concentration Risk |
| Circuit Breaker | controls | Systemic Risk |
| Price Band | controls | Price Risk |
| Stress Testing | measures | Tail Risk |
| Scenario Analysis | measures | Portfolio Risk |
| SPAN | calculates | Margin Requirement |
| Trade Novation | eliminates | Counterparty Risk |
| CCP Guarantee | ensures | Settlement Finality |
| Diversification | reduces | Portfolio Risk |
| Hedging | reduces | Price Risk |
| Stop Loss | limits | Position Risk |

---

## 40. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Risk Management document.

### High Priority Keywords

```
risk management, market risk, price risk, volatility risk, liquidity risk,
counterparty risk, settlement risk, operational risk, regulatory risk,
systemic risk, concentration risk, gap risk, tail risk, event risk,
correlation risk, portfolio risk, position risk,
position limits, exposure monitoring, stress testing, scenario analysis,
risk controls, clearing risk, exchange surveillance, default waterfall,
risk monitoring, risk reporting, risk escalation,
nse clearing risk, sebi risk framework, margin risk,
circuit breaker, price band, trade novation, ccp guarantee,
risk mitigation, risk identification, risk measurement
```

### Medium Priority Keywords

```
nse risk management, nse clearing risk management, sebi risk regulations,
equity derivatives risk, f&o risk, derivative risk,
market wide position limit, client level position limit, mwpl,
concentration risk monitoring, position limit monitoring,
stress testing scenarios, stress testing framework,
scenario analysis types, scenario analysis example,
default waterfall layers, default waterfall nse clearing,
clearing corporation risk controls, exchange surveillance system,
real time risk monitoring, end of day risk monitoring,
risk reporting standards, risk escalation process,
operational risk categories, systemic risk protection,
liquidity risk by instrument, gap risk example,
tail risk mitigation, event risk by event type,
correlation risk example, portfolio risk measurement,
position risk assessment, risk best practices
```

### Low Priority (Contextual)

```
risk management for traders, how to manage trading risk,
understanding market risk, understanding settlement risk,
what is counterparty risk in derivatives,
how does ccp reduce risk, what is default waterfall,
how are position limits enforced,
difference between stress testing and scenario analysis,
risk management and trading strategy,
risk management and position sizing,
risk management and portfolio diversification,
risk management during volatile markets,
risk management at expiry, risk management for options,
nse clearing risk history, evolution of risk management india,
sebi risk management reforms
```

### Semantic Search Terms

```
"what is market risk in derivatives trading"
"what is settlement risk and how is it managed"
"how does the default waterfall work"
"what is the difference between stress testing and scenario analysis"
"how does nse clearing manage counterparty risk"
"what are position limits and why are they important"
"what is concentration risk in derivatives"
"how does exchange surveillance detect market manipulation"
"what is gap risk and how to protect against it"
"what is tail risk and how is it measured"
"how does margin reduce risk in derivatives"
"what is the role of the ccp in risk management"
"how are circuit breakers triggered"
"what is liquidity risk and which instruments have it"
"how to measure portfolio risk using greeks"
"what is operational risk in clearing"
"how does regulatory risk affect traders"
"what is systemic risk and how is it prevented"
"how to monitor risk in real time"
"what is the risk escalation process"
```

### AI Tags

```
risk-management, market-risk, clearing-risk, settlement-risk,
counterparty-risk, liquidity-risk, operational-risk, systemic-risk,
position-limits, stress-testing, default-waterfall, surveillance,
risk-controls, margin, ccp, nse-clearing, sebi
```

---

## 41. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | RISKMGMT-REF-v1.0 |
| **Title** | Risk Management — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Category** | Risk Management / Market Infrastructure |
| **Domain** | Derivatives / Clearing & Settlement / Risk Management |
| **Difficulty** | Intermediate to Advanced |
| **Prerequisites** | Understanding of derivatives, clearing, settlement, margin |
| **Primary Source** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) |
| **Supporting Sources** | [https://www.nseindia.com](https://www.nseindia.com) (NSE), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI) |
| **Source Authority** | NSE Clearing (primary); NSE (exchange); SEBI (regulator) |
| **Last Reviewed** | 2026-07-18 |
| **Review Cycle** | 6 months (or earlier when significant regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Risk Management / Market Infrastructure / Clearing |
| **Stable Sections** | 1–20, 25–35, 37–46 |
| **Dynamic Sections** | 21–24, 36 |
| **Parent Documents** | NSE.md, MARKET_MICROSTRUCTURE.md, CONTRACT_SPECIFICATIONS.md, SETTLEMENT.md, MARGIN.md |
| **Child Documents** | POSITION_SIZING.md (future), PORTFOLIO_RISK.md (future), DECISION_ENGINE.md (future) |
| **Related Documents** | OPTION_CHAIN.md, OPEN_INTEREST.md, IMPLIED_VOLATILITY.md, OPTION_GREEKS.md, INDIA_VIX.md |
| **Repository Path** | `knowledge_base/indian_market/RISK_MANAGEMENT.md` |

---

## 42. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-18 | AI Trading KB | Initial creation. All sections populated from NSE Clearing, NSE, and SEBI official sources. |

---

## 43. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All risk parameters — including position limits, margin requirements, SPAN parameters, surveillance rules, and regulatory requirements — are **subject to change** at any time via SEBI or NSE Clearing circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current risk management rules, position limits, and regulatory requirements from the **official NSE Clearing website**, **NSE website**, and **SEBI website** before trading.
> 5. Derivative trading involves **substantial risk** and is not suitable for all investors. Risk management practices described in this document do not guarantee protection from losses.
> 6. Past performance is not indicative of future results. Risk parameters may change during volatile market conditions.
> 7. Markets evolve. Dynamic information must always be verified from official NSE Clearing, NSE, and SEBI publications before making trading decisions.

---

## 44. Glossary

| Term | Definition |
|------|------------|
| **CCP (Central Counter-Party)** | Entity that interposes itself between buyers and sellers, guaranteeing settlement |
| **Circuit Breaker** | Trading halt triggered by extreme price movements |
| **Concentration Risk** | Risk from excessive exposure to a single instrument or sector |
| **Correlation Risk** | Risk of adverse changes in asset correlations |
| **Counterparty Risk** | Risk that a trading party defaults on its obligations |
| **Default Waterfall** | Hierarchy of financial resources used to cover losses if a member defaults |
| **Event Risk** | Risk of price movement from specific known or unknown events |
| **Exchange Surveillance** | Monitoring of trading activity for market manipulation |
| **Gap Risk** | Risk of sharp price movement without intermediate prices |
| **Liquidity Risk** | Risk of inability to trade at fair price due to low market depth |
| **Market Risk** | Risk of losses from adverse market price movements |
| **Market-wide Position Limit (MWPL)** | Maximum total open interest across all market participants |
| **Operational Risk** | Risk of loss from failed processes, systems, or human error |
| **Portfolio Risk** | Overall risk of a portfolio considering position interactions |
| **Position Limit** | Maximum allowable position size per instrument |
| **Position Risk** | Risk associated with a single trading position |
| **Price Band** | Daily limit on how much a security's price can move |
| **Price Risk** | Risk of loss from adverse movements in underlying asset prices |
| **Regulatory Risk** | Risk of loss from regulatory changes or actions |
| **Scenario Analysis** | Evaluation of portfolio under hypothetical market conditions |
| **Settlement Risk** | Risk of failure in the settlement process |
| **Stress Testing** | Evaluation of impact of extreme but plausible scenarios |
| **Systemic Risk** | Risk of cascading failure through the financial system |
| **Tail Risk** | Risk of extreme, low-probability market events |
| **Trade Novation** | Process by which the CCP becomes counterparty to every trade |
| **VaR (Value at Risk)** | Statistical measure of potential loss over a specified time horizon |
| **Volatility Risk** | Risk of loss from changes in implied volatility |

---

## 45. FAQ

### 45.1 General Risk Questions

**Q: What is the most important risk in derivatives trading?**

A: Market risk (specifically price risk) is the most fundamental risk. However, the most important risk to manage depends on your trading style. Option sellers should focus on tail risk and volatility risk. Futures traders should focus on price risk and gap risk.

**Q: How does NSE Clearing protect against member default?**

A: NSE Clearing uses multiple layers of protection: trade novation (CCP becomes counterparty), upfront margin collection (SPAN + ELM), daily MTM settlement, position limits, real-time monitoring, and the default waterfall (6 layers of financial resources).

**Q: What is the difference between stress testing and scenario analysis?**

A: Stress testing focuses on extreme but plausible scenarios to test the resilience of the system or portfolio. Scenario analysis covers a broader range of possible outcomes (base case, bull case, bear case) to understand portfolio behaviour under different conditions.

### 45.2 Risk Type Questions

**Q: What is gap risk and how can I protect against it?**

A: Gap risk is the risk of a sharp price movement without trading at intermediate prices (typically overnight). Protection methods include: maintaining adequate margin (ELM covers gap risk), using limit orders, avoiding high-beta stocks before events, and reducing position size before known catalysts.

**Q: What is tail risk and why is it important for option sellers?**

A: Tail risk is the risk of extreme, low-probability market events. It is critically important for option sellers because a tail event can cause losses far exceeding the premium collected. ELM and stress testing are used to measure and mitigate tail risk.

**Q: How does liquidity risk differ from market risk?**

A: Market risk is the risk of adverse price movements. Liquidity risk is the risk that you cannot execute a trade at a fair price due to insufficient market depth. A position can have low market risk (e.g., hedged) but high liquidity risk (e.g., illiquid far-month options).

### 45.3 Position Limits Questions

**Q: What are position limits and why do they exist?**

A: Position limits are the maximum number of contracts a person or entity can hold. They exist to prevent market manipulation, excessive concentration, and systemic risk. SEBI sets market-wide and client-level position limits.

**Q: What happens if I exceed my position limit?**

A: The exchange will alert your broker, who will ask you to reduce your position. If you fail to comply, your broker may close your positions. Repeated violations may result in penalties or trading restrictions.

### 45.4 Default Waterfall Questions

**Q: What is the default waterfall?**

A: The default waterfall is the hierarchy of financial resources used to cover losses when a clearing member defaults. It includes (in order): the defaulter's margin, the defaulter's default fund contribution, NSE Clearing's capital, other members' default fund contributions, assessment powers, and additional financial resources.

**Q: Does the default waterfall protect retail traders?**

A: Yes. The default waterfall ensures that all trades are settled even if a clearing member defaults. This protects all market participants, including retail traders, from losses due to another member's default.

### 45.5 Practical Risk Questions

**Q: How can I measure my portfolio risk?**

A: Use portfolio Greeks (delta, gamma, vega, theta) to measure sensitivity to different factors. Additionally, use scenario analysis to evaluate portfolio performance under different market conditions. For a quick assessment, calculate the maximum loss under a 1–2 standard deviation move.

**Q: What is the single most important risk management practice?**

A: Position sizing. No matter how good your analysis, if your position size is too large, a single adverse move can wipe out your capital. Risk management starts with determining how much you are willing to lose on each trade.

**Q: How often should I review my risk management framework?**

A: At minimum, review your risk management framework quarterly. However, you should also review it whenever market conditions change significantly (e.g., volatility regime shift), when you start trading new instruments, or when regulatory changes occur.

---

## 46. Appendix: Official Resource Links

| Resource | URL |
|----------|-----|
| **NSE Clearing — Risk Management** | [https://www.nseclearing.in/risk-management](https://www.nseclearing.in/risk-management) |
| **NSE Clearing — Equity Derivatives Risk** | [https://www.nseclearing.in/risk-management/equity-derivatives](https://www.nseclearing.in/risk-management/equity-derivatives) |
| **NSE Clearing — SPAN** | [https://www.nseclearing.in/risk-management/span](https://www.nseclearing.in/risk-management/span) |
| **NSE Clearing — Default Waterfall** | [https://www.nseclearing.in/risk-management/default-waterfall](https://www.nseclearing.in/risk-management/default-waterfall) |
| **NSE Clearing — Clearing & Settlement** | [https://www.nseclearing.in/clearing-settlement](https://www.nseclearing.in/clearing-settlement) |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) |
| **NSE Equity Derivatives** | [https://www.nseindia.com/products-services/equity-derivatives](https://www.nseindia.com/products-services/equity-derivatives) |
| **NSE Contract Specifications** | [https://www.nseindia.com/products-services/equity-derivatives-contract-specifications](https://www.nseindia.com/products-services/equity-derivatives-contract-specifications) |
| **NSE Circulars** | [https://www.nseindia.com/resources/exchange-communication-circulars](https://www.nseindia.com/resources/exchange-communication-circulars) |
| **NSE Market Data** | [https://www.nseindia.com/market-data](https://www.nseindia.com/market-data) |
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) |
| **SEBI Circulars** | [https://www.sebi.gov.in/legal/circulars/](https://www.sebi.gov.in/legal/circulars/) |
| **SEBI Regulations** | [https://www.sebi.gov.in/legal/regulations/](https://www.sebi.gov.in/legal/regulations/) |

---

> _End of RISK_MANAGEMENT.md — Risk Management Reference Document_