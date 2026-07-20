# MASTER TRADING CHECKLISTS — AI Trading Copilot

> **Document Type:** Master Trading Checklists — Institutional Execution Handbook for Pre-Trade, At-Trade, and Post-Trade Decision Gate Validation
> **Version:** v1.0.0
> **Status:** Institutional Release
> **Last Updated:** 2026-07-20
> **Maintainer:** AI Trading Copilot Knowledge Engineering
> **RAG Optimization:** Enabled — Full keyword, embedding, and checklist-indexing
> **Knowledge Graph Integration:** Full — Every checklist maps as decision nodes in KNOWLEDGE_GRAPH.md
> **Primary Sources:** NSE India, SEBI, CME Education, OCC (Options Clearing Corporation), CBOE, NFA, CFA Institute
> **Secondary Sources:** McMillan (MAC), Natenberg (NAT), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT), Hull, Mark Douglas (MD), Market Wizards, Alpha Architect, Institutional Risk Management Papers
> **Total Checklists:** 20+ Categories, 300+ Individual Checks
> **Checklist IDs:** CHK-001 through CHK-300+

---

## TABLE OF CONTENTS

1. [Overview](#1-overview)
2. [Master Checklist Hierarchy](#2-master-checklist-hierarchy)
3. [Universal Trading Checklist](#3-universal-trading-checklist)
4. [Market Condition Checklist](#4-market-condition-checklist)
5. [Trade Qualification Checklist](#5-trade-qualification-checklist)
6. [Strategy Checklist](#6-strategy-checklist)
7. [Options Seller Checklist](#7-options-seller-checklist)
8. [Options Buyer Checklist](#8-options-buyer-checklist)
9. [Entry Checklist](#9-entry-checklist)
10. [Risk Checklist](#10-risk-checklist)
11. [Execution Checklist](#11-execution-checklist)
12. [Position Management Checklist](#12-position-management-checklist)
13. [Exit Checklist](#13-exit-checklist)
14. [Expiry Checklist](#14-expiry-checklist)
15. [Post Trade Review Checklist](#15-post-trade-review-checklist)
16. [Psychology Checklist](#16-psychology-checklist)
17. [Portfolio Checklist](#17-portfolio-checklist)
18. [Automation Checklist](#18-automation-checklist)
19. [AI Validation Checklist](#19-ai-validation-checklist)
20. [Institutional Best Practices](#20-institutional-best-practices)
21. [Common Errors](#21-common-errors)
22. [Common Violations](#22-common-violations)
23. [Professional Rules](#23-professional-rules)
24. [Decision Tree](#24-decision-tree)
25. [Cross References](#25-cross-references)
26. [Knowledge Graph Relationships](#26-knowledge-graph-relationships)
27. [AI Retrieval Keywords](#27-ai-retrieval-keywords)
28. [Metadata](#28-metadata)

---

## 1. OVERVIEW

### 1.1 Purpose

The MASTER_TRADING_CHECKLISTS document is the **universal checklist repository** for every trading activity within the AI Trading Copilot ecosystem. It consolidates every checklist used by institutional traders before, during, and after entering any position. This document serves as the **execution handbook** that governs decision gates at every stage of the trade lifecycle.

This is **not** strategy-specific guidance. This is a **universal professional checklist system** that applies across all strategies, instruments, markets, and trading styles.

### 1.2 Importance

| Reason | Explanation |
|--------|-------------|
| **Error Prevention** | Checklists prevent omission of critical steps under time pressure. Institutional trading errors are overwhelmingly caused by skipped checks, not lack of knowledge. |
| **Consistency** | Every trade, regardless of strategy or instrument, passes through the same validation gates, ensuring uniform quality standards. |
| **Discipline Enforcement** | Checklists enforce process adherence and prevent emotional override of rational decision-making. |
| **Audit Trail** | Completed checklists provide a documented audit trail for post-trade review and regulatory compliance. |
| **AI Grounding** | Checklists provide the AI with explicit validation gates that must be satisfied before any recommendation is issued. |
| **Knowledge Transfer** | Checklists encode institutional knowledge into repeatable procedures that are independent of individual trader experience. |
| **Stress Resilience** | Under market stress, cognitive load increases and working memory degrades. Checklists externalize the decision process, reducing reliance on memory. |

### 1.3 How AI Should Use Checklists

| Principle | Implementation |
|-----------|----------------|
| **Mandatory Gate** | Every AI recommendation must pass through the applicable checklists before delivery. No recommendation bypasses checklist validation. |
| **Sequential Processing** | Checklists must be processed in hierarchical order. Higher-level checks (Universal, Market) must pass before lower-level checks (Entry, Execution) are evaluated. |
| **Fail-Stop** | If any checklist item fails, the AI must either reject the recommendation, flag the failure with explicit reasoning, or reduce confidence proportionally. |
| **Context-Aware Selection** | The AI must select the appropriate subset of checklists based on trade type (buyer vs. seller), instrument (equity, index, futures, options), strategy, and market conditions. |
| **Confidence Integration** | Each failed checklist item reduces the overall recommendation confidence score. Multiple failures trigger automatic rejection. |
| **Audit Logging** | All checklist evaluations must be logged with pass/fail status and reasoning for audit and review purposes. |

### 1.4 How Human Traders Use Checklists

| Principle | Implementation |
|-----------|----------------|
| **Pre-Market Preparation** | All applicable checklists are reviewed before the market opens, not during live trading. |
| **Physical or Digital Form** | Checklists are maintained in a physical or digital format that allows systematic check-off. Memorization is insufficient. |
| **No Skipping** | Every item on the applicable checklist must be consciously addressed. No item is skipped because it is "obvious" or "always true." |
| **Time Pressure Protocol** | During fast markets, the trader prioritizes the Risk and Entry checklists. Universal and Market checks should already be completed pre-market. |
| **Post-Trade Reconciliation** | After the trade, the completed checklist is compared against the actual trade execution to identify any deviations. |
| **Periodic Review** | Checklists are reviewed periodically (quarterly) for relevance and completeness. Market structure changes may require checklist updates. |

### 1.5 Checklist Philosophy

```
┌─────────────────────────────────────────────────────────────┐
│                    CHECKLIST PHILOSOPHY                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. COMPLETENESS OVER EFFICIENCY                             │
│     • A checklist that misses a critical item is dangerous.  │
│     • Efficiency is gained through practice, not omission.   │
│                                                              │
│  2. SIMPLICITY OVER COMPLEXITY                               │
│     • Each item must be binary (pass/fail) or actionable.    │
│     • Items requiring subjective judgment are suspect.        │
│                                                              │
│  3. HIERARCHICAL PROCESSING                                  │
│     • Higher-level conditions constrain lower-level choices. │
│     • Market regime check before strategy selection.         │
│                                                              │
│  4. FAIL-STOP DESIGN                                         │
│     • Any failure blocks or modifies the decision.           │
│     • "Proceed with caution" is a valid non-binary outcome.  │
│                                                              │
│  5. REGULAR MAINTENANCE                                      │
│     • Checklists are living documents.                       │
│     • Post-incident reviews may add or modify items.         │
│                                                              │
│  6. NO MEMORIZATION                                          │
│     • The checklist is external, not in your head.           │
│     • The goal is to use it, not to memorize it.             │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 1.6 Institutional Execution Standards

| Standard | Requirement | Source |
|----------|-------------|--------|
| **Pre-Trade Validation** | Every trade must pass Universal, Market, Trade Qualification, and Risk checklists before entry. | CHK-MANDATE-001 |
| **At-Trade Validation** | Entry and Execution checklists must be evaluated at the time of trade. | CHK-MANDATE-002 |
| **Post-Trade Validation** | Position Management, Exit, and Post-Trade Review checklists apply after entry. | CHK-MANDATE-003 |
| **Buyer/Seller Specificity** | Options Buyer or Options Seller checklists must be applied based on trade direction. | CHK-MANDATE-004 |
| **Strategy Specificity** | The applicable Strategy Checklist must be selected and evaluated before trade. | CHK-MANDATE-005 |
| **Expiry Proximity** | Expiry Checklist must be evaluated when T ≤ 5 trading days. | CHK-MANDATE-006 |
| **Psychology Check** | Psychology Checklist must be evaluated before any trade if the trader has experienced a significant win or loss in the current session. | CHK-MANDATE-007 |
| **Portfolio Context** | Portfolio Checklist must be evaluated at least daily, and before any trade that changes net portfolio Greeks. | CHK-MANDATE-008 |
| **AI Gate** | AI Validation Checklist must be evaluated for every AI-generated recommendation. | CHK-MANDATE-009 |
| **Automation Gate** | Automation Checklist must be evaluated for every automated trading system or script. | CHK-MANDATE-010 |

---

## 2. MASTER CHECKLIST HIERARCHY

### 2.1 Architecture

The checklist architecture follows a hierarchical structure where each level is a prerequisite for the levels below it.

```
CHECKLIST HIERARCHY
═══════════════════════════════════════════════════════════════════

Level  0:  UNIVERSAL CHECKLIST               [Gate: Market Open? Expiry? Holiday?]
                │
                ▼
Level  1:  MARKET CONDITION CHECKLIST         [Gate: Regime? Trend? Volatility?]
                │
                ▼
Level  2:  TRADE QUALIFICATION CHECKLIST      [Gate: Edge? Probability? Risk/Reward?]
                │
                ▼
Level  3a: OPTIONS SELLER CHECKLIST              Level  3b: OPTIONS BUYER CHECKLIST
           [Gate: IV High? Theta? Premium?]  ─ ─ [Gate: IV Low? Catalyst? Gamma?]
                │                                           │
                ▼                                           ▼
Level  4:  STRATEGY CHECKLIST                 [Gate: Strategy-specific parameters]
                │
                ▼
Level  5:  ENTRY CHECKLIST                    [Gate: Price? Volume? Confirmation?]
                │
                ▼
Level  6:  RISK CHECKLIST                     [Gate: Max loss? Position size? Stress test?]
                │
                ▼
Level  7:  EXECUTION CHECKLIST                [Gate: Order type? Slippage? Spread?]
                │
                ▼
Level  8:  POSITION MANAGEMENT CHECKLIST      [Gate: Greeks? PnL? Adjustment? Roll?]
                │
                ▼
Level  9:  EXIT CHECKLIST                     [Gate: Profit target? Stop? Time stop?]
                │
                ▼
Level 10:  EXPIRY CHECKLIST                   [Gate: Assignment? Exercise? Roll?]
                │
                ▼
Level 11:  POST TRADE REVIEW CHECKLIST        [Gate: PnL? Discipline? Lessons?]
                │
                ▼
Level 12:  PSYCHOLOGY CHECKLIST               [Gate: Bias? Emotion? Discipline?]

PARALLEL CHECKLISTS (Apply continuously)
────────────────────────────────────────────
PORTFOLIO CHECKLIST           [Daily: Exposure? Greeks? Cash? Margin?]
AUTOMATION CHECKLIST          [Per-System: Inputs? APIs? Errors?]
AI VALIDATION CHECKLIST       [Per-Recommendation: Data freshness? Rules?]
```

### 2.2 Execution Order Rules

| Rule ID | Rule | Description |
|---------|------|-------------|
| CHK-HIER-001 | Top-Down Processing | Checklists must be processed from Level 0 downward. No Level N+1 check may pass if Level N fails. |
| CHK-HIER-002 | Mandatory Levels 0–2 | Universal, Market Condition, and Trade Qualification checklists are mandatory for ALL trades. |
| CHK-HIER-003 | Buyer/Seller Branch | After Level 2, the process branches: either Options Seller (3a) or Options Buyer (3b) based on trade direction. For multi-leg strategies, both may apply. |
| CHK-HIER-004 | Strategy Specificity | The exact Strategy Checklist (Level 4) depends on the selected strategy. Only the checklist for the intended strategy must be evaluated. |
| CHK-HIER-005 | Continuous Monitoring | Levels 8–12 are not one-time checks. Position Management is continuous. Expiry, Review, and Psychology are periodic. |
| CHK-HIER-006 | Post-Trade Gate | Levels 10, 11, and 12 are evaluated after the trade is closed, not before entry. |
| CHK-HIER-007 | Parallel Execution | Portfolio and Automation checklists run in parallel to the main hierarchy. AI Validation runs before every AI recommendation. |
| CHK-HIER-008 | Re-Evaluation Trigger | If any Level 0–2 condition changes significantly (market regime shift, volatility spike, economic event), re-evaluate from Level 0. |

---

## 3. UNIVERSAL TRADING CHECKLIST

**ID:** CHK-UNV-001  
**Mandatory For:** ALL trades, ALL strategies, ALL instruments  
**Timing:** Before every trading session, and before every trade  
**Purpose:** Ensure basic trading conditions are satisfied before any analysis begins

### 3.1 Market Status

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| UNV-001 | Is the market open for trading? | Current time is within regular trading hours for the target instrument. | Do not trade. Note market hours. | NSE India, Exchange Calendar |
| UNV-002 | Is today a trading holiday? | Date is not a scheduled market holiday. | Do not trade. No positions should be entered. | NSE India Holiday Calendar, SEBI |
| UNV-003 | Is today an expiry day for the target instrument? | If yes, confirm expiry settlement procedures are understood. | Reduce or close positions approaching expiry. Apply Expiry Checklist (CHK-EXP). | NSE India Expiry Calendar |
| UNV-004 | Is there a scheduled economic event today or tomorrow? | No high-impact event within 24 hours, OR position sized for event risk. | Reduce position size by 50%. Use defined-risk strategies only. | Economic Calendar, RBI, Fed, Budget |
| UNV-005 | Is there a corporate action on the underlying? | No dividend, stock split, or merger in the holding period, OR position adjusted for corporate action. | Review position for corporate action impact. Adjust strike/exercise. | NSE India Corporate Actions, SEBI |
| UNV-006 | Are trading hours standard for this instrument? | No early close, late open, or truncated session. | Adjust trading plan for truncated hours. Reduce position size. | Exchange Circulars |

### 3.2 Instrument & Contract

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| UNV-007 | Is the instrument actively traded? | Average daily volume > minimum threshold (e.g., 100 contracts for options). | Select alternative instrument or reduce position size. | NSE India, Exchange Data |
| UNV-008 | Is the contract specification known? | Lot size, tick size, expiry cycle, settlement method, margin requirements are confirmed. | Do not trade until contract specs are verified. | NSE India Contract Specs, SEBI |
| UNV-009 | Is the settlement type understood? | Cash-settled or physically settled confirmed. Physical settlement requires additional preparation. | If physically settled, confirm ability to deliver/take delivery. | NSE India, OCC, CME |
| UNV-010 | Are margin requirements confirmed? | Initial margin, maintenance margin, and exposure margin are calculated. | Do not trade if margin requirements exceed available margin. | NSE Clearing, SEBI, SPAN |

### 3.3 Account & Capital

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| UNV-011 | Is sufficient trading capital available? | Available capital > (position margin + buffer). | Reduce position size or skip trade. | PRF-001 |
| UNV-012 | Are position limits respected? | Position does not exceed exchange-mandated or broker-mandated position limits. | Reduce position to comply with limits. | SEBI Position Limits, NSE |
| UNV-013 | Is the broker/platform operational? | Broker API/terminal is responsive. No known system issues. | Do not trade until broker confirms system stability. | Broker Status |
| UNV-014 | Are transaction costs calculated? | Brokerage, STT, SEBI charges, GST, stamp duty, exchange fees are included in trade evaluation. | If costs exceed acceptable threshold, skip trade. | SEBI, NSE Fee Schedule |
| UNV-015 | Is tax treatment understood? | Tax implications of the trade (STT, capital gains, holding period) are known. | If tax impact materially changes trade expectancy, re-evaluate. | Income Tax Act, SEBI |

### 3.4 Trader Readiness

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| UNV-016 | Am I physically and mentally prepared? | No illness, sleep deprivation, emotional distress, or impairment. | Do not trade. Apply PRF-043. | PRF-043 |
| UNV-017 | Is my trading plan prepared for today? | Predefined plan for the session exists. | Prepare the plan before trading. Do not trade without a plan. | PRF-004 |
| UNV-018 | Have I reviewed open positions? | All open positions are reviewed for current status, risk, and any required actions. | Review open positions before entering new ones. | PRF-041 |
| UNV-019 | Is the journal ready for this trade? | Pre-trade notes, entry rationale, and exit criteria prepared. | Complete journal entry before trade. | PRF-041, PRF-047 |

---

## 4. MARKET CONDITION CHECKLIST

**ID:** CHK-MKT-001  
**Mandatory For:** ALL trades  
**Timing:** Before every trade; re-evaluate when conditions change  
**Purpose:** Confirm the current market environment and its suitability for the intended trade

### 4.1 Trend & Direction

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MKT-001 | Is the trend identified for all relevant timeframes? | Short-term (5–15 min), medium-term (1H–4H), and long-term (Daily) trend confirmed. | Flag as "Trend Unknown." Do not proceed with directional recommendation. | PRF-150, PRF-151, MUR |
| MKT-002 | Is the trend strength confirmed? | ADX > 25 for trending conditions; ADX < 20 for range conditions. | If ADX inconclusive (20–25), reduce conviction and favor neutral strategies. | MUR, FRM-196 |
| MKT-003 | Is the trade aligned with the dominant trend? | Directional trade aligns with medium-to-long-term trend. Counter-trend trade has documented justification. | If counter-trend without justification, reject trade. | PRF-032, PRF-150 |
| MKT-004 | Are key support and resistance levels identified? | Support and resistance levels are plotted for the relevant timeframe. | Identify levels before proceeding. Use multiple timeframe confirmation. | MUR, MAC |
| MKT-005 | Has any breakout/breakdown been confirmed by volume? | Breakout accompanied by above-average volume. False breakouts identified. | If volume does not confirm, treat as potential false breakout. Reduce conviction. | MUR |

### 4.2 Volatility Regime

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MKT-006 | Is the current volatility regime classified? | High, Low, or Normal volatility regime confirmed using ATR, Bollinger Bands, or VWAP bands. | Classify regime before strategy selection. | PRF-152, PRF-153 |
| MKT-007 | Is IV rank/percentile known? | IV rank and IV percentile calculated and classified. | If IV data unavailable, flag and reduce confidence. Volatility strategies require this data. | SVT Ch. 3, VOL-011 |
| MKT-008 | Is volatility term structure assessed? | Contango (VX futures > VIX) or backwardation (VX futures < VIX) confirmed. | If term structure unknown, reduce vega exposure until assessed. | SVT Ch. 6, CBOE |
| MKT-009 | Is volatility skew assessed? | Put skew, call skew, and risk reversal levels known. | If skew data unavailable, limit strategies to ATM or standard strikes. | SVT Ch. 6, NAT Ch. 14 |
| MKT-010 | Does the volatility regime match the intended strategy? | High IV → Favor short premium. Low IV → Favor long premium. Normal IV → All strategies viable. | If regime-strategy mismatch, select alternative strategy. | PRF-160 — PRF-169 |

### 4.3 Liquidity

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MKT-011 | Is the bid-ask spread acceptable? | Spread ≤ 5% of option premium for normal conditions; ≤ 10% for stressed conditions. | Select alternative strike with tighter spread. | PRF-100, PRF-105 |
| MKT-012 | Is the daily volume sufficient? | Average daily volume ≥ minimum threshold (e.g., 500 contracts for liquid index options). | Reduce position size or select more liquid instrument. | PRF-103 |
| MKT-013 | Is open interest sufficient at the target strike? | OI ≥ minimum threshold (e.g., 500 contracts). | Select alternative strike with higher OI. | PRF-101, PRF-104 |
| MKT-014 | Is market depth adequate for the intended position size? | Depth at bid/ask levels can absorb the intended order size without significant impact. | Reduce order size to match available depth, or use iceberg orders. | PRF-025 |
| MKT-015 | Is the liquidity provider (market maker) present? | Normal bid-ask spread and depth. Absence of wide gaps between bid and ask. | If spread widens suddenly, reassess liquidity. Use limit orders only. | NSE India Market Making, SEBI |

### 4.4 Momentum & Breadth

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MKT-016 | Is momentum direction confirmed? | RSI, MACD, or other momentum indicator aligned with trend. | If momentum diverges from trend, flag for caution. | MUR, FRM-198, FRM-200 |
| MKT-017 | Is market breadth assessed? | Advance-Decline Line, New Highs/New Lows ratio, or market breadth indicator reviewed. | If breadth contradicts price, trend may be weakening. Reduce directional conviction. | MUR |
| MKT-018 | Is volume analysis confirming price action? | Volume rising in the direction of trend; declining on pullbacks. | Divergence between volume and price suggests weak trend. Flag for caution. | MUR |
| MKT-019 | Are there any volume spikes or anomalies? | No unusual volume spikes that suggest distribution or accumulation. | Investigate volume anomaly before proceeding. | MUR |

### 4.5 OI & PCR

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MKT-020 | Is OI change classified for key strikes? | OI build-up, unwinding, or covering identified for ATM and nearest strikes. | If OI data unavailable, skip check and note in output. | MKT-XXX, NSE India |
| MKT-021 | Is PCR (OI and Volume) monitored? | PCR level, trend, and proximity to extreme values confirmed. | If PCR data unavailable, skip check and note in output. | MKT-XXX |
| MKT-022 | Does PCR confirm or contradict the trade direction? | PCR aligns with intended direction (high PCR = bearish sentiment; low PCR = bullish sentiment). | If PCR contradicts trade direction, reduce position size or wait for alignment. | PRF-201 |
| MKT-023 | Is Max Pain identified for the nearest expiry? | Max Pain strike and distance from current price confirmed. | If Max Pain data unavailable, note limitation. | MKT-XXX |
| MKT-024 | Does Max Pain align with or contradict the trade? | Trade direction aligns with expected pin action toward Max Pain (near expiry). | Near expiry, Max Pain may dominate price action. Factor into position sizing. | PRF-203 |

### 4.6 Market Structure

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MKT-025 | Is the market in contango or backwardation? | Futures premium/discount relative to spot confirmed. | Carry trade implications assessed. | FRM-029, FRM-171 |
| MKT-026 | Is there any market-wide circuit breaker in effect? | No market-wide trading halt or circuit breaker triggered. | If circuit breaker triggered, no trading until market reopens with stability. | PRF-156, SEBI Circuit Breaker Rules |
| MKT-027 | Is there any stock-specific circuit in effect? | No stock-specific circuit (upper/lower) for the underlying. | If circuit in effect, positions cannot be entered/exited at fair price. Limit orders only. | NSE India, BSE |
| MKT-028 | Is the VIX level and trend known? | VIX absolute level, 20-day average, and recent trend confirmed. | If VIX data unavailable, note limitation. | CBOE, NSE India VIX |
| MKT-029 | Is the VIX at an extreme level? | VIX > 75th percentile = high fear; VIX < 25th percentile = low fear / complacency. | Extreme VIX levels suggest potential reversal. Adjust strategy accordingly. | SVT Ch. 3 |

---

## 5. TRADE QUALIFICATION CHECKLIST

**ID:** CHK-TQF-001  
**Mandatory For:** ALL trades  
**Timing:** After Market Condition Checklist passes; before Strategy selection  
**Purpose:** Determine whether the trade idea qualifies for further analysis based on edge, probability, risk-reward, and capital allocation

### 5.1 Edge & Expectancy

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| TQF-001 | Does this trade satisfy a documented strategy? | The trade matches a predefined strategy with clear entry/exit rules. | If no documented strategy matches, reject trade. Do not ad-lib. | PRF-021, MASTER_STRATEGIES.md |
| TQF-002 | Is the expected edge (EV) positive? | Expected Value > 0 after accounting for all transaction costs. | If EV ≤ 0, reject trade. A trade without positive EV is gambling. | FRM-001, PRF-098 |
| TQF-003 | Is the trade thesis clearly articulated? | "I am taking this trade because [reason]. I expect [outcome] if [condition]." | If thesis cannot be articulated, reject trade. | PRF-035 |
| TQF-004 | Is there a probabilistic advantage (not just a prediction)? | The trade has a documented statistical or structural edge, not just a directional forecast. | If no edge beyond prediction, reduce confidence. | PRF-053, PRF-074 |
| TQF-005 | Has this setup been verified historically? | Backtest data, documented experience, or academic research supports the setup. | If no supporting evidence, reduce position size and confidence. | EC Ch. 3 |

### 5.2 Probability & Risk-Reward

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| TQF-006 | What is the probability of profit (POP)? | POP is calculated and documented. Minimum POP threshold for the strategy. | If POP is below strategy minimum, reject or reduce size. | FRM-001 |
| TQF-007 | What is the risk-reward ratio? | Minimum acceptable RR ≥ 1:2 unless documented exception. | If RR < 1:2, re-evaluate trade structure or reject. | PRF-097 |
| TQF-008 | What is the maximum loss (absolute)? | Maximum loss is known and documented in currency terms. | If maximum loss cannot be calculated, do not enter trade. | PRF-002, PRF-011 |
| TQF-009 | Is the maximum loss acceptable? | Maximum loss ≤ 2% of total capital. | If max loss > 2%, reduce position size or reject trade. | PRF-001, PRF-095 |
| TQF-010 | What is the breakeven point? | Breakeven price(s) calculated and understood. | If breakeven is unrealistic given market conditions, reject. | FRM-023, FRM-024 |

### 5.3 Premium & IV Assessment

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| TQF-011 | Is the premium fair based on IV? | Current IV within reasonable range of HV. IV/HV spread assessed. | If IV significantly deviates from HV, assess reason (event, supply/demand). | FRM-081, FRM-082, SVT |
| TQF-012 | Is IV rank favorable for the trade direction? | Long options: IV rank < 30 (cheap). Short options: IV rank > 70 (expensive). | If IV rank is unfavorable, adjust strategy (e.g., spread instead of naked). | PRF-160, PRF-165 |
| TQF-013 | Is the premium sufficient to justify the risk? | For short options: premium received ≥ risk premium required. For long options: premium paid allows reasonable breakeven. | If premium is inadequate, do not enter trade. | MAC, NAT |

### 5.4 Open Interest

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| TQF-014 | Is OI at target strike sufficient? | OI ≥ minimum threshold (500 contracts for standard index options). | Select alternative strike with higher OI. | PRF-101 |
| TQF-015 | Is OI concentration assessed? | Strikes with significant OI concentrations identified (potential support/resistance). | Factor OI levels into stop placement and profit targets. | NSE India OI Data |
| TQF-016 | Is OI change direction known? | OI build-up (new positions), unwinding (closing), or covering (short covering) identified. | Interpret OI change in context of price action. | MKT-XXX |

### 5.5 Greeks Assessment

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| TQF-017 | Is delta exposure understood? | Position delta is calculated and within acceptable range. | If delta unknown, calculate before entry. | GRK-001 |
| TQF-018 | Is gamma exposure understood? | Position gamma is calculated. Long gamma (convexity) or short gamma (concavity) identified. | High gamma positions require smaller size and active management. | GRK-002, PRF-170 — PRF-174 |
| TQF-019 | Is theta exposure understood? | Theta is calculated. For long options, confirm theta decay is acceptable relative to expected move. | If theta cost exceeds expected daily edge, re-evaluate. | GRK-003, PRF-026, PRF-175 — PRF-178 |
| TQF-020 | Is vega exposure understood? | Vega is calculated. For short options, confirm ability to withstand IV expansion. | If vega risk exceeds comfort level, reduce size or add hedge. | GRK-004, PRF-179 — PRF-182 |
| TQF-021 | Are higher-order Greeks assessed? | Vanna, Charm, Vomma, Speed assessed for positions with significant exposure (large size, near expiry). | For standard trades, note higher-order Greeks but may not require action. | GRK-007 — GRK-012 |

### 5.6 Position Sizing

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| TQF-022 | Is position size calculated using a defined method? | Position size determined by fixed percentage, volatility-adjusted, or Kelly fraction (fractional). | Emotion-based position sizing is prohibited. | PRF-013, PRF-098, FRM-211 |
| TQF-023 | Does the position size respect the max loss limit? | Single trade risk ≤ 2% of total capital after position sizing. | Reduce size until risk is within limits. | PRF-001, PRF-095 |
| TQF-024 | Is the Kelly fraction conservative? | Using 25–50% of full Kelly (fractional Kelly). Full Kelly never used. | If using > 50% Kelly, reduce to conservative level. | PRF-133, PRF-134 |

### 5.7 Correlation & Allocation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| TQF-025 | Does this trade increase unwanted correlation? | Correlation with existing positions ≤ 0.7, OR intentional correlation is documented. | If correlation exceeds threshold, reduce size or skip trade. | PRF-008, PRF-016 |
| TQF-026 | Is sector exposure within limits? | Sector allocation after this trade ≤ 30% of portfolio. | Reduce size or skip trade if sector limit exceeded. | PRF-089, PRF-138 |
| TQF-027 | Is capital allocation within strategy limits? | Strategy-specific allocation after this trade ≤ 40% of capital. | Reduce size or skip trade if strategy limit exceeded. | PRF-130 |
| TQF-028 | Is cash reserve maintained? | Cash reserve after trade ≥ 20% of capital. | Reduce size or skip trade to maintain cash reserve. | PRF-131 |

---

## 6. STRATEGY CHECKLIST

**ID:** CHK-STR-001  
**Mandatory For:** Specific strategy being deployed  
**Timing:** After Market Condition and Trade Qualification checklists pass  
**Purpose:** Validate that the specific strategy parameters are correctly configured and the strategy is appropriate for current conditions

### 6.1 Directional Strategies

#### 6.1.1 Bull Call Spread (Debit Spread)

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| BCS-001 | Is the market trending or expected to rise? | Bullish bias confirmed by trend analysis (MKT-001 — MKT-005). | If no bullish bias, select neutral strategy. | STR-001 |
| BCS-002 | Is IV low or moderate? | IV rank < 50. High IV makes long options expensive. | If IV high, consider Bull Put Spread instead (credit). | PRF-160 |
| BCS-003 | Is the spread width appropriate? | Width between strikes ≤ 5% of underlying price (for index options). | Wider spreads increase cost but increase profit potential. Balance based on conviction. | MAC Ch. 7 |
| BCS-004 | Is the net debit acceptable? | Max loss (net debit) ≤ 2% of capital. | Reduce spread width or skip trade. | PRF-001, PRF-095 |
| BCS-005 | Does the breakeven make sense? | Breakeven = lower strike + net debit. Must be within reasonable distance from current price. | If breakeven is too far, the probability of profit is too low. | FRM-039 |
| BCS-006 | Is the maximum profit adequate? | Max profit = width − net debit. RR ≥ 1:2. | If RR < 1:2, re-evaluate strike selection. | PRF-097 |

#### 6.1.2 Bear Put Spread (Debit Spread)

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| BPS-001 | Is the market trending or expected to fall? | Bearish bias confirmed by trend analysis. | If no bearish bias, select neutral strategy. | STR-002 |
| BPS-002 | Is IV low or moderate? | IV rank < 50. | If IV high, consider Bear Call Spread instead (credit). | PRF-160 |
| BPS-003 | Is the spread width appropriate? | Width between strikes ≤ 5% of underlying price. | Adjust width based on conviction and risk tolerance. | MAC Ch. 8 |
| BPS-004 | Is the net debit acceptable? | Max loss ≤ 2% of capital. | Reduce size or skip trade. | PRF-001, PRF-095 |
| BPS-005 | Does the breakeven make sense? | Breakeven = upper strike − net debit. Must be reasonable. | If breakeven too far, probability of profit too low. | FRM-040 |
| BPS-006 | Is the maximum profit adequate? | Max profit = width − net debit. RR ≥ 1:2. | Re-evaluate or skip. | PRF-097 |

#### 6.1.3 Covered Call

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| CC-001 | Do I own the underlying (or can I acquire it)? | Stock position exists or can be purchased. | If no stock ownership, cannot execute covered call. | STR-005 |
| CC-002 | Is the outlook neutral to slightly bullish? | Expectation of little upward movement or moderate rise. | If strongly bullish, covered call caps upside. Write higher strike or skip. | MAC Ch. 4 |
| CC-003 | Is the strike selected OTM? | Call strike above current price. | If strike is ITM, the position may be exercised early. | NAT |
| CC-004 | Is the premium sufficient? | Annualized return from premium ≥ minimum threshold. | If premium is too low, it does not justify capping upside. | MAC |
| CC-005 | Is the downside risk acceptable? | Stock position can decline in value. Max loss = stock cost − premium received. | If downside risk is not acceptable, do not write the call. | RSK-012 |
| CC-006 | Is early assignment risk understood? | Dividend date, ex-date, and early exercise risk assessed. | If dividend risk is significant, do not hold through ex-date. | PRF-184, RSK-012 |

#### 6.1.4 Protective Put (Married Put)

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PP-001 | Do I own the underlying? | Stock position exists. | If no stock position, protective put is a long put, not a hedge. | STR-006 |
| PP-002 | Is protection needed? | Downside risk is unacceptable for the stock position. Hedge required. | If no hedge needed, skip this strategy. | MAC Ch. 10 |
| PP-003 | Is the strike appropriate? | Put strike chosen based on acceptable loss level. | If strike is too far OTM, protection is minimal. If too ITM, premium is expensive. | NAT |
| PP-004 | Is the premium cost acceptable? | Cost of put (annualized) as % of stock value within acceptable range. | If premium is too high, alternative hedging strategies (collar, futures) may be better. | MAC |
| PP-005 | Is the hedge duration aligned? | Put expiry matches the intended holding period of the hedge. | If mismatch exists, plan for rolling the put. | MAC |

### 6.2 Neutral Strategies

#### 6.2.1 Iron Condor

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| IC-001 | Is the market expected to be range-bound? | Low volatility, no expected breakout, range identified. | If trending, iron condor faces risk of directional break. | STR-012 |
| IC-002 | Are the wings wide enough? | Distance between short strikes and long strikes sufficient for defined risk. | Wings too narrow = low credit but limited risk; too wide = higher credit but more risk. | NAT Ch. 10 |
| IC-003 | Is the credit received adequate? | Credit ≥ minimum threshold (e.g., 1/3 of width for standard IC). | If credit is too low, risk-reward is unfavorable. | MAC |
| IC-004 | Is the risk-reward acceptable? | Max loss / max profit ≤ 2:1. | If RR > 2:1, re-evaluate strike selection. | PRF-097 |
| IC-005 | Is the probability of profit (POP) adequate? | POP ≥ 70% for high probability IC. | If POP < 60%, strikes may be too close to price. Widen wings or adjust strikes. | NAT |
| IC-006 | Is IV high? | IV rank > 50 (benefits short premium). | If IV low, premium may be insufficient for risk. | PRF-165 |
| IC-007 | Are the short strikes outside expected range? | Short strikes beyond 1 standard deviation of expected price range. | If short strikes are within 1 SD, probability of touch is too high. | NAT, FRM-003 |

#### 6.2.2 Iron Butterfly

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| IB-001 | Is the market expected to stay at current price? | Expectation of minimal movement, high conviction on pin action. | Iron butterfly requires pin at center strike. If conviction low, use IC. | STR-013 |
| IB-002 | Is IV high? | IV rank > 50. The strategy benefits from IV contraction. | If IV low, premium inadequate. | PRF-165 |
| IB-003 | Is the credit adequate? | Credit ≥ minimum acceptable for the width. | If insufficient credit, adjust strikes. | NAT |
| IB-004 | Is the risk-reward acceptable? | RR within acceptable range. | Wait for better pricing or alternative strategy. | PRF-097 |
| IB-005 | Is gamma risk near expiry understood? | Gamma explodes for short options near expiry if price approaches center strike. | Close or adjust before gamma becomes unmanageable. | PRF-170 — PRF-174 |

#### 6.2.3 Calendar Spread (Horizontal)

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| CAL-001 | Is the near-term IV higher than far-term IV? | Calendar benefits from short-term IV contraction. If near-term IV > far-term IV, favorable. | If IV term structure is unfavorable (far-term IV higher), consider reverse calendar. | STR-028 |
| CAL-002 | Is the strike selected ATM or near ATM? | Maximum theta decay benefit occurs at ATM. | If strike is OTM/ITM, theta differential is reduced. | NAT Ch. 10 |
| CAL-003 | Is the time differential sufficient? | Minimum 30 days between expiries to capture meaningful theta decay. | If differential too small, theta benefit is minimal. | GRK-003 |
| CAL-004 | Is the net debit acceptable? | Cost to enter ≤ 2% of capital. | Reduce size or skip. | PRF-095 |
| CAL-005 | Is there a catalyst for near-term IV contraction? | Expected event (earnings, data release) between the two expiries. | Without catalyst, calendar relies purely on theta — may still work but slower. | MAC |

### 6.3 Volatility Strategies

#### 6.3.1 Long Straddle

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| LSD-001 | Is IV low? | IV rank < 30. Long straddle benefits from cheap premium. | If IV high, breakeven requires too large a move. | PRF-160 |
| LSD-002 | Is a large move expected? | Catalyst identified (earnings, event, data release) or breakout expected. | Without catalyst, straddle loses money to theta. | NAT Ch. 8 |
| LSD-003 | Is the expected move greater than the straddle cost? | Expected move (from ATM straddle price or IV) > total premium paid. | If straddle cost exceeds expected move, probability of profit is < 50%. | FRM-037 |
| LSD-004 | Is theta decay acceptable? | Holding period is short enough that theta does not destroy position value. | If holding period too long, theta decay will erode premium before the move occurs. | GRK-003 |
| LSD-005 | Is gamma exposure understood? | Long gamma benefits from large moves but requires active management. | Know that gamma increases as price moves, which helps if direction correct. | GRK-002 |
| LSD-006 | Are both strikes ATM? | Both legs at the same strike (ATM). | If strikes differ, it becomes a strangle. | FRM-037 |

#### 6.3.2 Long Strangle

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| LST-001 | Is IV low? | IV rank < 30. | If IV high, breakeven too far. | PRF-160 |
| LST-002 | Is a large move expected? | Catalyst identified. | Without catalyst, theta destroys position. | NAT Ch. 8 |
| LST-003 | Is the total premium cost acceptable? | Total cost ≤ maximum acceptable loss. | Reduce size or skip. | FRM-038 |
| LST-004 | Are the OTM strikes selected appropriately? | Strikes chosen such that probability of profit is reasonable (e.g., 1 SD away). | If strikes too close, premium too high. If too far, move required is unrealistic. | NAT |
| LST-005 | Is theta decay manageable? | Holding period short enough. | Close by expiration or before theta accelerates. | GRK-003 |

#### 6.3.3 Short Straddle / Strangle

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| SSC-001 | Is IV high? | IV rank > 70. High premium justifies the tail risk. | If IV low, premium is inadequate for risk. | PRF-165 |
| SSC-002 | Is the market expected to be range-bound? | Low volatility regime, no catalyst for large move. | If large move expected, short straddle/strangle has significant risk. | PRF-151 |
| SSC-003 | Are the short strikes outside expected range? | Breakeven points are beyond 1.5–2 SD of expected price movement. | If breakeven too close, probability of loss is high. | NAT |
| SSC-004 | Is the risk defined or undefined? | Naked straddle/strangle has undefined risk. Must be sized for worst case. | Consider defined-risk alternatives (IC, butterfly) if risk limits constrain. | PRF-169 |
| SSC-005 | Is margin adequate for worst-case move? | Sufficient margin to withstand a 2x normal daily move. | If margin headroom is insufficient, reduce size or add wings. | RSK-166 |
| SSC-006 | Is gamma risk acceptable? | Short gamma can accelerate losses during large moves. Position must be monitored actively. | Gamma risk is highest near expiry. Plan for active management. | PRF-170 — PRF-174 |

### 6.4 Ratio & Backspread

#### 6.4.1 Call Ratio Backspread (Long)

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| CRB-001 | Is IV low? | IV rank < 30. Long ratio backspread benefits from cheap options. | If IV high, strategy is expensive to enter. | PRF-160 |
| CRB-002 | Is a large upside move expected? | Long call ratio backspread profits from explosive upside. | If no large move expected, this strategy loses. | NAT Ch. 10 |
| CRB-003 | Is the ratio appropriate? | Typically 1:2 or 2:3 (long lower strikes, short higher strikes). | Ratio must provide net credit or small debit with unlimited upside potential. | MAC |
| CRB-004 | Is the downside risk acceptable? | Max loss is limited (width of strikes × number of short options × lot size). | If max loss exceeds risk limits, adjust ratio or strikes. | NAT |

#### 6.4.2 Put Ratio Backspread (Long)

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PRB-001 | Is IV low? | IV rank < 30. | If IV high, strategy is expensive. | PRF-160 |
| PRB-002 | Is a large downside move expected? | Long put ratio backspread profits from explosive downside. | If no large move expected, strategy loses. | NAT Ch. 10 |
| PRB-003 | Is the ratio appropriate? | Typically 1:2 or 2:3 (long higher puts, short lower puts). | Must provide favorable risk profile. | MAC |
| PRB-004 | Is the upside risk acceptable? | Max loss is limited if price rises (long puts expire worthless; short puts also worthless if OTM). | If upside risk exceeds limits, adjust structure. | NAT |

### 6.5 Synthetic Strategies

#### 6.5.1 Synthetic Long / Short

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| SYN-001 | Is put-call parity understood? | Synthetic position pricing verified against put-call parity. | If mispricing is the basis of the trade, confirm arbitrage exists after costs. | FRM-028 |
| SYN-002 | Are both legs on the same expiry and strike? | Options must have identical strike and expiry. | If strikes or expiries differ, it is not a synthetic. | FRM-030, FRM-031 |
| SYN-003 | Is the vega exposure understood? | Synthetic stock has net vega ≈ 0 (call vega ≈ put vega). | If net vega is significant, position has volatility exposure. | GRK-004 |
| SYN-004 | Is the theta exposure understood? | Synthetic stock has net theta ≈ 0. | Significant net theta indicates mispricing or non-synthetic structure. | GRK-003 |
| SYN-005 | Are transaction costs acceptable? | Two-leg transaction costs may make synthetic more expensive than actual stock/futures. | If synthetic is more expensive than direct exposure, use direct instrument. | PRF-024 |

### 6.6 Income & Theta Strategies

#### 6.6.1 Cash-Secured Put

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| CSP-001 | Is the underlying desired for ownership? | CSP is used to acquire stock at a discount. Must want to own the stock at the strike price. | If you do not want the stock, do not sell the put. | MAC Ch. 5 |
| CSP-002 | Is the strike below current price? | OTM put (strike below current price) to acquire stock at discount. | If strike is ATM or ITM, may be assigned immediately. | NAT |
| CSP-003 | Is cash available for potential assignment? | Sufficient cash to purchase 100 shares per contract at the strike price. | If cash is unavailable upon assignment, position is a naked put (undefined risk). | RSK-012 |
| CSP-004 | Is the premium adequate? | Annualized return on cash required ≥ minimum threshold (e.g., 10% annualized). | If premium is too low, the yield does not justify the risk. | MAC |
| CSP-005 | Is the downside acceptable? | Would accept owning the stock at the strike price even if it declines further. | If the stock declining through the strike is unacceptable, do not sell the put. | RSK-012 |

#### 6.6.2 Short Vertical Credit Spread

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| SVS-001 | Is IV high? | IV rank > 50. Credit spreads benefit from high premium. | If IV low, premium may be insufficient. | PRF-165 |
| SVS-002 | Is the direction correct? | Bull Put Spread: bullish bias. Bear Call Spread: bearish bias. | If direction is wrong, do not enter. | STR-007, STR-008 |
| SVS-003 | Is the credit adequate? | Credit received ≥ 1/3 of the width of the spread. | If credit is too low, risk-reward is unfavorable. | NAT Ch. 10 |
| SVS-004 | Is the max loss acceptable? | Max loss = width − credit. Must be ≤ 2% of capital. | Reduce size or adjust strikes. | PRF-095 |
| SVS-005 | Is the probability of profit adequate? | POP ≥ 65% for high-probability credit spreads. | If POP < 60%, strikes are too close. Widen strikes or adjust. | NAT |

### 6.7 Hedging Strategies

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| HDG-001 | Is the hedge direction correct? | Hedge offsets the specific risk (delta, vega, tail) of the existing position. | If hedge does not match the risk source, it is ineffective. | RSK-001 |
| HDG-002 | Is the hedge size appropriate? | Hedge ratio calculated (delta-based, volatility-based, or VaR-based). | Under-hedging leaves residual risk; over-hedging introduces new risk. | RSK-008 |
| HDG-003 | Is the hedge cost acceptable? | Cost of hedge (premium, margin) ≤ benefit of risk reduction. | If hedge cost exceeds expected benefit, alternative hedge or no hedge. | MAC Ch. 10 |
| HDG-004 | Does the hedge have defined risk? | Protective puts, collars, and spreads have defined risk. | Naked hedging strategies may introduce new risks. | RSK-012 |
| HDG-005 | Is the hedge duration aligned? | Hedge expiry matches the exposure period. | If mismatch exists, plan for rolling the hedge. | MAC |
| HDG-006 | Is tail risk addressed? | Tail hedge (deep OTM options) protects against black swan events. | If tail risk is significant and unhedged, acknowledge in documentation. | PRF-121 — PRF-124 |

---

## 7. OPTIONS SELLER CHECKLIST

**ID:** CHK-SEL-001  
**Mandatory For:** ALL trades where the trader is net short options (credit strategies, short premium)  
**Timing:** After Trade Qualification; before Entry  
**Purpose:** Ensure all seller-specific risks are assessed and managed

### 7.1 Premium & IV Assessment

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| SEL-001 | Is implied volatility high? | IV rank > 70 (preferred); IV rank > 50 (minimum). | If IV < 50th percentile, premium may not compensate for risk. | PRF-165 |
| SEL-002 | Is IV higher than HV? | IV > HV by at least 20% to capture volatility risk premium. | If IV < HV, sellers are at a disadvantage. | SVT Ch. 3 |
| SEL-003 | Is the premium sufficient for the risk? | Premium received > expected loss from standard deviation move. | If premium is inadequate, do not sell. | PRF-167 |
| SEL-004 | Is theta favorable? | Theta is positive and the daily decay rate is meaningful relative to position size. | If theta is too small, the time decay benefit is insufficient. | GRK-003 |
| SEL-005 | Has the IV term structure been assessed? | Short-dated vs. long-dated IV. Determine which expiry offers best premium/risk. | If term structure is inverted (near-term IV higher), short-dated selling may be attractive but carries event risk. | SVT Ch. 6 |

### 7.2 Risk Assessment

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| SEL-006 | Is the risk defined or undefined? | Defined-risk strategies (credit spreads, IC, butterfly) preferred. Naked selling requires explicit approval. | If risk is undefined, ensure sizing for worst-case loss. | PRF-169 |
| SEL-007 | Is the maximum loss acceptable? | For defined risk: max loss ≤ 2% capital. For undefined risk: worst-case scenario loss within portfolio survival capacity. | Reduce size or add wings to define risk. | PRF-001, PRF-095 |
| SEL-008 | Is gap risk quantified? | Gap move can bypass stop loss. Potential loss from overnight gap calculated. | If gap risk is unacceptable, do not hold overnight or add tail hedge. | PRF-108, PRF-109 |
| SEL-009 | Is assignment risk understood? | Short options can be assigned at any time. Cash or stock ready if assigned. | If assignment would cause margin issues, close before expiration. | PRF-112 — PRF-116 |
| SEL-010 | Is gamma risk acceptable? | Short gamma accelerates losses as price moves against the position. Gamma peaks near expiry. | If gamma exposure is too high, reduce size or add gamma hedge. | PRF-170 — PRF-174 |
| SEL-011 | Is vega risk acceptable? | Short vega loses money when IV expands. Stress test for 20% IV expansion. | If IV expansion would cause unacceptable loss, reduce size or buy wing. | PRF-179 — PRF-182 |

### 7.3 OI & PCR Context

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| SEL-012 | Is OI at short strike sufficient? | OI ≥ 500 contracts at the short strike(s). | If OI is low, the strike may be illiquid. Choose alternative. | PRF-101 |
| SEL-013 | Is PCR analysis consistent with the short position? | PCR confirms the directional bias. | If PCR contradicts, consider direction risk. | MKT-022 |
| SEL-014 | Is Max Pain supporting the short position? | Max Pain is near or beyond the short strike, reducing assignment probability. | If price is far from Max Pain, pin risk is higher. | MKT-023, MKT-024 |

### 7.4 Margin & Capital

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| SEL-015 | Is margin calculated? | SPAN margin + exposure margin confirmed for the position. | If margin unknown, do not enter. Compute margin first. | NSE Clearing, SEBI |
| SEL-016 | Is margin headroom adequate? | Available margin after position ≥ 30% of used margin (buffer). | Reduce position size to maintain headroom. | PRF-126 |
| SEL-017 | Can margin increase be absorbed? | Stress test: if margin requirements increase 50%, can the position be maintained? | If not, reduce size before entry. | RSK-166 |
| SEL-018 | Is the position sized for worst-case loss? | For naked positions: worst-case loss (underlying moves to zero or infinity) must be within account survival capacity. | If worst-case loss exceeds survival capacity, do not enter naked. | PRF-169 |

### 7.5 Management Plan

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| SEL-019 | Is the exit/management plan defined? | Profit target, stop loss, time stop, and adjustment conditions predefined. | If no management plan, do not enter short position. | PRF-021 |
| SEL-020 | Is the roll strategy defined? | Conditions for rolling (forward in time, up/down in strike) predefined. | Define roll criteria before entry, not during stress. | PRF-028 |
| SEL-021 | Is there a volatility stop? | If IV expands beyond X%, position is reduced or closed. | Without volatility stop, short vega can produce large losses. | RSK-004, PRF-118 |
| SEL-022 | Is the position monitored for early assignment? | Dividends, corporate actions, and deep ITM status checked. | If early assignment risk is high, close or roll before ex-date. | PRF-112 — PRF-116 |

---

## 8. OPTIONS BUYER CHECKLIST

**ID:** CHK-BUY-001  
**Mandatory For:** ALL trades where the trader is net long options (debit strategies, long premium)  
**Timing:** After Trade Qualification; before Entry  
**Purpose:** Ensure all buyer-specific risks are assessed and managed

### 8.1 Premium & IV Assessment

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| BUY-001 | Is implied volatility low? | IV rank < 30 (preferred); IV rank < 50 (minimum). | If IV is high, options are expensive. Consider alternative strategies (spreads). | PRF-160 |
| BUY-002 | Is the premium cheap relative to historical volatility? | IV ≤ HV. Paying less than realized volatility is favorable. | If IV > HV, premium may be inflated. Wait for cheaper entry or use spread. | SVT Ch. 3 |
| BUY-003 | Is the expected move greater than the premium paid? | Expected move (from ATM straddle price) > option premium. | If premium exceeds expected move, probability of profit is < 50%. | FRM-037, FRM-038 |
| BUY-004 | Is there a specific catalyst? | Known event (earnings, data release, budget, RBI decision, technical breakout) expected within the holding period. | Without catalyst, long options lose to theta. Do not buy premium without a catalyst. | PRF-010, NAT |

### 8.2 Greeks & Risk

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| BUY-005 | Is gamma exposure favorable? | Long gamma means the position gains convexity as price moves favorably. Assess gamma in the context of expected move. | Gamma is highest for ATM options near expiry. Ensure gamma benefits outweigh theta cost. | GRK-002 |
| BUY-006 | Is theta decay acceptable? | Theta is negative (long options). Daily decay must be ≤ expected daily edge. | If theta cost is too high, reduce holding period or select longer expiry. | GRK-003, PRF-026 |
| BUY-007 | Is the time to expiry sufficient? | Sufficient time for the thesis to play out. Minimum recommended: 30+ DTE for significant moves. | If expiry is too close, theta decay accelerates and gamma becomes unpredictable. | PRF-027, NAT |
| BUY-008 | Is the probability of profit adequate? | POP ≥ 30% for long premium trades (realistic expectation). | If POP is too low, the trade is speculative, not professional. | NAT |
| BUY-009 | Is the maximum loss defined and acceptable? | Max loss = premium paid. Must be ≤ 2% of capital. | If premium cost exceeds 2%, reduce size. | PRF-095 |
| BUY-010 | Is the underlying liquid enough to avoid adverse fills? | Underlying daily volume sufficient; options bid-ask spread reasonable. | If illiquid, execution may be poor and exits costly. | PRF-025 |

### 8.3 Reward & Exit

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| BUY-011 | Is the profit target defined? | Price target (specific price or volatility-based) defined before entry. | If no profit target, do not enter. Define exit plan. | PRF-021 |
| BUY-012 | Is the stop loss defined? | Maximum acceptable loss (in currency or % of premium) defined. | If no stop, a long option can become worthless. Define stop or accept total loss. | PRF-012 |
| BUY-013 | Is the holding period defined? | Maximum holding period (time stop) defined. | If thesis does not materialize by the time stop, exit regardless of price. | PRF-021 |
| BUY-014 | Is the breakeven realistic? | Breakeven = strike + premium (call) or strike − premium (put). Must be within expected price range. | If breakeven is unrealistic, the trade has no edge. | FRM-023, FRM-024 |

### 8.4 Strategy-Specific Checks

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| BUY-015 | Is the strike selection optimized? | Strike chosen based on delta (directional conviction), premium cost (budget), and breakeven (probability). | If strike selection is arbitrary, re-evaluate using defined criteria. | NAT Ch. 10 |
| BUY-016 | Is the expiry selection optimized? | Expiry chosen based on catalyst timing, theta decay profile, and premium cost. | If expiry is too far out, premium is wasted on time value. If too close, theta kills the position. | NAT |
| BUY-017 | Is the position sized for the expected holding period? | Position size accounts for potential theta decay over the full holding period. | If theta decay would erode too much premium, reduce size or shorten holding period. | GRK-003 |

---

## 9. ENTRY CHECKLIST

**ID:** CHK-ENT-001  
**Mandatory For:** ALL trades  
**Timing:** At the moment of trade entry  
**Purpose:** Confirm entry conditions are satisfied and the trade signal is valid

### 9.1 Price & Confirmation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| ENT-001 | Is the entry price at the planned level? | Current price is at or better than the predefined entry price. | If price has moved away, do not chase. Wait for re-test or skip. | PRF-029 |
| ENT-002 | Is there a confirmed entry signal? | Defined entry criteria (technical pattern, indicator trigger, breakout/breakdown) are satisfied. | If signal is ambiguous, wait for confirmation. Do not enter on hope. | PRF-035, PRF-046 |
| ENT-003 | Is volume confirming the signal? | Volume is above average and supporting the price action. | Low volume breakouts have higher failure rate. Reduce size or wait. | MUR |
| ENT-004 | Is the trend still valid? | Trend direction and strength unchanged since pre-trade analysis. | If trend has reversed, do not enter. Re-evaluate from Level 1. | PRF-061 |
| ENT-005 | Is support/resistance holding or breaking as expected? | Price action at the expected level (support for long entry, resistance for short entry) confirmed. | If price is not respecting the level, the trade thesis may be invalid. | MUR |

### 9.2 Volatility & Greeks

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| ENT-006 | Is IV still at an acceptable level? | IV rank within the acceptable range for the strategy. | If IV has changed significantly since pre-trade analysis, re-evaluate strategy. | PRF-160 — PRF-169 |
| ENT-007 | Are the Greeks still within acceptable range? | Delta, gamma, theta, vega at entry are within predefined acceptable levels. | If Greeks have shifted unfavorably, adjust position or wait. | GRK-001 — GRK-004 |
| ENT-008 | Is the bid-ask spread acceptable at entry? | Spread ≤ 5% of option premium. | If spread is wider than expected, use limit order and wait for fill. | PRF-100 |

### 9.3 Risk Check at Entry

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| ENT-009 | Is the risk still within limits? | Max loss at current entry price ≤ 2% of capital. | If risk exceeds limit, do not enter. | PRF-001 |
| ENT-010 | Has any material news or event occurred since pre-trade analysis? | No unexpected news that invalidates the trade thesis. | If news invalidates the thesis, do not enter. Wait for reassessment. | PRF-033 |
| ENT-011 | Is there any conflict with existing positions? | New position does not create unintended correlation or concentration. | If conflict exists, reduce size or skip. | PRF-008 |
| ENT-012 | Is the trader ready for this entry? | No emotional override, no revenge trading, no fatigue. | If trader state is compromised, do not enter. | PRF-043, PRF-045 |

---

## 10. RISK CHECKLIST

**ID:** CHK-RSK-001  
**Mandatory For:** ALL trades  
**Timing:** Before entry, and continuously during position life  
**Purpose:** Ensure all risk dimensions are quantified and within acceptable limits

### 10.1 Position Risk

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RSK-001 | Is the maximum loss defined? | Absolute max loss in currency terms known. | If unknown, do not enter. | PRF-002 |
| RSK-002 | Is max loss within acceptable percentage? | Max loss ≤ 2% of total capital. | Reduce size until compliant. | PRF-001 |
| RSK-003 | Is the risk-reward ratio acceptable? | RR ≥ 1:2. | Reject trade or restructure. | PRF-097 |
| RSK-004 | Is the expected value positive? | EV > 0 after all costs. | Reject trade. | PRF-098 |
| RSK-005 | Is the stop loss placed at a valid level? | Stop is beyond noise but within maximum acceptable loss. Based on technical or volatility-based level. | If stop is too tight (within noise) or too wide (exceeds max loss), adjust. | PRF-012, PRF-022 |
| RSK-006 | Is the stop loss protected against gap risk? | Stop loss may not be filled during a gap. Worst-case gap loss estimated. | If gap loss is unacceptable, consider options hedge or reduce size. | PRF-108 |
| RSK-007 | Is there a time stop? | Maximum hold period defined. If thesis fails within that period, exit. | If no time stop, define one before entry. | PRF-021 |

### 10.2 Market Risk

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RSK-008 | Is delta risk within limits? | Net position delta is sized for acceptable daily P&L movement. | If delta exposure is too high, reduce size or hedge. | GRK-001, PRF-008 |
| RSK-009 | Is gamma risk within limits? | Net gamma sized so that a 1-sigma move does not cause unacceptable delta shift. | If gamma risk is too high, reduce size or add gamma hedge. | GRK-002, PRF-170 — PRF-174 |
| RSK-010 | Is vega risk within limits? | Net vega sized to survive a 20% IV expansion (short) or 20% contraction (long). | If vega risk exceeds survival capacity, reduce or hedge. | GRK-004, PRF-179 — PRF-182 |
| RSK-011 | Is theta risk acceptable? | Theta cost (long) or benefit (short) quantified daily. | If theta cost exceeds edge, reconsider holding period. | GRK-003 |
| RSK-012 | Is tail risk acknowledged? | Low-probability, high-impact scenarios identified and accepted or hedged. | If tail risk is not acknowledged, document explicitly. | PRF-121 — PRF-124 |

### 10.3 Liquidity Risk

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RSK-013 | Can the position be exited at fair price? | OI and volume at target strikes sufficient for position size. | If liquidity is insufficient, reduce size or select alternative instrument. | PRF-103, PRF-104 |
| RSK-014 | Is the bid-ask spread acceptable for exit? | Spread ≤ 10% of premium at exit. | If spread is too wide, use limit orders and accept slower execution. | PRF-105 |
| RSK-015 | Has liquidity stress been considered? | During market stress, liquidity can evaporate. Position size accounts for this. | If position cannot be exited quickly in stress, it is too large. | PRF-037 |

### 10.4 Portfolio & Correlation Risk

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RSK-016 | Is correlation with existing positions acceptable? | Correlation ≤ 0.7 OR intentional correlation is documented and sized accordingly. | If correlation is too high, reduce size or skip trade. | PRF-008, PRF-016 |
| RSK-017 | Is sector concentration within limits? | Total sector allocation ≤ 30% of portfolio. | Reduce position or skip. | PRF-089, PRF-138 |
| RSK-018 | Is strategy concentration within limits? | Single strategy allocation ≤ 40% of capital. | Reduce position or skip. | PRF-130 |
| RSK-019 | Is cash reserve maintained? | Cash ≥ 20% after position. | Reduce size to maintain reserve. | PRF-131 |

### 10.5 Margin & Leverage

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RSK-020 | Is margin requirement known? | SPAN + exposure margin calculated. | Do not enter if margin unknown. | FRM-166 |
| RSK-021 | Is margin headroom sufficient? | Used margin ≤ 70% of available margin capacity. | Reduce position size. | PRF-126 |
| RSK-022 | Is leverage within limits? | Notional leverage ≤ 3:1. | Reduce size or use capital-efficient structures (spreads). | PRF-092, FRM-166 |
| RSK-023 | Can margin increase be absorbed? | Stress test: 50% margin increase still leaves headroom. | Reduce size to absorb worst-case margin expansion. | PRF-128 |

### 10.6 Stress Test & Scenario Analysis

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RSK-024 | Base case scenario tested? | Expected P&L under normal conditions is within acceptable range. | If base case loss is unacceptable, do not enter. | DEC-032 |
| RSK-025 | Bear case scenario tested? | P&L under adverse conditions (2-sigma move) is within survival capacity. | If bear case loss exceeds survival threshold, do not enter. | DEC-033 |
| RSK-026 | Tail risk scenario tested? | P&L under extreme conditions (3+ sigma move, black swan) is acknowledged. | If tail scenario loss would be catastrophic, consider hedge or reduce size. | DEC-034, PRF-121 |
| RSK-027 | IV shock scenario tested? | For vega-sensitive positions: P&L under 20% IV expansion (short) or contraction (long). | If IV shock loss is unacceptable, adjust. | PRF-179 |
| RSK-028 | Correlation breakdown scenario tested? | For multi-leg positions: what happens if correlation assumptions break down? | If correlation breakdown causes unacceptable loss, restructure. | PRF-016 |

### 10.7 Drawdown & Stop Trading Triggers

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RSK-029 | Is current drawdown within limits? | Current portfolio drawdown < 15%. | If drawdown > 15%, stop all trading. Apply recovery plan. | PRF-087, PRF-140 |
| RSK-030 | Has the loss streak limit been triggered? | No more than 3 consecutive losing trades. | If 3 consecutive losses, reduce position size by 50%. | PRF-009, PRF-141 |
| RSK-031 | Is the daily stop-loss limit triggered? | Total daily losses < maximum daily loss limit (e.g., 5% of capital). | If daily limit reached, stop trading for the day. | PRF-142 |
| RSK-032 | Are market conditions still normal? | No circuit breaker, no VIX spike > 2× average, no abnormal market behavior. | If abnormal conditions, stop trading. | PRF-143, PRF-156 |

---

## 11. EXECUTION CHECKLIST

**ID:** CHK-EXE-001  
**Mandatory For:** ALL trades  
**Timing:** At the moment of order placement  
**Purpose:** Ensure the order is placed correctly and execution conditions are optimal

### 11.1 Order Type

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXE-001 | Is the order type appropriate? | Limit order for illiquid positions; market order only for highly liquid and small size. | If market order would cause excessive slippage, use limit order. | PRF-025 |
| EXE-002 | Is the limit price set correctly? | Limit price within the bid-ask spread, realistic for current market conditions. | If limit price is too aggressive, order may not fill. Adjust to realistic level. | NSE India |
| EXE-003 | Is the order quantity correct? | Quantity = position size (units/lots) correctly calculated. | Double-check quantity before submission. | — |
| EXE-004 | Is the order routing correct? | Order routed to the correct exchange, product type (EQ, FO, CDS, COM), and account. | Confirm routing before submission. | Broker Platform |
| EXE-005 | Is the order validity type correct? | Day order, IOC (Immediate-or-Cancel), or GTC (Good-till-Cancelled) as appropriate. | Select correct validity for the strategy. | Broker Platform |

### 11.2 Slippage & Spread

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXE-006 | Is expected slippage quantified? | Slippage estimate included in trade P&L calculation. | If slippage makes trade unprofitable, do not enter. | PRF-024 |
| EXE-007 | Is the current spread acceptable? | Bid-ask spread normal and within acceptable range. | If spread has widened, wait for normalization or adjust limit price. | PRF-100 |
| EXE-008 | Has the fill been confirmed? | Order execution confirmed by the exchange/broker. | If fill is unconfirmed, do not assume position is active. | Broker Platform |

### 11.3 Timing

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXE-009 | Is the execution timing optimal? | Avoid first 15 minutes (high volatility, wide spreads) and last 30 minutes (expiry games). | If entering during suboptimal time, be aware of increased risk. | NSE India, MKT-XXX |
| EXE-010 | Is there sufficient time before market close? | For day trades: sufficient time for the trade to develop. For overnight trades: gap risk accepted. | If insufficient time, consider overnight risk or wait for next session. | PRF-108 |
| EXE-011 | Has any high-impact event started or is imminent? | No event in progress. If event is imminent, reduce size. | If event risk is too high, postpone entry. | PRF-033 |

### 11.4 Multi-Leg Orders

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXE-012 | Are multi-leg orders placed as a single spread order? | Spread order (not individual legs) to ensure simultaneous execution. | If individual legs, one leg may fill while the other does not (leg risk). | NAT |
| EXE-013 | Is the net debit/credit confirmed? | Net premium paid or received matches the expected value. | If net premium differs due to fills, verify before accepting. | Broker Platform |
| EXE-014 | Are all legs of the spread filled? | Confirm all legs executed. Unfilled legs create unintended risk. | If partial fill occurs, adjust or cancel remaining legs. | PRF-025 |

### 11.5 Confirmation & Recording

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXE-015 | Is the trade confirmation saved? | Order confirmation screen captured or trade ID noted. | If no confirmation, follow up with broker. | PRF-041 |
| EXE-016 | Is the trade recorded in the journal? | Entry price, quantity, time, strategy, and rationale recorded. | Record trade immediately after execution. | PRF-041, PRF-047 |
| EXE-017 | Are Greeks recorded for the entry? | Delta, gamma, theta, vega at entry recorded for future management. | Greeks are essential for position management reference. | GRK-001 — GRK-004 |

---

## 12. POSITION MANAGEMENT CHECKLIST

**ID:** CHK-MGT-001  
**Mandatory For:** ALL open positions  
**Timing:** Continuously during position life; formal review at least daily  
**Purpose:** Monitor and manage open positions for Greek changes, P&L, and thesis validity

### 12.1 Daily Monitoring

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MGT-001 | Is the trade thesis still valid? | Original reasons for entry remain intact. No material change in market conditions. | If thesis invalidated, exit immediately regardless of price. | PRF-040 |
| MGT-002 | Has the market regime changed? | Trend direction, volatility regime, or liquidity conditions unchanged from entry. | If regime changed, re-evaluate position. May need adjustment or exit. | PRF-014 |
| MGT-003 | Are current Greeks within acceptable range? | Delta, gamma, theta, vega have not shifted beyond predefined thresholds. | If Greeks exceed limits, adjust position (reduce, hedge, or exit). | PRF-008, PRF-013 |
| MGT-004 | Is the stop loss still valid? | Stop loss level should be reviewed. May need to be trailed for profitable positions. | Do not widen stop on losing positions. Only tighten or trail. | PRF-022 |
| MGT-005 | Is the profit target still realistic? | Original profit target unchanged unless thesis has materially improved. | Do not reduce profit target out of fear. Only adjust for new evidence. | PRF-023 |

### 12.2 Delta Management

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MGT-006 | Is position delta still within limits? | Net delta exposure has not exceeded maximum acceptable level. | If delta too high, reduce position or add delta hedge. | GRK-001 |
| MGT-007 | Is delta hedging necessary? | For large positions, delta-neutral or delta-targeted hedging may be required. | Implement delta hedge if threshold breached. | NAT Ch. 10 |
| MGT-008 | Has delta changed significantly due to price movement? | Delta shift calculated and understood. | If delta shift creates unintended exposure, adjust. | GRK-001 |

### 12.3 Gamma Management

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MGT-009 | Is gamma exposure still within limits? | Net gamma has not exceeded the predefined threshold. | If gamma too high, reduce position to manageable size. | PRF-170 |
| MGT-010 | Is gamma increasing (approaching expiry)? | Gamma increases as expiry approaches. Must be actively managed. | If gamma becomes unmanageable, close or roll before expiry week. | PRF-171, PRF-172 |
| MGT-011 | Is gamma scalping benefit realized (for long gamma)? | Long gamma positions should benefit from scalping. Check P&L from gamma. | If scalping is not covering theta cost, re-evaluate position. | PRF-173 |

### 12.4 Theta Management

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MGT-012 | Is theta decay on track? | For short options: theta is collecting as expected. For long options: theta decay is within acceptable cost. | If theta is not working as expected, adjust position. | GRK-003 |
| MGT-013 | Has theta accelerated? | Near expiry (T < 7 days), theta accelerates. Must be monitored closely. | If theta acceleration is harmful (short options benefit; long options suffer), take action. | PRF-175 — PRF-178 |

### 12.5 Vega Management

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MGT-014 | Has IV changed significantly since entry? | IV expansion (short vega hurts) or contraction (long vega hurts) quantified. | If IV move is adverse and exceeds threshold, adjust position. | GRK-004 |
| MGT-015 | Is there a volatility catalyst approaching? | Event that could cause IV spike (data release, earnings, policy decision) is known. | If catalyst approaches, reduce short vega exposure or hedge. | PRF-117 — PRF-120 |
| MGT-016 | Has the IV term structure shifted? | Contango/backwardation shift may affect calendar spread positions. | If term structure shift invalidates position, adjust or exit. | SVT Ch. 6 |

### 12.6 P&L Monitoring

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MGT-017 | Is the P&L within expected range? | Current P&L is within the expected range for the strategy and time elapsed. | If P&L is significantly different, investigate reason. | — |
| MGT-018 | Is there any profit to lock in? | If profit target is approached, consider trailing stop to lock in gains. | Do not exit prematurely due to fear. Follow the plan. | PRF-023 |
| MGT-019 | Is there any loss that requires action? | If loss is approaching stop level, prepare to exit. | Do not move stop. Let the stop execute as planned. | PRF-022 |

### 12.7 Adjustment & Rolling

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| MGT-020 | Does the position require adjustment? | Price has moved against the position but thesis is still valid. | Apply predefined adjustment rules. Do not adjust emotionally. | PRF-028 |
| MGT-021 | Is rolling the position appropriate? | Rolling forward in time or to a different strike improves the risk profile. | If rolling merely defers an inevitable loss, close instead. | NAT Ch. 10 |
| MGT-022 | Has the position exceeded the maximum holding period? | Time stop triggered. The thesis has not materialized within expected timeframe. | Exit the position. Do not extend the time stop without documented justification. | PRF-021 |
| MGT-023 | Is scaling in/out appropriate? | Adding to winning positions (pyramiding) or reducing losing positions should follow predefined rules. | Never scale into a losing position without a predefined rule. | PRF-004 |

---

## 13. EXIT CHECKLIST

**ID:** CHK-EXT-001  
**Mandatory For:** ALL trades at exit  
**Timing:** When any exit condition is triggered  
**Purpose:** Ensure the exit decision is rational, rule-based, and correctly executed

### 13.1 Profit Target Exit

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXT-001 | Has the profit target been reached? | Price at or beyond the predefined profit target. | Execute exit according to the plan. Do not get greedy. | PRF-023 |
| EXT-002 | Should the profit target be trailed? | If trend is strong, consider trailing stop to capture additional profit. | If trailing, use predefined trailing method (volatility-based or percentage-based). | MAC |
| EXT-003 | Is early exit justified by new information? | New information (news, data, technical breakdown) suggests that further profit is unlikely. | If new evidence supports early exit, exit and document reason. | PRF-040 |

### 13.2 Stop Loss Exit

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXT-004 | Has the stop loss been triggered? | Price reached or breached the stop level. | Execute stop immediately. Do not hesitate. | PRF-012 |
| EXT-005 | Is the stop being executed at a fair price? | For limit stops: fill within reasonable slippage. For market stops: accept market price. | Slippage may occur. Accept it as a cost of protection. | PRF-024 |
| EXT-006 | Is the stop being moved? | Stops should only be moved to reduce risk or lock in profits. | If moving stop away to avoid loss, this violates PRF-022. Stop. | PRF-022 |

### 13.3 Time Stop Exit

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXT-007 | Has the maximum holding period been reached? | Time stop threshold reached. | Close the position. The thesis has not materialized in time. | PRF-021 |
| EXT-008 | Has a catalyst passed without the expected move? | Event (earnings, data, expiry) has passed and the expected move did not materialize. | Exit. The catalyst was the reason for the trade. Without it, no edge remains. | PRF-035 |

### 13.4 Invalidation Exit

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXT-009 | Has the trade thesis been invalidated? | Original reason for entry is no longer valid (trend reversed, support broken, catalyst passed). | Exit immediately. Do not wait for a better price. | PRF-040 |
| EXT-010 | Has an unexpected event occurred that invalidates the thesis? | Black swan, regulatory change, corporate action, or other unforeseen event. | Exit immediately. Re-evaluate after market stabilizes. | PRF-033 |
| EXT-011 | Has the market regime shifted? | Previously trending market is now ranging, or vice versa. | If the strategy is incompatible with the new regime, exit. | PRF-014 |

### 13.5 Greeks-Based Exit

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXT-012 | Has gamma become unmanageable? | Gamma exposure exceeds acceptable threshold (especially near expiry). | Close or roll the position. | PRF-170 — PRF-174 |
| EXT-013 | Has IV expanded beyond acceptable level (for short vega)? | IV expansion has reached the predefined volatility stop level. | Close short vega position. Do not wait for recovery. | RSK-004, PRF-118 |
| EXT-014 | Have theta benefits been fully captured (for short premium)? | Most of the premium has decayed (e.g., 70-80% of max profit captured). | Close position. Remaining premium may not justify the tail risk. | NAT Ch. 14 |

### 13.6 Exit Execution

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXT-015 | Is the exit order placed correctly? | Correct instrument, quantity, order type, and routing. | Double-check before submitting. | Broker Platform |
| EXT-016 | Is the exit confirmed? | Fill confirmation received. | If not confirmed, verify with broker. | Broker Platform |
| EXT-017 | Is the exit recorded in the journal? | Exit price, time, P&L, and reason for exit recorded. | Record immediately after exit. | PRF-041, PRF-047 |

---

## 14. EXPIRY CHECKLIST

**ID:** CHK-EXP-001  
**Mandatory For:** ALL options positions within 5 trading days of expiry  
**Timing:** Starting 5 days before expiry; intensified in the final 2 days  
**Purpose:** Manage assignment, exercise, pin risk, and roll decisions systematically

### 14.1 Pre-Expiry Assessment

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXP-001 | Is the expiry date confirmed? | Expiry date, time, and cutoff times known. | Confirm exchange circular for expiry schedule. | NSE India, SEBI |
| EXP-002 | Is the settlement type confirmed? | Cash-settled or physically-settled confirmed. | Physical settlement requires additional preparation (cash or stock delivery). | NSE India, OCC, CME |
| EXP-003 | Is the position at risk of assignment? | Any short option that is ITM or near ITM may be assigned. | If assignment risk exists, decide to close, roll, or accept assignment. | PRF-112, PRF-113 |
| EXP-004 | Is the position subject to exercise? | Any long ITM option should be exercised if beneficial, or sold before expiry. | Decide to exercise, sell, or let expire worthless. | PRF-189 |

### 14.2 Short Options Management

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXP-005 | Should short options be closed? | If closing before expiry is part of the management plan, execute the close. | If not closed, risk of assignment or pin risk at expiration. | PRF-187 |
| EXP-006 | Should short options be rolled? | Rolling forward in time or to a different strike extends the position while managing risk. | If rolling, define new strike and expiry with favorable risk profile. | PRF-028 |
| EXP-007 | Is the pin risk acceptable? | If the underlying settles near the short strike at expiration, pin risk (uncertainty about assignment) exists. | If pin risk is significant, close the position before expiration. | PRF-190 |
| EXP-008 | Are OTM short options truly at risk? | OTM options can be assigned if the underlying moves ITM in the final moments. | Close OTM options that are within 1 bid-ask spread of being ITM. | PRF-188 |

### 14.3 Long Options Management

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXP-009 | Should long options be exercised? | ITM options with remaining intrinsic value should be exercised (or sold to capture time value). | If exercising, ensure sufficient capital for resulting position. | PRF-189 |
| EXP-010 | Should long options be sold before expiry? | Selling before expiry captures any remaining time value. OTM options become worthless at expiry. | Sell OTM options before expiry to salvage any remaining premium. | PRF-189 |
| EXP-011 | Should long options be rolled? | If the thesis is still valid, consider rolling to the next expiry. | If thesis is dead, close. Do not roll to avoid taking a loss. | PRF-028 |

### 14.4 Physical Settlement

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXP-012 | Is cash available for physical settlement? | For long call exercise (buy stock): sufficient cash available. For short put assignment (buy stock): sufficient cash. | If cash insufficient, close before expiry or arrange financing. | NSE India, SEBI |
| EXP-013 | Is stock available for physical settlement? | For short call assignment (sell stock): stock available. For long put exercise (sell stock): stock available. | If stock not available, close before expiry. | NSE India |
| EXP-014 | Are delivery timelines known? | Settlement date, pay-in/pay-out dates confirmed. | Confirm with broker and clearing corporation. | NSE Clearing |

### 14.5 Expiration Day Actions

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXP-015 | Are all positions reviewed before the cutoff time? | Complete review before the option expiration cutoff (usually end of trading hours). | If not reviewed, positions may expire or be assigned unexpectedly. | PRF-187 |
| EXP-016 | Are closing orders placed before cutoff? | Any positions to be closed must be executed before the expiration cutoff. | If cutoff is missed, position will settle at expiration. | NSE India |
| EXP-017 | Is the expiry outcome recorded? | Resulting position (closed, exercised, assigned, expired) recorded in the journal. | Record for P&L and tax purposes. | PRF-041 |

### 14.6 Post-Expiry Actions

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| EXP-018 | If assigned: is the resulting position within risk limits? | Stock position from assignment must be managed within defined risk limits. | If stock position creates unacceptable risk, close immediately. | PRF-114, PRF-115 |
| EXP-019 | If exercised: is the resulting position intended? | Stock from exercise aligns with investment objectives. | If unintended, close the stock position immediately. | PRF-114 |
| EXP-020 | Are settlement funds confirmed? | Pay-in/pay-out confirmed with broker. Settlement of funds completes. | Follow up with broker if not settled within expected timeframe. | NSE Clearing |

---

## 15. POST TRADE REVIEW CHECKLIST

**ID:** CHK-RVW-001  
**Mandatory For:** ALL closed trades  
**Timing:** After the trade is fully closed  
**Purpose:** Extract lessons, evaluate process adherence, and improve future performance

### 15.1 Trade Outcome

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RVW-001 | What was the P&L of the trade? | Net P&L recorded (premium ± exercise/assignment, minus all transaction costs). | Record exact figure. Do not estimate. | PRF-041 |
| RVW-002 | Was the P&L within expected range? | Outcome compared to expected P&L at entry. | If outcome was far from expected, investigate reason. | — |
| RVW-003 | Was the exit triggered by profit target, stop loss, time stop, or invalidation? | Exit reason documented. | If exit reason was not predefined, flag for review. | PRF-021 |
| RVW-004 | Was the position held to expiry? | If yes, review expiry management decisions. | Assess whether holding to expiry was the correct decision. | — |

### 15.2 Process Adherence

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RVW-005 | Were all pre-trade checklists completed? | Universal, Market, Trade Qualification, Risk, and appropriate Strategy checklists were evaluated. | If any checklist was skipped, identify why and fix process. | PRF-009 |
| RVW-006 | Were all entry conditions satisfied at the time of entry? | Entry checklist items passed. | If entry conditions were not fully satisfied, flag entry discipline issue. | PRF-029 |
| RVW-007 | Were position management rules followed? | Adjustments, hedging, and monitoring followed predefined rules. | If rules were violated, identify corrective action. | PRF-028 |
| RVW-008 | Was the exit executed according to plan? | Exit followed the predefined exit criteria. | If exit deviated from plan, document the reason. | PRF-021 |
| RVW-009 | Were any rules violated? | All applicable PRF rules, strategy rules, and risk rules were obeyed. | If any rule was violated, identify root cause and corrective action. | PRF-030 |

### 15.3 Emotional & Psychological Assessment

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RVW-010 | Was the trader in the right state of mind? | No emotional override, no revenge trading, no fear-based decision. | If emotional state affected decisions, flag for psychology review. | PRF-043, PRF-045 |
| RVW-011 | Was discipline maintained throughout? | Entry, management, and exit followed the plan without emotional deviation. | If discipline lapsed, identify trigger and corrective action. | PRF-005 |
| RVW-012 | Were any cognitive biases identified? | Confirmation bias, recency bias, anchoring, loss aversion, etc. noted. | Document bias and plan to avoid in future. | MD, PRF-034 |

### 15.4 Lessons & Improvement

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RVW-013 | What was learned from this trade? | At least one lesson extracted and documented. | If no lesson, the trade did not contribute to improvement. | PRF-047 |
| RVW-014 | What would be done differently? | Specific improvement identified for future similar trades. | Document improvement for future reference. | PRF-008 |
| RVW-015 | Does this trade reveal any process weakness? | Process gap or weakness identified (e.g., adjustment rules unclear, stop placement inconsistent). | Document weakness and propose fix. | PRF-008 |
| RVW-016 | Should the strategy or checklist be updated? | If the trade revealed an edge case or missing checklist item, update accordingly. | Update relevant documents. | — |
| RVW-017 | Is the trade journal entry complete? | Entry rationale, exit rationale, P&L, lessons, and process adherence recorded. | Complete the entry before next trade. | PRF-041, PRF-047 |

### 15.5 Continuous Improvement

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| RVW-018 | Is the win rate calculated? | Running win rate for the strategy maintained. | Calculate win rate for performance tracking. | FRM-181 |
| RVW-019 | Is the profit factor calculated? | Gross profit / gross loss for the strategy maintained. | Calculate profit factor for strategy evaluation. | FRM-182 |
| RVW-020 | Is the Sharpe-like ratio tracked? | Risk-adjusted return metric for the strategy tracked over time. | Calculate risk-adjusted performance. | FRM-157 |

---

## 16. PSYCHOLOGY CHECKLIST

**ID:** CHK-PSY-001  
**Mandatory For:** ALL trades, especially after significant wins/losses  
**Timing:** Before every trade; triggered after significant P&L events  
**Purpose:** Identify and neutralize cognitive biases and emotional states that impair decision quality

### 16.1 Pre-Trade State Assessment

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PSY-001 | Am I emotionally neutral right now? | No strong emotions (excitement, fear, frustration, anxiety, euphoria). | If emotional, do not trade. Wait 30 minutes or return tomorrow. | PRF-043, MD |
| PSY-002 | Is this trade a revenge trade? | Trade is not motivated by a desire to recover a previous loss. | If revenge motivation is detected, skip the trade. | PRF-045 |
| PSY-003 | Is this trade a boredom trade? | Trade is based on a valid setup, not just a desire to be in the market. | If no valid setup exists, do not trade. | PRF-046 |
| PSY-004 | Am I trying to "get even"? | No compulsion to recover a loss from earlier in the session. | If "getting even" is the motivation, stop trading for the day. | PRF-045 |

### 16.2 Bias Detection

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PSY-005 | Is confirmation bias present? | Seeking evidence that confirms existing view while ignoring contradictory evidence. | Actively seek disconfirming evidence. If none exists, trust original thesis. | MD Ch. 4, PRF-034 |
| PSY-006 | Is recency bias present? | Overweighting recent events (wins or losses) relative to longer-term evidence. | Objectively evaluate the current setup independent of recent outcomes. | MD Ch. 6 |
| PSY-007 | Is anchoring present? | Fixating on a specific price level (entry price, previous high) rather than current market conditions. | Base decisions on current market price and conditions, not past prices. | MD |
| PSY-008 | Is loss aversion influencing the decision? | Avoiding a necessary loss (holding a losing position) or taking excessive risk to avoid a small loss. | Accept the loss. Small losses are the cost of doing business. | MD, PRF-005 |
| PSY-009 | Is overconfidence present? | Recent wins leading to increased position size, relaxed criteria, or rule violations. | Reduce position size after wins. Maintain strict checklist adherence. | PRF-009 |

### 16.3 Discipline Check

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PSY-010 | Am I following the trading plan? | Current activity matches the predefined plan for today. | If deviating, stop. Return to the plan. | PRF-004 |
| PSY-011 | Am I making exceptions to my rules? | All active rules are being followed without exception. | If an exception is being considered, it must be documented and justified. | PRF-030 |
| PSY-012 | Is this trade in my circle of competence? | The strategy, instrument, and set-up are within my proven area of expertise. | If not, do not take the trade. Stick to what you know. | PRF-039 |

### 16.4 Physical & Mental State

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PSY-013 | Have I slept adequately? | ≥ 7 hours of sleep in the last 24 hours. | If sleep-deprived, do not trade. | PRF-043 |
| PSY-014 | Am I physically healthy? | No illness, pain, or medication that impairs judgment. | Do not trade. Health is more important. | PRF-043 |
| PSY-015 | Am I free from distractions? | No significant personal or professional distractions. | If distracted, do not trade. Focus is essential. | PRF-043 |
| PSY-016 | Have I eaten and hydrated? | Basic physical needs met. | Address physical needs before trading. | — |

### 16.5 Post-Loss Protocol

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PSY-017 | Have I taken a break after a loss? | After a significant loss, a 15-30 minute break has been taken before the next trade. | Take the break. Losses create emotional states that impair judgment. | MD Ch. 9 |
| PSY-018 | Have I analyzed the loss objectively? | Loss reviewed for process adherence, not just outcome. | If the loss was due to bad luck (good process), continue. If bad process, stop and fix. | PRF-042 |
| PSY-019 | Is my position size reduced after a loss? | Position size reduced by 50% after 3 consecutive losses. | If loss streak triggered, reduce size immediately. | PRF-009, PRF-141 |

### 16.6 Post-Win Protocol

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PSY-020 | Have I analyzed the win objectively? | Win reviewed for process adherence. Was it skill or luck? | If the win was due to luck, do not increase confidence. If skill, maintain discipline. | PRF-042 |
| PSY-021 | Am I becoming overconfident after wins? | Position sizes are not being increased due to recent wins. | Maintain consistent position sizing regardless of recent outcomes. | PRF-013 |
| PSY-022 | Am I relaxing my rules after wins? | Checklist adherence remains strict after wins. | Success is the most dangerous time for discipline. Maintain all rules. | PRF-030 |

---

## 17. PORTFOLIO CHECKLIST

**ID:** CHK-PTF-001  
**Mandatory For:** ALL portfolios; evaluated daily  
**Timing:** Daily (pre-market), and before any trade that changes portfolio composition  
**Purpose:** Ensure portfolio-level risk, diversification, and capital allocation remain within institutional standards

### 17.1 Portfolio Exposure

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PTF-001 | Is total portfolio at risk within limits? | Total risk (sum of all position max losses) ≤ 20% of total capital. | Reduce positions or add hedges. | PRF-086 |
| PTF-002 | Is portfolio delta within acceptable range? | Portfolio delta indicates appropriate directional exposure. | If delta is too high (low), reduce (increase) directional exposure. | GRK-001 |
| PTF-003 | Is portfolio gamma within acceptable range? | Net gamma sized for manageable convexity. | If gamma too high, reduce or add gamma hedge. | GRK-002 |
| PTF-004 | Is portfolio theta within acceptable range? | Net theta reflects desired time decay exposure. | If theta is harming the portfolio, adjust positions. | GRK-003 |
| PTF-005 | Is portfolio vega within acceptable range? | Net vega sized to survive a 20% IV expansion (short) or contraction (long). | If vega risk exceeds limits, reduce or hedge. | GRK-004 |

### 17.2 Diversification

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PTF-006 | Are positions sufficiently uncorrelated? | Number of uncorrelated positions ≥ 5 (minimum). | Add uncorrelated positions or reduce correlated ones. | PRF-091 |
| PTF-007 | Is sector concentration within limits? | Maximum sector exposure ≤ 30% of portfolio. | Rebalance to reduce sector concentration. | PRF-089, PRF-138 |
| PTF-008 | Is strategy concentration within limits? | Maximum single strategy allocation ≤ 40% of capital. | Reduce allocation to dominant strategy. | PRF-130 |
| PTF-009 | Are at least 3 different strategy types employed? | Portfolio includes directional, neutral, and/or volatility strategies. | Diversify strategy types. | PRF-139 |
| PTF-010 | Is correlation between any two positions ≤ 0.7? | Pairwise correlation matrix reviewed. High-correlation positions noted. | If correlation > 0.7, treat positions as partially correlated for risk purposes. | PRF-016, RSK-036 |

### 17.3 Capital Allocation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PTF-011 | Is cash reserve ≥ 20% of capital? | Available cash meets the minimum reserve threshold. | Reduce positions to increase cash reserve. | PRF-131 |
| PTF-012 | Is margin headroom sufficient? | Used margin ≤ 70% of available margin capacity. | Reduce positions to free margin headroom. | PRF-126 |
| PTF-013 | Is leverage within limits? | Total notional leverage ≤ 3:1. | Reduce position sizes. | PRF-092, FRM-166 |
| PTF-014 | Is capital allocated by strategy, not conviction? | Capital allocation follows predefined strategy allocation ratios. | Reallocate to match strategy targets. | PRF-129 |

### 17.4 Risk Metrics

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PTF-015 | Is current drawdown within limits? | Current drawdown < 15% from peak. | If drawdown > 15%, stop trading. Apply recovery plan. | PRF-087, PRF-140 |
| PTF-016 | Is portfolio VaR within limits? | Daily VaR at 95% confidence within acceptable range. | If VaR exceeds limit, reduce risk exposure. | FRM-111 |
| PTF-017 | Is the stress test result acceptable? | Portfolio P&L under specified stress scenarios within survival capacity. | If stress loss exceeds survival threshold, reduce risk. | PRF-122 |
| PTF-018 | Is the risk of ruin near zero? | Probability of complete capital loss in any realistic scenario is negligible. | If risk of ruin is non-negligible, reduce risk immediately. | PRF-019, FRM-128 |

### 17.5 Performance Review

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| PTF-019 | Is portfolio performance tracked? | P&L, Sharpe ratio, win rate, profit factor tracked periodically. | Set up performance tracking if not already in place. | FRM-156, FRM-157 |
| PTF-020 | Is performance compared to benchmarks? | Portfolio performance compared to relevant benchmark (NIFTY, BANKNIFTY, VIX). | Establish benchmark comparison for context. | PRF-044 |
| PTF-021 | Are underperforming strategies identified? | Strategies with negative expectancy, poor Sharpe, or excessive drawdown identified. | Review and potentially suspend underperforming strategies. | PRF-007 |

---

## 18. AUTOMATION CHECKLIST

**ID:** CHK-AUT-001  
**Mandatory For:** ALL automated trading systems, scripts, and algorithmic strategies  
**Timing:** Before deployment; after any code change; daily during operation  
**Purpose:** Ensure automated trading systems are correctly configured, validated, and safe

### 18.1 System Configuration

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AUT-001 | Are all required inputs defined? | Strike, expiry, instrument, strategy parameters, position size all specified. | If any required input is missing, do not run. | Strategy Document |
| AUT-002 | Are all required API connections active? | Broker API, market data API, exchange feed all connected and authenticated. | If any API is down, do not run automated trading. | Broker, Data Provider |
| AUT-003 | Are validation rules configured? | Pre-trade validation rules (max loss, position size, Greeks limits) are coded and active. | If validation rules are not implemented, do not deploy. | PRF-001 — PRF-030 |
| AUT-004 | Are error handling routines tested? | Connection loss, API timeout, partial fill, rejection scenarios all have defined handling. | If error handling is incomplete, do not deploy. | — |
| AUT-005 | Are fallback rules defined? | If the system cannot execute the intended trade, what is the fallback? Skip? Alert? Reduce size? | Define fallback behavior before deployment. | — |

### 18.2 Data Quality

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AUT-006 | Is market data fresh? | Data timestamp within acceptable threshold (e.g., < 1 second for real-time, < 1 minute for delayed). | If data is stale, pause automated trading until fresh data is available. | PRF-078 |
| AUT-007 | Are missing data points handled? | Zero or null values do not cause incorrect calculations. | Implement data validation checks before using any data point. | — |
| AUT-008 | Are data anomalies detected? | Price spikes, zero volume, OI gaps, etc. flagged. | If anomaly detected, pause and alert for manual review. | — |
| AUT-009 | Is OI data validated? | OI change direction, strike concentration, and PCR are calculated correctly. | Validate OI calculation logic before deployment. | NSE India |
| AUT-010 | Is Greeks data validated? | Delta, gamma, theta, vega calculations match expected theoretical values. | Validate Greeks calculation against independent source. | MASTER_GREEKS.md |

### 18.3 Risk Controls

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AUT-011 | Is a maximum daily loss limit implemented? | System automatically stops trading if daily loss limit is breached. | If no kill switch, implement one before deployment. | PRF-142 |
| AUT-012 | Is a maximum position size enforced? | System cannot exceed predefined position size limits. | Hard-code position size limit in system logic. | PRF-001 |
| AUT-013 | Is a circuit breaker implemented? | System pauses trading if abnormal market conditions (VIX spike, circuit breaker) are detected. | Implement market condition monitoring and auto-pause. | PRF-143 |
| AUT-014 | Is manual override possible? | Trader can manually stop the automated system at any time. | Ensure manual kill switch is accessible and tested. | — |
| AUT-015 | Are risk limits checked before every order? | Pre-order validation includes max loss, position size, Greeks, and margin checks. | If any check fails, order is not placed. | PRF-015 |

### 18.4 Operational Checks

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AUT-016 | Are log files being generated? | All trades, errors, and system events are logged with timestamps. | Enable comprehensive logging before deployment. | — |
| AUT-017 | Are trade confirmations being recorded? | Order ID, fill price, quantity, time, and commission recorded for every trade. | Confirm trade recording is operational. | PRF-041 |
| AUT-018 | Is the system running on a stable platform? | Server/VPS uptime, network connectivity, power supply are reliable. | Use redundant infrastructure for critical automated trading. | — |
| AUT-019 | Are alerts configured? | SMS, email, or push notifications for critical events (order rejection, max loss, system failure). | Configure alerts before deployment. | — |
| AUT-020 | Has the system been backtested? | Strategy backtested on historical data with realistic assumptions (slippage, costs). | If not backtested, do not deploy live. | EC Ch. 3 |
| AUT-021 | Has the system been paper-traded? | Strategy tested in simulated environment for at least 20 trades or 1 month. | If not paper-tested, do not deploy live. | — |

### 18.5 Code & Version Control

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AUT-022 | Is the code under version control? | Git or other VCS used. All changes tracked. | Put code under version control before deployment. | — |
| AUT-023 | Have code changes been reviewed? | Changes reviewed by a second developer or senior trader. | Never deploy unreviewed code changes. | — |
| AUT-024 | Is the deployed version known? | Which version/tag is deployed is recorded and documented. | Document deployed version for audit trail. | — |
| AUT-025 | Are dependencies (libraries, APIs) version-controlled? | All dependency versions are pinned and reproducible. | Use requirements.txt, package.json, or equivalent. | — |

---

## 19. AI VALIDATION CHECKLIST

**ID:** CHK-AIV-001  
**Mandatory For:** ALL AI-generated trading recommendations  
**Timing:** Before every recommendation is delivered to the user  
**Purpose:** Ensure all AI recommendations are validated against market data freshness, strategy rules, and risk constraints before delivery

### 19.1 Data Freshness Validation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AIV-001 | Is market data fresh? | Current price, volume, bid-ask data timestamped within acceptable threshold (e.g., < 5 minutes). | If stale, flag "Data may be stale. Validate before execution." | PRF-067, PRF-078 |
| AIV-002 | Is OI data fresh? | OI data from the most recent available session. | If OI data is stale, note: "OI data from previous session." | NSE India |
| AIV-003 | Is PCR data fresh? | PCR data from the most recent available session. | If PCR data is stale, note limitation. | NSE India |
| AIV-004 | Is IV data fresh? | IV data from the most recent available calculation. | If IV data is stale, flag volatility check as unreliable. | NSE India, CBOE |
| AIV-005 | Is VIX/India VIX data fresh? | VIX from the most recent available calculation. | If VIX data is stale, note limitation. | NSE India, CBOE |
| AIV-006 | Are corporate actions data up to date? | Dividends, stock splits, bonus issues for the underlying are current. | Flag if corporate action is pending and may affect position. | NSE India, SEBI |
| AIV-007 | Are economic event data current? | Scheduled events (budget, RBI policy, Fed) and their dates are verified. | If event data is missing or stale, flag event risk as unknown. | Economic Calendar |

### 19.2 Strategy Rules Validation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AIV-008 | Does the strategy satisfy the current market regime? | Market regime (trending, ranging, volatile) is compatible with the strategy. | If incompatible, suggest alternative strategy. | PRF-014, PRF-150 — PRF-153 |
| AIV-009 | Are all strategy-specific conditions satisfied? | The specific strategy checklist (CHK-STR-*) items pass. | If any condition fails, do not recommend the strategy. | MASTER_STRATEGIES.md |
| AIV-010 | Is the strategy within the user's defined risk tolerance? | Strategy risk profile matches user's documented risk tolerance. | If risk tolerance is exceeded, do not recommend. | PRF-057 |
| AIV-011 | Is the strategy consistent with documented rules? | No PRF rule is violated by the recommendation. | If any rule is violated, reject the recommendation. | PRF-030 |

### 19.3 Risk Rules Validation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AIV-012 | Is max loss within limits? | Single trade max loss ≤ 2% of capital. | Reject recommendation. State risk limit breach. | PRF-001 |
| AIV-013 | Is position size appropriate? | Position size calculated using defined method (not conviction-based). | Recalculate position size or reject. | PRF-013 |
| AIV-014 | Is risk-reward ratio acceptable? | RR ≥ 1:2. | Flag insufficient RR and suggest restructuring. | PRF-097 |
| AIV-015 | Is expected value positive? | EV > 0 after all costs. | Reject recommendation. Negative expectancy trade. | PRF-098 |
| AIV-016 | Are portfolio risk limits respected? | Portfolio delta, gamma, vega, theta remain within limits after the trade. | Flag portfolio risk breach and suggest size reduction. | PRF-086 — PRF-090 |

### 19.4 Conflict Validation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AIV-017 | Are all signals aligned? | Trend, OI, PCR, IV, and technical signals are consistent. | If conflicts exist, apply conflict resolution rules (PRF-201 — PRF-208). | PRF-201 — PRF-208 |
| AIV-018 | If signals conflict, is the resolution documented? | Conflict resolution with rationale included in recommendation. | If conflict not resolved, reduce confidence. | PRF-208 |
| AIV-019 | Are contradictory signals mentioned? | User is informed of any signals that contradict the recommendation. | If contradictory signals are hidden, the recommendation is incomplete. | PRF-056 |

### 19.5 Confidence Validation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AIV-020 | Is the confidence score calculated? | Confidence score computed using defined formula from DECISION_ENGINE.md. | If confidence not calculated, default to Very Low. | DEC-118, DEC-170 |
| AIV-021 | Is the confidence level ≥ 0.20? | Confidence score ≥ 0.20 (Very Low minimum). | If confidence < 0.20, reject recommendation. | PRF-058, PRF-196 |
| AIV-022 | Is the confidence level disclosed? | Confidence score and level explicitly stated in the output. | Add confidence disclosure. | PRF-052, PRF-068 |

### 19.6 Output Quality Validation

| # | Check | Pass Condition | Fail Action | Source |
|---|-------|----------------|-------------|--------|
| AIV-023 | Is probabilistic language used? | "Suggests," "indicates," "implies" — never "will," "definitely," "certainly." | Rewrite using probabilistic language. | PRF-083 |
| AIV-024 | Are sources cited? | Every factual claim has a source citation (document, chapter, ID). | Add missing citations. | PRF-054, PRF-069 |
| AIV-025 | Are stable concepts vs. dynamic data distinguished? | Theoretical knowledge vs. current market data clearly separated. | Ensure separation is clear. | PRF-060 |
| AIV-026 | Are multiple scenarios presented? | At least 2 scenarios (base case + alternate) with probability estimates. | Add scenario analysis. | PRF-056, PRF-072 |
| AIV-027 | Are risks disclosed? | At least 3 material risk factors identified and explained. | Add risk disclosure. | PRF-075 |
| AIV-028 | Is the recommendation free from personalized investment advice? | No "you should buy/sell" language. Educational/analytical tone. | Remove personalized advice language. | PRF-059, PRF-076 |
| AIV-029 | Is the recommendation free from profit guarantees? | No statement implying guaranteed profit or certain outcome. | Remove guarantee language. | PRF-053, PRF-073 |
| AIV-030 | Are assumptions explicitly stated? | Any assumptions made during analysis are clearly identified. | Add assumptions disclosure. | PRF-070 |

---

## 20. INSTITUTIONAL BEST PRACTICES

### 20.1 Trading Desk Standards

| # | Best Practice | Rationale | Source |
|---|---------------|-----------|--------|
| BPR-001 | Daily pre-market review of all open positions and upcoming events. | Ensures no position is neglected and all events are anticipated. | MAC, Institutional |
| BPR-002 | Written trade plan for every trading day. | Reduces impulsive decisions during market hours. | PRF-004 |
| BPR-003 | Post-market reconciliation of all fills, P&L, and positions. | Ensures accuracy of records and early detection of errors. | Broker, Exchange |
| BPR-004 | Weekly performance review of all strategies and positions. | Identifies underperforming strategies and process issues. | PRF-042 |
| BPR-005 | Monthly risk report including VaR, drawdown, Greeks, and exposure. | Institutional standard for risk governance. | FRM Curriculum |
| BPR-006 | Quarterly strategy and checklist review. | Ensures relevance as market conditions and regulatory framework evolve. | — |
| BPR-007 | Independent verification of all pricing and risk calculations. | Prevents single-point-of-failure in system calculations. | Institutional |
| BPR-008 | Segregation of duties: trader, risk manager, operations. | Prevents conflicts of interest and ensures checks and balances. | SEBI, Institutional |
| BPR-009 | Documented escalation procedures for limit breaches and errors. | Ensures systematic response to exceptions. | Institutional |
| BPR-010 | Business continuity plan for system failures. | Ensures trading can continue during infrastructure disruptions. | Institutional |

### 20.2 Trade Documentation Standards

| # | Standard | Requirement |
|---|----------|-------------|
| BPR-011 | Every trade must have a unique Trade ID. | Enables traceability and audit trail. |
| BPR-012 | Trade records must include entry/exit time with seconds precision. | Required for performance analysis and dispute resolution. |
| BPR-013 | Trade rationale must be documented at entry, not after exit. | Prevents hindsight bias in trade evaluation. |
| BPR-014 | Exit rationale must be documented at exit, not later. | Captures the actual reason for exit. |
| BPR-015 | All checklist evaluations must be retained with timestamps. | Enables audit of decision quality. |
| BPR-016 | Trade journal entries must include at least one lesson learned. | Ensures continuous improvement. |
| BPR-017 | Violations of rules must be documented with root cause analysis. | Enables systemic improvement. |

### 20.3 Communication Standards

| # | Standard | Requirement |
|---|----------|-------------|
| BPR-018 | All trading instructions must be clear and unambiguous. | Prevents execution errors. |
| BPR-019 | Confirmations must be acknowledged before the next action. | Ensures no step is missed. |
| BPR-020 | Emergency communications protocol must be documented. | For system failures, margin calls, or market disruptions. |

---

## 21. COMMON ERRORS

### 21.1 Pre-Trade Errors

| # | Error | Root Cause | Prevention |
|---|-------|------------|------------|
| ERR-001 | Entering a trade without a predefined exit plan. | Lack of preparation. | Apply CHK-EXT-001 before entry. |
| ERR-002 | Entering a trade without a defined stop loss. | Overconfidence or lack of discipline. | Apply PRF-012, CHK-RSK-005. |
| ERR-003 | Entering a trade during the first 15 minutes of market open. | Impatience. | Wait for market to stabilize. UNV-006 check. |
| ERR-004 | Entering a trade immediately after a significant win or loss. | Emotional state (euphoria or revenge). | Apply PSY-001, PSY-002 checks. |
| ERR-005 | Trading an instrument or strategy without understanding its mechanics. | Circle of competence violation. | Apply PRF-039. |
| ERR-006 | Taking a trade that does not match the current market regime. | Ignoring higher-level conditions. | Apply CHK-MKT-001. |
| ERR-007 | Taking a trade based on a single indicator or single confirmation. | Insufficient evidence. | Apply PRF-055. |
| ERR-008 | Taking a trade where the maximum loss cannot be calculated. | Undefined risk. | Apply PRF-002. |

### 21.2 Execution Errors

| # | Error | Root Cause | Prevention |
|---|-------|------------|------------|
| ERR-009 | Incorrect quantity (too many or too few lots). | Fat-finger error. | Double-check order quantity before submission. |
| ERR-010 | Incorrect instrument (wrong strike, wrong expiry, wrong underlying). | Selection error. | Verify instrument details before order. |
| ERR-011 | Incorrect order type (market instead of limit, or vice versa). | Fatigue or haste. | Confirm order type before submission. |
| ERR-012 | Placing multi-leg orders as individual legs. | Spread order not used. | Always use spread order for multi-leg trades. |
| ERR-013 | Accepting a partial fill without managing the remaining legs. | Leg risk ignored. | Cancel or adjust remaining legs immediately. |
| ERR-014 | Chasing a price that has moved away from the intended entry. | FOMO (fear of missing out). | Apply PRF-029. |

### 21.3 Position Management Errors

| # | Error | Root Cause | Prevention |
|---|-------|------------|------------|
| ERR-015 | Moving a stop loss further away on a losing position. | Hope-based trading. | Apply PRF-022. |
| ERR-016 | Adding to a losing position without a predefined rule. | Averaging down emotionally. | Apply PRF-004. |
| ERR-017 | Not adjusting a position when the thesis is invalidated. | Denial or hope. | Apply PRF-040. |
| ERR-018 | Holding a position through expiration without a plan. | Negligence or oversight. | Apply CHK-EXP-001. |
| ERR-019 | Not rolling or closing short options before expiry. | Oversight or inertia. | Apply EXP-005, EXP-006. |
| ERR-020 | Letting a small profit turn into a loss. | Greed or lack of trailing stop. | Apply MGT-018. |

### 21.4 Exit Errors

| # | Error | Root Cause | Prevention |
|---|-------|------------|------------|
| ERR-021 | Exiting a winning position too early due to fear. | Fear of losing profits. | Apply PRF-023. |
| ERR-022 | Holding a losing position too long hoping for a recovery. | Hope over evidence. | Apply PRF-005. |
| ERR-023 | Exiting at market close in a falling market (bad fill). | Panic exit. | Use limit orders, accept the loss that was predefined. |
| ERR-024 | Not exiting when the original catalyst fails to materialize. | Denial of thesis invalidation. | Apply PRF-040. |

### 21.5 Risk Management Errors

| # | Error | Root Cause | Prevention |
|---|-------|------------|------------|
| ERR-025 | Risking more than 2% on a single trade. | Overconfidence or desperation. | Apply PRF-001. |
| ERR-026 | Having too many correlated positions (hidden concentration). | Ignoring correlation. | Apply PRF-008, PTF-010. |
| ERR-027 | Not sizing positions for gap risk. | Ignoring overnight risk. | Apply PRF-108. |
| ERR-028 | Ignoring tail risk in short premium strategies. | Underestimating black swan events. | Apply PRF-121. |
| ERR-029 | Using full Kelly for position sizing. | Over-optimization. | Apply PRF-133, PRF-134. |
| ERR-030 | Trading without margin headroom. | Over-leverage. | Apply PRF-126, PTF-012. |

### 21.6 Psychology Errors

| # | Error | Root Cause | Prevention |
|---|-------|------------|------------|
| ERR-031 | Revenge trading after a loss. | Emotional need to "get even." | Apply PRF-045, PSY-002. |
| ERR-032 | Overtrading after a win (euphoria). | Overconfidence. | Apply PSY-009, PSY-021. |
| ERR-033 | Breaking rules for "just this one trade." | Discipline lapse. | Apply PRF-030. |
| ERR-034 | Letting a losing trade become an investment. | Refusal to accept loss. | Apply PRF-005. |

---

## 22. COMMON VIOLATIONS

### 22.1 Professional Rules Violations

| # | Violation | PRF Rule | Impact |
|---|-----------|----------|--------|
| VIO-001 | Entering a trade without a defined stop loss. | PRF-002, PRF-012 | Undefined downside risk. |
| VIO-002 | Risking more than 2% on a single trade. | PRF-001 | Potential for catastrophic loss. |
| VIO-003 | Adding to a losing position without a rule. | PRF-004 | Transforms small loss into large loss. |
| VIO-004 | Trading during a drawdown without reducing size. | PRF-009 | Amplifies drawdown. |
| VIO-005 | Ignoring market regime in strategy selection. | PRF-014 | Strategy-market mismatch. |
| VIO-006 | Overriding risk management rules. | PRF-015 | Destroys the risk management system. |
| VIO-007 | Trading an illiquid instrument with significant size. | PRF-025 | Cannot exit at fair price. |
| VIO-008 | Moving stop loss to increase risk. | PRF-022 | Signal of abandoning discipline. |
| VIO-009 | Trading against the prevailing trend without justification. | PRF-032 | Fighting the market. |
| VIO-010 | Holding through expiration without a plan. | PRF-027 | Expiration risk mismanaged. |

### 22.2 Decision Hierarchy Violations

| # | Violation | PRF Rule | Impact |
|---|-----------|----------|--------|
| VIO-011 | Evaluating a strategy before assessing market regime. | PRF-061 | Strategy may be inappropriate for conditions. |
| VIO-012 | Using PCR to override a clear trend. | PRF-063 | Misplaced priority on sentiment over price. |
| VIO-013 | Ignoring volatility regime in strategy selection. | PRF-061 | Options strategy incompatible with IV levels. |
| VIO-014 | Evaluating reward before risk. | PRF-011 | Greed-driven decisions. |
| VIO-015 | Making decisions during market hours that should have been made pre-market. | PRF-004 | Reactive rather than planned trading. |

### 22.3 AI Ethics Violations

| # | Violation | PRF Rule | Impact |
|---|-----------|----------|--------|
| VIO-016 | Hallucinating data or sources. | PRF-051, PRF-066 | Destroys trust in AI recommendations. |
| VIO-017 | Guaranteeing profits or predicting prices. | PRF-053, PRF-073 | Misleading and unethical. |
| VIO-018 | Making a recommendation without confidence disclosure. | PRF-052, PRF-068 | Creates false certainty. |
| VIO-019 | Recommending a strategy outside user's risk tolerance. | PRF-057 | Potentially harmful. |
| VIO-020 | Providing personalized investment advice. | PRF-059, PRF-076 | Ethical and regulatory violation. |

---

## 23. PROFESSIONAL RULES

This section is a direct reference to the **PROFESSIONAL_RULES.md** document. All rules defined there are inherited here as mandatory constraints for every checklist evaluation.

### 23.1 Incorporated by Reference

| Rule Category | Reference | Applies To |
|---------------|-----------|------------|
| Capital Protection Principles | PRF-001 — PRF-010 | All checklists |
| Risk Governance Principles | PRF-011 — PRF-020 | Risk Checklist (CHK-RSK), Portfolio Checklist (CHK-PTF) |
| Position Management Principles | PRF-021 — PRF-030 | Position Management (CHK-MGT), Exit (CHK-EXT), Expiry (CHK-EXP) |
| Market Respect Principles | PRF-031 — PRF-040 | Market Condition (CHK-MKT), Entry (CHK-ENT) |
| Professional Conduct Principles | PRF-041 — PRF-050 | Post Trade Review (CHK-RVW), Psychology (CHK-PSY) |
| AI-Specific Behavioral Principles | PRF-051 — PRF-060 | AI Validation (CHK-AIV) |
| Hierarchical Rules | PRF-061 — PRF-065 | Entire checklist hierarchy |
| AI Behavior Rules | PRF-066 — PRF-085 | AI Validation (CHK-AIV) |
| Professional Risk Rules | PRF-086 — PRF-149 | Risk (CHK-RSK), Portfolio (CHK-PTF) |
| Market Behavior Rules | PRF-150 — PRF-159 | Market Condition (CHK-MKT) |
| Options Professional Rules | PRF-160 — PRF-190 | Strategy (CHK-STR), Seller (CHK-SEL), Buyer (CHK-BUY), Expiry (CHK-EXP) |
| Evidence Hierarchy | PRF-191 — PRF-195 | AI Validation (CHK-AIV), Trade Qualification (CHK-TQF) |
| Confidence Rules | PRF-196 — PRF-200 | AI Validation (CHK-AIV) |
| Conflict Resolution Rules | PRF-201 — PRF-208 | AI Validation (CHK-AIV) |
| AI Ethics Rules | PRF-209 — PRF-220 | AI Validation (CHK-AIV) |

### 23.2 Checklist-Specific Rule Applications

| Checklist | Key PRF Rules to Apply |
|-----------|-----------------------|
| Universal (CHK-UNV) | PRF-001, PRF-002, PRF-006, PRF-043 |
| Market Condition (CHK-MKT) | PRF-014, PRF-031 — PRF-040, PRF-150 — PRF-159 |
| Trade Qualification (CHK-TQF) | PRF-001, PRF-002, PRF-011, PRF-013, PRF-021, PRF-035, PRF-098 |
| Strategy (CHK-STR) | PRF-160 — PRF-190 |
| Seller (CHK-SEL) | PRF-112 — PRF-116, PRF-165 — PRF-169, PRF-170 — PRF-182 |
| Buyer (CHK-BUY) | PRF-160 — PRF-164, PRF-170 — PRF-178 |
| Entry (CHK-ENT) | PRF-004, PRF-021, PRF-029, PRF-040 |
| Risk (CHK-RSK) | PRF-001 — PRF-020, PRF-086 — PRF-149 |
| Execution (CHK-EXE) | PRF-024, PRF-025 |
| Position Management (CHK-MGT) | PRF-004, PRF-022, PRF-023, PRF-026, PRF-028, PRF-170 — PRF-190 |
| Exit (CHK-EXT) | PRF-005, PRF-012, PRF-021, PRF-022, PRF-023, PRF-040 |
| Expiry (CHK-EXP) | PRF-027, PRF-112 — PRF-116, PRF-183 — PRF-190 |
| Post Trade Review (CHK-RVW) | PRF-007, PRF-008, PRF-041, PRF-042, PRF-047 |
| Psychology (CHK-PSY) | PRF-043, PRF-045, PRF-046 |
| Portfolio (CHK-PTF) | PRF-086 — PRF-139 |
| Automation (CHK-AUT) | PRF-006, PRF-015 |
| AI Validation (CHK-AIV) | PRF-051 — PRF-085, PRF-191 — PRF-220 |

---

## 24. DECISION TREE

### 24.1 Master Checklist Decision Tree

```mermaid
graph TD
    START([Trade Idea]) --> UNV{Universal Checklist}
    UNV -->|Pass| MKT{Market Condition Checklist}
    UNV -->|Fail| STOP([Do Not Trade])
    MKT -->|Pass| TQF{Trade Qualification Checklist}
    MKT -->|Fail| STOP
    TQF -->|Pass| BRANCH{Options Buyer or Seller?}
    TQF -->|Fail| STOP

    BRANCH -->|Buyer| BUY{Options Buyer Checklist}
    BRANCH -->|Seller| SEL{Options Seller Checklist}
    BRANCH -->|Both| BOTH[Apply Both Buyer and Seller]

    BUY --> STR{Strategy Checklist}
    SEL --> STR
    BOTH --> STR

    STR -->|Pass| ENTR{Entry Checklist}
    STR -->|Fail| STOP

    ENTR -->|Pass| RSK{Risk Checklist}
    ENTR -->|Fail| STOP

    RSK -->|Pass| EXEC{Execution Checklist}
    RSK -->|Fail| STOP

    EXEC -->|Executed| MGT{Position Management}
    EXEC -->|Failed| STOP

    MGT -->|Active| EXT{Exit Triggered?}
    EXT -->|Yes| EXTCHK{Exit Checklist}
    EXT -->|No| MGT

    EXTCHK -->|Exit Executed| EXP{Approaching Expiry?}
    EXTCHK -->|Failed| MGT

    EXP -->|Yes| EXPCHK{Expiry Checklist}
    EXP -->|No| RVW{Post Trade Review}

    EXPCHK -->|Position Closed| RVW
    RVW --> PSYCH{Psychology Checklist}
    PSYCH --> Journal[Update Trade Journal]

    subgraph PARALLEL
        PT[Portfolio Checklist - Daily]
        AU[Automation Checklist - Per System]
        AI[AI Validation - Per Recommendation]
    end
```

### 24.2 Market Condition Decision Tree

```mermaid
graph TD
    MARKET([Market Data]) --> TREND{Trend Assessment}
    TREND -->|Strong Trend| DIR[Directional Strategies Favored]
    TREND -->|Weak/No Trend| RANGE[Neutral Strategies Favored]
    TREND -->|Unknown| WAIT[Wait for Clarity]

    DIR --> VOL{Volatility Assessment}
    RANGE --> VOL

    VOL -->|IV High| SHORT[Short Premium Strategies]<br/>Credit Spreads, IC, Butterfly
    VOL -->|IV Low| LONG[Long Premium Strategies]<br/>Debit Spreads, Straddle, Strangle
    VOL -->|IV Normal| ALL[All Strategies Viable]

    SHORT --> LIQ{Liquidity Check}
    LONG --> LIQ
    ALL --> LIQ

    LIQ -->|Adequate| OIPCR{OI & PCR Assessment}
    LIQ -->|Inadequate| REDUCE[Reduce Size or Change Strike]

    OIPCR -->|Aligns| PROCEED[Proceed to Trade Qualification]
    OIPCR -->|Conflicts| CAUTION[Reduce Confidence, Resolve Conflicts]
```

### 24.3 Exit Decision Tree

```mermaid
graph TD
    EXIT([Position Monitored]) --> CHECK{Exit Condition Triggered?}
    CHECK -->|Profit Target| PROFIT[Execute Profit Target Exit]
    CHECK -->|Stop Loss| STOPL[Execute Stop Loss Exit]
    CHECK -->|Time Stop| TIME[Execute Time Stop Exit]
    CHECK -->|Thesis Invalidated| INVAL[Execute Invalidation Exit]
    CHECK -->|Greeks Trigger| GREEK[Execute Greeks-Based Exit]
    CHECK -->|None| HOLD[Continue Monitoring]

    PROFIT --> TRAIL{Consider Trailing?}
    TRAIL -->|Yes| TRAILEXEC[Apply Trailing Stop]
    TRAIL -->|No| CLOSE[Close Position]

    STOPL --> ACCEPT[Accept Fill at Market Price]
    TIME --> CLOSE2[Close Position Immediately]
    INVAL --> CLOSE3[Close Immediately - No Hesitation]

    GREEK --> GAMMA{Gamma Unmanageable?}
    GAMMA -->|Yes| ROLL[Roll or Close]
    GAMMA -->|No| VEGA{Vega Trigger?}
    VEGA -->|Yes| CLOSE4[Close Short Vega]
    VEGA -->|No| THETA{Theta Captured?}
    THETA -->|Yes| CLOSE5[Close - Premium Captured]
    THETA -->|No| HOLD2[Continue Monitoring]
```

### 24.4 Expiry Decision Tree

```mermaid
graph TD
    EXPIRY([T-5 Days to Expiry]) --> SHORT{Short Options?}
    SHORT -->|Yes| SHORTDEC{Close, Roll, or Accept Assignment?}
    SHORT -->|No| LONG{Long Options?}

    SHORTDEC -->|Close| CLOSESHORT[Close Before Expiry Cutoff]
    SHORTDEC -->|Roll| ROLLSHORT[Roll to Next Expiry/Strike]
    SHORTDEC -->|Accept| ASSIGNMENT[Prepare for Assignment]

    ASSIGNMENT --> CASH{Cash/Stock Available?}
    CASH -->|Yes| SETTLE[Accept Settlement]
    CASH -->|No| CLOSEURGENT[Close Immediately]

    LONG --> LONGDEC{Exercise, Sell, or Let Expire?}
    LONGDEC -->|Exercise| EXERCISE[Exercise ITM Options]
    LONGDEC -->|Sell| SELLLONG[Sell to Capture Time Value]
    LONGDEC -->|Expire| WORTHLESS[Let OTM Expire Worthless]

    EXERCISE --> RESULT[Manage Resulting Position]
    SELLLONG --> CLOSED[Position Closed]
    WORTHLESS --> LOSS[Premium Lost - Record P&L]

    SUBROUTINE PIN[Pin Risk Check]
    CLOSESHORT --> PIN
    ROLLSHORT --> PIN

    PIN -->|Within Spread of ATM| CLOSENOW[Close Immediately]
    PIN -->|Safely OTM| SAFE[No Action Required]
```

---

## 25. CROSS REFERENCES

### 25.1 Master Document Links

| Document | Primary Relationship | Checklist Usage |
|----------|---------------------|-----------------|
| **MASTER_GLOSSARY.md** | Term definitions for all checklist concepts | Every term used in checklists is defined in the glossary. |
| **MASTER_FORMULAS.md** | Mathematical formulas for risk, Greeks, pricing | Formulas referenced: FRM-001 — FRM-220 for EV, VaR, Greeks, position sizing. |
| **MASTER_GREEKS.md** | Greek definitions, calculations, and management | Greeks checklists (GRK-001 — GRK-012) used in Risk, Position Management. |
| **MASTER_VOLATILITY.md** | Volatility concepts, IV, HV, skew, term structure | Volatility checks in Market Condition and Strategy checklists. |
| **MASTER_STRATEGIES.md** | Strategy definitions, entry/exit rules, risk profiles | Strategy Checklist (CHK-STR) references specific strategy IDs. |
| **MASTER_RISK.md** | Risk definitions, metrics, and management frameworks | Risk Checklist (CHK-RSK) references RSK-001 — RSK-100+. |
| **MASTER_MARKET_MECHANICS.md** | Market structure, settlement, margin, exchange rules | Execution and Expiry checklists reference market mechanics. |
| **PROFESSIONAL_RULES.md** | Constitutional governance rules | All PRF rules incorporated by reference (Section 23). |
| **DECISION_ENGINE.md** | AI reasoning framework, confidence scoring | AI Validation Checklist (CHK-AIV) uses DEC-* confidence rules. |
| **KNOWLEDGE_GRAPH.md** | Cross-document relationship mapping | All checklist IDs, PRF IDs, RSK IDs, GRK IDs map to graph nodes. |

### 25.2 ID Reference Map

| ID Prefix | Document | Example |
|-----------|----------|---------|
| CHK-* | This document (MASTER_TRADING_CHECKLISTS) | CHK-UNV-001, CHK-MKT-001 |
| PRF-* | PROFESSIONAL_RULES.md | PRF-001, PRF-002 |
| RSK-* | MASTER_RISK.md | RSK-001, RSK-032 |
| GRK-* | MASTER_GREEKS.md | GRK-001, GRK-002 |
| VOL-* | MASTER_VOLATILITY.md | VOL-011, VOL-021 |
| STR-* | MASTER_STRATEGIES.md | STR-001, STR-012 |
| FRM-* | MASTER_FORMULAS.md | FRM-001, FRM-021 |
| MKT-* | MASTER_MARKET_MECHANICS.md | MKT-010, MKT-011 |
| DEC-* | DECISION_ENGINE.md | DEC-118, DEC-170 |
| GLS-* | MASTER_GLOSSARY.md | GLS-051, GLS-151 |

### 25.3 Decision Engine Integration

| Decision Engine Component | Checklist Relevance |
|---------------------------|---------------------|
| Evidence Hierarchy (Section 10) | Market Condition and Trade Qualification checklists weight evidence per hierarchy. |
| Confidence Scoring (Section 14) | AI Validation Checklist computes confidence before recommendation. |
| Conflict Resolution (Section 12) | AI Validation Checklist applies conflict resolution rules. |
| Scenario Analysis (Section 8) | Risk Checklist includes scenario testing requirements. |
| Risk Assessment (Section 11) | Risk Checklist mirrors decision engine risk analysis. |
| Validation Checklist (Section 15) | AI Validation Checklist is the operational version of the validation gate. |

---

## 26. KNOWLEDGE GRAPH RELATIONSHIPS

### 26.1 Node Types

| Node Type | Description | Examples |
|-----------|-------------|----------|
| **Checklist** | A complete checklist category | Universal Checklist, Risk Checklist, Strategy Checklist |
| **Check Item** | An individual check within a checklist | UNV-001, RSK-001, MKT-001 |
| **Professional Rule** | A governance rule that checklists enforce | PRF-001, PRF-002 |
| **Risk Concept** | A risk management concept | Max Loss, Position Sizing, Stop Loss |
| **Greek Concept** | A Greek sensitivity | Delta, Gamma, Theta, Vega |
| **Strategy Concept** | A trading strategy | Bull Call Spread, Iron Condor, Straddle |
| **Market Concept** | A market condition or indicator | Trend, Volatility, OI, PCR |
| **Decision** | A decision output from checklist evaluation | Enter Trade, Reject, Reduce Size |

### 26.2 Node Relationships

| Relationship Type | Example | Description |
|-------------------|---------|-------------|
| **enforces** | CHK-RSK-001 → PRF-001 | Checklist item enforces a professional rule |
| **validates** | CHK-AIV-001 → DEC-118 | AI Validation validates a decision engine rule |
| **requires** | CHK-ENT-001 → CHK-MKT-001 | Entry Checklist requires Market Condition Checklist to pass first |
| **references** | CHK-MKT-006 → VOL-011 | Market Condition check references a volatility concept |
| **triggers** | CHK-MGT-020 → CHK-EXT-001 | Position Management adjustment triggers Exit Checklist |
| **precedes** | CHK-UNV-001 → CHK-MKT-001 | Universal Checklist precedes Market Condition in hierarchy |
| **parallel_to** | CHK-PTF-001 → CHK-MKT-001 | Portfolio and Market checklists run in parallel |
| **branches_from** | CHK-SEL-001 → CHK-TQF-001 | Seller checklist branches from Trade Qualification |
| **confirms** | CHK-AIV-002 → NSE India | AI Validation confirms data freshness from source |
| **violates** | VIO-001 → PRF-001 | Common violation breaks a professional rule |
| **prevents** | CHK-PSY-005 → ERR-031 | Psychology check prevents revenge trading error |

### 26.3 Knowledge Graph Query Examples

| Query | Path | Result |
|-------|------|--------|
| "What checks apply before entering a Bull Call Spread?" | CHK-UNV → CHK-MKT → CHK-TQF → CHK-STR-BCS → CHK-ENT → CHK-RSK | 30+ check items to evaluate |
| "Why was the trade rejected?" | AI Recommendation → CHK-AIV → Fail Check | Specific validation failure identified |
| "What rules govern position sizing?" | PRF-001 → PRF-013 → FRM-211 → RSK-032 | Rule chain from constitutional to formula |
| "What are the expiry risks for short options?" | CHK-EXP → PRF-112 → PRF-186 → PRF-190 | Assignment, pin risk, and roll decisions |
| "What checklist items failed in the last review?" | CHK-RVW → Fail items | Identified process weaknesses |

---

## 27. AI RETRIEVAL KEYWORDS

### 27.1 Primary Keywords (Direct Checklist Retrieval)

```
master trading checklists, trading checklist, pre-trade checklist, trade validation checklist,
entry checklist, exit checklist, risk checklist, execution checklist, position management checklist,
expiry checklist, post trade review checklist, psychology checklist, portfolio checklist,
automation checklist, ai validation checklist, strategy checklist, options seller checklist,
options buyer checklist, universal checklist, market condition checklist, trade qualification checklist
```

### 27.2 Secondary Keywords (Checklist Item Retrieval)

```
market open check, holiday check, expiry check, economic event check, corporate action check,
trading hours check, liquidity check, spread check, risk check, trend check, range check,
volatility check, liquidity check, momentum check, breadth check, volume check, OI check,
PCR check, max pain check, IV check, VIX check, market structure check, regime check,
edge check, probability check, risk reward check, win rate check, premium check,
greeks check, position size check, correlation check, capital allocation check,
stop loss check, profit target check, time stop check, invalidation check,
delta check, gamma check, theta check, vega check, vanna check, charm check,
assignment check, exercise check, roll check, margin check, stress test check,
scenario analysis check, drawdown check, revenge trading check, emotion check,
bias check, discipline check, journal check, lessons learned check
```

### 27.3 Strategy-Specific Keywords

```
bull call spread checklist, bear put spread checklist, covered call checklist, protective put checklist,
vertical spread checklist, iron condor checklist, iron butterfly checklist, calendar spread checklist,
diagonal spread checklist, straddle checklist, strangle checklist, ratio spread checklist,
backspread checklist, synthetic checklist, volatility checklist, gamma checklist, theta checklist,
income checklist, hedging checklist, cash secured put checklist, credit spread checklist
```

### 27.4 RAG Optimization Keywords

```
checklist hierarchy, decision gate, validation gate, fail-stop design, pass condition, fail action,
pre-trade validation, at-trade validation, post-trade validation, checklist philosophy,
institutional checklist, professional checklist, AI checklist, human checklist,
checklist cross reference, checklist knowledge graph, checklist metadata, checklist version
```

### 27.5 Error Detection Keywords

```
common trading errors, pre-trade errors, execution errors, position management errors,
exit errors, risk management errors, psychology errors, professional rule violations,
decision hierarchy violations, AI ethics violations, common violations
```

### 27.6 Knowledge Graph Keywords

```
checklist node, checklist relationship, checklist hierarchy node, checklist dependency,
checklist trigger, checklist branch, checklist parallel, checklist enforce, checklist validate,
checklist require, checklist reference
```

---

## 28. METADATA

### 28.1 Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | CHK-MASTER-001 |
| **Title** | MASTER_TRADING_CHECKLISTS |
| **Version** | v1.0.0 |
| **Status** | Institutional Release |
| **Classification** | Master Document |
| **Last Updated** | 2026-07-20 |
| **Maintainer** | AI Trading Copilot Knowledge Engineering |
| **RAG Optimization** | Enabled — Full keyword, embedding, and checklist-indexing |
| **Knowledge Graph Integration** | Full — Every checklist maps as decision nodes |

### 28.2 Source Hierarchy

| Priority | Source Category | Specific Sources |
|----------|----------------|------------------|
| **Primary (Highest)** | Regulatory & Exchange | NSE India, SEBI, CME Education, OCC, CBOE, NFA |
| **Primary** | Institutional Standards | CFA Institute, FRM Curriculum |
| **Secondary** | Professional Literature | McMillan, Natenberg, Sinclair (OTP, PO, VT), Hull |
| **Secondary** | Trading Psychology | Mark Douglas, Market Wizards |
| **Secondary** | Quantitative | Alpha Architect, Research Papers, Institutional Risk Management Papers |

### 28.3 Review Cycle

| Review Type | Frequency | Responsibility |
|-------------|-----------|---------------|
| **Content Review** | Quarterly | Knowledge Engineering |
| **Rule Alignment** | Quarterly | Compliance Officer |
| **Market Structure Update** | As needed (when NSE/SEBI rules change) | Knowledge Engineering |
| **Post-Incident Review** | After any significant trading error or loss | Risk Manager + Trader |
| **AI Validation Update** | As AI system capabilities evolve | AI Engineering |

### 28.4 Dependencies

| Dependency | Nature | Criticality |
|------------|--------|-------------|
| **PROFESSIONAL_RULES.md** | Constitutional governance rules | Hard — all checklists enforce PRF rules |
| **MASTER_RISK.md** | Risk definitions and thresholds | Hard — risk checklists reference RSK IDs |
| **MASTER_GREEKS.md** | Greek definitions and limits | Hard — Greeks checklists reference GRK IDs |
| **MASTER_STRATEGIES.md** | Strategy rules and parameters | Hard — strategy checklists reference STR IDs |
| **MASTER_VOLATILITY.md** | Volatility concepts | Medium — volatility checks reference VOL IDs |
| **MASTER_FORMULAS.md** | Mathematical formulas | Medium — quantitative checks reference FRM IDs |
| **MASTER_MARKET_MECHANICS.md** | Market structure | Medium — execution and expiry checks |
| **MASTER_GLOSSARY.md** | Terminology | Hard — all terms defined in glossary |
| **DECISION_ENGINE.md** | AI reasoning and confidence | Hard — AI Validation uses DEC-* rules |
| **KNOWLEDGE_GRAPH.md** | Cross-document relationships | Medium — checklist nodes link to graph |

### 28.5 Confidence

| Aspect | Rating | Notes |
|--------|--------|-------|
| **Source Reliability** | Very High | Primary sources are exchange/regulatory. Secondary sources are institutional literature. |
| **Completeness** | High | 20+ checklist categories, 300+ individual checks. May require periodic review for gaps. |
| **Cross-Reference Accuracy** | High | All IDs map to existing documents. Verified against current master documents. |
| **Regulatory Compliance** | High | Based on NSE India, SEBI, OCC, CBOE, CME, NFA standards. |
| **AI Optimization** | Very High | RAG-optimized, Knowledge Graph-optimized, Decision Engine-optimized. |

### 28.6 Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| v1.0.0 | 2026-07-20 | AI Trading Copilot Knowledge Engineering | Initial institutional release. 20+ checklist categories, 300+ individual checks. |

---

**END OF MASTER_TRADING_CHECKLISTS.md**