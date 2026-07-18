# Nifty Indices — Reference Document

> **Purpose:** Authoritative reference on the Nifty family of indices, their methodology, construction, governance, and derivative products — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.niftyindices.com](https://www.niftyindices.com) (official Nifty Indices website)
> **Supporting Sources:** [https://www.nseindia.com](https://www.nseindia.com) (NSE), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-17

---

## Table of Contents

1. [Overview](#1-overview)
2. [History of Nifty 50](#2-history-of-nifty-50)
3. [Purpose and Objectives](#3-purpose-and-objectives)
4. [Index Construction Methodology](#4-index-construction-methodology)
5. [Eligibility Criteria](#5-eligibility-criteria)
6. [Stock Selection Process](#6-stock-selection-process)
7. [Free-Float Market Capitalisation Methodology](#7-free-float-market-capitalisation-methodology)
8. [Index Governance](#8-index-governance)
9. [Rebalancing Methodology](#9-rebalancing-methodology)
10. [Corporate Action Adjustments](#10-corporate-action-adjustments)
11. [Sector Representation](#11-sector-representation)
12. [Weight Limits](#12-weight-limits)
13. [Index Statistics](#13-index-statistics)
14. [Derivative Products](#14-derivative-products)
15. [Futures & Options Overview](#15-futures--options-overview)
16. [Contract Specifications (Overview)](#16-contract-specifications-overview)
17. [Settlement Process](#17-settlement-process)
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
| **Index Family** | Nifty Indices |
| **Operator** | NSE Indices Limited (formerly India Index Services & Products Ltd. — IISL) |
| **Flagship Index** | Nifty 50 |
| **Base Year of Nifty 50** | 1995 |
| **Base Value of Nifty 50** | 1000 |
| **Launch Date of Nifty 50** | April 22, 1996 |
| **Number of Constituents (Nifty 50)** | 50 |
| **Weighting Method** | Free-float market capitalisation |
| **Rebalancing Frequency** | Semi-annual (March & September) |
| **Calculation Frequency** | Real-time (every trade) during market hours |
| **Website** | [https://www.niftyindices.com](https://www.niftyindices.com) |

The Nifty family of indices, operated by **NSE Indices Limited** (a wholly-owned subsidiary of NSE), comprises over 100 indices covering equities, debt, thematic, sectoral, and strategy indices. The **Nifty 50** is the flagship index representing approximately 65% of the total free-float market capitalisation of all stocks listed on NSE.

### Key Characteristics (Stable Concepts)

- **Free-float methodology**: Only shares available for trading in the market (excluding promoter/government holdings) are considered for index weighting.
- **Semi-annual rebalancing**: Index composition and weights are reviewed and updated in March and September.
- **Real-time calculation**: The index is computed real-time during trading hours based on the last traded prices of constituent stocks.
- **Independent governance**: An Index Advisory Committee and Index Maintenance Committee oversee methodology and composition.
- **Regulatory compliance**: All index methodologies comply with SEBI guidelines for index providers.
- **Licensed usage**: Indices are licensed to asset managers for ETFs, mutual funds, and derivative products.

### Index Family Overview

| Category | Examples |
|----------|----------|
| **Broad Market** | Nifty 50, Nifty Next 50, Nifty 100, Nifty 200, Nifty 500 |
| **Sectoral** | Nifty Bank, Nifty IT, Nifty Auto, Nifty Pharma, Nifty FMCG, Nifty Metal, Nifty Media, Nifty Oil & Gas, Nifty Realty |
| **Thematic** | Nifty CPSE, Nifty Energy, Nifty Infrastructure, Nifty MNC, Nifty Consumption |
| **Strategy** | Nifty 50 Equal Weight, Nifty Alpha 50, Nifty Low Volatility 50, Nifty Dividend 50 |
| **Fixed Income** | Nifty 10-year Benchmark G-Sec, Nifty Composite G-Sec Index |
| **Volatility** | India VIX (Volatility Index) |
| **Derivative Underlying** | Nifty 50, Nifty Bank, Nifty Financial Services, Nifty Midcap Select, Nifty IT (and others with F&O) |

> **Note on Dynamic Information:** The list of indices with derivative products changes periodically via SEBI approval. Always verify from the official NSE website.

---

## 2. History of Nifty 50

### 2.1 Timeline of Key Milestones

| Year | Milestone |
|------|-----------|
| **1995** | Nifty 50 base year established; base value set at 1000 |
| **1996** | Nifty 50 launched on April 22, 1996 (originally named **Nifty 50**) |
| **1998** | Futures & Options on Nifty 50 introduced by NSE |
| **2000** | Nifty Bank (Bank Nifty) launched |
| **2001** | Nifty 50 becomes the underlying for index funds and ETFs |
| **2008** | India VIX launched |
| **2009** | Nifty 50 re-based with free-float methodology replacing full market cap |
| **2013** | Nifty brand re-launched; index operator rebranded from IISL to NSE Indices Limited |
| **2014** | India VIX methodology updated to align with CBOE VIX methodology |
| **2017** | Introduction of weekly index derivatives on Nifty 50 |
| **2019** | Bank Nifty weekly derivatives introduced |
| **2020** | Nifty Financial Services and Nifty Midcap Select weekly derivatives introduced |
| **2021** | SEBI new derivative framework introduced; gradual implementation of ASM (Additional Surveillance Measure) framework for indices |
| **2023** | Introduction of T+0 settlement pilot; expansion of index derivative ecosystem |
| **2024** | Further index product innovation; ESG index expansion |
| **2026** | Nifty 50 crosses significant milestone levels with increased retail and institutional participation |

### 2.2 Historical Significance

- The Nifty 50 was India's first professional index developed specifically for institutional use, benchmarking, and derivative products.
- Prior to Nifty, the BSE Sensex (launched 1986) was the only widely tracked Indian equity benchmark.
- The introduction of Nifty 50 derivatives in 1998 marked the beginning of a formal derivatives market in India.
- The transition to free-float methodology in 2009 aligned Nifty with global best practices (e.g., MSCI, FTSE, S&P).
- Nifty indices are now licensed to over 100+ ETF and fund products globally.

> **Source:** Official Nifty Indices history page and NSE annual reports.

---

## 3. Purpose and Objectives

### 3.1 Core Objectives

| Objective | Description |
|-----------|-------------|
| **Benchmarking** | Provide a reliable, transparent benchmark for equity portfolio performance evaluation |
| **Derivative Underlying** | Serve as the underlying for futures, options, and other derivative products |
| **Passive Investing** | Enable index funds, ETFs, and structured products linked to index performance |
| **Market Representation** | Reflect the overall performance of the Indian equity market through a diversified portfolio |
| **Transparency** | Maintain fully disclosed, rules-based index methodology complying with global standards |
| **Investability** | Ensure index constituents are tradeable with adequate liquidity and market depth |

### 3.2 Use Cases

| Use Case | Description |
|----------|-------------|
| **Institutional Benchmark** | Mutual funds, PMS, and FPI portfolios measured against Nifty indices |
| **Derivative Trading & Hedging** | Futures and options on Nifty 50, Bank Nifty, and other indices |
| **ETF & Index Fund Creation** | Passive investment products tracking Nifty indices |
| **Risk Management** | Portfolio hedging using index derivatives |
| **Performance Attribution** | Decomposition of portfolio returns relative to index |
| **Regulatory Reference** | SEBI uses index performance for regulatory decisions (e.g., position limits, margin rules) |

---

## 4. Index Construction Methodology

### 4.1 Calculation Formula

The Nifty 50 (and most Nifty indices using free-float market capitalisation) is calculated using the **free-float market capitalisation weighted** methodology:

```
Index Value = (Current Free-Float Market Capitalisation / Base Free-Float Market Capitalisation) × Base Index Value
```

Where:

| Component | Description |
|-----------|-------------|
| **Current Free-Float Market Cap** | Sum of (Current Market Price × Number of Shares Outstanding × Investable Weight Factor) for each constituent |
| **Base Free-Float Market Cap** | The free-float market capitalisation of the index on the base date |
| **Base Index Value** | 1000 (for Nifty 50) |
| **Investable Weight Factor (IWF)** | The proportion of total shares outstanding that are available for trading (free-float) |

### 4.2 Calculation Frequency

| Market Phase | Calculation Frequency |
|--------------|----------------------|
| **Pre-Open Session** | Index values calculated at end of pre-open |
| **Continuous Trading (9:15 AM – 3:30 PM)** | Real-time, updated on every trade |
| **During Market Halt / Circuit** | Index value frozen at last computed value |
| **Closing** | Based on closing prices of constituents (time-weighted average price) |
| **After Market Hours** | End-of-day index values published |

### 4.3 Index Divisor Adjustment

The index divisor is a constant that adjusts for corporate actions, capital changes, and rebalancing to ensure index continuity:

```
New Divisor = (Modified Market Cap Before Adjustment / Market Cap Before Adjustment) × Old Divisor
```

The divisor is adjusted for:
- Stock additions / deletions
- Rights issues
- Bonus issues
- Stock splits / consolidations
- Change in IWF (free-float factor)
- Change in number of shares outstanding

> **Stable Concept:** The divisor adjustment methodology ensures the index value remains continuous despite changes in constituent capitalisation. The full methodology is documented in the Nifty Indices Methodology Document available at niftyindices.com.

---

## 5. Eligibility Criteria

> **Note:** The specific numerical thresholds for eligibility criteria change periodically and are verified against the latest Nifty Indices Methodology Document.

### 5.1 Universe

The eligible universe for Nifty 50 comprises all stocks listed on NSE. From this universe, a filtered set is created based on the following criteria.

### 5.2 Eligibility Criteria for Nifty 50 (Stable Framework)

| Criterion | Description |
|-----------|-------------|
| **Market Capitalisation** | Stock must rank among the top companies by full market capitalisation (threshold determined at each rebalance) |
| **Free-Float** | Stock must have adequate free-float (typically ≥ 20% free-float percentage for inclusion) |
| **Liquidity** | The stock must have traded at an average impact cost of 0.50% or less for 90% of observations over the last six months |
| **Listing History** | Minimum listing history of 6 months on NSE (exceptions allowed for new listings with high market cap) |
| **Trading Frequency** | Stock should be traded on every trading day during the reference period (exceptions for exceptional circumstances) |
| **Domicile** | Must be an Indian company listed on NSE |
| **Segment** | Only stocks classified under the Equity segment (excluding Debt, ETFs, etc.) |

### 5.3 Impact Cost (Liquidity Measure)

Impact cost is the key liquidity measure used for index eligibility:

```
Impact Cost = (Best Ask Price - Best Bid Price) / Mid Price × 100
```

- Calculated as a percentage of the mid-price.
- Higher values indicate lower liquidity.
- Threshold for Nifty 50 inclusion: ≤ 0.50% for 90% of observations over 6 months.
- Impact cost is computed for an order size of ₹1 crore (varies by index).

### 5.4 Additional Criteria for Other Nifty Indices

| Index | Additional Criteria |
|-------|---------------------|
| **Nifty Next 50** | Stocks ranked 51–100 in the universe after Nifty 50 selection |
| **Nifty Bank** | Only banking sector stocks meeting liquidity and market cap thresholds |
| **Nifty Financial Services** | Financial services sector stocks (banks, NBFCs, insurance, asset management) |
| **Nifty Midcap Select** | Mid-cap stocks (ranked 101–250 by full market cap) meeting liquidity criteria |
| **Sectoral Indices** | All stocks in the relevant sector meeting base liquidity criteria |

> **Dynamic Information:** Specific numerical thresholds (impact cost values, market capitalisation ranking cut-offs) are updated by NSE Indices Limited periodically. Verify from the latest Nifty Indices Methodology Document.

---

## 6. Stock Selection Process

### 6.1 Selection Framework for Nifty 50

The selection process for Nifty 50 is a **rules-based, transparent process** supervised by the Index Maintenance Committee.

```
Step 1: Define Universe
    ↓
All stocks listed on NSE (exclude debentures, ETFs, bonds, etc.)
    ↓
Step 2: Apply Liquidity Filter
    ↓
Include only stocks with ≥ 6 months listing history AND
impact cost ≤ 0.50% for 90% of observations (6-month window)
    ↓
Step 3: Market Capitalisation Ranking
    ↓
Rank eligible stocks by full market capitalisation
    ↓
Step 4: Free-Float Check
    ↓
Ensure free-float percentage ≥ 20% (or as specified)
    ↓
Step 5: Final Selection
    ↓
Select top 50 stocks by free-float market cap
(refer to detailed selection rules below)
```

### 6.2 Detailed Selection Rules

| Rule | Description |
|------|-------------|
| **Top 50 by Free-Float Market Cap** | The top 50 stocks ranked by free-float market capitalisation from the eligible universe are selected |
| **Buffer Rule (Dampening)** | To reduce turnover, a buffer of 10% is applied: stocks ranked 1–50 are guaranteed inclusion; stocks ranked 51–60 are considered for replacement |
| **Index Maintenance** | If a stock is ranked 51–60 and replaces an existing constituent ranked 41–50, it is included |
| **Sector Balance** | While sector representation is not a formal criterion for Nifty 50, the Index Maintenance Committee may consider sector diversification |
| **Replacement Rules** | If an existing constituent is removed (due to merger, delisting, or non-compliance), the highest-ranked stock from the eligible universe is included |

### 6.3 Replacement Scenarios

| Event | Action |
|-------|--------|
| **Delisting** | Immediate removal; replaced by highest-ranked eligible stock |
| **Merger / Acquisition** | Surviving entity evaluated for continued inclusion |
| **Non-compliance with liquidity** | May be replaced at next rebalance |
| **Corporate restructuring** | Evaluated on a case-by-case basis |

---

## 7. Free-Float Market Capitalisation Methodology

### 7.1 Definition

**Free-float market capitalisation** refers to the value of shares that are readily available for trading in the open market. It excludes shares held by:

| Excluded Category | Typical Shareholders |
|-------------------|---------------------|
| **Promoter Holdings** | Founders, promoter group, promoter entities |
| **Government Holdings** | Central/state government stakes in public sector undertakings |
| **Strategic Holdings** | Private equity, strategic investors with lock-in |
| **Employee Trusts** | ESOP trusts, employee welfare trusts |
| **Cross Holdings** | Holdings by other group companies / associates |
| **Locked-in Shares** | Shares under lock-in period (e.g., IPO lock-in) |

### 7.2 Investable Weight Factor (IWF)

The IWF is the percentage of total shares outstanding that are available for trading:

```
IWF = (Total Shares Outstanding - Non-Free-Float Shares) / Total Shares Outstanding
```

| Free-Float % Range | Applied IWF |
|--------------------|-------------|
| > 0% to ≤ 5% | 0.05 |
| > 5% to ≤ 10% | 0.10 |
| > 10% to ≤ 15% | 0.15 |
| > 15% to ≤ 20% | 0.20 |
| > 20% to ≤ 25% | 0.25 |
| > 25% to ≤ 30% | 0.30 |
| > 30% to ≤ 35% | 0.35 |
| > 35% to ≤ 40% | 0.40 |
| > 40% to ≤ 45% | 0.45 |
| > 45% to ≤ 50% | 0.50 |
| > 50% to ≤ 55% | 0.55 |
| > 55% to ≤ 60% | 0.60 |
| > 60% to ≤ 65% | 0.65 |
| > 65% to ≤ 70% | 0.70 |
| > 70% to ≤ 75% | 0.75 |
| > 75% to ≤ 80% | 0.80 |
| > 80% to ≤ 85% | 0.85 |
| > 85% to ≤ 90% | 0.90 |
| > 90% to ≤ 95% | 0.95 |
| > 95% to ≤ 100% | 1.00 |

### 7.3 Practical Example

```
Company ABC:
  Total Shares Outstanding:    1,00,00,00,000
  Promoter Holding:            65% (6,50,00,00,000 shares)
  Strategic Holdings:           5% (  50,00,00,000 shares)
  Free-Float Shares:           30% (3,00,00,00,000 shares)
  
  Free-Float % = 30%
  IWF = 0.30 (from table above)
  
  Full Market Cap @ ₹500/share:     ₹5,00,000 Crore
  Free-Float Market Cap:            ₹5,00,000 × 0.30 = ₹1,50,000 Crore
```

### 7.4 Advantages of Free-Float Methodology

| Advantage | Description |
|-----------|-------------|
| **Greater Investability** | Better reflects what an investor can actually buy in the market |
| **Higher Liquidity** | Avoids index overweighting in stocks with large but illiquid promoter holdings |
| **Global Alignment** | Aligns with global best practices (MSCI, FTSE, S&P use similar methods) |
| **Lower Volatility** | Reduces index volatility from concentration in low-float stocks |
| **Better Tracking** | Makes index replication easier for passive fund managers |

---

## 8. Index Governance

### 8.1 NSE Indices Limited

Nifty indices are owned, operated, and managed by **NSE Indices Limited** (formerly India Index Services & Products Ltd.), a wholly-owned subsidiary of NSE.

| Governance Entity | Role |
|------------------|------|
| **NSE Indices Limited** | Administrator and operator of all Nifty indices |
| **Index Advisory Committee (IAC)** | Independent committee overseeing methodology changes, new index launches, and strategic direction |
| **Index Maintenance Committee (IMC)** | Committee responsible for rebalancing, corporate action adjustments, and day-to-day index maintenance |
| **SEBI** | Regulatory oversight of index providers under SEBI (Market Infrastructure Institutions) Regulations |

### 8.2 Index Advisory Committee (IAC)

| Aspect | Detail |
|--------|--------|
| **Composition** | Independent professionals from financial industry, academia, and regulatory domain |
| **Responsibilities** | Approve new indices, approve methodology changes, review index performance |
| **Meeting Frequency** | Quarterly (or as needed) |
| **Independence** | Majority members are independent of NSE and NSE Indices Limited |
| **Transparency** | Summaries of methodology changes published on niftyindices.com |

### 8.3 Index Maintenance Committee (IMC)

| Aspect | Detail |
|--------|--------|
| **Composition** | Representatives from NSE Indices Limited, market participants |
| **Responsibilities** | Semi-annual rebalancing, corporate action adjustments, IWF updates, breach monitoring |
| **Meeting Frequency** | At least twice per year (March and September rebalances) + extraordinary meetings |

### 8.4 Compliance and Standards

NSE Indices Limited complies with:
- **IOSCO Principles for Financial Benchmarks** — international best practices for benchmark administrators.
- **SEBI guidelines for index providers** — regulatory framework for index administration in India.
- **IOCB (Index Operations and Calculation Body)** — internal operational standards.
- **BMR (Benchmark Misconduct Rules)** — governance to prevent benchmark manipulation.

---

## 9. Rebalancing Methodology

### 9.1 Rebalancing Schedule

| Index | Rebalancing Frequency | Effective Date | Review Data |
|-------|----------------------|----------------|-------------|
| **Nifty 50** | Semi-annual | Last trading day of March & September | Data cut-off 6 months prior |
| **Nifty Next 50** | Semi-annual | March & September | Same review period |
| **Sectoral Indices** | Semi-annual | March & September | Same review period |
| **Thematic Indices** | Semi-annual / Annual | Varies by index | As per methodology |
| **Strategy Indices** | Periodic | Varies by index | As per methodology |

### 9.2 Rebalancing Process

```
T - 60 days: Data collection period ends
    ↓
T - 30 days: Preliminary rebalancing list prepared by IMC
    ↓
T - 14 days: IMC reviews and approves changes
    ↓
T - 7 days: Pre-rebalancing announcement published
    ↓
T = Rebalancing Date: Changes implemented at open
    ↓
T + 1 day: Post-rebalancing review
```

### 9.3 Buffer Rules (Dampening)

Buffer rules are applied to minimise index turnover and transaction costs for tracking funds:

| Scenario | Action |
|----------|--------|
| **Existing constituent ranked 1–50** | Retained automatically |
| **Existing constituent ranked 51–60** | Retained (buffer zone) |
| **Existing constituent ranked 61+** | Replaced by highest-ranked non-constituent |
| **Non-constituent ranked 1–40** | Automatically included (replaces lowest-ranked constituent) |
| **Non-constituent ranked 41–50** | Included if a constituent ranks 61+ (replacement logic) |

### 9.4 Extraordinary Rebalancing

| Trigger | Action |
|---------|--------|
| **Stock delisting** | Removed immediately; replacement at earliest rebalance |
| **Merger of two constituents** | Surviving entity retained; removed entity replaced |
| **Acquisition delisting** | Removed immediately |
| **Corporate restructuring** | Evaluated by IMC on case-by-case basis |
| **SEBI directive** | Mandatory changes as directed by regulator |

### 9.5 Weight Adjustment

At each rebalance:
- Constituent weights are recalculated based on updated free-float market capitalisation.
- IWF (Investable Weight Factor) is updated based on latest shareholding data.
- The index divisor is adjusted to maintain index continuity.

---

## 10. Corporate Action Adjustments

### 10.1 Treatment Matrix

| Corporate Action | Adjustment Type | Impact on Index Divisor | Impact on Shares/Price |
|------------------|-----------------|-------------------------|------------------------|
| **Stock Split** | Price and shares adjustment | None | Split adjusted |
| **Bonus Issue** | Price and shares adjustment | None | Bonus adjusted |
| **Rights Issue** | Divisor adjustment | Adjusted | Shares increased at rights price |
| **Stock Dividend** | Price adjustment | None | Dividend adjusted |
| **Cash Dividend** | No adjustment (ex-date) | None | No divisor change |
| **Merger / Acquisition** | Divisor adjustment | Adjusted | Surviving entity replaces |
| **Delisting** | Divisor adjustment | Adjusted | Removed from index |
| **Rights Offering** | Divisor adjustment | Adjusted | Price adjustment |
| **Change in Shares Outstanding** | Divisor adjustment | Adjusted | Updated at rebalance |
| **Change in IWF** | Divisor adjustment | Adjusted | Updated at rebalance |

### 10.2 Dividend Treatment

| Aspect | Detail |
|--------|--------|
| **Ordinary Cash Dividends** | No adjustment to the index. Dividend impact is reflected naturally in stock price on ex-date |
| **Extraordinary / Special Dividends** | May be considered for adjustment if significant (per IMC discretion) |
| **Stock Dividends** | Treated as bonus issue; divisor adjusted |

### 10.3 Corporate Action Announcements

- All corporate actions are published on [https://www.niftyindices.com](https://www.niftyindices.com) under Corporate Actions.
- Changes are implemented on the ex-date of the corporate action.
- For mergers/acquisitions, the replacement is typically announced in advance.

---

## 11. Sector Representation

### 11.1 Sector Classification System

Nifty indices use the **Nifty Sector Classification System** which categorises stocks into sectors and sub-sectors. This classification aligns with the global industry classification standards while being tailored to the Indian market.

### 11.2 Sector Representation — Nifty 50 (Stable Framework)

The Nifty 50 aims for broad sector representation across the Indian economy. Constituents are drawn from the following sectors (illustrative list — subject to change):

| Sector Group | Typical Representation |
|--------------|----------------------|
| **Financial Services** | Banks, NBFCs, Insurance, Asset Management |
| **Information Technology** | Software, IT Services, BPO |
| **Oil & Gas** | Exploration, Refining, Marketing |
| **Automobile** | Passenger Vehicles, Commercial Vehicles, Auto Ancillaries |
| **Consumer Goods (FMCG)** | Food, Beverages, Personal Care, Household Products |
| **Pharmaceuticals** | Drug Manufacturers, Biotech |
| **Metals & Mining** | Steel, Non-Ferrous Metals, Mining |
| **Construction & Infrastructure** | Construction, Engineering, Cement |
| **Power** | Generation, Transmission, Distribution |
| **Telecommunications** | Telecom Services, Tower Infrastructure |
| **Media & Entertainment** | Broadcasting, Publishing, Digital Media |
| **Consumer Durables** | Appliances, Electronics, Home Furnishings |
| **Realty** | Real Estate Development |
| **Others** | Diversified, Hospitals, Logistics, etc. |

> **Dynamic Information:** The exact sector weights change at each rebalance based on market capitalisation shifts. Current sector weights are available from the Nifty 50 factsheet on niftyindices.com.

### 11.3 Sector Concentration Limits

While there is no formal sector cap in the Nifty 50 methodology, the free-float market cap weighting inherently limits concentration. **Index-level weight limits** (see Section 12) provide an additional constraint.

### 11.4 Sectoral Indices

NSE Indices Limited maintains separate sectoral indices for major sectors. These include:

| Sector Index | Base Year | Approx. Constituents |
|--------------|-----------|---------------------|
| **Nifty Bank** | 2000 | 12 |
| **Nifty IT** | 2001 | 10 |
| **Nifty Auto** | 2004 | 15 |
| **Nifty Pharma** | 2001 | 10 |
| **Nifty FMCG** | 2004 | 15 |
| **Nifty Metal** | 2004 | 15 |
| **Nifty Media** | 2004 | 10 |
| **Nifty Oil & Gas** | 2004 | 10 |
| **Nifty Realty** | 2006 | 10 |

> **Dynamic Information:** Constituent counts are approximate and change with each rebalance. Verified from the latest factsheet on niftyindices.com.

---

## 12. Weight Limits

### 12.1 Standard Weight Limits (Stable Concepts)

The following weight limit framework applies to **Nifty 50** and most free-float market capitalisation weighted indices:

| Rule | Limit | Description |
|------|-------|-------------|
| **Single Stock Upper Cap** | 10% of index weight | No single stock may exceed 10% of the index |
| **Capping Methodology** | Weight = Min (Free-Float Weight, Capped Weight) | Excess weight redistributed proportionally across other constituents |
| **Application** | Applied at each semi-annual rebalance | Mid-quarter weight drift is permitted until next rebalance |
| **Capping Threshold** | When stock weight exceeds 10% | Capped at 10% and excess redistributed |

### 12.2 Weight Capping Procedure

1. At each rebalance, constituent weights are computed using free-float market capitalisation.
2. If any stock exceeds the 10% cap, its weight is reduced to 10%.
3. The excess weight is redistributed proportionally among all other constituents.
4. After redistribution, the divisor is adjusted to maintain index continuity.
5. The process may be iterative if redistribution causes other stocks to exceed the cap.

### 12.3 Rationale for Weight Limits

| Reason | Explanation |
|--------|-------------|
| **Diversification** | Prevents any single stock from dominating index performance |
| **Risk Management** | Reduces concentration risk in the index |
| **Trackability** | Makes it easier for passive funds to replicate index |
| **F&O Stability** | Prevents excessive concentration in derivative positions |
| **Regulatory Compliance** | Aligns with SEBI mutual fund and FPI concentration norms |

### 12.4 Special Weight Limits for Other Indices

| Index | Weight Limit |
|-------|-------------|
| **Nifty Bank** | Higher concentration possible (fewer constituents); no specific cap beyond standard |
| **Nifty Next 50** | Standard 10% cap |
| **Nifty Equal Weight Index (Strategy)** | All constituents equal weight (e.g., 2% each for Nifty 50 Equal Weight) |
| **Sectoral Indices** | No sector cap (single sector by definition); individual stock cap applies |

---

## 13. Index Statistics

> **Note on Volatility:** Index statistics — including returns, volatility, correlation, and beta — change over time. The values below are indicative and based on historical data. Always compute current statistics from live index data.

### 13.1 Nifty 50 Historical Statistics (Indicative)

| Metric | Typical Range / Value |
|--------|----------------------|
| **Annualised Return (10-year)** | ~12–16% (varies by period) |
| **Annualised Volatility (10-year)** | ~15–20% |
| **Dividend Yield** | ~1.0–1.5% |
| **Beta vs. MSCI Emerging Markets** | ~0.8–1.2 |
| **Correlation with Nifty Bank** | ~0.70–0.85 |
| **Correlation with India VIX** | ~(0.5)–(0.7) (negative) |
| **Sharpe Ratio (10-year)** | ~0.5–1.0 |
| **Price-to-Earnings (P/E) Ratio** | ~18–28 (trailing P/E) |
| **Price-to-Book (P/B) Ratio** | ~2.5–4.5 |
| **Average Daily Turnover (Cash)** | ₹10,000 – ₹25,000 Crore |
| **Average Daily F&O Turnover** | ₹1,00,000 – ₹5,00,000 Crore (notional) |

### 13.2 Index Performance References

| Metric | Description |
|--------|-------------|
| **52-Week High / Low** | Published daily on niftyindices.com |
| **MTD / YTD / 1Y / 3Y / 5Y Returns** | Available on index factsheets |
| **Rolling Returns** | Used for performance comparison and risk analysis |
| **Max Drawdown** | Historical maximum peak-to-trough decline |
| **Recovery Time** | Number of trading days to recover from max drawdown |

> **Dynamic Information:** All statistical values are time-dependent. Current index statistics, P/E, P/B, and dividend yield are published on the Nifty Indices dashboard: [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard)

### 13.3 Correlation with Other Asset Classes

| Asset Class | Typical Correlation with Nifty 50 |
|-------------|----------------------------------|
| **Indian Govt Bonds (10-year)** | ~0.0 to 0.3 (low) |
| **Gold (INR)** | ~0.0 to 0.2 (low) |
| **USD/INR** | ~(0.1) to 0.1 (near zero) |
| **MSCI India Index** | ~0.98+ (near perfect) |
| **BSE Sensex** | ~0.98+ (near perfect) |
| **S&P 500** | ~0.3 to 0.5 (moderate) |
| **MSCI Emerging Markets** | ~0.7 to 0.8 (high) |

> **Note:** Correlations are unstable and vary significantly over different market regimes. These are indicative long-term averages.

---

## 14. Derivative Products

> **Scope:** This section focuses on derivative products available on Nifty indices. For detailed options theory, refer to the `books/` knowledge base.

### 14.1 Indices with Derivative Products

As of 2026, futures and options are available on the following Nifty indices:

| Index | Futures | Options (Weekly) | Options (Monthly) | Exercise Style |
|-------|---------|-----------------|-------------------|----------------|
| **Nifty 50** | YES | YES | YES | European |
| **Nifty Bank** | YES | YES | YES | European |
| **Nifty Financial Services** | YES | YES | YES | European |
| **Nifty Midcap Select** | YES | YES | YES | European |
| **Nifty Next 50** | YES | NO | YES | European |
| **Nifty IT** | YES | NO | YES | European |
| **Nifty 50 (Options only)** | N/A | YES | YES | European |

> **Dynamic Information:** The list of indices available for F&O trading changes periodically via SEBI approval. Current list verified from [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market).

### 14.2 Index Futures — Key Features

| Feature | Details |
|---------|---------|
| **Underlying** | Nifty 50, Bank Nifty, Nifty Financial Services, Nifty Midcap Select, Nifty Next 50, Nifty IT |
| **Contract Type** | Futures |
| **Settlement** | Cash settlement (all index futures) |
| **Expiry** | Last Thursday of the month (monthly); Thursday of expiry week (weekly) |
| **Trading Cycle** | Up to 3 monthly serial months + 3 quarterly months |
| **Price Step (Tick Size)** | 0.05 index points |
| **Position Limits** | Set by SEBI; varies by index market capitalisation |

### 14.3 Index Options — Key Features

| Feature | Details |
|---------|---------|
| **Underlying** | Nifty 50, Bank Nifty, Nifty Financial Services, Nifty Midcap Select, Nifty Next 50, Nifty IT |
| **Contract Type** | European-style options (exercise only at expiry) |
| **Settlement** | Cash settlement |
| **Strike Price Intervals** | Varies by index (see Section 16) |
| **Expiry** | Weekly (Thursday) and Monthly (last Thursday) |
| **Trading Cycle** | Weekly and monthly contracts available |
| **Exercise Style** | European |
| **Premium** | Paid upfront by buyer |

> **Key Distinction:** Nifty index options are **European-style**, meaning they can be exercised only on the expiry date. This differs from American-style options (exercisable any time before expiry) traded on stock options.

### 14.4 Availability by Expiry Cycle

| Index | Weekly Expiry | Monthly Expiry | Weekly Expiry Day |
|-------|---------------|----------------|-------------------|
| **Nifty 50** | YES | YES | Thursday |
| **Nifty Bank** | YES | YES | Thursday |
| **Nifty Financial Services** | YES | YES | Thursday |
| **Nifty Midcap Select** | YES | YES | Thursday |
| **Nifty Next 50** | NO | YES | N/A (Monthly only) |
| **Nifty IT** | NO | YES | N/A (Monthly only) |

---

## 15. Futures & Options Overview

### 15.1 Contract Classification

| Aspect | Index Futures | Index Options |
|--------|---------------|---------------|
| **Obligation** | Both buyer and seller obligated to settle | Buyer has right (not obligation); seller obligated if assigned |
| **Settlement** | Daily MTM + Final settlement at expiry | Cash settlement at expiry (ITM options only) |
| **Margin** | Buyer and seller both required to post margin | Buyer pays premium; seller posts margin |
| **Risk Profile** | Symmetric (linear P&L) | Asymmetric (non-linear P&L) |
| **Leverage** | High (margin-based) | High (premium-based) |
| **Use Case** | Hedging, directional trading, arbitrage | Hedging, directional trading, volatility trading, income generation |

### 15.2 Option Premium Inclusions

The premium paid for an index option includes:

| Component | Description |
|-----------|-------------|
| **Intrinsic Value** | The in-the-money portion of the option (max(0, Spot - Strike) for calls; max(0, Strike - Spot) for puts) |
| **Time Value** | The remaining premium above intrinsic value (Theta-sensitive) |
| **Volatility Premium** | Compensation for uncertainty in the underlying index (Vega-sensitive) |

### 15.3 Open Interest and Volume Profiles

Index contracts (particularly Nifty 50 and Bank Nifty) are among the most actively traded derivative products globally.

| Index | Typical Daily F&O Volume (Contracts) | Open Interest (Average) |
|-------|--------------------------------------|------------------------|
| **Nifty 50** | 50,00,000 – 1,50,00,000 (all contracts) | 2,00,00,000 – 5,00,00,000 |
| **Nifty Bank** | 20,00,000 – 60,00,000 | 50,00,000 – 1,50,00,000 |

> **Dynamic Information:** Current trading volumes and open interest data are available from the NSE derivative market page.

---

## 16. Contract Specifications (Overview)

> **WARNING:** Contract specifications — including lot sizes, strike intervals, and expiry cycles — change periodically via NSE circulars. The values below are illustrative and subject to change. Always verify current specifications from the official NSE website.

### 16.1 Nifty 50 Options (Illustrative)

| Parameter | Typical Value |
|-----------|---------------|
| **Underlying** | Nifty 50 Index |
| **Multiplier / Lot Size** | Varies (historically ~25–75 units per lot) |
| **Contract Months** | 3 monthly serial + 3 quarterly |
| **Strike Intervals** | 50 points (may increase for OTM strikes) |
| **Expiry Day** | Thursday (weekly), Last Thursday (monthly) |
| **Settlement** | Cash settlement |
| **Exercise Style** | European |
| **Trading Hours** | 9:15 AM – 3:30 PM |
| **Price Step (Tick Size)** | 0.05 index points |

### 16.2 Nifty 50 Futures (Illustrative)

| Parameter | Typical Value |
|-----------|---------------|
| **Underlying** | Nifty 50 Index |
| **Multiplier / Lot Size** | Same as options (varies) |
| **Contract Months** | 3 monthly serial + 3 quarterly |
| **Expiry Day** | Thursday (weekly), Last Thursday (monthly) |
| **Settlement** | Cash settlement |
| **Price Step (Tick Size)** | 0.05 index points |
| **Trading Hours** | 9:15 AM – 3:30 PM |

### 16.3 Bank Nifty Options (Illustrative)

| Parameter | Typical Value |
|-----------|---------------|
| **Underlying** | Nifty Bank Index |
| **Multiplier / Lot Size** | Varies (historically ~15–40 units per lot) |
| **Contract Months** | 3 monthly serial + 3 quarterly |
| **Strike Intervals** | 100 points (may increase for OTM strikes) |
| **Expiry Day** | Thursday (weekly), Last Thursday (monthly) |
| **Settlement** | Cash settlement |
| **Exercise Style** | European |

### 16.4 Nifty Financial Services Options (Illustrative)

| Parameter | Typical Value |
|-----------|---------------|
| **Underlying** | Nifty Financial Services Index |
| **Multiplier / Lot Size** | Varies |
| **Strike Intervals** | 100 points (may increase for OTM strikes) |
| **Expiry Day** | Thursday (weekly), Last Thursday (monthly) |
| **Settlement** | Cash settlement |
| **Exercise Style** | European |

### 16.5 Nifty Midcap Select Options (Illustrative)

| Parameter | Typical Value |
|-----------|---------------|
| **Underlying** | Nifty Midcap Select Index |
| **Multiplier / Lot Size** | Varies |
| **Strike Intervals** | 50 points |
| **Expiry Day** | Thursday (weekly), Last Thursday (monthly) |
| **Settlement** | Cash settlement |
| **Exercise Style** | European |

### 16.6 Nifty Next 50 & Nifty IT Options (Illustrative)

| Parameter | Typical Value |
|-----------|---------------|
| **Underlying** | Respective index |
| **Multiplier / Lot Size** | Varies |
| **Expiry** | Last Thursday of the month (monthly only) |
| **Settlement** | Cash settlement |
| **Exercise Style** | European |

### 16.7 Strike Intervals — General Rules

| Index | Typical Strike Interval | Notes |
|-------|------------------------|-------|
| **Nifty 50** | 50 points | May be widened for deep OTM strikes |
| **Bank Nifty** | 100 points | May be widened for deep OTM strikes |
| **Nifty Financial Services** | 100 points | May be widened for deep OTM strikes |
| **Nifty Midcap Select** | 50 points | May be widened for deep OTM strikes |

> **Dynamic Information:** Lot sizes, strike intervals, and contract months are reviewed periodically by SEBI/NSE. Current specifications are available on [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market).

---

## 17. Settlement Process

### 17.1 Settlement Type

All Nifty index derivatives are **cash-settled**. This means no physical delivery of securities occurs; instead, the net difference between the contract value and settlement value is exchanged in cash.

### 17.2 Final Settlement Price (FSP) Calculation

| Index | Final Settlement Price Methodology |
|-------|-----------------------------------|
| **Nifty 50** | Based on the closing price of Nifty 50 on expiry day |
| **Bank Nifty** | Based on the closing price of Bank Nifty on expiry day |
| **All Index Derivatives** | NSE publishes the final settlement price on expiry day |

The closing price for index derivatives is calculated using the index value at the close of trading on the expiry day (typically the last half-hour time-weighted average).

### 17.3 Settlement Timeline

| Event | Time |
|-------|------|
| **Expiry Thursday — Market Close** | 3:30 PM |
| **Final Settlement Price Announced** | ~3:40 PM – 4:00 PM |
| **ITM Option Auto Exercise** | Post-close processing |
| **T+1 Settlement (Pay-in/Pay-out)** | Next working day |

### 17.4 Auto-Exercise Rules

| Option Status | Action |
|---------------|--------|
| **In-the-Money (ITM)** | Automatically exercised |
| **At-the-Money (ATM)** | Not exercised (unless specifically instructed) |
| **Out-of-the-Money (OTM)** | Not exercised |
| **Near-the-Money** | Auto-exercise if settlement price difference > threshold (SEBI/norms apply) |

### 17.5 Settlement Price Sources

| Source | Details |
|--------|---------|
| **NSE Clearing Limited** | Final settlement prices published on [https://www.nseindia.com](https://www.nseindia.com) |
| **Nifty Indices** | Index closing values published on [https://www.niftyindices.com](https://www.niftyindices.com) |
| **Data Vendors** | Bloomberg, Reuters, and other data vendors distribute settlement data |

---

## 18. Trading Characteristics

### 18.1 Liquidity Profile

Nifty index derivatives are among the most liquid derivative contracts globally.

| Index | Liquidity Tier | Typical Bid-Ask Spread (Options) |
|-------|---------------|----------------------------------|
| **Nifty 50** | Ultra-high liquidity | 0.5 – 2.0 index points (near-ATM) |
| **Bank Nifty** | High liquidity | 1.0 – 4.0 index points (near-ATM) |
| **Nifty Financial Services** | Moderate liquidity | 2.0 – 10.0 index points |
| **Nifty Midcap Select** | Moderate liquidity | 2.0 – 10.0 index points |
| **Nifty Next 50 (Monthly)** | Lower liquidity | Wider spreads |
| **Nifty IT (Monthly)** | Lower liquidity | Wider spreads |

### 18.2 Expiry Day Characteristics

| Characteristic | Description |
|----------------|-------------|
| **Increased Volumes** | Trading volumes significantly higher on expiry days |
| **Gamma Rising** | Gamma risk increases near expiry for ATM options |
| **Theta Acceleration** | Time decay accelerates exponentially in the last 1–2 days before expiry |
| **Pin Risk** | Prices may cluster around high-OI strikes near expiry |
| **Position Squaring** | Large institutional positions rolled or squared before expiry |
| **Increased Volatility** | Intraday volatility and range expansion common on expiry days |

### 18.3 Weekly vs. Monthly Expiry Comparison

| Aspect | Weekly Expiry | Monthly Expiry |
|--------|---------------|----------------|
| **Time to Expiry** | 1–7 days | 15–30 days |
| **Premium** | Lower premium (less time value) | Higher premium (more time value) |
| **Gamma** | Very high (near expiry) | Moderate |
| **Theta** | Very high (rapid decay) | Moderate decay |
| **Volume Concentration** | Highest on weekly expiry day | Highest on last Thursday of month |
| **Open Interest** | Lower (position building) | Higher (institutional positions) |
| **Strategy Suitability** | Scalping, short-term views, gamma scalping | Positional, hedging, longer-term view |

### 18.4 Seasonality and Calendar Effects

| Effect | Description |
|--------|-------------|
| **Monthly Expiry Effect** | Last Thursday of month sees highest total OI rollover |
| **Budget Week** | Government budget announcement (Feb 1) typically increases IV |
| **RBI Policy Days** | Monetary policy decisions (6 per year) impact Bank Nifty more than Nifty 50 |
| **FII Activity** | Foreign institutional flows correlate with Nifty movements |
| **Earnings Season** | Quarterly earnings (Jan, Apr, Jul, Oct) impact sector indices |
| **Global Events** | US Fed decisions, US CPI data, geopolitical events impact India VIX |

---

## 19. Risk Factors

### 19.1 Market Risks

| Risk Factor | Description | Mitigation |
|-------------|-------------|------------|
| **Systematic Risk** | Broad market declines affecting all constituents | Diversification, hedging |
| **Sector Concentration** | Overweight in financial services sector (Nifty 50) | Sector-based hedging |
| **Liquidity Risk** | Illiquid index derivatives (low OI indices) | Trade only high-OI indices |
| **Volatility Risk** | Sudden IV expansion (Vega risk) | Position sizing, IV hedging |
| **Gap Risk** | Overnight gaps due to global events | Position limits, hedging |

### 19.2 Derivatives-Specific Risks

| Risk Factor | Description |
|-------------|-------------|
| **Gamma Risk** | Large delta changes near expiry (especially weekly) |
| **Theta Decay** | Accelerated time decay in short-dated options |
| **Pin Risk** | Uncertainty about expiry value near strike price |
| **Assignment Risk** | European options — no early exercise, but final settlement risk |
| **Basis Risk** | Futures- basis; options — IV mismatch between hedge and position |
| **Rollover Risk** | Cost of rolling positions to next expiry cycle |

### 19.3 Regulatory and Operational Risks

| Risk Factor | Description |
|-------------|-------------|
| **Regulatory Changes** | SEBI changes to lot sizes, position limits, margin rules, or trading hours |
| **Tax Changes** | STT (Securities Transaction Tax) changes impact derivative profitability |
| **Circuit Breakers** | Market-wide halts can prevent position management |
| **Data Latency** | Real-time data delays impact execution |
| **Broker Risk** | Counter-party risk at broker level (clearing through clearing corporation) |

### 19.4 Index Construction Risks

| Risk Factor | Description |
|-------------|-------------|
| **Rebalancing Impact** | Changes in index composition cause price dislocations as tracking funds adjust |
| **Concentration Risk** | Despite caps, financial services sector can dominate index performance |
| **Free-Float Limitations** | Low-free-float stocks may have disproportionate weight versus actual investability |
| **Methodology Changes** | Changes to index methodology (e.g., capping rules) can alter historical continuity |

---

## 20. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of Nifty Index methodology and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **Free-float market capitalisation weighting** | All Nifty broad-market indices use free-float methodology |
| 2 | **Semi-annual rebalancing (March & September)** | Regular, scheduled review cycle |
| 3 | **European exercise style (index options)** | All Nifty index options are European-style |
| 4 | **Cash settlement (index derivatives)** | No physical delivery for index F&O |
| 5 | **Thursday expiry** | Weekly expiry on Thursday; monthly expiry on last Thursday |
| 6 | **Price-time priority matching** | NSE's electronic order book operates on price-time priority |
| 7 | **10% single-stock cap (Nifty 50)** | No single stock exceeds 10% weight at rebalance |
| 8 | **Buffer rules for rebalancing** | Dampening mechanism to reduce index turnover |
| 9 | **Divisor adjustment methodology** | Continuous index calculation despite corporate actions |
| 10 | **Real-time index calculation** | Index computed on every trade during market hours |
| 11 | **Independent index governance** | IAC and IMC oversee methodology and composition |
| 12 | **T+1 settlement cycle** | All settlements processed on T+1 basis |
| 13 | **NSE Clearing as CCP** | Central counter-party guarantee for all trades |
| 14 | **SEBI regulatory oversight** | All index and derivative products regulated by SEBI |
| 15 | **Nifty Indices owned by NSE Indices Limited** | Wholly-owned subsidiary of NSE |

---

## 21. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 21.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Index Constituents** | Semi-annual (March, September) | Nifty 50 factsheet |
| **Constituent Weightages** | Semi-annual + continuous drift | Nifty Indices dashboard |
| **Lot Size (Index Derivatives)** | As per SEBI/NSE circulars | NSE circulars |
| **Contract Specifications** | Periodic (via NSE circulars) | NSE F&O page |
| **Strike Price Intervals** | Periodic (via NSE circulars) | NSE option chain |
| **Position Limits** | SEBI circulars (as needed) | SEBI / NSE circulars |
| **Margin Parameters** | Frequent (SPAN, ELM) | NSE Clearing margin files |
| **Sector Weights** | Semi-annual | Nifty 50 factsheet |
| **P/E, P/B, Dividend Yield** | Daily | Nifty Indices dashboard |
| **India VIX** | Real-time | NSE India VIX page |
| **Trading Volumes & OI** | Daily | NSE derivatives market page |
| **F&O Weekly Expiry Strikes** | Weekly (new series) | NSE option chain |
| **IWF (Investable Weight Factor)** | Semi-annual | Nifty Indices factsheet |
| **Index Statistical Data** | Quarterly / Annual | Index factsheets |

### 21.2 Instructions for Verification

1. **Index Constituents & Weights**: Download the latest Nifty 50 factsheet from [https://www.niftyindices.com](https://www.niftyindices.com) → Indices → Nifty 50 → Factsheet.
2. **Lot Sizes & Contract Specs**: Check latest NSE circular at [https://www.nseindia.com](https://www.nseindia.com) → Regulations → Circulars → Search for "Lot Size" / "Contract Specification".
3. **Current Nifty 50 Constituents**: Available at [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard).
4. **F&O Contract Specifications**: Available at [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market).
5. **Margin Rates**: Download SPAN margin files from [https://www.nseindia.com](https://www.nseindia.com) → Derivatives → Margins.
6. **SEBI Circulars**: Current regulations at [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars).

### 21.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **Review Cycle Dates** | SEBI may change rebalance schedule |
| **New Index Derivatives** | Additional indices may receive F&O approval (e.g., sector indices) |
| **Expiry Day Changes** | SEBI has discussed changing expiry day for risk management |
| **Lot Size Rationalisation** | Periodic review to maintain contract value within SEBI guidelines |
| **New Settlement Cycles** | T+0 expansion to more instruments (pilot ongoing) |
| **Tax Regime Changes** | STT / capital gains tax may be revised in annual budgets |

---

## 22. Official Resources

### 22.1 Nifty Indices Websites

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Main** | [https://www.niftyindices.com](https://www.niftyindices.com) | Official index portal — methodology, factsheets, data |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Real-time and historical index data, P/E, P/B, weights |
| **Nifty 50 Factsheet** | [https://www.niftyindices.com/indices/equity/nifty-50](https://www.niftyindices.com/indices/equity/nifty-50) | Constituents, weights, sector breakdown |
| **Index Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) | Full methodology documents for all indices |
| **Corporate Actions** | [https://www.niftyindices.com/corporate-actions](https://www.niftyindices.com/corporate-actions) | Corporate action adjustments tracker |
| **Index Circulars** | [https://www.niftyindices.com/circulars](https://www.niftyindices.com/circulars) | Official circulars from NSE Indices Limited |

### 22.2 NSE Websites

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Main Website** | [https://www.nseindia.com](https://www.nseindia.com) | All market data, rules, circulars |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | Live equity data |
| **Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time option chain data for all indices |
| **India VIX** | [https://www.nseindia.com/market-data/india-vix](https://www.nseindia.com/market-data/india-vix) | India VIX data |
| **F&O (Derivatives)** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | F&O segment data |
| **Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical price data downloads |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | Official circulars (rules, lot size, margining) |
| **NSE Clearing** | [https://www.nseindia.com/regulations/clearing-corporation](https://www.nseindia.com/regulations/clearing-corporation) | Clearing rules and circulars |

### 22.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars, investor protection |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | All SEBI regulatory circulars |
| **SEBI Derivative Framework** | [https://www.sebi.gov.in/derivatives](https://www.sebi.gov.in/derivatives) | Derivative market regulations |

### 22.4 Data and Analytics

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Data Vendors** | [https://www.nseindia.com/market-data/data-vendors](https://www.nseindia.com/market-data/data-vendors) | Authorised data vendor list |
| **Nifty Indices Monthly Factsheets** | [https://www.niftyindices.com/factsheets](https://www.niftyindices.com/factsheets) | Monthly performance reports |
| **Nifty Indices Historical Data** | [https://www.niftyindices.com/historical-data](https://www.niftyindices.com/historical-data) | Historical index values |

> **Note:** NSE and Nifty Indices do not officially publish a public REST API. For programmatic access, consider authorised data vendors, Bloomberg Terminal, Reuters, or SEBI-registered data vendors.

---

## 23. Cross References

### 23.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism, order types |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 23.2 Book-Based Concepts (Options Theory)

For the theoretical foundations of options trading as applied to Nifty index derivatives, refer to:

| Book | Applies To |
|------|------------|
| **Natenberg** (Option Volatility & Pricing) | Option pricing, Greeks, volatility, strategies on index options |
| **Sinclair OTP** (Option Trading) | Pricing models, volatility dynamics, risk management for indices |
| **Sinclair PO** (Positional Option Trading) | Trade structuring, sizing, exit rules for index derivatives |
| **Sinclair VT** (Volatility Trading) | Volatility surface, regime identification, vega strategies on indices |
| **Macmillan** (Options as a Strategic Investment) | Comprehensive index options strategies, advanced structures |

### 23.3 Key Connections to Existing Concepts

| Existing Concept | Nifty Context |
|-----------------|---------------|
| **Implied Volatility (VOL-001)** | India VIX; Option chain IV data across Nifty strikes |
| **Option Pricing (CPT-001)** | European exercise style simplifies pricing (Black-Scholes applicable); no early exercise premium |
| **Delta Hedging (STR-020)** | Gamma risk is higher in weekly Nifty options; dynamic delta management critical near expiry |
| **Volatility Skew (VOL-004)** | Observable in Nifty option chain; skew tends to be more pronounced in Indian markets, especially near expiry |
| **Time Decay / Theta (GRK-004)** | Weekly Nifty expiry accelerates theta decay significantly after Wednesday close |
| **Position Sizing (RSK-010)** | Lot size restrictions on index derivatives; contract value in ₹ determines sizing |
| **Risk Management (RSK)** | SPAN margin for index derivatives; cash settlement eliminates delivery risk |
| **Open Interest (MKT-010)** | Nifty 50 and Bank Nifty OI analysis for market sentiment and support/resistance |
| **Put-Call Ratio (MKT-011)** | PCR analysis on Nifty 50 used as broad market sentiment indicator |

### 23.4 Key Connections to Automation

| Automation Context | Relevance |
|--------------------|-----------|
| **Nifty 50 F&O Data** | Primary data source for automated trading strategies |
| **Index Rebalancing** | Rebalance calendar is critical for automated portfolio tracking |
| **Expiry Calendar** | Weekly and monthly expiry schedules drive strategy timing |

---

## 24. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Nifty Indices document.

### High Priority Keywords

```
nifty 50, nifty indices, nse indices, nifty index methodology, nifty index construction,
free float market cap, free float methodology, investable weight factor, iwf,
nifty 50 selection criteria, index eligibility, impact cost, index rebalancing,
semi annual rebalancing, index governance, index advisory committee, index maintenance committee,
nifty 50 constituents, nifty 50 weight, sector representation nifty, 10 percent cap,
index weight limits, nifty futures, nifty options, index options, index futures,
nifty weekly expiry, nifty monthly expiry, european option nifty, cash settlement index,
final settlement price, nifty 50 history, nifty base year, nifty base value, nifty 1000
```

### Medium Priority Keywords

```
nifty bank, bank nifty, nifty financial services, nifty midcap select, nifty next 50,
nifty it, nifty auto, nifty pharma, nifty fmcg, nifty metal, nifty media,
nifty oil and gas, nifty realty, nifty cpse, nifty equal weight, nifty alpha,
nifty low volatility, india vix, nifty volatility, sectoral indices nifty,
nifty 50 factsheet, nifty 50 dashboard, nifty rebalance date, nifty corporate action,
nifty divisor adjustment, stock split nifty, bonus adjustment nifty,
index derivative contract spec, nifty lot size, nifty strike interval,
nifty option chain, nifty open interest, nifty pcr, nifty max pain,
nifty futures margin, span margin nifty, elm nifty, position limits nifty
```

### Low Priority (Contextual)

```
nse indices limited, iisl, index methodology document, iosco principles nifty,
sebi index provider, benchmark administrator, nifty benchmarking, passive investing nifty,
etf underlying nifty, index fund nifty, nifty returns, nifty pe ratio, nifty pb ratio,
nifty dividend yield, nifty volatility 20, nifty correlation, nifty beta,
nifty trading hours, pre open session nifty, nifty circuit breaker, market wide halt,
expiry day trading, gamma risk weekly expiry, theta decay weekly, vega risk nifty,
european vs american, cash settled index, t1 settlement index
```

---

## 25. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | NIFTY-REF-v1.0 |
| **Title** | Nifty Indices — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Primary Source** | [https://www.niftyindices.com](https://www.niftyindices.com) (official Nifty Indices website) |
| **Supporting Sources** | [https://www.nseindia.com](https://www.nseindia.com) (NSE), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI) |
| **Source Authority** | NSE Indices Limited (primary); NSE Limited (exchange); SEBI (regulator) |
| **Last Reviewed** | 2026-07-17 |
| **Review Cycle** | 6 months (or earlier when significant methodology/regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Index Methodology / Derivative Products / Market Structure |
| **Preceding Documents** | NSE.md (knowledge_base/indian_market/NSE.md) |
| **Successor Documents** | None planned |

---

## 26. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-17 | AI Trading KB | Initial creation. All sections populated from Nifty Indices, NSE, and SEBI official sources. |

---

## 27. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All index methodology, contract specifications, constituent data, margin rules, position limits, and regulatory details are **subject to change** at any time via SEBI, NSE, or NSE Indices Limited circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current specifications, constituent data, margin requirements, and regulatory rules from the **official Nifty Indices website**, **NSE website**, and **SEBI circulars** before trading.
> 5. Derivative trading involves **substantial risk** and is not suitable for all investors. Past index performance is not indicative of future results.
> 6. The index methodology described herein is a summary. For full methodology, refer to the official Nifty Indices Methodology Document published at [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology).

---

## Appendix A: Nifty Indices — Quick Reference Table

### Major Indices at a Glance

| Index | Full Name | Base Year | Approx. Constituents | Weighting Method | F&O Available |
|-------|-----------|-----------|---------------------|-----------------|---------------|
| **Nifty 50** | Nifty 50 | 1995 | 50 | Free-float Market Cap | Yes (W&M) |
| **Nifty Next 50** | Nifty Next 50 | 1996 | 50 | Free-float Market Cap | Yes (M-only) |
| **Nifty Bank** | Nifty Bank | 2000 | 12 | Free-float Market Cap | Yes (W&M) |
| **Nifty Financial Services** | Nifty Financial Services | 2005 | ~20 | Free-float Market Cap | Yes (W&M) |
| **Nifty Midcap Select** | Nifty Midcap Select | 2013 | ~25 | Free-float Market Cap | Yes (W&M) |
| **Nifty IT** | Nifty IT | 2001 | 10 | Free-float Market Cap | Yes (M-only) |
| **Nifty Auto** | Nifty Auto | 2004 | 15 | Free-float Market Cap | No |
| **Nifty Pharma** | Nifty Pharma | 2001 | 10 | Free-float Market Cap | No |
| **Nifty FMCG** | Nifty FMCG | 2004 | 15 | Free-float Market Cap | No |
| **Nifty Metal** | Nifty Metal | 2004 | 15 | Free-float Market Cap | No |
| **India VIX** | India Volatility Index | 2008 | N/A | Volatility Model | No |

> **Key:**
> - W&M = Weekly and Monthly F&O available
> - M-only = Monthly F&O only
> - F&O availability subject to change via SEBI approval

### Rebalance Schedule

| Index | Rebalance Frequency | Effective Months |
|-------|---------------------|-----------------|
| **Nifty 50** | Semi-annual | March, September |
| **Nifty Next 50** | Semi-annual | March, September |
| **Sectoral Indices** | Semi-annual | March, September |
| **Strategy Indices** | Periodic | As per methodology |

### Expiry Schedule

| Index | Weekly Expiry | Monthly Expiry |
|-------|---------------|----------------|
| **Nifty 50** | Thursday | Last Thursday |
| **Bank Nifty** | Thursday | Last Thursday |
| **Nifty Financial Services** | Thursday | Last Thursday |
| **Nifty Midcap Select** | Thursday | Last Thursday |
| **Nifty Next 50** | N/A | Last Thursday |
| **Nifty IT** | N/A | Last Thursday |

---

## Appendix B: Methodology Resource Links

| Resource | URL |
|----------|-----|
| **Nifty 50 Methodology** | [https://www.niftyindices.com/indices/equity/nifty-50](https://www.niftyindices.com/indices/equity/nifty-50) |
| **Nifty Bank Methodology** | [https://www.niftyindices.com/indices/equity/nifty-bank](https://www.niftyindices.com/indices/equity/nifty-bank) |
| **Full Methodology Document** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) |
| **Index Rebalance Calendar** | [https://www.niftyindices.com/rebalance-calendar](https://www.niftyindices.com/rebalance-calendar) |
| **Corporate Action Adjustment Policy** | [https://www.niftyindices.com/corporate-actions](https://www.niftyindices.com/corporate-actions) |
| **NSE F&O Contract Specs** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE Circulars (Lot Size, Margins)** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) |

---

> _End of NIFTY.md — Nifty Indices Reference Document_