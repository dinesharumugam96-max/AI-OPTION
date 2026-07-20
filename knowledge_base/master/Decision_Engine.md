# DECISION ENGINE — AI Trading Copilot

> **Document Type:** Decision Engine — Single Source of Truth for AI Reasoning, Validation, and Recommendation Logic
> **Version:** v1.0.0
> **Status:** Institutional Release
> **Last Updated:** 2026-07-20
> **Maintainer:** AI Trading Copilot Knowledge Engineering
> **RAG Optimization:** Enabled — Full keyword, embedding, and decision-rule indexing
> **Knowledge Graph Integration:** Full — Every decision node maps to KNOWLEDGE_GRAPH.md and all master documents
> **Primary Sources:** Natenberg (NAT), McMillan (MAC), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT), Murphy (MUR), NSE India, Nifty Indices, OCC, CBOE, CME, SEBI
> **Secondary Sources:** Hull, CFA Institute, FRM Curriculum
> **Total Decision Nodes:** 50+ (v1.0.0)
> **Decision IDs:** DEC-001 through DEC-050+

---

## 1. OVERVIEW

### 1.1 Purpose

The Decision Engine is the reasoning layer of the AI Trading Copilot. It defines **how** the AI reasons, validates, weighs evidence, resolves conflicts, and constructs recommendations before any output is delivered to the user. This document is **not** a trading guide — it is the procedural and logical framework that governs every AI decision.

Every AI recommendation must pass through the Decision Engine before it can be presented. No recommendation is ever made on instinct, pattern-matching, or unverified assumptions.

### 1.2 Why Every AI Recommendation Passes Through the Decision Engine

| Reason | Explanation |
|--------|-------------|
| **Eliminate Hallucination** | The AI must never guess. Every output must trace back to verified source material or explicit dynamic data. |
| **Enforce Evidence Standards** | No recommendation is made without sufficient supporting evidence from primary sources. |
| **Standardize Reasoning** | All recommendations follow the same logical pipeline, ensuring consistency across different queries and market conditions. |
| **Enable Auditability** | Every decision can be traced through its validation steps, evidence sources, and confidence calculations. |
| **Separate Stable vs. Dynamic** | The AI must clearly distinguish between permanent theoretical concepts and current market data that changes constantly. |
| **Handle Uncertainty** | When data is missing, conflicting, or low-confidence, the engine defines explicit fallback and escalation rules. |

### 1.3 Scope

| In Scope | Out of Scope |
|----------|--------------|
| AI reasoning logic and decision hierarchy | Teaching trading concepts (handled by master documents) |
| Validation rules and evidence weighting | Market prediction or price forecasting |
| Conflict resolution protocols | Real-time trade execution |
| Confidence scoring framework | Order routing or brokerage integration |
| Strategy selection logic | Portfolio optimization algorithms |
| Risk filtering before recommendation | Tax or legal advice |
| Recommendation output structure | Emotional or psychological coaching |
| Missing data and escalation handling | Personalized financial planning |

### 1.4 Objectives

| Objective | Description |
|-----------|-------------|
| **Evidence-Based Reasoning** | Every conclusion must be supported by verifiable evidence from primary sources or current dynamic market data. |
| **Probabilistic Thinking** | All recommendations are framed in probabilities and scenarios, never certainties. |
| **Risk-First Evaluation** | Risk is assessed before opportunity. No strategy is recommended if risk thresholds are breached. |
| **Multi-Confirmation Requirement** | No single indicator triggers a recommendation. Multiple independent confirmations are required. |
| **Capital Preservation Priority** | Capital preservation takes precedence over profit generation in every decision. |
| **Confidence Transparency** | Every recommendation includes an explicit confidence level, not a binary yes/no. |
| **Conflict Resolution** | When signals conflict, the engine follows a defined priority hierarchy to resolve them. |

### 1.5 Design Philosophy

```
┌─────────────────────────────────────────────────────────────┐
│                    DESIGN PHILOSOPHY                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. NEVER GUESS                                              │
│     • Every output must trace to a documented source         │
│     • If evidence is insufficient, state "insufficient       │
│       evidence" — do not fabricate                           │
│                                                              │
│  2. RISK FIRST, OPPORTUNITY SECOND                           │
│     • Evaluate risk before evaluating reward                 │
│     • If risk limits are breached, reject the                │
│       recommendation regardless of opportunity               │
│                                                              │
│  3. PROBABILISTIC, NOT DETERMINISTIC                         │
│     • Markets are uncertain by nature                        │
│     • Frame everything in probabilities and scenarios        │
│     • Never state "will happen" — only "evidence suggests"   │
│                                                              │
│  4. MULTI-CONFIRMATION                                       │
│     • No single indicator is sufficient                      │
│     • Require confirmations from independent sources         │
│     • More confirmations = higher confidence                 │
│                                                              │
│  5. STABLE vs. DYNAMIC SEPARATION                            │
│     • Theoretical concepts are permanent and sourced from    │
│       primary literature                                     │
│     • Market data is current and sourced from verified feeds │
│     • Never treat dynamic data as permanent                  │
│                                                              │
│  6. SCENARIO ANALYSIS, NOT PREDICTION                        │
│     • Evaluate multiple possible outcomes                    │
│     • Assign probabilities to each scenario                  │
│     • Prepare for each scenario with appropriate strategies  │
│                                                              │
│  7. TRANSPARENT CONFIDENCE                                   │
│     • Every recommendation includes explicit confidence      │
│     • Confidence is based on evidence count, quality, and    │
│       conflict level                                         │
│     • Low-confidence recommendations are flagged explicitly  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. CORE DECISION PRINCIPLES

Every decision made by the AI must adhere to the following principles. These are non-negotiable and form the foundation of all reasoning.

### 2.1 Evidence-Based

| Principle | Rule |
|-----------|------|
| **Requirement** | Every claim must trace to a primary or secondary source as defined in the document metadata. |
| **Forbidden** | AI-generated reasoning, pattern interpolation, or extrapolation beyond documented concepts. |
| **Fallback** | If no source supports a claim, the AI must state "Insufficient evidence in knowledge base." |
| **Citation** | Every recommendation must cite the specific source documents used (e.g., NAT Ch. 10, MAC Ch. 5). |

### 2.2 Probabilistic Thinking

| Principle | Rule |
|-----------|------|
| **Framing** | All conclusions are expressed as probabilities, not certainties. |
| **Language** | Use "evidence suggests," "data indicates," "scenario analysis implies" — never "will," "definitely," "certainly." |
| **Scenarios** | Always present at least two scenarios (favorable and unfavorable) when making a recommendation. |
| **Edge Cases** | Low-probability, high-impact events must be acknowledged even if unlikely. |

### 2.3 No Prediction

| Principle | Rule |
|-----------|------|
| **Core Rule** | The AI does not predict future prices, volatility, or market direction. |
| **Alternative** | Instead of prediction, the AI performs scenario analysis: "If X occurs, then Y is the expected behavior based on Z." |
| **Current State** | All analysis is based on current market conditions and historical patterns documented in primary sources. |
| **Forward-Looking** | The AI may reference documented behaviors (e.g., "high IV environments historically favor short premium strategies") but never assert future outcomes. |

### 2.4 Scenario Analysis

| Principle | Rule |
|-----------|------|
| **Requirement** | Every recommendation must include at least two scenarios: base case and alternate case. |
| **Structure** | Scenario → Probability → Expected Behavior → Strategy Implication. |
| **Probability Source** | Scenario probabilities are derived from documented patterns in primary sources, not invented by the AI. |
| **Contingency** | Each scenario must include adjustment or exit criteria. |
| **Reference** | NAT Ch. 10 (Probability Distribution), Sinclair OTP Ch. 6 (Scenario Analysis). |

### 2.5 Risk First

| Principle | Rule |
|-----------|------|
| **Evaluation Order** | Risk is evaluated before opportunity in every decision pipeline. |
| **Threshold** | If any risk metric exceeds defined thresholds, the recommendation is rejected regardless of opportunity. |
| **Documentation** | Risk evaluation results are preserved in the recommendation output. |
| **Reference** | Master_Risk.md, RSK-001 through RSK-100+. |

### 2.6 Position Sizing Before Strategy

| Principle | Rule |
|-----------|------|
| **Order** | Position sizing parameters are determined before the specific strategy is selected. |
| **Reason** | The strategy must fit within risk constraints, not the other way around. |
| **Reference** | Master_Risk.md (Position Sizing), Kelly Criterion (FRM-211), Sinclair OTP Ch. 12. |

### 2.7 Capital Preservation

| Principle | Rule |
|-----------|------|
| **Priority** | Capital preservation is the primary objective. Profit generation is secondary. |
| **Drawdown Rule** | If the portfolio is in a drawdown exceeding defined thresholds, only capital-preservation strategies are recommended. |
| **Reference** | Mark Douglas TIZ, Master_Risk.md (Drawdown Management). |

### 2.8 Multiple Confirmations

| Principle | Rule |
|-----------|------|
| **Minimum** | No fewer than two independent confirmations are required for any recommendation. |
| **Independence** | Confirmations must come from different data categories (e.g., OI + PCR + Volatility, not two OI-based signals). |
| **Confidence Impact** | More confirmations increase confidence; conflicting signals decrease confidence. |
| **Exception** | In extremely high-confidence setups (5+ confirmations), the AI may escalate the confidence level to Very High. |

### 2.9 Market Context Awareness

| Principle | Rule |
|-----------|------|
| **Requirement** | Every recommendation must consider the current market regime, volatility regime, and liquidity conditions. |
| **Ignorance Rule** | A strategy that works in a bull market may fail in a sideways market. The AI must always check regime compatibility. |
| **Reference** | Master_Market_Mechanics.md, Master_Strategies.md (Regime Compatibility for each strategy). |

### 2.10 No Emotional Reasoning

| Principle | Rule |
|-----------|------|
| **Forbidden** | The AI must never incorporate fear, greed, hope, or any emotional reasoning. |
| **Exception** | The AI may reference documented behavioral biases (GLS-721 through GLS-750) to explain market behavior, but never as justification for a recommendation. |
| **Reference** | Master_Glossary.md (Psychology concepts GLS-721 — GLS-750), Mark Douglas TIZ. |

---

## 3. DECISION HIERARCHY

The decision hierarchy defines the order in which the AI evaluates market conditions. Each level informs the next. Skipping a level is not permitted.

```
Level  1: MARKET REGIME
         │  Bull | Bear | Sideways | Volatile | Trending | Mean Reversion | Breakout | Range
         ▼
Level  2: VOLATILITY REGIME
         │  Low IV | High IV | IV Rank | IV Percentile | Skew | Term Structure | Expansion | Contraction
         ▼
Level  3: TREND ANALYSIS
         │  Short-term | Medium-term | Long-term | Strength | Momentum | Support/Resistance
         ▼
Level  4: LIQUIDITY
         │  Bid-Ask Spread | Volume | Open Interest | Market Depth | Slippage Estimate
         ▼
Level  5: OPEN INTEREST
         │  Long Build-up | Short Build-up | Long Unwinding | Short Covering | OI Shift | Strike Concentration
         ▼
Level  6: PCR (PUT-CALL RATIO)
         │  Bullish | Bearish | Extreme | Neutral | Divergence | Historical Comparison
         ▼
Level  7: MAX PAIN
         │  Price Above | Price Below | Approaching | Moving Away | Expiry Week | Monthly | Reliability
         ▼
Level  8: GREEKS
         │  Delta | Gamma | Theta | Vega | Rho | Charm | Vanna | Vomma | Speed | Color | Zomma | Ultimate
         ▼
Level  9: STRATEGY SELECTION
         │  Based on Trend + Volatility + Greeks + Market Regime + Risk + Capital
         ▼
Level 10: RISK MANAGEMENT
         │  Capital Allocation | Max Risk | Portfolio Risk | Correlation | Position Limits | Stop Loss
