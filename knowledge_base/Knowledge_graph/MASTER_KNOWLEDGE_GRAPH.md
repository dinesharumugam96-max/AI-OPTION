# MASTER KNOWLEDGE GRAPH — AI Trading Copilot

> **Document Type:** Master Knowledge Graph — Semantic Backbone  
> **Version:** v2.0.0  
> **Status:** Institutional Release  
> **Last Updated:** 2026-07-20  
> **Maintainer:** AI Trading Copilot Knowledge Engineering  
> **RAG Optimization:** Full — Optimized for Graph Traversal, RAG, AI Agents, Knowledge Expansion  
> **Primary Sources:** McMillan (MAC), Natenberg (NAT), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT), Murphy (MUR), Mark Douglas TIZ (MD)  
> **Secondary Sources:** CBOE, OCC, CME, NSE India, SEBI, Interactive Brokers, CFA Institute, Hull, Taleb  
> **Total Nodes:** 750+  
> **Graph Views:** 13

---

## TABLE OF CONTENTS

1. [Level 0 — Trading](#1-level-0--trading)
2. [Level 1 — 10 Core Domains](#2-level-1--10-core-domains)
3. [Level 2+ — Full Hierarchical Expansion](#3-level-2--full-hierarchical-expansion)
   - [3.1 Market Structure](#31-market-structure)
   - [3.2 Options](#32-options)
   - [3.3 Risk](#33-risk)
   - [3.4 Volatility](#34-volatility)
   - [3.5 Technical Analysis](#35-technical-analysis)
   - [3.6 Psychology](#36-psychology)
   - [3.7 Execution](#37-execution)
   - [3.8 Portfolio](#38-portfolio)
   - [3.9 Decision Making](#39-decision-making)
   - [3.10 Strategy Catalog](#310-strategy-catalog)
4. [Graph Type 1 — Hierarchy Graph](#4-graph-type-1--hierarchy-graph)
5. [Graph Type 2 — Dependency Graph](#5-graph-type-2--dependency-graph)
6. [Graph Type 3 — Concept Relationship Graph](#6-graph-type-3--concept-relationship-graph)
7. [Graph Type 4 — Formula Dependency Graph](#7-graph-type-4--formula-dependency-graph)
8. [Graph Type 5 — Greeks Interaction Graph](#8-graph-type-5--greeks-interaction-graph)
9. [Graph Type 6 — Volatility Interaction Graph](#9-graph-type-6--volatility-interaction-graph)
10. [Graph Type 7 — Strategy Relationship Graph](#10-graph-type-7--strategy-relationship-graph)
11. [Graph Type 8 — Market Mechanics Graph](#11-graph-type-8--market-mechanics-graph)
12. [Graph Type 9 — Risk Flow Graph](#12-graph-type-9--risk-flow-graph)
13. [Graph Type 10 — Trade Lifecycle Graph](#13-graph-type-10--trade-lifecycle-graph)
14. [Graph Type 11 — Decision Flow Graph](#14-graph-type-11--decision-flow-graph)
15. [Graph Type 12 — Portfolio Graph](#15-graph-type-12--portfolio-graph)
16. [Graph Type 13 — Indian Market Graph](#16-graph-type-13--indian-market-graph)
17. [Cross-Reference Index](#17-cross-reference-index)
18. [AI Retrieval Tags Master Index](#18-ai-retrieval-tags-master-index)
19. [Search Aliases Master Table](#19-search-aliases-master-table)
20. [AI Agent Access Matrix](#20-ai-agent-access-matrix)

---

# 1. LEVEL 0 — TRADING

```
                                      ┌─────────────────────────────────────────────────────────────────────────────────────────────┐
                                      │                                    TRADING (T0)                                            │
                                      │      The act of buying and selling financial instruments to generate profit from market     │
                                      │      inefficiencies, directional moves, volatility changes, or risk premiums.              │
                                      └─────────────────────────────────────────────────────────────────────────────────────────────┘
                                            │               │               │           │           │           │           │           │
              ┌─────────────────────────────┘               │               │           │           │           │           │           │
              │                              ┌──────────────┘               │           │           │           │           │           │
              ▼                              ▼                              ▼           ▼           ▼           ▼           ▼           ▼
┌─────────────────────┐ ┌──────────────────────┐ ┌──────────────────┐ ┌──────────┐ ┌────────────┐ ┌────────────┐ ┌─────────┐ ┌────────────────┐
│  Market Structure   │ │       Options        │ │       Risk       │ │Volatility│ │Technical   │ │ Psychology │ │Execution│ │   Portfolio    │
│  (T1-MS)            │ │      (T1-OP)         │ │     (T1-RS)      │ │(T1-VL)   │ │Analysis    │ │  (T1-PY)   │ │(T1-EX)  │ │   (T1-PF)      │
└─────────────────────┘ └──────────────────────┘ └──────────────────┘ └──────────┘ │(T1-TA)     │ └────────────┘ └─────────┘ └────────────────┘
                                                                                   └────────────┘
                                                                                         │
                                                                                         ▼
                                                                              ┌─────────────────────┐
                                                                              │   Decision Making   │
                                                                              │    (T1-DM)          │
                                                                              └─────────────────────┘
```

---

# 2. LEVEL 1 — 10 CORE DOMAINS

| Node ID | Domain | Parent | Definition | Primary Sources | Prerequisites |
|---------|--------|--------|------------|-----------------|---------------|
| T1-MS | Market Structure | T0-Trading | The organization, participants, instruments, and operational framework of financial markets | NAT Ch.1, MAC Ch.1, NSE, SEBI | Basic finance |
| T1-OP | Options | T0-Trading | Contracts granting the right (not obligation) to buy/sell an underlying at a strike price before expiry | NAT Ch.1, SOTP Ch.2, SPO Ch.1, MAC Ch.1 | T1-MS |
| T1-RS | Risk | T0-Trading | The discipline of preserving capital by controlling losses, adjusting positions, and managing risk across multiple dimensions | NAT Ch.9, SOTP Ch.13, SPO Ch.9-10, SVT Ch.8-9, MD Ch.3 | T1-OP |
| T1-VL | Volatility | T0-Trading | Statistical measure of dispersion in asset returns; the central input in option valuation | NAT Ch.4,14, SOTP Ch.7-8, SVT Ch.2-5, SPO Ch.3-4 | T1-OP, Statistics |
| T1-TA | Technical Analysis | T0-Trading | The study of market action (price, volume, OI) to forecast future price movements | MUR Ch.1-19 | Basic chart reading |
| T1-PY | Psychology | T0-Trading | The study of mental and emotional factors affecting trading decisions | MD Ch.1-11, SVT Ch.10 | None |
| T1-EX | Execution | T0-Trading | The process of converting trading decisions into filled orders in the market | NAT Ch.9, SOTP Ch.10, SVT Ch.9 | T1-MS, T1-OP |
| T1-PF | Portfolio | T0-Trading | The collection of positions managed as a unit with aggregate risk/return objectives | SPO Ch.9, SVT Ch.8, MUR Ch.16 | T1-RS |
| T1-DM | Decision Making | T0-Trading | The meta-process of selecting strategies, managing positions, and adapting to market conditions | SPO Ch.5,7-8, SVT Ch.14, MD Ch.6-7 | All T1 domains |

---

# 3. LEVEL 2+ — FULL HIERARCHICAL EXPANSION

## 3.1 Market Structure (T1-MS)

```
T1-MS Market Structure
├── T2-MS01 Market Participants
│   ├── T3-MS01a Retail Traders
│   │   ├── T4-MS01a1 Individual Investors
│   │   └── T4-MS01a2 Day Traders
│   ├── T3-MS01b Institutional Investors
│   │   ├── T4-MS01b1 Mutual Funds
│   │   ├── T4-MS01b2 Hedge Funds
│   │   ├── T4-MS01b3 Pension Funds
│   │   ├── T4-MS01b4 Insurance Companies
│   │   └── T4-MS01b5 Proprietary Trading Desks
│   ├── T3-MS01c Market Makers
│   │   ├── T4-MS01c1 Designated Market Makers
│   │   ├── T4-MS01c2 Electronic Liquidity Providers
│   │   └── T4-MS01c3 Floor Traders
│   ├── T3-MS01d Brokers
│   │   ├── T4-MS01d1 Full-Service Brokers
│   │   ├── T4-MS01d2 Discount Brokers
│   │   └── T4-MS01d3 Prime Brokers
│   ├── T3-MS01e Exchanges
│   │   ├── T4-MS01e1 NSE India
│   │   ├── T4-MS01e2 BSE
│   │   ├── T4-MS01e3 CBOE
│   │   ├── T4-MS01e4 CME Group
│   │   └── T4-MS01e5 OCC (Clearing)
│   └── T3-MS01f Regulators
│       ├── T4-MS01f1 SEBI
│       ├── T4-MS01f2 SEC
│       └── T4-MS01f3 CFTC
├── T2-MS02 Financial Instruments
│   ├── T3-MS02a Equities (Stocks)
│   ├── T3-MS02b Indices
│   │   ├── T4-MS02b1 NIFTY 50
│   │   ├── T4-MS02b2 BANKNIFTY
│   │   ├── T4-MS02b3 S&P 500
│   │   ├── T4-MS02b4 VIX
│   │   └── T4-MS02b5 India VIX
│   ├── T3-MS02c Derivatives
│   │   ├── T4-MS02c1 Options (→ T1-OP)
│   │   ├── T4-MS02c2 Futures
│   │   ├── T4-MS02c3 Forwards
│   │   └── T4-MS02c4 Swaps
│   ├── T3-MS02d ETFs
│   ├── T3-MS02e Bonds
│   ├── T3-MS02f Currencies
│   └── T3-MS02g Commodities
├── T2-MS03 Market Types
│   ├── T3-MS03a Primary Market
│   ├── T3-MS03b Secondary Market
│   ├── T3-MS03c Cash Market
│   └── T3-MS03d Derivatives Market
├── T2-MS04 Trading Sessions
│   ├── T3-MS04a Pre-Open
│   ├── T3-MS04b Regular Trading Hours
│   └── T3-MS04c Post-Close / After Hours
├── T2-MS05 Settlement Systems
│   ├── T3-MS05a T+1 Settlement
│   ├── T3-MS05b T+2 Settlement (Legacy)
│   ├── T3-MS05c Daily Mark-to-Market (Futures)
│   └── T3-MS05d Option Exercise Settlement
│       ├── T4-MS05d1 Physical Delivery
│       ├── T4-MS05d2 Cash Settlement (Indian F&O)
│       └── T4-MS05d3 Automatic Exercise at Expiry
├── T2-MS06 Order Types
│   ├── T3-MS06a Market Order
│   ├── T3-MS06b Limit Order
│   ├── T3-MS06c Stop Order (Stop-Loss)
│   ├── T3-MS06d Stop-Limit Order
│   ├── T3-MS06e Iceberg Order
│   ├── T3-MS06f Fill-or-Kill (FOK)
│   ├── T3-MS06g Immediate-or-Cancel (IOC)
│   └── T3-MS06h GTD / GTC
├── T2-MS07 Margin Systems
│   ├── T3-MS07a Initial Margin
│   ├── T3-MS07b Maintenance Margin
│   ├── T3-MS07c Exposure Margin (NSE)
│   ├── T3-MS07d SPAN Margin
│   ├── T3-MS07e Premium Margin
│   ├── T3-MS07f Additional/Extreme Loss Margin
│   ├── T3-MS07g MTM Margin
│   └── T3-MS07h Concentration Margin
├── T2-MS08 Contract Specifications
│   ├── T3-MS08a Lot Size
│   ├── T3-MS08b Tick Size
│   ├── T3-MS08c Expiry Cycle (Weekly/Monthly)
│   ├── T3-MS08d Strike Intervals
│   ├── T3-MS08e Trading Calendar
│   └── T3-MS08f Exercise Style (American/European)
├── T2-MS09 Market Data
│   ├── T3-MS09a Level 1 (LTP, Bid, Ask, Volume)
│   ├── T3-MS09b Level 2 (Order Book Depth)
│   ├── T3-MS09c Level 3 (Full Order Book)
│   ├── T3-MS09d Tick Data
│   ├── T3-MS09e OHLC Data
│   └── T3-MS09f Option Chain Data
└── T2-MS10 Market Microstructure
    ├── T3-MS10a Bid-Ask Spread
    ├── T3-MS10b Market Depth
    ├── T3-MS10c Price Discovery
    ├── T3-MS10d Order Flow
    ├── T3-MS10e Liquidity
    ├── T3-MS10f Slippage
    ├── T3-MS10g Transaction Costs
    ├── T3-MS10h Imbalance
    └── T3-MS10i Circuit Breakers
```

## 3.2 Options (T1-OP)

```
T1-OP Options
├── T2-OP01 Option Contracts
│   ├── T3-OP01a Call Option
│   │   ├── T4-OP01a1 Long Call
│   │   └── T4-OP01a2 Short Call (Naked)
│   ├── T3-OP01b Put Option
│   │   ├── T4-OP01b1 Long Put
│   │   └── T4-OP01b2 Short Put (Naked)
│   └── T3-OP01c Exotic Options
│       ├── T4-OP01c1 European Option
│       ├── T4-OP01c2 American Option
│       ├── T4-OP01c3 Binary Option
│       ├── T4-OP01c4 Barrier Option
│       └── T4-OP01c5 Lookback Option
├── T2-OP02 Contract Properties
│   ├── T3-OP02a Strike Price (K)
│   ├── T3-OP02b Expiry Date
│   ├── T3-OP02c Underlying Price (S)
│   ├── T3-OP02d Option Premium
│   ├── T3-OP02e Contract Multiplier / Lot Size
│   ├── T3-OP02f Exercise Style
│   ├── T3-OP02g Settlement Method
│   └── T3-OP02h Open Interest
├── T2-OP03 Moneyness
│   ├── T3-OP03a In-The-Money (ITM)
│   ├── T3-OP03b At-The-Money (ATM)
│   ├── T3-OP03c Out-of-The-Money (OTM)
│   └── T3-OP03d Deep ITM / Deep OTM
├── T2-OP04 Premium Components
│   ├── T3-OP04a Intrinsic Value
│   │   ├── T4-OP04a1 Call IV = max(S-K, 0)
│   │   └── T4-OP04a2 Put IV = max(K-S, 0)
│   ├── T3-OP04b Time Value / Extrinsic Value
│   │   ├── T4-OP04b1 Time Premium
│   │   ├── T4-OP04b2 Volatility Premium
│   │   └── T4-OP04b3 Interest Rate Component
│   └── T3-OP04c Premium Decomposition
│       ├── T4-OP04c1 Intrinsic + Time Value
│       └── T4-OP04c2 BSM Theoretical Value
├── T2-OP05 Payoffs
│   ├── T3-OP05a Call Payoff: max(S-K, 0)
│   ├── T3-OP05b Put Payoff: max(K-S, 0)
│   ├── T3-OP05c Net Payoff (with premium)
│   ├── T3-OP05d Break-Even Calculation
│   ├── T3-OP05e Max Profit / Max Loss
│   └── T3-OP05f P&L Diagrams
├── T2-OP06 Option Pricing Models
│   ├── T3-OP06a Black-Scholes-Merton (BSM)
│   │   ├── T4-OP06a1 BSM Call Formula
│   │   ├── T4-OP06a2 BSM Put Formula
│   │   ├── T4-OP06a3 N(d1) and N(d2)
│   │   ├── T4-OP06a4 BSM Assumptions
│   │   └── T4-OP06a5 Model Limitations
│   ├── T3-OP06b Binomial Tree Model
│   │   ├── T4-OP06b1 Single-Step
│   │   ├── T4-OP06b2 Multi-Step
│   │   ├── T4-OP06b3 American vs European
│   │   └── T4-OP06b4 Convergence Properties
│   ├── T3-OP06c Monte Carlo Simulation
│   ├── T3-OP06d Finite Difference Methods
│   ├── T3-OP06e Stochastic Volatility Models
│   │   ├── T4-OP06e1 Heston Model
│   │   └── T4-OP06e2 SABR Model
│   ├── T3-OP06f Local Volatility Models
│   ├── T3-OP06g Jump-Diffusion Models
│   └── T3-OP06h Model-Free Properties
├── T2-OP07 Put-Call Parity
│   ├── T3-OP07a Formula: C + Ke^(-rT) = P + S
│   ├── T3-OP07b Synthetic Positions
│   │   ├── T4-OP07b1 Synthetic Long Underlying
│   │   ├── T4-OP07b2 Synthetic Short Underlying
│   │   ├── T4-OP07b3 Synthetic Long Call
│   │   └── T4-OP07b4 Synthetic Short Put
│   ├── T3-OP07c Put-Call Parity Violations
│   ├── T3-OP07d Dividend Adjustments
│   └── T3-OP07e Carry Adjustments
├── T2-OP08 Option Greeks (→ T1-RS Greeks)
├── T2-OP09 Option Strategies (→ T3-SC Strategy Catalog)
└── T2-OP10 Advanced Option Concepts
    ├── T3-OP10a Early Exercise
    ├── T3-OP10b Dividend Risk
    ├── T3-OP10c Pin Risk
    ├── T3-OP10d Assignment Risk
    ├── T3-OP10e Expiration Dynamics
    ├── T3-OP10f Volatility Smile (→ T1-VL)
    └── T3-OP10g Term Structure (→ T1-VL)
```

## 3.3 Risk (T1-RS)

```
T1-RS Risk
├── T2-RS01 Greeks-Based Risk
│   ├── T3-RS01a Delta Risk (Directional)
│   │   ├── T4-RS01a1 Position Delta
│   │   ├── T4-RS01a2 Delta Limits
│   │   └── T4-RS01a3 Delta Hedging Requirement
│   ├── T3-RS01b Gamma Risk (Convexity)
│   │   ├── T4-RS01b1 Position Gamma
│   │   ├── T4-RS01b2 Gamma Limits
│   │   ├── T4-RS01b3 Gamma Exposure (GEX)
│   │   └── T4-RS01b4 Gamma Near Expiry
│   ├── T3-RS01c Vega Risk (Volatility)
│   │   ├── T4-RS01c1 Position Vega
│   │   ├── T4-RS01c2 Vega Limits
│   │   ├── T4-RS01c3 Vega Exposure Across Surface
│   │   └── T4-RS01c4 Vega Hedging
│   ├── T3-RS01d Theta Risk (Time Decay)
│   │   ├── T4-RS01d1 Position Theta
│   │   ├── T4-RS01d2 Theta Decay Acceleration
│   │   └── T4-RS01d3 Theta-Gamma Relationship
│   └── T3-RS01e Rho Risk (Interest Rate)
│       ├── T4-RS01e1 Position Rho
│       └── T4-RS01e2 Rho in LEAPS
├── T2-RS02 Position Sizing
│   ├── T3-RS02a Kelly Criterion
│   │   ├── T4-RS02a1 Full Kelly
│   │   ├── T4-RS02a2 Fractional Kelly
│   │   └── T4-RS02a3 Kelly for Options
│   ├── T3-RS02b Fixed Fractional Sizing
│   ├── T3-RS02c Volatility-Adjusted Sizing
│   ├── T3-RS02d Theta-Based Sizing
│   ├── T3-RS02e Scale-In / Scale-Out
│   └── T3-RS02f Meta Risk-Adjusted Sizing
├── T2-RS03 Capital Preservation
│   ├── T3-RS03a Maximum Drawdown (MDD)
│   ├── T3-RS03b Risk of Ruin
│   ├── T3-RS03c Bankroll Management
│   │   ├── T4-RS03c1 Bankroll Update Formula
│   │   └── T4-RS03c2 Equity Curve Management
│   ├── T3-RS03d Stop-Loss Rules
│   ├── T3-RS03e Maximum Loss Per Trade
│   └── T3-RS03f Maximum Loss Per Day
├── T2-RS04 Market Risks
│   ├── T3-RS04a Directional Risk
│   ├── T3-RS04b Volatility Risk
│   ├── T3-RS04c Gap Risk (Overnight/Event)
│   ├── T3-RS04d Liquidity Risk
│   ├── T3-RS04e Tail Risk
│   ├── T3-RS04f Systemic Risk
│   └── T3-RS04g Correlation Risk
├── T2-RS05 Option-Specific Risks
│   ├── T3-RS05a Assignment Risk
│   │   ├── T4-RS05a1 Early Assignment
│   │   └── T4-RS05a2 Pin Risk at Expiry
│   ├── T3-RS05b Dividend Risk
│   ├── T3-RS05c Expiration Risk
│   ├── T3-RS05d IV Crush Risk
│   ├── T3-RS05e Skew Risk
│   ├── T3-RS05f Term Structure Risk
│   └── T3-RS05g Model Risk
├── T2-RS06 Meta Risks
│   ├── T3-RS06a Fraud Risk
│   ├── T3-RS06b Counterparty Risk
│   ├── T3-RS06c Currency Risk
│   ├── T3-RS06d Operational Risk
│   │   ├── T4-RS06d1 System Failure
│   │   ├── T4-RS06d2 Connectivity Issues
│   │   └── T4-RS06d3 Data Feed Errors
│   ├── T3-RS06e Regulatory Risk
│   ├── T3-RS06f Tax Risk
│   └── T3-RS06g Psychology Risk (→ T1-PY)
├── T2-RS07 Hedging (→ T2-EX06)
├── T2-RS08 Risk Metrics
│   ├── T3-RS08a Value at Risk (VaR)
│   ├── T3-RS08b Conditional VaR (CVaR/ES)
│   ├── T3-RS08c Greeks-Based VaR
│   ├── T3-RS08d Scenario Analysis
│   ├── T3-RS08e Stress Testing
│   ├── T3-RS08f Sensitivity Analysis
│   ├── T3-RS08g Monte Carlo Risk Simulation
│   └── T3-RS08h Greeks Aggregation
├── T2-RS09 Indian Market Specific Risk
│   ├── T3-RS09a Weekly Expiry Risk
│   ├── T3-RS09b F&O Ban Period
│   ├── T3-RS09c MTM Cash Flow Risk
│   ├── T3-RS09d Concentration Risk in Indices
│   └── T3-RS09e SEBI Circular Risk
└── T2-RS10 Risk Management Process
    ├── T3-RS10a Pre-Trade Risk Check
    ├── T3-RS10b In-Trade Monitoring
    ├── T3-RS10c Post-Trade Review
    ├── T3-RS10d Adjustment Decision Rules
    ├── T3-RS10e Position Repair
    └── T3-RS10f Risk Limit Framework
```

## 3.4 Volatility (T1-VL)

```
T1-VL Volatility
├── T2-VL01 Volatility Measurement
│   ├── T3-VL01a Historical Volatility (HV)
│   │   ├── T4-VL01a1 Close-to-Close HV
│   │   ├── T4-VL01a2 Parkinson HV (High-Low)
│   │   ├── T4-VL01a3 Garman-Klass HV
│   │   ├── T4-VL01a4 Rogers-Satchell HV
│   │   ├── T4-VL01a5 Yang-Zhang HV
│   │   ├── T4-VL01a6 Log Returns Calculation
│   │   ├── T4-VL01a7 Annualization Factor
│   │   └── T4-VL01a8 Estimation Window Selection
│   ├── T3-VL01b Realized Volatility (RV)
│   │   ├── T4-VL01b1 Daily Realized Vol
│   │   ├── T4-VL01b2 Intraday Realized Vol
│   │   └── T4-VL01b5 Sub-Sampled RV
│   ├── T3-VL01c Implied Volatility (IV)
│   │   ├── T4-VL01c1 IV from BSM Inversion
│   │   ├── T4-VL01c2 IV Rank
│   │   ├── T4-VL01c3 IV Percentile
│   │   ├── T4-VL01c4 IV Z-Score
│   │   └── T4-VL01c5 IV vs HV Spread
│   └── T3-VL01d Forward Volatility
│       ├── T4-VL01d1 Forward IV Calculation
│       └── T4-VL01d2 Forward Volatility Agreement
├── T2-VL02 Volatility Surface
│   ├── T3-VL02a Volatility Skew
│   │   ├── T4-VL02a1 Put Skew (Equity Index)
│   │   ├── T4-VL02a2 Call Skew
│   │   ├── T4-VL02a3 Skew Slope
│   │   ├── T4-VL02a4 Skew Convexity
│   │   ├── T4-VL02a5 Skew Regime Changes
│   │   └── T4-VL02a6 Skew Arbitrage
│   ├── T3-VL02b Volatility Smile
│   │   ├── T4-VL02b1 Symmetric Smile (FX)
│   │   └── T4-VL02b2 Asymmetric Smile
│   ├── T3-VL02c Term Structure
│   │   ├── T4-VL02c1 Contango (Upward Sloping)
│   │   ├── T4-VL02c2 Backwardation (Downward)
│   │   ├── T4-VL02c3 Flat Term Structure
│   │   ├── T4-VL02c4 Term Structure Slope
│   │   └── T4-VL02c5 Term Structure Dynamics
│   ├── T3-VL02d Surface PCA
│   │   ├── T4-VL02d1 Level Component (~80%)
│   │   ├── T4-VL02d2 Tilt Component (~10%)
│   │   ├── T4-VL02d3 Twist Component (~5%)
│   │   └── T4-VL02d4 Higher Modes
│   └── T3-VL02e Surface Interpolation
│       ├── T4-VL02e1 SVI Parameterization
│       └── T4-VL02e2 Spline Interpolation
├── T2-VL03 Volatility Forecasting
│   ├── T3-VL03a Simple Moving Average
│   ├── T3-VL03b Exponentially Weighted MA (EWMA)
│   ├── T3-VL03c GARCH Family
│   │   ├── T4-VL03c1 GARCH(1,1)
│   │   ├── T4-VL03c2 EGARCH
│   │   ├── T4-VL03c3 GJR-GARCH
│   │   └── T4-VL03c4 GARCH Parameter Estimation
│   ├── T3-VL03d Regime-Switching Models
│   ├── T3-VL03e HAR-RV Model
│   ├── T3-VL03f VIX Term Structure Forecast
│   └── T3-VL03g Machine Learning Forecasts
├── T2-VL04 Stylized Facts of Volatility
│   ├── T3-VL04a Volatility Clustering
│   ├── T3-VL04b Mean Reversion
│   ├── T3-VL04c Fat Tails (Leptokurtosis)
│   ├── T3-VL04d Leverage Effect
│   ├── T3-VL04e Long Memory
│   ├── T3-VL04f Asymmetry (Downside > Upside)
│   └── T3-VL04g Volatility of Volatility
├── T2-VL05 Variance Premium
│   ├── T3-VL05a Definition: IV > RV on Average
│   ├── T3-VL05b Structural Edge for Short Vol
│   ├── T3-VL05c Variance Swap Mechanics
│   ├── T3-VL05d Volatility Swap Mechanics
│   ├── T3-VL05e Variance Premium Sizing
│   ├── T3-VL05f Regime-Dependent Premium
│   └── T3-VL05g Tail Risk Adjustment
├── T2-VL06 Volatility Derivatives
│   ├── T3-VL06a VIX Index
│   │   ├── T4-VL06a1 VIX Calculation
│   │   ├── T4-VL06a2 VIX Futures
│   │   └── T4-VL06a3 VIX Options
│   ├── T3-VL06b India VIX
│   ├── T3-VL06c Variance Swaps
│   ├── T3-VL06d Volatility Swaps
│   ├── T3-VL06e VIX ETNs / ETFs
│   └── T3-VL06f Volatility-Controlled Products
├── T2-VL07 Volatility Regimes
│   ├── T3-VL07a Low Volatility Regime
│   ├── T3-VL07b Normal Volatility Regime
│   ├── T3-VL07c High Volatility Regime
│   ├── T3-VL07d Crisis Regime
│   ├── T3-VL07e Regime Detection Methods
│   └── T3-VL07f Strategy Mapping by Regime
├── T2-VL08 Implied vs Realized Analysis
│   ├── T3-VL08a IV-RV Spread
│   ├── T3-VL08b Z-Score Analysis
│   ├── T3-VL08c Rich/Cheap Assessment
│   ├── T3-VL08d Edge Calculation
│   │   ├── T4-VL08d1 Vega-Based Edge
│   │   └── T4-VL08d2 Gamma-Based Edge
│   └── T3-VL08e Volatility Arbitrage Signals
└── T2-VL09 Volatility Trading (→ T3-SC Strategy Catalog)
```

## 3.5 Technical Analysis (T1-TA)

```
T1-TA Technical Analysis
├── T2-TA01 Dow Theory
│   ├── T3-TA01a Trends Have Three Movements
│   ├── T3-TA01b Primary Trend
│   ├── T3-TA01c Secondary Reaction
│   ├── T3-TA01d Minor Fluctuation
│   ├── T3-TA01e Volume Confirms Trend
│   └── T3-TA01f Trends Persist Until Reversal
├── T2-TA02 Trend Analysis
│   ├── T3-TA02a Uptrend (HH, HL)
│   ├── T3-TA02b Downtrend (LH, LL)
│   ├── T3-TA02c Sideways / Range-Bound
│   ├── T3-TA02d Trendlines
│   │   ├── T4-TA02d1 Up Trendline
│   │   ├── T4-TA02d2 Down Trendline
│   │   ├── T4-TA02d3 Trendline Validity (Touches)
│   │   └── T4-TA02d4 Trendline Breaks
│   ├── T3-TA02e Channels
│   │   ├── T4-TA02e1 Rising Channel
│   │   ├── T4-TA02e2 Falling Channel
│   │   └── T4-TA02e3 Horizontal Channel
│   ├── T3-TA02f Multiple Timeframe Analysis
│   └── T3-TA02g Trend Strength Indicators
│       ├── T4-TA02g1 ADX
│       └── T4-TA02g2 Moving Average Slope
├── T2-TA03 Support and Resistance
│   ├── T3-TA03a Support Level
│   ├── T3-TA03b Resistance Level
│   ├── T3-TA03c Role Reversal (S→R, R→S)
│   ├── T3-TA03d Psychological Levels
│   ├── T3-TA03e Pivot Points
│   └── T3-TA03f Round Numbers
├── T2-TA04 Chart Patterns
│   ├── T3-TA04a Reversal Patterns
│   │   ├── T4-TA04a1 Head and Shoulders
│   │   ├── T4-TA04a2 Inverse H&S
│   │   ├── T4-TA04a3 Double Top / Bottom
│   │   ├── T4-TA04a4 Triple Top / Bottom
│   │   ├── T4-TA04a5 Rounded Top / Bottom
│   │   ├── T4-TA04a6 V-Reversal / Spike
│   │   └── T4-TA04a7 Island Reversal
│   ├── T3-TA04b Continuation Patterns
│   │   ├── T4-TA04b1 Flags
│   │   ├── T4-TA04b2 Pennants
│   │   ├── T4-TA04b3 Wedges (Rising/Falling)
│   │   ├── T4-TA04b4 Symmetrical Triangle
│   │   ├── T4-TA04b5 Ascending Triangle
│   │   ├── T4-TA04b6 Descending Triangle
│   │   ├── T4-TA04b7 Rectangle
│   │   ├── T4-TA04b8 Cup and Handle
│   │   └── T4-TA04b9 Measured Move
│   └── T3-TA04c Gap Patterns
│       ├── T4-TA04c1 Breakaway Gap
│       ├── T4-TA04c2 Runaway / Measuring Gap
│       ├── T4-TA04c3 Exhaustion Gap
│       └── T4-TA04c4 Common Gap
├── T2-TA05 Candlestick Patterns
│   ├── T3-TA05a Single Candle Patterns
│   │   ├── T4-TA05a1 Doji
│   │   ├── T4-TA05a2 Hammer / Hanging Man
│   │   ├── T4-TA05a3 Shooting Star
│   │   ├── T4-TA05a4 Marubozu
│   │   ├── T4-TA05a5 Spinning Top
│   │   └── T4-TA05a6 Long Body Candles
│   ├── T3-TA05b Two-Candle Patterns
│   │   ├── T4-TA05b1 Bullish/Bearish Engulfing
│   │   ├── T4-TA05b2 Harami
│   │   ├── T4-TA05b3 Piercing Line / Dark Cloud
│   │   └── T4-TA05b4 Tweezer Top/Bottom
│   └── T3-TA05c Three-Candle Patterns
│       ├── T4-TA05c1 Morning Star / Evening Star
│       ├── T4-TA05c2 Three White Soldiers
│       ├── T4-TA05c3 Three Black Crows
│       └── T4-TA05c4 Three Inside Up/Down
├── T2-TA06 Moving Averages
│   ├── T3-TA06a Simple Moving Average (SMA)
│   ├── T3-TA06b Exponential Moving Average (EMA)
│   ├── T3-TA06c Weighted Moving Average (WMA)
│   ├── T3-TA06d Hull Moving Average
│   ├── T3-TA06e Moving Average Crossovers
│   │   ├── T4-TA06e1 Golden Cross (50/200)
│   │   ├── T4-TA06e2 Death Cross (50/200)
│   │   └── T4-TA06e3 Signal Line Cross
│   ├── T3-TA06f Moving Average Envelopes
│   └── T3-TA06g MACD (→ IND)
├── T2-TA07 Oscillators / Momentum Indicators
│   ├── T3-TA07a RSI (Relative Strength Index)
│   │   ├── T4-TA07a1 RSI Formula
│   │   ├── T4-TA07a2 Overbought (>70) / Oversold (<30)
│   │   ├── T4-TA07a3 RSI Divergence
│   │   ├── T4-TA07a4 RSI Failure Swings
│   │   └── T4-TA07a5 RSI Centerline Cross
│   ├── T3-TA07b MACD
│   │   ├── T4-TA07b1 MACD Line (12,26)
│   │   ├── T4-TA07b2 Signal Line (9)
│   │   ├── T4-TA07b3 Histogram
│   │   ├── T4-TA07b4 MACD Crosses
│   │   └── T4-TA07b5 MACD Divergence
│   ├── T3-TA07c Stochastic Oscillator
│   │   ├── T4-TA07c1 %K Line
│   │   ├── T4-TA07c2 %D Line
│   │   ├── T4-TA07c3 Overbought/Oversold
│   │   └── T4-TA07c4 Stochastic Divergence
│   ├── T3-TA07d Rate of Change (ROC)
│   ├── T3-TA07e Momentum Indicator
│   ├── T3-TA07f Commodity Channel Index (CCI)
│   ├── T3-TA07g William %R
│   └── T3-TA07h Money Flow Index (MFI)
├── T2-TA08 Volume Analysis
│   ├── T3-TA08a Volume Confirmation
│   ├── T3-TA08b Volume Divergence
│   ├── T3-TA08c On-Balance Volume (OBV)
│   ├── T3-TA08d Volume Profile
│   ├── T3-TA08e Volume-Weighted Avg Price (VWAP)
│   ├── T3-TA08f Accumulation/Distribution Line
│   ├── T3-TA08g Chaikin Money Flow
│   ├── T3-TA08h Ease of Movement
│   └── T3-TA08i Volume at Price
├── T2-TA09 Breadth Indicators
│   ├── T3-TA09a Advance/Decline Line
│   ├── T3-TA09b A/D Ratio
│   ├── T3-TA09c McClellan Oscillator
│   ├── T3-TA09d Arms Index (TRIN)
│   ├── T3-TA09e Tick Index
│   └── T3-TA09f New Highs / New Lows
├── T2-TA10 Volatility-Based Indicators
│   ├── T3-TA10a Bollinger Bands
│   │   ├── T4-TA10a1 Middle Band (SMA)
│   │   ├── T4-TA10a2 Upper/Lower Bands (±2σ)
│   │   ├── T4-TA10a3 Band Width
│   │   ├── T4-TA10a4 %B Indicator
│   │   └── T4-TA10a5 Bollinger Squeeze
│   ├── T3-TA10b Average True Range (ATR)
│   │   ├── T4-TA10b1 True Range
│   │   ├── T4-TA10b2 ATR Formula
│   │   └── T4-TA10b3 ATR Trailing Stop
│   └── T3-TA10c Keltner Channels
├── T2-TA11 Elliott Wave Theory
│   ├── T3-TA11a Impulse Waves (1-2-3-4-5)
│   ├── T3-TA11b Corrective Waves (A-B-C)
│   ├── T3-TA11c Wave Extensions
│   ├── T3-TA11d Wave Alternation
│   ├── T3-TA11e Fibonacci Relationships
│   └── T3-TA11f Guidelines vs Rules
├── T2-TA12 Fibonacci Analysis
│   ├── T3-TA12a Fibonacci Retracement
│   │   ├── T4-TA12a1 0.382 Retracement
│   │   ├── T4-TA12a2 0.500 Retracement
│   │   ├── T4-TA12a3 0.618 Retracement
│   │   └── T4-TA12a4 0.786 Retracement
│   ├── T3-TA12b Fibonacci Extension
│   │   ├── T4-TA12b1 1.272 Extension
│   │   ├── T4-TA12b2 1.618 Extension
│   │   └── T4-TA12b3 2.618 Extension
│   ├── T3-TA12c Fibonacci Fan
│   ├── T3-TA12d Fibonacci Arc
│   └── T3-TA12e Fibonacci Time Zones
├── T2-TA13 Intermarket Analysis
│   ├── T3-TA13a Stock-Bond Correlation
│   ├── T3-TA13b Dollar Impact on Commodities
│   ├── T3-TA13c Sector Rotation
│   ├── T3-TA13d Risk-On/Risk-Off Regime
│   └── T3-TA13e Cross-Asset Confirmation
└── T2-TA14 Cycle Analysis
    ├── T3-TA14a Cyclical Theory
    ├── T3-TA14b Seasonal Patterns
    ├── T3-TA14c Presidential Cycle
    ├── T3-TA14d Month-of-Year Effects
    └── T3-TA14e Day-of-Week Effects
```

## 3.6 Psychology (T1-PY)

```
T1-PY Trading Psychology
├── T2-PY01 Probability Mindset
│   ├── T3-PY01a Any Single Trade is Uncertain
│   ├── T3-PY01b Edge is Probabilistic
│   ├── T3-PY01c Think in Samples, Not Singles
│   ├── T3-PY01d Expected Value Framework
│   └── T3-PY01e Statistical Thinking
├── T2-PY02 Five Fundamental Truths (Douglas)
│   ├── T3-PY02a Truth 1: Anything Can Happen
│   ├── T3-PY02b Truth 2: You Don't Need to Know
│   ├── T3-PY02c Truth 3: Random Distribution with Edge
│   ├── T3-PY02d Truth 4: Edge is Just Higher Probability
│   └── T3-PY02e Truth 5: Every Moment is Unique
├── T2-PY03 Risk Acceptance
│   ├── T3-PY03a Predefine Risk Before Entry
│   ├── T3-PY03b Complete Acceptance of Loss
│   ├── T3-PY03c No Emotional Attachment
│   └── T3-PY03d Risk-Reward Ratio Acceptance
├── T2-PY04 Discipline
│   ├── T3-PY04a Following the Plan
│   ├── T3-PY04b Consistency Over Time
│   ├── T3-PY04c Mechanical Stage
│   ├── T3-PY04d Habit Formation
│   └── T3-PY04e Redirecting Attention
├── T2-PY05 Belief Systems
│   ├── T3-PY05a Core Beliefs About Markets
│   ├── T3-PY05b Core Beliefs About Self
│   ├── T3-PY05c Active Contradiction
│   ├── T3-PY05d De-Activation of Negative Beliefs
│   └── T3-PY05e Creating Empowering Beliefs
├── T2-PY06 Common Psychological Biases
│   ├── T3-PY06a Loss Aversion
│   ├── T3-PY06b Overconfidence
│   ├── T3-PY06c Recency Bias
│   ├── T3-PY06d Confirmation Bias
│   ├── T3-PY06e Anchoring
│   ├── T3-PY06f Disposition Effect
│   ├── T3-PY06g Gambler's Fallacy
│   ├── T3-PY06h Herding Behavior
│   ├── T3-PY06i Hindsight Bias
│   └── T3-PY06j Resulting (Judging by Outcome)
├── T2-PY07 Fear and Greed
│   ├── T3-PY07a Fear of Missing Out (FOMO)
│   ├── T3-PY07b Fear of Loss
│   ├── T3-PY07c Greed-Driven Overtrading
│   └── T3-PY07d Fear of Being Wrong
├── T2-PY08 Process vs Outcome
│   ├── T3-PY08a Good Process Can Have Bad Outcome
│   ├── T3-PY08b Bad Process Can Have Good Outcome
│   ├── T3-PY08c Evaluate Process, Not P&L
│   └── T3-PY08d Long-Term Process Adherence
├── T2-PY09 Self-Generated Errors
│   ├── T3-PY09a Errors from Perception Failures
│   ├── T3-PY09b Errors from Decision Failures
│   ├── T3-PY09c Errors from Execution Failures
│   └── T3-PY09d Error Log and Review
├── T2-PY10 Market-Generated Losses
│   ├── T3-PY10a Losses from Following the Plan
│   ├── T3-PY10b Accepting Market Losses
│   ├── T3-PY10c Distinguishing from Self-Generated
│   └── T3-PY10d No Emotional Charge
├── T2-PY11 Trading Stages
│   ├── T3-PY11a Unconscious Incompetence
│   ├── T3-PY11b Conscious Incompetence
│   ├── T3-PY11c Conscious Competence
│   └── T3-PY11d Unconscious Competence
├── T2-PY12 Seven Principles of Consistency (Douglas)
│   ├── T3-PY12a Principle 1: Objective Identify
│   ├── T3-PY12b Principle 2: Predefine Risk
│   ├── T3-PY12c Principle 3: Complete Acceptance
│   ├── T3-PY12d Principle 4: Act Without Hesitation
│   ├── T3-PY12e Principle 5: Monitor for Errors
│   ├── T3-PY12f Principle 6: Never Violate Rules
│   └── T3-PY12g Principle 7: Review and Improve
├── T2-PY13 Journaling and Review
│   ├── T3-PY13a Pre-Trade Journal
│   ├── T3-PY13b Trade Journal
│   ├── T3-PY13c Post-Trade Review
│   ├── T3-PY13d Emotional State Tracking
│   └── T3-PY13e Performance Metrics Log
└── T2-PY14 Mental Exercises
    ├── T3-PY14a Visualization
    ├── T3-PY14b Mindfulness / Meditation
    ├── T3-PY14c Belief Work
    └── T3-PY14d Process Adherence Drills
```

## 3.7 Execution (T1-EX)

```
T1-EX Execution
├── T2-EX01 Order Placement
│   ├── T3-EX01a Market Orders
│   ├── T3-EX01b Limit Orders
│   ├── T3-EX01c Stop Orders
│   ├── T3-EX01d Conditional Orders
│   ├── T3-EX01e Algorithmic Orders
│   │   ├── T4-EX01e1 TWAP
│   │   ├── T4-EX01e2 VWAP
│   │   ├── T4-EX01e3 POV (Percentage of Volume)
│   │   ├── T4-EX01e4 Implementation Shortfall
│   │   └── T4-EX01e5 Iceberg / Stealth
│   └── T3-EX01f Multi-Leg Execution
│       ├── T4-EX01f1 Spread Execution
│       ├── T4-EX01f2 Complex Order Types
│       └── T4-EX01f3 Legging Risk
├── T2-EX02 Transaction Cost Analysis (TCA)
│   ├── T3-EX02a Commission Costs
│   ├── T3-EX02b Bid-Ask Spread Costs
│   ├── T3-EX02c Market Impact Costs
│   ├── T3-EX02d Slippage
│   ├── T3-EX02e Opportunity Cost
│   ├── T3-EX02f Delay Cost
│   └── T3-EX02g Missed Trade Cost
├── T2-EX03 Market Making
│   ├── T3-EX03a Spread Capture
│   ├── T3-EX03b Inventory Management
│   ├── T3-EX03c Delta-Neutral Market Making
│   ├── T3-EX03d Gamma Scalping (→ T2-EX05)
│   ├── T3-EX03e Quote Management
│   ├── T3-EX03f Risk Limits for Market Makers
│   └── T3-EX03g Electronic vs Floor Market Making
├── T2-EX04 Expiration Management
│   ├── T3-EX04a Expiration Friday Dynamics
│   ├── T3-EX04b Weekly Expiry (Indian Market)
│   ├── T3-EX04c Pin Risk Management
│   ├── T3-EX04d Auto-Exercise Rules
│   ├── T3-EX04e Assignment Management
│   ├── T3-EX04f Close or Roll Before Expiry
│   └── T3-EX04g After-Hours Exercise
├── T2-EX05 Gamma Scalping
│   ├── T3-EX05a Gamma Scalping Mechanics
│   ├── T3-EX05b Hedge Rebalancing Frequency
│   ├── T3-EX05c Transaction Cost Impact
│   ├── T3-EX05d Profit from Realized Volatility
│   ├── T3-EX05e Long Gamma Strategy
│   └── T3-EX05f Gamma Scalping P&L Path
├── T2-EX06 Hedging Execution
│   ├── T3-EX06a Delta Hedging
│   │   ├── T4-EX06a1 Static Delta Hedge
│   │   ├── T4-EX06a2 Dynamic Delta Hedge
│   │   └── T4-EX06a3 Discrete vs Continuous
│   ├── T3-EX06b Gamma Hedging
│   ├── T3-EX06c Vega Hedging
│   ├── T3-EX06d Theta Hedging
│   ├── T3-EX06e Tail Risk Hedging
│   ├── T3-EX06f Portfolio Hedging
│   ├── T3-EX06g Futures Hedging
│   ├── T3-EX06h Cost-of-Carry Hedge
│   └── T3-EX06i Hedge Ratio Calculation
├── T2-EX07 Arbitrage Execution
│   ├── T3-EX07a Conversion / Reversal
│   ├── T3-EX07b Box Spread
│   ├── T3-EX07c Put-Call Parity Arbitrage
│   ├── T3-EX07d Volatility Surface Arbitrage
│   ├── T3-EX07e Intermarket Spreading
│   └── T3-EX07f Index Arbitrage
├── T2-EX08 Execution Quality Metrics
│   ├── T3-EX08a Fill Rate
│   ├── T3-EX08b Average Fill Price
│   ├── T3-EX08c Slippage vs Arrival Price
│   ├── T3-EX08d Implementation Shortfall
│   └── T3-EX08e VWAP Deviation
└── T2-EX09 Indian Market Execution
    ├── T3-EX09a NSE F&O Trading Hours
    ├── T3-EX09b Unique Order Types (NSE/BSE)
    ├── T3-EX09c F&O Ban Period Procedures
    ├── T3-EX09d DSP / Block Deal Mechanism
    └── T3-EX09e Bulk Order Types
```

## 3.8 Portfolio (T1-PF)

```
T1-PF Portfolio
├── T2-PF01 Portfolio Construction
│   ├── T3-PF01a Asset Allocation
│   ├── T3-PF01b Strategy Allocation
│   ├── T3-PF01c Risk Budgeting
│   ├── T3-PF01d Volatility Targeting
│   ├── T3-PF01e Capital Allocation Framework
│   └── T3-PF01f Strategy Correlation
├── T2-PF02 Portfolio Metrics
│   ├── T3-PF02a Portfolio Delta
│   ├── T3-PF02b Portfolio Gamma
│   ├── T3-PF02c Portfolio Vega
│   ├── T3-PF02d Portfolio Theta
│   ├── T3-PF02e Net Liquidity
│   ├── T3-PF02f Margin Utilization
│   ├── T3-PF02g Leverage Ratio
│   └── T3-PF02h Greeks Aggregation
├── T2-PF03 Performance Measurement
│   ├── T3-PF03a Total Return
│   ├── T3-PF03b Annualized Return
│   ├── T3-PF03c Sharpe Ratio
│   ├── T3-PF03d Sortino Ratio
│   ├── T3-PF03e Calmar Ratio
│   ├── T3-PF03f Profit Factor
│   ├── T3-PF03g Win Rate
│   ├── T3-PF03h Average Win / Average Loss
│   ├── T3-PF03i Expectancy
│   └── T3-PF03j CAGR
├── T2-PF04 Drawdown Management
│   ├── T3-PF04a Peak-to-Trough Drawdown
│   ├── T3-PF04b Drawdown Duration
│   ├── T3-PF04c Maximum Drawdown (MDD)
│   ├── T3-PF04d Drawdown Recovery
│   ├── T3-PF04e Equity Curve Management
│   └── T3-PF04f Drawdown Limits
├── T2-PF05 Portfolio Hedging
│   ├── T3-PF05a Index Put Hedge
│   ├── T3-PF05b Tail Hedge Overlay
│   ├── T3-PF05c Variance Swap Hedge
│   ├── T3-PF05d Collar Strategy on Portfolio
│   ├── T3-PF05e Cost-of-Hedge Analysis
│   └── T3-PF05f Dynamic Hedge Adjustment
├── T2-PF06 Diversification
│   ├── T3-PF06a Across Underlyings
│   ├── T3-PF06b Across Strategies
│   ├── T3-PF06c Across Timeframes
│   ├── T3-PF06d Across Expiries
│   ├── T3-PF06e Correlation Management
│   └── T3-PF06f Concentration Limits
├── T2-PF07 Capital Management
│   ├── T3-PF07a Total Risk Capital
│   ├── T3-PF07b Per-Trade Risk Limit
│   ├── T3-PF07c Per-Strategy Risk Limit
│   ├── T3-PF07d Sector Risk Limits
│   ├── T3-PF07e Day Risk Limit
│   ├── T3-PF07f Drawdown Limit
│   └── T3-PF07g Margin Headroom
└── T2-PF08 Portfolio Rebalancing
    ├── T3-PF08a Time-Based Rebalancing
    ├── T3-PF08b Greeks-Based Rebalancing
    ├── T3-PF08c Volatility-Triggered Rebalancing
    ├── T3-PF08d Profit-Taking Rules
    └── T3-PF08e Loss-Cut Rules
```

## 3.9 Decision Making (T1-DM)

```
T1-DM Decision Making
├── T2-DM01 Trade Selection
│   ├── T3-DM01a Market Condition Assessment
│   │   ├── T4-DM01a1 Trend Identification
│   │   ├── T4-DM01a2 Volatility Regime Detection
│   │   ├── T4-DM01a3 Event Calendar Check
│   │   └── T4-DM01a4 Liquidity Assessment
│   ├── T3-DM01b Strategy Selection
│   │   ├── T4-DM01b1 Directional vs Non-Directional
│   │   ├── T4-DM01b2 Volatility Strategy Selection
│   │   ├── T4-DM01b3 Premium Collection vs Purchase
│   │   └── T4-DM01b4 Hedge Requirement Check
│   ├── T3-DM01c Strike Selection
│   │   ├── T4-DM01c1 ATM vs OTM vs ITM
│   │   ├── T4-DM01c2 Delta-Based Strike
│   │   ├── T4-DM01c3 Probability-Based Strike
│   │   └── T4-DM01c4 Skew-Adjusted Strike
│   ├── T3-DM01d Expiry Selection
│   │   ├── T4-DM01d1 Time Horizon Alignment
│   │   ├── T4-DM01d2 Theta/Vega Trade-Off
│   │   ├── T4-DM01d3 Weekly vs Monthly
│   │   └── T4-DM01d4 Event-Driven Expiry
│   └── T3-DM01e Edge Assessment
│       ├── T4-DM01e1 Expected Value Calculation
│       ├── T4-DM01e2 Asymmetric Payoff Check
│       ├── T4-DM01e3 Edge Size Quantification
│       └── T4-DM01e4 Regime Alignment
├── T2-DM02 Position Management
│   ├── T3-DM02a Entry Execution
│   │   ├── T4-DM02a1 Limit vs Market Entry
│   │   ├── T4-DM02a2 Scale-In Tactics
│   │   ├── T4-DM02a3 Legging into Multi-Leg
│   │   └── T4-DM02a4 Entry Timing (TA signals)
│   ├── T3-DM02b Monitoring
│   │   ├── T4-DM02b1 Greeks-Based Monitoring
│   │   ├── T4-DM02b2 P&L Monitoring
│   │   ├── T4-DM02b3 Stress Level Monitoring
│   │   └── T4-DM02b4 Technical Level Monitoring
│   ├── T3-DM02c Adjustment Decisions
│   │   ├── T4-DM02c1 Rolling (Forward/Sideways)
│   │   ├── T4-DM02c2 Adding to Position
│   │   ├── T4-DM02c3 Hedging Partially
│   │   ├── T4-DM02c4 Converting Structure
│   │   └── T4-DM02c5 Reducing Position
│   ├── T3-DM02d Exit Decisions
│   │   ├── T4-DM02d1 Profit Target
│   │   ├── T4-DM02d2 Stop-Loss
│   │   ├── T4-DM02d3 Time Stop
│   │   ├── T4-DM02d4 Greeks-Based Exit
│   │   ├── T4-DM02d5 Thesis Invalidation
│   │   └── T4-DM02d6 Expiration Handling
│   └── T3-DM02e Position Repair
│       ├── T4-DM02e1 Repair Strategies
│       ├── T4-DM02e2 Rolling Down/Up
│       ├── T4-DM02e3 Adding Wings
│       └── T4-DM02e4 Conversion to Spread
├── T2-DM03 Pre-Trade Checklist (→ MASTER_TRADING_CHECKLISTS.md)
├── T2-DM04 Post-Trade Analysis
│   ├── T3-DM04a Trade Journal Review
│   ├── T3-DM04b Greeks Attribution
│   ├── T3-DM04c Edge Validation
│   ├── T3-DM04d Psychological Review
│   └── T3-DM04e Lessons Learned Log
├── T2-DM05 Automation Decisions
│   ├── T3-DM05a Rules to Automate
│   ├── T3-DM05b Automation Boundaries
│   ├── T3-DM05c Kill Switch Procedures
│   └── T3-DM05d Human Override Rules
└── T2-DM06 Decision Frameworks
    ├── T3-DM06a Decision Tree (→ Decision_Engine.md)
    ├── T3-DM06b Rule-Based System
    ├── T3-DM06c Probabilistic Framework
    ├── T3-DM06d Checklists (→ MASTER_TRADING_CHECKLISTS.md)
    └── T3-DM06e Professional Rules (→ PROFESSIONAL_RULES.md)
```

## 3.10 Strategy Catalog (T3-SC)

```
T3-SC Strategy Catalog
├── T4-SC01 Long Call
├── T4-SC02 Long Put
├── T4-SC03 Short Call (Naked)
├── T4-SC04 Short Put (Naked)
├── T4-SC05 Covered Call (Buy-Write)
├── T4-SC06 Protective Put (Married Put)
├── T4-SC07 Collar
├── T4-SC08 Bull Call Spread
├── T4-SC09 Bull Put Spread
├── T4-SC10 Bear Put Spread
├── T4-SC11 Bear Call Spread
├── T4-SC12 Iron Condor
├── T4-SC13 Iron Butterfly
├── T4-SC14 Long Straddle
├── T4-SC15 Short Straddle
├── T4-SC16 Long Strangle
├── T4-SC17 Short Strangle
├── T4-SC18 Long Call Butterfly
├── T4-SC19 Short Call Butterfly
├── T4-SC20 Long Put Butterfly
├── T4-SC21 Calendar Call Spread
├── T4-SC22 Calendar Put Spread
├── T4-SC23 Diagonal Call Spread
├── T4-SC24 Diagonal Put Spread
├── T4-SC25 Ratio Call Spread
├── T4-SC26 Ratio Put Spread
├── T4-SC27 Backspread (Call/Put)
├── T4-SC28 Risk Reversal
├── T4-SC29 Box Spread
├── T4-SC30 Conversion / Reversal
├── T4-SC31 Long Volatility (Delta-Hedged)
├── T4-SC32 Short Volatility (Delta-Hedged)
├── T4-SC32a Variance Premium Capture
├── T4-SC32b Gamma Scalping
├── T4-SC33 Tail Risk Hedge
├── T4-SC34 Skew Trade
├── T4-SC35 Term Structure Trade
├── T4-SC36 Dividend Capture
├── T4-SC37 Index Arbitrage
├── T4-SC38 VIX Futures Roll Yield Trade
├── T4-SC39 Volatility Surface Arbitrage
├── T4-SC40 Pair Trade / Relative Value
└── T4-SC41 Market Making (Theta Harvesting)
```

---

# 4. GRAPH TYPE 1 — HIERARCHY GRAPH

```
Level 0                     TRADING
                            │
Level 1    ┌───────┬───────┬┴──────┬───────┬───────┬───────┬───────┬───────┬───────┐
           │       │       │       │       │       │       │       │       │       │
          MS      OP      RS      VL      TA      PY      EX      PF      DM      SC
           │       │       │       │       │       │       │       │       │       │
Level 2  10 cat. 10 cat. 10 cat.  9 cat. 14 cat. 14 cat.  9 cat.  8 cat.  6 cat. 41 cat.
           │       │       │       │       │       │       │       │       │       │
Level 3  30+     25+     30+     25+     60+     40+     30+     25+     20+    Leaf
           │       │       │       │       │       │       │       │       │
Level 4  Leaf    Leaf    Leaf    Leaf    Leaf    Leaf    Leaf    Leaf    Leaf
```

**Key:** MS=Market Structure, OP=Options, RS=Risk, VL=Volatility, TA=Technical Analysis, PY=Psychology, EX=Execution, PF=Portfolio, DM=Decision Making, SC=Strategy Catalog

---

# 5. GRAPH TYPE 2 — DEPENDENCY GRAPH

```
DEPENDENCY GRAPH (Direction: Higher → Lower depends on Lower)

Trading
  │
  ├── Decision Making
  │     ├── Portfolio
  │     │     ├── Risk
  │     │     │     ├── Options
  │     │     │     │     └── Market Structure
  │     │     │     └── Volatility
  │     │     │           └── Options
  │     │     │                 └── Market Structure
  │     │     └── Execution
  │     │           └── Market Structure
  │     ├── Technical Analysis
  │     │     └── Market Structure
  │     └── Psychology
  │
  ├── Portfolio
  │     ├── Risk (strong dependency)
  │     ├── Execution (medium dependency)
  │     └── Options (medium dependency)
  │
  ├── Risk
  │     ├── Options (strong dependency)
  │     ├── Volatility (strong dependency)
  │     ├── Psychology (medium dependency)
  │     └── Market Structure (light dependency)
  │
  ├── Options
  │     ├── Market Structure (strong dependency)
  │     └── Volatility (strong dependency for pricing)
  │
  ├── Volatility
  │     ├── Options (strong dependency)
  │     └── Market Structure (medium dependency)
  │
  ├── Execution
  │     └── Market Structure (strong dependency)
  │
  ├── Technical Analysis
  │     └── Market Structure (light dependency)
  │
  └── Psychology (no hard dependencies)

LEARNING ORDER:
  1. Market Structure
  2. Options (parallel: Technical Analysis)
  3. Volatility
  4. Risk
  5. Execution
  6. Portfolio
  7. Psychology (can be anytime)
  8. Decision Making (capstone)
```

---

# 6. GRAPH TYPE 3 — CONCEPT RELATIONSHIP GRAPH

```
KEY RELATIONSHIPS BETWEEN CORE CONCEPTS:

Options ◄──────────► Volatility
   │                        │
   │                        │
   ▼                        ▼
 Greeks ◄────────────► Volatility Surface
   │                        │
   │                        │
   ▼                        ▼
 Risk Management ◄────► Variance Premium
   │                        │
   │                        │
   ▼                        ▼
 Position Sizing ◄────► Volatility Regime
   │                        │
   │                        │
   ▼                        ▼
 Portfolio Management ◄─► Volatility Trading

Technical Analysis ◄────► Entry/Exit Timing
        │                        │
        │                        │
        ▼                        ▼
 Trading Psychology ◄────► Execution Discipline
        │                        │
        │                        │
        ▼                        ▼
   Decision Making ◄──────► Position Management

MARKET STRUCTURE is the foundational layer supporting ALL concepts.

CROSS-DOMAIN EDGES:
  • Technical Analysis → Decision Making (entry/exit signals)
  • Technical Analysis → Options (strike selection from S&R)
  • Psychology → Risk Management (risk acceptance)
  • Psychology → Execution (discipline)
  • Volatility → Options (pricing input)
  • Greeks → Risk (sensitivity measurement)
  • Greeks → Hedging (hedge ratio)
  • Volatility Surface → Strategy Selection (skew/term)
  • Variance Premium → Position Sizing (edge sizing)
```

---

# 7. GRAPH TYPE 4 — FORMULA DEPENDENCY GRAPH

```
FORMULA DEPENDENCY CHAIN (A → B means B depends on A)

Level 1: Foundational Formulas
  │
  ├── Log Return: rₜ = ln(Sₜ/Sₜ₋₁)
  │     └── Used by: All volatility formulas, statistics
  │
  ├── Sample Variance: s² = (1/N)Σ(rᵢ − r̄)²
  │     └── Used by: Historical Volatility, GARCH, EWMA
  │
  ├── Forward Price: F = Se^(rT)
  │     └── Used by: BSM, Put-Call Parity, Option Pricing
  │
  └── Present Value: PV = Xe^(-rT)
        └── Used by: BSM, Put-Call Parity

Level 2: Pricing & Greeks
  │
  ├── Black-Scholes-Merton
  │     ├── d₁ = [ln(S/K) + (r+σ²/2)T] / (σ√T)
  │     ├── d₂ = d₁ − σ√T
  │     ├── Call = SN(d₁) − Ke^(-rT)N(d₂)
  │     └── Put = Ke^(-rT)N(−d₂) − SN(−d₁)
  │           └── Dependencies: Forward Price, Log Return,
  │               Standard Normal CDF
  │
  ├── Greeks (derivatives of BSM)
  │     ├── Delta = N(d₁) [Call] / N(d₁)−1 [Put]
  │     ├── Gamma = N'(d₁) / (Sσ√T)
  │     ├── Vega = S√T · N'(d₁)
  │     ├── Theta = −SσN'(d₁)/(2√T) − rKe^(-rT)N(d₂) [Call]
  │     └── Rho = KTe^(-rT)N(d₂) [Call]
  │           └── Dependencies: BSM, Standard Normal PDF/CDF
  │
  └── Put-Call Parity: C + Ke^(-rT) = P + S
        └── Dependencies: Forward Price, Present Value

Level 3: Position & Risk
  │
  ├── Position Delta = Σ(Δᵢ × Nᵢ)
  ├── Position Gamma = Σ(Γᵢ × Nᵢ)
  ├── Position Vega   = Σ(Vᵢ × Nᵢ)
  │     └── Dependencies: Greeks
  │
  ├── Delta-Hedged P&L: ½(Sₜ₊₁−Sₜ)²Γ + θ − r(C−ΔSₜ)
  │     └── Dependencies: Greeks
  │
  ├── Vega-Based Edge: Vega × (σ_realized − σ_implied)
  ├── Gamma-Based Edge: ½S²Γ(σ²_realized − σ²_implied)
  ├── Gamma-Vega Link: Vega = σTS²Γ
  │     └── Dependencies: Greeks, Volatility
  │
  ├── Kelly Criterion: f* = (bp − q)/b
  │     └── Dependencies: Probability, Expectancy
  │
  ├── Position Size = (Cap × Risk%) / (Entry − Stop)
  │     └── Dependencies: Kelly, Risk Management
  │
  └── Expectancy: (W% × AvgW) − (L% × AvgL)
        └── Dependencies: Probability, Trade Statistics

Level 4: Volatility Forecasting
  │
  ├── EWMA: σ²ₜ = λσ²ₜ₋₁ + (1−λ)r²ₜ₋₁
  │     └── Dependencies: Log Return, Variance
  │
  ├── GARCH(1,1): σ²ₜ = γV + αr²ₜ₋₁ + βσ²ₜ₋₁
  │     └── Dependencies: EWMA, Variance, Log Return
  │
  ├── Annualization: σ_annual = σ_period × √(periods/year)
  │     └── Dependencies: Variance
  │
  └── HV Estimation: Multiple estimators (C2C, Parkinson, GK, RS, YZ)
        └── Dependencies: Log Return, High/Low/Close Data

Level 5: Technical Analysis
  │
  ├── SMA = (1/n)ΣPᵢ
  │     └── Dependencies: Price Data
  ├── EMA = αPₜ + (1−α)EMAₜ₋₁
  │     └── Dependencies: SMA (initial value), Price Data
  ├── RSI = 100 − 100/(1+RS)
  │     └── Dependencies: Price Data (gains/losses)
  ├── MACD = EMA₁₂ − EMA₂₆
  │     └── Dependencies: EMA
  ├── Bollinger Bands = MA ± kσ
  │     └── Dependencies: SMA, Standard Deviation
  └── ATR = (1/n)ΣTRᵢ (TR = max(H−L, H−Cₚ, L−Cₚ))
        └── Dependencies: High, Low, Close Data
```

---

# 8. GRAPH TYPE 5 — GREEKS INTERACTION GRAPH

```
                         ┌──────────────────────────────────────────────────────────────────────┐
                         │                         GREEKS INTERACTION MAP                        │
                         └──────────────────────────────────────────────────────────────────────┘

  ┌────────────────────────────────────────────────────────────────────────────────────────────┐
  │                                        DELTA (Δ)                                            │
  │     ∂V/∂S — First-order directional sensitivity                                             │
  │     Range: Calls [0, +1], Puts [-1, 0]                                                     │
  │     Primary: Directional exposure, hedge ratio                                              │
  ├────────────────────────────────────────────────────────────────────────────────────────────┤
  │                                               │                                              │
  │                               Δ changes with S                                             │
  │                                      │                                                      │
  │                                      ▼                                                      │
  │                          ┌──────────────────────┐                                          │
  │                          │      GAMMA (Γ)       │                                          │
  │                          │     ∂²V/∂S²          │                                          │
  │                          │   Convexity/Curvature │                                          │
  │                          │  High for ATM, near   │                                          │
  │                          │       expiry          │                                          │
  │                          │  Determines hedge     │                                          │
  │                          │  rebalancing frequency│                                          │
  │                          └──────────────────────┘                                          │
  │                                     │                                                       │
  │                                     │                                                       │
  │                    ┌────────────────┼────────────────┐                                      │
  │                    │                │                │                                      │
  │                    ▼                ▼                ▼                                      │
  │          ┌──────────────┐ ┌──────────────┐ ┌──────────────┐                                │
  │          │   VANNA      │ │  GAMMA-VEGA  │ │    SPEED     │                                │
  │          │  ∂Δ/∂σ       │ │  vega=σTS²Γ  │ │  ∂Γ/∂S      │                                │
  │          │  ∂Vega/∂S    │ │  Key link    │ │  3rd order   │                                │
  │          └──────────────┘ │  between     │ └──────────────┘                                │
  │                           │  gamma & vega│                                                 │
  │                           └──────────────┘                                                 │
  │                                     │                                                       │
  │                                     │                                                       │
  │                                     ▼                                                       │
  │                          ┌──────────────────────┐                                          │
  │                          │       VEGA (ν)       │                                          │
  │                          │     ∂V/∂σ            │                                          │
  │                          │  Sensitivity to IV   │                                          │
  │                          │  High for ATM+long   │                                          │
  │                          │       dated          │                                          │
  │                          └──────────────────────┘                                          │
  │                                     │                                                       │
  │                                     │                                                       │
  │                                     ▼                                                       │
  │                          ┌──────────────────────┐                                          │
  │                          │   THETA (Θ)          │                                          │
  │                          │   ∂V/∂t — Time decay │                                          │
  │                          │   Long: negative     │                                          │
  │                          │   Short: positive    │                                          │
  │                          │   ATM highest decay  │                                          │
  │                          └──────────────────────┘                                          │
  │                                     │                                                       │
  │               ┌─────────────────────┼─────────────────────┐                                 │
  │               │                     │                     │                                 │
  │               ▼                     ▼                     ▼                                 │
  │     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐                              │
  │     │ THETA-GAMMA  │     │ THETA-VEGA   │     │    CHARM     │                              │
  │     │ In hedged    │     │ Opposite     │     │  ∂Δ/∂t      │                              │
  │     │ portfolio:   │     │ signs:       │     │  Delta drift │                              │
  │     │ ½Γσ²S²+θ≈0  │     │ long vega =  │     │  over time   │                              │
  │     └──────────────┘     │ -theta       │     └──────────────┘                              │
  │                          │ short vega = │                                                  │
  │                          │ +theta       │                                                  │
  │                          └──────────────┘                                                  │
  │                                     │                                                       │
  │                                     ▼                                                       │
  │                          ┌──────────────────────┐                                          │
  │                          │     RHO (ρ)          │                                          │
  │                          │   ∂V/∂r — Rate       │                                          │
  │                          │   sensitivity        │                                          │
  │                          │   Small for short    │                                          │
  │                          │   dated, relevant    │                                          │
  │                          │   for LEAPS          │                                          │
  │                          └──────────────────────┘                                          │
  └────────────────────────────────────────────────────────────────────────────────────────────┘

GREEKS INTERACTION SUMMARY TABLE:

| Greek | Measures | Sign (Long) | Sign (Short) | Related To | Formula Link |
|-------|----------|-------------|--------------|------------|--------------|
| Delta | ∂V/∂S | Positive | Negative | Gamma, Vanna, Charm | Δ = N(d₁) [Call] |
| Gamma | ∂²V/∂S² | Positive | Negative | Delta, Vega, Speed | Γ = N'(d₁)/(Sσ√T) |
| Vega | ∂V/∂σ | Positive | Negative | Gamma, Vanna, Theta | ν = S√T·N'(d₁) |
| Theta | ∂V/∂t | Negative | Positive | Gamma, Vega | Θ = −SσN'(d₁)/(2√T) |
| Rho | ∂V/∂r | Positive | Negative | (Independent) | ρ = KTe^(-rT)N(d₂) |
| Vanna | ∂Δ/∂σ | — | — | Delta, Vega | ∂Δ/∂σ = ∂Vega/∂S |
| Charm | ∂Δ/∂t | — | — | Delta, Theta | ∂Δ/∂t |
| Speed | ∂Γ/∂S | — | — | Gamma | ∂Γ/∂S (3rd order) |

DELTA-HEDGED PORTFOLIO P&L DECOMPOSITION:
  dP&L = ½(Sₜ₊₁ − Sₜ)²Γ + θ·dt + ν·dσ + ρ·dr − r(C − ΔSₜ)·dt
        └──────────┘   └────┘   └────┘   └────┘   └──────────┘
         Gamma Profit   Time    Vega     Rho      Financing
```

---

# 9. GRAPH TYPE 6 — VOLATILITY INTERACTION GRAPH

```
                        ┌────────────────────────────────────────────────┐
                        │           VOLATILITY INTERACTION MAP           │
                        └────────────────────────────────────────────────┘

  ┌──────────────────────────────────────────────────────────────────────────────────────────┐
  │                                                                                          │
  │                          ┌──────────────────────────┐                                    │
  │                          │    HISTORICAL VOLATILITY   │                                    │
  │                          │     (Backward-Looking)     │                                    │
  │                          │  Actual past price variation│                                   │
  │                          └───────────┬──────────────┘                                    │
  │                                      │                                                    │
  │                          ┌───────────▼──────────────┐                                    │
  │                          │     VOLATILITY MODELS     │                                    │
  │                          │   SMA, EWMA, GARCH, HAR   │                                    │
  │                          │   Forecast future HV      │                                    │
  │                          └───────────┬──────────────┘                                    │
  │                                      │                                                    │
  │                          Compare to: │                                                    │
  │                                      ▼                                                    │
  │                          ┌──────────────────────────┐                                    │
  │                          │    IMPLIED VOLATILITY     │                                    │
  │                          │     (Forward-Looking)     │                                    │
  │                          │ Market's priced-in forecast│                                   │
  │                          └───────────┬──────────────┘                                    │
  │                                      │                                                    │
  │                    ┌─────────────────┼─────────────────┐                                  │
  │                    │                 │                 │                                  │
  │                    ▼                 ▼                 ▼                                  │
  │          ┌────────────────┐ ┌────────────────┐ ┌────────────────┐                        │
  │          │   IV LEVEL      │ │    IV SKEW      │ │  TERM STRUCTURE│                      │
  │          │  ATM IV value   │ │  Across strikes  │ │  Across expiries│                    │
  │          └────────────────┘ └────────────────┘ └────────────────┘                        │
  │                    │                 │                 │                                  │
  │                    └─────────────────┼─────────────────┘                                  │
  │                                      │                                                    │
  │                                      ▼                                                    │
  │                          ┌──────────────────────────┐                                    │
  │                          │    VOLATILITY SURFACE     │                                    │
  │                          │  3D: Strike × Expiry × IV │                                   │
  │                          │  ~80% Level, ~10% Tilt,   │                                   │
  │                          │  ~5% Twist (PCA)          │                                   │
  │                          └───────────┬──────────────┘                                    │
  │                                      │                                                    │
  │                    ┌─────────────────┼─────────────────┐                                  │
  │                    │                 │                 │                                  │
  │                    ▼                 ▼                 ▼                                  │
  │          ┌────────────────┐ ┌────────────────┐ ┌────────────────┐                        │
  │          │ IV vs RV EDGE  │ │  VARIANCE       │ │  VOLATILITY    │                      │
  │          │ Vega-Based     │ │  PREMIUM        │ │  REGIME        │                      │
  │          │ Gamma-Based    │ │  IV>RV average  │ │  High/Normal/   │                     │
  │          └────────────────┘ └────────────────┘ │  Low/Crisis    │                      │
  │                                      │         └────────────────┘                        │
  │                                      │                 │                                  │
  │                                      ▼                 ▼                                  │
  │                          ┌──────────────────────────┐                                    │
  │                          │    VOLATILITY TRADING     │                                    │
  │                          │  Long/Short Vol Strategies│                                   │
  │                          │  Skew Trades, Surface     │                                   │
  │                          │  Calendar Spreads, etc.   │                                   │
  │                          └──────────────────────────┘                                    │
  │                                      │                                                    │
  │                                      ▼                                                    │
  │                          ┌──────────────────────────┐                                    │
  │                          │ VOLATILITY DERIVATIVES    │                                   │
  │                          │  VIX, India VIX, Var Swaps│                                  │
  │                          └──────────────────────────┘                                    │
  │                                                                                          │
  └──────────────────────────────────────────────────────────────────────────────────────────┘

STYLIZED FACTS DEPENDENCIES:
  Volatility Clustering → GARCH models capture
  Mean Reversion → Term structure and VRP analysis
  Fat Tails → Skew/smile, tail risk hedging
  Leverage Effect → Downward skew in equities
  Long Memory → HAR-RV model, fractional integration
```

---

# 10. GRAPH TYPE 7 — STRATEGY RELATIONSHIP GRAPH

```
STRATEGY RELATIONSHIP MAP (Arrows: Converts to / Hedge / Opposite)

                            ┌─────────────────┐
                            │   LONG CALL      │◄─────────────────┐
                            │   Bullish, Ltd.Loss│               │
                            └────────┬────────┘                 │
                                     │                          │
                 Convert to spread   │                          │
                 by selling OTM call │                          │
                                     ▼                          │
                            ┌─────────────────┐               │
                            │  BULL CALL       │               │
                            │  SPREAD          │               │
                            │  Bullish, Ltd Risk│              │
                            └────────┬────────┘               │
                                     │                          │
                   Opposite          │                          │
                  risk profile       │                          │
                                     ▼                          │
                            ┌─────────────────┐               │
              ┌─────────────│  BEAR PUT        │               │
              │             │  SPREAD          │               │
              │             │  Bearish, Ltd Risk│              │
              │             └────────┬────────┘               │
              │                      │                          │
              │      Opposite        │         Opposite        │
              │     risk profile     │        payoff profile   │
              │                      ▼                          ▼
              │             ┌─────────────────┐  ┌─────────────────┐
              │             │   LONG PUT       │  │  SHORT CALL     │
              │             │   Bearish, Ltd Loss│  Bearish, Unltd Loss│
              │             └─────────────────┘  └─────────────────┘
              │
              │                              SHORT VOLATILITY
              │                              ┌──────────────────────┐
              │     ┌────────────────────────│   SHORT STRADDLE     │─── Short Vol, +Theta
              │     │                        │   Short Call + Put   │
              │     │                        └───────────┬──────────┘
              │     │                                    │
              │     │                     Add wings for  │ defined risk
              │     │                                    ▼
              │     │                        ┌──────────────────────┐
              │     │                        │  IRON CONDOR        │
              │     │                        │  Short Vol, Ltd Risk│
              │     │                        └──────────────────────┘
              │     │
              │     │               LONG VOLATILITY
              │     │               ┌──────────────────────┐
              │     └───────────────│   LONG STRADDLE      │─── Long Vol, −Theta
              │                    │   Long Call + Put     │
              │                    └───────────┬──────────┘
              │                                │
              │                    OTM versions │ for lower cost
              │                                ▼
              │                    ┌──────────────────────┐
              │                    │  LONG STRANGLE       │
              │                    │  Long Vol, Wide Break│
              │                    └──────────────────────┘
              │
              │                    INCOME GENERATION
              │                    ┌──────────────────────┐
              │         ┌──────────│   COVERED CALL       │─── Stock + Short Call
              │         │          │   Bullish Income     │
              │         │          └───────────┬──────────┘
              │         │                      │
              │         │     Add put for      │ protection
              │         │                      ▼
              │         │          ┌──────────────────────┐
              │         │          │     COLLAR           │
              │         │          │  Covered Call + Put  │
              │         │          └──────────────────────┘
              │         │
              │         │          ┌──────────────────────┐
              │         └──────────│  SHORT PUT (CSP)     │─── Cash-Secured Put
              │                    │  Bullish / Neutral   │
              │                    └──────────────────────┘
              │
              │                    ADVANCED STRUCTURES
              │                    ┌──────────────────────┐
              │                    │  CALENDAR SPREAD     │
              │                    │  Term Structure Trade│
              │                    └──────────────────────┘
              │
              │                    ┌──────────────────────┐
              │                    │  DIAGONAL SPREAD     │
              │                    │  Direction + Time    │
              │                    └──────────────────────┘
              │
              │                    ┌──────────────────────┐
              │                    │  BUTTERFLY           │
              │                    │  Neutral, Narrow     │
              │                    └──────────────────────┘
              │
              │                    ┌──────────────────────┐
              │                    │  RISK REVERSAL       │
              │                    │  Synthetic Direction  │
              │                    └──────────────────────┘
              │
              │                    HEDGING STRATEGIES
              │                    ┌──────────────────────┐
              │                    │  PROTECTIVE PUT      │─── Stock + Long Put
              │                    │  Portfolio Insurance │
              │                    └──────────────────────┘
              │
              │                    ┌──────────────────────┐
              │                    │  TAIL HEDGE          │
              │                    │  OTM Put Purchase    │
              │                    └──────────────────────┘
              │
              │                    ARBITRAGE
              │                    ┌──────────────────────┐
              │                    │  CONVERSION/REVERSAL │
              │                    │  Put-Call Parity Arb │
              │                    └──────────────────────┘
              │
              │                    ┌──────────────────────┐
              │                    │  BOX SPREAD          │
              │                    │  Synthetic Financing │
              └────────────────────└──────────────────────┘
```

---

# 11. GRAPH TYPE 8 — MARKET MECHANICS GRAPH

```
                         ┌──────────────────────────────────────────────────────────┐
                         │                    MARKET MECHANICS                      │
                         └──────────────────────────────────────────────────────────┘

PRICE DISCOVERY FLOW:
  Order Book (Bids/Asks) → Order Matching → Trade Execution → Price Update
        │                                                           │
        └───────────────────── Feedback Loop ──────────────────────┘

OPTION PRICE FORMATION:
  Underlying Price (S)  ──────┐
  Strike Price (K)      ──────┤
  Time to Expiry (T)    ──────┤──► Option Pricing Model ──► Theoretical Value
  Interest Rate (r)     ──────┤                              │
  Dividends (q/d)       ──────┤                              ▼
  Implied Volatility (σ) ─────┘                    Market Price (Premium)
                                                          │
                                                    ┌─────┴─────┐
                                                    │            │
                                                    ▼            ▼
                                              Intrinsic      Time Value
                                                 Value           │
                                                              ┌──┴──┐
                                                              │     │
                                                              ▼     ▼
                                                       Time Premium Vol Premium

GREEKS TRANSMISSION:
  Underlying Price Change
        │
        ├──► Delta: ∂V/∂S ───► Position P&L change
        │         │
        │         └──► Gamma: ∂Δ/∂S ───► Delta changes ───► Rehedge required
        │
        ├──► Vega: ∂V/∂σ ───► IV change impact
        │         │
        │         └──► Vanna: ∂Δ/∂σ ───► Delta changes from IV
        │
        ├──► Theta: ∂V/∂t ───► Time decay
        │
        └──► Rho: ∂V/∂r ───► Rate impact

SETTLEMENT MECHANICS (Indian Market):
  Trade Day (T) ──► Premium Payment (T+1) ──► Expiry (Weekly/Monthly)
        │                                              │
        │                                              ▼
        │                                    Settlement Day
        │                                    (Thursday expiry)
        │                                              │
        │                                    ┌─────────┴─────────┐
        │                                    │                   │
        │                                    ▼                   ▼
        │                               ITM Options         OTM Options
        │                               Auto-Exercised      Expire Worthless
        │                                    │
        │                                    ▼
        │                            Cash Settlement
        │                            (Diff × Lot Size)
        │
        └──► MTM (Futures): Daily P&L settlement

MARGIN MECHANICS (Indian F&O):
  Position Risk ──► SPAN Calculation ──► Initial Margin
        │                                      │
        │                                      ├──► Premium Margin (Short options)
        │                                      ├──► Exposure Margin
        │                                      ├──► ELM (Extreme Loss Margin)
        │                                      │
        │                                      ▼
        │                                Total Margin Required
        │                                      │
        │                                      ▼
        │                                Margin Utilization %
        │                                      │
        │                                      ▼
        │                                F&O Ban Triggered
        │                                (If >95% OI limit)
        │
        └──► MTM Margin (Futures only) ──► Daily Cash Flow
```

---

# 12. GRAPH TYPE 9 — RISK FLOW GRAPH

```
                            ┌─────────────────────────────────────────────────────────┐
                            │                    RISK FLOW MAP                        │
                            │  From Market Data → Risk Measurement → Risk Action      │
                            └─────────────────────────────────────────────────────────┘

  ┌────────────────┐    ┌────────────────┐    ┌────────────────┐    ┌────────────────┐
  │  MARKET DATA   │───►│  GREEK COMPUTATION │───►│  POSITION RISK │───►│  RISK DECISIONS │
  │  Price, IV,    │    │  Δ, Γ, ν, Θ, ρ   │    │  Aggregation   │    │  Hedge, Adjust, │
  │  Time, Rates   │    │  per contract    │    │  Limits Check  │    │  Close, Nothing  │
  └────────────────┘    └────────────────┘    └────────────────┘    └────────────────┘
                                                      │
                                                      ▼
                                            ┌────────────────┐
                                            │ SCENARIO ANALYSIS│
                                            │  +/-1σ, +/-2σ,  │
                                            │  Gap, Tail,     │
                                            │  IV Change      │
                                            └────────────────┘
                                                      │
                                                      ▼
                                            ┌────────────────┐
                                            │ STRESS TESTING  │
                                            │  Historical/    │
                                            │  Hypothetical   │
                                            │  Worst-Case     │
                                            └────────────────┘

RISK CATEGORY HIERARCHY:

                        ┌────────────────────────────────────┐
                        │          TOTAL TRADING RISK         │
                        └────────────────────────────────────┘
                                   │
         ┌─────────────────────────┼─────────────────────────┐
         │                         │                         │
         ▼                         ▼                         ▼
  ┌──────────────┐       ┌──────────────────┐       ┌──────────────────┐
  │ MARKET RISK  │       │ CREDIT/COUNTER-  │       │ OPERATIONAL RISK │
  │  (T2-RS04)   │       │ PARTY RISK      │       │   (T2-RS06)       │
  │              │       │  (T2-RS06b)     │       │                   │
  ├──────────────┤       ├──────────────────┤       ├──────────────────┤
  │• Directional│       │• Counterparty    │       │• System Failure  │
  │• Volatility │       │• Settlement      │       │• Connectivity    │
  │• Gap        │       │• Exchange Default│       │• Data Errors     │
  │• Liquidity  │       │• Broker Default  │       │• Runtime Errors  │
  │• Tail       │       └──────────────────┘       │• Human Error     │
  │• Correlation│                                    └──────────────────┘
  │• Systemic   │
  └──────────────┘

         │
         ▼
  ┌──────────────────────────────────────────────────────────────────────┐
  │                     OPTION-SPECIFIC RISKS (T2-RS05)                   │
  ├──────────────────────────────────────────────────────────────────────┤
  │  Assignment Risk │ Pin Risk │ Dividend Risk │ Expiry Risk │ IV Crush │
  │  Skew Risk      │ Term Structure Risk │ Model Risk │ Vega Risk      │
  └──────────────────────────────────────────────────────────────────────┘

CAPITAL PRESERVATION HIERARCHY:

  Level 1: Trade Level
    ├── Predefined Stop-Loss
    ├── Max Loss Per Trade (e.g., 1-2% of capital)
    ├── Kelly-Based Position Sizing
    └── Greeks-Based Risk Limits

  Level 2: Day / Strategy Level
    ├── Max Loss Per Day
    ├── Max Loss Per Strategy
    ├── Greeks Limits Per Strategy
    └── Strategy Concentration Limits

  Level 3: Portfolio Level
    ├── Maximum Drawdown Limit
    ├── Risk of Ruin Monitoring
    ├── Margin Utilization Limit
    ├── Leverage Ratio Limit
    └── Total Greeks Limits

  Level 4: Meta Level
    ├── Meta Risks (counterparty, ops, fraud)
    ├── Regulatory Compliance
    ├── Tax Consequences
    └── Capital Adequacy
```

---

# 13. GRAPH TYPE 10 — TRADE LIFECYCLE GRAPH

```
                        TRADE LIFECYCLE ── 10 Stages
                        ┌────────────────────────────┐
                        │   Full Lifecycle of a Trade │
                        └────────────────────────────┘

  STAGE 1: IDEA GENERATION
  │
  ├── Source: Screen, News, Event, Pattern, Signal
  ├── Inputs: Market Condition, Volatility Regime, Technical Setup
  ├── Output: Trade Hypothesis (Direction / Vol / Relative Value / Arbitrage)
  └── Documents: Pre-Trade Checklist, Decision Engine Rules
      │
      ▼
  STAGE 2: ANALYSIS & DUE DILIGENCE
  │
  ├── Market Analysis
  │   ├── Trend Assessment (TA → T1-TA)
  │   ├── Volatility Assessment (IV/HV, Skew, Term → T1-VL)
  │   ├── Event Calendar Check
  │   └── Liquidity Assessment
  ├── Strategy Selection
  │   ├── Directional vs Volatility vs Premium
  │   ├── Strike Selection (Delta, Probability, Skew)
  │   ├── Expiry Selection (Theta/Vega Trade-off)
  │   └── Structure Optimization (Max Edge)
  ├── Risk Assessment
  │   ├── Greeks Profile Analysis
  │   ├── Max Loss / Max Profit / Break-even
  │   ├── Scenario Analysis (up/down/flat/vol change)
  │   └── Edge Calculation (EV, Vega-Based, Gamma-Based)
  └── Output: Trade Plan Document
      │
      ▼
  STAGE 3: POSITION SIZING
  │
  ├── Kelly Criterion (fractional for options)
  ├── Volatility-Adjusted Sizing
  ├── Portfolio Risk Budget Check
  ├── Greeks Limits Check (Δ, Γ, ν, Θ limits)
  ├── Margin Check
  └── Output: Number of Contracts / Notional Size
      │
      ▼
  STAGE 4: ENTRY EXECUTION
  │
  ├── Order Type Selection (Limit vs Market)
  ├── Execution Timing (Intraday signal / Opening / Closing)
  ├── Legging Strategy (for multi-leg: legs vs complex order)
  ├── Scale-In Tactics (partial fills)
  └── Output: Filled Position Entry
      │
      ▼
  STAGE 5: INITIAL HEDGE SETUP
  │
  ├── Delta Hedge (if required to neutralize direction)
  ├── Hedge Ratio Determination
  ├── Hedge Instrument Selection (Stock, Future, Option)
  └── Output: Hedged/Unhedged Position with Risk Profile
      │
      ▼
  STAGE 6: POSITION MONITORING
  │
  ├── Greeks Tracking (Δ, Γ, ν, Θ changes)
  ├── P&L Monitoring (P&L attribution: time, vol, direction)
  ├── Technical Monitoring (S&R, trend, patterns)
  ├── Stress Level Monitoring (Greeks vs limits)
  ├── News/Event Monitoring
  └── Output: Position Status Dashboard
      │
      ▼
  STAGE 7: ADJUSTMENT (As Needed)
  │
  ├── Rolling (Forward to next expiry / Sideways to different strike)
  ├── Adding/Reducing (Scale-in/out)
  ├── Hedging (Partial hedge / Rehedge delta)
  ├── Restructuring (Convert to spread / Add wings)
  ├── Thesis Change Response (Market shift, volatility regime change)
  └── Output: Modified Position
      │
      ▼
  STAGE 8: EXIT DECISION
  │
  ├── Profit Target Hit
  ├── Stop-Loss Hit
  ├── Time Stop (Thesis expired)
  ├── Greeks-Based Exit (Gamma/Theta too high)
  ├── Thesis Invalidation
  ├── Expiration Handling (Close/Roll/Let expire)
  └── Output: Exit Order
      │
      ▼
  STAGE 9: POST-TRADE ANALYSIS
  │
  ├── P&L Attribution (How much came from direction/vol/time/other?)
  ├── Greeks Attribution (Was the expected Greeks behavior realized?)
  ├── Edge Validation (Was the original edge thesis correct?)
  ├── Execution Quality (Slippage, fill time, cost)
  ├─┬ Psychological Review
  │  ├── Process Adherence (Did I follow the plan?)
  │  ├── Emotional State (Fear, greed, frustration?)
  │  └── Lessons Learned
  └── Output: Trade Journal Entry
      │
      ▼
  STAGE 10: LEARNING & ITERATION
  │
  ├── Update Trade Statistics (Win%, Avg Win, Avg Loss, Expectancy)
  ├── Update Edge Assessment (Is edge still there?)
  ├── Strategy Performance Tracking
  ├── System Improvements (What to change in process?)
  └── Output: Refined Trading Plan
```

---

# 14. GRAPH TYPE 11 — DECISION FLOW GRAPH

```
                          TRADE DECISION TREE (Simplified)
                          ┌─────────────────────────────┐
                          │   NEW TRADE OPPORTUNITY      │
                          └─────────────┬───────────────┘
                                        │
                    ┌───────────────────┴───────────────────┐
                    │                                       │
                    ▼                                       ▼
          ┌─────────────────┐                     ┌─────────────────┐
          │ Is Market Open   │ No                  │ WAIT / ABORT    │
          │ & Liquid?        │────────────────────►│ Log Opportunity │
          └────────┬────────┘                     └─────────────────┘
                   │ Yes
                   ▼
          ┌─────────────────┐
          │ Market Condition │
          │ Assessment       │
          └────────┬────────┘
           ┌──────┼──────┐
           ▼      ▼      ▼
      ┌────────┐ ┌────┐ ┌──────┐
      │Trending│ │Range│ │Event │
      └───┬────┘ └─┬──┘ └──┬───┘
          │        │       │
          ▼        ▼       ▼
    ┌────────┐ ┌────────┐ ┌────────┐
    │Check   │ │Check   │ │Check   │
    │Volatility│ │Volatility│ │IV Rank  │
    └───┬────┘ └───┬────┘ └───┬────┘
        │         │         │
        └─────────┼─────────┘
                  ▼
          ┌─────────────────┐
          │ Strategy Select  │
          │ (Decision Tree)  │
          └────────┬────────┘
                   │
          ┌────────┴────────┐
          │                 │
          ▼                 ▼
   ┌──────────────┐  ┌──────────────┐
   │ Directional  │  │ Non-Directional  │
   │ Strategy     │  │ Vol Strategy     │
   └──────────────┘  └──────────────┘
          │                 │
          ▼                 ▼
   ┌──────────────┐  ┌──────────────┐
   │ Strike &     │  │ Strike &     │
   │ Expiry Select│  │ Expiry Select│
   └──────┬───────┘  └──────┬───────┘
          │                 │
          ▼                 ▼
   ┌──────────────┐  ┌──────────────┐
   │ Edge > 0?    │  │ Edge > 0?    │
   │ EV Positive? │  │ EV Positive? │
   └──────┬───────┘  └──────┬───────┘
          │ No              │ No
          ▼                 ▼
   ┌──────────────┐  ┌──────────────┐
   │ REJECT TRADE │  │ REJECT TRADE │
   └──────────────┘  └──────────────┘
          │ Yes              │ Yes
          ▼                 ▼
   ┌──────────────┐  ┌──────────────┐
   │ Position     │  │ Position     │
   │ Sizing       │  │ Sizing       │
   │ (Kelly, etc.)│  │ (Kelly, etc.)│
   └──────┬───────┘  └──────┬───────┘
          │                 │
          ▼                 ▼
   ┌──────────────┐  ┌──────────────┐
   │ Risk Limit   │  │ Risk Limit   │
   │ Check        │  │ Check        │
   │ (all limits) │  │ (all limits) │
   └──────┬───────┘  └──────┬───────┘
          │ Fail            │ Fail
          ▼                 ▼
   ┌──────────────┐  ┌──────────────┐
   │ REJECT /      │  │ REJECT /     │
   │ REDUCE SIZE   │  │ REDUCE SIZE  │
   └──────────────┘  └──────────────┘
          │ Pass             │ Pass
          ▼                 ▼
   ┌──────────────┐  ┌──────────────┐
   │ ENTRY         │  │ ENTRY        │
   │ EXECUTION     │  │ EXECUTION    │
   └──────┬───────┘  └──────┬───────┘
          │                 │
          └────────┬────────┘
                   ▼
          ┌─────────────────┐
          │ POSITION MANAGEMENT│
          │ (Monitor, Adjust, │
          │  Exit)            │
          └─────────────────┘
```

---

# 15. GRAPH TYPE 12 — PORTFOLIO GRAPH

```
                           PORTFOLIO STRUCTURE
                           ┌────────────────────────────────────────┐
                           │           TRADING PORTFOLIO            │
                           │         Total Risk Capital: XXX        │
                           └────────────────────────────────────────┘
                                        │
        ┌───────────────────────┬───────┴───────┬───────────────────────┐
        │                       │               │                       │
        ▼                       ▼               ▼                       ▼
┌───────────────┐     ┌───────────────┐ ┌───────────────┐     ┌───────────────┐
│  Strategy 1   │     │  Strategy 2   │ │  Strategy 3   │     │  Hedge         │
│  (Directional)│     │  (Vol Arb)    │ │  (Theta Farm) │     │  Overlay       │
├───────────────┤     ├───────────────┤ ├───────────────┤     ├───────────────┤
│Capital: XX%   │     │Capital: XX%   │ │Capital: XX%   │     │Capital: XX%    │
│Δ Target: +0.3 │     │Δ Target: 0.0  │ │Δ Target: 0.0  │     │Δ: from hedge   │
│Γ Target: +0.1 │     │Γ Target: -0.2 │ │Γ Target: -0.5 │     │Γ: from tail    │
│ν Target: +0.2 │     │ν Target: -0.3 │ │ν Target: -0.6 │     │ν: from hedge   │
│Θ Target: -0.05│     │Θ Target: +0.1 │ │Θ Target: +0.4 │     │Θ: cost         │
└───────────────┘     └───────────────┘ └───────────────┘     └───────────────┘
        │                       │               │                       │
        └───────────────────────┴───────┬───────┴───────────────────────┘
                                        │
                                        ▼
                          ┌─────────────────────────┐
                          │   PORTFOLIO AGGREGATION   │
                          ├─────────────────────────┤
                          │   Net Delta: +0.15       │
                          │   Net Gamma: −0.6        │
                          │   Net Vega: −0.7         │
                          │   Net Theta: +0.45       │
                          │   Margin Util: 45%       │
                          │   Leverage: 3.2x         │
                          │   VaR (95%): −2.1%       │
                          │   Expected Edge/Day: 0.3%│
                          └─────────────────────────┘

PORTFOLIO RISK BUDGETING:

  ┌──────────────────────────────────────────────────────────────────┐
  │                      RISK ALLOCATION BY STRATEGY                  │
  ├────────────┬───────────┬──────────┬──────────┬──────────────────┤
  │ STRATEGY   │ CAPITAL % │ RISK %   │ CORREL-  │ CONTRIBUTED      │
  │            │           │ (per trade│ ATION    │ PORTFOLIO RISK   │
  │            │           │  / day)  │ TO PORT  │                  │
  ├────────────┼───────────┼──────────┼──────────┼──────────────────┤
  │ Directional│ 30%       │ 1%/trade │ 0.6      │ 18% of portfolio │
  │ Vol Arb    │ 30%       │ 0.5%/tr  │ 0.2      │ 6% of portfolio  │
  │ Theta Farm │ 30%       │ 2%/trade │ 0.1      │ 3% of portfolio  │
  │ Hedge      │ 10% (cost)│ N/A      │ −0.5     │ −5% (reduction)  │
  ├────────────┼───────────┼──────────┼──────────┼──────────────────┤
  │ TOTAL      │ 100%      │ —        │ 0.28 avg │ 22% net risk     │
  └────────────┴───────────┴──────────┴──────────┴──────────────────┘

CORRELATION MATRIX BETWEEN STRATEGIES:

            │ Directional │ Vol Arb  │ Theta Farm │ Hedge
────────────┼─────────────┼──────────┼────────────┼────────
Directional │ 1.0         │ 0.3      │ −0.2       │ 0.6
Vol Arb     │ 0.3         │ 1.0      │ 0.7        │ 0.1
Theta Farm  │ −0.2        │ 0.7      │ 1.0        │ −0.3
Hedge       │ 0.6         │ 0.1      │ −0.3       │ 1.0

PORTFOLIO REBALANCING TRIGGERS:
  1. Greeks drift outside target bands
  2. Volatility regime change
  3. Strategy P&L reaches profit target or stop
  4. Drawdown exceeds limit
  5. Margin utilization changes significantly
  6. New trade opportunity with better edge
```

---

# 16. GRAPH TYPE 13 — INDIAN MARKET GRAPH

```
                   INDIAN MARKET INTEGRATION GRAPH
                   ┌─────────────────────────────────────────────┐
                   │           INDIAN EQUITY DERIVATIVES         │
                   │           (NSE/BSE — F&O Segment)          │
                   └─────────────────────────────────────────────┘
                                    │
        ┌───────────────────────────┼───────────────────────────┐
        │                           │                           │
        ▼                           ▼                           ▼
┌───────────────┐       ┌───────────────────┐       ┌───────────────────┐
│  NIFTY 50     │       │ BANKNIFTY          │       │  INDIA VIX        │
│  Index        │       │  Index             │       │  Volatility Index │
│  Lot: 50      │       │  Lot: 15           │       │  Based on NIFTY   │
│  Weekly+Monthly│       │  Weekly+Monthly    │       │  Options Prices   │
└───────┬───────┘       └────────┬──────────┘       └────────┬──────────┘
        │                       │                           │
        └───────────────────────┼───────────────────────────┘
                                │
                                ▼
                   ┌──────────────────────────────┐
                   │   OPTION CHAIN DATA          │
                   │   Strikes, Premium, OI,      │
                   │   Volume, IV, PCR, Max Pain  │
                   └──────────────┬───────────────┘
                                  │
        ┌─────────────────────────┼─────────────────────────┐
        │                         │                         │
        ▼                         ▼                         ▼
┌───────────────┐       ┌───────────────────┐       ┌───────────────────┐
│ PUT-CALL      │       │ MAX PAIN          │       │ OPEN INTEREST    │
│ RATIO (PCR)   │       │ Strike with max   │       │ Analysis         │
│ OI-based      │       │ total value of    │       │ OI Build-up      │
│ Volume-based  │       │ OTM options       │       │ OI Decline       │
└───────┬───────┘       └───────────────────┘       └────────┬──────────┘
        │                                                    │
        ▼                                                    ▼
┌───────────────────┐                               ┌───────────────────┐
│ SENTIMENT INDICATOR│                               │ POSITION BUILDER │
│ PCR>1.3 = Bearish  │                               │ / Unwinding      │
│ PCR<0.7 = Bullish  │                               │ Analysis         │
└───────────────────┘                               └───────────────────┘

INDIAN MARKET SPECIFIC CONCEPTS:

┌────────────────────────────────────────────────────────────────────────────────┐
│  SETTLEMENT (→ knowledge_base/indian_market/SETTLEMENT.md)                      │
├────────────────────────────────────────────────────────────────────────────────┤
│  • T+1 Equity Settlement (India moved first globally)                           │
│  • F&O: Cash Settled (not physical delivery)                                    │
│  • Weekly Expiry: NIFTY (Thursday), BANKNIFTY (Thursday)                        │
│  • Monthly Expiry: Last Thursday of month                                       │
│  • Final Settlement: Thursday before last Thursday? No — last Thursday itself    │
│  • STT (Securities Transaction Tax) applied to options                           │
│  • NO early exercise on Index Options (European-style NSE indices)               │
└────────────────────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────────────────────┐
│  MARGIN (→ knowledge_base/indian_market/MARGIN.md)                              │
├────────────────────────────────────────────────────────────────────────────────┤
│  • SPAN Margin (Standard Portfolio Analysis of Risk)                            │
│  • Exposure Margin (additional for short options)                               │
│  • Premium Margin (collected from option buyers)                                │
│  • ELM (Extreme Loss Margin)                                                    │
│  • F&O Ban: net OI across all F&O stocks exceeds 95% of MWPL                    │
│  • No Position in banned stocks (can only reduce)                               │
└────────────────────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────────────────────┐
│  NIFTY & BANKNIFTY SPECIFICS                                                    │
├────────────────────────────────────────────────────────────────────────────────┤
│  NIFTY 50                                                                       │
│  ───────────                                                                    │
│  • Lot Size: 50 per lot (standarized)                                          │
│  • Tick Size: 0.05                                                             │
│  • Strike Intervals: 50 (near ATM), 100 (further)                              │
│  • Weekly & Monthly expiries                                                   │
│  • European-style exercise                                                     │
│  • Cash settled                                                                │
│  • Underlying: NIFTY 50 Index (free-float market cap)                          │
│                                                                                │
│  BANKNIFTY                                                                      │
│  ───────────                                                                    │
│  • Lot Size: 15 per lot                                                        │
│  • Tick Size: 0.05                                                             │
│  • Strike Intervals: 100 (near ATM), 200 (further)                             │
│  • Weekly & Monthly expiries                                                   │
│  • European-style exercise                                                     │
│  • Cash settled                                                                │
│  • Underlying: NIFTY Bank Index (most liquid banking stocks)                   │
└────────────────────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────────────────────┐
│  INDIA VIX (→ knowledge_base/indian_market/INDIA_VIX.md)                        │
├────────────────────────────────────────────────────────────────────────────────┤
│  • Calculated from NIFTY Option chain (near & next month, OTM strikes)         │
│  • Similar methodology to CBOE VIX                                             │
│  • Represents 30-day forward implied volatility                                │
│  • Typically higher than US VIX (emerging market premium)                      │
│  • Used for: IV richness/cheapness assessment, vol regime detection             │
│  • No futures/options on India VIX (unlike US)                                  │
└────────────────────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────────────────────┐
│  REGULATORY FRAMEWORK (→ knowledge_base/indian_market/NSE.md, SEBI)             │
├────────────────────────────────────────────────────────────────────────────────┤
│  • SEBI: Securities and Exchange Board of India (regulator)                     │
│  • NSE: National Stock Exchange (primary derivatives exchange)                  │
│  • BSE: Bombay Stock Exchange (secondary, limited F&O)                          │
│  • NSE Clearing: Clearing Corporation (CCP)                                     │
│  • Key Rules:                                                                  │
│    - F&O Ban at 95% MWPL                                                       │
│    - No physical settlement for indices                                        │
│    - STT on options (0.1% on premium for OTM, 0.125% on intrinsic for ITM)    │
│    - Peak Margin compliance (2021+)                                           │
│    - Financial Disincentive for In-The-Money expiry positions                  │
└────────────────────────────────────────────────────────────────────────────────┘

MAPPING: INDIAN CONCEPTS → GLOBAL CONCEPTS

| Indian Concept | → Global Equivalent | Difference |
|---------------|-------------------|------------|
| NIFTY 50 F&O | S&P 500 Options (SPX) | European-style, cash settled, weekly |
| BANKNIFTY F&O | Financial Select Sector SPDR Options | Sector index, narrower base |
| India VIX | VIX (CBOE) | Higher baseline, no derivatives |
| Weekly Expiry (Thu) | Weekly Expiry (Fri for SPX) | Different day |
| Cash Settlement | Cash or Physical | India indices: cash only |
| F&O Ban | Position Limit | Harder limit (95% MWPL) |
| STT | SEC Fee | Higher rate |
| SEBI Regulations | SEC/CFTC | More prescriptive, frequent circulars |
| SPAN + Exposure | SPAN + Initial | Additional exposure margin |
| Lot Size Lot Size | Contract Multiplier | Fixed by exchange, changes periodically |
```

---

# 17. CROSS-REFERENCE INDEX

## 17.1 Concept → Master Document Mapping

| Domain | Concept | Primary Master Doc | Secondary Sources | Indian Market Reference |
|--------|---------|-------------------|------------------|------------------------|
| Market Structure | Underlying Asset | MASTER_GLOSSARY.md GLS-001 | NAT Ch.1, MAC Ch.1 | CONTRACT_SPECIFICATIONS.md |
| Market Structure | Spot Price | MASTER_GLOSSARY.md GLS-002 | NAT Ch.1 | NSE.md |
| Market Structure | Strike Price | MASTER_GLOSSARY.md GLS-005 | NAT Ch.1 | OPTION_CHAIN.md |
| Market Structure | Expiry | MASTER_GLOSSARY.md GLS-011 | NAT Ch.1 | SETTLEMENT.md |
| Options | Option Premium | MASTER_GLOSSARY.md GLS-054 | NAT Ch.1, MAC Ch.1 | OPTION_CHAIN.md |
| Options | Intrinsic Value | MASTER_GLOSSARY.md GLS-057 | NAT Ch.1 | — |
| Options | Time Value | MASTER_GLOSSARY.md GLS-058 | NAT Ch.6 | — |
| Options | Put-Call Parity | MASTER_GLOSSARY.md GLS-052 | NAT Ch.3, SOTP Ch.4 | — |
| Greeks | Delta | MASTER_GREEKS.md | NAT GREEKS_REFERENCE | OPTION_GREEKS.md |
| Greeks | Gamma | MASTER_GREEKS.md | NAT GREEKS_REFERENCE | OPTION_GREEKS.md |
| Greeks | Vega | MASTER_GREEKS.md | NAT GREEKS_REFERENCE | OPTION_GREEKS.md |
| Greeks | Theta | MASTER_GREEKS.md | NAT GREEKS_REFERENCE | OPTION_GREEKS.md |
| Greeks | Rho | MASTER_GREEKS.md | NAT GREEKS_REFERENCE | OPTION_GREEKS.md |
| Volatility | Implied Volatility | MASTER_VOLATILITY.md | NAT VOLATILITY_GUIDE, SVT Ch.5 | IMPLIED_VOLATILITY.md, INDIA_VIX.md |
| Volatility | Historical Volatility | MASTER_VOLATILITY.md | SVT Ch.2, NAT Ch.4 | — |
| Volatility | Volatility Surface | MASTER_VOLATILITY.md | SVT Ch.5, NAT Ch.14 | — |
| Volatility | Variance Premium | MASTER_VOLATILITY.md | SPO Ch.4, SVT Ch.11 | — |
| Risk | Position Sizing | MASTER_RISK.md | SPO Ch.9, SVT Ch.8 | RISK_MANAGEMENT.md |
| Risk | Kelly Criterion | MASTER_RISK.md, MASTER_FORMULAS.md | SVT Ch.8, SPO Ch.9 | — |
| Risk | Maximum Drawdown | MASTER_RISK.md | SPO Ch.9 | — |
| Risk | Assignment Risk | MASTER_RISK.md | NAT Ch.12, SOTP Ch.12 | SETTLEMENT.md |
| Risk | Margin Risk | MASTER_RISK.md | SPO Ch.9 | MARGIN.md |
| Technical Analysis | Trend Analysis | MASTER_GLOSSARY.md GLS-561+ | MUR Ch.1-3 | — |
| Technical Analysis | RSI | MASTER_GLOSSARY.md GLS-580+ | MUR Ch.10 | — |
| Technical Analysis | Moving Averages | MASTER_GLOSSARY.md GLS-565+ | MUR Ch.6 | — |
| Psychology | Probability Mindset | MASTER_GLOSSARY.md GLS-721+ | MD Ch.6-7 | — |
| Psychology | Five Fundamental Truths | MASTER_GLOSSARY.md GLS-725+ | MD Ch.6-7 | — |
| Psychology | Discipline | MASTER_GLOSSARY.md GLS-730+ | MD Ch.4,11 | — |
| Execution | Delta Hedging | MASTER_GREEKS.md, MASTER_FORMULAS.md | NAT Ch.13, SVT Ch.6 | — |
| Execution | Gamma Scalping | MASTER_GREEKS.md, MASTER_FORMULAS.md | SVT Ch.6-7, NAT Ch.17 | — |
| Portfolio | Sharpe Ratio | MASTER_FORMULAS.md | SVT Ch.9 | — |
| Portfolio | Greeks Aggregation | MASTER_RISK.md, MASTER_GREEKS.md | NAT Ch.17 | — |
| Strategy | Bull Call Spread | MASTER_STRATEGIES.md | NAT Ch.10, MAC Ch.7 | — |
| Strategy | Iron Condor | MASTER_STRATEGIES.md | NAT Ch.8, MAC Ch.11 | — |
| Strategy | Short Straddle | MASTER_STRATEGIES.md | NAT Ch.8, MAC Ch.20 | — |
| Formula | BSM | MASTER_FORMULAS.md | NAT Ch.3, SOTP Ch.4 | — |
| Formula | Kelly Criterion | MASTER_FORMULAS.md | SVT Ch.8, SPO Ch.9 | — |
| Formula | Greeks | MASTER_FORMULAS.md | NAT GREEKS_REFERENCE | — |

## 17.2 Strategy → Related Greeks & Volatility

| Strategy | Primary Greek(s) | Secondary Greek(s) | Volatility Relation | Risk Type |
|----------|-----------------|-------------------|-------------------|-----------|
| Long Call | +Δ, +Γ, +ν | −Θ | IV↑ benefits, time hurts | Directional, Theta |
| Long Put | −Δ, +Γ, +ν | −Θ | IV↑ benefits, skew affects | Directional, Theta |
| Short Call | −Δ, −Γ, −ν | +Θ | IV↓ benefits, IV spike hurts | Directional, Vega, Gamma |
| Short Put | +Δ, −Γ, −ν | +Θ | IV↓ benefits, IV spike hurts | Directional, Vega, Gamma |
| Bull Call Spread | +Δ, +Γ | −Θ, +ν (reduced) | IV↓ neutral to slightly negative | Directional (capped) |
| Bear Put Spread | −Δ, +Γ | −Θ, +ν (reduced) | IV↓ neutral to slightly negative | Directional (capped) |
| Covered Call | +Δ (reduced), −ν | +Θ | IV↓ benefits, upside capped | Opportunity, Assignment |
| Protective Put | +Δ (reduced), +ν | −Θ | IV↑ benefits, cost increases | Hedge Cost |
| Collar | +Δ (minimal) | +Θ (mixed), ±ν | Skew sensitive | Capped risk/reward |
| Long Straddle | ±Δ (neutral), +Γ, +ν | −Θ (high) | Requires vol expansion | Theta, Break-even width |
| Short Straddle | ±Δ (neutral), −Γ, −ν | +Θ (high) | Requires vol contraction | Gamma, Tail, Margin |
| Long Strangle | ±Δ (neutral), +Γ (low), +ν | −Θ (moderate) | Requires large move | Theta, Break-even width |
| Short Strangle | ±Δ (neutral), −Γ (low), −ν | +Θ (moderate) | Requires range bound | Gamma, Tail, Margin |
| Iron Condor | ±Δ (neutral), −Γ (limited), −ν | +Θ (limited) | Requires range bound | Defined loss, Wing width |
| Butterfly | ±Δ (neutral), ±Γ (mixed) | +Θ (low), ν (low) | Vol contraction at body | Small profit zone |
| Calendar Spread | ±Δ (mixed), ±ν (mixed) | +Θ (depends) | Term structure trade | Term structure shift |
| Risk Reversal | ±Δ (directional), +ν (call)/−ν (put) | — | Skew trade | Directional, Skew |
| Long Vol (Hedged) | 0Δ, +Γ, +ν | −Θ | Realized > IV needed | Hedge cost, Path |
| Short Vol (Hedged) | 0Δ, −Γ, −ν | +Θ | IV > Realized needed | Tail, Gap, Margin |

## 17.3 Greek → Strategy Mapping

| Greek | Strategies with Positive Exposure | Strategies with Negative Exposure | Neutral/Managed |
|-------|----------------------------------|----------------------------------|-----------------|
| Delta (Long) | Long Call, Bull Spread, Short Put | Long Put, Bear Spread, Short Call | Straddle, Strangle (hedged) |
| Gamma (Long) | Long Call, Long Put, Long Straddle, Long Strangle | Short Call, Short Put, Short Straddle, Short Strangle, Iron Condor | Calendar Spread (mixed) |
| Vega (Long) | Long Call, Long Put, Long Straddle, Long Strangle | Short Call, Short Put, Short Straddle, Short Strangle, Iron Condor, Covered Call | Calendar Spread (mixed) |
| Theta (Long/Positive) | Short Call, Short Put, Short Straddle, Short Strangle, Iron Condor, Covered Call | Long Call, Long Put, Long Straddle, Long Strangle | Calendar Spread (depends) |
| Rho (Long) | Long Call | Long Put | Short positions (negative) |

---

# 18. AI RETRIEVAL TAGS MASTER INDEX

```
#optionstrading      #options             #derivatives        #futuresandoptions
#nifty               #banknifty           #nse                #indianmarket
#sebi                #settlement          #margin             #spanmargin
#optionchain         #openinterest        #oi                  #pcr
#putcallratio        #maxpain             #ivol               #impliedvolatility
#historicalvolatility #realizedvolatility #volatilitysurface   #volatilityskew
#skew                #termstructure       #varianceswap       #variancepremium
#vix                 #indiaVIX            #garch              #ewma
#volatilityclustering #fattails            #meanreversion      #leverageeffect
#delta               #gamma               #vega               #theta
#rho                 #vanna               #charm              #speed
#greeks              #greeksinteraction    #deltagamma         #theta-vega
#gamma-vega          #hedging             #deltahedging       #gammascalping
#dynamichedging      #hedgeratio          #hedgingerror       #pakistandelta
#bsm                 #blackscholes        #binomialtree       #montecarlo
#pricingmodel        #putcallparity       #syntheticpositions #conversion
#reversal            #boxspread           #arbitrage          #narbitrage
#longcall            #longput             #shortcall          #shortput
#coveredcall         #protectiveput       #collar             #bullcallspread
#bullputspread       #bearcallspread      #bearputspread      #straddle
#strangle            #ironcondor          #butterfly          #calendarspread
#diagonalspread      #riskreversal        #backspread         #ratiospread
#volatilitytrading   #longvol             #shortvol           #volarb
#skewtrade           #tradingstrategies   #optionstrategies
#technicalanalysis   #trendanalysis       #supportresistance  #chartpatterns
#headandshoulders    #doubletop           #doublebottom       #movingaverages
#rsi                 #macd                #bollingerbands     #atr
#candlesticks        #elliottwave         #fibonacci          #dowtheory
#intermarketanalysis #volumeanalysis      #breadthindicators
#riskmanagement      #positionsizing      #kellycriterion     #maxdrawdown
#riskofruin          #stopLoss            #tailrisk           #gaprisk
#liquidityrisk       #assignmentrisk      #pinrisk            #metarisk
#var                 #cvar                #scenarioanalysis   #stresstesting
#tradingpsychology   #probabilitymindset  #fivetruths         #riskacceptance
#discipline          #discipline          #processvoutcome    #consistency
#fear                #greed               #overconfidence     #cognitivebiases
#lossaversion        #fomo                #dispositioneffect  #confirmationbias
#journaling          #tradereview         #tradelifecycle
#execution           #orderflow           #marketmicrostructure #liquidity
#slippage            #implementationShortfall #tcafees        #commission
#portfolio           #assetallocation     #riskbudgeting      #sharperatio
#sortinoratio        #calmarratio         #cagr                #expectancy
#volatilitytargeting #greeksaggregation   #portfoliodelta     #portfoliogamma
#portfoliovol        #decisionmaking      #tradeselection     #entry
#exit                #adjustment          #roll               #scalping
#weeklyexpiry        #monthlyexpiry       #expirationfriday   #automaticExercise
```

---

# 19. SEARCH ALIASES MASTER TABLE

| Official Name | Abbreviation | Synonyms | Common Name | Alternative Spellings | Examples |
|--------------|-------------|----------|-------------|----------------------|----------|
| Implied Volatility | IV | Expected Volatility, Forward Vol, Market Vol | Option IV | implied-vol, implied_vol | NIFTY IV=15.2% |
| Historical Volatility | HV | Realized Volatility, Past Volatility, Statistical Volatility | Realized Vol | hist-vol, RV | NIFTY 20d HV=12.8% |
| Delta | Δ | Hedge Ratio, Directional Sensitivity, Spot Delta | Option Delta | — | ATM Call Δ=0.50 |
| Gamma | Γ | Convexity, Curvature, Delta Acceleration | Option Gamma | — | ATM Γ=0.05 |
| Vega | ν | Volatility Sensitivity, IV Exposure | Option Vega | kappa | ATM ν=0.15 |
| Theta | Θ | Time Decay, Time Erosion, Daily Decay | Option Theta | time decay | ATM Θ=-0.02 |
| Rho | ρ | Interest Rate Sensitivity | Option Rho | — | LEAPS ρ=0.05 |
| Black-Scholes-Merton | BSM | Black-Scholes, Option Pricing Model | BSM Model | Black_Scholes | — |
| Position Sizing | — | Trade Sizing, Capital Allocation, Bet Size | Position Size | position_sizing | Kelly, Fixed Fractional |
| Kelly Criterion | — | Kelly Formula, Optimal f | Kelly Bet | kelly_criterion | f*=(bp-q)/b |
| Maximum Drawdown | MDD | Peak-to-Trough Decline, Drawdown | Max DD | max_drawdown | MDD = -15% |
| Put-Call Parity | PCP | Option Parity, Synthetic Parity | Parity | put_call_parity | C+Ke⁻ʳᵀ=P+S |
| Volatility Surface | — | IV Surface, Option Surface, Skew Surface | Surface | vol_surface | 3D: K×T×IV |
| Volatility Skew | — | Skew, Smile Asymmetry, Slope | Skew | vol_skew | Put IV > Call IV |
| Volatility Smile | — | U-Shaped IV, Symmetric Skew | Smile | vol_smile | FX: smile shape |
| Open Interest | OI | Open Contracts, Outstanding Contracts | OI | open_interest | NIFTY 14Jan OI=50M |
| Put-Call Ratio | PCR | Put/Call Ratio, Option Sentiment | PCR | put_call_ratio | PCR=1.2 (bearish) |
| Max Pain | — | Maximum Pain, Option Pain, Pin Point | Max Pain Level | max_pain | MP = 18200 |
| NIFTY 50 | NIFTY | Nifty, CNX Nifty, S&P CNX Nifty | Nifty Index | nifty50 | NIFTY=18250 |
| BANKNIFTY | BN | Bank Nifty, Nifty Bank | Bank Nifty Index | banknifty | BN=43250 |
| India VIX | IVIX | Indian VIX, Nifty VIX | India Volatility Index | india_vix | India VIX=14.5 |
| Technical Analysis | TA | Chart Analysis, Price Action | Technical Trading | tech_analysis | — |
| Support and Resistance | S&R | Support, Resistance, S/R Levels | S&R | support_resistance | S=18000, R=18500 |
| RSI | RSI | Relative Strength Index, Momentum Oscillator | RSI Indicator | relative_strength | RSI=65 |
| Moving Average Convergence Divergence | MACD | MACD Indicator, Moving Average Oscillator | MACD | macd_indicator | MACD line, Signal |
| Bollinger Bands | BB | Bollinger, Volatility Bands | BBands | bollinger | BB(20,2) |
| Average True Range | ATR | Volatility Range, Average Range | ATR Indicator | avg_true_range | ATR(14)=150 |
| Gamma Scalping | — | Gamma Trading, Rehedge Profit, Convexity Harvesting | Scalping Gamma | gamma_scalping | — |
| Variance Premium | VP | Volatility Risk Premium, VRP | Vol Premium | variance_premium | IV>RV average |
| Delta Hedging | — | Dynamic Hedging, Continuous Hedging, Neutral Hedge | Delta Hedge | delta_hedging | — |
| Tail Risk | — | Black Swan Risk, Fat Tail Risk, Crash Risk | Tail Event | tail_risk | OTM put hedge |
| Probability Mindset | — | Probabilistic Thinking, Statistical Mindset | Trading Probabilities | probability_mindset | Think in samples |
| Five Fundamental Truths | — | Douglas Truths, Market Truths | Five Truths | five_truths | Anything can happen |
| Market Making | — | Liquidity Provision, Quote-Driven Trading | Market Maker | mkt_making | Bid-Ask spread capture |
| Expiration | — | Expiry, Last Trading Day, Final Settlement | Expiry | expiration | Weekly/ Monthly |
| Futures and Options | F&O | Derivatives, Equity Derivatives, Stock Futures & Options | F&O Segment | f_and_o | NSE F&O |
| NSE Clearing | — | Clearing Corporation, CCP, NSC | Clearing | nse_clearing | Guarantor |
| Securities and Exchange Board of India | SEBI | Indian Regulator, Market Regulator | SEBI | sebi_regulator | SEBI circular |
| Cost of Carry | — | Carry, Carry Cost, Financing Cost | Carry | cost_of_carry | F=Se^(rT) |
| Dividend | Div | Dividend Yield, Expected Dividend | Dividends | dividend | Forward adjustment |
| Early Exercise | — | Exercise Before Expiry, American Exercise | Early Assignment | early_exercise | American options |
| Assignment | — | Exercise Notice, Stock Delivery, Obligation | Option Assignment | assignment | Short assigned |
| Pin Risk | — | Expiration Pin, ATM Pin, Settlement Pin | Pin | pin_risk | ATM at expiry |

---

# 20. AI AGENT ACCESS MATRIX

## 20.1 Agent Definitions

| Agent | Role | Primary Domain |
|-------|------|---------------|
| **Research Agent** | Gathers and synthesizes information from knowledge base | All domains |
| **Trading Agent** | Executes trades based on predefined rules | Execution, Market Structure |
| **Strategy Agent** | Selects and constructs trading strategies | Strategy Catalog, Decision Making |
| **Risk Agent** | Monitors and enforces risk limits | Risk, Portfolio, Greeks |
| **Learning Agent** | Educates users, explains concepts | All domains (educational) |
| **QA Agent** | Tests knowledge base consistency, validates relationships | Cross-Reference, Schema |
| **Decision Agent** | Provides trade recommendations, scenario analysis | Decision Making, Strategy Selection |
| **Execution Agent** | Manages order placement, hedging, adjustments | Execution, Hedging |

## 20.2 Concept → Agent Readability Matrix

| Domain / Concept | Research | Trading | Strategy | Risk | Learning | QA | Decision | Execution |
|-----------------|----------|---------|----------|------|----------|----|----------|-----------|
| **Market Structure** | R | R | R | R | R | R | R | R |
| Underlying Asset | R | R | R | R | R | R | R | R |
| Contract Specs | R | R | R | — | R | R | R | R |
| Settlement | R | R | — | R | R | R | R | R |
| Margin | R | R | R | R | R | R | R | R |
| Order Types | R | R | — | — | R | R | R | R |
| **Options** | R | R | R | R | R | R | R | R |
| Option Contracts | R | R | R | — | R | R | R | R |
| Premium Components | R | — | R | R | R | R | R | — |
| Payoffs | R | R | R | R | R | R | R | — |
| Pricing Models | R | — | R | R | R | R | R | — |
| Greeks | R | R | R | R | R | R | R | R |
| Put-Call Parity | R | R | R | R | R | R | R | — |
| **Risk** | R | R | R | R | R | R | R | R |
| Greeks-Based Risk | R | R | R | R | R | R | R | R |
| Position Sizing | R | R | R | R | R | R | R | R |
| Kelly Criterion | R | R | R | R | R | R | R | R |
| Capital Preservation | R | R | R | R | R | R | R | R |
| Market Risks | R | R | R | R | R | R | R | R |
| Meta Risks | R | R | R | R | R | R | R | R |
| **Volatility** | R | R | R | R | R | R | R | R |
| HV Measurement | R | — | R | R | R | R | R | — |
| IV Concepts | R | R | R | R | R | R | R | R |
| Vol Surface | R | R | R | R | R | R | R | R |
| Vol Forecasting | R | — | R | R | R | R | R | — |
| Variance Premium | R | R | R | R | R | R | R | R |
| Vol Regimes | R | R | R | R | R | R | R | R |
| **Technical Analysis** | R | R | R | — | R | R | R | — |
| Trend Analysis | R | R | R | — | R | R | R | — |
| Chart Patterns | R | R | R | — | R | R | R | — |
| Indicators | R | R | R | — | R | R | R | — |
| **Psychology** | R | — | — | R | R | — | R | — |
| Probability Mindset | R | — | — | R | R | — | R | — |
| Discipline | R | — | — | R | R | — | R | — |
| Biases | R | — | — | R | R | — | R | — |
| **Execution** | R | R | R | R | R | R | R | R |
| Order Placement | R | R | — | — | R | — | R | R |
| TCA | R | R | — | R | R | R | R | R |
| Expiration Mgmt | R | R | R | R | R | R | R | R |
| Hedging | R | R | R | R | R | R | R | R |
| Gamma Scalping | R | R | R | R | R | R | R | R |
| **Portfolio** | R | R | R | R | R | R | R | R |
| Construction | R | R | R | R | R | R | R | R |
| Metrics | R | R | R | R | R | R | R | R |
| Performance | R | — | — | R | R | R | R | — |
| Rebalancing | R | R | R | R | R | R | R | R |
| **Decision Making** | R | R | R | R | R | R | R | R |
| Trade Selection | R | R | R | R | R | R | R | R |
| Position Mgmt | R | R | R | R | R | R | R | R |
| Adjustments | R | R | R | R | R | R | R | R |
| **Strategy Catalog** | R | R | R | R | R | R | R | R |
| All Strategies | R | R | R | R | R | R | R | R |
| **Indian Market** | R | R | R | R | R | R | R | R |
| NIFTY/BANKNIFTY | R | R | R | R | R | R | R | R |
| India VIX | R | R | R | R | R | R | R | R |
| SEBI Rules | R | R | R | R | R | R | R | R |
| F&O Ban | R | R | R | R | R | R | R | R |

Legend: R = Accessible for reading/reference; — = Not relevant to agent's function

## 20.3 Agent Query Routing

| Agent Query | First Document | Second Document | Third Document |
|------------|---------------|----------------|----------------|
| Research: "What is the relationship between concept X and Y?" | KNOWLEDGE_GRAPH.md | MASTER_GLOSSARY.md | MASTER_FORMULAS.md |
| Trading: "Should I enter this trade?" | MASTER_TRADING_CHECKLISTS.md | PROFESSIONAL_RULES.md | Decision_Engine.md |
| Strategy: "What strategy fits this market condition?" | KNOWLEDGE_GRAPH.md §3.10 | MASTER_STRATEGIES.md | MASTER_MARKET_MECHANICS.md |
| Risk: "What are my current risk exposures?" | MASTER_RISK.md | MASTER_GREEKS.md | MASTER_FORMULAS.md |
| Learning: "Explain delta hedging" | MASTER_GREEKS.md | MASTER_FORMULAS.md | PROFESSIONAL_RULES.md |
| QA: "Verify the relationship between gamma and vega" | KNOWLEDGE_GRAPH.md §8 | MASTER_GREEKS.md | MASTER_FORMULAS.md |
| Decision: "Should I adjust my position?" | Decision_Engine.md | MASTER_TRADING_CHECKLISTS.md | MASTER_RISK.md |
| Execution: "How do I hedge this position?" | MASTER_GREEKS.md | MASTER_FORMULAS.md | MASTER_MARKET_MECHANICS.md |

---

# ANNEX A: NODE ID INDEX

## Node ID → Name Mapping

| Node ID | Name | Level | Parent |
|---------|------|-------|--------|
| T0 | Trading | 0 | — |
| T1-MS | Market Structure | 1 | T0 |
| T1-OP | Options | 1 | T0 |
| T1-RS | Risk | 1 | T0 |
| T1-VL | Volatility | 1 | T0 |
| T1-TA | Technical Analysis | 1 | T0 |
| T1-PY | Psychology | 1 | T0 |
| T1-EX | Execution | 1 | T0 |
| T1-PF | Portfolio | 1 | T0 |
| T1-DM | Decision Making | 1 | T0 |
| T2-MS01 — T2-MS10 | Market Structure Branches | 2 | T1-MS |
| T2-OP01 — T2-OP10 | Options Branches | 2 | T1-OP |
| T2-RS01 — T2-RS10 | Risk Branches | 2 | T1-RS |
| T2-VL01 — T2-VL09 | Volatility Branches | 2 | T1-VL |
| T2-TA01 — T2-TA14 | Technical Analysis Branches | 2 | T1-TA |
| T2-PY01 — T2-PY14 | Psychology Branches | 2 | T1-PY |
| T2-EX01 — T2-EX09 | Execution Branches | 2 | T1-EX |
| T2-PF01 — T2-PF08 | Portfolio Branches | 2 | T1-PF |
| T2-DM01 — T2-DM06 | Decision Making Branches | 2 | T1-DM |
| T3-SC (T4-SC01 — T4-SC41) | Strategy Catalog | 3 | T1-OP |
| T3 — all | Leaf/Branch Nodes | 3 | T2-* |
| T4 — all | Leaf Nodes | 4 | T3-* |

---

# ANNEX B: BOOK CONTRIBUTION SUMMARY

| Book | Abbr | Contribution to Knowledge Graph | Primary Node IDs |
|------|------|--------------------------------|-----------------|
| Natenberg — Option Volatility & Pricing | NAT | Theoretical foundation: pricing, Greeks, volatility, spreads, hedging, position analysis, arbitrage, risk | T1-OP, T1-RS (partial), T1-VL (partial), T2-OP06, T2-OP07, T2-RS01, T2-EX06, T2-EX07 |
| Sinclair OTP — Option Trading | SOTP | Practitioner bridge: pricing models, implied volatility, market making, risk management | T2-OP06, T2-VL01, T2-VL02, T2-EX03 |
| Sinclair PO — Positional Option Trading | SPO | Advanced positions: EV, variance premium, trade sizing, meta risks, directional selection | T2-RS02, T2-RS06, T2-VL05, T2-DM01 |
| Sinclair VT — Volatility Trading | SVT | Volatility specialist: measurement, forecasting, hedging, P&L distribution, money management, trade life cycle | T1-VL (primary), T2-VL01-VL09, T2-EX05, T2-EX06 |
| Murphy — Technical Analysis | MUR | Entry point: trends, patterns, indicators, volume, intermarket, money management | T1-TA (primary), T2-TA01-TA14 |
| Mark Douglas — Trading in the Zone | MD | Psychology layer: probability mindset, discipline, belief systems, consistency | T1-PY (primary), T2-PY01-PY14 |
| Macmillan — Options as a Strategic Investment | MAC | Strategy encyclopedia: comprehensive catalog of option strategies | T3-SC (partial), MASTER_STRATEGIES.md |

---

# ANNEX C: CROSS-DOCUMENT NAVIGATION INDEX

| Navigation Path | Documents to Read in Order |
|----------------|---------------------------|
| Learn Options from Zero | MASTER_GLOSSARY.md → MASTER_GREEKS.md → MASTER_VOLATILITY.md → MASTER_STRATEGIES.md → MASTER_RISK.md |
| Master Volatility Trading | MASTER_VOLATILITY.md → MASTER_GREEKS.md → MASTER_FORMULAS.md → MASTER_STRATEGIES.md (Vol-focused) → MASTER_RISK.md |
| Build a Trading Strategy | MASTER_MARKET_MECHANICS.md → Decision_Engine.md → MASTER_STRATEGIES.md → MASTER_RISK.md → MASTER_TRADING_CHECKLISTS.md |
| Manage Risk Properly | MASTER_RISK.md → MASTER_GREEKS.md → MASTER_FORMULAS.md (Kelly) → PROFESSIONAL_RULES.md |
| Understand Indian Markets | NSE.md → CONTRACT_SPECIFICATIONS.md → SETTLEMENT.md → MARGIN.md → OPTION_CHAIN.md → INDIA_VIX.md |
| Integrate Psychology | MASTER_GLOSSARY.md (Psych section) → PROFESSIONAL_RULES.md → MASTER_TRADING_CHECKLISTS.md |
| Greek Interactions | MASTER_GREEKS.md → MASTER_FORMULAS.md → KNOWLEDGE_GRAPH.md §8 (Greeks Interaction Graph) |
| Advanced Position Management | MASTER_GREEKS.md → MASTER_RISK.md → MASTER_FORMULAS.md → Decision_Engine.md |

---

*End of MASTER_KNOWLEDGE_GRAPH.md — v2.0.0 — Institutional Release*  
*Built from: NAT, SOTP, SPO, SVT, MUR, MD, MAC primary sources + NSE/SEBI/CBOE secondary sources*  
*Graph Views: 13 | Total Nodes: 750+ | Cross-References: Full | AI Agent Support: Full*  
*RAG Optimization: Enabled — Full keyword, embedding, and relationship indexing*