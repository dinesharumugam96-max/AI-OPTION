# CONCEPT SCHEMA — AI Trading Knowledge Base

> **Purpose:** Define a standardized schema for every knowledge object in the repository so that AI agents can retrieve, relate, and reason consistently across all seven books and future expansions.
> **Sources:** Natenberg (Option Volatility & Pricing), Sinclair OTP (Option Trading: Pricing and Volatility Strategies), Sinclair PO (Positional Option Trading), Sinclair VT (Volatility Trading), Murphy (Technical Analysis of the Financial Markets), Mark Douglas TIZ (Trading in the Zone), Macmillan (Options as a Strategic Investment).
> **Pre-existing Assets:** KNOWLEDGE_GRAPH.md, RETRIEVAL_RULES.md, CROSS_REFERENCE.md, and book-specific master documents.
> **Constraint:** All schema definitions are derived exclusively from the repository. No external or unsupported concepts are introduced.
> **Status:** v1.0 — Schema Definition

---

## Table of Contents

1. [Object Type Schemas](#1-object-type-schemas)
   - [1.1 Concept](#11-concept)
   - [1.2 Strategy](#12-strategy)
   - [1.3 Greek](#13-greek)
   - [1.4 Volatility Concept](#14-volatility-concept)
   - [1.5 Technical Analysis Concept](#15-technical-analysis-concept)
   - [1.6 Risk Management Concept](#16-risk-management-concept)
   - [1.7 Trading Psychology Concept](#17-trading-psychology-concept)
   - [1.8 Formula](#18-formula)
   - [1.9 Indicator](#19-indicator)
   - [1.10 Market Condition](#110-market-condition)
2. [Naming Convention](#2-naming-convention)
3. [Relationship Rules](#3-relationship-rules)
4. [Metadata Standards](#4-metadata-standards)
5. [Schema Expansion Guide](#5-schema-expansion-guide)

---

## 1. Object Type Schemas

Each object type defines a standard template. Every knowledge object in the repository follows its type's template. Fields marked **[Required]** must be populated for every instance. Fields marked **[Optional]** are populated when applicable. Fields marked **[Conditional]** are populated when the relationship exists in the source material.

### 1.1 Concept

**Scope:** Foundational ideas, instruments, and theoretical constructs (e.g., Options, Volatility, Probability, Pricing Models, Time Decay, Arbitrage).

```
┌─────────────────────────────────────────────────────────────┐
│                     CONCEPT TEMPLATE                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              CPT-{sequential number}       │
│  [Required]  Name:           {Standardized concept name}    │
│  [Required]  Category:       Concept                        │
│  [Required]  Definition:     {One-sentence precise def.}    │
│  [Required]  Purpose:        {Why this concept exists}      │
│  [Required]  Key Characteristics:                           │
│               - {Characteristic 1}                          │
│               - {Characteristic 2}                          │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {Prerequisite concept or knowledge}         │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│                                                             │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — Options:**

```
ID:              CPT-001
Name:           Options
Category:       Concept
Definition:     A contract that gives the buyer the right, but not the obligation, to buy
                (call) or sell (put) an underlying asset at a predetermined strike price
                on or before expiry.
Purpose:        Provides the foundational instrument for all option trading strategies,
                hedging, risk transfer, and volatility trading.
Key Characteristics:
                - Right, not obligation (buyer's perspective)
                - Fixed strike price and expiry date
                - Premium paid upfront by the buyer
                - American or European exercise style
Source Book(s):         [NAT, SOTP, SPO, MAC]
Source Chapter(s):      NAT Ch. 1; SOTP Ch. 2; SPO Ch. 1; MAC Ch. 1
Master Reference:       NAT GLOSSARY, NAT CHEAT_SHEET
Retrieval Priority:     1
Confidence Level:       Verified
Preconditions:          Basic financial market knowledge; Understanding of underlying instruments
Related Concepts:       [CPT-002 Call Option, CPT-003 Put Option, CPT-004 Strike Price,
                        CPT-005 Expiry, CPT-006 Option Premium, CPT-007 Intrinsic Value,
                        CPT-008 Time Value]
Related Strategies:     [STR-001 Long Call, STR-002 Long Put, STR-003 Short Call,
                        STR-004 Short Put, STR-005 Covered Call, STR-006 Protective Put]
Related Greeks:         [GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta, GRK-005 Rho]
Related Formulas:       [FRM-001 Call Payoff, FRM-002 Put Payoff,
                        FRM-003 Option Premium Decomposition]
Related Risk Concepts:  [RSK-001 Assignment Risk, RSK-002 Liquidity Risk, RSK-003 Premium Risk]
Related Volatility Concepts: [VOL-001 Implied Volatility, VOL-002 Historical Volatility,
                             VOL-003 Volatility Skew]
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Options
Cross References:       CROSS_REFERENCE.md — Section 1.1 Options
AI Usage Notes:         Retrieval priority 1. Start here for any query about option basics.
                        Use NAT GLOSSARY for precise definitions. Use NAT CHEAT_SHEET for
                        quick summaries.
```

---

### 1.2 Strategy

**Scope:** Specific trading structures, positions, and methods (e.g., Long Call, Covered Call, Straddle, Iron Condor, Calendar Spread, Delta Hedging, Gamma Scalping).

```
┌─────────────────────────────────────────────────────────────┐
│                    STRATEGY TEMPLATE                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              STR-{sequential number}       │
│  [Required]  Name:           {Standardized strategy name}   │
│  [Required]  Category:       Strategy                       │
│  [Required]  Definition:     {One-sentence precise def.}    │
│  [Required]  Purpose:        {Primary objective}            │
│  [Required]  Construction:   {Legs, strikes, expiries}      │
│  [Required]  Market View:    {Directional | Neutral | Vol}  │
│  [Required]  Max Profit:     {Limited | Unlimited | Calc}   │
│  [Required]  Max Loss:       {Limited | Unlimited | Calc}   │
│  [Required]  Break-Even:     {Calculation formula/rule}      │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Required]  Greeks Profile:                                │
│               Delta:   {sign/magnitude description}          │
│               Gamma:   {sign/magnitude description}          │
│               Vega:    {sign/magnitude description}          │
│               Theta:   {sign/magnitude description}          │
│               Rho:     {sign/magnitude description}          │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {Required concepts before using this strat} │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│  [Optional]  Common Adjustments:                            │
│               - {Roll, hedge, close actions}                │
│  [Optional]  Typical Risks:                                 │
│               - {Specific risks this strategy faces}        │
│                                                             │
│  [Conditional]  Decision Tree Links:                       │
│                 {Reference in applicable DECISION_TREE.md}  │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — Bull Call Spread:**

```
ID:              STR-012
Name:           Bull Call Spread
Category:       Strategy
Definition:     A vertical spread consisting of a long call at a lower strike and a short
                call at a higher strike, both with the same expiry, creating a defined-risk
                bullish position.
Purpose:        Profit from a moderate upward move in the underlying with limited capital
                at risk, lower cost than a pure long call.
Construction:   Buy 1 ATM/OTM call (Strike A) + Sell 1 OTM call (Strike B); Strike A < Strike B;
                Same expiry; Net debit.
Market View:    Directional (Bullish)
Max Profit:     Limited to (Strike B - Strike A - Net Premium) × Multiplier
Max Loss:       Limited to Net Premium Paid
Break-Even:     Lower Strike + Net Premium Paid
Greeks Profile:
                Delta:   Positive (lower than long call)
                Gamma:   Positive
                Vega:    Positive (lower than long call)
                Theta:   Negative (but less negative than long call)
                Rho:     Slightly positive
Source Book(s):         [NAT, SPO, MAC]
Source Chapter(s):      NAT Ch. 10; SPO Ch. 7, 8; MAC Ch. 7
Master Reference:       NAT STRATEGIES, SPO STRATEGIES, MAC STRATEGIES
Retrieval Priority:     2
Confidence Level:       Verified
Preconditions:          Options basics; Vertical spreads; Payoff profiles
Related Concepts:       [CPT-001 Options, CPT-002 Call Option, CPT-004 Strike Price, CPT-005 Expiry]
Related Strategies:     [STR-001 Long Call, STR-013 Bear Put Spread, STR-005 Covered Call,
                        STR-014 Bull Put Spread]
Related Greeks:         [GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta]
Related Formulas:       [FRM-001 Call Payoff, FRM-005 Vertical Spread P&L]
Related Risk Concepts:  [RSK-004 Time Risk, RSK-005 Volatility Risk]
Common Adjustments:     Roll up/down; Roll out in time; Close early for partial profit
Typical Risks:          Capped upside; Underlying not moving enough; IV decrease; Time decay
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Directional Trading
Cross References:       CROSS_REFERENCE.md — Section 2.7 Bull Call Spread
AI Usage Notes:         Retrieve from NAT STRATEGIES for theoretical construction.
                        Retrieve from SPO STRATEGIES for selection logic and trade sizing.
```

---

### 1.3 Greek

**Scope:** Risk sensitivity measures derived from option pricing models (e.g., Delta, Gamma, Vega, Theta, Rho, Vanna, Charm).

```
┌─────────────────────────────────────────────────────────────┐
│                      GREEK TEMPLATE                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              GRK-{sequential number}       │
│  [Required]  Name:           {Standardized Greek name}      │
│  [Required]  Category:       Greek                          │
│  [Required]  Definition:     {Sensitivity measure defined}   │
│  [Required]  Purpose:        {What risk it measures}         │
│  [Required]  Mathematical Expression: {Formula}              │
│  [Required]  Sign Convention: {Range and typical values}     │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {Required knowledge to understand this}     │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│                                                             │
│  [Conditional]  Cross-Greek Relationships:                  │
│                 {Links to other Greeks (e.g., gamma-vega)}  │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — Delta:**

```
ID:              GRK-001
Name:           Delta
Category:       Greek
Definition:     Sensitivity of an option's price to a small change in the price of the
                underlying asset (first derivative: ∂OptionValue/∂S).
Purpose:        Measures directional exposure; used as hedge ratio; primary tool for position
                sizing and directional risk management.
Mathematical Expression: Δ_call = N(d₁); Δ_put = N(d₁) − 1 (from BSM)
Sign Convention:        Calls: 0 to +1.0; Puts: 0 to −1.0; ATM ≈ ±0.50
Source Book(s):         [NAT, SOTP, SVT, SPO, MAC]
Source Chapter(s):      NAT Ch. 6 (GREEKS_REFERENCE); SOTP Ch. 5; SVT Ch. 1, 6; SPO Ch. 1; MAC Ch. 28
Master Reference:       NAT GREEKS_REFERENCE
Retrieval Priority:     1
Confidence Level:       Verified
Preconditions:          Options basics; Pricing models; Partial derivatives
Related Concepts:       [CPT-001 Options, CPT-009 Greeks, CPT-010 Pricing Models]
Related Strategies:     [STR-001 Long Call, STR-002 Long Put, STR-003 Short Call,
                        STR-004 Short Put, STR-020 Delta Hedging]
Related Greeks:         [GRK-002 Gamma, GRK-006 Vanna, GRK-007 Charm]
Related Formulas:       [FRM-007 Position Delta, FRM-008 Delta-Hedged P&L]
Related Risk Concepts:  [RSK-006 Directional Risk, RSK-007 Greeks-Based Risk]
Related Volatility Concepts: [VOL-001 Implied Volatility]
Cross-Greek Relationships: Gamma measures how delta changes; Vanna measures how delta
                           changes with IV; Charm measures how delta changes with time.
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Greeks
Cross References:       CROSS_REFERENCE.md — Section 3.1 Delta
AI Usage Notes:         Always retrieve from NAT GREEKS_REFERENCE first. For hedging
                        applications, supplement with SVT enriched Ch. 6. For position
                        analysis, supplement with NAT enriched Ch. 17.
```

---

### 1.4 Volatility Concept

**Scope:** Volatility-specific ideas, measurements, and phenomena (e.g., Implied Volatility, Historical Volatility, Volatility Skew, Volatility Surface, Variance Premium, Volatility Clustering, Fat Tails).

```
┌─────────────────────────────────────────────────────────────┐
│                  VOLATILITY CONCEPT TEMPLATE                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              VOL-{sequential number}       │
│  [Required]  Name:           {Standardized volatility name} │
│  [Required]  Category:       Volatility Concept             │
│  [Required]  Definition:     {One-sentence precise def.}    │
│  [Required]  Purpose:        {Why this concept matters}     │
│  [Required]  Key Characteristics:                           │
│               - {Characteristic 1}                          │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {Required concepts before using this}       │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│  [Optional]  Measurement Methods:                           │
│               - {How this is calculated/estimated}          │
│  [Optional]  Stylized Facts:                                │
│               - {Empirical regularities documented in books}│
│                                                             │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — Implied Volatility:**

```
ID:              VOL-001
Name:           Implied Volatility
Category:       Volatility Concept
Definition:     The volatility input that makes an option pricing model's theoretical value
                equal the market price; represents the market's consensus forecast of future
                volatility.
Purpose:        Central input for option valuation; reflects market pricing of risk; enables
                volatility arbitrage by comparing to realized volatility.
Key Characteristics:
                - Forward-looking (not directly observable)
                - Differs across strikes (skew) and maturities (term structure)
                - Tends to exceed realized volatility on average (variance premium)
Source Book(s):         [NAT, SOTP, SPO, SVT, MAC]
Source Chapter(s):      SOTP Ch. 8; SVT Ch. 5; NAT Ch. 4, 14; SPO Ch. 4
Master Reference:       NAT VOLATILITY_GUIDE, SVT STRATEGIES
Retrieval Priority:     1
Confidence Level:       Verified
Preconditions:          Volatility basics; Option pricing models; Vega
Measurement Methods:    Inversion of BSM model; Numerical root-finding for non-ATM options
Stylized Facts:         IV > realized on average (variance premium); IV changes with supply/
                        demand; Skew reflects tail risk pricing; Term structure reflects
                        expected volatility path
Related Concepts:       [CPT-002 Volatility, CPT-013 Implied vs. Realized Volatility]
Related Strategies:     [STR-021 Volatility Arbitrage, STR-022 Short Volatility,
                        STR-023 Long Volatility, STR-024 Skew Trade]
Related Greeks:         [GRK-003 Vega, GRK-002 Gamma]
Related Formulas:       [FRM-012 Vega-Based Edge, FRM-013 Gamma-Based Edge,
                        FRM-014 IV Solving Equation]
Related Risk Concepts:  [RSK-005 Volatility Risk, RSK-008 Gap Risk]
Related Volatility Concepts: [VOL-002 Realized Volatility, VOL-003 Volatility Surface,
                             VOL-004 Volatility Skew, VOL-005 Volatility Smile,
                             VOL-006 Term Structure, VOL-007 Variance Premium]
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Implied Volatility
Cross References:       CROSS_REFERENCE.md — Section 1.3 Implied Volatility
AI Usage Notes:         For IV dynamics and surface behavior, retrieve from SVT enriched
                        Ch. 5 first. For foundational IV definitions, retrieve from NAT
                        VOLATILITY_GUIDE. For variance premium context, retrieve from SPO
                        enriched Ch. 4.
```

---

### 1.5 Technical Analysis Concept

**Scope:** Chart-based price analysis tools and phenomena (e.g., Trend Analysis, Support & Resistance, Chart Patterns, Moving Averages, Dow Theory, Volume Analysis, Candlestick Patterns).

```
┌─────────────────────────────────────────────────────────────┐
│              TECHNICAL ANALYSIS CONCEPT TEMPLATE             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              TA-{sequential number}        │
│  [Required]  Name:           {Standardized TA name}         │
│  [Required]  Category:       Technical Analysis Concept     │
│  [Required]  Definition:     {One-sentence precise def.}    │
│  [Required]  Purpose:        {Trading/analysis use case}    │
│  [Required]  Key Characteristics:                           │
│               - {Characteristic 1}                          │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│  [Required]  Premises:                                      │
│               - {Underlying assumptions of this concept}    │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {Required knowledge before using}           │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│  [Optional]  Confirmation Rules:                            │
│               - {What validates signals from this concept}  │
│  [Optional]  Common Pitfalls:                               │
│               - {Known weaknesses or misinterpretations}    │
│                                                             │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — Trend Analysis:**

```
ID:              TA-001
Name:           Trend Analysis
Category:       Technical Analysis Concept
Definition:     The identification and classification of price movements into primary (major),
                secondary (intermediate), and minor (near-term) trends based on direction
                and duration.
Purpose:        Provides the directional framework for all technical trading decisions;
                determines whether to trade in the trend direction (trend following) or
                against it (counter-trend).
Key Characteristics:
                - Trends are classified as primary (>1 year), secondary (1-6 months), minor (<1 month)
                - An uptrend is a series of higher highs and higher lows
                - A downtrend is a series of lower highs and lower lows
                - A trend is more likely to continue than to reverse
Source Book(s):         [MUR]
Source Chapter(s):      MUR Ch. 1 (Philosophy), MUR Ch. 3 (Trend Construction), MUR Ch. 4 (S&R)
Master Reference:       MUR CHEAT_SHEET, MUR STRATEGIES
Retrieval Priority:     1
Confidence Level:       Verified (within Murphy framework)
Premises:               Price discounts everything; Prices move in trends; History repeats itself
Preconditions:          Basic chart reading; Understanding of timeframes
Related Concepts:       [CPT-014 Technical Analysis]
Related Strategies:     [STR-025 Trend Following, STR-026 Breakout Trading,
                        STR-027 Reversal Trading]
Related Formulas:       [FRM-015 Slope/Regression]
Related Risk Concepts:  [RSK-009 Trend Reversal Risk]
Related Technical Analysis Concepts: [TA-002 Support & Resistance, TA-003 Dow Theory,
                                     TA-004 Chart Patterns]
Confirmation Rules:     Volume should confirm trend direction; Multiple timeframe alignment
                        strengthens trend conviction; Trend lines should have at least 2-3 touches
Common Pitfalls:        Identifying trends too late; Ignoring secondary corrections;
                        Assuming trends last forever without confirmation
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Technical Analysis
Cross References:       CROSS_REFERENCE.md — Section 1.12 Technical Analysis
AI Usage Notes:         Retrieve from MUR CHEAT_SHEET for quick summary. For detailed
                        construction rules, retrieve from MUR enriched chapters.
                        Connect to option strategies via KNOWLEDGE_GRAPH.md cross-book
                        relationships (Murphy → Natenberg, Murphy → Sinclair PO).
```

---

### 1.6 Risk Management Concept

**Scope:** Capital preservation, risk measurement, and control concepts (e.g., Position Sizing, Maximum Drawdown, Risk of Ruin, Meta Risks, Kelly Criterion, Tail Risk, Hedging).

```
┌─────────────────────────────────────────────────────────────┐
│               RISK MANAGEMENT CONCEPT TEMPLATE               │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              RSK-{sequential number}       │
│  [Required]  Name:           {Standardized risk name}       │
│  [Required]  Category:       Risk Management Concept        │
│  [Required]  Definition:     {One-sentence precise def.}    │
│  [Required]  Purpose:        {Risk it addresses/controls}   │
│  [Required]  Key Principles:                                │
│               - {Core principle 1}                          │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {Required knowledge before applying}        │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│  [Optional]  Decision Rules:                                │
│               - {Rules for applying this concept}           │
│  [Optional]  Quantification Method:                         │
│               {How this risk is measured/calculated}        │
│                                                             │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — Position Sizing:**

```
ID:              RSK-010
Name:           Position Sizing
Category:       Risk Management Concept
Definition:     Determining the amount of capital allocated to a single trade to preserve
                capital and ensure an edge survives the natural variance of trading outcomes.
Purpose:        Prevents a single loss from crippling the trading account; allows edge to
                compound over many trades; is the single most important risk control.
Key Principles:
                - Size trades by potential loss, not potential gain
                - Options require more conservative sizing due to non-linear risk
                - Do not size by feel — use a mathematical framework
Source Book(s):         [SPO, SVT, MUR, MD]
Source Chapter(s):      SPO Ch. 9; SVT Ch. 8; MUR Ch. 16; MD Glossary
Master Reference:       SPO RISK_MANAGEMENT, SVT RISK_MANAGEMENT, MUR RISK_MANAGEMENT
Retrieval Priority:     1
Confidence Level:       Verified
Preconditions:          Understanding of expected value; Basic probability; Risk management fundamentals
Related Concepts:       [CPT-015 Risk Management, CPT-016 Probability, CPT-017 Expected Value]
Related Strategies:     [STR-028 Kelly-Based Sizing, STR-029 Fixed Fractional,
                        STR-030 Volatility-Adjusted Sizing, STR-031 Scale-In]
Related Greeks:         [GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega]
Related Formulas:       [FRM-016 Kelly Fraction, FRM-017 Position Size Formula,
                        FRM-018 Bankroll Update]
Related Risk Concepts:  [RSK-011 Kelly Criterion, RSK-012 Risk of Ruin,
                        RSK-013 Maximum Drawdown, RSK-014 Meta Risks]
Related Volatility Concepts: [VOL-008 Volatility Regime]
Decision Rules:         Kelly fraction: f* = (bp − q)/b; Position size = (Account Capital ×
                        Account Risk%) ÷ (Entry − Stop); Use fractional Kelly for reduced
                        volatility
Quantification Method:  Kelly Criterion; Fixed Fractional; Volatility-Adjusted
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Position Sizing
Cross References:       CROSS_REFERENCE.md — Section 6.1 (originally 1.10) Position Sizing
AI Usage Notes:         Retrieve from SPO RISK_MANAGEMENT for trade sizing rules. Retrieve
                        from SVT RISK_MANAGEMENT for volatility-adjusted sizing. Retrieve
                        from SVT FORMULAS for Kelly formula. Always emphasize that position
                        sizing is the most critical risk control.
```

---

### 1.7 Trading Psychology Concept

**Scope:** Mental, emotional, and behavioral factors affecting trading decisions (e.g., Probability Mindset, Discipline, Belief Systems, Fear & Greed, Overconfidence, Process vs. Outcome, Five Fundamental Truths).

```
┌─────────────────────────────────────────────────────────────┐
│              TRADING PSYCHOLOGY CONCEPT TEMPLATE              │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              PSY-{sequential number}       │
│  [Required]  Name:           {Standardized psychology name} │
│  [Required]  Category:       Trading Psychology Concept     │
│  [Required]  Definition:     {One-sentence precise def.}    │
│  [Required]  Purpose:        {Why this matters for trading} │
│  [Required]  Core Principles:                               │
│               - {Core principle 1}                          │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {What the trader needs before this concept} │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│  [Optional]  Practical Exercises:                           │
│               - {Actions to develop this psychological trait}│
│  [Optional]  Common Obstacles:                              │
│               - {Barriers traders face with this concept}   │
│  [Optional]  Contrast With:                                 │
│               {What this concept opposes/replaces}          │
│                                                             │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — Probability Mindset:**

```
ID:              PSY-001
Name:           Probability Mindset
Category:       Trading Psychology Concept
Definition:     The mental framework of treating each individual trade as one occurrence in
                a large sample, focusing on the expected value across many trades rather than
                the outcome of any single trade.
Purpose:        Eliminates emotional attachment to individual trade outcomes; enables
                consistent execution of an edge; aligns trading behavior with statistical
                reality of markets.
Core Principles:
                - You don't need to know what will happen next to make money
                - Anything can happen in any single trade
                - Edge is only a higher probability — not certainty
                - Every moment in the market is unique
Source Book(s):         [MD, SVT]
Source Chapter(s):      MD Ch. 6, 7; SVT Ch. 10 (touched on)
Master Reference:       MD CHEAT_SHEET, MD STRATEGIES
Retrieval Priority:     1
Confidence Level:       Verified (within MD framework)
Preconditions:          Openness to self-examination; Willingness to abandon certainty-seeking
Related Concepts:       [CPT-016 Probability, CPT-017 Expected Value]
Related Strategies:     [STR-032 Positive EV Trade Selection, STR-033 Process-Based Trading]
Related Formulas:       [FRM-019 Expectancy: (Win% × Avg Win) − (Loss% × Avg Loss)]
Related Risk Concepts:  [RSK-010 Position Sizing, RSK-012 Risk of Ruin]
Related Psychology Concepts: [PSY-002 Risk Acceptance, PSY-003 Discipline,
                             PSY-004 Five Fundamental Truths, PSY-005 Process vs. Outcome]
Practical Exercises:    Predefine risk before entry; Review trades in sample batches of 20+;
                       Journal the process, not just the P&L
Common Obstacles:       Need to be right; Emotional attachment to positions;
                        Overreacting to recent outcomes
Contrast With:          Prediction mindset (trying to be right on each trade);
                        Outcome-based evaluation of single trades
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Probability
Cross References:       CROSS_REFERENCE.md — Section 1.8 Probability
AI Usage Notes:         Retrieve from MD CHEAT_SHEET for core principles. Retrieve from
                        MD enriched chapters for deeper belief system work. Combine with
                        Probability concept (CPT-016) for the mathematical foundation.
```

---

### 1.8 Formula

**Scope:** Mathematical expressions used across the knowledge base for pricing, risk measurement, edge calculation, and decision rules (e.g., BSM, Put-Call Parity, Kelly Fraction, Delta-Hedged P&L, Vega-Based Edge, RSI, Moving Averages).

```
┌─────────────────────────────────────────────────────────────┐
│                     FORMULA TEMPLATE                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              FRM-{sequential number}       │
│  [Required]  Name:           {Standardized formula name}    │
│  [Required]  Category:       Formula                        │
│  [Required]  Expression:     {LaTeX or plain math format}   │
│  [Required]  Purpose:        {What the formula calculates}  │
│  [Required]  Variable Definitions:                          │
│               - {Variable}: {Definition}                    │
│  [Required]  Domain:         {Pricing | Greek | Vol | Risk | TA} │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Optional]  Assumptions:                                   │
│               - {Underlying assumptions for validity}       │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│  [Optional]  Usage Notes:                                   │
│               {Practical guidance for applying the formula} │
│  [Optional]  Numerical Example:                             │
│               {Concrete demonstration with values}          │
│  [Optional]  Implementation Notes:                          │
│               {Coding/practical implementation guidance}    │
│                                                             │
│  [Conditional]  Cross-Formula Relationships:               │
│                 {Links to other formulas (e.g., derivation)}│
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — Kelly Fraction:**

```
ID:              FRM-016
Name:           Kelly Criterion (Fractional Kelly) - General Formula
Category:       Formula
Expression:     f* = (bp − q) / b
Variable Definitions:
                f*: Fraction of capital to allocate to one trade
                b:  Net odds received on the trade (profit ÷ loss)
                p:  Probability of winning
                q:  Probability of losing (1 − p)
Purpose:        Determines the mathematically optimal fraction of capital to risk on a
                single trade to maximize long-term geometric growth.
Domain:         Risk
Source Book(s):         [SPO, SVT]
Source Chapter(s):      SPO Ch. 9; SVT Ch. 8
Master Reference:       SVT FORMULAS, SPO RISK_MANAGEMENT
Retrieval Priority:     1
Confidence Level:       Verified
Assumptions:            Known probabilities; Repeated independent bets; Goal is long-term
                        wealth maximization
Related Concepts:       [CPT-016 Probability, CPT-017 Expected Value, CPT-015 Risk Management]
Related Strategies:     [STR-028 Kelly-Based Sizing, STR-029 Fixed Fractional]
Related Formulas:       [FRM-017 Position Size Formula, FRM-018 Bankroll Update,
                        FRM-019 Expectancy]
Related Risk Concepts:  [RSK-010 Position Sizing, RSK-011 Kelly Criterion, RSK-012 Risk of Ruin]
Usage Notes:            Full Kelly is aggressive; fractional Kelly (25%-50%) is recommended
                        in practice; Options require more conservative fractions due to
                        non-linear risk and path dependence.
Numerical Example:      Trade with 60% win rate, 1:1 risk/reward: f* = (1 × 0.6 − 0.4) / 1 = 0.2
                        (20% of capital)
Cross-Formula Relationships: Derived from expected value (FRM-019); Input to position
                             size formula (FRM-017)
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Position Sizing
Cross References:       CROSS_REFERENCE.md — Section 6.2 (originally 1.9) Risk Management
AI Usage Notes:         Retrieve from SVT FORMULAS for the formula and interpretation.
                        Retrieve from SPO enriched Ch. 9 for practical application and
                        fractional Kelly guidance. Always include the caveat about options-
                        specific adjustments.
```

---

### 1.9 Indicator

**Scope:** Calculated technical or quantitative tools derived from price, volume, or open interest data that produce trading signals (e.g., RSI, MACD, Bollinger Bands, Moving Averages, ATR, VIX).

```
┌─────────────────────────────────────────────────────────────┐
│                     INDICATOR TEMPLATE                       │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              IND-{sequential number}       │
│  [Required]  Name:           {Standardized indicator name}  │
│  [Required]  Category:       Indicator                      │
│  [Required]  Type:           {Trend | Momentum | Volatility | Volume | Breadth} │
│  [Required]  Definition:     {One-sentence precise def.}    │
│  [Required]  Purpose:        {What the indicator measures}  │
│  [Required]  Calculation:    {Formula or construction rule} │
│  [Required]  Interpretation: {How to read its signals}      │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {Required knowledge before using}           │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│  [Optional]  Related Indicators: [{Indicator ID list}]      │
│  [Optional]  Default Parameters:                            │
│               {Standard settings (e.g., period lengths)}    │
│  [Optional]  Signal Rules:                                  │
│               - {Buy/sell signal conditions}                │
│  [Optional]  Divergence Rules:                              │
│               - {How to identify divergences}               │
│  [Optional]  Limitations:                                   │
│               - {Known weaknesses of this indicator}        │
│                                                             │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — RSI (Relative Strength Index):**

```
ID:              IND-001
Name:           Relative Strength Index (RSI)
Category:       Indicator
Type:           Momentum
Definition:     A momentum oscillator that measures the speed and magnitude of recent price
                changes to identify overbought and oversold conditions.
Purpose:        Identifies potential reversal points; confirms trend strength through
                divergence analysis; generates entry/exit timing signals.
Calculation:    RSI = 100 − (100 / (1 + RS)); RS = Average Gain over n periods / Average
                Loss over n periods (typically n = 14)
Interpretation: RSI > 70 = overbought (potential sell/reversal); RSI < 30 = oversold
                (potential buy/reversal); Bullish divergence when price makes lower low
                but RSI makes higher low; Bearish divergence when price makes higher high
                but RSI makes lower high
Source Book(s):         [MUR]
Source Chapter(s):      MUR Ch. 10 (Oscillators)
Master Reference:       MUR FORMULAS, MUR CHEAT_SHEET
Retrieval Priority:     2
Confidence Level:       Verified (within Murphy framework)
Preconditions:          Basic understanding of oscillators; Momentum concepts
Related Concepts:       [TA-005 Momentum, TA-006 Oscillator Analysis]
Related Strategies:     [STR-027 Reversal Trading, STR-034 Oscillator Divergence]
Related Formulas:       [FRM-020 RSI Formula]
Related Technical Analysis Concepts: [TA-007 Divergence, TA-008 Overbought/Oversold]
Related Indicators:     [IND-002 MACD, IND-003 Stochastic, IND-004 Rate of Change]
Default Parameters:     14-period default; Can be shortened (9) for more sensitivity or
                        lengthened (21) for more smoothing
Signal Rules:           RSI crossing above 30 = buy signal (if in uptrend); RSI crossing
                        below 70 = sell signal (if in downtrend); RSI divergence = strongest
                        signal; RSI centerline cross (50) confirms trend direction
Divergence Rules:       Bullish divergence = price lower low, RSI higher low (trend reversal up);
                        Bearish divergence = price higher high, RSI lower high (trend reversal down)
Limitations:            Can remain overbought/oversold in strong trends; False signals in
                        ranging markets; Needs confirmation from trend analysis
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Technical Analysis
Cross References:       CROSS_REFERENCE.md — Section 1.12 Technical Analysis (indicator context)
AI Usage Notes:         Retrieve from MUR FORMULAS for calculation. Retrieve from MUR
                        CHEAT_SHEET for signal rules. For combining RSI with option
                        strategies, consult KNOWLEDGE_GRAPH.md cross-book relationships.
```

---

### 1.10 Market Condition

**Scope:** Observable states of the market that affect trading decisions, strategy selection, and risk management (e.g., High Volatility Regime, Low Volatility Regime, Trending Market, Range-Bound Market, Bull Market, Bear Market, Earnings/Event Environment, Crisis Regime).

```
┌─────────────────────────────────────────────────────────────┐
│                   MARKET CONDITION TEMPLATE                  │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [Required]  ID:              MC-{sequential number}        │
│  [Required]  Name:           {Standardized condition name}  │
│  [Required]  Category:       Market Condition               │
│  [Required]  Definition:     {One-sentence precise def.}    │
│  [Required]  Characteristics:                               │
│               - {Identifying features of this condition}     │
│  [Required]  Source Book(s): [{Book abbreviation list}]     │
│  [Required]  Source Chapter(s): [{Chapter references}]      │
│  [Required]  Master Reference: {Primary master doc path}    │
│  [Required]  Retrieval Priority: {1-5 (1=highest)}          │
│  [Required]  Confidence Level: {Verified | High | Medium}   │
│                                                             │
│  [Optional]  Preconditions:                                 │
│               - {What creates this market condition}        │
│  [Optional]  Related Concepts: [{Concept ID list}]          │
│  [Optional]  Related Strategies: [{Strategy ID list}]       │
│  [Optional]  Related Greeks: [{Greek ID list}]              │
│  [Optional]  Related Formulas: [{Formula ID list}]          │
│  [Optional]  Related Risk Concepts: [{Risk ID list}]        │
│  [Optional]  Related Volatility Concepts: [{Vol ID list}]   │
│  [Optional]  Related Technical Analysis Concepts:           │
│               [{TA ID list}]                                │
│  [Optional]  Related Psychology Concepts: [{Psych ID list}] │
│  [Optional]  Related Market Conditions: [{MC ID list}]      │
│  [Optional]  Favorable Strategies:                          │
│               - {Strategies that perform well here}         │
│  [Optional]  Unfavorable Strategies:                        │
│               - {Strategies to avoid in this condition}     │
│  [Optional]  Risk Adjustments:                              │
│               - {How to adjust risk in this condition}      │
│  [Optional]  Transition Signals:                            │
│               - {What indicates this condition is changing} │
│                                                             │
│  [Conditional]  Knowledge Graph Links:                     │
│                 {Section reference in KNOWLEDGE_GRAPH.md}   │
│  [Conditional]  Cross References:                          │
│                 {Section reference in CROSS_REFERENCE.md}   │
│  [Conditional]  AI Usage Notes:                            │
│                 {Guidance for AI retrieval/usage}           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Example Instance — High Volatility Regime:**

```
ID:              MC-001
Name:           High Volatility Regime
Category:       Market Condition
Definition:     A market state characterized by elevated implied and realized volatility,
                wide price swings, increased option premiums, and typically elevated skew
                and tail risk pricing.
Characteristics:
                - IV rank/percentile in upper quartile
                - Large daily price ranges
                - Wide bid-ask spreads on options
                - Steep skew (puts expensive relative to calls)
                - Term structure may be inverted or steeply contango
Source Book(s):         [NAT, SOTP, SPO, SVT]
Source Chapter(s):      NAT Ch. 14; SVT Ch. 3 (Stylized Facts), Ch. 5 (IV Dynamics);
                        SPO Ch. 4; SOTP Ch. 7, 8
Master Reference:       NAT VOLATILITY_GUIDE, SVT STRATEGIES
Retrieval Priority:     2
Confidence Level:       High
Preconditions:          Volatility basics; IV vs. RV; Skew and term structure
Related Concepts:       [CPT-002 Volatility, CPT-013 Implied vs. Realized Volatility]
Related Strategies:     [STR-022 Short Volatility, STR-023 Long Volatility,
                        STR-024 Skew Trade, STR-035 Tail Risk Hedging,
                        STR-036 Theta Harvesting (caution)]
Related Greeks:         [GRK-003 Vega, GRK-002 Gamma]
Related Risk Concepts:  [RSK-008 Gap Risk, RSK-005 Volatility Risk, RSK-015 Tail Risk]
Related Volatility Concepts: [VOL-001 Implied Volatility, VOL-004 Volatility Skew,
                             VOL-007 Variance Premium, VOL-009 Volatility Clustering]
Favorable Strategies:   Short premium (if IV > expected realized), Skew trades,
                        Calendar spreads (if term structure is steep), Tail risk hedging
Unfavorable Strategies: Long naked options (premium too expensive), High vega strategies
                        without edge, Large short gamma positions near expiry
Risk Adjustments:       Reduce position sizes; Widen stop-losses; Increase hedging frequency;
                        Add tail hedges; Use defined-risk structures
Transition Signals:     IV mean-reverting toward long-term average; Term structure flattening;
                        Skew normalizing
Knowledge Graph Links:  KNOWLEDGE_GRAPH.md — Core Concepts: Volatility, Implied Volatility
Cross References:       CROSS_REFERENCE.md — Section 4 (Volatility Relationships)
AI Usage Notes:         Retrieve from SVT enriched chapters for regime identification.
                        Retrieve from NAT VOLATILITY_GUIDE for foundational understanding.
                        Always connect to specific strategy recommendations considering the
                        variance premium (SPO Ch. 4).
```

---

## 2. Naming Convention

### 2.1 File Naming Rules

| Rule | Convention | Example |
|------|-----------|---------|
| **Schema files** | `SCHEMA_NAME.md` (SCREAMING_SNAKE_CASE) | `CONCEPT_SCHEMA.md` |
| **Master documents** | `DOCUMENT_TYPE.md` (SCREAMING_SNAKE_CASE) | `KNOWLEDGE_GRAPH.md`, `CROSS_REFERENCE.md`, `RETRIEVAL_RULES.md` |
| **Book-specific master documents** | `{BOOK_ABBREVIATION}_{DOCUMENT_TYPE}.md` | `NAT_STRATEGIES.md`, `SVT_FORMULAS.md` |
| **Enriched chapters** | `{BOOK_ABBREVIATION}_Ch{number}_{SHORT_TITLE}.md` | `NAT_Ch6_OptionValues.md` |
| **Original chapters** | `{BOOK_ABBREVIATION}_Ch{number}_{SHORT_TITLE}_original.md` | `NAT_Ch6_OptionValues_original.md` |
| **Image/media assets** | `{type}_{descriptive_name}.{ext}` | `chart_pattern_head_shoulders.png` |
| **Data files** | `{type}_{description}.{ext}` | `greek_table_delta_gamma.csv` |
| **Configuration files** | `config_{description}.{ext}` | `config_retrieval_params.json` |

### 2.2 Book Abbreviations (Standard)

| Abbreviation | Book |
|-------------|------|
| `NAT` | Natenberg — Option Volatility & Pricing |
| `SOTP` | Sinclair OTP — Option Trading: Pricing and Volatility Strategies |
| `SPO` | Sinclair PO — Positional Option Trading |
| `SVT` | Sinclair VT — Volatility Trading |
| `MUR` | Murphy — Technical Analysis of the Financial Markets |
| `MD` | Mark Douglas TIZ — Trading in the Zone |
| `MAC` | Macmillan — Options as a Strategic Investment |
| `KB` | Knowledge Base (cross-book assets) |

### 2.3 Concept Naming Rules

| Rule | Convention | Example |
|------|-----------|---------|
| **Concept names** | Title Case, singular, descriptive | `Options`, `Implied Volatility`, `Position Sizing` |
| **Strategy names** | Title Case, descriptive of construction | `Bull Call Spread`, `Iron Condor`, `Covered Call` |
| **Greek names** | Capitalized (standard) | `Delta`, `Gamma`, `Vega`, `Theta`, `Rho` |
| **Volatility names** | Title Case, descriptive | `Volatility Surface`, `Variance Premium`, `Volatility Skew` |
| **Technical Analysis concepts** | Title Case | `Trend Analysis`, `Support and Resistance`, `Dow Theory` |
| **Risk concepts** | Title Case, risk-qualified | `Position Sizing Risk`, `Gap Risk`, `Liquidity Risk` |
| **Psychology concepts** | Title Case, descriptive | `Probability Mindset`, `Risk Acceptance`, `Five Fundamental Truths` |
| **Formula names** | Title Case, descriptive | `Kelly Criterion`, `Black-Scholes-Merton Model`, `Delta-Hedged P&L` |
| **Indicator names** | Uppercase acronym (common) | `RSI`, `MACD`, `SMA`, `ATR` |
| **Market Conditions** | Title Case, regime-qualified | `High Volatility Regime`, `Trending Market`, `Range-Bound Market` |

### 2.4 ID Naming Rules

| Object Type | ID Prefix | Format | Example |
|-------------|-----------|--------|---------|
| Concept | `CPT-` | `CPT-{3-digit sequential}` | `CPT-001`, `CPT-042` |
| Strategy | `STR-` | `STR-{3-digit sequential}` | `STR-012`, `STR-101` |
| Greek | `GRK-` | `GRK-{3-digit sequential}` | `GRK-001`, `GRK-006` |
| Volatility Concept | `VOL-` | `VOL-{3-digit sequential}` | `VOL-001`, `VOL-015` |
| Technical Analysis Concept | `TA-` | `TA-{3-digit sequential}` | `TA-001`, `TA-023` |
| Risk Management Concept | `RSK-` | `RSK-{3-digit sequential}` | `RSK-010`, `RSK-025` |
| Trading Psychology Concept | `PSY-` | `PSY-{3-digit sequential}` | `PSY-001`, `PSY-012` |
| Formula | `FRM-` | `FRM-{3-digit sequential}` | `FRM-016`, `FRM-042` |
| Indicator | `IND-` | `IND-{3-digit sequential}` | `IND-001`, `IND-008` |
| Market Condition | `MC-` | `MC-{3-digit sequential}` | `MC-001`, `MC-010` |

**ID Uniqueness Rule:** IDs are globally unique across the entire knowledge base. No two objects, regardless of type, may share the same numerical suffix within their prefix class.

**ID Stability Rule:** Once assigned, an ID is permanent. If an object is deprecated, its ID is retired and never reused. New objects always receive the next available sequential number.

### 2.5 Cross-Reference Linking Convention

When referencing another object in any schema field, use the following format:

```
{Object Type Prefix}-{ID} — {Name}
```

**Examples:**
- `CPT-001 — Options`
- `STR-012 — Bull Call Spread`
- `GRK-003 — Vega`
- `VOL-001 — Implied Volatility`
- `FRM-016 — Kelly Criterion`
- `RSK-010 — Position Sizing`
- `PSY-001 — Probability Mindset`
- `TA-001 — Trend Analysis`
- `IND-001 — Relative Strength Index (RSI)`
- `MC-001 — High Volatility Regime`

### 2.6 File Path Convention

All knowledge objects are stored with the following logical path structure:

```
/{Book Abbreviation or "KB" for cross-book}/
    enriched/
    original/
    master/
        {DOCUMENT_TYPE}.md
```

**Cross-book assets** (at repository root level):

```
Knowledge base/
    KNOWLEDGE_GRAPH.md
    CROSS_REFERENCE.md
    RETRIEVAL_RULES.md
    CONCEPT_SCHEMA.md
```

---

## 3. Relationship Rules

### 3.1 Object Type Relationship Matrix

This matrix defines which object types can directly link to which other object types. A checkmark (✓) indicates a valid relationship direction. The absence of a checkmark indicates the relationship is either not supported by the source material or architecturally invalid.

| Source ↓ \ Target → | Concept | Strategy | Greek | Volatility | TA | Risk | Psychology | Formula | Indicator | Market Condition |
|---------------------|---------|----------|-------|------------|----|------|------------|---------|-----------|-----------------|
| **Concept** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Strategy** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Greek** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ |
| **Volatility** | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ |
| **Technical Analysis** | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Risk Management** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ |
| **Trading Psychology** | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ |
| **Formula** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ |
| **Indicator** | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ |
| **Market Condition** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

**Key Rules Derived from the Matrix:**

1. **Greeks do not link to Indicators** — Indicators are derived from price/volume data, not options sensitivity measures.
2. **Volatility does not link to Technical Analysis or Psychology** — The source material does not establish direct connections between volatility concepts and TA patterns or psychological states.
3. **Technical Analysis does not link to Greeks or Volatility** — Murphy does not cover Greeks or volatility. Cross-book relationships are mediated through Concepts (e.g., Technical Analysis concept links to Options concept).
4. **Trading Psychology does not link to Greeks, Formulas, or Indicators** — Psychology operates at the mental level, not the mathematical level.
5. **Risk Management does not link to Indicators** — Risk concepts define principles; indicators are signal-generation tools.
6. **Formulas do not link to Psychology** — Mathematical expressions have no psychological dimension in the source material.
7. **Indicators do not link to Greeks or Psychology** — Same rationale as above.
8. **Market Conditions can link to all types** — Since market conditions influence all trading decisions.

### 3.2 Relationship Cardinality Rules

| Relationship Type | Cardinality | Example |
|------------------|-------------|---------|
| **Concept → Strategy** | One-to-Many | One concept (Options) supports many strategies (Long Call, Spread, Straddle, etc.) |
| **Strategy → Greek** | One-to-Many | One strategy (Long Straddle) involves many Greeks (Delta, Gamma, Vega, Theta) |
| **Greek → Formula** | One-to-One or One-to-Many | One Greek (Delta) has one primary formula (N(d₁)); Vega has multiple edge formulas |
| **Volatility → Strategy** | One-to-Many | One volatility concept (Skew) informs many strategies (Risk Reversal, Skew Trade, Put Spread) |
| **Risk → Strategy** | Many-to-Many | Position sizing applies to all strategies; each strategy has specific risks |
| **Psychology → Strategy** | One-to-Many | Probability mindset supports all edge-based strategies |
| **Formula → Concept** | Many-to-One | Multiple formulas (BSM, Put-Call Parity, Forward Pricing) support one concept (Pricing Models) |
| **Indicator → Strategy** | Many-to-Many | RSI can signal entries for both trend following and reversal strategies |
| **Market Condition → Strategy** | One-to-Many | High Volatility Regime favors short premium, disfavors long naked options |

### 3.3 Cross-Book Relationship Rules

| Rule | Description |
|------|-------------|
| **R1 — Primary Book Rule** | Each object has a designated primary book (where the concept is treated most deeply). Cross-book relationships flow from the primary book's treatment to secondary books. |
| **R2 — Learning Dependency** | When linking concepts across books, respect the learning dependency graph: NAT → SOTP → SVT → SPO; MUR independent; MD independent. Foundational book concepts are prerequisites for advanced book concepts. |
| **R3 — Complementary Linking** | When two books cover the same concept at different depths, the schema links the same object to both books but marks the deeper treatment as the primary reference. |
| **R4 — No Cross-Book Invention** | Never create a cross-book link that does not exist in the source material. If KNOWLEDGE_GRAPH.md states "No direct relationship identified" for a cross-book pair, do not create links between their concepts. |
| **R5 — Book Role Constraints** | Concepts from MUR and MD only link to option-related concepts (NAT, SOTP, SPO, SVT, MAC) via explicit cross-book relationships documented in KNOWLEDGE_GRAPH.md. |

### 3.4 Relationship to Existing Assets

| Asset | Role in Schema | Rule |
|-------|---------------|------|
| **KNOWLEDGE_GRAPH.md** | Source of truth for cross-book relationships | All cross-book links in any object schema must be verifiable in KNOWLEDGE_GRAPH.md. |
| **CROSS_REFERENCE.md** | Source of truth for object relationships within the matrix | All within-book and cross-object links should be consistent with CROSS_REFERENCE.md. |
| **RETRIEVAL_RULES.md** | Source of truth for retrieval priority and search paths | The Retrieval Priority field in each object schema must align with the priority defined in RETRIEVAL_RULES.md Section 3. |
| **Master Documents** | Source of truth for object definitions | The Master Reference field in each object schema must point to the appropriate master document as prioritized in RETRIEVAL_RULES.md Section 3.1. |

---

## 4. Metadata Standards

### 4.1 Mandatory Metadata Fields (All Objects)

Every knowledge object in the repository must include the following metadata. This metadata applies at the object level (within its schema instance), not at the file level.

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `ID` | String | Globally unique object identifier | `CPT-001` |
| `Name` | String | Standardized display name | `Options` |
| `Category` | Enum | Object type category | `Concept` |
| `Source Book(s)` | List[Enum] | Books contributing to this object | `[NAT, SOTP, SPO, MAC]` |
| `Source Chapter(s)` | List[String] | Chapter references within source books | `[NAT Ch. 1, SOTP Ch. 2]` |
| `Master Reference` | Path | Primary master document path | `NAT GLOSSARY` |
| `Retrieval Priority` | Integer (1-5) | Retrieval urgency (1 = highest) | `1` |
| `Confidence Level` | Enum | Source reliability | `Verified`, `High`, `Medium` |
| `Created` | Date | Date of object creation | `2026-07-16` |
| `Version` | String | Schema version at creation | `v1.0` |

### 4.2 Indexing Metadata (For RAG Systems)

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `embedding_keywords` | List[String] | Keywords for vector embedding similarity | `["option", "contract", "call", "put", "derivative"]` |
| `document_type` | Enum | Where the object's definition is documented | `master`, `enriched_chapter`, `original_chapter`, `schema` |
| `chunk_size_hint` | Integer | Suggested chunk size in tokens for RAG retrieval | `500` |
| `primary_domain` | Enum | The object's primary knowledge domain | `options_pricing` |
| `secondary_domain` | Enum | Secondary domain if applicable | `volatility` |

**Domain Enums for Indexing:**

| Domain Value | Description | Example Objects |
|-------------|-------------|----------------|
| `options_pricing` | Option pricing theory | Options, Pricing Models, BSM |
| `greeks_risk` | Greeks and position risk | Delta, Gamma, Position Analysis |
| `volatility` | Volatility measurement and trading | IV, HV, Skew, Term Structure |
| `technical_analysis` | Chart-based analysis | Trend Analysis, RSI, Chart Patterns |
| `trading_psychology` | Mental and emotional factors | Probability Mindset, Discipline |
| `risk_management` | Capital preservation | Position Sizing, Kelly, Drawdown |
| `strategy_directional` | Directional strategies | Long Call, Bull Spread, Covered Call |
| `strategy_volatility` | Volatility strategies | Straddle, Short Vol, Calendar |
| `strategy_non_directional` | Non-directional strategies | Iron Condor, Butterfly |
| `arbitrage` | Arbitrage strategies | Conversion, Reversal, Box Spread |
| `hedging` | Hedging techniques | Delta Hedging, Protective Put |
| `market_making` | Market making | Spread Capture, Inventory Management |
| `formulas` | Mathematical formulas | All FRM objects |

### 4.3 Traceability Metadata

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `primary_book` | Enum | Book with deepest treatment | `NAT` |
| `primary_chapter` | String | Chapter with deepest treatment | `NAT Ch. 6` |
| `cross_book_count` | Integer | Number of books covering this object | `4` |
| `knowledge_graph_section` | String | Section in KNOWLEDGE_GRAPH.md | `Core Concepts: Options` |
| `cross_reference_section` | String | Section in CROSS_REFERENCE.md | `Section 1.1 Options` |
| `master_document_priority` | Integer | Priority within book's master docs (per RETRIEVAL_RULES.md Section 3.1) | `1` |
| `parent_objects` | List[ID] | Broader objects that contain this one | `[]` (for top-level) |
| `child_objects` | List[ID] | Sub-concepts derived from this one | `[CPT-002, CPT-003]` |

### 4.4 Retrieval Metadata

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `retrieval_search_path` | List[Path] | Ordered search path per RETRIEVAL_RULES.md | `[NAT GREEKS_REFERENCE, NAT enriched Ch. 6]` |
| `citation_format` | String | How to cite this object | `[Source: Natenberg, Master Document: GREEKS_REFERENCE.md]` |
| `conflict_resolution_rule` | String | How to handle multi-source conflicts | `Section 6 of RETRIEVAL_RULES.md` |
| `ai_usage_notes` | Text | Guidance specific to AI agents | `Retrieve from NAT GREEKS_REFERENCE first...` |
| `related_retrieval_paths` | List[String] | Other retrieval paths to consider for context | `[hedging_retrieval, position_analysis_retrieval]` |

### 4.5 Future Expansion Metadata

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `indian_market_applicability` | Enum (Optional) | Relevance to Indian markets (once added) | `N/A`, `Pending`, `Direct`, `Adapted` |
| `copilot_integration` | Enum (Optional) | AI Trading Copilot feature mapping | `strategy_recommendation`, `risk_assessment`, `education` |
| `localization_status` | Enum (Optional) | Localization for regional markets | `english_only`, `hindi_pending`, `tamil_pending` |
| `api_endpoint_hint` | String (Optional) | Suggested API endpoint for Copilot | `/v1/strategies/{id}` |
| `web_search_augmentation` | Boolean (Optional) | Whether web search can augment this object | `false` (default; source-only) |

### 4.6 Metadata Schema Versioning

The metadata schema itself is versioned. When the schema is updated:

```
CONCEPT_SCHEMA.md v1.0 — Initial schema (July 2026)
  - 10 object types defined
  - Naming conventions established
  - Relationship matrix defined
  - Metadata standards set
```

When adding new fields, use the `[Conditional]` designation for fields that are not yet populated for existing objects. When deprecating fields, mark them with `[Deprecated]` and specify the replacement field.

---

## 5. Schema Expansion Guide

### 5.1 Adding a New Object Type

To add a new object type (e.g., `Trade Setup`, `Portfolio`, `Economic Indicator`):

1. **Add the new template** in Section 1 with the sequential section number (1.11, 1.12, etc.).
2. **Add the ID prefix** in Section 2.4.
3. **Update the Relationship Matrix** in Section 3.1 to include the new type.
4. **Add domain enum values** in Section 4.2 if needed.
5. **Verify consistency** with KNOWLEDGE_GRAPH.md, CROSS_REFERENCE.md, and RETRIEVAL_RULES.md.

### 5.2 Adding a New Book

To add a new book to the knowledge base:

1. **Add book abbreviation** in Section 2.2.
2. **Update schema instances** — Add the new book to the `Source Book(s)` and `Source Chapter(s)` fields of applicable objects.
3. **Update confidence levels** if the new book changes the reliability of an object.
4. **Add cross-book relationships** in KNOWLEDGE_GRAPH.md first, then reference them in the schema's `Knowledge Graph Links` and `Cross References` fields.
5. **Update RETRIEVAL_RULES.md** with the new book's priority and retrieval paths.

### 5.3 Adding Indian Market Content

To extend the schema for Indian market content:

1. **Add `indian_market_applicability` field** to the Future Expansion Metadata (Section 4.5):
   - `Direct` — applies directly with no changes
   - `Adapted` — applies with modifications (e.g., F&O settlement differences)
   - `Pending` — analysis required
2. **Add market-specific object types** as needed (e.g., `Indian Index`, `F&O Settlement Rule`).
3. **Create localization metadata** for multi-language support.

### 5.4 Adding AI Trading Copilot Features

To integrate with the AI Trading Copilot:

1. **Add `copilot_integration` field** to Future Expansion Metadata (Section 4.5) with appropriate feature tags.
2. **Add `api_endpoint_hint`** for objects that will be served via API.
3. **Create retrieval path optimizations** in RETRIEVAL_RULES.md for real-time Copilot queries.
4. **Define response templates** for common Copilot user queries at the object type level.

### 5.5 Schema Governance

| Rule | Description |
|------|-------------|
| **Review Cycle** | Schema reviewed quarterly against new content and emerging AI retrieval patterns. |
| **Versioning** | Schema changes use semantic versioning (MAJOR.MINOR.PATCH). MAJOR for breaking changes; MINOR for additions; PATCH for clarifications. |
| **Backward Compatibility** | New schema versions must maintain backward compatibility. Older objects retain their schema version tag and are upgraded during periodic reconciliation. |
| **Conflict Resolution** | If a new object instance conflicts with an existing schema rule, update the instance to match the rule. If the rule is wrong, update the rule and document the change. |
| **Audit Trail** | All schema changes are logged in a `SCHEMA_CHANGELOG.md` file at `Knowledge base/`. |

---

*End of CONCEPT_SCHEMA.md — Schema Definition for the AI Trading Knowledge Base.*