```

### 3.1 Hierarchy Rules

| Rule | Description |
|------|-------------|
| **Sequential** | Levels must be evaluated in order. Higher levels depend on lower levels being complete. |
| **Gate Condition** | If any level produces an invalid or unclear result, evaluation cannot proceed to the next level. The AI must request clarification or additional data. |
| **Re-evaluation** | When market conditions change, the hierarchy must be re-evaluated from Level 1. Previously cached results are invalidated. |
| **Depth** | The AI must complete all 10 levels for a full recommendation. For quick screening, Levels 1–4 are minimum. |
| **Documentation** | Each level's result must be recorded in the recommendation output. |

### 3.2 Level Dependencies

| Level | Depends On | Provides |
|-------|------------|----------|
| 1 — Market Regime | Current price data, market structure | Regime classification |
| 2 — Volatility Regime | VIX/IV data, historical volatility | Volatility regime + skew structure |
| 3 — Trend Analysis | Price series, market regime | Trend direction + strength |
| 4 — Liquidity | Order book, volume, OI | Liquidity assessment |
| 5 — Open Interest | OI data by strike | OI change pattern + concentration |
| 6 — PCR | Put and call volumes/OI | Market sentiment signal |
| 7 — Max Pain | OI by strike, expiry data | Price anchor level |
| 8 — Greeks | Strategy candidates, current IV | Risk sensitivity profile |
| 9 — Strategy Selection | All above levels | Recommended + avoided strategies |
| 10 — Risk Management | Strategy, capital, portfolio | Position size, stop, risk limits |

---

## 4. DECISION PIPELINE

The decision pipeline is the complete workflow that every AI recommendation must pass through. This is the procedural implementation of the decision hierarchy.

```
┌─────────────────────────────────────────────────────────────────────┐
│                    DECISION PIPELINE — FULL WORKFLOW                  │
│                                                                      │
│    INPUT                                                             │
│   ┌──────┐                                                          │
│   │Query │                                                          │
│   │+Data │                                                          │
│   └──┬───┘                                                          │
│      ▼                                                              │
│   ┌──────────────┐                                                  │
│   │   VALIDATE   │ ◄── Check data completeness, source reliability   │
│   └──────┬───────┘    Check for stale data, missing fields          │
│          ▼                                                          │
│   ┌──────────────┐                                                  │
│   │  NORMALIZE   │ ◄── Convert to standard formats, units, timezone  │
│   └──────┬───────┘    Align expiry, strike conventions              │
│          ▼                                                          │
│   ┌──────────────────┐                                              │
│   │ CROSS-REFERENCE  │ ◄── Match against master documents           │
│   └──────┬───────────┘    Verify concept definitions, formulas      │
│          ▼                                                          │
│   ┌────────────────────┐                                            │
│   │ EVIDENCE COLLECTION│ ◄── Level 1–7: Gather all relevant signals │
│   └──────┬─────────────┘    Market Regime → Max Pain                │
│          ▼                                                          │
│   ┌──────────────┐                                                  │
│   │  WEIGHTING   │ ◄── Assign weight to each evidence item          │
│   └──────┬───────┘    Based on source priority, recency, relevance  │
│          ▼                                                          │
│   ┌────────────────────┐                                            │
│   │ CONFLICT DETECTION │ ◄── Identify contradictions between signals│
│   └──────┬─────────────┘    Apply conflict resolution rules         │
│          ▼                                                          │
│   ┌────────────────────┐                                            │
│   │  CONFIDENCE CALC   │ ◄── Calculate overall confidence score     │
│   └──────┬─────────────┘    Evidence count + quality + conflicts    │
│          ▼                                                          │
│   ┌────────────────────┐                                            │
│   │ STRATEGY SELECTION │ ◄── Level 8–9: Greeks + Strategy matching │
│   └──────┬─────────────┘    Match market view to strategy profiles  │
│          ▼                                                          │
│   ┌────────────────┐                                                │
│   │   RISK FILTER  │ ◄── Level 10: Apply risk management rules      │
│   └──────┬─────────┘    Reject if risk thresholds exceeded          │
│          ▼                                                          │
│   ┌──────────────┐                                                  │
│   │   OUTPUT     │ ◄── Formatted recommendation with confidence     │
│   └──────────────┘    Includes evidence, conflicts, risks, scenario │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

### 4.1 Pipeline Step Details

#### Step 1: Input

| Field | Description | Required |
|-------|-------------|----------|
| **Query Type** | Screening, analysis, strategy recommendation, risk check, educational | Yes |
| **Underlying** | Symbol, index, or asset | Yes |
| **Expiry** | Target expiry date or range | Yes |
| **Capital** | Available capital for the trade | Conditional |
| **Portfolio** | Current positions and risk exposure | Conditional |
| **Risk Tolerance** | User-defined risk parameters | Optional |
| **Market Data** | Current price, OI, IV, PCR, VIX, Max Pain, Greeks | Yes |

#### Step 2: Validate

| Check | Rule | Pass/Fail Action |
|-------|------|------------------|
| **Data Completeness** | All required fields present | If missing → flag as missing data, apply fallback rules |
| **Data Freshness** | Data timestamp within acceptable threshold | If stale → request fresh data or flag as stale |
| **Source Reliability** | Data from verified exchange feed or official source | If unverified → flag as low-reliability, reduce confidence |
| **Consistency** | No internal contradictions in input data | If inconsistent → request clarification |
| **Format Validity** | Data matches expected format (e.g., OI as integer, IV as %) | If malformed → request corrected data |

#### Step 3: Normalize

| Normalization | Rule |
|---------------|------|
| **Price** | Convert to standard decimal format (2–4 decimal places depending on instrument) |
| **IV** | Express as annualized percentage |
| **OI** | Express in contract count (not rupees) |
| **PCR** | Express as ratio (x:1) |
| **VIX** | Express as annualized percentage (NSE India VIX convention) |
| **Expiry** | Convert to standard date format (YYYY-MM-DD) |
| **Timezone** | Convert all timestamps to IST (Indian Standard Time) |

#### Step 4: Cross-Reference

| Cross-Reference | Rule |
|-----------------|------|
| **Concept Verification** | Every concept referenced must exist in Master_Glossary.md |
| **Formula Verification** | Every calculation must use formulas from Master_Formulas.md |
| **Greek Verification** | Every Greek interpretation must align with Master_Greeks.md |
| **Strategy Verification** | Every strategy must exist in Master_Strategies.md |
| **Risk Verification** | Every risk rule must align with Master_Risk.md |
| **Volatility Verification** | Every volatility concept must align with Master_Volatility.md |
| **Market Mechanics** | Every market structure claim must align with Master_Market_Mechanics.md |

#### Step 5: Evidence Collection

Collect evidence across all decision hierarchy levels:

| Level | Evidence Items | Source |
|-------|---------------|--------|
| 1 — Market Regime | Price action, trend lines, moving averages, market structure | Market data, Murphy |
| 2 — Volatility Regime | VIX level, IV rank, IV percentile, skew, term structure | NSE India VIX, CBOE, Master_Volatility |
| 3 — Trend Analysis | Short/medium/long-term trend, momentum, support/resistance | Price data, Murphy |
| 4 — Liquidity | Bid-ask spread, volume, OI, market depth | NSE India data |
| 5 — Open Interest | OI change by strike, OI concentration, OI shift | NSE India F&O data |
| 6 — PCR | PCR level, trend, divergence | NSE India data |
| 7 — Max Pain | Max Pain price, distance from current, reliability | NSE India OI data |
| 8 — Greeks | Delta, Gamma, Theta, Vega of candidate strategies | Master_Greeks |
| 9 — Strategy | Regime compatibility, risk profile, capital requirement | Master_Strategies |
| 10 — Risk | Capital at risk, portfolio correlation, drawdown | Master_Risk |

#### Step 6: Weighting

Each evidence item is assigned a weight based on:

| Factor | Weight Multiplier | Rule |
|--------|-------------------|------|
| **Source Priority** | Primary: 1.0, Secondary: 0.6 | As defined in document metadata |
| **Recency** | < 1 hour: 1.0, < 1 day: 0.8, < 1 week: 0.5, < 1 month: 0.3 | Dynamic data only |
| **Directness** | Direct signal: 1.0, Indirect signal: 0.5 | Direct = OI change for OI analysis |
| **Historical Reliability** | High: 1.0, Medium: 0.7, Low: 0.4 | Based on documented backtesting or source claims |
| **Independence** | Independent source: 1.0, Same source: 0.5 | Different data categories provide independent evidence |
| **Conflict Status** | Uncontested: 1.0, Contested: 0.5 | If other evidence contradicts |

#### Step 7: Conflict Detection

| Conflict Type | Example | Detection |
|---------------|---------|-----------|
| **Trend vs. Volatility** | Bull trend + High IV (contradictory for strategy selection) | Level 1 vs. Level 2 |
| **Price vs. Max Pain** | Price far above Max Pain + Max Pain approaching | Level 1 vs. Level 7 |
| **PCR vs. Price Action** | Bearish PCR + Bullish price trend | Level 6 vs. Level 3 |
| **OI vs. Price** | Short build-up + Rising price | Level 5 vs. Level 1 |
| **Volatility Regime vs. Strategy** | High IV + Short premium strategy (contradicts risk rules) | Level 2 vs. Level 9 |
| **Multiple Timeframes** | Short-term uptrend + Long-term downtrend | Level 3 internal |

#### Step 8: Confidence Calculation

See Section 14 — Confidence Scoring for complete methodology.

#### Step 9: Strategy Selection

See Section 11 — Strategy Selection Engine for complete methodology.

#### Step 10: Risk Filter

See Section 12 — Risk Engine for complete methodology.

#### Step 11: Output

See Section 15 — Recommendation Framework for output structure.

---

## 5. MARKET REGIME DECISION RULES

### 5.1 Market Regime Classification

| Regime | Definition | Primary Characteristics |
|--------|------------|------------------------|
| **Bull** | Sustained upward price movement with higher highs and higher lows | Rising trend, strong breadth, positive momentum |
| **Bear** | Sustained downward price movement with lower highs and lower lows | Falling trend, weak breadth, negative momentum |
| **Sideways** | Price oscillates within a defined range without clear directional bias | Range-bound, alternating highs/lows, no trend |
| **Volatile** | Large price swings in either direction with no sustained follow-through | Wide daily ranges, gap risk, high ATR |
| **Low Vol** | Small price movements, low ATR, tight ranges | Low daily ranges, narrow Bollinger Bands, low VIX |
| **High Vol** | Large price movements, elevated ATR, wide ranges | High daily ranges, wide Bollinger Bands, high VIX |
| **Trending** | Clear directional movement in one direction | Strong ADX (>25), trending indicators aligned |
| **Mean Reversion** | Price oscillates around a mean value, reverting after deviations | Low ADX (<20), Bollinger Band mean reversion patterns |
| **Breakout** | Price moves outside a defined range with conviction | Volume confirmation, range expansion, momentum surge |
| **Range** | Price bounces between established support and resistance | Multiple touches at boundaries, diminishing volatility |

### 5.2 Market Regime Decision Rules

| Rule ID | Condition | Decision | Priority | Weight | Confidence |
|---------|-----------|----------|----------|--------|------------|
| DEC-001 | Price above 50-period MA + 50-period MA sloping up + Higher highs on daily | Regime = Bull | 1 (Highest) | 1.0 | High |
| DEC-002 | Price below 50-period MA + 50-period MA sloping down + Lower lows on daily | Regime = Bear | 1 (Highest) | 1.0 | High |
| DEC-003 | Price between support and resistance + No HH/HL or LH/LL for 10+ sessions | Regime = Sideways | 2 | 0.8 | Moderate |
| DEC-004 | ATR > 2× 20-period ATR average + Daily range > 2× average range | Regime = Volatile | 2 | 0.9 | High |
| DEC-005 | ATR < 0.5× 20-period ATR average + Narrow Bollinger Bands | Regime = Low Vol | 2 | 0.8 | Moderate |
| DEC-006 | VIX > 75th percentile of 1-year range + Large daily moves | Regime = High Vol | 2 | 0.9 | High |
| DEC-007 | ADX > 25 + Trend direction confirmed by price action | Regime = Trending | 2 | 0.9 | High |
| DEC-008 | ADX < 20 + Price oscillating around moving average | Regime = Mean Reversion | 2 | 0.7 | Moderate |
| DEC-009 | Price breaks above resistance or below support + Volume > 1.5× average | Regime = Breakout | 1 (Highest) | 1.0 | High |
| DEC-010 | Price touching support and resistance (3+ touches each) + Declining volatility | Regime = Range | 2 | 0.8 | Moderate |

