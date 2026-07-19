# MASTER STRATEGIES — AI Trading Copilot

> **Document Type:** Master Strategies — Single Source of Truth for Options Trading Strategies
> **Version:** v1.0.0
> **Status:** Institutional Release
> **Last Updated:** 2026-07-19
> **Maintainer:** AI Trading Copilot Knowledge Engineering
> **RAG Optimization:** Enabled — Full keyword and embedding indexing
> **Knowledge Graph Integration:** Full — Every strategy maps to KNOWLEDGE_GRAPH.md nodes
> **Primary Sources:** McMillan (MAC), Natenberg (NAT), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT), OCC, CBOE, CME, NSE India, SEBI
> **Secondary Sources:** Hull, Murphy, CFA Institute
> **Total Strategies:** 30+ (v1.0.0)
> **Strategy IDs:** STR-001 through STR-050+

---

## 1. OVERVIEW

### 1.1 Purpose

This document is the SINGLE SOURCE OF TRUTH for every options trading strategy used throughout the AI Trading Copilot knowledge base. It standardizes strategy definitions, construction, risk profiles, Greek exposures, and decision rules across all primary source books.

### 1.2 Scope

- All major options strategies from McMillan, Natenberg, and Sinclair
- Directional, volatility, income, hedging, arbitrage, and synthetic strategies
- Institutional-grade strategy definitions suitable for quantitative trading systems
- Indian market applicability (NSE, SEBI) where relevant
- Decision engine rules for AI-based strategy selection

### 1.3 Target Audience

| Audience | Use Case |
|----------|----------|
| **AI Agents** | Strategy selection, recommendation, risk assessment |
| **Quantitative Traders** | Strategy construction, Greeks analysis, risk management |
| **Portfolio Managers** | Strategy allocation, hedging, risk budgeting |
| **Risk Managers** | Exposure limits, stress testing, compliance |
| **Institutional Traders** | Execution, adjustments, position management |

### 1.4 Strategy Hierarchy

```
Level 1: Market View (Bullish, Bearish, Neutral, Volatility)
    │
Level 2: Strategy Type (Directional, Spread, Volatility, Income, Arbitrage)
    │
Level 3: Specific Strategy (Bull Call Spread, Iron Condor, etc.)
    │
Level 4: Variant (by strike selection, expiry, ratio)
    │
Level 5: Execution (entry, adjustment, exit rules)
```

### 1.5 Strategy Taxonomy

| Category | Description | Example Strategies |
|----------|-------------|-------------------|
| **Directional Bullish** | Profit from rising prices | Long Call, Bull Call Spread, Bull Put Spread |
| **Directional Bearish** | Profit from falling prices | Long Put, Bear Put Spread, Bear Call Spread |
| **Non-Directional** | Profit from time decay or volatility | Straddle, Strangle, Iron Condor |
| **Volatility Long** | Profit from increasing volatility | Long Straddle, Long Strangle, Long Call |
| **Volatility Short** | Profit from decreasing volatility | Short Straddle, Short Strangle, Iron Condor |
| **Income** | Generate premium income | Covered Call, Short Put, Credit Spreads |
| **Hedging** | Protect existing positions | Protective Put, Collar, VIX Call |
| **Arbitrage** | Exploit pricing discrepancies | Conversion, Reversal, Box Spread |
| **Synthetic** | Replicate positions using options | Synthetic Long, Synthetic Short |
| **Event Driven** | Trade around specific events | Calendar Spread, Earnings Straddle |

---

## 2. STRATEGY CLASSIFICATION

### 2.1 By Market Bias

| Bias | Strategies |
|------|------------|
| **Bullish** | Long Call, Bull Call Spread, Bull Put Spread, Covered Call, Synthetic Long, Risk Reversal (bullish), Calendar Spread (bullish), Diagonal Spread (bullish) |
| **Bearish** | Long Put, Bear Put Spread, Bear Call Spread, Synthetic Short, Risk Reversal (bearish), Calendar Spread (bearish), Diagonal Spread (bearish) |
| **Neutral** | Short Straddle, Short Strangle, Iron Condor, Iron Butterfly, Butterfly, Calendar Spread (neutral) |
| **Volatility Bullish** | Long Straddle, Long Strangle, Long Call, Long Put, Long Calendar |
| **Volatility Bearish** | Short Straddle, Short Strangle, Iron Condor, Short Calendar |

### 2.2 By Risk Profile

| Risk Profile | Max Loss | Max Profit | Strategies |
|-------------|----------|------------|------------|
| **Defined Risk** | Limited | Limited | Vertical Spreads, Iron Condor, Butterfly, Box Spread |
| **Defined Risk, Unlimited Reward** | Limited | Unlimited | Long Call, Long Put |
| **Unlimited Risk, Defined Reward** | Unlimited | Limited | Short Call, Short Put, Covered Call |
| **Unlimited Risk, Unlimited Reward** | Unlimited | Unlimited | Short Straddle, Short Strangle |
| **Zero Cost** | Defined | Defined | Collar (zero-cost), Risk Reversal (zero-cost) |

### 2.3 By Complexity

| Level | Complexity | Strategies |
|-------|------------|------------|
| **1 — Beginner** | Low | Long Call, Long Put, Covered Call, Protective Put |
| **2 — Intermediate** | Medium | Vertical Spreads, Short Put, Short Call, Collar |
| **3 — Advanced** | High | Straddle, Strangle, Iron Condor, Butterfly, Calendar |
| **4 — Expert** | Very High | Ratio Spread, Backspread, Diagonal, Broken Wing, Jade Lizard, Box Spread |

### 2.4 By Capital Requirement

| Capital | Strategies |
|---------|------------|
| **Low** | Long Call, Long Put, Debit Spreads |
| **Medium** | Credit Spreads, Iron Condor, Butterfly |
| **High** | Short Straddle, Short Strangle, Covered Call, Naked Options |
| **Very High** | Box Spread, Conversion, Reversal (institutional) |

---

## 3. STRATEGY SELECTION FRAMEWORK

### 3.1 Decision Tree

```
START: What is your market view?
    │
    ├── BULLISH ──→ Is IV high or low?
    │                  │
    │                  ├── High IV ──→ Short Put, Bull Put Spread, Covered Call
    │                  │
    │                  └── Low IV ──→ Long Call, Bull Call Spread, Synthetic Long
    │
    ├── BEARISH ──→ Is IV high or low?
    │                  │
    │                  ├── High IV ──→ Short Call, Bear Call Spread
    │                  │
    │                  └── Low IV ──→ Long Put, Bear Put Spread, Synthetic Short
    │
    ├── NEUTRAL ──→ Is IV high or low?
    │                  │
    │                  ├── High IV ──→ Short Straddle, Iron Condor, Short Strangle
    │                  │
    │                  └── Low IV ──→ Butterfly, Calendar Spread, Long Straddle
    │
    └── VOLATILITY ──→ Do you expect IV to rise or fall?
                       │
                       ├── Rise ──→ Long Straddle, Long Strangle, Long Calendar
                       │
                       └── Fall ──→ Short Straddle, Iron Condor, Short Calendar
```

### 3.2 Strategy Selection by Market Condition

| Market Condition | IV Rank | Recommended Strategy | Rationale |
|-----------------|---------|---------------------|-----------|
| **Bullish + Low IV** | < 30% | Long Call, Bull Call Spread | Cheap premium, leverage |
| **Bullish + High IV** | > 70% | Short Put, Bull Put Spread | Collect inflated premium |
| **Bearish + Low IV** | < 30% | Long Put, Bear Put Spread | Cheap protection |
| **Bearish + High IV** | > 70% | Bear Call Spread | Collect inflated premium |
| **Neutral + Low IV** | < 30% | Long Straddle, Long Calendar | Anticipate vol increase |
| **Neutral + High IV** | > 70% | Iron Condor, Short Straddle | Sell overpriced premium |
| **Trending** | Any | Directional spreads | Defined risk, trend capture |
| **Range-Bound** | Any | Short premium strategies | Theta harvesting |
| **Expiry Week** | Any | Short premium (small size) | Rapid theta decay |
| **Pre-Earnings** | Rising | Long Straddle/Strangle | IV expansion |
| **Post-Earnings** | Crushing | Short options | IV crush capture |
| **Crisis** | > 90% | Long puts, tail hedges | Crash protection |

### 3.3 Strategy Selection by Time Horizon

| Time Horizon | Suitable Strategies | Rationale |
|-------------|-------------------|-----------|
| **0–7 Days** | Short premium, weekly options | Rapid theta decay, high gamma risk |
| **1–4 Weeks** | Vertical spreads, short strangles | Balanced theta and gamma |
| **1–3 Months** | Calendar spreads, long options | Time for thesis to play out |
| **3–12 Months** | LEAPS, long options, collars | Long-term directional view |
| **> 12 Months** | LEAPS, protective puts | Portfolio hedging, long-term investment |

---

## 4. COMPLETE STRATEGY CATALOGUE

---

### STR-001 — Long Call

| Field | Value |
|-------|-------|
| **Definition** | Purchase of a call option, giving the buyer the right to buy the underlying at the strike price. |
| **Objective** | Profit from a rise in the underlying price with limited risk. |
| **Construction** | Buy 1 Call Option |
| **Legs** | 1 leg: Long Call |
| **Payoff** | max(0, S_T − K) − Premium |
| **Maximum Profit** | Unlimited (as S_T → ∞) |
| **Maximum Loss** | Limited to premium paid |
| **Breakeven** | K + Premium |
| **Delta** | +0 to +1 (positive) |
| **Gamma** | + (positive) |
| **Theta** | − (negative — pays time decay) |
| **Vega** | + (positive — profits from rising IV) |
| **Rho** | + (small positive) |
| **Volatility Preference** | Long volatility (benefits from rising IV) |
| **Theta Behaviour** | Negative — loses value each day |
| **Margin Requirement** | None (premium paid in full) |
| **Capital Requirement** | Premium × Multiplier × Contracts |
| **Market Bias** | Bullish |
| **Best Market Condition** | Bullish trending market, low IV |
| **Worst Market Condition** | Bearish or flat market, high IV (overpay) |
| **Adjustment Techniques** | Roll down (if bullish view weakens), roll out (if more time needed), convert to spread (sell higher strike) |
| **Exit Rules** | Take profit at target, cut loss at predetermined % of premium, exit before expiry if OTM |
| **Common Mistakes** | Buying OTM options with low probability of profit, holding through theta decay, not taking profits |
| **Professional Usage** | Leveraged directional exposure, event speculation |
| **Institutional Usage** | Portfolio leverage, tail risk speculation |
| **Indian Market Considerations** | NIFTY/BANKNIFTY weekly options popular for long calls. Premium is cost. |
| **Primary Source** | MAC Ch. 3; NAT Ch. 2 |
| **Related Strategies** | STR-002 Bull Call Spread, STR-005 Covered Call |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-051 Call Option |
| **Related Formula IDs** | FRM-021, FRM-023, FRM-051 |
| **Knowledge Graph Tags** | Strategy, Directional, Bullish, Long Call |
| **AI Retrieval Keywords** | long call, buy call, call option, bullish option strategy, leveraged bullish |
| **Difficulty** | Beginner |
| **Classification** | Stable |

---

### STR-002 — Long Put

| Field | Value |
|-------|-------|
| **Definition** | Purchase of a put option, giving the buyer the right to sell the underlying at the strike price. |
| **Objective** | Profit from a fall in the underlying price with limited risk. |
| **Construction** | Buy 1 Put Option |
| **Legs** | 1 leg: Long Put |
| **Payoff** | max(0, K − S_T) − Premium |
| **Maximum Profit** | K − Premium (if S_T → 0) |
| **Maximum Loss** | Limited to premium paid |
| **Breakeven** | K − Premium |
| **Delta** | −1 to 0 (negative) |
| **Gamma** | + (positive) |
| **Theta** | − (negative — pays time decay) |
| **Vega** | + (positive — profits from rising IV) |
| **Rho** | − (small negative) |
| **Volatility Preference** | Long volatility (benefits from rising IV) |
| **Theta Behaviour** | Negative — loses value each day |
| **Margin Requirement** | None (premium paid in full) |
| **Capital Requirement** | Premium × Multiplier × Contracts |
| **Market Bias** | Bearish |
| **Best Market Condition** | Bearish trending market, low IV |
| **Worst Market Condition** | Bullish or flat market, high IV (overpay) |
| **Adjustment Techniques** | Roll up (if bearish view weakens), roll out (if more time needed), convert to spread (buy lower strike) |
| **Exit Rules** | Take profit at target, cut loss at predetermined % of premium, exit before expiry if OTM |
| **Common Mistakes** | Buying OTM puts with low probability, holding through theta decay, not hedging during crashes |
| **Professional Usage** | Bearish speculation, tail risk hedging |
| **Institutional Usage** | Portfolio crash protection, tail hedging |
| **Indian Market Considerations** | Used for hedging long NIFTY/BANKNIFTY positions. OTM puts are expensive (skew). |
| **Primary Source** | MAC Ch. 5; NAT Ch. 2 |
| **Related Strategies** | STR-004 Bear Put Spread, STR-006 Protective Put |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-052 Put Option |
| **Related Formula IDs** | FRM-022, FRM-024, FRM-052 |
| **Knowledge Graph Tags** | Strategy, Directional, Bearish, Long Put |
| **AI Retrieval Keywords** | long put, buy put, put option, bearish option strategy, crash protection |
| **Difficulty** | Beginner |
| **Classification** | Stable |