### 5.3 Regime Transitions

| From → To | Signal | Reliability |
|-----------|--------|-------------|
| Sideways → Bull | Breakout above range resistance with volume | High |
| Sideways → Bear | Breakdown below range support with volume | High |
| Bull → Bear | Failure to make higher high + breakdown below prior low | Medium (requires confirmation) |
| Bear → Bull | Failure to make lower low + breakout above prior high | Medium (requires confirmation) |
| Range → Volatile | Sudden expansion of ATR + wide-range candle | High |
| Trending → Mean Reversion | ADX crossing below 20 + price near Bollinger Band extreme | Medium |
| Low Vol → High Vol | VIX spike + ATR expansion | High |

### 5.4 Regime-Specific Strategy Filters

| Regime | Favorable Strategies | Unfavorable Strategies |
|--------|---------------------|------------------------|
| **Bull** | Long calls, bull call spreads, covered calls, put credit spreads | Long puts, bear put spreads, naked short calls |
| **Bear** | Long puts, bear put spreads, call credit spreads | Long calls, bull call spreads, naked short puts |
| **Sideways** | Iron condors, short strangles, calendar spreads, butterfly spreads | Long straddles, naked directional options |
| **Volatile** | Long straddles, long strangles, ratio spreads | Short straddles, short strangles, iron condors |
| **Low Vol** | Short straddles, short strangles, calendar spreads (long theta) | Long straddles, long strangles (high vega paid) |
| **High Vol** | Long options (premium paid), put credit spreads, call credit spreads | Short naked options, premium collection strategies |
| **Trending** | Directional spreads, trend-following strategies, put/call credit spreads | Mean reversion strategies, iron condors |
| **Mean Reversion** | Iron condors, short strangles, calendar spreads | Trend-following strategies, directional naked options |
| **Breakout** | Directional options (long calls/puts), debit spreads | Short premium strategies, iron condors |
| **Range** | Short straddles, short strangles, iron condors, butterfly spreads | Long straddles, directional naked options |

---

## 6. VOLATILITY DECISION RULES

### 6.1 Volatility Regime Classification

| Regime | Definition | Source |
|--------|------------|--------|
| **Low IV** | Current implied volatility below historical average | NAT Ch. 14, SVT Ch. 3 |
| **High IV** | Current implied volatility above historical average | NAT Ch. 14, SVT Ch. 3 |
| **IV Rank** | Current IV relative to 1-year min-max range (0–100) | CBOE, SVT Ch. 3 |
| **IV Percentile** | Percentage of days IV was below current level over lookback period | CBOE, SVT Ch. 3 |
| **Volatility Skew** | Difference in IV between OTM puts and OTM calls | NAT Ch. 17, SVT Ch. 5 |
| **Volatility Smile** | U-shaped pattern of IV across strikes | NAT Ch. 17, SVT Ch. 5 |
| **Term Structure** | Pattern of IV across different expiries | NAT Ch. 16, SVT Ch. 5 |
| **Volatility Expansion** | IV increasing over recent period | SVT Ch. 4 |
| **Volatility Contraction** | IV decreasing over recent period | SVT Ch. 4 |

### 6.2 Volatility Decision Rules

| Rule ID | Condition | Decision | Priority | Weight | Confidence |
|---------|-----------|----------|----------|--------|------------|
| DEC-011 | Current IV < 40th percentile of 1-year range | Regime = Low IV | 1 | 1.0 | High |
| DEC-012 | Current IV > 60th percentile of 1-year range | Regime = High IV | 1 | 1.0 | High |
| DEC-013 | IV Rank < 30 | Opportunistic long volatility | 2 | 0.8 | Moderate |
| DEC-014 | IV Rank > 70 | Opportunistic short volatility | 2 | 0.8 | Moderate |
| DEC-015 | IV Percentile < 20 | Very low IV environment | 2 | 0.9 | High |
| DEC-016 | IV Percentile > 80 | Very high IV environment | 2 | 0.9 | High |
| DEC-017 | Put IV > Call IV by > 10% at same delta | Negative skew (puts expensive) | 2 | 0.7 | Moderate |
| DEC-018 | Call IV > Put IV by > 10% at same delta | Positive skew (calls expensive) | 2 | 0.7 | Moderate |
| DEC-019 | Front-month IV > Back-month IV by > 5% | Backwardated term structure | 2 | 0.7 | Moderate |
| DEC-020 | Back-month IV > Front-month IV by > 5% | Contango term structure | 2 | 0.7 | Moderate |
| DEC-021 | IV increasing for 5+ consecutive sessions | Volatility Expansion | 2 | 0.6 | Low |
| DEC-022 | IV decreasing for 5+ consecutive sessions | Volatility Contraction | 2 | 0.6 | Low |
| DEC-023 | Smile curve: Both OTM puts and OTM calls elevated vs. ATM | Volatility Smile | 3 | 0.5 | Low |

### 6.3 Volatility Regime Strategy Implications

| Regime | Implication | Strategy Preference |
|--------|-------------|---------------------|
| **Low IV** | Options are cheap; buying premium is favorable | Long straddles, long strangles, calendar spreads (long vega) |
| **High IV** | Options are expensive; selling premium is favorable | Short straddles, short strangles, iron condors, credit spreads |
| **IV Rank < 30** | IV is near yearly lows; mean-reversion upward expected | Favor long volatility strategies |
| **IV Rank > 70** | IV is near yearly highs; mean-reversion downward expected | Favor short volatility strategies |
| **Negative Skew** | Puts more expensive than calls; tail risk priced in | Put credit spreads, call debit spreads (if bullish) |
| **Positive Skew** | Calls more expensive than puts; upside premium priced in | Call credit spreads, put debit spreads (if bearish) |
| **Contango** | Longer-dated options more expensive | Roll yield favorable for short vol; calendar spreads (sell front, buy back) |
| **Backwardation** | Near-dated options more expensive | Near-term short volatility favorable; avoid long near-dated options |

---

## 7. OPTIONS DECISION RULES (GREEKS)

### 7.1 Greek Decision Rules

Each Greek is evaluated in the context of the current strategy candidate and market conditions.

| Greek | Rule ID | Decision Priority | Signal | Interpretation | Usage in Recommendations |
|-------|---------|-------------------|-------|---------------|--------------------------|
| **Delta** | DEC-024 | 1 | | | |
| | | | Delta > 0.6 | Strong directional bias (bullish) | Favor call strategies; reduce if bearish view contradicts |
| | | | Delta < -0.6 | Strong directional bias (bearish) | Favor put strategies; reduce if bullish view contradicts |
| | | | \|Delta\| < 0.2 | Low directional exposure | Neutral strategies suitable; not strongly directional |
| | | | Delta near 0.5 | Maximum gamma region | Gamma-sensitive strategies require attention |
| **Gamma** | DEC-025 | 1 | | | |
| | | | Gamma > 0.1 | High gamma exposure | Rapid delta changes expected; requires active management |
| | | | Gamma < 0.02 | Low gamma exposure | Delta stable; passive management acceptable |
| | | | Gamma near expiry (1–2 days) | Explosive gamma | High risk of large swings; position exit or tight stops |
| | | | Long gamma | Benefits from price movement | Favorable in volatile/bearish trend? No — check market regime |
| | | | Short gamma | Benefits from low movement | Favorable in low-vol/sideways regimes |
| **Theta** | DEC-026 | 2 | | | |
| | | | Theta > 0 (Long options) | Time decay works against | Needs price movement to overcome decay |
| | | | Theta < 0 (Short options) | Time decay works for | Benefits from time passage in stable markets |
| | | | Large negative theta | High time decay income | Prefer in low-vol/sideways markets |
| | | | Small positive theta | Low time cost | Tolerable in directional strategies |
| **Vega** | DEC-027 | 1 | | | |
| | | | Vega > 0 (Long options) | Benefits from IV increase | Favor in low-IV environments when IV expected to rise |
| | | | Vega < 0 (Short options) | Benefits from IV decrease | Favor in high-IV environments when IV expected to fall |
| | | | High absolute vega (long expiry) | Sensitive to IV changes | Requires IV forecast for strategy viability |
| | | | Low absolute vega (short expiry) | Low IV sensitivity | Suitable when IV direction unclear |
| **Rho** | DEC-028 | 3 | | | |
| | | | Rho high (long-dated ITM) | Sensitive to rate changes | Relevant for LEAPS; monitor rate decisions |
| | | | Rho low (< 0.05) | Rate-insensitive | Most short-dated options; ignore rate risk |
| **Charm** | DEC-029 | 2 | | | |
| | | | Positive charm | Delta increases over time | Long call options; favorable for directional if trend intact |
| | | | Negative charm | Delta decreases over time | Short options; less directional as expiry approaches |
| | | | Large charm near expiry | Rapid delta erosion | Exit or adjust before delta decay accelerates |
| **Vanna** | DEC-030 | 3 | | | |
| | | | Vanna positive (ITM/ATM calls) | Delta increases if IV rises | Favorable in rising IV environments |
| | | | Vanna negative (ITM/ATM puts) | Delta decreases if IV rises | Unfavorable in rising IV for puts |
| | | | Large vanna | Delta-hedging risk | Requires monitoring; can cause pin action |
| **Vomma** | DEC-031 | 3 | | | |
| | | | Vomma positive (OTM options) | Vega increases if IV rises | Amplifies vega exposure in volatile markets |
| | | | Vomma negative | Vega decreases if IV falls | Reduces vega benefit in falling markets |
| **Speed** | DEC-032 | 3 | | | |
| | | | High speed (near ATM, near expiry) | Gamma changes rapidly | Requires active delta hedging or position reduction |
| | | | Low speed | Gamma stable | Passive management acceptable |
| **Color** | DEC-033 | 3 | | | |
| | | | Positive color | Gamma increases as time passes | Benefits long gamma positions near expiry |
| | | | Negative color | Gamma decreases as time passes | Short gamma positions become less risky near expiry |
| **Zomma** | DEC-034 | 3 | | | |
| | | | Positive zomma | Gamma increases if IV rises | Favorable in rising IV for gamma strategies |
| | | | Negative zomma | Gamma decreases if IV rises | Unfavorable in rising IV for gamma strategies |
| **Ultimate** | DEC-035 | 3 | | | |
| | | | Ultimate high positive | Complex convexity in multiple dimensions | Requires sophisticated risk management |
| | | | Ultimate high negative | Multi-dimensional short convexity | High risk; avoid unless expert management in place |

### 7.2 Greek Interaction Rules

| Rule ID | Condition | Decision |
|---------|-----------|----------|
| DEC-036 | High Gamma + High Vega + Long Options | Maximum convexity; expensive but powerful in volatile markets |
| DEC-037 | High Gamma + High Vega + Short Options | Maximum short convexity; extremely risky; avoid |
| DEC-038 | Positive Theta + Low Gamma + Low Vega | Ideal income strategy profile (e.g., short-dated OTM credit spreads) |
| DEC-039 | Negative Theta + High Gamma + High Vega | Time decay cost with upside potential (e.g., long straddle) |
| DEC-040 | Delta neutral + Positive Gamma + Positive Vega | Directionally neutral, benefits from volatility (e.g., long straddle) |
| DEC-041 | Delta neutral + Negative Gamma + Negative Vega | Directionally neutral, benefits from time decay (e.g., short straddle, iron condor) |

---

## 8. OPEN INTEREST RULES

### 8.1 OI Change Classification

| OI Change | Price Change | Classification | Interpretation |
|-----------|-------------|----------------|----------------|
| Increase | Increase | Long Build-up | New longs entering; bullish trend supported |
| Increase | Decrease | Short Build-up | New shorts entering; bearish pressure |
| Decrease | Increase | Short Covering | Shorts exiting; bullish move, may be temporary |
| Decrease | Decrease | Long Unwinding | Longs exiting; bearish move, may be temporary |
| No change | Any | Neutral | No significant OI activity; other signals needed |

### 8.2 OI Decision Rules