---

### STR-003 — Short Call (Naked Call)

| Field | Value |
|-------|-------|
| **Definition** | Sale of a call option without owning the underlying. Obligation to sell the underlying at the strike if assigned. |
| **Objective** | Profit from a fall or stagnation in the underlying price. Collect premium income. |
| **Construction** | Sell 1 Call Option |
| **Legs** | 1 leg: Short Call |
| **Payoff** | Premium − max(0, S_T − K) |
| **Maximum Profit** | Limited to premium received |
| **Maximum Loss** | Unlimited (as S_T → ∞) |
| **Breakeven** | K + Premium |
| **Delta** | −1 to 0 (negative) |
| **Gamma** | − (negative) |
| **Theta** | + (positive — collects time decay) |
| **Vega** | − (negative — loses from rising IV) |
| **Rho** | − (small negative) |
| **Volatility Preference** | Short volatility (benefits from falling IV) |
| **Theta Behaviour** | Positive — profits from time passage |
| **Margin Requirement** | High (naked option margin) |
| **Capital Requirement** | Margin + Premium |
| **Market Bias** | Bearish to Neutral |
| **Best Market Condition** | Bearish or flat market, high IV |
| **Worst Market Condition** | Strongly bullish market |
| **Adjustment Techniques** | Roll up (if bullish), buy back (if loss exceeds threshold), convert to spread (buy higher strike) |
| **Exit Rules** | Buy back at 50% of premium received, buy back if delta exceeds threshold, buy back before events |
| **Common Mistakes** | Underestimating upside risk, not managing during rallies, selling before events |
| **Professional Usage** | Premium collection in overvalued markets |
| **Institutional Usage** | Market making, overwriting |
| **Indian Market Considerations** | Naked short calls require high margin. Most retail brokers restrict. |
| **Primary Source** | MAC Ch. 4; NAT Ch. 2 |
| **Related Strategies** | STR-004 Bear Call Spread, STR-005 Covered Call |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-066 Option Writer, GLS-067 Naked Option |
| **Knowledge Graph Tags** | Strategy, Bearish, Short Call, Naked |
| **AI Retrieval Keywords** | short call, sell call, naked call, bearish option strategy, premium collection |
| **Difficulty** | Advanced |
| **Classification** | Stable |

---

### STR-004 — Short Put (Naked Put)

| Field | Value |
|-------|-------|
| **Definition** | Sale of a put option without a short stock position. Obligation to buy the underlying at the strike if assigned. |
| **Objective** | Profit from a rise or stagnation in the underlying price. Collect premium income. |
| **Construction** | Sell 1 Put Option |
| **Legs** | 1 leg: Short Put |
| **Payoff** | Premium − max(0, K − S_T) |
| **Maximum Profit** | Limited to premium received |
| **Maximum Loss** | K − Premium (if S_T → 0) |
| **Breakeven** | K − Premium |
| **Delta** | 0 to +1 (positive) |
| **Gamma** | − (negative) |
| **Theta** | + (positive — collects time decay) |
| **Vega** | − (negative — loses from rising IV) |
| **Rho** | + (small positive) |
| **Volatility Preference** | Short volatility (benefits from falling IV) |
| **Theta Behaviour** | Positive — profits from time passage |
| **Margin Requirement** | High (naked option margin) |
| **Capital Requirement** | Margin + Premium |
| **Market Bias** | Bullish to Neutral |
| **Best Market Condition** | Bullish or flat market, high IV |
| **Worst Market Condition** | Strongly bearish market |
| **Adjustment Techniques** | Roll down (if bearish), buy back (if loss exceeds threshold), convert to spread (buy lower strike) |
| **Exit Rules** | Buy back at 50% of premium received, buy back if delta exceeds threshold, buy back before events |
| **Common Mistakes** | Underestimating downside risk, selling puts before crashes, not managing during selloffs |
| **Professional Usage** | Premium collection, expressing bullish view with high IV |
| **Institutional Usage** | Cash-secured put for stock acquisition |
| **Indian Market Considerations** | Naked short puts require high margin. Cash-secured puts are an alternative. |
| **Primary Source** | MAC Ch. 6; NAT Ch. 2 |
| **Related Strategies** | STR-002 Bull Put Spread, STR-005 Covered Call |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-066 Option Writer, GLS-067 Naked Option |
| **Knowledge Graph Tags** | Strategy, Bullish, Short Put, Naked |
| **AI Retrieval Keywords** | short put, sell put, naked put, bullish option strategy, cash-secured put |
| **Difficulty** | Advanced |
| **Classification** | Stable |

---

### STR-005 — Covered Call

| Field | Value |
|-------|-------|
| **Definition** | Holding a long stock position and selling a call option against it. The call is "covered" by the stock. |
| **Objective** | Generate income from the stock position. Reduce cost basis. Provide partial downside protection. |
| **Construction** | Long 100 Shares + Short 1 Call Option (typically OTM) |
| **Legs** | 2 legs: Long Stock, Short Call |
| **Payoff** | (S_T − S_0) + Premium − max(0, S_T − K) |
| **Maximum Profit** | (K − S_0) + Premium (capped at strike) |
| **Maximum Loss** | S_0 − Premium (if stock goes to zero) |
| **Breakeven** | S_0 − Premium |
| **Delta** | + (less than pure stock, 0 to +1) |
| **Gamma** | − (negative) |
| **Theta** | + (positive — collects time decay) |
| **Vega** | − (negative — loses from rising IV) |
| **Rho** | + (small positive from stock) |
| **Volatility Preference** | Short volatility (benefits from falling IV) |
| **Theta Behaviour** | Positive — profits from time passage |
| **Margin Requirement** | Lower than naked call (stock covers) |
| **Capital Requirement** | Stock cost + Margin on short call |
| **Market Bias** | Bullish to Neutral |
| **Best Market Condition** | Flat to slightly rising market |
| **Worst Market Condition** | Strongly rising market (upside capped) or crashing market |
| **Adjustment Techniques** | Roll up (if stock rises), roll out (if more time needed), buy back call (if bullish), roll down (if bearish) |
| **Exit Rules** | Let call expire worthless (keep premium), buy back call at profit target, close entire position |
| **Common Mistakes** | Selling calls too close to stock price (capping upside), not rolling when stock rises significantly |
| **Professional Usage** | Income generation, portfolio enhancement |
| **Institutional Usage** | Index overwriting, large portfolio income |
| **Indian Market Considerations** | Popular among stock holders. NSE equity options allow covered calls. |
| **Primary Source** | MAC Ch. 4; NAT Ch. 2 |
| **Related Strategies** | STR-001 Long Call, STR-003 Short Call, STR-006 Protective Put, STR-008 Collar |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-068 Covered Option, GLS-084 Covered Call |
| **Knowledge Graph Tags** | Strategy, Income, Bullish, Covered Call |
| **AI Retrieval Keywords** | covered call, buy-write, stock + short call, income strategy, overwriting |
| **Difficulty** | Beginner |
| **Classification** | Stable |

---

### STR-006 — Protective Put (Married Put)

| Field | Value |
|-------|-------|
| **Definition** | Holding a long stock position and buying a put option as insurance against a decline. |
| **Objective** | Protect a long stock position against downside risk while maintaining upside potential. |
| **Construction** | Long 100 Shares + Long 1 Put Option (typically ATM or OTM) |
| **Legs** | 2 legs: Long Stock, Long Put |
| **Payoff** | (S_T − S_0) + max(0, K − S_T) − Premium |
| **Maximum Profit** | Unlimited (stock can rise without bound) |
| **Maximum Loss** | S_0 − K + Premium (limited by put strike) |
| **Breakeven** | S_0 + Premium |
| **Delta** | + (less than pure stock) |
| **Gamma** | + (positive) |
| **Theta** | − (negative — pays for insurance) |
| **Vega** | + (positive — insurance costs more in high vol) |
| **Rho** | + (small positive from stock) |
| **Volatility Preference** | Long volatility (insurance costs more in high vol) |
| **Theta Behaviour** | Negative — pays time decay for protection |
| **Margin Requirement** | None (put is paid in full) |
| **Capital Requirement** | Stock cost + Put Premium |
| **Market Bias** | Bullish (with protection) |
| **Best Market Condition** | Rising market with crash risk |
| **Worst Market Condition** | Flat market (premium wasted) |
| **Adjustment Techniques** | Roll put down (if stock falls), roll out (extend protection), sell put (if protection no longer needed) |
| **Exit Rules** | Let put expire if protection not needed, sell put if view changes |
| **Common Mistakes** | Buying puts too far OTM (inadequate protection), overpaying for protection in high IV |
| **Professional Usage** | Portfolio insurance, concentrated position hedging |
| **Institutional Usage** | Index put buying for portfolio protection |
| **Indian Market Considerations** | NIFTY/BANKNIFTY puts used for portfolio hedging. Cost of protection varies with IV. |
| **Primary Source** | MAC Ch. 17; NAT Ch. 2 |
| **Related Strategies** | STR-002 Long Put, STR-005 Covered Call, STR-008 Collar |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-085 Protective Put |
| **Knowledge Graph Tags** | Strategy, Hedging, Bullish, Protective Put |
| **AI Retrieval Keywords** | protective put, married put, portfolio insurance, stock + long put, hedging strategy |
| **Difficulty** | Beginner |
| **Classification** | Stable |

---

### STR-007 — Bull Call Spread

| Field | Value |
|-------|-------|
| **Definition** | A vertical spread consisting of a long call at a lower strike and a short call at a higher strike, same expiry. |
| **Objective** | Profit from a moderate rise in the underlying with defined risk and lower cost than a pure long call. |
| **Construction** | Buy 1 Lower Strike Call + Sell 1 Higher Strike Call (same expiry) |
| **Legs** | 2 legs: Long Call (K1), Short Call (K2); K1 < K2 |
| **Payoff** | max(0, S_T − K1) − max(0, S_T − K2) − Net Debit |
| **Maximum Profit** | (K2 − K1) − Net Debit |
| **Maximum Loss** | Net Debit Paid |
| **Breakeven** | K1 + Net Debit |
| **Delta** | + (positive, 0 to +1) |
| **Gamma** | + (positive) |
| **Theta** | − (negative, but less than long call) |
| **Vega** | + (positive, but less than long call) |
| **Rho** | + (small positive) |
| **Volatility Preference** | Slightly long volatility |
| **Theta Behaviour** | Negative — pays time decay (less than long call) |
| **Margin Requirement** | None (debit spread — max loss is premium) |
| **Capital Requirement** | Net Debit × Multiplier × Contracts |
| **Market Bias** | Bullish (moderate) |
| **Best Market Condition** | Bullish market, low to moderate IV |
| **Worst Market Condition** | Bearish or flat market |
| **Adjustment Techniques** | Roll up (if bullish), roll down (if bearish), roll out (extend time), close early for partial profit |
| **Exit Rules** | Take profit at 50% of max, cut loss at 50% of premium, let expire if ITM |
| **Common Mistakes** | Spread too narrow (low probability), spread too wide (high cost), not taking profits |
| **Professional Usage** | Defined-risk bullish exposure |
| **Institutional Usage** | Bullish views with risk limits |
| **Indian Market Considerations** | Popular on NIFTY/BANKNIFTY. Strike spacing matters (50/100 points). |
| **Primary Source** | MAC Ch. 7; NAT Ch. 10 |
| **Related Strategies** | STR-001 Long Call, STR-009 Bull Put Spread |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-070 Vertical Spread, GLS-073 Debit Spread |
| **Related Formula IDs** | FRM-039 |
| **Knowledge Graph Tags** | Strategy, Bullish, Vertical Spread, Debit |
| **AI Retrieval Keywords** | bull call spread, call vertical, debit spread, bullish spread, defined risk bullish |
| **Difficulty** | Intermediate |
| **Classification** | Stable |

---

### STR-008 — Bear Put Spread

| Field | Value |
|-------|-------|
| **Definition** | A vertical spread consisting of a long put at a higher strike and a short put at a lower strike, same expiry. |
| **Objective** | Profit from a moderate fall in the underlying with defined risk and lower cost than a pure long put. |
| **Construction** | Buy 1 Higher Strike Put + Sell 1 Lower Strike Put (same expiry) |
| **Legs** | 2 legs: Long Put (K2), Short Put (K1); K1 < K2 |
| **Payoff** | max(0, K2 − S_T) − max(0, K1 − S_T) − Net Debit |
| **Maximum Profit** | (K2 − K1) − Net Debit |
| **Maximum Loss** | Net Debit Paid |
| **Breakeven** | K2 − Net Debit |
| **Delta** | − (negative, 0 to −1) |
| **Gamma** | + (positive) |
| **Theta** | − (negative, but less than long put) |
| **Vega** | + (positive, but less than long put) |
| **Rho** | − (small negative) |
| **Volatility Preference** | Slightly long volatility |
| **Theta Behaviour** | Negative — pays time decay |
| **Margin Requirement** | None (debit spread) |
| **Capital Requirement** | Net Debit × Multiplier × Contracts |
| **Market Bias** | Bearish (moderate) |
| **Best Market Condition** | Bearish market, low to moderate IV |
| **Worst Market Condition** | Bullish or flat market |
| **Adjustment Techniques** | Roll down (if bearish), roll up (if bullish), roll out (extend time) |
| **Exit Rules** | Take profit at 50% of max, cut loss at 50% of premium |
| **Common Mistakes** | Spread too narrow, spread too wide, not taking profits |
| **Professional Usage** | Defined-risk bearish exposure |
| **Institutional Usage** | Bearish views with risk limits |
| **Indian Market Considerations** | Used for bearish views on NIFTY/BANKNIFTY with defined risk. |
| **Primary Source** | MAC Ch. 8; NAT Ch. 10 |
| **Related Strategies** | STR-002 Long Put, STR-010 Bear Call Spread |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-070 Vertical Spread, GLS-073 Debit Spread |
| **Related Formula IDs** | FRM-040 |
| **Knowledge Graph Tags** | Strategy, Bearish, Vertical Spread, Debit |
| **AI Retrieval Keywords** | bear put spread, put vertical, debit spread, bearish spread, defined risk bearish |
| **Difficulty** | Intermediate |
| **Classification** | Stable |

---

### STR-009 — Bull Put Spread

| Field | Value |
|-------|-------|
| **Definition** | A vertical credit spread consisting of a short put at a higher strike and a long put at a lower strike, same expiry. |
| **Objective** | Profit from a rise or stagnation in the underlying. Collect premium with defined risk. |
| **Construction** | Sell 1 Higher Strike Put + Buy 1 Lower Strike Put (same expiry) |
| **Legs** | 2 legs: Short Put (K2), Long Put (K1); K1 < K2 |
| **Payoff** | Net Credit − max(0, K2 − S_T) + max(0, K1 − S_T) |
| **Maximum Profit** | Net Credit Received |
| **Maximum Loss** | (K2 − K1) − Net Credit |
| **Breakeven** | K2 − Net Credit |
| **Delta** | + (positive, 0 to +1) |
| **Gamma** | − (negative) |
| **Theta** | + (positive — collects time decay) |
| **Vega** | − (negative — loses from rising IV) |
| **Rho** | + (small positive) |
| **Volatility Preference** | Short volatility (benefits from falling IV) |
| **Theta Behaviour** | Positive — profits from time passage |
| **Margin Requirement** | Spread margin (lower than naked) |
| **Capital Requirement** | Margin + Net Credit |
| **Market Bias** | Bullish to Neutral |
| **Best Market Condition** | Bullish or flat market, high IV |
| **Worst Market Condition** | Strongly bearish market |
| **Adjustment Techniques** | Roll down (if bearish), roll out (extend time), close early for partial profit |
| **Exit Rules** | Buy back at 50% of max profit, let expire worthless if OTM |
| **Common Mistakes** | Selling puts too close to the money, not managing during selloffs |
| **Professional Usage** | Premium collection with defined risk |
| **Institutional Usage** | Income generation with risk limits |
| **Indian Market Considerations** | Popular credit spread on NIFTY. Margin efficient. |
| **Primary Source** | MAC Ch. 22; NAT Ch. 10 |
| **Related Strategies** | STR-004 Short Put, STR-007 Bull Call Spread |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-070 Vertical Spread, GLS-074 Credit Spread |
| **Knowledge Graph Tags** | Strategy, Bullish, Credit Spread, Income |
| **AI Retrieval Keywords** | bull put spread, put credit spread, credit spread, bullish income, theta positive |
| **Difficulty** | Intermediate |
| **Classification** | Stable |

---

### STR-010 — Bear Call Spread

| Field | Value |
|-------|-------|
| **Definition** | A vertical credit spread consisting of a short call at a lower strike and a long call at a higher strike, same expiry. |
| **Objective** | Profit from a fall or stagnation in the underlying. Collect premium with defined risk. |
| **Construction** | Sell 1 Lower Strike Call + Buy 1 Higher Strike Call (same expiry) |
| **Legs** | 2 legs: Short Call (K1), Long Call (K2); K1 < K2 |
| **Payoff** | Net Credit − max(0, S_T − K1) + max(0, S_T − K2) |
| **Maximum Profit** | Net Credit Received |
| **Maximum Loss** | (K2 − K1) − Net Credit |
| **Breakeven** | K1 + Net Credit |
| **Delta** | − (negative, 0 to −1) |
| **Gamma** | − (negative) |
| **Theta** | + (positive — collects time decay) |
| **Vega** | − (negative — loses from rising IV) |
| **Rho** | − (small negative) |
| **Volatility Preference** | Short volatility (benefits from falling IV) |
| **Theta Behaviour** | Positive — profits from time passage |
| **Margin Requirement** | Spread margin (lower than naked) |
| **Capital Requirement** | Margin + Net Credit |
| **Market Bias** | Bearish to Neutral |
| **Best Market Condition** | Bearish or flat market, high IV |
| **Worst Market Condition** | Strongly bullish market |
| **Adjustment Techniques** | Roll up (if bullish), roll out (extend time), close early for partial profit |
| **Exit Rules** | Buy back at 50% of max profit, let expire worthless if OTM |
| **Common Mistakes** | Selling calls too close to the money, not managing during rallies |
| **Professional Usage** | Premium collection with defined risk |
| **Institutional Usage** | Bearish income generation |
| **Indian Market Considerations** | Credit spread on NIFTY/BANKNIFTY. Margin efficient. |
| **Primary Source** | MAC Ch. 22; NAT Ch. 10 |
| **Related Strategies** | STR-003 Short Call, STR-008 Bear Put Spread |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-070 Vertical Spread, GLS-074 Credit Spread |
| **Knowledge Graph Tags** | Strategy, Bearish, Credit Spread, Income |
| **AI Retrieval Keywords** | bear call spread, call credit spread, credit spread, bearish income, theta positive |
| **Difficulty** | Intermediate |
| **Classification** | Stable |

---

### STR-011 — Long Straddle

| Field | Value |
|-------|-------|
| **Definition** | Purchase of both a call and a put with the same strike price and expiration date. |
| **Objective** | Profit from a large price movement in either direction. Pure volatility play. |
| **Construction** | Buy 1 Call + Buy 1 Put (same K, same T) |
| **Legs** | 2 legs: Long Call (K), Long Put (K) |
| **Payoff** | max(0, S_T − K) + max(0, K − S_T) − Total Premium |
| **Maximum Profit** | Unlimited (if large move in either direction) |
| **Maximum Loss** | Total Premium Paid |
| **Breakeven (Upside)** | K + Total Premium |
| **Breakeven (Downside)** | K − Total Premium |
| **Delta** | ~0 (ATM, neutral at inception) |
| **Gamma** | + (high positive) |
| **Theta** | − (high negative — strong time decay) |
| **Vega** | + (high positive — strong vol sensitivity) |
| **Rho** | ~0 |
| **Volatility Preference** | Long volatility (strongly benefits from rising IV) |
| **Theta Behaviour** | Strongly negative — loses value rapidly each day |
| **Margin Requirement** | None (both legs paid in full) |
| **Capital Requirement** | Total Premium × Multiplier × Contracts |
| **Market Bias** | Neutral (directionally) |
| **Best Market Condition** | Expected large move, low IV, pre-event |
| **Worst Market Condition** | Flat market, high IV (overpay), post-event (IV crush) |
| **Adjustment Techniques** | Sell one side if direction becomes clear, roll out (extend time), close early for profit |
| **Exit Rules** | Take profit at 50% of max, cut loss at 50% of premium, close before expiry if no move |
| **Common Mistakes** | Buying before IV is already high, holding through theta decay, not taking profits |
| **Professional Usage** | Event trading, volatility speculation |
| **Institutional Usage** | Gamma trading, volatility arbitrage |
| **Indian Market Considerations** | Used for budget, RBI events. High premium cost in high IV. |
| **Primary Source** | MAC Ch. 20, 23; NAT Ch. 8 |
| **Related Strategies** | STR-012 Long Strangle, STR-013 Short Straddle |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-076 Straddle |
| **Related Formula IDs** | FRM-037 |
| **Knowledge Graph Tags** | Strategy, Volatility, Long, Straddle |
| **AI Retrieval Keywords** | long straddle, buy straddle, volatility strategy, event trading, gamma positive |
| **Difficulty** | Advanced |
| **Classification** | Stable |

---

### STR-012 — Long Strangle

| Field | Value |
|-------|-------|
| **Definition** | Purchase of an OTM call and an OTM put with the same expiration date. |
| **Objective** | Profit from a large price movement in either direction with lower premium cost than a straddle. |
| **Construction** | Buy 1 OTM Call (K_C) + Buy 1 OTM Put (K_P); K_P < K_C, same T |
| **Legs** | 2 legs: Long Call (K_C), Long Put (K_P) |
| **Payoff** | max(0, S_T − K_C) + max(0, K_P − S_T) − Total Premium |
| **Maximum Profit** | Unlimited (if large move) |
| **Maximum Loss** | Total Premium Paid |
| **Breakeven (Upside)** | K_C + Total Premium |
| **Breakeven (Downside)** | K_P − Total Premium |
| **Delta** | ~0 (if strikes are symmetric) |
| **Gamma** | + (moderate, less than straddle) |
| **Theta** | − (negative, less than straddle) |
| **Vega** | + (positive, less than straddle) |
| **Rho** | ~0 |
| **Volatility Preference** | Long volatility |
| **Theta Behaviour** | Negative — pays time decay |
| **Margin Requirement** | None (both legs paid in full) |
| **Capital Requirement** | Total Premium × Multiplier × Contracts |
| **Market Bias** | Neutral |
| **Best Market Condition** | Expected large move, low IV |
| **Worst Market Condition** | Flat market, high IV |
| **Adjustment Techniques** | Sell one side if direction becomes clear, roll strikes |
| **Exit Rules** | Take profit at target, cut loss at 50% of premium |
| **Common Mistakes** | Strikes too far OTM (low probability), not enough move to breakeven |
| **Professional Usage** | Cheaper alternative to straddle for event trading |
| **Institutional Usage** | Tail risk speculation |
| **Indian Market Considerations** | Lower premium cost than straddle. Wider breakeven points. |
| **Primary Source** | MAC Ch. 23; NAT Ch. 8 |
| **Related Strategies** | STR-011 Long Straddle, STR-014 Short Strangle |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-077 Strangle |
| **Related Formula IDs** | FRM-038 |
| **Knowledge Graph Tags** | Strategy, Volatility, Long, Strangle |
| **AI Retrieval Keywords** | long strangle, buy strangle, OTM call + OTM put, volatility strategy, cheap straddle |
| **Difficulty** | Advanced |
| **Classification** | Stable |

---

### STR-013 — Short Straddle

| Field | Value |
|-------|-------|
| **Definition** | Sale of both a call and a put with the same strike price and expiration date. |
| **Objective** | Profit from the underlying staying near the strike price. Collect premium from time decay and volatility contraction. |
| **Construction** | Sell 1 Call + Sell 1 Put (same K, same T) |
| **Legs** | 2 legs: Short Call (K), Short Put (K) |
| **Payoff** | Total Premium − max(0, S_T − K) − max(0, K − S_T) |
| **Maximum Profit** | Total Premium Received |
| **Maximum Loss** | Unlimited (if large move in either direction) |
| **Breakeven (Upside)** | K + Total Premium |
| **Breakeven (Downside)** | K − Total Premium |
| **Delta** | ~0 (ATM, neutral at inception) |
| **Gamma** | − (high negative) |
| **Theta** | + (high positive — strong time decay collection) |
| **Vega** | − (high negative — strong loss from rising IV) |
| **Rho** | ~0 |
| **Volatility Preference** | Short volatility (strongly benefits from falling IV) |
| **Theta Behaviour** | Strongly positive — profits rapidly from time passage |
| **Margin Requirement** | Very high (two naked options) |
| **Capital Requirement** | Margin + Premium |
| **Market Bias** | Neutral |
| **Best Market Condition** | Flat market, high IV, post-event |
| **Worst Market Condition** | Any large move, rising IV |
| **Adjustment Techniques** | Roll untested side, buy back one side if direction becomes clear, roll out |
| **Exit Rules** | Buy back at 50% of max profit, close if breakeven approached, close before events |
| **Common Mistakes** | Selling before events, not managing during large moves, underestimating tail risk |
| **Professional Usage** | Premium collection in range-bound markets |
| **Institutional Usage** | Volatility premium capture |
| **Indian Market Considerations** | Very high margin. Most retail brokers restrict. Used by institutions. |
| **Primary Source** | MAC Ch. 20; NAT Ch. 8 |
| **Related Strategies** | STR-011 Long Straddle, STR-014 Short Strangle, STR-015 Iron Condor |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-076 Straddle |
| **Knowledge Graph Tags** | Strategy, Volatility, Short, Straddle |
| **AI Retrieval Keywords** | short straddle, sell straddle, neutral strategy, theta positive, premium collection |
| **Difficulty** | Advanced |
| **Classification** | Stable |