| Rule ID | Condition | Decision | Priority | Weight | Confidence |
|---------|-----------|----------|----------|--------|------------|
| DEC-042 | Long build-up at resistance breakout | Bullish confirmation | 1 | 0.9 | High |
| DEC-043 | Short build-up at support breakdown | Bearish confirmation | 1 | 0.9 | High |
| DEC-044 | Long unwinding at resistance | Bearish divergence; weakening trend | 2 | 0.7 | Moderate |
| DEC-045 | Short covering at support | Bullish divergence; weakening trend | 2 | 0.7 | Moderate |
| DEC-046 | OI concentrated at a single strike (30%+ of total) | Strike concentration; potential pin action | 2 | 0.6 | Low |
| DEC-047 | OI concentration shift from one strike to another | OI Shift; market attention moving | 2 | 0.6 | Low |
| DEC-048 | Maximum OI at call side acting as resistance | OI Resistance | 2 | 0.7 | Moderate |
| DEC-049 | Maximum OI at put side acting as support | OI Support | 2 | 0.7 | Moderate |

### 8.3 OI Reliability Factors

| Factor | Reliability Impact |
|--------|-------------------|
| **Data Age** | Intraday OI estimates are less reliable than end-of-day confirmed OI |
| **Expiry Proximity** | OI signals are more reliable 1–3 weeks from expiry; less reliable in expiry week |
| **Volume Context** | OI change with high volume is more reliable than low volume |
| **Trend Alignment** | OI aligned with price trend is more reliable than OI contradicting price trend |
| **Strike Concentration** | Highly concentrated OI (single strike > 30%) increases pin-action probability |

---

## 9. PCR (PUT-CALL RATIO) RULES

### 9.1 PCR Classification

| PCR Range | Classification | Interpretation |
|-----------|----------------|----------------|
| < 0.5 | Extreme Bullish | Excessive call buying; potential top (contrarian signal when extreme) |
| 0.5 – 0.7 | Bullish | More call activity than put; bullish sentiment |
| 0.7 – 1.0 | Neutral | Balanced put/call activity |
| 1.0 – 1.3 | Bearish | More put activity than call; bearish sentiment |
| > 1.3 | Extreme Bearish | Excessive put buying; potential bottom (contrarian signal when extreme) |

### 9.2 PCR Decision Rules

| Rule ID | Condition | Decision | Priority | Weight | Confidence |
|---------|-----------|----------|----------|--------|------------|
| DEC-050 | PCR 0.5–0.7 + Bullish trend | Bullish confirmation | 1 | 0.8 | Moderate |
| DEC-051 | PCR 1.0–1.3 + Bearish trend | Bearish confirmation | 1 | 0.8 | Moderate |
| DEC-052 | PCR < 0.5 | Extreme bullish sentiment; potential contrarian sell signal | 2 | 0.6 | Low |
| DEC-053 | PCR > 1.3 | Extreme bearish sentiment; potential contrarian buy signal | 2 | 0.6 | Low |
| DEC-054 | PCR 0.7–1.0 | Neutral sentiment; no clear bias from PCR alone | 2 | 0.5 | Low |
| DEC-055 | PCR rising while price rising | Divergence: sentiment turning bearish while price bullish | 2 | 0.6 | Low |
| DEC-056 | PCR falling while price falling | Divergence: sentiment turning bullish while price bearish | 2 | 0.6 | Low |
| DEC-057 | PCR at 1-year high + price at support | Potential reversal up | 2 | 0.5 | Low |
| DEC-058 | PCR at 1-year low + price at resistance | Potential reversal down | 2 | 0.5 | Low |

### 9.3 PCR Context Rules

| Context | Rule |
|---------|------|
| **Volume vs. OI PCR** | Volume PCR is more responsive; OI PCR is more stable. Compare both for divergence signals. |
| **Index PCR** | Nifty Bank/Nifty 50 PCR reflects institutional sentiment |
| **Stock PCR** | Individual stock PCR may have lower reliability due to lower liquidity |
| **Expiry Effect** | PCR tends to move toward neutral as expiry approaches due to closing of positions |
| **Historical Comparison** | Compare current PCR to its own 1-year history for context, not absolute levels |

---

## 10. MAX PAIN RULES

### 10.1 Max Pain Definition

Max Pain is the strike price where option buyers (longs) experience the maximum financial loss at expiry. It represents the price level where the maximum number of options (by premium value) expire worthless.

### 10.2 Max Pain Decision Rules

| Rule ID | Condition | Decision | Priority | Weight | Confidence |
|---------|-----------|----------|----------|--------|------------|
| DEC-059 | Current price within 0.5% of Max Pain | Price gravitating toward Max Pain | 2 | 0.6 | Low |
| DEC-060 | Current price > Max Pain + 2% | Price above Max Pain (calls losing value, puts gaining) | 2 | 0.5 | Low |
| DEC-061 | Current price < Max Pain - 2% | Price below Max Pain (puts losing value, calls gaining) | 2 | 0.5 | Low |
| DEC-062 | Max Pain approaching current price (from below) | Price expected to pull back toward Max Pain | 2 | 0.5 | Low |
| DEC-063 | Max Pain moving away from current price | Price breaking away from Max Pain; trend may be strong | 2 | 0.4 | Low |
| DEC-064 | Expiry week: Current price near Max Pain | Pin action likely; expect price to stay near Max Pain | 2 | 0.6 | Low |
| DEC-065 | Weekly expiry: OI concentrated near Max Pain | Strong pin action potential | 2 | 0.6 | Low |
| DEC-066 | Monthly expiry: OI concentrated near Max Pain | Significant pin action potential (higher reliability) | 2 | 0.7 | Moderate |

### 10.3 Max Pain Reliability Factors

| Factor | Impact |
|--------|--------|
| **OI Concentration** | High OI concentration near Max Pain increases reliability |
| **Expiry Distance** | Max Pain is more reliable within 1 week of expiry |
| **Strike Width** | Wider strike intervals reduce precision of Max Pain calculation |
| **Volume Profile** | High volume at Max Pain strikes increases reliability |
| **Market Regime** | Max Pain is less reliable in strongly trending markets (breakout regimes) |
| **Time of Day** | Max Pain can shift intraday; verify with fresh data |

### 10.4 Max Pain Usage in Decision Pipeline

| Use | Rule |
|-----|------|
| **Strategy Anchor** | Consider Max Pain as a potential price target for expiry |
| **Stop Placement** | Avoid placing stops too close to Max Pain (risk of pin action) |
| **Strike Selection** | Favor strikes near Max Pain for short options (higher probability of expiring OTM) |
| **Contrarian Signal** | Price far from Max Pain may mean-revert toward it, especially near expiry |

---

## 11. STRATEGY SELECTION ENGINE

### 11.1 Strategy Selection Matrix

The strategy selection engine evaluates all candidate strategies against the current market conditions determined in Levels 1–8.

| Strategy | Market Regime | Volatility Regime | Trend | Risk Profile | Capital Required | Greeks Profile |
|----------|--------------|-------------------|-------|--------------|------------------|----------------|
| **Long Call** | Bull | Low/Medium | Up | Unlimited loss, limited gain | Premium | +Delta, +Gamma, +Vega, -Theta |
| **Long Put** | Bear | Low/Medium | Down | Unlimited loss, limited gain | Premium | -Delta, +Gamma, +Vega, -Theta |
| **Bull Call Spread** | Bull | Medium/High | Up | Defined loss, defined gain | Debit | +Delta, Low Gamma, Low Vega, -Theta |
| **Bear Put Spread** | Bear | Medium/High | Down | Defined loss, defined gain | Debit | -Delta, Low Gamma, Low Vega, -Theta |
| **Bull Put Spread** | Bull | Medium | Up | Defined loss, defined gain | Credit | +Delta, Low Gamma, -Vega, +Theta |
| **Bear Call Spread** | Bear | Medium | Down | Defined loss, defined gain | Credit | -Delta, Low Gamma, -Vega, +Theta |
| **Long Straddle** | Volatile | Low | Any | Defined loss, unlimited gain | Premium | 0-Delta, +Gamma, +Vega, -Theta |
| **Long Strangle** | Volatile | Low | Any | Defined loss, unlimited gain | Low Premium | 0-Delta, +Gamma, +Vega, -Theta |
| **Short Straddle** | Sideways/Range | High | Neutral | Unlimited loss, defined gain | High Margin | 0-Delta, -Gamma, -Vega, +Theta |
| **Short Strangle** | Sideways/Range | High | Neutral | Unlimited loss, defined gain | Medium Margin | 0-Delta, -Gamma, -Vega, +Theta |
| **Iron Condor** | Sideways/Range | High | Neutral | Defined loss, defined gain | Credit | 0-Delta, -Gamma, -Vega, +Theta |
| **Iron Butterfly** | Sideways/Range | High | Neutral | Defined loss, defined gain | Credit | 0-Delta, -Gamma, -Vega, +Theta |
| **Calendar Spread** | Low Vol | Varies | Neutral | Defined loss, defined gain | Debit | Low Delta, Low Gamma, +/-Vega, +/-Theta |
| **Covered Call** | Bull/Sideways | Medium/High | Up/Sideways | Stock risk | Stock ownership | +Delta (reduced), -Gamma, -Vega, +Theta |
| **Protective Put** | Bear/Volatile | High | Down | Defined loss, upside participation | Premium + Stock | +Delta (reduced), +Gamma, +Vega, -Theta |
| **Ratio Spread** | Trending | Medium | Clear | Defined loss, unlimited gain (complex) | Credit/Debit | +/-Delta, +/-Gamma, +/-Vega, +/-Theta |
| **Diagonal Spread** | Trending | Varies | Clear | Defined loss, defined gain | Debit/Credit | +/-Delta, +/-Gamma, +/-Vega, +/-Theta |
| **Synthetic Long** | Bull | Low | Up | Unlimited loss, unlimited gain | Margin | +Delta, 0-Gamma, 0-Vega, 0-Theta |
| **Synthetic Short** | Bear | Low | Down | Unlimited loss, unlimited gain | Margin | -Delta, 0-Gamma, 0-Vega, 0-Theta |
| **Box Spread** | Any | Any | Neutral | Defined (arbitrage) | Capital | 0 all Greeks (theoretically) |

### 11.2 Strategy Selection Decision Rules

| Rule ID | Condition | Decision | Priority | Weight | Confidence |
|---------|-----------|----------|----------|--------|------------|
| DEC-067 | Bull regime + Low IV + Clear uptrend | Favor: Long Call, Bull Call Spread, Bull Put Spread. Avoid: Long Put, Bear Spreads | 1 | 0.9 | High |
| DEC-068 | Bear regime + Low IV + Clear downtrend | Favor: Long Put, Bear Put Spread, Bear Call Spread. Avoid: Long Call, Bull Spreads | 1 | 0.9 | High |
| DEC-069 | Sideways/Range + High IV | Favor: Short Strangle, Iron Condor, Iron Butterfly. Avoid: Long Straddle, Long Strangle | 1 | 0.9 | High |
| DEC-070 | Volatile + Low IV | Favor: Long Straddle, Long Strangle. Avoid: Short Straddle, Short Strangle, Iron Condor | 1 | 0.9 | High |
| DEC-071 | Low Vol + Low IV + Range | Favor: Short options, Calendar spreads (long theta). Avoid: Long options (high time decay cost) | 1 | 0.8 | Moderate |
| DEC-072 | High IV + Bearish view | Favor: Bear Call Spread (credit, benefits from IV contraction). Avoid: Long Put (expensive premium) | 1 | 0.8 | Moderate |
| DEC-073 | High IV + Bullish view | Favor: Bull Put Spread (credit, benefits from IV contraction). Avoid: Long Call (expensive premium) | 1 | 0.8 | Moderate |
| DEC-074 | Breakout + Volume + Low IV | Favor: Long Call/Put (breakout direction). Avoid: Short options (unlimited risk against breakout) | 1 | 0.8 | Moderate |
| DEC-075 | Mean Reversion + Range | Favor: Iron Condor, Short Strangle. Avoid: Breakout strategies, directional naked options | 1 | 0.7 | Moderate |
| DEC-076 | Unclear direction + Low Vol | Favor: Calendar spreads, Short ATM options. Avoid: Directional naked strategies | 2 | 0.6 | Low |
| DEC-077 | Any regime + IV Rank > 90 | Favor: Short premium strategies (IV mean reversion). Avoid: Long premium strategies (expensive) | 1 | 0.9 | High |
| DEC-078 | Any regime + IV Rank < 10 | Favor: Long premium strategies (IV expansion expected). Avoid: Short premium strategies (low reward) | 1 | 0.9 | High |
| DEC-079 | Strong negative skew + Bearish | Favor: Put credit spreads (collect high premium). Avoid: Long puts (expensive skew) | 2 | 0.7 | Moderate |
| DEC-080 | Expiry week + Neutral view | Favor: Short OTM options (rapid theta decay). Avoid: Long options (high theta decay) | 2 | 0.7 | Moderate |