---

### STR-014 — Short Strangle

| Field | Value |
|-------|-------|
| **Definition** | Sale of an OTM call and an OTM put with the same expiration date. |
| **Objective** | Profit from the underlying staying within a range. Collect premium with wider break-even points than a short straddle. |
| **Construction** | Sell 1 OTM Call (K_C) + Sell 1 OTM Put (K_P); K_P < K_C, same T |
| **Legs** | 2 legs: Short Call (K_C), Short Put (K_P) |
| **Payoff** | Total Premium − max(0, S_T − K_C) − max(0, K_P − S_T) |
| **Maximum Profit** | Total Premium Received |
| **Maximum Loss** | Unlimited (if large move beyond breakeven) |
| **Breakeven (Upside)** | K_C + Total Premium |
| **Breakeven (Downside)** | K_P − Total Premium |
| **Delta** | ~0 (if strikes are symmetric) |
| **Gamma** | − (moderate negative) |
| **Theta** | + (positive, less than short straddle) |
| **Vega** | − (negative, less than short straddle) |
| **Rho** | ~0 |
| **Volatility Preference** | Short volatility |
| **Theta Behaviour** | Positive — collects time decay |
| **Margin Requirement** | High (two naked options) |
| **Capital Requirement** | Margin + Premium |
| **Market Bias** | Neutral |
| **Best Market Condition** | Range-bound market, high IV |
| **Worst Market Condition** | Trending market, rising IV |
| **Adjustment Techniques** | Roll untested side, add wings (convert to iron condor), close early |
| **Exit Rules** | Buy back at 50% of max profit, close if breakeven approached |
| **Common Mistakes** | Strikes too close (high risk), too far (low premium), not managing during trends |
| **Professional Usage** | Premium collection with wider safety zone |
| **Institutional Usage** | Volatility premium capture |
| **Indian Market Considerations** | Popular on NIFTY/BANKNIFTY. Wider strikes reduce margin vs straddle. |
| **Primary Source** | MAC Ch. 23; NAT Ch. 8 |
| **Related Strategies** | STR-012 Long Strangle, STR-013 Short Straddle, STR-015 Iron Condor |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-077 Strangle |
| **Knowledge Graph Tags** | Strategy, Volatility, Short, Strangle |
| **AI Retrieval Keywords** | short strangle, sell strangle, neutral strategy, theta positive, premium collection, defined range |
| **Difficulty** | Advanced |
| **Classification** | Stable |

---

### STR-015 — Iron Condor

| Field | Value |
|-------|-------|
| **Definition** | A four-leg credit spread consisting of a bear call spread (higher strikes) and a bull put spread (lower strikes), all with the same expiration. |
| **Objective** | Profit from the underlying staying within a defined range. Defined-risk, non-directional volatility strategy. |
| **Construction** | Sell OTM Put (K1) + Buy Further OTM Put (K2) + Sell OTM Call (K3) + Buy Further OTM Call (K4); K1 < K2 < K3 < K4 |
| **Legs** | 4 legs: Short Put (K1), Long Put (K2), Short Call (K3), Long Call (K4) |
| **Payoff** | Net Credit − Put Spread Loss − Call Spread Loss |
| **Maximum Profit** | Net Credit Received |
| **Maximum Loss** | Spread Width − Net Credit (either side) |
| **Breakeven (Lower)** | K1 + Net Credit |
| **Breakeven (Upper)** | K4 − Net Credit |
| **Delta** | ~0 (neutral) |
| **Gamma** | − (low negative) |
| **Theta** | + (positive — collects time decay) |
| **Vega** | − (negative — loses from rising IV) |
| **Rho** | ~0 |
| **Volatility Preference** | Short volatility |
| **Theta Behaviour** | Positive — steady time decay collection |
| **Margin Requirement** | Spread margin (defined risk) |
| **Capital Requirement** | Margin + Net Credit |
| **Market Bias** | Neutral |
| **Best Market Condition** | Range-bound market, high IV |
| **Worst Market Condition** | Trending market, IV expansion |
| **Adjustment Techniques** | Roll untested side, adjust strikes, close early for partial profit |
| **Exit Rules** | Buy back at 50% of max profit, close if breakeven approached, let expire worthless |
| **Common Mistakes** | Wings too narrow (low probability), wings too wide (high risk), not managing during trends |
| **Professional Usage** | Most popular retail premium collection strategy |
| **Institutional Usage** | Volatility premium capture with defined risk |
| **Indian Market Considerations** | Very popular on NIFTY/BANKNIFTY. Margin efficient. Strike selection critical. |
| **Primary Source** | MAC Ch. 23; NAT Ch. 8 |
| **Related Strategies** | STR-014 Short Strangle, STR-016 Iron Butterfly |
| **Related Greeks** | GRK-001 Delta, GRK-002 Gamma, GRK-003 Vega, GRK-004 Theta |
| **Related Glossary IDs** | GLS-079 Iron Condor |
| **Knowledge Graph Tags** | Strategy, Neutral, Credit Spread, Iron Condor |
| **AI Retrieval Keywords** | iron condor, IC, credit spread, neutral strategy, theta positive, defined risk, range-bound |
| **Difficulty** | Advanced |
| **Classification** | Stable |

---

### STR-016 — Iron Butterfly

| Field | Value |
|-------|-------|
| **Definition** | A four-leg credit spread combining a bear call spread and a bull put spread at the same middle strike. |
| **Objective** | Profit from the underlying being exactly at the middle strike at expiration. Higher premium than iron condor but narrower profit zone. |
| **Construction** | Sell ATM Put + Buy OTM Put + Sell ATM Call + Buy OTM Call (all same expiry) |
| **Legs** | 4 legs: Short Put (K), Long Put (K−W), Short Call (K), Long Call (K+W) |
| **Maximum Profit** | Net Credit Received |
| **Maximum Loss** | Wing Width − Net Credit |
| **Breakeven (Lower)** | K − Net Credit |
| **Breakeven (Upper)** | K + Net Credit |
| **Delta** | ~0 |
| **Gamma** | − (negative) |
| **Theta** | + (positive) |
| **Vega** | − (negative) |
| **Volatility Preference** | Short volatility |
| **Best Market Condition** | Very range-bound, high IV |
| **Related Strategies** | STR-015 Iron Condor, STR-017 Butterfly Spread |
| **Primary Source** | MAC Ch. 10; NAT Ch. 8 |
| **Classification** | Stable |

---

### STR-017 — Butterfly Spread

| Field | Value |
|-------|-------|
| **Definition** | A limited-risk, limited-reward position constructed from three strikes: buy 1 lower, sell 2 middle, buy 1 higher (all same type, same expiry). |
| **Objective** | Profit from the underlying being at the middle strike at expiration. Low cost, defined risk. |
| **Construction** | Buy 1 K1 Call + Sell 2 K2 Calls + Buy 1 K3 Call (K1 < K2 < K3, equal spacing) |
| **Legs** | 3 legs: Long (K1), Short ×2 (K2), Long (K3) |
| **Maximum Profit** | (K2 − K1) − Net Debit |
| **Maximum Loss** | Net Debit Paid |
| **Breakeven (Lower)** | K1 + Net Debit |
| **Breakeven (Upper)** | K3 − Net Debit |
| **Delta** | ~0 (near K2) |
| **Gamma** | ~0 (low) |
| **Theta** | + (positive near K2) |
| **Vega** | − (negative) |
| **Volatility Preference** | Short volatility (near K2) |
| **Best Market Condition** | Low volatility, price at middle strike |
| **Related Strategies** | STR-016 Iron Butterfly, STR-018 Broken Wing Butterfly |
| **Primary Source** | MAC Ch. 10; NAT Ch. 8 |
| **Classification** | Stable |

---

### STR-018 — Broken Wing Butterfly

| Field | Value |
|-------|-------|
| **Definition** | A butterfly spread with unequal wing spacing, creating an asymmetric risk/reward profile. |
| **Objective** | Create a directional bias within a butterfly structure. Lower cost on one side. |
| **Construction** | Similar to butterfly but with unequal strike spacing |
| **Maximum Profit** | Varies (asymmetric) |
| **Maximum Loss** | Larger on one side than the other |
| **Best Market Condition** | Directional bias with defined risk |
| **Related Strategies** | STR-017 Butterfly Spread |
| **Primary Source** | MAC Ch. 10 |
| **Classification** | Stable |

---

### STR-019 — Calendar Spread (Time Spread)

| Field | Value |
|-------|-------|
| **Definition** | An option spread involving options of the same type (calls or puts) with the same strike price but different expiration dates. |
| **Objective** | Profit from the differential time decay between near-term and longer-term options. Express a view on volatility term structure. |
| **Construction** | Buy 1 Back-Month Option + Sell 1 Front-Month Option (same strike, same type) |
| **Legs** | 2 legs: Short Front-Month, Long Back-Month |
| **Maximum Profit** | Limited (occurs when underlying is at strike at front-month expiry) |
| **Maximum Loss** | Net Debit Paid |
| **Delta** | ~0 (if ATM) |
| **Gamma** | Complex (short-term gamma dominates) |
| **Theta** | Complex (short-term theta positive, long-term theta negative) |
| **Vega** | + (net long vega — back-month has higher vega) |
| **Volatility Preference** | Long volatility (net) |
| **Best Market Condition** | Stable prices, normal term structure |
| **Related Strategies** | STR-020 Diagonal Spread |
| **Primary Source** | MAC Ch. 11; NAT Ch. 8 |
| **Classification** | Stable |

---

### STR-020 — Diagonal Spread

| Field | Value |
|-------|-------|
| **Definition** | An option spread involving options of the same type with different strike prices and different expiration dates. |
| **Objective** | Combines features of vertical and calendar spreads. Express both directional and volatility views. |
| **Construction** | Buy 1 Back-Month Option (K1) + Sell 1 Front-Month Option (K2); K1 ≠ K2 |
| **Legs** | 2 legs: Short Front-Month, Long Back-Month (different strikes) |
| **Maximum Profit** | Limited |
| **Maximum Loss** | Net Debit Paid |
| **Delta** | ± (depends on strike selection) |
| **Gamma** | Complex |
| **Theta** | Complex |
| **Vega** | + (net long vega) |
| **Volatility Preference** | Long volatility |
| **Best Market Condition** | Directional view with time |
| **Related Strategies** | STR-019 Calendar Spread |
| **Primary Source** | MAC Ch. 11; NAT Ch. 8 |
| **Classification** | Stable |

---

### STR-021 — Ratio Spread

| Field | Value |
|-------|-------|
| **Definition** | An option spread where the number of options sold exceeds the number bought, creating an unbalanced position. |
| **Objective** | Reduce cost or create a specific risk/reward profile. Express a view on limited movement. |
| **Construction** | Buy 1 ATM Option + Sell 2 OTM Options (same type, same expiry) |
| **Legs** | 3 legs: Long 1, Short 2 |
| **Maximum Profit** | Limited (occurs at short strike) |
| **Maximum Loss** | Unlimited on one side (if underlying moves beyond short strikes) |
| **Delta** | ± (depends on strikes) |
| **Gamma** | − (net short gamma) |
| **Theta** | + (net positive theta) |
| **Vega** | − (net short vega) |
| **Volatility Preference** | Short volatility |
| **Best Market Condition** | Limited movement, high IV |
| **Related Strategies** | STR-022 Backspread |
| **Primary Source** | MAC Ch. 10; NAT Ch. 8 |
| **Classification** | Stable |

---

### STR-022 — Backspread (Ratio Backspread)

| Field | Value |
|-------|-------|
| **Definition** | An option spread where the number of options bought exceeds the number sold. The opposite of a ratio spread. |
| **Objective** | Profit from a large move in the underlying with limited risk. |
| **Construction** | Sell 1 ATM Option + Buy 2 OTM Options (same type, same expiry) |
| **Legs** | 3 legs: Short 1, Long 2 |
| **Maximum Profit** | Unlimited (if large move in the direction of the long options) |
| **Maximum Loss** | Limited (occurs at short strike) |
| **Delta** | ± (depends on strikes) |
| **Gamma** | + (net long gamma) |
| **Theta** | − (net negative theta) |
| **Vega** | + (net long vega) |
| **Volatility Preference** | Long volatility |
| **Best Market Condition** | Large directional move, low IV |
| **Related Strategies** | STR-021 Ratio Spread |
| **Primary Source** | MAC Ch. 10; NAT Ch. 8 |
| **Classification** | Stable |

---

### STR-023 — Collar

| Field | Value |
|-------|-------|
| **Definition** | A position consisting of a long stock position, a long protective put, and a short covered call. |
| **Objective** | Protect a long stock position against downside risk while capping upside, often at zero cost. |
| **Construction** | Long Stock + Long Put (K_P) + Short Call (K_C); K_P < S < K_C |
| **Legs** | 3 legs: Long Stock, Long Put, Short Call |
| **Maximum Profit** | (K_C − S_0) − Net Premium (capped) |
| **Maximum Loss** | (S_0 − K_P) + Net Premium (limited) |
| **Breakeven** | S_0 + Net Premium |
| **Delta** | + (reduced from pure stock) |
| **Gamma** | + (from put) |
| **Theta** | + (net positive if call premium > put premium) |
| **Vega** | ± (depends on strikes) |
| **Volatility Preference** | Neutral to short volatility |
| **Best Market Condition** | Moderate movement, hedging |
| **Related Strategies** | STR-005 Covered Call, STR-006 Protective Put, STR-024 Fence |
| **Primary Source** | MAC Ch. 17; NAT Ch. 2 |
| **Classification** | Stable |

---

### STR-024 — Fence

| Field | Value |
|-------|-------|
| **Definition** | Similar to a collar but using options only (no stock). A put spread combined with a call spread. |
| **Objective** | Create a defined-range position with limited risk and limited reward. |
| **Construction** | Long Put (K1) + Short Put (K2) + Short Call (K3) + Long Call (K4) |
| **Related Strategies** | STR-023 Collar |
| **Primary Source** | MAC Ch. 17 |
| **Classification** | Stable |

---

### STR-025 — Synthetic Long Stock

| Field | Value |
|-------|-------|
| **Definition** | A position created by buying a call and selling a put with the same strike price and expiration date. |
| **Objective** | Replicate the payoff of a long stock position with less capital. |
| **Construction** | Long Call + Short Put (same K, same T) |
| **Payoff** | (S_T − K) (similar to long stock) |
| **Delta** | ~+1 |
| **Gamma** | ~0 (net) |
| **Theta** | ~0 (net) |
| **Vega** | ~0 (net) |
| **Best Market Condition** | Bullish, when stock borrowing is difficult |
| **Related Strategies** | STR-026 Synthetic Short Stock |
| **Primary Source** | MAC Ch. 21; NAT Ch. 11 |
| **Classification** | Stable |

---

### STR-026 — Synthetic Short Stock

| Field | Value |
|-------|-------|
| **Definition** | A position created by selling a call and buying a put with the same strike price and expiration date. |
| **Objective** | Replicate the payoff of a short stock position. |
| **Construction** | Short Call + Long Put (same K, same T) |
| **Payoff** | (K − S_T) (similar to short stock) |
| **Delta** | ~−1 |
| **Best Market Condition** | Bearish, when stock borrowing is difficult |
| **Related Strategies** | STR-025 Synthetic Long Stock |
| **Primary Source** | MAC Ch. 21; NAT Ch. 11 |
| **Classification** | Stable |

---

### STR-027 — Conversion

| Field | Value |
|-------|-------|
| **Definition** | An arbitrage position that exploits violations of put-call parity. Short stock + short call + long put. |
| **Objective** | Capture risk-free profit when put-call parity is violated. |
| **Construction** | Short Stock + Short Call + Long Put (same K, same T) |
| **Risk** | Risk-free (if executed at arbitrage price) |
| **Best Market Condition** | Mispricing in put-call parity |
| **Related Strategies** | STR-028 Reversal, STR-029 Box Spread |
| **Primary Source** | MAC Ch. 27; NAT Ch. 11 |
| **Classification** | Stable |

---

### STR-028 — Reversal

| Field | Value |
|-------|-------|
| **Definition** | An arbitrage position that exploits violations of put-call parity. Long stock + long call + short put. |
| **Objective** | Capture risk-free profit when put-call parity is violated. |
| **Construction** | Long Stock + Long Call + Short Put (same K, same T) |
| **Risk** | Risk-free (if executed at arbitrage price) |
| **Related Strategies** | STR-027 Conversion, STR-029 Box Spread |
| **Primary Source** | MAC Ch. 27; NAT Ch. 11 |
| **Classification** | Stable |

---

### STR-029 — Box Spread

| Field | Value |
|-------|-------|
| **Definition** | A four-leg arbitrage position combining a bull call spread and a bear put spread with the same two strikes. |
| **Objective** | Create a synthetic risk-free position to exploit pricing inefficiencies. |
| **Construction** | Buy K1 Call + Sell K2 Call + Buy K2 Put + Sell K1 Put |
| **Risk** | Risk-free (theoretically) |
| **Best Market Condition** | Mispricing in option combinations |
| **Related Strategies** | STR-027 Conversion, STR-028 Reversal |
| **Primary Source** | MAC Ch. 27; NAT Ch. 11 |
| **Classification** | Stable |

---

### STR-030 — Risk Reversal

| Field | Value |
|-------|-------|
| **Definition** | A position consisting of a long OTM call and a short OTM put (bullish) or vice versa (bearish). |
| **Objective** | Create synthetic directional exposure, often at zero or low cost. |
| **Construction** | Bullish: Long OTM Call + Short OTM Put; Bearish: Short OTM Call + Long OTM Put |
| **Delta** | ± (depends on strikes) |
| **Best Market Condition** | Directional view with favorable skew |
| **Related Strategies** | STR-025 Synthetic Long Stock, STR-023 Collar |
| **Primary Source** | MAC Ch. 21; NAT Ch. 11 |
| **Classification** | Stable |

---

### STR-031 — Jade Lizard

| Field | Value |
|-------|-------|
| **Definition** | A three-leg credit spread consisting of a short put, a short call, and a long call at a higher strike (bull put spread + short call). |
| **Objective** | Collect premium with defined risk on one side and undefined risk on the other. |
| **Construction** | Sell Put (K1) + Sell Call (K2) + Buy Call (K3); K1 < K2 < K3 |
| **Maximum Profit** | Net Credit Received |
| **Maximum Loss** | Unlimited on upside (if no long call) or defined |
| **Best Market Condition** | Bullish to neutral, high IV |
| **Related Strategies** | STR-015 Iron Condor |
| **Primary Source** | OCC Strategy Library |
| **Classification** | Stable |

---

### STR-032 — Christmas Tree

| Field | Value |
|-------|-------|
| **Definition** | A multi-leg spread with three or more strikes, creating a step-like payoff profile. |
| **Objective** | Create a customized risk/reward profile with multiple profit zones. |
| **Construction** | Varies (multiple strikes, same expiry) |
| **Best Market Condition** | Specific price target views |
| **Primary Source** | MAC Ch. 10 |
| **Classification** | Stable |

---

## 5. STRATEGY COMPARISON MATRIX

| Strategy | Bias | IV Pref | Theta | Vega | Delta | Gamma | Max Profit | Max Loss | Margin | Complexity |
|----------|------|---------|-------|------|-------|-------|------------|----------|--------|------------|
| Long Call | Bullish | Long | − | + | + | + | Unlimited | Premium | None | Beginner |
| Long Put | Bearish | Long | − | + | − | + | K−Premium | Premium | None | Beginner |
| Short Call | Bearish | Short | + | − | − | − | Premium | Unlimited | High | Advanced |
| Short Put | Bullish | Short | + | − | + | − | Premium | K−Premium | High | Advanced |
| Covered Call | Bullish | Short | + | − | + | − | K−S+Prem | S−Prem | Low | Beginner |
| Protective Put | Bullish | Long | − | + | + | + | Unlimited | S−K+Prem | None | Beginner |
| Bull Call Spread | Bullish | Neutral | − | + | + | + | Spread−Debit | Debit | None | Intermediate |
| Bear Put Spread | Bearish | Neutral | − | + | − | + | Spread−Debit | Debit | None | Intermediate |
| Bull Put Spread | Bullish | Short | + | − | + | − | Credit | Spread−Credit | Low | Intermediate |
| Bear Call Spread | Bearish | Short | + | − | − | − | Credit | Spread−Credit | Low | Intermediate |
| Long Straddle | Neutral | Long | −− | ++ | ~0 | ++ | Unlimited | Premium | None | Advanced |
| Short Straddle | Neutral | Short | ++ | −− | ~0 | −− | Premium | Unlimited | High | Advanced |
| Long Strangle | Neutral | Long | − | + | ~0 | + | Unlimited | Premium | None | Advanced |
| Short Strangle | Neutral | Short | + | − | ~0 | − | Premium | Unlimited | High | Advanced |
| Iron Condor | Neutral | Short | + | − | ~0 | − | Credit | Spread−Credit | Low | Advanced |
| Iron Butterfly | Neutral | Short | + | − | ~0 | − | Credit | Wing−Credit | Low | Advanced |
| Butterfly | Neutral | Short | + | − | ~0 | ~0 | Spread−Debit | Debit | None | Advanced |
| Calendar | Neutral | Long | ± | + | ~0 | ± | Limited | Debit | None | Advanced |
| Ratio Spread | Neutral | Short | + | − | ± | − | Limited | Unlimited | Low | Expert |
| Backspread | Directional | Long | − | + | ± | + | Unlimited | Limited | None | Expert |
| Collar | Bullish | Neutral | ± | ± | + | + | Capped | Capped | Low | Intermediate |
| Synthetic Long | Bullish | Neutral | ~0 | ~0 | + | ~0 | Unlimited | K | High | Advanced |
| Conversion | Neutral | N/A | N/A | N/A | ~0 | N/A | Fixed | Fixed | High | Expert |
| Box Spread | Neutral | N/A | N/A | N/A | ~0 | N/A | Fixed | Fixed | High | Expert |
| Risk Reversal | Directional | Neutral | ± | ± | ± | ± | Unlimited | Unlimited | High | Advanced |

---

## 6. STRATEGY SELECTION MATRIX

### 6.1 By Market Condition and IV

| Market Condition | IV Rank | Recommended Strategy | Confidence |
|-----------------|---------|---------------------|------------|
| **Bullish + Low IV** | < 30% | Long Call, Bull Call Spread | High |
| **Bullish + Moderate IV** | 30–70% | Bull Call Spread, Bull Put Spread | High |
| **Bullish + High IV** | > 70% | Short Put, Bull Put Spread | High |
| **Bearish + Low IV** | < 30% | Long Put, Bear Put Spread | High |
| **Bearish + Moderate IV** | 30–70% | Bear Put Spread, Bear Call Spread | High |
| **Bearish + High IV** | > 70% | Bear Call Spread | High |
| **Neutral + Low IV** | < 30% | Long Straddle, Long Calendar | Medium |
| **Neutral + Moderate IV** | 30–70% | Butterfly, Iron Butterfly | Medium |
| **Neutral + High IV** | > 70% | Iron Condor, Short Strangle | High |
| **Trending + Any IV** | Any | Directional spreads | High |
| **Range-Bound + Any IV** | Any | Short premium strategies | High |
| **Expiry Week** | Any | Short premium (small size) | Medium |
| **Pre-Earnings** | Rising | Long Straddle/Strangle | Medium |
| **Post-Earnings** | Crushing | Short options, credit spreads | High |
| **Crisis** | > 90% | Long puts, tail hedges | High |

### 6.2 By Risk Tolerance

| Risk Tolerance | Strategies |
|---------------|------------|
| **Conservative** | Covered Call, Protective Put, Bull Put Spread, Bear Call Spread, Iron Condor |
| **Moderate** | Bull Call Spread, Bear Put Spread, Collar, Calendar Spread |
| **Aggressive** | Long Call, Long Put, Short Straddle, Short Strangle |
| **Speculative** | Long Straddle, Long Strangle, Ratio Spread, Backspread |

### 6.3 By Capital Available

| Capital | Strategies |
|---------|------------|
| **Low (< ₹50,000)** | Long Call, Long Put, Bull Call Spread, Bear Put Spread, Butterfly |
| **Medium (₹50K–₹5L)** | Bull Put Spread, Bear Call Spread, Iron Condor, Calendar Spread |
| **High (₹5L–₹50L)** | Covered Call, Collar, Short Straddle, Short Strangle |
| **Institutional (> ₹50L)** | All strategies, box spreads, conversions |

---

## 7. GREEKS VS STRATEGY MATRIX