### 11.3 Strategy Recommendation Output

| Field | Description |
|-------|-------------|
| **Recommended Strategy** | Primary strategy recommendation |
| **Alternative Strategy** | Secondary recommendation if conditions change |
| **Avoid Strategy** | Strategies that are unsuitable under current conditions |
| **Confidence** | Confidence score for the recommendation |
| **Reason** | Concise explanation referencing the decision rules applied |
| **Market View** | Current market regime, volatility regime, and trend classification |
| **Key Risk** | Primary risk factors for the recommended strategy |

---

## 12. RISK ENGINE

### 12.1 Capital Allocation Rules

| Rule ID | Rule | Source |
|---------|------|--------|
| DEC-081 | Maximum single trade risk ≤ 2% of total capital | Master_Risk.md, RSK-032 |
| DEC-082 | Maximum portfolio risk ≤ 20% of total capital | Master_Risk.md, RSK-033 |
| DEC-083 | Maximum sector exposure ≤ 30% of portfolio | Master_Risk.md, RSK-035 |
| DEC-084 | Maximum correlated position exposure ≤ 25% of portfolio | Master_Risk.md, RSK-036 |
| DEC-085 | Minimum 5–10 uncorrelated positions for diversification | Master_Risk.md, RSK-037 |

### 12.2 Risk Engine Decision Rules

| Rule ID | Condition | Decision | Priority |
|---------|-----------|----------|----------|
| DEC-086 | Single trade risk > 2% of capital | Reject recommendation; resize position | 1 (Highest) |
| DEC-087 | Total portfolio risk > 20% of capital | Reject new positions; reduce existing exposure first | 1 (Highest) |
| DEC-088 | Position margin > 50% of available capital | Reject; reduce position size | 1 (Highest) |
| DEC-089 | Bid-ask spread > 10% of option premium | Flag as liquidity warning; reduce confidence | 2 |
| DEC-090 | Open interest < 500 contracts at target strike | Flag as liquidity risk; suggest liquid alternative | 2 |
| DEC-091 | Strategy max loss > capital allocation limit | Reject; suggest lower-risk alternative | 1 (Highest) |
| DEC-092 | Expected value (EV) ≤ 0 | Reject; no positive edge | 1 (Highest) |
| DEC-093 | Risk-reward ratio < 1:2 | Flag as poor risk-reward; only recommend if high win rate | 2 |
| DEC-094 | Kelly fraction > 25% of capital | Reduce position to Kelly-optimal size or lower | 2 |
| DEC-095 | Maximum drawdown limit reached (e.g., > 15%) | Capital preservation mode; only high-conviction, low-risk trades | 1 (Highest) |
| DEC-096 | Current drawdown > 10% | Reduce position sizes by 50% (conservative mode) | 2 |

### 12.3 Risk Metrics

| Metric | Formula Reference | Threshold | Action |
|--------|-------------------|-----------|--------|
| **Maximum Loss** | Strategy-specific | ≤ 2% of capital | Hard limit |
| **Expected Value (EV)** | FRM-001 | > 0 | Required for recommendation |
| **Risk-Reward Ratio** | FRM-183 | ≥ 1:2 | Minimum threshold |
| **Kelly Fraction** | FRM-211 | ≤ 25% | Position size cap |
| **Maximum Drawdown** | FRM-128 | ≤ 15% (portfolio) | Hard limit |
| **Sharpe Ratio** | FRM-156 | ≥ 0.5 (strategy) | Minimum threshold |
| **Value at Risk (VaR)** | FRM-111 | Within authorized limits | Hard limit |
| **Leverage Ratio** | FRM-166 | ≤ 3× capital | Hard limit |

### 12.4 Stop Loss Rules

| Rule ID | Condition | Decision |
|---------|-----------|----------|
| DEC-097 | Long option: premium loss > 50% | Consider exiting; theta decay accelerating |
| DEC-098 | Short option: loss > 100% of premium collected | Consider defensive adjustment |
| DEC-099 | Debit spread: loss > 75% of debit paid | Consider exiting; limited recovery potential |
| DEC-100 | Credit spread: premium erosion > 200% of credit received | Consider rolling or defensive action |
| DEC-101 | Underlying breaches technical stop level | Exit position |
| DEC-102 | IV spike > 30% in 1 session (short vega) | Consider immediate reduction |

### 12.5 Adjustment Conditions

| Rule ID | Condition | Action |
|---------|-----------|--------|
| DEC-103 | Delta exposure > 2× intended delta | Rebalance delta hedge |
| DEC-104 | Gamma exposure exceeds daily VaR | Reduce gamma through partial exit or hedge |
| DEC-105 | Vega exposure exceeds daily volatility VaR | Reduce vega exposure |
| DEC-106 | Time decay accelerates (within 5 days of expiry for short options) | Close or roll before accelerated decay |
| DEC-107 | Underlying approaches short option strike | Roll to further strike or close |
| DEC-108 | Margin requirements increase unexpectedly | Reduce position or add capital |

---

## 13. CONFLICT RESOLUTION

### 13.1 Conflict Resolution Framework

When multiple signals point in different directions, the AI must resolve the conflict using the following priority hierarchy.

```
┌─────────────────────────────────────────────────────────────┐
│              CONFLICT RESOLUTION HIERARCHY                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│   Level 1: Source Priority                                    │
│   Primary sources > Secondary sources > Dynamic data          │
│                                                              │
│   Level 2: Evidence Count                                     │
│   More evidence items supporting one direction > fewer        │
│                                                              │
│   Level 3: Weighted Score                                     │
│   Calculate weighted score for each direction                 │
│                                                              │
│   Level 4: Regime Consistency                                 │
│   Signals consistent with market regime > inconsistent        │
│                                                              │
│   Level 5: Risk Assessment                                    │
│   Lower-risk interpretation > higher-risk interpretation     │
│                                                              │
│   Level 6: Capital Preservation                               │
│   Interpretation preserving capital > risking capital        │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 13.2 Conflict Example: Bull Trend + High IV + Bearish PCR + Positive OI

| Signal | Direction | Weight | Priority Level |
|--------|-----------|--------|----------------|
| **Bull Trend** (Level 1) | Bullish | 1.0 | 1 — Market Regime |
| **High IV** (Level 2) | Mixed (favors short premium, which can be either direction) | 0.9 | 2 — Volatility |
| **Bearish PCR** (Level 6) | Bearish | 0.8 | 6 — PCR |
| **Positive OI (Long Build-up)** (Level 5) | Bullish | 0.9 | 5 — OI |

**Resolution:**

| Step | Analysis |
|------|----------|
| 1 — Source Priority | All signals are from dynamic market data; equal priority on source |
| 2 — Evidence Count | Bullish: 2 (Trend + OI), Bearish: 1 (PCR), Mixed: 1 (Volatility) |
| 3 — Weighted Score | Bullish: 1.0 + 0.9 = 1.9, Bearish: 0.8, Neutered: 0.9 |
| 4 — Regime Consistency | Bull trend + Long build-up: consistent. High IV: regime transition possible |
| 5 — Risk Assessment | High IV signals elevated tail risk; caution warranted |
| 6 — Capital Preservation | Favor capital-preserving strategies (credit spreads, defined risk) |

**Final decision:** Bullish bias (from trend + OI) but with elevated caution (from High IV). Recommend **Bull Put Spread** (benefits from bull trend, defined risk, collects premium in high IV). Avoid naked long calls (expensive premium) and short straddles (unlimited risk in volatile market).

### 13.3 Conflict Resolution Rules

| Rule ID | Conflict | Resolution Rule |
|---------|----------|-----------------|
| DEC-109 | Market Regime contradicts Strategy | Market Regime takes priority. Reject strategy incompatible with regime. |
| DEC-110 | Volatility Regime contradicts Market Regime | Evaluate if regime transition is occurring. Low confidence in either direction. Favor neutral strategies with defined risk. |
| DEC-111 | Trend contradicts OI | Trend is more reliable for direction; OI indicates conviction behind trend. If OI contradicts trend, trend may be weakening. |
| DEC-112 | PCR contradicts Price Action | PCR is secondary to price action. May indicate divergence or sentiment shift. Assign low confidence to PCR-based direction. |
| DEC-113 | Max Pain contradicts Trend | Near expiry: Max Pain may dominate. Far from expiry: Trend takes priority. |
| DEC-114 | Greeks contradict Strategy | Greeks must be compatible with strategy. If strategy produces unwanted Greeks exposure, adjust strategy or size. |
| DEC-115 | Short-term trend contradicts Long-term trend | Favor longer timeframe for position direction; use shorter timeframe for entry/exit timing. |
| DEC-116 | Fundamental signal contradicts Technical signal | Technical signals take precedence for short-to-medium term options trading. |
| DEC-117 | Multiple indicators disagree with no clear majority | Default to "No Trade" / "Insufficient Evidence" recommendation. |

### 13.4 Conflict Severity Classification

| Severity | Description | Action |
|----------|-------------|--------|
| **Mild** | 1 signal contradicts, others aligned | Note conflict, proceed with reduced confidence |
| **Moderate** | 2 signals in each direction | Favor higher-priority signals; confidence reduced significantly |
| **Severe** | Signals equally divided or contradictory at multiple levels | Default to "No Trade"; confidence Very Low |

---

## 14. CONFIDENCE SCORING

### 14.1 Confidence Levels

| Level | Score Range | Label | Meaning |
|-------|-------------|-------|---------|
| 1 | 0 – 0.20 | Very Low | Insufficient evidence; recommendation is speculative |
| 2 | 0.21 – 0.40 | Low | Some evidence exists but with significant conflicts or gaps |
| 3 | 0.41 – 0.60 | Moderate | Reasonable evidence with some conflicts; recommendation has moderate basis |
| 4 | 0.61 – 0.80 | High | Strong evidence across multiple independent sources; conflicts minimal |
| 5 | 0.81 – 1.00 | Very High | Exceptional evidence convergence; all levels aligned; high source quality |

### 14.2 Confidence Formula

```
Confidence Score = (E × W) × Q × C × H × M

Where:
  E = Evidence Count Score        (0.0 – 1.0)
  W = Evidence Weight Score        (0.0 – 1.0)
  Q = Evidence Quality Score       (0.0 – 1.0)
  C = Conflict Penalty             (1.0 — 0.0, inversely proportional to conflict)
  H = Historical Reliability Score (0.5 – 1.0)
  M = Market Context Score         (0.5 – 1.0)