| Strategy | Delta | Gamma | Theta | Vega | Rho |
|----------|-------|-------|-------|------|-----|
| Long Call | +0 to +1 | + | − | + | + |
| Long Put | −1 to 0 | + | − | + | − |
| Short Call | −1 to 0 | − | + | − | − |
| Short Put | 0 to +1 | − | + | − | + |
| Covered Call | 0 to +1 | − | + | − | + |
| Protective Put | 0 to +1 | + | − | + | + |
| Bull Call Spread | 0 to +1 | + | − | + | + |
| Bear Put Spread | −1 to 0 | + | − | + | − |
| Bull Put Spread | 0 to +1 | − | + | − | + |
| Bear Call Spread | −1 to 0 | − | + | − | − |
| Long Straddle | ~0 | ++ | −− | ++ | ~0 |
| Short Straddle | ~0 | −− | ++ | −− | ~0 |
| Long Strangle | ~0 | + | − | + | ~0 |
| Short Strangle | ~0 | − | + | − | ~0 |
| Iron Condor | ~0 | − | + | − | ~0 |
| Iron Butterfly | ~0 | − | + | − | ~0 |
| Butterfly | ~0 | ~0 | + | − | ~0 |
| Calendar Spread | ~0 | ± | ± | + | ~0 |
| Ratio Spread | ± | − | + | − | ~0 |
| Backspread | ± | + | − | + | ~0 |
| Collar | + | + | ± | ± | + |
| Synthetic Long | +1 | ~0 | ~0 | ~0 | ~0 |
| Conversion | ~0 | ~0 | ~0 | ~0 | ~0 |
| Box Spread | ~0 | ~0 | ~0 | ~0 | ~0 |
| Risk Reversal | ± | ~0 | ± | ± | ~0 |

---

## 8. VOLATILITY VS STRATEGY MATRIX

### 8.1 Strategy Suitability by Volatility Environment

| Environment | Best Strategies | Avoid |
|-------------|----------------|-------|
| **Low IV (Rank < 20%)** | Long Straddle, Long Strangle, Long Call, Long Put, Backspread | Short premium strategies |
| **Normal IV (20–70%)** | Vertical spreads, Iron Condor, Butterfly | Extreme strategies |
| **High IV (70–90%)** | Short Straddle, Short Strangle, Iron Condor, Credit Spreads | Long premium strategies |
| **Extreme IV (> 90%)** | Long puts, tail hedges, mean reversion | Any short premium |
| **IV Rising** | Long options, long vega | Short options, short vega |
| **IV Falling** | Short options, credit spreads | Long options, debit spreads |
| **IV Crush (Post-Event)** | Short straddle, iron condor | Long straddle, long strangle |
| **Steep Skew** | Put credit spreads, risk reversals | Put debit spreads |
| **Flat Skew** | Balanced strategies | Skew-specific trades |
| **Normal Term Structure** | Calendar spreads (long) | Short calendar |
| **Inverted Term Structure** | Short calendar, short front-month | Long calendar |

### 8.2 IV Rank Decision Table

| IV Rank | Interpretation | Strategy Bias |
|---------|---------------|---------------|
| 0–20% | Very low — options are cheap | Favor long premium, long vega |
| 20–40% | Low — options are below average | Slightly favor long premium |
| 40–60% | Moderate — options are fairly priced | Neutral, balanced strategies |
| 60–80% | High — options are above average | Slightly favor short premium |
| 80–95% | Very high — options are expensive | Favor short premium, short vega |
| 95–100% | Extreme — options are very expensive | Strongly favor short premium, tail hedges |

---

## 9. STRATEGY ADJUSTMENT FRAMEWORK

### 9.1 Rolling

| Adjustment | Description | When to Use |
|------------|-------------|-------------|
| **Roll Up** | Close current position, open same structure at higher strike | Bullish view, stock approaching short strike |
| **Roll Down** | Close current position, open same structure at lower strike | Bearish view, stock approaching short strike |
| **Roll Out** | Close current position, open same structure with later expiry | Need more time for thesis to play out |
| **Roll Up and Out** | Higher strike + later expiry | Bullish + need more time |
| **Roll Down and Out** | Lower strike + later expiry | Bearish + need more time |

### 9.2 Scaling

| Technique | Description |
|-----------|-------------|
| **Scale In** | Enter position in multiple tranches to average entry price |
| **Scale Out** | Close portion of position at profit targets |
| **Add to Winners** | Increase size of profitable positions |
| **Cut Losers** | Reduce or close losing positions |

### 9.3 Hedging

| Hedge Type | Description |
|------------|-------------|
| **Delta Hedge** | Add underlying to neutralize delta exposure |
| **Gamma Hedge** | Add options to adjust gamma exposure |
| **Vega Hedge** | Add options with opposite vega |
| **Tail Hedge** | Buy OTM puts for crash protection |

### 9.4 Repair Strategies

| Situation | Repair Action |
|-----------|---------------|
| **Long Call is losing** | Roll down strike, sell higher strike (convert to spread) |
| **Short Call is losing** | Roll up strike, buy back if necessary |
| **Short Put is losing** | Roll down strike, buy back if necessary |
| **Straddle/Strangle losing** | Close one side, let the other run |
| **Iron Condor threatened** | Roll untested side, adjust strikes |

---

## 10. RISK MANAGEMENT

### 10.1 Position Sizing

| Method | Formula | Application |
|--------|---------|-------------|
| **Fixed Fractional** | Risk % of account per trade | Standard approach |
| **Kelly-Based** | f* = (bp − q)/b | Optimal growth |
| **Volatility-Adjusted** | Reduce size in high IV | Regime-aware sizing |
| **Delta-Based** | Max delta exposure per trade | Directional risk control |
| **Vega-Based** | Max vega exposure per trade | Volatility risk control |

### 10.2 Maximum Risk Guidelines

| Account Size | Max Risk Per Trade | Max Portfolio Risk |
|-------------|-------------------|-------------------|
| < ₹5L | 1–2% | 10–15% |
| ₹5L–₹50L | 0.5–1% | 8–12% |
| ₹50L–₹5Cr | 0.25–0.5% | 5–10% |
| > ₹5Cr | 0.1–0.25% | 3–8% |

### 10.3 Specific Risks by Strategy

| Strategy | Primary Risk | Secondary Risk |
|----------|-------------|----------------|
| **Long Call/Put** | Theta decay | IV crush |
| **Short Call/Put** | Unlimited loss | Gap risk |
| **Covered Call** | Opportunity cost | Stock decline |
| **Protective Put** | Premium cost | Overpaying for protection |
| **Vertical Spreads** | Max loss limited | Directional wrong |
| **Straddle/Strangle** | Theta decay (long) | Unlimited loss (short) |
| **Iron Condor** | Tail risk | IV expansion |
| **Calendar Spread** | Term structure change | IV change |
| **Ratio Spread** | Unlimited loss on one side | Gamma risk |
| **Conversion/Reversal** | Pin risk | Early assignment |

---

## 11. INSTITUTIONAL STRATEGY FRAMEWORK

### 11.1 Market Makers

| Strategy | Usage |
|----------|-------|
| **Delta Hedging** | Core risk management |
| **Gamma Scalping** | Profit from volatility |
| **Spread Capture** | Earn bid-ask spread |
| **Inventory Management** | Balance risk across strikes/expiries |

### 11.2 Prop Trading Firms

| Strategy | Usage |
|----------|-------|
| **Volatility Arbitrage** | Trade IV vs RV |
| **Skew Trading** | Trade skew changes |
| **Dispersion Trading** | Trade index vs single stock vol |
| **Event Trading** | Earnings, macro events |

### 11.3 Hedge Funds

| Strategy | Usage |
|----------|-------|
| **Tail Risk Hedging** | Buy OTM puts for crash protection |
| **Variance Premium Capture** | Systematic short volatility |
| **Relative Value** | Mispricing across related assets |
| **Risk Parity** | Volatility-targeted allocation |

### 11.4 Asset Managers

| Strategy | Usage |
|----------|-------|
| **Covered Call Overwriting** | Enhance portfolio yield |
| **Protective Put Buying** | Portfolio insurance |
| **Collar Strategies** | Hedge concentrated positions |
| **Volatility Targeting** | Risk-budgeted exposure |

---

## 12. DECISION ENGINE RULES

### 12.1 Directional Rules (30+)

| Rule ID | Condition | Action | Confidence |
|---------|-----------|--------|------------|
| DEC-001 | IF Bullish AND Low IV AND Short Time Horizon THEN Long Call | 0.8 |
| DEC-002 | IF Bullish AND Low IV AND Medium Time Horizon THEN Bull Call Spread | 0.85 |
| DEC-003 | IF Bullish AND Low IV AND Long Time Horizon THEN Long Call (LEAPS) | 0.75 |
| DEC-004 | IF Bullish AND Moderate IV AND Short Time Horizon THEN Bull Call Spread | 0.8 |
| DEC-005 | IF Bullish AND Moderate IV AND Medium Time Horizon THEN Bull Put Spread | 0.8 |
| DEC-006 | IF Bullish AND High IV AND Short Time Horizon THEN Bull Put Spread | 0.85 |
| DEC-007 | IF Bullish AND High IV AND Medium Time Horizon THEN Short Put | 0.7 |
| DEC-008 | IF Bullish AND High IV AND Long Time Horizon THEN Bull Put Spread | 0.75 |
| DEC-009 | IF Bullish AND Trending Market THEN Bull Call Spread | 0.85 |
| DEC-010 | IF Bullish AND Range-Bound Market THEN Short Put | 0.7 |
| DEC-011 | IF Bullish AND High IV AND Post-Event THEN Bull Put Spread | 0.9 |
| DEC-012 | IF Bullish AND Low IV AND Pre-Event THEN Long Call | 0.6 |
| DEC-013 | IF Bearish AND Low IV AND Short Time Horizon THEN Long Put | 0.8 |
| DEC-014 | IF Bearish AND Low IV AND Medium Time Horizon THEN Bear Put Spread | 0.85 |
| DEC-015 | IF Bearish AND Low IV AND Long Time Horizon THEN Long Put (LEAPS) | 0.75 |
| DEC-016 | IF Bearish AND Moderate IV AND Short Time Horizon THEN Bear Put Spread | 0.8 |
| DEC-017 | IF Bearish AND Moderate IV AND Medium Time Horizon THEN Bear Call Spread | 0.8 |
| DEC-018 | IF Bearish AND High IV AND Short Time Horizon THEN Bear Call Spread | 0.85 |
| DEC-019 | IF Bearish AND High IV AND Medium Time Horizon THEN Short Call | 0.7 |
| DEC-020 | IF Bearish AND Trending Market THEN Bear Put Spread | 0.85 |
| DEC-021 | IF Bearish AND Range-Bound Market THEN Bear Call Spread | 0.7 |
| DEC-022 | IF Bearish AND High IV AND Post-Event THEN Bear Call Spread | 0.9 |
| DEC-023 | IF Bearish AND Low IV AND Pre-Event THEN Long Put | 0.6 |
| DEC-024 | IF Bullish AND Low IV AND High Risk Tolerance THEN Long Call (OTM) | 0.7 |
| DEC-025 | IF Bullish AND Low IV AND Low Risk Tolerance THEN Bull Call Spread | 0.9 |
| DEC-026 | IF Bearish AND Low IV AND High Risk Tolerance THEN Long Put (OTM) | 0.7 |
| DEC-027 | IF Bearish AND Low IV AND Low Risk Tolerance THEN Bear Put Spread | 0.9 |
| DEC-028 | IF Bullish AND Stock Position Exists THEN Covered Call | 0.85 |
| DEC-029 | IF Bullish AND Stock Position Exists AND Crash Risk THEN Protective Put | 0.8 |
| DEC-030 | IF Bullish AND Stock Position Exists AND Neutral View THEN Collar | 0.85 |

### 12.2 Neutral Rules (20+)

| Rule ID | Condition | Action | Confidence |
|---------|-----------|--------|------------|
| DEC-050 | IF Neutral AND Low IV AND Short Time Horizon THEN Long Straddle | 0.6 |
| DEC-051 | IF Neutral AND Low IV AND Medium Time Horizon THEN Long Strangle | 0.65 |
| DEC-052 | IF Neutral AND Low IV AND Long Time Horizon THEN Long Calendar | 0.7 |
| DEC-053 | IF Neutral AND Moderate IV AND Short Time Horizon THEN Butterfly | 0.7 |
| DEC-054 | IF Neutral AND Moderate IV AND Medium Time Horizon THEN Iron Butterfly | 0.75 |
| DEC-055 | IF Neutral AND High IV AND Short Time Horizon THEN Iron Condor | 0.85 |
| DEC-056 | IF Neutral AND High IV AND Medium Time Horizon THEN Short Strangle | 0.8 |
| DEC-057 | IF Neutral AND High IV AND Long Time Horizon THEN Short Calendar | 0.7 |
| DEC-058 | IF Neutral AND High IV AND Post-Event THEN Iron Condor | 0.9 |
| DEC-059 | IF Neutral AND Low IV AND Pre-Event THEN Long Straddle | 0.65 |
| DEC-060 | IF Neutral AND Range-Bound Market AND High IV THEN Short Strangle | 0.85 |
| DEC-061 | IF Neutral AND Range-Bound Market AND Low IV THEN Butterfly | 0.7 |
| DEC-062 | IF Neutral AND Expiry Week AND High IV THEN Short premium (small) | 0.75 |
| DEC-063 | IF Neutral AND Low Risk Tolerance THEN Iron Condor | 0.85 |
| DEC-064 | IF Neutral AND High Risk Tolerance THEN Short Straddle | 0.6 |
| DEC-065 | IF Neutral AND Normal Term Structure THEN Long Calendar | 0.7 |
| DEC-066 | IF Neutral AND Inverted Term Structure THEN Short Calendar | 0.7 |
| DEC-067 | IF Neutral AND Steep Skew THEN Put Credit Spread | 0.75 |
| DEC-068 | IF Neutral AND Flat Skew THEN Iron Condor | 0.8 |
| DEC-069 | IF Neutral AND Expected Event THEN Long Straddle | 0.6 |

### 12.3 Volatility Rules (20+)

| Rule ID | Condition | Action | Confidence |
|---------|-----------|--------|------------|
| DEC-080 | IF Expect IV Rise AND Low Current IV THEN Long Straddle | 0.8 |
| DEC-081 | IF Expect IV Rise AND Moderate Current IV THEN Long Strangle | 0.7 |
| DEC-082 | IF Expect IV Rise AND Pre-Event THEN Long Straddle | 0.75 |
| DEC-083 | IF Expect IV Fall AND High Current IV THEN Short Straddle | 0.8 |
| DEC-084 | IF Expect IV Fall AND High Current IV AND Low Risk THEN Iron Condor | 0.85 |
| DEC-085 | IF Expect IV Fall AND Post-Event THEN Short Options | 0.9 |
| DEC-086 | IF Expect IV Fall AND Normal Term Structure THEN Short Calendar | 0.7 |
| DEC-087 | IF Expect Skew Steepening THEN Long Put Spread | 0.7 |
| DEC-088 | IF Expect Skew Flattening THEN Short Put Spread | 0.7 |
| DEC-089 | IF Expect Term Structure Normalizing THEN Calendar Spread | 0.7 |
| DEC-090 | IF Volatility Regime = Low AND Bullish THEN Long Call | 0.8 |
| DEC-091 | IF Volatility Regime = Low AND Bearish THEN Long Put | 0.8 |
| DEC-092 | IF Volatility Regime = High AND Bullish THEN Short Put | 0.8 |
| DEC-093 | IF Volatility Regime = High AND Bearish THEN Bear Call Spread | 0.8 |
| DEC-094 | IF Volatility Regime = High AND Neutral THEN Iron Condor | 0.85 |
| DEC-095 | IF Volatility Regime = Extreme THEN Long Puts (tail hedge) | 0.9 |
| DEC-096 | IF IV Rank < 20% THEN Favor long premium strategies | 0.8 |
| DEC-097 | IF IV Rank > 80% THEN Favor short premium strategies | 0.85 |
| DEC-098 | IF IV Crush Expected THEN Sell options before event | 0.85 |
| DEC-099 | IF IV Expansion Expected THEN Buy options before event | 0.7 |
| DEC-100 | IF Volatility of Volatility High THEN Reduce position size | 0.8 |

### 12.4 Risk Management Rules (20+)

| Rule ID | Condition | Action | Confidence |
|---------|-----------|--------|------------|
| DEC-110 | IF Position Loss > 50% of Max Risk THEN Close position | 0.9 |
| DEC-111 | IF Position Profit > 50% of Max Profit THEN Take partial profit | 0.8 |
| DEC-112 | IF Short Option Delta > 0.25 THEN Consider adjustment | 0.8 |
| DEC-113 | IF Short Option Approaching Strike THEN Consider rolling | 0.85 |
| DEC-114 | IF IV Increases > 20% After Entry THEN Review position | 0.8 |
| DEC-115 | IF Time to Expiry < 7 Days AND Short Option THEN Close or roll | 0.9 |
| DEC-116 | IF Time to Expiry < 7 Days AND Long Option THEN Close if profitable | 0.8 |
| DEC-117 | IF Pre-Event AND Short Vega THEN Reduce position | 0.85 |
| DEC-118 | IF Post-Event AND Long Vega THEN Consider closing | 0.8 |
| DEC-119 | IF Account Drawdown > 10% THEN Reduce all positions | 0.9 |
| DEC-120 | IF Account Drawdown > 20% THEN Stop trading | 0.95 |
| DEC-121 | IF Margin Utilization > 70% THEN Reduce positions | 0.85 |
| DEC-122 | IF Gap Risk Expected THEN Reduce short options | 0.9 |
| DEC-123 | IF Pin Risk At Expiry THEN Close ATM positions | 0.95 |
| DEC-124 | IF Liquidity Drops THEN Reduce position size | 0.85 |
| DEC-125 | IF Assignment Received THEN Manage new stock position | 0.9 |

---

## 13. AI REASONING RULES

### 13.1 Rule Hierarchy

```
Level 1: Market View (Bullish/Bearish/Neutral/Vol)
    ↓
Level 2: Volatility Regime (Low/Moderate/High/Extreme)
    ↓
Level 3: Time Horizon (Short/Medium/Long)
    ↓
Level 4: Risk Tolerance (Conservative/Moderate/Aggressive)
    ↓
Level 5: Capital Available (Low/Medium/High)
    ↓
Level 6: Specific Strategy Selection
```

### 13.2 Conflict Resolution

| Conflict | Resolution |
|----------|------------|
| **Bullish view + High IV** | Favor credit spreads over debit spreads |
| **Bearish view + Low IV** | Favor debit spreads over credit spreads |
| **Neutral view + Low IV** | Favor long volatility (expect mean reversion) |
| **Neutral view + High IV** | Favor short volatility (premium overpriced) |
| **Short time horizon + High IV** | Favor credit spreads (theta works for you) |
| **Long time horizon + Low IV** | Favor debit spreads (time for thesis) |
| **High risk tolerance + Low IV** | Favor long options (leverage) |
| **Low risk tolerance + High IV** | Favor defined-risk credit spreads |

### 13.3 Confidence Scoring

| Factor | Weight | Scoring |
|--------|--------|---------|
| **IV Rank Alignment** | 30% | Strategy aligned with IV rank = high score |
| **Time Horizon Match** | 20% | Strategy theta matches time horizon |
| **Risk Tolerance Match** | 20% | Strategy risk matches trader risk profile |
| **Market View Strength** | 15% | Stronger view = higher confidence |
| **Historical Success** | 15% | Strategy performance in similar conditions |

### 13.4 Multi-Factor Confirmation

A strategy recommendation is confirmed when:

1. Market view aligns with technical analysis (trend, support/resistance)
2. Volatility regime supports the strategy (IV rank aligned)
3. Greeks profile matches the expected market scenario
4. Risk parameters are within acceptable limits
5. Capital requirements are met

### 13.5 Contradictory Signal Handling

| Contradiction | Action |
|---------------|--------|
| **Bullish technical + Bearish fundamentals** | Reduce position size, use defined risk |
| **High IV + Expected large move** | Consider long options despite high IV (event premium) |
| **Low IV + Expected small move** | Consider short options despite low IV (theta harvesting) |
| **Trending + High IV** | Use defined-risk directional spreads |
| **Range-bound + Low IV** | Use long volatility (expect breakout) |

---

## 14. KNOWLEDGE GRAPH RELATIONSHIPS

### 14.1 Strategy Relationship Map

```
Market View
    │
    ├── Bullish ──→ Long Call ──→ Bull Call Spread ──→ Bull Put Spread
    │               │                                    │
    │               └── Covered Call ──→ Collar          └── Short Put
    │
    ├── Bearish ──→ Long Put ──→ Bear Put Spread ──→ Bear Call Spread
    │               │                                    │
    │               └── Protective Put                   └── Short Call
    │
    ├── Neutral ──→ Iron Condor ──→ Short Strangle ──→ Short Straddle
    │               │                                    │
    │               └── Butterfly ──→ Iron Butterfly     └── Calendar
    │
    └── Volatility ──→ Long Straddle ──→ Long Strangle
                        │
                        └── Backspread ──→ Ratio Spread
```

### 14.2 Strategy to Greek Connections

| Strategy | Primary Greek | Secondary Greek | Tertiary Greek |
|----------|---------------|-----------------|----------------|
| Long Call | Delta | Gamma | Vega |
| Long Put | Delta | Gamma | Vega |
| Short Call | Theta | Vega | Gamma |
| Short Put | Theta | Vega | Gamma |
| Covered Call | Theta | Delta | Vega |
| Protective Put | Delta | Gamma | Vega |
| Bull Call Spread | Delta | Gamma | Vega |
| Bear Put Spread | Delta | Gamma | Vega |
| Bull Put Spread | Theta | Vega | Delta |
| Bear Call Spread | Theta | Vega | Delta |
| Long Straddle | Vega | Gamma | Theta |
| Short Straddle | Theta | Vega | Gamma |
| Iron Condor | Theta | Vega | Gamma |
| Butterfly | Theta | Vega | Gamma |
| Calendar Spread | Vega | Theta | Gamma |

### 14.3 Strategy to Volatility Connections

| Strategy | Volatility View | IV Rank Preference | Vega Exposure |
|----------|----------------|-------------------|---------------|
| Long Call | Bullish vol | Low | + |
| Long Put | Bullish vol | Low | + |
| Short Call | Bearish vol | High | − |
| Short Put | Bearish vol | High | − |
| Covered Call | Bearish vol | High | − |
| Protective Put | Bullish vol | Low | + |
| Bull Call Spread | Neutral | Any | + (small) |
| Bear Put Spread | Neutral | Any | + (small) |
| Bull Put Spread | Bearish vol | High | − |
| Bear Call Spread | Bearish vol | High | − |
| Long Straddle | Bullish vol | Low | ++ |
| Short Straddle | Bearish vol | High | −− |
| Iron Condor | Bearish vol | High | − |
| Butterfly | Bearish vol | High | − |
| Calendar Spread | Bullish vol | Low | + |

---

## 15. CROSS REFERENCES

### 15.1 Cross Reference to Master Documents

| Strategy | Glossary ID | Formula ID | Greek ID | Volatility ID |
|----------|-------------|------------|----------|---------------|
| Long Call | GLS-051 | FRM-021, FRM-023 | GRK-001 | VOL-003 |
| Long Put | GLS-052 | FRM-022, FRM-024 | GRK-001 | VOL-003 |
| Short Call | GLS-066 | — | GRK-001, GRK-004 | VOL-003 |
| Short Put | GLS-066 | — | GRK-001, GRK-004 | VOL-003 |
| Covered Call | GLS-084 | — | GRK-001, GRK-004 | VOL-003 |
| Protective Put | GLS-085 | — | GRK-001, GRK-002 | VOL-003 |
| Bull Call Spread | GLS-070 | FRM-039 | GRK-001, GRK-002 | VOL-003 |
| Bear Put Spread | GLS-070 | FRM-040 | GRK-001, GRK-002 | VOL-003 |
| Bull Put Spread | GLS-074 | — | GRK-001, GRK-004 | VOL-003 |
| Bear Call Spread | GLS-074 | — | GRK-001, GRK-004 | VOL-003 |
| Long Straddle | GLS-076 | FRM-037 | GRK-002, GRK-003 | VOL-003 |
| Short Straddle | GLS-076 | — | GRK-002, GRK-003 | VOL-003 |
| Long Strangle | GLS-077 | FRM-038 | GRK-002, GRK-003 | VOL-003 |
| Short Strangle | GLS-077 | — | GRK-002, GRK-003 | VOL-003 |
| Iron Condor | GLS-079 | — | GRK-002, GRK-003 | VOL-003 |
| Butterfly | GLS-078 | — | GRK-002, GRK-003 | VOL-003 |
| Calendar Spread | GLS-071 | — | GRK-003, GRK-004 | VOL-010 |
| Collar | GLS-080 | — | GRK-001, GRK-002 | VOL-003 |
| Synthetic Long | GLS-086 | FRM-030 | GRK-001 | — |
| Synthetic Short | GLS-087 | FRM-031 | GRK-001 | — |
| Conversion | GLS-082 | — | — | — |
| Reversal | GLS-082 | — | — | — |
| Box Spread | GLS-081 | — | — | — |
| Risk Reversal | GLS-083 | — | GRK-001, GRK-006 | VOL-007 |

### 15.2 Cross Reference to Book Chapters