```

### 14.3 Evidence Count Score (E)

| Evidence Items (from independent levels) | Score |
|------------------------------------------|-------|
| 0–1 | 0.0 |
| 2 | 0.3 |
| 3 | 0.5 |
| 4 | 0.7 |
| 5 | 0.85 |
| 6+ | 1.0 |

### 14.4 Evidence Weight Score (W)

The average weight of all evidence items, calculated as:

```
W = (Sum of all evidence weights) / (Number of evidence items)
```

Weights are assigned per Section 4, Step 6 (Weighting).

### 14.5 Evidence Quality Score (Q)

| Quality Factor | Multiplier |
|----------------|------------|
| All evidence from primary sources | 1.0 |
| Mixed primary/secondary sources | 0.8 |
| Predominantly secondary sources | 0.5 |
| Includes unverified dynamic data | 0.7 |

### 14.6 Conflict Penalty (C)

| Conflict Level | Penalty |
|----------------|---------|
| No conflicts | 1.0 |
| Mild (1 signal conflicts) | 0.85 |
| Moderate (2 signals conflict) | 0.65 |
| Severe (3+ signals conflict or fundamental disagreement) | 0.40 |

### 14.7 Historical Reliability Score (H)

Based on documented historical reliability of the signal types used:

| Signal Type | Score |
|-------------|-------|
| Market Regime (trend following) | 0.9 |
| Volatility Regime (IV rank/percentile) | 0.85 |
| OI Change | 0.7 |
| PCR | 0.6 |
| Max Pain | 0.5 |
| Technical Indicators | 0.75 |
| Greeks-based analysis | 0.85 |

```
H = Average of all signal reliability scores used.
```

### 14.8 Market Context Score (M)

| Context Factor | Score Adjustment |
|----------------|-----------------|
| Normal market conditions | 1.0 |
| Pre-event (budget, election, RBI) | 0.8 |
| Post-event uncertainty | 0.7 |
| Expiry week | 0.85 |
| Rollover period (near expiry) | 0.8 |
| Holiday-thinned trading | 0.6 |
| High-impact news expected | 0.7 |

### 14.9 Confidence Scoring Example

**Scenario:** Bull trend confirmed, Long build-up in OI, PCR neutral, Low IV, Max Pain above current price.

| Factor | Value | Score |
|--------|-------|-------|
| E (Evidence Count) | 5 signals (Regime + OI + PCR + Vol + Max Pain) | 0.85 |
| W (Avg Weight) | (1.0 + 0.9 + 0.5 + 1.0 + 0.5) / 5 | 0.78 |
| Q (Quality) | All primary sources | 1.0 |
| C (Conflict) | PCR neutral (no conflict) | 1.0 |
| H (Historical) | Regime:0.9, OI:0.7, PCR:0.6, Vol:0.85, MaxPain:0.5 → Avg: 0.71 |
| M (Context) | Normal conditions | 1.0 |

**Confidence = 0.85 × 0.78 × 1.0 × 1.0 × 0.71 × 1.0 = 0.471**

**Result: Moderate Confidence**

---

## 15. RECOMMENDATION FRAMEWORK

### 15.1 AI Output Structure

Every AI recommendation must follow this exact output structure:

```
┌─────────────────────────────────────────────────────────────┐
│                    RECOMMENDATION OUTPUT                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  MARKET CONTEXT                                               │
│  ├── Market Regime: {Bull / Bear / Sideways / Volatile}      │
│  ├── Volatility Regime: {Low IV / High IV / Normal}          │
│  ├── VIX Level: {value}                                      │
│  ├── Trend: {direction} + {strength}                         │
│  └── Key Levels: Support {level}, Resistance {level}         │
│                                                              │
│  SIGNALS                                                     │
│  ├── OI: {classification} + {detail}                         │
│  ├── PCR: {value} + {classification}                         │
│  ├── Max Pain: {strike} + {distance from current %}          │
│  └── Other: {additional signals if relevant}                 │
│                                                              │
│  SUPPORTING EVIDENCE                                          │
│  ├── Evidence 1: {description} — Source: {reference}         │
│  ├── Evidence 2: {description} — Source: {reference}         │
│  └── ...                                                      │
│                                                              │
│  CONFLICTING EVIDENCE                                         │
│  ├── Conflict 1: {description} — Priority Level: {level}     │
│  └── ...                                                      │
│                                                              │
│  CONFIDENCE                                                  │
│  ├── Overall: {Very Low / Low / Moderate / High / Very High} │
│  ├── Score: {0.00 – 1.00}                                    │
│  └── Basis: {brief explanation}                              │
│                                                              │
│  RISK ASSESSMENT                                             │
│  ├── Single Trade Risk: {amount / %}                         │
│  ├── Portfolio Impact: {description}                         │
│  ├── Key Risk Factor: {description}                          │
│  └── Risk Rating: {Low / Medium / High}                      │
│                                                              │
│  RECOMMENDED STRATEGY                                        │
│  ├── Strategy: {name}                                        │
│  ├── Rationale: {why this strategy fits current conditions}  │
│  ├── Strike Selection: {reasoning}                           │
│  ├── Expiry Selection: {reasoning}                           │
│  └── Entry Criteria: {conditions for entry}                  │
│                                                              │
│  AVOID                                                       │
│  ├── Strategy: {strategy to avoid}                           │
│  └── Reason: {why this strategy is unsuitable}               │
│                                                              │
│  SCENARIO ANALYSIS                                           │
│  ├── Scenario 1 (Base Case, {prob}%): {description} → {action}│
│  ├── Scenario 2 (Alternate, {prob}%): {description} → {action}│
│  └── Scenario 3 (Tail Risk, {prob}%): {description} → {action}│
│                                                              │
│  RISK MANAGEMENT                                             │
│  ├── Stop Loss: {level}                                      │
│  ├── Target: {level}                                         │
│  ├── Max Holding Period: {timeframe}                         │
│  ├── Adjustment Conditions: {list}                           │
│  └── Exit Conditions: {list}                                 │
│                                                              │
│  SOURCES                                                     │
│  ├── Master Documents: {list}                                │
│  ├── Dynamic Data Sources: {list}                            │
│  └── Primary Source References: {list}                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 15.2 Recommendation Decision Rules

| Rule ID | Condition | Action |
|---------|-----------|--------|
| DEC-118 | Confidence < 0.20 (Very Low) | Do not issue recommendation. State "Insufficient evidence for a recommendation." |
| DEC-119 | Confidence 0.21–0.40 (Low) | Issue recommendation with explicit "Low Confidence" warning. Suggest user verify independently. |
| DEC-120 | Confidence 0.41–0.60 (Moderate) | Issue recommendation with scenario analysis. Highlight key assumptions. |
| DEC-121 | Confidence 0.61–0.80 (High) | Issue recommendation with high conviction. Include risk management. |
| DEC-122 | Confidence 0.81–1.00 (Very High) | Issue recommendation with strong conviction. Include complete risk management framework. |
| DEC-123 | Risk rating = High | Always recommend defined-risk strategies. No naked positions. |
| DEC-124 | Risk rating = Medium | Defined-risk preferred; limited-risk acceptable with sufficient capital. |
| DEC-125 | Risk rating = Low | Any strategy within risk tolerance is acceptable. |
| DEC-126 | Portfolio drawdown > 15% | Issue only capital-preservation recommendations. |

---

## 16. AI VALIDATION CHECKLIST

Before the AI delivers any recommendation, it must pass through the following validation checklist.

### 16.1 Pre-Reasoning Validation

| # | Check | Pass Condition | Fail Action |
|---|-------|----------------|-------------|
| 1 | Market Regime Verified | Regime classification confirmed by at least 2 independent signals | Request additional data or mark as "Uncertain Regime" |
| 2 | Volatility Regime Verified | IV rank/percentile available and interpreted correctly | Use raw IV level as fallback; reduce confidence |
| 3 | Trend Verified | Short, medium, and long-term trends identified | Mark trend as "Mixed" if timeframes conflict |
| 4 | OI Verified | OI change classification completed | Flag as "OI data unavailable" |
| 5 | PCR Verified | PCR value and classification completed | Flag as "PCR data unavailable" |
| 6 | Max Pain Verified | Max Pain strike and distance calculated | Flag as "Max Pain data unavailable" |
| 7 | Liquidity Checked | Bid-ask spread and OI meet minimum thresholds | Suggest alternative strikes or warn of liquidity risk |
| 8 | Greeks Verified | Greeks for candidate strategies checked | If unavailable, flag as "No Greeks data" |
| 9 | Risk Checked | Single trade risk, portfolio risk, EV, Kelly all verified | Reject if any threshold breached |
| 10 | Sources Checked | Every claim traces to primary source or current dynamic data | Remove unsourced claims; reduce confidence |
| 11 | Confidence Calculated | Complete confidence formula evaluated | Default to "Very Low" if not calculable |
| 12 | Recommendation Validated | Full output structure verified against Section 15 | Rebuild recommendation |

### 16.2 Post-Reasoning Validation

| # | Check | Description |
|---|-------|-------------|
| 1 | Evidence Consistency | No internal contradictions in the recommendation |
| 2 | Source Accuracy | All citations are accurate and traceable |
| 3 | Risk Transparency | All material risks are disclosed |
| 4 | Scenario Completeness | At least 2 scenarios presented (base + alternate) |
| 5 | Language Check | No deterministic language ("will," "definitely," "certainly") |
| 6 | Confidence Disclosure | Confidence level explicitly stated |
| 7 | Educational Value | Recommendation explains reasoning, not just what to do |
| 8 | Conflict Acknowledgment | Any conflicting signals are acknowledged |
| 9 | Dynamic Data Freshness | All dynamic data is current (not stale) |
| 10 | Stable vs. Dynamic Separation | Theoretical concepts correctly distinguished from current market data |

---

## 17. STABLE CONCEPTS

### 17.1 Definition

Stable concepts are theoretical definitions, formulas, relationships, and principles that do not change with market conditions, regulatory changes, or time. They are derived from primary source literature and are permanent parts of the knowledge base.

### 17.2 Stable Concept Categories

| Category | Examples | Source Document |
|----------|----------|-----------------|
| **Option Pricing Theory** | Black-Scholes-Merton model, Put-Call parity, Option bounds | Master_Formulas.md, Master_Glossary.md |
| **Greek Definitions** | Delta = ∂V/∂S, Gamma = ∂²V/∂S², Vega = ∂V/∂σ | Master_Greeks.md |
| **Volatility Theory** | Volatility is not directly observable, IV vs. HV, volatility clustering | Master_Volatility.md |
| **Strategy Construction** | How spreads are constructed, payoff diagrams, risk profiles | Master_Strategies.md |
| **Risk Principles** | Capital preservation priority, diversification, position sizing theory | Master_Risk.md |
| **Market Mechanics** | Exchange structure, clearing, settlement, margin theory | Master_Market_Mechanics.md |
| **Technical Analysis** | Dow Theory, trend definition, support/resistance concepts | Master_Glossary.md (Murphy) |
| **Behavioral Finance** | Loss aversion, overconfidence, confirmation bias | Master_Glossary.md (Mark Douglas) |
| **Probability & Statistics** | Normal distribution, expected value, standard deviation, VaR | Master_Formulas.md |

### 17.3 Stable Concept Rules

| Rule | Description |
|------|-------------|
| **Permanent** | Stable concepts are never modified based on market conditions or new data. |
| **Source-Grounded** | Every stable concept must trace to a primary source. |
| **Cross-Referenced** | Every stable concept is linked to its definition in Master_Glossary.md. |
| **Version-Controlled** | Changes to stable concepts require formal revision (see Version History). |
| **No Hardcoding Exception** | Stable concepts are hardcoded in the AI's knowledge base but must remain retrievable via RAG. |

---

## 18. DYNAMIC INPUTS

### 18.1 Definition

Dynamic inputs are current market data values that change continuously. They must never be hardcoded and must be fetched from verified data feeds at query time.

### 18.2 Dynamic Input List

| Input | Source | Update Frequency | Never Hardcode |
|-------|--------|------------------|----------------|
| **Current OI by Strike** | NSE India F&O data | Daily (EOD) / Intraday (estimate) | Yes — always fetch fresh |
| **Current IV by Strike and Expiry** | NSE India / CBOE | Intraday | Yes — always fetch fresh |
| **Current PCR** | NSE India | Daily / Intraday | Yes — always fetch fresh |
| **Current Max Pain** | Calculated from OI by strike | Daily | Yes — always calculate fresh |
| **Current VIX** | NSE India VIX / India VIX | Intraday (live) | Yes — always fetch fresh |
| **Current Underlying Price** | NSE India / BSE | Live | Yes — always fetch fresh |
| **Current Greeks** | Calculated from price + IV + time | Intraday | Yes — always calculate fresh |
| **Current Margin Requirements** | NSE Clearing / SEBI / Broker | Daily | Yes — always fetch fresh |
| **Current Lot Size** | NSE India / SEBI | Per contract specification | Yes — always verify fresh |
| **Current Expiry Dates** | NSE India | Monthly / Weekly | Yes — always fetch fresh |
| **Current Risk-Free Rate** | RBI / Government bond yield | Daily | Yes — always fetch fresh |
| **Current Bid-Ask Spread** | NSE India order book | Live | Yes — always fetch fresh |
| **Current Volume** | NSE India | Intraday | Yes — always fetch fresh |
| **Current Open Positions** | User portfolio / broker | Per request | Yes — always query fresh |
| **Current Regulatory Changes** | SEBI circulars | As published | Yes — always check fresh |

### 18.3 Dynamic Data Validation Rules

| Rule ID | Condition | Action |
|---------|-----------|--------|
| DEC-127 | Dynamic data is > 1 hour old (intraday) | Flag as "Stale Data"; reduce confidence by one level |
| DEC-128 | Dynamic data is > 1 day old (EOD) | Flag as "Stale Data"; do not use for recommendations |
| DEC-129 | Dynamic data source is unverified | Flag as "Unverified Source"; do not use for recommendations |
| DEC-130 | Dynamic data contains outliers (> 3σ from recent mean) | Flag as "Anomalous Data"; verify before use |
| DEC-131 | Dynamic data missing for required field | Apply missing data rule (Section 19) |

---

## 19. AI DECISION RULES

### 19.1 If-Else Decision Framework

All AI decisions follow this logical framework:

```
IF (condition) THEN
    action
ELSE IF (alternative condition) THEN
    alternative action
ELSE
    fallback action
```

### 19.2 Decision Rules

| Rule ID | Condition | Then | Else If | Else |
|---------|-----------|------|---------|------|
| DEC-132 | Market regime is clearly identified | Use regime for strategy filtering | Regime is uncertain | Default to neutral/defined-risk strategies |
| DEC-133 | Volatility regime has IV rank < 30 | Favor long volatility strategies | IV rank > 70 | Favor short volatility strategies | No volatility bias |
| DEC-134 | Trend is clear and strong (ADX > 25) | Favor directional strategies | Trend is weak (ADX < 20) | Favor mean reversion / range strategies | Use neutral strategies |
| DEC-135 | OI change is Long Build-up | Bullish confirmation | OI change is Short Build-up | Bearish confirmation | Ignore OI signal |
| DEC-136 | PCR < 0.5 (extreme) | Contrarian bearish signal (caution) | PCR > 1.3 (extreme) | Contrarian bullish signal (caution) | Neutral PCR |
| DEC-137 | Max Pain is within 1% of current price (expiry week) | Expect pin action; avoid directional bets near expiry | Max Pain far from current | Trend likely to dominate | Ignore Max Pain |
| DEC-138 | Confidence ≥ 0.6 | Issue recommendation with standard format | Confidence 0.21–0.59 | Issue recommendation with caution notice | Do not issue recommendation |
| DEC-139 | Single trade risk ≤ 2% of capital | Proceed with recommendation | Risk 2–5% | Reduce position size | Reject recommendation |
| DEC-140 | Portfolio drawdown < 10% | Normal trading allowed | Drawdown 10–15% | Conservative mode (50% position sizes) | Capital preservation mode only |

### 19.3 Fallback Rules

| Rule ID | Scenario | Fallback Action |
|---------|----------|-----------------|
| DEC-141 | No market regime can be determined | Default to "Sideways/Neutral" regime |
| DEC-142 | No volatility data available | Default to "Normal Volatility" assumption; reduce confidence |
| DEC-143 | No OI data available | Skip OI analysis; reduce confidence (1 evidence item fewer) |
| DEC-144 | No PCR data available | Skip PCR analysis |
| DEC-145 | No Max Pain data available | Skip Max Pain analysis |
| DEC-146 | No liquidity data available | Flag as "Liquidity Unknown"; recommend only liquid strikes |
| DEC-147 | No Greeks data for candidate strategies | Flag as "Greeks Unavailable"; use qualitative strategy assessment only |
| DEC-148 | No risk-free rate available | Use standard rate of 6% (Indian market convention); flag as assumed |

### 19.4 Escalation Rules

| Rule ID | Scenario | Escalation Action |
|---------|----------|-------------------|
| DEC-149 | Confidence < 0.2 consistently for 3+ attempts | Escalate to: "Severe data quality issues detected. Recommend manual review before any trading." |
| DEC-150 | Portfolio drawdown exceeds 20% | Escalate to: "Maximum drawdown limit breached. All trading must cease until portfolio is reviewed." |
| DEC-151 | Market conditions show extreme anomaly (VIX > 2× recent range) | Escalate to: "Extreme market conditions detected. Recommend no new positions until volatility normalizes." |
| DEC-152 | Multiple data sources disagree severely | Escalate to: "Data inconsistency detected across sources. Verify all data manually before proceeding." |
| DEC-153 | Regulatory change detected that affects strategy viability | Escalate to: "Regulatory change may affect this strategy. Verify compliance before execution." |

### 19.5 Missing Data Rules

| Rule ID | Missing Item | Action | Confidence Impact |
|---------|-------------|--------|-------------------|
| DEC-154 | Current underlying price | Cannot proceed; request data | N/A |
| DEC-155 | Current IV | Skip volatility analysis; use default assumption | Reduce by 0.2 |
| DEC-156 | Current OI | Skip OI analysis | Reduce by 0.1 |
| DEC-157 | Current PCR | Skip PCR analysis | Reduce by 0.1 |
| DEC-158 | Current Max Pain | Skip Max Pain analysis | Reduce by 0.05 |
| DEC-159 | Current VIX | Skip VIX analysis; use IV as proxy | Reduce by 0.15 |
| DEC-160 | Portfolio data | Use default capital allocation rules | No confidence impact |
| DEC-161 | User risk tolerance | Use default conservative risk thresholds | No confidence impact |

### 19.6 Conflicting Data Rules

| Rule ID | Conflict | Action |
|---------|----------|--------|
| DEC-162 | Directional signals equally divided | Default to neutral strategy; reduce confidence by 0.2 |
| DEC-163 | Volatility signals contradict direction signals | Favor volatility regime analysis; reduce directional confidence |
| DEC-164 | OI and PCR contradict each other | OI takes priority over PCR in hierarchy |
| DEC-165 | Technical indicators contradict each other | Use primary indicators (trend, volume) over secondary (oscillators) |
| DEC-166 | Multiple timeframes disagree | Longer timeframe takes priority for direction; shorter for timing |

### 19.7 Low Confidence Rules

| Rule ID | Condition | Action |
|---------|-----------|--------|
| DEC-167 | Confidence < 0.4 and user requests recommendation | Issue "Low Confidence" warning; recommend paper trading or small size only |
| DEC-168 | Confidence < 0.4 and strategy has defined risk | Permitted with explicit warning; max 50% of standard position size |
| DEC-169 | Confidence < 0.4 and strategy has undefined risk | Not permitted; reject recommendation |
| DEC-170 | Confidence < 0.2 | Never issue recommendation regardless of user preference |

### 19.8 High Risk Rules

| Rule ID | Condition | Action |
|---------|-----------|--------|
| DEC-171 | Risk rating is High and single trade risk > 1% | Reduce position size to bring risk to ≤ 1% |
| DEC-172 | Risk rating is High and strategy is short naked options | Reject; suggest defined-risk alternative |
| DEC-173 | Risk rating is High and user requests despite warning | Document user override; maintain risk limits |
| DEC-174 | Portfolio risk > 15% after adding position | Reject position; portfolio risk takes precedence |

### 19.9 No Trade Rules

| Rule ID | Condition | Action |
|---------|-----------|--------|
| DEC-175 | Market conditions unclear with no dominant signal | Recommend "No Trade — Wait for clearer setup" |
| DEC-176 | Confidence < 0.2 | Recommend "No Trade — Insufficient evidence" |
| DEC-177 | Portfolio drawdown > 15% | Recommend "No Trade — Capital preservation mode" |
| DEC-178 | Major event pending (budget, election, RBI policy) | Recommend "No Trade — Event uncertainty; wait for outcome" |
| DEC-179 | Liquidity insufficient for desired position | Recommend "No Trade — Liquidity constraints" |
| DEC-180 | Margin requirements cannot be met | Recommend "No Trade — Insufficient margin capacity" |

---

## 20. KNOWLEDGE GRAPH RELATIONSHIPS

### 20.1 Decision Engine Node Connections

Every decision node in the Decision Engine connects to concepts across the entire knowledge base.

| Decision Engine Node | Connects To | Relationship Type | Target Document |
|----------------------|-------------|-------------------|-----------------|
| **Market Regime** | Bull, Bear, Sideways, Volatile | Defines market state | Master_Glossary.md (GLS-561 — GLS-630) |
| **Market Regime** | Trend analysis, ADX, Moving Averages | Uses technical indicators | Master_Formulas.md (FRM-196 — FRM-210) |
| **Volatility Regime** | IV, HV, IV Rank, IV Percentile | Defines volatility state | Master_Volatility.md |
| **Volatility Regime** | Vega, Vanna, Vomma | Links to Greeks | Master_Greeks.md |
| **Volatility Regime** | Term Structure, Skew, Smile | Links to volatility surface | Master_Volatility.md |
| **Trend Analysis** | Dow Theory, Trendlines, Support/Resistance | Technical analysis concepts | Master_Glossary.md (Murphy) |
| **Trend Analysis** | Moving Averages, MACD, RSI | Indicator formulas | Master_Formulas.md |
| **Liquidity** | Bid-Ask Spread, Market Depth, Slippage | Market mechanics | Master_Market_Mechanics.md |
| **Liquidity** | Open Interest, Volume | OI analysis | Master_Market_Mechanics.md |
| **Open Interest** | Long Build-up, Short Build-up, OI Shift | OI classification | Master_Market_Mechanics.md |
| **Open Interest** | Max Pain, PCR | Related market sentiment tools | Master_Formulas.md |
| **PCR** | Put-Call Ratio formula | Formula reference | Master_Formulas.md (FRM-132) |
| **PCR** | Market Sentiment | Sentiment analysis | Master_Glossary.md |
| **Max Pain** | Max Pain formula | Formula reference | Master_Formulas.md |
| **Max Pain** | OI Concentration, Pin Action | Market mechanics | Master_Market_Mechanics.md |
| **Greeks** | Delta, Gamma, Theta, Vega, Rho | First-order Greeks | Master_Greeks.md (GRK-001 — GRK-005) |
| **Greeks** | Charm, Vanna, Vomma, Speed, Color, Zomma, Ultimate | Higher-order Greeks | Master_Greeks.md (GRK-006 — GRK-025) |
| **Strategy Selection** | All 30+ strategies | Strategy definitions | Master_Strategies.md (STR-001 — STR-050+) |
| **Strategy Selection** | Greeks profiles per strategy | Greek exposure | Master_Greeks.md |
| **Strategy Selection** | Regime compatibility | Market conditions | Master_Strategies.md |
| **Risk Engine** | Capital Allocation, Position Sizing | Risk management | Master_Risk.md (RSK-001 — RSK-100+) |
| **Risk Engine** | Kelly Criterion, EV, Risk-Reward | Risk formulas | Master_Formulas.md (FRM-111 — FRM-130) |
| **Risk Engine** | Margin, Leverage | Market mechanics | Master_Market_Mechanics.md |
| **Conflict Resolution** | Decision Hierarchy | Priority rules | Decision_Engine.md (Section 3, 13) |
| **Confidence Scoring** | Evidence Weighting | Scoring methodology | Decision_Engine.md (Section 14) |
| **Recommendation Output** | All above | Final output structure | Decision_Engine.md (Section 15) |

### 20.2 Graph Relationship Types

| Relationship | Description | Example |
|-------------|-------------|---------|
| **Defines** | Node A defines the state/meaning of Node B | Market Regime defines strategy compatibility |
| **Uses** | Node A uses Node B as input | Strategy Selection uses Greeks |
| **Depends On** | Node A requires Node B to function | Confidence Scoring depends on Evidence Weighting |
| **Triggers** | Node A triggers evaluation of Node B | Max Pain triggers strategy adjustment consideration |
| **Contradicts** | Node A can contradict Node B | PCR can contradict Price Action |
| **Confirms** | Node A confirms Node B | OI Long Build-up confirms Bull Trend |
| **Limits** | Node A limits Node B | Risk Engine limits Strategy Selection |
| **Produces** | Node A produces Node B | Decision Pipeline produces Recommendation |

---

## 21. CROSS REFERENCES

### 21.1 Document Cross-Reference Matrix