| Strategy | McMillan | Natenberg | Sinclair |
|----------|----------|-----------|----------|
| Long Call | Ch. 3 | Ch. 2 | SOTP Ch. 6 |
| Long Put | Ch. 5 | Ch. 2 | SOTP Ch. 6 |
| Short Call | Ch. 4 | Ch. 2 | SOTP Ch. 6 |
| Short Put | Ch. 6 | Ch. 2 | SOTP Ch. 6 |
| Covered Call | Ch. 4 | Ch. 2 | SPO Ch. 7 |
| Protective Put | Ch. 17 | Ch. 2 | SPO Ch. 7 |
| Bull Call Spread | Ch. 7 | Ch. 10 | SPO Ch. 7, 8 |
| Bear Put Spread | Ch. 8 | Ch. 10 | SPO Ch. 7, 8 |
| Bull Put Spread | Ch. 22 | Ch. 10 | SPO Ch. 7, 8 |
| Bear Call Spread | Ch. 22 | Ch. 10 | SPO Ch. 7, 8 |
| Long Straddle | Ch. 20, 23 | Ch. 8 | SOTP Ch. 11 |
| Short Straddle | Ch. 20 | Ch. 8 | SOTP Ch. 11 |
| Long Strangle | Ch. 23 | Ch. 8 | SOTP Ch. 11 |
| Short Strangle | Ch. 23 | Ch. 8 | SOTP Ch. 11 |
| Iron Condor | Ch. 23 | Ch. 8 | SVT Ch. 11 |
| Butterfly | Ch. 10 | Ch. 8 | SOTP Ch. 11 |
| Calendar Spread | Ch. 11 | Ch. 8 | SVT Ch. 5 |
| Collar | Ch. 17 | Ch. 2 | SPO Ch. 7 |
| Synthetic Long | Ch. 21 | Ch. 11 | SOTP Ch. 3 |
| Conversion/Reversal | Ch. 27 | Ch. 11 | SOTP Ch. 3 |
| Box Spread | Ch. 27 | Ch. 11 | SOTP Ch. 3 |
| Risk Reversal | Ch. 21 | Ch. 11 | SVT Ch. 5 |

---

## 16. STABLE CONCEPTS

The following strategy concepts are **Stable** — their definitions, payoff structures, and mathematical relationships do not change with market rules or regulations:

| Concept | Stable Aspect |
|---------|---------------|
| **Strategy Definitions** | Core definitions of each strategy |
| **Payoff Structures** | Payoff formulas at expiry |
| **Maximum Profit/Loss** | Theoretical limits |
| **Breakeven Calculations** | Breakeven formulas |
| **Greek Exposures** | Sign and relative magnitude of Greeks |
| **Volatility Preference** | Whether strategy benefits from rising/falling IV |
| **Theta Behaviour** | Whether strategy benefits from time decay |
| **Market Bias** | Directional view of each strategy |
| **Construction Rules** | How to construct each strategy |
| **Risk Characteristics** | Inherent risk of each strategy |
| **Adjustment Principles** | General adjustment logic |

---

## 17. DYNAMIC INFORMATION

The following are **Dynamic** — they change with market conditions, exchange rules, or regulations and must NOT be hardcoded:

| Item | Reason | Source for Current Values |
|------|--------|--------------------------|
| **Margin Requirements** | Change with volatility, exchange rules | NSE India MARGIN, OCC, SEBI |
| **Lot Sizes** | Subject to exchange revision | NSE India CONTRACT_SPECIFICATIONS |
| **Strike Intervals** | Set by exchange | NSE India, CBOE |
| **Expiration Cycles** | Exchange-specific | NSE India, CBOE, OCC |
| **Settlement Rules** | Subject to regulatory change | NSE India SETTLEMENT, SEBI |
| **Tax Treatment** | Changes with tax laws | Local tax authority |
| **Position Limits** | Set by regulators | SEBI, OCC, CBOE |
| **Exercise Style** | Contract-specific | Exchange specifications |
| **Premium Quotes** | Change constantly | Exchange data feed |
| **IV Levels** | Change constantly | Option chain, volatility surface |
| **IV Rank/Percentile** | Changes daily | Volatility data services |
| **Current VIX/India VIX** | Changes in real-time | Exchange website, data vendor |
| **Current Skew Shape** | Changes with market | Volatility surface data |
| **Current Term Structure** | Changes with market | Volatility surface data |
| **Current Volatility Regime** | Changes over time | IV rank, VIX level |

**Important:** Always verify current values from official exchange data feeds, exchange websites, or authorized data vendors. Never hardcode dynamic values in trading systems.

---

## 18. AI RETRIEVAL KEYWORDS

### 18.1 Primary Keywords by Strategy

| Strategy | Primary Keywords |
|----------|-----------------|
| **Long Call** | long call, buy call, call option, bullish option, leveraged bullish, call buying |
| **Long Put** | long put, buy put, put option, bearish option, crash protection, put buying |
| **Short Call** | short call, sell call, naked call, bearish income, premium collection, call writing |
| **Short Put** | short put, sell put, naked put, bullish income, cash-secured put, put writing |
| **Covered Call** | covered call, buy-write, stock + short call, overwriting, income strategy |
| **Protective Put** | protective put, married put, portfolio insurance, hedging, stock + long put |
| **Bull Call Spread** | bull call spread, call vertical, debit spread, bullish spread, defined risk bullish |
| **Bear Put Spread** | bear put spread, put vertical, debit spread, bearish spread, defined risk bearish |
| **Bull Put Spread** | bull put spread, put credit spread, credit spread, bullish income, theta positive |
| **Bear Call Spread** | bear call spread, call credit spread, credit spread, bearish income, theta positive |
| **Long Straddle** | long straddle, buy straddle, volatility strategy, event trading, gamma positive |
| **Short Straddle** | short straddle, sell straddle, neutral strategy, theta positive, premium collection |
| **Long Strangle** | long strangle, buy strangle, OTM call + OTM put, volatility strategy |
| **Short Strangle** | short strangle, sell strangle, neutral strategy, theta positive, defined range |
| **Iron Condor** | iron condor, IC, credit spread, neutral strategy, theta positive, defined risk |
| **Butterfly** | butterfly spread, butterfly, limited risk, neutral strategy, low cost |
| **Calendar Spread** | calendar spread, time spread, horizontal spread, term structure, theta |
| **Diagonal Spread** | diagonal spread, double calendar, time + strike spread |
| **Ratio Spread** | ratio spread, 1x2 spread, unbalanced spread, limited profit |
| **Backspread** | backspread, ratio backspread, 2x1 spread, unlimited profit |
| **Collar** | collar, fence, stock + put + call, hedging, zero-cost collar |
| **Synthetic Long** | synthetic long, synthetic stock, call + short put, stock replacement |
| **Synthetic Short** | synthetic short, short call + long put, short stock replacement |
| **Conversion** | conversion, short stock + short call + long put, arbitrage |
| **Reversal** | reversal, long stock + long call + short put, arbitrage |
| **Box Spread** | box spread, box, four-leg arbitrage, risk-free |
| **Risk Reversal** | risk reversal, collar without stock, synthetic, skew trade |

### 18.2 Category Keywords

| Category | Keywords |
|----------|----------|
| **Directional Bullish** | bullish strategies, bull strategies, long call, bull spread, credit spread bull |
| **Directional Bearish** | bearish strategies, bear strategies, long put, bear spread, credit spread bear |
| **Neutral Strategies** | neutral strategies, non-directional, range-bound, theta strategies |
| **Volatility Strategies** | volatility strategies, long vol, short vol, straddle, strangle, iron condor |
| **Income Strategies** | income strategies, premium collection, theta harvesting, credit spreads |
| **Hedging Strategies** | hedging strategies, protective put, collar, portfolio insurance |
| **Arbitrage Strategies** | arbitrage, conversion, reversal, box spread, risk-free |
| **Synthetic Strategies** | synthetic, stock replacement, synthetic long, synthetic short |
| **Event Strategies** | event trading, earnings, straddle, strangle, calendar |
| **Expiry Strategies** | expiry week, theta harvesting, gamma risk, pin risk |

### 18.3 Question-Style Keywords

| Question | Relevant Strategies |
|----------|-------------------|
| How do I profit from a rising market? | Long Call, Bull Call Spread, Bull Put Spread |
| How do I profit from a falling market? | Long Put, Bear Put Spread, Bear Call Spread |
| How do I profit from no movement? | Short Straddle, Iron Condor, Butterfly |
| How do I profit from a big move? | Long Straddle, Long Strangle |
| How do I generate income from my stocks? | Covered Call |
| How do I protect my stock portfolio? | Protective Put, Collar |
| What strategy has defined risk and unlimited reward? | Long Call, Long Put |
| What strategy has limited risk and limited reward? | Vertical Spreads, Iron Condor |
| What strategy has unlimited risk? | Short Straddle, Short Strangle, Naked Options |
| How do I trade around earnings? | Long Straddle, Long Strangle |
| How do I capture IV crush? | Short Straddle, Iron Condor |
| What strategy works best in high IV? | Short premium, credit spreads |
| What strategy works best in low IV? | Long premium, debit spreads |

---

## 19. METADATA

| Field | Value |
|-------|-------|
| **Document ID** | KB-MASTER-STRATEGIES-001 |
| **Category** | Master Strategies |
| **Difficulty** | Beginner to Expert |
| **Dependencies** | MASTER_GLOSSARY.md, MASTER_FORMULAS.md, MASTER_GREEKS.md, MASTER_VOLATILITY.md |
| **Successor Documents** | MASTER_RISK.md, MASTER_DECISION_ENGINE.md |
| **Maintainer** | AI Trading Copilot Knowledge Engineering |
| **Version** | v1.0.0 |
| **Status** | Institutional Release |
| **Created** | 2026-07-19 |
| **Last Updated** | 2026-07-19 |
| **Review Cycle** | Quarterly |
| **Schema Version** | CONCEPT_SCHEMA.md v1.0 |
| **Knowledge Graph Version** | KNOWLEDGE_GRAPH.md v1.0 |
| **Total Strategies** | 30+ (v1.0.0) |
| **Strategy IDs** | STR-001 through STR-050+ |
| **Decision Rules** | 100+ (DEC-001 through DEC-125) |
| **Primary Sources** | MAC, NAT, SOTP, SPO, SVT, OCC, CBOE, CME, NSE, SEBI |
| **Secondary Sources** | Hull, Murphy, CFA Institute |
| **Repository Path** | knowledge_base/master/MASTER_STRATEGIES.md |

---

## 20. VERSION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| v1.0.0 | 2026-07-19 | AI Trading Copilot Knowledge Engineering | Initial release. Complete strategy catalogue (30+ strategies), strategy selection framework, decision engine rules (100+), Greeks vs strategy matrix, volatility vs strategy matrix, adjustment framework, risk management, institutional framework, AI reasoning rules, knowledge graph relationships, cross-references to all master documents. |

### Planned Future Versions

| Version | Target Date | Planned Additions |
|---------|-------------|-------------------|
| v1.1.0 | 2026-08-19 | Add exotic strategies (ladder, condor variants). Expand decision rules to 200+. Add backtested strategy performance. |
| v1.2.0 | 2026-09-19 | Add multi-leg strategy optimization. Add portfolio-level strategy allocation. Expand Indian market examples. |
| v2.0.0 | 2026-10-19 | Full integration with enriched books. Machine learning strategy selection. Real-time strategy recommendation engine. |

---

## 21. DISCLAIMER

This document is a knowledge engineering artifact created for the AI Trading Copilot system. It is intended for institutional and professional use only.

**No Investment Advice:** The strategies described in this document are for educational and reference purposes only. They do not constitute investment advice, trading recommendations, or solicitation to trade.

**No Warranty:** While every effort has been made to ensure accuracy and consistency with the primary source materials, no warranty is made as to the completeness or accuracy of the information contained herein.

**Source Authority:** In all cases, the primary source books (McMillan, Natenberg, Sinclair) and official exchange/regulatory publications (CBOE, OCC, CME, NSE, SEBI) take precedence over this document. This document is a derivative reference work.

**Risk Warning:** Options trading involves substantial risk and is not suitable for all investors. The strategies described can result in significant financial losses, including the loss of the entire investment and, in the case of short options, potentially unlimited losses.

**Dynamic Information:** Concepts classified as "Dynamic" in Section 17 change over time. Users must verify current values from official exchange data feeds or authorized data vendors. Never hardcode dynamic values in trading systems.

**AI Usage:** This document is optimized for retrieval-augmented generation (RAG) systems. AI agents using this document should respect the retrieval priority rules defined in RETRIEVAL_RULES.md and should not invent or extrapolate beyond the definitions provided. Decision engine rules are guidelines, not guarantees.

**No Liability:** The creators and maintainers of this document accept no liability for any losses or damages arising from the use of this information.

---

*End of MASTER_STRATEGIES.md — v1.0.0*