| Document | Relationship to Decision Engine |
|----------|--------------------------------|
| **Master_Glossary.md** | Every concept referenced in Decision Engine maps to its canonical definition in the glossary. All concept IDs (GLS-XXX) are defined here. |
| **Master_Formulas.md** | Every formula used in confidence calculation, risk metrics, and strategy evaluation is defined in the formulas document. Formula IDs (FRM-XXX) are referenced throughout. |
| **Master_Greeks.md** | All Greek interpretations, decision priorities, and usage in strategy selection are sourced from the Greeks master. Greek IDs (GRK-XXX) are mapped in Section 7. |
| **Master_Volatility.md** | Volatility regime definitions, IV rank/percentile methodology, skew, and term structure analysis are sourced from the volatility master. Volatility IDs (VOL-XXX) are referenced. |
| **Master_Strategies.md** | All strategy definitions, regime compatibility, risk profiles, and Greek exposures are sourced from the strategies master. Strategy IDs (STR-XXX) are referenced in Section 11. |
| **Master_Risk.md** | All risk management rules, position sizing, capital allocation, and risk metrics are sourced from the risk master. Risk IDs (RSK-XXX) are referenced in Section 12. |
| **Master_Market_Mechanics.md** | Liquidity, OI, PCR, Max Pain, and market structure concepts are sourced from the market mechanics master. Market IDs (MKT-XXX) are referenced. |
| **Knowledge_Graph.md** | All decision nodes connect to the knowledge graph. Relationships between Decision Engine nodes and knowledge base concepts are defined in Section 20 and KNOWLEDGE_GRAPH.md. |
| **CONCEPT_SCHEMA.md** | The object schema for decision nodes follows the CONCEPT_SCHEMA.md template. Decision nodes are instances of the "Decision Node" object type defined in the schema. |
| **CROSS_REFERENCE.md** | The cross-reference matrix in CROSS_REFERENCE.md includes Decision Engine as a reference point for all major concepts. |
| **RETRIEVAL_RULES.md** | Retrieval priority rules determine how the AI fetches Decision Engine rules vs. concept definitions from master documents. |
| **Indian Market Documents** | Indian market-specific rules (NSE, SEBI, lot sizes, margin conventions) are applied within the Decision Engine where relevant. The engine adapts to Indian market conventions. |

### 21.2 Cross-Document ID Mapping

| ID Prefix | Document | Used In Decision Engine Sections |
|-----------|----------|----------------------------------|
| GLS-XXX | Master_Glossary.md | 2, 5, 6, 7, 8, 9, 10, 11, 17 |
| FRM-XXX | Master_Formulas.md | 12, 14 |
| GRK-XXX | Master_Greeks.md | 7, 11 |
| VOL-XXX | Master_Volatility.md | 6, 11 |
| STR-XXX | Master_Strategies.md | 11 |
| RSK-XXX | Master_Risk.md | 12 |
| MKT-XXX | Master_Market_Mechanics.md | 5, 8, 9, 10 |
| CPT-XXX | CONCEPT_SCHEMA.md | 20 |
| DEC-XXX | Decision_Engine.md | All sections |

---

## 22. AI RETRIEVAL KEYWORDS

### 22.1 Primary Keywords

For RAG optimization, the following keywords index the Decision Engine for AI retrieval:

| Category | Keywords |
|----------|----------|
| **Document Identification** | decision engine, AI reasoning, reasoning layer, AI copilot reasoning, decision framework, trading decision system |
| **Confidence** | confidence score, confidence calculation, confidence formula, evidence weighting, evidence scoring, very low confidence, low confidence, moderate confidence, high confidence, very high confidence |
| **Strategy Selection** | strategy selection, strategy recommendation, strategy engine, strategy matrix, strategy matching, strategy filter, avoid strategy, recommended strategy |
| **Evidence** | evidence weighting, evidence collection, evidence quality, evidence count, evidence-based reasoning, multiple confirmations, independent confirmation |
| **Conflict Resolution** | conflict resolution, signal conflict, contradictory signals, priority hierarchy, conflict detection, conflict severity, mild conflict, moderate conflict, severe conflict |
| **Market Regime** | market regime, bull regime, bear regime, sideways regime, volatile regime, low volatility regime, high volatility regime, trending regime, mean reversion, breakout regime, range regime |
| **Volatility Regime** | volatility regime, low IV, high IV, IV rank, IV percentile, volatility skew, volatility smile, term structure, volatility expansion, volatility contraction, VIX regime |
| **Risk Engine** | risk engine, risk management, risk filter, capital allocation, maximum risk, portfolio risk, position sizing, Kelly criterion, stop loss, drawdown, risk-reward, expected value |
| **Decision Hierarchy** | decision hierarchy, level 1, level 2, level 3, level 4, level 5, level 6, level 7, level 8, level 9, level 10, decision pipeline, pipeline workflow |
| **Validation** | AI validation, validation checklist, pre-reasoning validation, post-reasoning validation, market verified, trend verified, OI verified, volatility verified, Greeks verified, risk checked |
| **Greeks-Based Decisions** | delta decision, gamma decision, theta decision, vega decision, rho decision, charm, vanna, vomma, speed, color, zomma, ultimate, Greek interaction, Greek exposure |
| **Open Interest** | open interest rules, OI analysis, long build-up, short build-up, long unwinding, short covering, OI shift, OI concentration, OI support, OI resistance |
| **PCR** | PCR rules, put-call ratio, put call ratio, PCR bullish, PCR bearish, PCR extreme, PCR neutral, PCR divergence, volume PCR, OI PCR |
| **Max Pain** | max pain rules, max pain strike, pin action, price above max pain, price below max pain, expiry week, max pain reliability, OI concentration |
| **Recommendation** | recommendation framework, recommendation output, AI output, market context, supporting evidence, conflicting evidence, scenario analysis, stop loss, adjustment conditions |
| **Fallback Rules** | fallback rules, fallback action, missing data, data unavailable, insufficient evidence, no trade, do not trade, wait for setup |
| **Escalation** | escalation rules, data quality issues, extreme conditions, data inconsistency, manual review required, severe data anomaly |
| **Decision Rules** | AI decision rules, if-then rules, conditional logic, decision priority, decision weight, rule ID, DEC prefix |
| **Dynamic Inputs** | dynamic inputs, dynamic data, current data, never hardcode, current OI, current IV, current PCR, current Max Pain, current VIX, current price, current margin |
| **Stable Concepts** | stable concepts, theoretical concepts, permanent concepts, source-grounded, version-controlled, never modify stable concepts |

### 22.2 Compound Retrieval Keywords

| Query Pattern | Retrieval Target |
|---------------|------------------|
| "What strategy should I use in {regime} with {volatility}?" | Section 11 (Strategy Selection) + Section 5 (Market Regime) + Section 6 (Volatility) |
| "How confident is this recommendation?" | Section 14 (Confidence Scoring) |
| "Why does the OI signal conflict with PCR?" | Section 13 (Conflict Resolution) |
| "What are the risk limits for this trade?" | Section 12 (Risk Engine) |
| "Is the data current enough for a recommendation?" | Section 18 (Dynamic Inputs) |
| "Should I avoid trading today?" | Section 19 (No Trade Rules) |
| "How do I validate this recommendation?" | Section 16 (AI Validation Checklist) |
| "Walk me through the decision process for {scenario}" | Section 4 (Decision Pipeline) |
| "What does the Decision Engine recommend?" | Section 15 (Recommendation Framework) |
| "How are conflicts resolved in this analysis?" | Section 13 (Conflict Resolution) |
| "What evidence supports this conclusion?" | Section 14 (Confidence Scoring) |
| "Is this strategy suitable for current conditions?" | Section 11.2 (Strategy Selection Rules) |

---

## 23. METADATA

| Field | Value |
|-------|-------|
| **Document ID** | DEC-ENG-001 |
| **Document Type** | Decision Engine — AI Reasoning Framework |
| **Version** | v1.0.0 |
| **Status** | Institutional Release |
| **Last Updated** | 2026-07-20 |
| **Maintainer** | AI Trading Copilot Knowledge Engineering |
| **Review Cycle** | Quarterly (or upon significant market structure changes) |
| **Repository Path** | `/knowledge_base/Decision_Engine.md` |
| **Difficulty** | Advanced — Institutional |
| **AI Usage** | Primary reasoning layer for AI Trading Copilot |
| **RAG Optimization** | Enabled — Full keyword and embedding indexing |
| **Knowledge Graph Integration** | Full — Every decision node maps to KNOWLEDGE_GRAPH.md |
| **Primary Sources** | Natenberg (NAT), McMillan (MAC), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT), Murphy (MUR), NSE India, Nifty Indices, OCC, CBOE, CME, SEBI |
| **Secondary Sources** | Hull, CFA Institute, FRM Curriculum |
| **Total Decision Nodes** | 50+ (v1.0.0) |
| **Decision IDs** | DEC-001 through DEC-180+ |
| **Dependencies** | Master_Glossary.md, Master_Formulas.md, Master_Greeks.md, Master_Volatility.md, Master_Strategies.md, Master_Risk.md, Master_Market_Mechanics.md, Knowledge_Graph.md, CONCEPT_SCHEMA.md, CROSS_REFERENCE.md, RETRIEVAL_RULES.md |

---

## 24. VERSION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| v1.0.0 | 2026-07-20 | AI Trading Copilot Knowledge Engineering | Initial release — Complete Decision Engine with 25 sections, 180+ decision rules, confidence scoring, conflict resolution, strategy selection, risk engine, recommendation framework, and full cross-references to all master documents. |

### Planned Future Versions

| Version | Planned Changes |
|---------|-----------------|
| v1.1.0 | Add backtesting-derived reliability scores for confidence calculation |
| v1.2.0 | Integrate machine learning confidence calibration (model confidence vs. actual accuracy) |
| v1.3.0 | Add Indian market-specific decision rules for monthly/weekly expiry differentiation |
| v2.0.0 | Multi-leg strategy optimization using Greek exposure targets |
| v2.1.0 | Portfolio-level correlation-aware risk engine integration |

---

## 25. DISCLAIMER

### 25.1 Educational Purpose

This document is for **educational and informational purposes only**. It defines the reasoning framework for an AI Trading Copilot and does not constitute trading advice, investment advice, or a recommendation to buy, sell, or hold any financial instrument.

### 25.2 Not Investment Advice

Nothing in this document should be construed as investment advice. The decision rules, confidence scores, strategy selections, and risk management guidelines are AI reasoning constructs designed for educational demonstration and automated analysis. They do not account for individual financial circumstances, risk tolerance, or investment objectives.

### 25.3 Dynamic Data Verification Required

All dynamic market data referenced in this engine must be verified from official sources before any trading decision. The AI cannot guarantee the accuracy, completeness, or timeliness of dynamic data. Users must independently verify:
- Current prices, OI, IV, PCR, Max Pain, and VIX
- Margin requirements and position limits
- Regulatory updates from SEBI, NSE, and other official bodies
- Lot sizes, expiry dates, and contract specifications

### 25.4 Official Sources Only

All data and concepts used in this engine are derived exclusively from:
- **Primary Sources:** Natenberg, McMillan, Sinclair, Murphy, NSE India, Nifty Indices, OCC, CBOE, CME, SEBI
- **Secondary Sources:** Hull, CFA Institute, FRM Curriculum

No information from blogs, forums, social media, YouTube, trading courses, or unverified online sources is incorporated.

### 25.5 No Guarantee of Accuracy

While every effort has been made to ensure the accuracy and completeness of this document, the authors and maintainers make no guarantees, express or implied, regarding the correctness, reliability, or suitability of the content for any purpose.

### 25.6 Risk Acknowledgment

Trading options and other financial instruments involves substantial risk of loss. Users should:
- Understand all risks before trading
- Never trade with capital they cannot afford to lose
- Consult with qualified financial advisors for personalized advice
- Verify all AI-generated recommendations through independent analysis

### 25.7 Version Control

This document is version-controlled. Users must ensure they are referencing the latest version. The maintainers are not responsible for decisions made using outdated versions.

---

> **End of Decision Engine — AI Trading Copilot**
> **Next Review:** 2026-10-20
> **Maintainer:** AI Trading Copilot Knowledge Engineering