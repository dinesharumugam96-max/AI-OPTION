# Option Greeks — Reference Document

> **Purpose:** Authoritative reference on Option Greeks — their definitions, mathematical foundations, behaviour, interactions, and applications for options trading, risk management, and portfolio analysis — optimised for Retrieval-Augmented Generation (RAG).
> **Primary Source:** [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — Option Chain)
> **Supporting Sources:** [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), Natenberg (Option Volatility & Pricing), McMillan (Options as a Strategic Investment), Sinclair (Option Trading, Positional Option Trading, Volatility Trading)
> **Status:** v1.0 — Initial Release
> **Last Reviewed:** 2026-07-18

---

## Table of Contents

1. [Overview](#1-overview)
2. [Definition of Option Greeks](#2-definition-of-option-greeks)
3. [Why Greeks Exist](#3-why-greeks-exist)
4. [Black-Scholes Relationship](#4-black-scholes-relationship)
5. [First Order Greeks](#5-first-order-greeks)
6. [Second Order Greeks](#6-second-order-greeks)
7. [Greeks Behaviour](#7-greeks-behaviour)
8. [Greeks Matrix](#8-greeks-matrix)
9. [Greeks Interaction](#9-greeks-interaction)
10. [Greeks and Option Pricing](#10-greeks-and-option-pricing)
11. [Greeks and Indian Markets](#11-greeks-and-indian-markets)
12. [Greeks in Professional Trading](#12-greeks-in-professional-trading)
13. [Practical Trading Applications](#13-practical-trading-applications)
14. [Stable Concepts](#14-stable-concepts)
15. [Dynamic Information](#15-dynamic-information)
16. [Official Resources](#16-official-resources)
17. [Cross References](#17-cross-references)
18. [AI Retrieval Keywords](#18-ai-retrieval-keywords)
19. [Metadata](#19-metadata)
20. [Version History](#20-version-history)
21. [Disclaimer](#21-disclaimer)

---

## 1. Overview

| Field | Value |
|-------|-------|
| **Full Name** | Option Greeks |
| **Common Name** | Greeks |
| **Type** | Risk Measures / Sensitivity Metrics |
| **Category** | Options Pricing Derivatives |
| **Calculation Basis** | Partial derivatives of the option pricing model (Black-Scholes) |
| **Primary Market** | NSE India — Futures & Options Segment |
| **Data Source** | NSE Option Chain ([https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain)) |
| **Calculation Frequency** | Real-time (intraday), End-of-day (EOD) |
| **First Order Greeks** | Delta, Gamma, Theta, Vega, Rho |
| **Second Order Greeks** | Charm, Vanna, Vomma (Volga), Speed, Color, Zomma, Ultima |

**Option Greeks** are measures of the sensitivity of an option's price to changes in underlying market parameters. Each Greek quantifies the impact of a specific variable on the option premium, allowing traders to understand, predict, and manage the risks of their options positions.

The term "Greeks" originates from the use of Greek letters (and some non-Greek names) to denote these risk measures. They are partial derivatives of the option pricing model (typically Black-Scholes) with respect to each input parameter:

| Greek | Symbol | Sensitivity To |
|-------|--------|----------------|
| **Delta** | Δ | Underlying price |
| **Gamma** | Γ | Rate of change of delta with respect to underlying price |
| **Theta** | Θ | Time decay (passage of time) |
| **Vega** | ν | Implied volatility |
| **Rho** | ρ | Risk-free interest rate |

Greeks are essential tools for every options trader — from retail to institutional. They provide a common language for describing option behaviour, enable precise risk management, and form the foundation of advanced trading strategies such as delta-neutral trading, gamma scalping, and volatility arbitrage.

### Key Characteristics (Stable Concepts)

- **Derivatives of the pricing model**: Greeks are mathematical derivatives of the option pricing formula with respect to market inputs.
- **Dynamic values**: All Greeks change as market conditions, time, and volatility change.
- **Model-dependent**: Greeks are calculated using an option pricing model (typically Black-Scholes). Different models may produce different values.
- **Sign matters**: The sign of a Greek (positive or negative) indicates the direction of sensitivity.
- **Additive across positions**: Portfolio Greeks are the sum of individual position Greeks.
- **Time-varying**: Greeks change as time passes, even if all other inputs remain constant.
- **Strike and expiry dependent**: Greeks behave differently for ITM, ATM, and OTM options.
- **Essential for risk management**: Without Greeks, traders cannot quantify or manage option risk.

### Importance in Trading

| Aspect | Significance |
|--------|-------------|
| **Risk Quantification** | Greeks provide numeric measures of how option prices respond to market changes |
| **Strategy Selection** | Different strategies have different Greek profiles; Greeks help match strategy to market view |
| **Hedging** | Greeks enable precise hedging of unwanted risks (delta hedging, vega hedging) |
| **Portfolio Management** | Portfolio-level Greeks provide a complete risk picture |
| **Profit/Loss Attribution** | Greeks explain P&L by source (directional move, time decay, volatility change) |
| **Institutional Reporting** | Greeks are standard risk metrics required by regulators and risk managers |

---

## 2. Definition of Option Greeks

### 2.1 Formal Definition

Option Greeks are the partial derivatives of the option pricing function with respect to each input variable. For a European option priced using the Black-Scholes model:

```
Option Price = f(S, K, T, r, σ)

First Order Partial Derivatives:
  Delta (Δ)  = ∂f / ∂S     (Sensitivity to underlying price)
  Vega (ν)   = ∂f / ∂σ     (Sensitivity to implied volatility)
  Theta (Θ)  = ∂f / ∂T     (Sensitivity to time decay)
  Rho (ρ)    = ∂f / ∂r     (Sensitivity to interest rate)

Second Order Partial Derivatives:
  Gamma (Γ)  = ∂²f / ∂S²   (Sensitivity of delta to underlying price)
  Vanna      = ∂²f / ∂S∂σ  (Sensitivity of delta to volatility)
  Charm      = ∂²f / ∂S∂T  (Sensitivity of delta to time)
  Vomma      = ∂²f / ∂σ²   (Sensitivity of vega to volatility)
  Speed      = ∂³f / ∂S³   (Sensitivity of gamma to underlying price)
  Color      = ∂³f / ∂S²∂T (Sensitivity of gamma to time)
  Zomma      = ∂³f / ∂S²∂σ (Sensitivity of gamma to volatility)
  Ultima     = ∂³f / ∂σ³   (Sensitivity of vomma to volatility)
```

### 2.2 Conceptual Understanding

| Concept | Explanation |
|---------|-------------|
| **Greeks as risk measures** | Each Greek tells you how much your option position will gain or lose for a one-unit change in a specific market variable |
| **Greeks as exposure** | Greeks quantify your exposure to different market risks (direction, volatility, time, rates) |
| **Greeks as strategy blueprint** | The Greek profile of a strategy defines its behaviour under different market scenarios |

### 2.3 Greeks Available on NSE Option Chain

| Greek | Available on NSE | Notes |
|-------|-----------------|-------|
| **Delta** | YES | Displayed for each strike in the option chain |
| **Gamma** | YES | Displayed for each strike in the option chain |
| **Theta** | YES | Displayed for each strike in the option chain |
| **Vega** | YES | Displayed for each strike in the option chain |
| **Rho** | Sometimes | Less commonly provided; small impact for short-dated options |

> **Note:** Greeks displayed on the NSE option chain are calculated using the Black-Scholes model. Verify current availability from the official NSE Option Chain at [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain).

---

## 3. Why Greeks Exist

### 3.1 The Need for Risk Decomposition

Options are complex instruments whose prices depend on multiple variables simultaneously. Unlike stocks (where price is the primary risk factor), options have:

- **Directional risk** (underlying price moves)
- **Volatility risk** (changes in expected volatility)
- **Time risk** (passage of time erodes value)
- **Rate risk** (interest rate changes)
- **Dividend risk** (changes in expected dividends)

Greeks exist to decompose these intertwined risks into separate, measurable components.

### 3.2 The Mathematical Basis

The Black-Scholes model expresses option price as a function of five inputs. The Greeks are the partial derivatives of this function:

```
f(S, K, T, r, σ)

If S changes by ΔS, the option price changes by approximately:
  Δf ≈ Δ × ΔS + ½ × Γ × (ΔS)² + ...

If σ changes by Δσ, the option price changes by approximately:
  Δf ≈ ν × Δσ

If T decreases by ΔT, the option price changes by approximately:
  Δf ≈ Θ × ΔT
```

### 3.3 Why Each Greek Exists

| Greek | Exists Because |
|-------|----------------|
| **Delta** | Option prices move with the underlying; the direction and magnitude of this relationship is not one-to-one |
| **Gamma** | Delta itself changes as the underlying moves; gamma quantifies this curvature |
| **Theta** | Options have an expiration date; time decay is a critical risk factor |
| **Vega** | Volatility is uncertain and changes; option prices are highly sensitive to volatility expectations |
| **Rho** | Interest rates affect the cost of carry and the present value of the strike price |
| **Second-order Greeks** | First-order Greeks change as market conditions change; higher-order Greeks quantify these changes |

---

## 4. Black-Scholes Relationship

### 4.1 Conceptual Overview

The Black-Scholes model provides closed-form solutions for European option prices and their Greeks. The Greeks are derived by taking partial derivatives of the Black-Scholes formula.

```
Black-Scholes Call Price:
  C = S × N(d₁) − K × e^(−rT) × N(d₂)

Black-Scholes Put Price:
  P = K × e^(−rT) × N(−d₂) − S × N(−d₁)

Where:
  d₁ = [ln(S/K) + (r + σ²/2) × T] / (σ × √T)
  d₂ = d₁ − σ × √T
  N(·) = Cumulative standard normal distribution
  N'(·) = Standard normal probability density function
```

### 4.2 Black-Scholes Greek Formulas

| Greek | Call Formula | Put Formula |
|-------|--------------|-------------|
| **Delta** | N(d₁) | N(d₁) − 1 |
| **Gamma** | N'(d₁) / (S × σ × √T) | Same as Call |
| **Theta** | −[S × N'(d₁) × σ] / (2√T) − r × K × e^(−rT) × N(d₂) | −[S × N'(d₁) × σ] / (2√T) + r × K × e^(−rT) × N(−d₂) |
| **Vega** | S × √T × N'(d₁) | Same as Call |
| **Rho** | K × T × e^(−rT) × N(d₂) | −K × T × e^(−rT) × N(−d₂) |

### 4.3 Key Assumptions Affecting Greeks

| Assumption | Impact on Greeks |
|------------|------------------|
| **Constant volatility** | Greeks calculated with constant IV may not reflect reality; second-order Greeks partially address this |
| **Constant interest rates** | Rho is typically small; rate changes have minimal impact on short-dated options |
| **European exercise** | NSE index options are European — Black-Scholes Greeks are appropriate |
| **American exercise** | Stock options on NSE are American — Greeks may differ due to early exercise premium |
| **No transaction costs** | In reality, hedging costs affect optimal Greek management |

### 4.4 Limitations of Black-Scholes Greeks

| Limitation | Description |
|------------|-------------|
| **Model risk** | Greeks are model-dependent; different models produce different values |
| **Assumption violations** | Real markets violate Black-Scholes assumptions (skew, volatility clustering) |
| **Liquidity effects** | Greeks do not account for bid-ask spreads or execution costs |
| **Jump risk** | Greeks assume continuous prices; gap moves invalidate delta hedging |
| **Expiry distortions** | Near expiry, Greeks can behave erratically (gamma spikes, theta accelerates) |

---

## 5. First Order Greeks

### 5.1 Delta (Δ)

#### 5.1.1 Definition

**Delta** measures the rate of change of the option price with respect to a one-unit change in the price of the underlying asset.

```
Δ = ∂f / ∂S

Where:
  f = Option price
  S = Underlying price
```

#### 5.1.2 Purpose

Delta quantifies the directional risk of an option position. It answers the question: "If the underlying moves by ₹1, how much will my option move?"

#### 5.1.3 Interpretation

| Delta Value | Call Interpretation | Put Interpretation |
|-------------|---------------------|-------------------|
| **1.00 (100)** | Deep ITM call; moves like the underlying | — |
| **0.50 to 0.99** | ITM call; not yet at parity | — |
| **0.50** | ATM call | −0.50 | ATM put |
| **0.01 to 0.49** | OTM call | −0.01 to −0.49 | OTM put |
| **0.00** | Deep OTM call; no sensitivity | 0.00 | Deep OTM put |
| **−0.50** | — | ATM put |
| **−1.00** | — | Deep ITM put; moves opposite to underlying |

#### 5.1.4 Mathematical Intuition

Delta is the first derivative of the option price with respect to the underlying price. It represents the slope of the price curve:

```
Call Option Price Curve (S vs. Price):

Price
  ↑
  |         /
  |       /
  |     /
  |   /
  | /
  +------------------------→ S (Underlying)
  
  Slope at any point = Delta
  ATM slope ≈ 0.50
  ITM slope → 1.00 (call) or −1.00 (put)
  OTM slope → 0.00
```

#### 5.1.5 Practical Meaning

Delta has three practical interpretations:

| Interpretation | Meaning | Example |
|----------------|---------|---------|
| **Price Sensitivity** | How much the option price changes per ₹1 move in the underlying | Δ = 0.50 → Option moves ₹0.50 for ₹1 move in underlying |
| **Hedge Ratio** | Number of shares of underlying needed to hedge one option | Δ = 0.50 → Need 50 shares to hedge 1 call option (per lot) |
| **Probability of Expiring ITM** | Approximate probability that the option will expire in-the-money | Δ = 0.50 → ~50% probability of expiring ITM |

#### 5.1.6 Typical Range

| Option Type | Delta Range |
|-------------|-------------|
| **Call** | 0.00 to +1.00 |
| **Put** | −1.00 to 0.00 |
| **Short Call** | 0.00 to −1.00 |
| **Short Put** | 0.00 to +1.00 |

#### 5.1.7 Behaviour

| Condition | Call Delta | Put Delta | Explanation |
|-----------|------------|-----------|-------------|
| **Deep ITM** | → +1.00 | → −1.00 | Option behaves like the underlying |
| **ITM** | 0.50 to 0.99 | −0.50 to −0.99 | Moderate directional sensitivity |
| **ATM** | ~0.50 | ~−0.50 | Maximum uncertainty about ITM/OTM status |
| **OTM** | 0.01 to 0.49 | −0.01 to −0.49 | Low directional sensitivity |
| **Deep OTM** | → 0.00 | → 0.00 | Almost no directional sensitivity |

#### 5.1.8 Relationship with IV

| IV Level | ATM Delta | OTM Delta | ITM Delta |
|----------|-----------|-----------|-----------|
| **Low IV** | ~0.50 | Lower (approaches 0) | Higher (approaches 1) |
| **High IV** | Deviates from 0.50 | Higher (more likely to become ITM) | Lower (more likely to become OTM) |

Higher IV flattens the delta curve — OTM options have higher delta and ITM options have lower delta because there is more uncertainty about the final moneyness.

#### 5.1.9 Relationship with Time

| Time to Expiry | ATM Delta | OTM Delta | ITM Delta |
|----------------|-----------|-----------|-----------|
| **Far from expiry** | ~0.50 | Higher | Lower (closer to 0.50) |
| **Near expiry** | ~0.50 | Lower (→ 0) | Higher (→ 1.00) |

As expiry approaches, OTM deltas approach 0 and ITM deltas approach ±1.00. ATM delta stays near 0.50.

#### 5.1.10 Relationship with Moneyness

| Moneyness (S/K) | Call Delta | Put Delta |
|-----------------|-----------|-----------|
| **0.90 (Deep OTM Call / Deep ITM Put)** | ~0.05 | ~−0.95 |
| **0.95 (OTM Call / ITM Put)** | ~0.20 | ~−0.80 |
| **1.00 (ATM)** | ~0.50 | ~−0.50 |
| **1.05 (ITM Call / OTM Put)** | ~0.80 | ~−0.20 |
| **1.10 (Deep ITM Call / Deep OTM Put)** | ~0.95 | ~−0.05 |

#### 5.1.11 Trading Applications

| Application | Description |
|-------------|-------------|
| **Directional Trading** | Buy calls (positive delta) for bullish view; buy puts (negative delta) for bearish view |
| **Delta Hedging** | Hedge directional risk by taking an opposing delta position in the underlying |
| **Delta Neutral Trading** | Combine options and underlying to create positions insensitive to small price moves |
| **Probability Estimation** | Use delta as an approximation of ITM probability |
| **Position Sizing** | Delta-normalised position sizing (equalise delta exposure across instruments) |

#### 5.1.12 NSE Example — Nifty 50

```
Nifty 50 = 24,500
Strike = 24,500 (ATM)
Days to Expiry = 30
IV = 15%

Call Delta: 0.52
Put Delta: −0.48

Interpretation:
  - If Nifty rises by 100 points, the ATM call gains ~52 points
  - If Nifty falls by 100 points, the ATM put gains ~48 points
  - To delta hedge 1 long call: Sell 52 Nifty futures (per lot)
```

#### 5.1.13 NSE Example — Bank Nifty

```
Bank Nifty = 52,000
Strike = 52,000 (ATM)
Days to Expiry = 7
IV = 18%

Call Delta: 0.51
Put Delta: −0.49

Interpretation:
  - Weekly expiry deltas are similar to monthly at ATM
  - Near expiry, OTM deltas are lower than they would be with more time
```

#### 5.1.14 Advantages

| Advantage | Description |
|-----------|-------------|
| **Intuitive** | Delta is the most intuitive Greek; easy to understand and apply |
| **Multi-purpose** | Serves as price sensitivity, hedge ratio, and probability estimate |
| **Additive** | Portfolio delta is the sum of individual deltas |
| **Practical for hedging** | Delta provides the exact hedge ratio for delta-neutral positions |

#### 5.1.15 Limitations

| Limitation | Description |
|------------|-------------|
| **Linear approximation** | Delta assumes a linear relationship; gamma captures the curvature |
| **Changes with price** | Delta is not constant; it changes as the underlying moves |
| **Changes with time** | Delta changes as expiry approaches |
| **Model-dependent** | Delta values depend on the pricing model used |
| **Not true probability** | Delta as probability approximation has limitations (assumes lognormal distribution) |

#### 5.1.16 Common Misconceptions

| Myth | Fact |
|------|------|
| "Delta of 0.50 means 50% chance of profit." | Delta approximates the probability of expiring ITM, not the probability of profit (which depends on entry price). |
| "Delta is constant." | Delta changes continuously as the underlying price, IV, and time change. |
| "Put delta = Call delta." | Put delta = Call delta − 1 (for the same strike). ATM call delta is +0.50; ATM put delta is −0.50. |

#### 5.1.17 Risk Management Applications

| Application | Description |
|-------------|-------------|
| **Stop-loss placement** | Convert option stop in points to underlying stop using delta |
| **Position limits** | Convert option positions to delta-equivalent underlying exposure |
| **Portfolio beta** | Calculate portfolio beta using position deltas and underlying betas |
| **Gap risk assessment** | Assess the impact of overnight gaps using delta |

---

### 5.2 Gamma (Γ)

#### 5.2.1 Definition

**Gamma** measures the rate of change of delta with respect to a one-unit change in the price of the underlying asset. It is the second derivative of the option price with respect to the underlying price.

```
Γ = ∂²f / ∂S² = ∂Δ / ∂S

Where:
  f = Option price
  S = Underlying price
  Δ = Delta
```

#### 5.2.2 Purpose

Gamma quantifies the curvature of the option price curve. It answers the question: "How much will delta change if the underlying moves by ₹1?"

#### 5.2.3 Interpretation

| Gamma | Interpretation |
|-------|----------------|
| **Positive (Long options)** | Delta increases as the underlying rises; delta decreases as the underlying falls |
| **Negative (Short options)** | Delta decreases as the underlying rises; delta increases as the underlying falls |
| **High Gamma** | Delta changes rapidly; position is sensitive to price direction |
| **Low Gamma** | Delta changes slowly; position is stable |

#### 5.2.4 Mathematical Intuition

Gamma is the curvature of the option price function:

```
Call Option Price Curve:

Price
  ↑
  |         / ← High gamma (curved)
  |       /   ← Delta changes rapidly
  |     /
  |   /
  | / ← Low gamma (flatter)
  +------------------------→ S

Gamma is highest near ATM (maximum curvature)
Gamma is lowest for deep ITM and deep OTM (nearly straight line)
```

#### 5.2.5 Practical Meaning

| Meaning | Description |
|---------|-------------|
| **Delta change** | How much delta changes per ₹1 move in the underlying |
| **Convexity** | Gamma measures convexity — positive gamma benefits from price movement in either direction |
| **Hedging frequency** | High gamma requires more frequent delta hedging |

#### 5.2.6 Typical Range

| Option Type | Gamma Range |
|-------------|-------------|
| **Long ATM option** | Highest positive gamma |
| **Long OTM option** | Moderate positive gamma |
| **Long ITM option** | Moderate positive gamma |
| **Long Deep OTM/ITM** | Low positive gamma |
| **Short options** | Negative gamma (opposite sign) |

#### 5.2.7 Behaviour

| Condition | Gamma | Explanation |
|-----------|-------|-------------|
| **ATM** | Highest | Delta changes most rapidly near the strike price |
| **ITM/OTM** | Lower | Delta changes more slowly away from the strike |
| **Deep ITM/OTM** | Very low | Delta is stable (near 1 or 0) |
| **Near expiry** | Very high (ATM) | Gamma spikes as expiry approaches |
| **Far from expiry** | Lower | Gamma is spread across a wider range of strikes |

#### 5.2.8 Relationship with IV

| IV Level | ATM Gamma | Explanation |
|----------|-----------|-------------|
| **Low IV** | High gamma | Price is more likely to stay near current level; gamma is concentrated near ATM |
| **High IV** | Low gamma | Wider distribution of possible prices; gamma is spread across more strikes |

Higher IV reduces gamma because the probability distribution of the underlying price is wider.

#### 5.2.9 Relationship with Time

| Time to Expiry | ATM Gamma | Explanation |
|----------------|-----------|-------------|
| **Far from expiry** | Low | Delta changes slowly over a wide price range |
| **Near expiry** | Very high | Delta changes rapidly; small price moves cause large delta shifts |
| **Expiry day** | Extreme | Gamma approaches infinity for ATM options (theoretically) |

#### 5.2.10 Relationship with Moneyness

```
Gamma Across Strikes (Single Expiry):

Gamma
  ↑
  |         ╱╲
  |       ╱   ╲
  |     ╱       ╲
  |   ╱           ╲
  | ╱               ╲
  +------------------------→ Strike
        ATM
    (Highest Gamma)
```

#### 5.2.11 Trading Applications

| Application | Description |
|-------------|-------------|
| **Gamma Scalping** | Profit from delta-hedging a long gamma position in a volatile market |
| **Delta Hedging Frequency** | High gamma requires more frequent rebalancing |
| **Option Selection** | Choose strikes with desired gamma profile |
| **Expiry Trading** | Near expiry, gamma effects dominate option behaviour |
| **Position Sizing** | Gamma exposure determines how much a position will "accelerate" |

#### 5.2.12 NSE Example — Nifty 50

```
Nifty 50 = 24,500
Strike = 24,500 (ATM)
Days to Expiry = 30
IV = 15%

Gamma = 0.0035

Interpretation:
  - If Nifty moves from 24,500 to 24,600, delta increases by 0.0035 × 100 = 0.35
  - New delta = 0.52 + 0.35 = 0.87 (at 24,600)
  - If Nifty moves from 24,500 to 24,400, delta decreases by 0.35
  - New delta = 0.52 − 0.35 = 0.17 (at 24,400)
```

#### 5.2.13 Advantages

| Advantage | Description |
|-----------|-------------|
| **Captures curvature** | Gamma accounts for non-linear behaviour that delta misses |
| **Scalping profits** | Positive gamma allows profitable scalping in volatile markets |
| **Risk assessment** | High gamma indicates high risk of rapid delta changes |

#### 5.2.14 Limitations

| Limitation | Description |
|------------|-------------|
| **Not constant** | Gamma changes rapidly near expiry |
| **Highest at ATM** | ATM options have the most gamma risk but also the most premium |
| **Model-dependent** | Gamma values depend on the pricing model |
| **Expiry spike** | Gamma can reach extreme values near expiry, making hedging difficult |

#### 5.2.15 Common Misconceptions

| Myth | Fact |
|------|------|
| "Gamma is always positive for options." | Gamma is positive for long options and negative for short options. |
| "Gamma is highest for ITM options." | Gamma is highest for ATM options, not ITM. |
| "Gamma and delta are independent." | Gamma is the derivative of delta — they are directly linked. |

---

### 5.3 Theta (Θ)

#### 5.3.1 Definition

**Theta** measures the rate of change of the option price with respect to the passage of time. It represents time decay — the loss of option value as expiration approaches.

```
Θ = ∂f / ∂T

Where:
  f = Option price
  T = Time to expiry
```

#### 5.3.2 Purpose

Theta quantifies the time decay risk of an option position. It answers: "How much value will my option lose each day as time passes?"

#### 5.3.3 Interpretation

| Theta | Interpretation |
|-------|----------------|
| **Negative (Long options)** | Option loses value each day — the buyer fights against time |
| **Positive (Short options)** | Option gains value each day — the seller benefits from time decay |
| **High absolute theta** | Rapid time decay (near expiry or high IV) |
| **Low absolute theta** | Slow time decay (far from expiry or low IV) |

#### 5.3.4 Typical Range

| Option Type | Theta Range |
|-------------|-------------|
| **Long ATM option** | Negative (highest absolute value) |
| **Long OTM option** | Negative (moderate) |
| **Long ITM option** | Negative (moderate) |
| **Long Deep OTM/ITM** | Negative (low — premium is small) |
| **Short options** | Positive (opposite sign of long) |

#### 5.3.5 Behaviour

| Condition | Theta | Explanation |
|-----------|-------|-------------|
| **ATM** | Highest absolute value | Maximum time value; fastest decay |
| **ITM/OTM** | Lower | Less time value; slower decay |
| **Deep ITM/OTM** | Very low | Minimal time value; decay is negligible |
| **Far from expiry** | Low | Time decay is slow; theta is small |
| **Near expiry** | Very high (abs) | Time decay accelerates dramatically |

#### 5.3.6 Theta Decay Curve

```
Option Time Value Over Time:

Time Value
  ↑
  |                                    ← Far from expiry: slow decay
  |    -------------------_
  |                        \_
  |                          \_     ← Theta increases
  |                            \_
  |                              \_ ← Near expiry: rapid decay
  |                                \___
  +----------------------------------------→ Time
                           Expiry
```

#### 5.3.7 Relationship with IV

| IV Level | ATM Theta | Explanation |
|----------|-----------|-------------|
| **Low IV** | Lower absolute value | Options have less premium; less to decay |
| **High IV** | Higher absolute value | Options have more premium; faster decay |

Higher IV increases theta because there is more premium to decay per unit of time.

#### 5.3.8 Relationship with Time

| Time to Expiry | Daily Theta | Interpretation |
|----------------|-------------|----------------|
| **60 days** | Low | Slow decay; ~1/60th of premium per day |
| **30 days** | Moderate | ~1/30th of premium per day |
| **14 days** | High | ~1/14th of premium per day |
| **7 days** | Very high | ~1/7th of premium per day |
| **3 days** | Extreme | ~1/3rd of premium per day |
| **1 day** | Maximum | ~1/2 of premium per day |

#### 5.3.9 Trading Applications

| Application | Description |
|-------------|-------------|
| **Option Selling** | Sell options to collect theta (positive theta) |
| **Time Spreads** | Exploit differences in theta between expiries |
| **Expiry Trading** | Last 7 days have the fastest theta decay |
| **Premium Capture** | Sell options with 30–45 DTE for optimal theta/risk balance |
| **Hedging Cost** | Long options have negative theta — holding costs money |

#### 5.3.10 NSE Example — Nifty 50

```
Nifty 50 = 24,500
Strike = 24,500 (ATM)
Days to Expiry = 30
IV = 15%

Theta = −12 points per day

Interpretation:
  - If no other variables change, the option loses ~12 points each day
  - Over a week: ~60 points of time decay
  - Over 30 days: ~360 points of total time decay (remaining time value)
```

#### 5.3.11 Theta vs. Time to Expiry Table

| Days to Expiry | ATM Theta (Daily) | Premium Erosion |
|----------------|-------------------|-----------------|
| **60** | −7 points | Slow |
| **30** | −12 points | Moderate |
| **14** | −22 points | Fast |
| **7** | −38 points | Very fast |
| **3** | −65 points | Extreme |
| **1** | −85 points | Maximum |

#### 5.3.12 Advantages

| Advantage | Description |
|-----------|-------------|
| **Predictable** | Theta is the most predictable Greek — time always passes |
| **Income generation** | Selling options provides consistent theta-based income |
| **Expiry focus** | Near expiry, theta dominates other Greeks |

#### 5.3.13 Limitations

| Limitation | Description |
|------------|-------------|
| **Accelerates** | Theta is not linear; it accelerates near expiry |
| **IV dependent** | Theta changes with IV; high IV increases theta |
| **Offset by gamma** | High theta (short options) comes with high gamma risk |

#### 5.3.14 Common Misconceptions

| Myth | Fact |
|------|------|
| "Theta is constant each day." | Theta accelerates as expiry approaches — it is not constant. |
| "Long options always lose theta." | Long options have negative theta, but the net P&L depends on the directional move and IV change. |
| "Theta only matters near expiry." | Theta is always present; it just accelerates near expiry. |

---

### 5.4 Vega (ν)

#### 5.4.1 Definition

**Vega** measures the rate of change of the option price with respect to a one-percentage-point change in implied volatility.

```
ν = ∂f / ∂σ

Where:
  f = Option price
  σ = Implied volatility (as a decimal; Vega is per 1% = 0.01 change)
```

#### 5.4.2 Purpose

Vega quantifies the volatility risk of an option position. It answers: "If IV increases by 1%, how much will my option price change?"

#### 5.4.3 Interpretation

| Vega | Interpretation |
|------|----------------|
| **Positive (Long options)** | Option gains value when IV rises; loses value when IV falls |
| **Negative (Short options)** | Option loses value when IV rises; gains value when IV falls |
| **High Vega** | Option is sensitive to volatility changes (ATM, long-dated) |
| **Low Vega** | Option is insensitive to volatility changes (deep ITM/OTM, short-dated) |

#### 5.4.4 Typical Range

| Option Type | Vega Range |
|-------------|------------|
| **Long ATM option** | Highest positive vega |
| **Long OTM option** | Moderate positive vega |
| **Long ITM option** | Moderate positive vega |
| **Long Deep OTM/ITM** | Low positive vega |
| **Short options** | Negative vega (opposite sign) |

#### 5.4.5 Behaviour

| Condition | Vega | Explanation |
|-----------|------|-------------|
| **ATM** | Highest | Most sensitive to IV changes |
| **ITM/OTM** | Lower | Less sensitive |
| **Deep ITM/OTM** | Very low | Minimal sensitivity |
| **Far from expiry** | High | More time for volatility to matter |
| **Near expiry** | Low | Little time for volatility to have an impact |

#### 5.4.6 Relationship with IV

| IV Level | Vega (ATM) | Explanation |
|----------|------------|-------------|
| **Low IV** | Lower vega | Option prices are lower; smaller absolute vega |
| **High IV** | Higher vega | Option prices are higher; larger absolute vega |

Vega increases with IV level because higher IV means more premium is at risk from volatility changes.

#### 5.4.7 Relationship with Time

| Time to Expiry | Vega (ATM) | Explanation |
|----------------|------------|-------------|
| **Far from expiry** | High | Long-dated options are very sensitive to IV changes |
| **Moderate (30–60 days)** | Moderate | Balanced vega exposure |
| **Near expiry (< 7 days)** | Very low | IV changes have minimal impact near expiry |

#### 5.4.8 Vega Across Time

```
Vega vs. Time to Expiry:

Vega
  ↑
  |    
  |       ────────────────
  |     ╱                   ╲
  |   ╱                       ╲
  | ╱                           ╲
  |                                ╲
  +----------------------------------------→ Time
  Far                                       Near
```

#### 5.4.9 Trading Applications

| Application | Description |
|-------------|-------------|
| **Volatility Trading** | Trade vega to profit from IV changes |
| **Earnings/Premium Capture** | Sell options before events (negative vega benefits from IV crush) |
| **Hedging** | Hedge vega exposure in options portfolios |
| **Calendar Spreads** | Exploit differences in vega across expiries |
| **IV Rank Analysis** | High IV rank + high vega → favour selling; Low IV rank + low vega → favour buying |

#### 5.4.10 NSE Example — Nifty 50

```
Nifty 50 = 24,500
Strike = 24,500 (ATM)
Days to Expiry = 30
IV = 15%

Vega = 28 points per 1% IV change

Interpretation:
  - If IV rises from 15% to 16%, the ATM option gains ~28 points
  - If IV falls from 15% to 14%, the ATM option loses ~28 points
  - Over a 5% IV change: 5 × 28 = 140 points change in option price
```

#### 5.4.11 Vega Comparison by Expiry

| Days to Expiry | ATM Vega (Nifty 50 @ 24,500, IV = 15%) |
|----------------|-----------------------------------------|
| **60** | ~40 points per 1% IV change |
| **30** | ~28 points per 1% IV change |
| **14** | ~19 points per 1% IV change |
| **7** | ~13 points per 1% IV change |
| **3** | ~9 points per 1% IV change |
| **1** | ~5 points per 1% IV change |

#### 5.4.12 Advantages

| Advantage | Description |
|-----------|-------------|
| **Volatility exposure** | Vega is the only direct measure of volatility risk |
| **Strategy selection** | Vega helps decide whether to buy or sell options based on IV level |
| **Event trading** | Vega captures event premium; critical for earnings/event trading |

#### 5.4.13 Limitations

| Limitation | Description |
|------------|-------------|
| **Per 1% change** | Vega assumes a 1% change in IV; actual IV changes can be much larger |
| **Not constant** | Vega changes as IV, time, and underlying price change |
| **Not tradeable directly** | Vega cannot be traded directly; must trade options to express a vega view |
| **Model-dependent** | Vega depends on the pricing model used |

#### 5.4.14 Common Misconceptions

| Myth | Fact |
|------|------|
| "Vega is the same for all options." | Vega varies significantly by strike, expiry, and IV level. |
| "Vega is constant." | Vega changes as market conditions change. |
| "Vega only matters for long options." | Short options have negative vega; vega risk applies to all option positions. |

---

### 5.5 Rho (ρ)

#### 5.5.1 Definition

**Rho** measures the rate of change of the option price with respect to a one-percentage-point change in the risk-free interest rate.

```
ρ = ∂f / ∂r

Where:
  f = Option price
  r = Risk-free interest rate
```

#### 5.5.2 Purpose

Rho quantifies the interest rate risk of an option position. It answers: "If interest rates increase by 1%, how much will my option price change?"

#### 5.5.3 Interpretation

| Rho | Interpretation |
|-----|----------------|
| **Positive (Long call)** | Call gains value when rates rise (cost of carry increases) |
| **Negative (Long put)** | Put loses value when rates rise (present value of strike decreases) |
| **Low absolute value** | Insensitive to rate changes (short-dated options) |
| **Higher absolute value** | More sensitive (long-dated options) |

#### 5.5.4 Typical Range

| Option Type | Rho Range |
|-------------|-----------|
| **Long Call** | Small positive (increases with time to expiry) |
| **Long Put** | Small negative (increases in absolute value with time to expiry) |
| **Short Call** | Small negative |
| **Short Put** | Small positive |

#### 5.5.5 Behaviour

| Condition | Rho | Explanation |
|-----------|-----|-------------|
| **Short-dated (< 30 days)** | Near zero | Rates have minimal impact |
| **Long-dated (> 1 year)** | Small but non-trivial | Rates matter more for long-term options |
| **ATM** | Moderate | Balanced sensitivity |
| **ITM** | Higher | More premium at risk |
| **OTM** | Lower | Less premium at risk |

#### 5.5.6 Trading Applications

| Application | Description |
|-------------|-------------|
| **Long-dated options** | Rho matters for LEAPS and long-term options |
| **Fixed income correlation** | Important when trading options on rate-sensitive instruments |
| **Carry trades** | Rho affects the cost of carry for option positions |

#### 5.5.7 NSE Example — Nifty 50

```
Nifty 50 = 24,500
Strike = 24,500 (ATM)
Days to Expiry = 30
Interest Rate = 6.5%

Rho (Call) = +4.5 points per 1% rate change
Rho (Put)  = −4.2 points per 1% rate change

Interpretation:
  - If RBI raises rates by 0.25%, the call gains ~1.1 points
  - Rho is negligible for short-term trading decisions
```

#### 5.5.8 Advantages

| Advantage | Description |
|-----------|-------------|
| **Rate risk quantification** | Rho explicitly measures interest rate risk |
| **Long-dated relevance** | Important for options with > 1 year to expiry |

#### 5.5.9 Limitations

| Limitation | Description |
|------------|-------------|
| **Small magnitude** | Rho is typically the least significant Greek for short-dated options |
| **Rate changes are infrequent** | RBI changes rates quarterly or less |
| **Model-dependent** | Rho depends on the risk-free rate assumption |

#### 5.5.10 Common Misconceptions

| Myth | Fact |
|------|------|
| "Rho is always positive." | Rho is positive for calls and negative for puts. |
| "Rho matters for all options." | Rho is negligible for short-dated options (< 90 days). |
| "Rho is the most important Greek." | Rho is the least important Greek for standard equity index options. |

---

## 6. Second Order Greeks

### 6.1 Overview

Second order Greeks measure the sensitivity of first order Greeks to changes in market parameters. They capture the curvature and cross-dependencies that first order Greeks miss.

| Second Order Greek | Measures | First Order Sensitivity |
|--------------------|----------|------------------------|
| **Charm** | Change in delta with respect to time | ∂Δ / ∂T |
| **Vanna** | Change in delta with respect to volatility | ∂Δ / ∂σ |
| **Vomma (Volga)** | Change in vega with respect to volatility | ∂ν / ∂σ |
| **Speed** | Change in gamma with respect to underlying price | ∂Γ / ∂S |
| **Color** | Change in gamma with respect to time | ∂Γ / ∂T |
| **Zomma** | Change in gamma with respect to volatility | ∂Γ / ∂σ |
| **Ultima** | Change in vomma with respect to volatility | ∂Vomma / ∂σ |

### 6.2 Charm (∂Δ / ∂T)

#### 6.2.1 Definition

Charm measures the rate of change of delta with respect to the passage of time. It is also called "delta decay."

```
Charm = ∂Δ / ∂T
```

#### 6.2.2 Purpose

Charm answers: "How does my delta change as time passes, assuming the underlying price stays constant?"

#### 6.2.3 Interpretation

| Charm | Interpretation |
|-------|----------------|
| **Positive (OTM call / ITM put)** | Delta increases as time passes |
| **Negative (ITM call / OTM put)** | Delta decreases as time passes |
| **Near zero (ATM)** | Delta is relatively stable with time |

#### 6.2.4 When Professionals Use It

- **Delta hedging** — to anticipate how hedge ratios will change with time
- **Calendar spreads** — to understand how the delta of each leg evolves
- **Position management** — to adjust hedge ratios proactively rather than reactively

#### 6.2.5 Importance

Charm becomes significant near expiry when delta changes rapidly with the passage of time. It is critical for delta-neutral strategies that need to maintain precise hedges.

### 6.3 Vanna (∂Δ / ∂σ)

#### 6.3.1 Definition

Vanna measures the rate of change of delta with respect to a change in implied volatility. It is also the cross-derivative of option price with respect to underlying price and volatility.

```
Vanna = ∂Δ / ∂σ = ∂²f / ∂S∂σ
```

#### 6.3.2 Purpose

Vanna answers: "How does my delta change if IV changes?"

#### 6.3.3 Interpretation

| Vanna | Interpretation |
|-------|----------------|
| **Positive (OTM call / OTM put)** | Delta increases as IV rises |
| **Negative (ITM call / ITM put)** | Delta decreases as IV rises |
| **Near zero (ATM)** | Delta is relatively stable with IV changes |

#### 6.3.4 When Professionals Use It

- **Volatility hedging** — to understand how delta changes when IV changes
- **Skew trading** — to manage the cross-effects of price and volatility moves
- **Market making** — to maintain delta-neutrality as IV evolves

#### 6.3.5 Importance

Vanna is critical during periods of significant IV changes (e.g., earnings, events). When IV spikes, deltas of OTM options increase, requiring hedge adjustments.

### 6.4 Vomma (Volga) (∂ν / ∂σ)

#### 6.4.1 Definition

Vomma (also called Volga — Volatility Gamma) measures the rate of change of vega with respect to a change in implied volatility. It is the second derivative of option price with respect to volatility.

```
Vomma = ∂ν / ∂σ = ∂²f / ∂σ²
```

#### 6.4.2 Purpose

Vomma answers: "How does my vega exposure change as IV changes?"

#### 6.4.3 Interpretation

| Vomma | Interpretation |
|-------|----------------|
| **Positive (Long ATM options)** | Vega increases as IV rises; vega decreases as IV falls |
| **Negative (Short options)** | Opposite of long |

#### 6.4.4 When Professionals Use It

- **Volatility trading** — to understand how vega exposure changes with IV level
- **IV crush assessment** — vega will collapse as IV falls (post-event)
- **Volatility surface positioning** — to manage vega exposure across the surface

#### 6.4.5 Importance

Vomma is important for options that are sensitive to large IV changes. A high-vomma option will experience accelerating vega gains as IV rises.

### 6.5 Speed (∂Γ / ∂S)

#### 6.5.1 Definition

Speed measures the rate of change of gamma with respect to a change in the underlying price. It is the third derivative of option price with respect to underlying price.

```
Speed = ∂Γ / ∂S = ∂³f / ∂S³
```

#### 6.5.2 Purpose

Speed answers: "How does my gamma change as the underlying moves?"

#### 6.5.3 Interpretation

| Speed | Interpretation |
|-------|----------------|
| **Positive (OTM call / OTM put)** | Gamma increases as the underlying approaches the strike |
| **Negative (ITM call / ITM put)** | Gamma decreases as the underlying moves away from the strike |
| **Zero (ATM)** | Gamma is at its peak (local maximum) |

#### 6.5.4 When Professionals Use It

- **Gamma hedging** — to anticipate how gamma will change with price movement
- **Near-expiry trading** — gamma is very high and Speed becomes significant
- **Portfolio gamma management** — to predict gamma changes for large positions

#### 6.5.5 Importance

Speed is most important near expiry when gamma is high and changes rapidly with price movement.

### 6.6 Color (∂Γ / ∂T)

#### 6.6.1 Definition

Color measures the rate of change of gamma with respect to the passage of time. It is also called "gamma decay" or "DgammaDtime."

```
Color = ∂Γ / ∂T
```

#### 6.6.2 Purpose

Color answers: "How does my gamma change as time passes?"

#### 6.6.3 Interpretation

| Color | Interpretation |
|-------|----------------|
| **Positive (ATM)** | Gamma increases as time passes (near expiry) |
| **Negative (Far from expiry)** | Gamma decreases as time passes (far from expiry) |

#### 6.6.4 When Professionals Use It

- **Expiry week trading** — gamma increases rapidly as expiry approaches
- **Hedging frequency planning** — high gamma near expiry requires more frequent hedging
- **Risk management** — to anticipate gamma spikes

#### 6.6.5 Importance

Color becomes critically important in the last week before expiry, when gamma can spike dramatically for ATM options.

### 6.7 Zomma (∂Γ / ∂σ)

#### 6.7.1 Definition

Zomma measures the rate of change of gamma with respect to a change in implied volatility.

```
Zomma = ∂Γ / ∂σ
```

#### 6.7.2 Purpose

Zomma answers: "How does my gamma change if IV changes?"

#### 6.7.3 Interpretation

| Zomma | Interpretation |
|-------|----------------|
| **Positive (ATM)** | Gamma increases as IV rises; gamma decreases as IV falls |
| **Negative** | Opposite |

#### 6.7.4 When Professionals Use It

- **Volatility regime changes** — to understand how gamma changes in high vs. low IV environments
- **Volatility surface positioning** — to manage gamma exposure across different IV levels
- **Option selection** — to choose strikes with the desired gamma/IV profile

#### 6.7.5 Importance

Zomma is important when the volatility regime is expected to change (e.g., transitioning from low to high IV).

### 6.8 Ultima (∂Vomma / ∂σ)

#### 6.8.1 Definition

Ultima measures the rate of change of vomma with respect to a change in implied volatility. It is the third derivative of option price with respect to volatility.

```
Ultima = ∂Vomma / ∂σ = ∂³f / ∂σ³
```

#### 6.8.2 Purpose

Ultima answers: "How does the curvature of my vega exposure change as IV changes?"

#### 6.8.3 Interpretation

| Ultima | Interpretation |
|--------|----------------|
| **Positive** | Vomma increases as IV rises |
| **Negative** | Vomma decreases as IV rises |

#### 6.8.4 When Professionals Use It

- **Advanced volatility trading** — to understand third-order volatility effects
- **Exotic options** — important for pricing and hedging exotic options
- **Institutional risk management** — used by quantitative desks for precise risk measurement

#### 6.8.5 Importance

Ultima is a very high-order Greek that is primarily used by institutional traders and quantitative analysts. It is generally not relevant for retail trading.

---

## 7. Greeks Behaviour

### 7.1 Greeks by Moneyness

| Greek | Deep ITM | ITM | ATM | OTM | Deep OTM |
|-------|----------|-----|-----|-----|----------|
| **Call Delta** | +0.95 to +1.00 | +0.60 to +0.95 | ~+0.50 | +0.05 to +0.40 | ~0.00 |
| **Put Delta** | −0.95 to −1.00 | −0.60 to −0.95 | ~−0.50 | −0.05 to −0.40 | ~0.00 |
| **Gamma** | Very Low | Low | Highest | Low | Very Low |
| **Theta** | Low (neg) | Moderate (neg) | Highest (neg) | Moderate (neg) | Low (neg) |
| **Vega** | Low | Moderate | Highest | Moderate | Low |
| **Rho** | Highest | Moderate | Moderate | Low | Very Low |

### 7.2 Greeks by Time to Expiry

| Greek | 60 DTE | 30 DTE | 14 DTE | 7 DTE | 3 DTE | 1 DTE |
|-------|--------|--------|--------|-------|-------|-------|
| **ATM Delta** | ~0.50 | ~0.50 | ~0.50 | ~0.50 | ~0.50 | ~0.50 |
| **ATM Gamma** | Low | Moderate | High | Very High | Extreme | Maximum |
| **ATM Theta** | −5 to −7 | −10 to −15 | −20 to −30 | −35 to −50 | −60 to −80 | −80 to −100 |
| **ATM Vega** | ~40 | ~28 | ~19 | ~13 | ~9 | ~5 |
| **ATM Rho** | ~6 | ~4 | ~2 | ~1 | ~0.5 | ~0.1 |

### 7.3 Greeks by IV Level

| Greek | Low IV (12%) | Normal IV (18%) | High IV (25%) | Extreme IV (40%) |
|-------|--------------|-----------------|---------------|------------------|
| **ATM Delta** | ~0.50 | ~0.50 | Deviates from 0.50 | Deviates further |
| **ATM Gamma** | Highest | Moderate | Low | Very Low |
| **ATM Theta** | −8 | −15 | −25 | −45 |
| **ATM Vega** | ~22 | ~28 | ~35 | ~50 |

### 7.4 Greeks in Trending Markets

| Greek | Strong Uptrend | Strong Downtrend | Range-Bound |
|-------|----------------|------------------|-------------|
| **Delta** | Calls have high delta; puts have low delta | Calls have low delta; puts have high delta | Balanced |
| **Gamma** | Lower (price far from original strikes) | Lower (price far from original strikes) | Higher (near original strikes) |
| **Theta** | Time decay favours put sellers | Time decay favours call sellers | Time decay favours both sides |
| **Vega** | Lower (complacency) | Higher (fear) | Moderate |

### 7.5 Greeks by VIX Level

| Greek | Low VIX (< 14) | Normal VIX (14–22) | High VIX (22–30) | Extreme VIX (> 30) |
|-------|----------------|--------------------|------------------|--------------------|
| **ATM Delta** | ~0.50 | ~0.50 | Slightly deviates | Deviates more |
| **ATM Gamma** | Highest | High | Low | Very Low |
| **ATM Theta** | Low | Moderate | High | Very High |
| **ATM Vega** | Lower | Moderate | High | Very High |

---

## 8. Greeks Matrix

### 8.1 Complete Greeks Comparison Table

| Greek | Measures | Direction | Units | Positive For | Negative For | Buyer Impact | Seller Impact | Risk | Importance | Used For |
|-------|----------|-----------|-------|--------------|--------------|--------------|---------------|------|------------|----------|
| **Delta (Δ)** | Price sensitivity to underlying | Long = +ve; Short = −ve | Points per ₹1 move | Long calls, Short puts | Long puts, Short calls | +Δ = bullish | −Δ = bearish | Directional | Highest | Directional exposure, hedge ratio, probability |
| **Gamma (Γ)** | Delta sensitivity to underlying | Long = +ve; Short = −ve | Delta change per ₹1 move | Long options | Short options | Benefits from moves | Hurt by moves | Curvature | High | Delta hedging, scalping, convexity |
| **Theta (Θ)** | Time decay | Long = −ve; Short = +ve | Points per day | Short options | Long options | Costs money daily | Earns money daily | Time erosion | High | Income generation, expiry timing |
| **Vega (ν)** | Price sensitivity to IV | Long = +ve; Short = −ve | Points per 1% IV change | Long options | Short options | Benefits from IV rise | Hurt by IV rise | Volatility | High | Volatility trading, event trading |
| **Rho (ρ)** | Price sensitivity to rates | Calls = +ve; Puts = −ve | Points per 1% rate change | Long calls | Long puts | Small impact | Small impact | Interest rate | Low (short-dated) | Long-dated options, fixed income |
| **Charm** | Delta sensitivity to time | Varies | Delta change per day | OTM calls, ITM puts | ITM calls, OTM puts | Hedge timing | Hedge timing | Time-delta | Moderate (near expiry) | Delta hedging frequency |
| **Vanna** | Delta sensitivity to IV | Varies | Delta change per 1% IV | OTM options | ITM options | Cross-risk | Cross-risk | IV-Delta | Moderate | Volatility surface trading |
| **Vomma (Volga)** | Vega sensitivity to IV | Long = +ve; Short = −ve | Vega change per 1% IV | Long ATM options | Short ATM options | Vega curvature | Vega curvature | Volatility of vol | Low | Advanced vol trading |
| **Speed** | Gamma sensitivity to price | Varies | Gamma change per ₹1 | OTM options | ITM options | Gamma change | Gamma change | Gamma curvature | Low (near expiry) | Gamma hedging |
| **Color** | Gamma sensitivity to time | Varies | Gamma change per day | ATM near expiry | Far from expiry | Gamma change | Gamma change | Gamma timing | Low (near expiry) | Expiry risk management |
| **Zomma** | Gamma sensitivity to IV | Varies | Gamma change per 1% IV | ATM options | — | Gamma-IV risk | Gamma-IV risk | Gamma volatility | Low | Volatility surface positioning |
| **Ultima** | Vomma sensitivity to IV | Varies | Vomma change per 1% IV | Varies | Varies | Third-order vol | Third-order vol | Vol of vol of vol | Very Low | Institutional quantitative |

### 8.2 Greek Signs Summary

| Position | Delta | Gamma | Theta | Vega | Rho |
|----------|-------|-------|-------|------|-----|
| **Long Call** | + | + | − | + | + |
| **Long Put** | − | + | − | + | − |
| **Short Call** | − | − | + | − | − |
| **Short Put** | + | − | + | − | + |

### 8.3 Greek Importance by Trading Style

| Trading Style | Most Important | Second | Third |
|---------------|----------------|--------|-------|
| **Directional** | Delta | Gamma | Vega |
| **Options Selling** | Theta | Vega | Gamma |
| **Options Buying** | Vega | Delta | Gamma |
| **Volatility Trading** | Vega | Vomma | Vanna |
| **Market Making** | Delta | Gamma | Vega |
| **Hedging** | Delta | Gamma | Vega |
| **Expiry Trading** | Gamma | Theta | Delta |
| **Income (Wheel)** | Theta | Delta | Vega |

---

## 9. Greeks Interaction

### 9.1 Delta vs. Gamma

| Relationship | Description |
|--------------|-------------|
| **Gamma is the derivative of Delta** | Gamma = ∂Δ / ∂S — gamma tells you how delta will change as price moves |
| **Positive gamma → delta improves** | Long options: as price rises, delta becomes more positive (calls) or less negative (puts) — position becomes more favourable |
| **Negative gamma → delta worsens** | Short options: as price rises, delta becomes less positive (short puts) or more negative (short calls) — position becomes less favourable |
| **Delta hedging and gamma** | High gamma requires frequent delta hedging; low gamma allows less frequent adjustment |

```
Delta-Gamma Relationship:

Price Moves Up:
  Long Call:  Δ increases (Gamma +ve) → Position gains more than initial delta suggests
  Short Call: Δ decreases (Gamma −ve) → Position loses more than initial delta suggests

Price Moves Down:
  Long Put:   Δ becomes more negative (Gamma +ve) → Position gains more than initial delta suggests
  Short Put:  Δ decreases (Gamma −ve) → Position loses more than initial delta suggests
```

### 9.2 Theta vs. Vega

| Relationship | Description |
|--------------|-------------|
| **Theta and Vega are linked** | Options with high theta (fast time decay) also have high vega (sensitive to IV) |
| **Theta-Vega trade-off** | To collect high theta (sell options), you must accept vega risk (IV expansion can cause losses) |
| **Time and volatility** | As time passes, theta decays the option; if IV rises, vega increases the option — these can offset |

```
Theta-Vega Relationship:

Short Options:
  + Theta (earn time decay)
  − Vega (lose if IV rises)
  Net: You are paid for taking volatility risk

Long Options:
  − Theta (pay time decay)
  + Vega (gain if IV rises)
  Net: You pay for volatility exposure
```

### 9.3 Gamma vs. Theta

| Relationship | Description |
|--------------|-------------|
| **Inverse relationship** | High gamma options have high theta (fast decay) |
| **Gamma-Theta trade-off** | Long gamma (positive convexity) costs theta (time decay); short gamma earns theta |
| **Break-even** | In a delta-hedged position, theta gain/loss is offset by gamma scalping gains/losses |

```
Gamma-Theta Relationship:

Long Gamma (Long Options):
  + Γ: Benefits from price movement
  − Θ: Costs time decay
  Profitable if: Actual volatility > Implied volatility

Short Gamma (Short Options):
  − Γ: Hurt by price movement
  + Θ: Earns time decay
  Profitable if: Actual volatility < Implied volatility
```

### 9.4 IV vs. Vega

| Relationship | Description |
|--------------|-------------|
| **Vega measures IV sensitivity** | Vega = ∂Price / ∂IV — how much the option price changes per 1% IV change |
| **Vega changes with IV level** | Higher IV → higher vega (more premium at risk) |
| **Vomma (Volga)** | Measures how vega changes as IV changes — vega is not constant |

### 9.5 Gamma vs. IV

| Relationship | Description |
|--------------|-------------|
| **Inverse relationship** | Higher IV → Lower gamma; Lower IV → Higher gamma |
| **Intuition** | When IV is high, the underlying is expected to move more, so delta changes more slowly (gamma is lower) |
| **Zomma** | Measures how gamma changes as IV changes |

```
Gamma vs. IV:

IV = 15%:  ATM Gamma ≈ 0.0035 (high gamma)
IV = 25%:  ATM Gamma ≈ 0.0021 (moderate gamma)
IV = 40%:  ATM Gamma ≈ 0.0013 (low gamma)
```

### 9.6 Delta Hedging

Delta hedging is the process of reducing or eliminating the directional risk of an option position by taking an offsetting position in the underlying asset.

```
Delta Hedging a Long Call:

Step 1: Buy 1 ATM Nifty Call (Δ = +0.50)
Step 2: Sell 50 Nifty Futures (Δ = −0.50 per lot, assuming 1 lot = 1 unit)
Step 3: Net Delta = 0 (delta neutral)

As the Underlying Moves:
  - Nifty rises: Call delta increases → Need to sell more futures
  - Nifty falls: Call delta decreases → Need to buy back futures
```

| Delta Hedging Aspect | Description |
|----------------------|-------------|
| **Purpose** | Remove directional risk; isolate other Greeks (gamma, theta, vega) |
| **Frequency** | Determined by gamma — high gamma requires frequent rebalancing |
| **Cost** | Transaction costs can make frequent hedging expensive |
| **Gamma Scalping** | Profit from delta hedging a long gamma position in a volatile market |

### 9.7 Gamma Scalping

Gamma scalping is the practice of profiting from delta-hedging a long gamma position. As the underlying moves, the trader adjusts the delta hedge, locking in small profits from each adjustment.

```
Gamma Scalping Process:

Initial: Long ATM Call (Γ = +0.0035, Δ = +0.50)
         Short 50 Futures (Δ = −0.50)
         Net Δ = 0

Nifty rises 100 points:
  Call Δ = +0.85 (gamma increased delta)
  Futures Δ = −0.50
  Net Δ = +0.35

  Action: Sell 35 more futures to neutralise delta
  Profit from hedge: Sold 35 futures at higher price

Nifty falls back 100 points:
  Call Δ = +0.50
  Futures Δ = −0.85 (now short 85)
  Net Δ = −0.35

  Action: Buy back 35 futures to neutralise delta
  Profit from hedge: Bought 35 futures at lower price

Net Result: Profit from two hedge adjustments
```

### 9.8 Volatility Trading

Volatility trading involves taking positions based on the anticipated direction of IV rather than the direction of the underlying.

| Strategy | Greek Profile | View |
|----------|---------------|------|
| **Long Straddle** | +Vega, +Gamma, −Theta | Expect IV to rise or large move |
| **Short Straddle** | −Vega, −Gamma, +Theta | Expect IV to fall or small move |
| **Long Calendar** | +Vega (far), −Vega (near) | Expect term structure to change |
| **Ratio Spread** | Varies | Skew or volatility view |

### 9.9 Portfolio Greeks

Portfolio Greeks are the sum of individual position Greeks, providing a complete risk picture.

```
Portfolio Delta = Σ (Position Delta × Position Size)
Portfolio Gamma = Σ (Position Gamma × Position Size)
Portfolio Theta = Σ (Position Theta × Position Size)
Portfolio Vega  = Σ (Position Vega × Position Size)
Portfolio Rho   = Σ (Position Rho × Position Size)

Example Portfolio:
  Position 1: Long 10 Nifty ATM Calls (Δ = +0.50 each)
  Position 2: Short 5 Nifty ATM Puts (Δ = +0.50 each)

  Portfolio Delta = (10 × +0.50) + (−5 × +0.50) = 5.0 − 2.5 = +2.5
  Interpretation: Portfolio is net long 2.5 delta
  To neutralise: Sell 2.5 Nifty futures (per lot)
```

---

## 10. Greeks and Option Pricing

### 10.1 Intrinsic Value and Extrinsic Value

```
Option Premium = Intrinsic Value + Extrinsic Value

Intrinsic Value:
  Call: Max(0, S − K)
  Put:  Max(0, K − S)
  Never negative; represents immediate exercise value

Extrinsic Value:
  Extrinsic = Premium − Intrinsic Value
  Consists of: Time Value + Volatility Premium
  Highest for ATM options; zero for deep ITM/OTM at expiry
```

### 10.2 Greeks and Premium Components

| Component | Related Greeks | Description |
|-----------|----------------|-------------|
| **Intrinsic Value** | Delta (near 1 or 0) | Parity value; no time or volatility component |
| **Time Value** | Theta, Gamma | Value from time remaining until expiry |
| **Volatility Premium** | Vega, Vomma | Value from uncertainty about future volatility |

### 10.3 Greeks and Premium by Moneyness

| Moneyness | Intrinsic | Time Value | Volatility Premium | Dominant Greek |
|-----------|-----------|------------|--------------------|----------------|
| **Deep ITM** | High | Low | Low | Delta (near ±1) |
| **ITM** | Moderate | Moderate | Moderate | Delta, Gamma |
| **ATM** | Zero | High | High | Vega, Theta, Gamma |
| **OTM** | Zero | Low | Moderate | Vega |
| **Deep OTM** | Zero | Very Low | Low | Vega (abs small) |

### 10.4 Theta Decay and Option Pricing

```
Theta Decay Across Option Life:

Phase 1 (60-30 DTE): Slow linear decay
  - Option loses ~1/30th to 1/60th of premium per day
  - Theta is relatively stable

Phase 2 (30-7 DTE): Accelerating decay
  - Option loses ~1/14th to 1/7th of premium per day
  - Theta increases significantly

Phase 3 (7-0 DTE): Rapid decay
  - Option loses ~1/3rd to 1/2 of premium per day
  - Theta reaches maximum
  - Gamma also spikes (instability)
```

### 10.5 IV Crush and Greeks

| Greek | Before IV Crush | After IV Crush | Impact |
|-------|-----------------|----------------|--------|
| **Vega** | High (expensive options) | Low (cheap options) | Vega collapses |
| **Theta** | High (fast decay) | Lower (slower decay) | Theta decreases |
| **Gamma** | Lower (high IV) | Higher (low IV) | Gamma increases |
| **Delta** | Flatter curve | Steeper curve | Delta normalises |

### 10.6 Volatility Expansion and Greeks

| Greek | Before Expansion | After Expansion | Impact |
|-------|------------------|-----------------|--------|
| **Vega** | Lower | Higher | Vega increases |
| **Theta** | Lower | Higher | Theta increases (faster decay) |
| **Gamma** | Higher | Lower | Gamma decreases |
| **Delta** | Steeper curve | Flatter curve | Delta curve flattens |

---

## 11. Greeks and Indian Markets

### 11.1 Nifty 50 Greeks

| Characteristic | Impact on Greeks |
|----------------|------------------|
| **High liquidity** | Reliable Greek values; tight bid-ask spreads |
| **European-style** | Black-Scholes Greeks are appropriate |
| **Weekly expiry** | Gamma and theta behave differently for weekly vs. monthly |
| **Typical IV range** | 12–25% (normal); 25–40% (elevated) |
| **Put skew** | OTM puts have higher IV and higher vega |

**Nifty 50 Greek Examples (Illustrative):**

```
Nifty 50 = 24,500, Strike = 24,500, DTE = 30, IV = 15%

Greek        Call         Put
-----        ----         ---
Delta        +0.52        −0.48
Gamma        0.0035       0.0035
Theta        −12.0        −11.5
Vega         +28.0        +28.0
Rho          +4.5         −4.2
```

### 11.2 Bank Nifty Greeks

| Characteristic | Impact on Greeks |
|----------------|------------------|
| **High liquidity** | Reliable Greek values |
| **Higher IV** | Bank Nifty typically has higher IV than Nifty 50 |
| **Steeper skew** | Put skew is more pronounced |
| **Weekly expiry** | Gamma and theta are more pronounced due to higher IV |

**Bank Nifty Greek Examples (Illustrative):**

```
Bank Nifty = 52,000, Strike = 52,000, DTE = 30, IV = 18%

Greek        Call         Put
-----        ----         ---
Delta        +0.52        −0.48
Gamma        0.0016       0.0016
Theta        −28.0        −27.0
Vega         +65.0        +65.0
Rho          +9.5         −9.0
```

### 11.3 Stock Options Greeks

| Characteristic | Impact on Greeks |
|----------------|------------------|
| **American-style** | Greeks may differ from Black-Scholes due to early exercise premium |
| **Physical settlement** | Gamma and delta behave differently near expiry (assignment risk) |
| **Lower liquidity** | Greeks may be less reliable for illiquid stocks |
| **Event-driven** | Earnings cause significant IV and Greek changes |

### 11.4 Weekly Expiry Greeks

| Aspect | Weekly Expiry | Monthly Expiry |
|--------|---------------|----------------|
| **Gamma** | Very high near expiry | Moderate |
| **Theta** | Very fast decay (last 2 days) | Slower decay |
| **Vega** | Very low (3–7 DTE) | Moderate |
| **Delta** | Binary behaviour near expiry | Smooth |
| **Trading** | Gamma/theta dominated | Balanced Greeks |

**Weekly Expiry Greek Progression:**

```
Nifty 50 ATM Option — Last Week Before Expiry:

Day       DTE    Gamma      Theta       Vega
---       ---    -----      -----       ----
Monday    4      0.0085     −38         −13
Tuesday   3      0.0110     −55         −11
Wednesday 2      0.0150     −75         −8
Thursday  1      0.0220     −95         −5
Expiry    0      Extreme    −120+       ~0
```

---

## 12. Greeks in Professional Trading

### 12.1 Institutional Trading

| Application | Greek Focus | Description |
|-------------|-------------|-------------|
| **Portfolio Hedging** | Delta, Vega, Gamma | Hedge portfolio using index options; manage delta and vega exposure |
| **Systematic Strategies** | Theta, Vega | Systematic option selling to capture volatility risk premium |
| **Structured Products** | Delta, Vega, Gamma | Price and hedge structured products (capital-guaranteed notes, etc.) |
| **Risk Management** | All Greeks | Monitor and report portfolio Greek exposure |

### 12.2 Market Makers

| Activity | Greek Focus | Description |
|----------|-------------|-------------|
| **Delta Neutral** | Delta | Maintain delta-neutral book at all times |
| **Gamma Management** | Gamma | Control gamma exposure to avoid large delta swings |
| **Vega Hedging** | Vega | Hedge vega exposure using other options or VIX (if available) |
| **Theta Capture** | Theta | Profit from bid-ask spread and time decay |

Market makers aim to be **Greek-neutral** — having no net exposure to any single risk factor. They profit from the bid-ask spread rather than from directional or volatility bets.

### 12.3 Option Writers (Sellers)

| Strategy | Greek Profile | Risk Management |
|----------|---------------|-----------------|
| **Naked Put Selling** | +Theta, +Delta, −Gamma, −Vega | Margin expansion, gap risk |
| **Covered Call** | −Theta (net), −Delta (net) | Opportunity cost, assignment risk |
| **Credit Spreads** | +Theta, −Vega, −Gamma (limited) | Defined risk; easier to manage |
| **Iron Condor** | +Theta, −Vega, −Gamma (limited) | Defined risk; range-bound view |

### 12.4 Volatility Traders

| Strategy | Greek Profile | Market View |
|----------|---------------|-------------|
| **Long Volatility** | +Vega, +Gamma, −Theta | Expect IV to rise or large moves |
| **Short Volatility** | −Vega, −Gamma, +Theta | Expect IV to fall or small moves |
| **Volatility Arbitrage** | Vega, Vomma, Vanna | Exploit mispricing in IV surface |
| **Dispersion Trading** | Correlation Greeks | Trade index IV vs. stock IV |

### 12.5 Portfolio Managers

| Application | Greek Focus | Description |
|-------------|-------------|-------------|
| **Tail Risk Hedging** | Gamma, Vega | Buy OTM puts to protect against tail events |
| **Income Enhancement** | Theta | Sell covered calls or cash-secured puts |
| **Portfolio Insurance** | Delta, Vega | Dynamic hedging using index options |
| **Volatility Overlay** | Vega | Add volatility exposure as a diversifier |

### 12.6 Risk Managers

| Application | Greek Focus | Description |
|-------------|-------------|-------------|
| **Limit Setting** | Delta, Gamma, Vega | Set position limits based on Greek exposure |
| **Stress Testing** | All Greeks | Scenario analysis and stress testing |
| **Margin Calculation** | Gamma, Vega | SPAN margin uses Greek-like risk parameters |
| **Reporting** | All Greeks | Daily Greek reports for regulatory compliance |

---

## 13. Practical Trading Applications

### 13.1 Directional Trading

| View | Strategy | Greek Profile | Key Greek |
|------|----------|---------------|-----------|
| **Bullish** | Buy Call | +Δ, +Γ, −Θ, +ν | Delta |
| **Strongly Bullish** | Buy OTM Call | +Δ (low), +Γ, −Θ, +ν | Gamma (leverage) |
| **Bearish** | Buy Put | −Δ, +Γ, −Θ, +ν | Delta |
| **Strongly Bearish** | Buy OTM Put | −Δ (low), +Γ, −Θ, +ν | Gamma (leverage) |

### 13.2 Income Trading

| Strategy | Greek Profile | Best Environment |
|----------|---------------|------------------|
| **Cash-Secured Put** | +Θ, +Δ (short put), −Γ | Bullish or neutral, high IV |
| **Covered Call** | −Θ (net), −Δ (net call) | Neutral or mildly bullish |
| **Put Credit Spread** | +Θ, −ν, −Γ | Bullish or neutral, high IV |
| **Call Credit Spread** | +Θ, −ν, −Γ | Bearish or neutral, high IV |

### 13.3 Iron Condor

```
Structure: Sell OTM Put Spread + Sell OTM Call Spread

Greek Profile:
  +Theta (time decay works for you)
  −Vega (IV contraction helps)
  −Gamma (large moves hurt)
  Delta near zero (delta neutral)

Best Conditions:
  - High IV (collect more premium)
  - Range-bound market
  - Low expected volatility
  - 30–45 DTE (optimal theta/risk balance)

Nifty Example:
  Nifty 50 = 24,500
  Sell 24,000 Put @ 50
  Buy 23,900 Put @ 25
  Sell 25,000 Call @ 45
  Buy 25,100 Call @ 20
  
  Net Credit: 50 points
  Max Profit: 50 points (stays between 24,000 and 25,000)
  Max Loss: 50 points (breaches either side)
```

### 13.4 Straddle

```
Structure: Buy ATM Call + Buy ATM Put (same strike, same expiry)

Greek Profile:
  +Vega (benefits from IV increase)
  +Gamma (benefits from large moves)
  −Theta (loses money each day)
  Delta near zero (delta neutral)

Best Conditions:
  - Low IV (options are cheap)
  - Expected large move (earnings, event)
  - Direction uncertain but magnitude expected

Nifty Example:
  Nifty 50 = 24,500
  Buy 24,500 Call @ 150
  Buy 24,500 Put @ 120
  Net Debit: 270 points

  Break-even: 24,230 or 24,770
  Max Loss: 270 points (if Nifty = 24,500 at expiry)
```

### 13.5 Strangle

```
Structure: Buy OTM Call + Buy OTM Put (different strikes, same expiry)

Greek Profile:
  +Vega (benefits from IV increase)
  +Gamma (benefits from large moves, lower than straddle)
  −Theta (loses money each day, less than straddle)
  Delta near zero (delta neutral)

Best Conditions:
  - Low IV (cheaper than straddle)
  - Expected large move
  - Lower cost than straddle but wider break-even

Nifty Example:
  Nifty 50 = 24,500
  Buy 25,000 Call @ 80
  Buy 24,000 Put @ 60
  Net Debit: 140 points

  Break-even: 23,860 or 25,140
  Max Loss: 140 points (if Nifty between 24,000 and 25,000)
```

### 13.6 Calendar Spread

```
Structure: Buy far-term option + Sell near-term option (same strike)

Greek Profile:
  +Vega (far-term) partially offset by −Vega (near-term)
  −Theta (near-term decays faster than far-term)
  Gamma is complex (near-term gamma dominates near expiry)

Best Conditions:
  - Contango (far-term IV > near-term IV)
  - Expect IV to rise for far-term
  - Near-term event expected to pass

Greek Interpretation:
  If term structure is in contango:
    - Near-term option has lower IV (sell it)
    - Far-term option has higher IV (buy it)
    - Net vega is positive (benefit if IV rises)
    - Net theta is positive (near-term decays faster)
```

### 13.7 Diagonal Spread

```
Structure: Buy far-term option + Sell near-term option (different strikes)

Greek Profile:
  - Combines calendar spread with directional view
  - Strike selection determines directional bias
  - Greek profile varies by strike and expiry selection

Best Conditions:
  - Directional view + time decay benefit
  - Collect premium from near-term option
  - Maintain long exposure through far-term option
```

### 13.8 Ratio Spread

```
Structure: Buy 1 option + Sell 2+ options (same expiry, different strikes)

Greek Profile:
  - Net theta positive (usually)
  - Net vega negative (usually)
  - Gamma can be positive or negative depending on strikes

Best Conditions:
  - Neutral directional view
  - Expect volatility to contract
  - Collect net premium

Risk:
  - Unlimited risk if sold options are naked
  - Best structured as a credit spread (buy protection)
```

### 13.9 Butterfly

```
Structure: Buy 1 lower strike + Sell 2 middle strikes + Buy 1 higher strike

Greek Profile:
  +Theta (time decay benefit)
  −Vega (IV contraction helps)
  Gamma changes sign (positive near centre, negative away)
  Delta near zero (delta neutral)

Best Conditions:
  - Very range-bound market
  - Expect price to pin at the middle strike
  - Lower cost than iron condor but narrower profit zone

Nifty Example:
  Nifty 50 = 24,500
  Buy 24,400 Call @ 120
  Sell 2 × 24,500 Call @ 70 each
  Buy 24,600 Call @ 35
  
  Net Debit: 15 points
  Max Profit: 85 points (if Nifty = 24,500 at expiry)
  Max Loss: 15 points
```

### 13.10 Gamma Scalping

Refer to the detailed explanation in [Section 9.7 — Gamma Scalping](#97-gamma-scalping).

### 13.11 Delta Neutral Trading

```
Concept: Combine options and underlying to create a position with zero delta.

Purpose:
  - Isolate gamma, theta, and vega exposure
  - Trade volatility without directional risk
  - Generate consistent returns from time decay

Implementation:
  1. Select option position (e.g., long straddle)
  2. Calculate net delta
  3. Hedge delta using underlying futures
  4. Monitor and rebalance as delta changes
  5. Profit from gamma scalping or theta decay

Nifty Example:
  Long 1 ATM Call (Δ = +0.50)
  Long 1 ATM Put  (Δ = −0.50)
  Net Δ = 0 (already delta neutral)

  As Nifty moves, delta changes → hedge with futures
  Each hedge adjustment generates profit (gamma scalping)
```

### 13.12 Volatility Trading

Refer to the detailed explanation in [Section 9.8 — Volatility Trading](#98-volatility-trading).

### 13.13 Hedging

| Hedging Need | Strategy | Greek Objective |
|--------------|----------|-----------------|
| **Portfolio protection** | Buy puts | Delta hedge + tail risk protection |
| **Short underlying** | Buy calls | Delta hedge against upside |
| **Earnings/event** | Straddle/strangle | Vega exposure for IV change |
| **Interest rate risk** | Options on IR futures | Rho exposure |

### 13.14 Portfolio Management

| Objective | Greek Application |
|-----------|-------------------|
| **Beta adjustment** | Use index options to adjust portfolio beta (delta) |
| **Tail risk hedging** | Buy OTM puts for gamma and vega protection |
| **Income generation** | Sell covered calls to collect theta |
| **Volatility diversification** | Add long vega positions to diversify |

---

## 14. Stable Concepts

> The following concepts are **stable** and rarely change. They form the core of Option Greeks understanding and can be relied upon for AI training, knowledge graph integration, and long-term reference.

| # | Concept | Description |
|---|---------|-------------|
| 1 | **Greek definition** | Partial derivatives of option price with respect to market inputs |
| 2 | **Delta** | Sensitivity of option price to underlying price (1st derivative) |
| 3 | **Gamma** | Sensitivity of delta to underlying price (2nd derivative) |
| 4 | **Theta** | Sensitivity of option price to time decay |
| 5 | **Vega** | Sensitivity of option price to implied volatility |
| 6 | **Rho** | Sensitivity of option price to interest rates |
| 7 | **First-order Greeks** | Delta, Theta, Vega, Rho (direct price sensitivity) |
| 8 | **Second-order Greeks** | Gamma, Charm, Vanna, Vomma, Speed, Color, Zomma, Ultima |
| 9 | **Model dependence** | Greeks depend on the option pricing model used |
| 10 | **Additivity** | Portfolio Greeks equal the sum of position Greeks |
| 11 | **Delta ranges** | Call delta: 0 to +1; Put delta: −1 to 0 |
| 12 | **Gamma symmetry** | Gamma is the same for calls and puts at the same strike |
| 13 | **Gamma positivity** | Long options have positive gamma; short options have negative gamma |
| 14 | **Theta negativity** | Long options have negative theta; short options have positive theta |
| 15 | **Vega positivity** | Long options have positive vega; short options have negative vega |
| 16 | **ATM gamma peak** | Gamma is highest for ATM options |
| 17 | **ATM vega peak** | Vega is highest for ATM options |
| 18 | **ATM theta peak** | Absolute theta is highest for ATM options |
| 19 | **Gamma-theta trade-off** | Long gamma costs theta; short theta costs gamma |
| 20 | **Theta-vega link** | High theta options also have high vega |
| 21 | **Gamma-IV inverse** | Higher IV reduces gamma; lower IV increases gamma |
| 22 | **Delta hedging** | Process of neutralising delta using underlying positions |
| 23 | **Gamma scalping** | Profiting from delta-hedging a long gamma position |
| 24 | **Delta neutral** | Position with net delta of zero |
| 25 | **Portfolio Greeks** | Aggregate Greek exposure of a portfolio of options |
| 26 | **Charm** | Change in delta with respect to time |
| 27 | **Vanna** | Change in delta with respect to volatility |
| 28 | **Vomma (Volga)** | Change in vega with respect to volatility |
| 29 | **Speed** | Change in gamma with respect to underlying price |
| 30 | **Color** | Change in gamma with respect to time |
| 31 | **Zomma** | Change in gamma with respect to volatility |
| 32 | **Ultima** | Change in vomma with respect to volatility |
| 33 | **European vs. American Greeks** | Exercise style affects Greeks (early exercise premium) |
| 34 | **Intrinsic vs. Extrinsic value** | Intrinsic (parity), Extrinsic (time + volatility) |

---

## 15. Dynamic Information

> **WARNING:** The following information changes periodically and **must be verified** from official sources before use. Hardcoding these values in any trading system or AI model will result in stale or incorrect data.

### 15.1 Dynamic Parameters

| Parameter | Typical Update Frequency | Verification Source |
|-----------|-------------------------|-------------------|
| **Current Delta (Nifty 50 ATM)** | Real-time | NSE Option Chain |
| **Current Gamma (Nifty 50 ATM)** | Real-time | NSE Option Chain |
| **Current Theta (Nifty 50 ATM)** | Real-time | NSE Option Chain |
| **Current Vega (Nifty 50 ATM)** | Real-time | NSE Option Chain |
| **Current Greeks (Bank Nifty)** | Real-time | NSE Option Chain |
| **Current Greeks (Stocks)** | Real-time | NSE Option Chain |
| **Greeks by Strike** | Real-time | NSE Option Chain |
| **Greeks by Expiry** | Real-time | NSE Option Chain |
| **Lot Sizes** | Periodic (circulars) | NSE Circulars |
| **Contract Specifications** | Periodic | NSE Circulars |
| **Strike Intervals** | Periodic | NSE Circulars |
| **Expiry Cycles** | Periodic | NSE Circulars |
| **Margin Rules** | Periodic | SEBI / NSE Circulars |
| **Position Limits** | Periodic | SEBI Circulars |

### 15.2 Instructions for Verification

1. **Current Greeks (Nifty 50)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select Nifty 50. Greeks are displayed for each strike.
2. **Current Greeks (Bank Nifty)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select Bank Nifty.
3. **Current Greeks (Stocks)**: Visit [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) and select the desired stock.
4. **Lot Sizes**: Check NSE circulars at [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing).
5. **Contract Specifications**: Visit [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market).
6. **Margin Rules**: Check SEBI circulars at [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars).

### 15.3 Alert: Potential Changes

| Parameter | Notes on Possible Changes |
|-----------|--------------------------|
| **Greek Values** | Change in real-time as market conditions evolve |
| **Lot Sizes** | NSE changes lot sizes periodically via circulars |
| **Strike Intervals** | May change for new series or due to market conditions |
| **Expiry Cycles** | SEBI may change expiry structure (weekly/monthly) |
| **Margin Requirements** | SPAN parameters, ELM rates change via SEBI circulars |
| **Position Limits** | Market-wide and client-level limits change periodically |
| **Contract Specifications** | Subject to change via NSE circulars |

---

## 16. Official Resources

### 16.1 NSE Resources

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) | Real-time option chain data (Greeks, IV, OI, Volume) |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) | Live equity and derivative market data |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) | Derivatives segment data and statistics |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) | Historical data downloads |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | Official circulars (contract specs, lot sizes, margining) |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) | Clearing rules and circulars |

### 16.2 Index Resources

| Resource | URL | Content |
|----------|-----|---------|
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) | Index data and analytics |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) | Index methodology documents |

### 16.3 Regulatory Resources

| Resource | URL | Content |
|----------|-----|---------|
| **SEBI** | [https://www.sebi.gov.in](https://www.sebi.gov.in) | Regulatory framework, circulars, investor protection |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) | All SEBI regulatory circulars |

### 16.4 Derivative Circulars

| Resource | URL | Content |
|----------|-----|---------|
| **NSE Derivative Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) | F&O segment circulars |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) | Clearing and settlement circulars |

---

## 17. Cross References

### 17.1 Related Knowledge Base Documents

| Document | Path | Relevance |
|----------|------|-----------|
| **NSE.md** | `knowledge_base/indian_market/NSE.md` | Exchange market structure, trading mechanism, derivative products |
| **NIFTY.md** | `knowledge_base/indian_market/NIFTY.md` | Nifty 50 index, derivative products, Greeks for Nifty |
| **BANKNIFTY.md** | `knowledge_base/indian_market/BANKNIFTY.md` | Bank Nifty index, Greeks for Bank Nifty |
| **OPTION_CHAIN.md** | `knowledge_base/indian_market/OPTION_CHAIN.md` | Option chain data structure, Greeks data availability |
| **OPEN_INTEREST.md** | `knowledge_base/indian_market/OPEN_INTEREST.md` | OI analysis, OI and Greeks relationship |
| **PUT_CALL_RATIO.md** | `knowledge_base/indian_market/PUT_CALL_RATIO.md` | PCR analysis, PCR and Greeks relationship |
| **MAX_PAIN.md** | `knowledge_base/indian_market/MAX_PAIN.md` | Max Pain analysis, gamma concentration near Max Pain |
| **IMPLIED_VOLATILITY.md** | `knowledge_base/indian_market/IMPLIED_VOLATILITY.md` | IV analysis, IV-Greeks relationship |
| **INDIA_VIX.md** | `knowledge_base/indian_market/INDIA_VIX.md` | India VIX, volatility analysis, VIX and Greeks |
| **CONCEPT_SCHEMA.md** | `Knowledge base/CONCEPT_SCHEMA.md` | Schema definitions for all knowledge objects |
| **CROSS_REFERENCE.md** | `Knowledge base/CROSS_REFERENCE.md` | Cross-reference matrix connecting all concepts |
| **KNOWLEDGE_GRAPH.md** | `Knowledge base/KNOWLEDGE_GRAPH.md` | Knowledge graph relationships |
| **RETRIEVAL_RULES.md** | `Knowledge base/RETRIEVAL_RULES.md` | AI retrieval rules and priorities |

### 17.2 Future Documents (Planned)

| Document | Path | Relevance |
|----------|------|-----------|
| **VOLATILITY_SURFACE.md** | `knowledge_base/indian_market/VOLATILITY_SURFACE.md` | Greeks across the volatility surface |
| **VOLATILITY_SMILE.md** | `knowledge_base/indian_market/VOLATILITY_SMILE.md` | Greeks and volatility smile relationship |
| **IV_RANK.md** | `knowledge_base/indian_market/IV_RANK.md` | IV Rank and Greek-based strategy selection |
| **IV_PERCENTILE.md** | `knowledge_base/indian_market/IV_PERCENTILE.md` | IV Percentile and Greek-adjusted position sizing |
| **MARGIN.md** | `knowledge_base/indian_market/MARGIN.md` | Margin framework, SPAN margin and Greeks |
| **SETTLEMENT.md** | `knowledge_base/indian_market/SETTLEMENT.md` | Settlement process, expiry dynamics |

### 17.3 Book-Based Concepts (Options Theory)

For the theoretical foundations of option Greeks, refer to:

| Book | Applies To |
|------|------------|
| **Natenberg** (Option Volatility & Pricing) | Greeks theory, delta hedging, gamma scalping, volatility trading |
| **McMillan** (Options as a Strategic Investment) | Practical Greeks applications, strategies, risk management |
| **Sinclair OTP** (Option Trading) | Greeks in position sizing, risk management, trade structuring |
| **Sinclair PO** (Positional Option Trading) | Greeks for swing/positional trading, exit rules |
| **Sinclair VT** (Volatility Trading) | Advanced Greeks (vanna, vomma), volatility surface, skew |

### 17.4 Key Connections to Existing Concepts

| Existing Concept | Greeks Context |
|-----------------|----------------|
| **Implied Volatility (VOL-001)** | Vega measures IV sensitivity; Vomma measures vega-IV relationship |
| **India VIX (MKT-013)** | VIX level affects all Greeks; VIX regime determines Greek behaviour |
| **Open Interest (MKT-010)** | OI concentration at specific strikes affects gamma and delta |
| **Put-Call Ratio (MKT-011)** | PCR combined with delta/gamma reveals positioning |
| **Max Pain (MKT-012)** | Gamma concentration near Max Pain creates pinning effect |
| **Option Chain (MKT-009)** | Greeks are displayed in the NSE option chain |
| **Volatility Skew (VOL-004)** | Skew affects vega across strikes; vanna captures skew risk |
| **Option Pricing (CPT-001)** | Greeks are derivatives of the option pricing function |
| **Delta Hedging (STR-020)** | Greeks are essential for delta hedging and gamma scalping |
| **Time Decay / Theta (GRK-004)** | Theta is the measure of time decay; gamma-theta trade-off |
| **Position Sizing (RSK-010)** | Greek-based position sizing (delta-normalised) |
| **Risk Management (RSK)** | Greeks are the foundation of options risk management |

### 17.5 Key Connections to Automation

| Automation Context | Relevance |
|--------------------|-----------|
| **Real-Time Greek Calculation** | Automated extraction of Greeks from live option chain data |
| **Greek Alert System** | Automated alerts when Greeks reach threshold levels |
| **Delta-Neutral Auto-Hedging** | Automated delta hedging using futures |
| **Greek-Based Strategy Execution** | Automated entry/exit based on Greek profiles |
| **Portfolio Greek Reporting** | Automated aggregation of portfolio Greeks |
| **Gamma Scalping Bots** | Automated gamma scalping for long gamma positions |

---

## 18. AI Retrieval Keywords

> **Purpose:** These keywords enable efficient RAG retrieval for AI agents querying the Option Greeks document.

### High Priority Keywords

```
option greeks, greeks, delta, gamma, theta, vega, rho,
delta hedging, gamma scalping, delta neutral, portfolio greeks,
option delta, option gamma, option theta, option vega, option rho,
greeks nse, greeks nifty, greeks bank nifty, greeks option chain,
black scholes greeks, first order greeks, second order greeks,
charm, vanna, vomma, volga, speed, color, zomma, ultima,
intrinsic value, extrinsic value, time value, time decay,
theta decay, iv crush, volatility premium, gamma convexity,
delta hedge ratio, gamma exposure, vega exposure, theta capture,
greeks and iv, greeks and time, greeks and moneyness,
greeks and expiry, greeks and volatility, greeks and vix,
long gamma, short gamma, long vega, short vega,
gamma scalping nifty, delta neutral nifty,
option greeks trading, greeks for options selling, greeks for options buying
```

### Medium Priority Keywords

```
greek definition, greek interpretation, greek formula,
greek calculation, greek range, greek behaviour,
delta interpretation, gamma interpretation, theta interpretation,
vega interpretation, rho interpretation,
delta range, gamma range, theta range, vega range,
delta and underlying, gamma and underlying, theta and time,
vega and volatility, rho and rates,
delta and iv, gamma and iv, theta and iv, vega and iv,
delta and time, gamma and time, theta and time, vega and time,
delta and moneyness, gamma and moneyness, theta and moneyness,
vega and moneyness,
delta and expiry, gamma and expiry, theta and expiry, vega and expiry,
greeks for call options, greeks for put options,
greeks for short options, greeks for long options,
greeks and option buyers, greeks and option sellers,
greeks risk management, greeks hedging,
greeks for iron condor, greeks for straddle, greeks for strangle,
greeks for calendar spread, greeks for butterfly,
greeks for credit spread, greeks for debit spread,
greeks for ratio spread, greeks for diagonal spread,
greeks in trending market, greeks in range bound market,
greeks high iv, greeks low iv, greeks high vix, greeks low vix,
greeks near expiry, greeks far from expiry,
greeks weekly expiry, greeks monthly expiry,
greeks nse option chain, nse greeks data
```

### Low Priority (Contextual)

```
greeks for beginners, greeks explained, greeks tutorial,
greeks and technical analysis, greeks and price action,
greeks and open interest, greeks and put call ratio,
greeks and max pain, greeks and implied volatility,
greeks and india vix, greeks and option chain,
delta probability of itm, gamma scalping strategy,
theta decay strategy, vega volatility trading,
rho interest rate hedge,
portfolio delta, portfolio gamma, portfolio theta, portfolio vega,
greeks and position sizing, greeks and stop loss,
greeks and profit taking, greeks and risk limits,
institutional greeks, market maker greeks,
greek limits, greek reporting, greek stress testing,
greeks python, greeks excel, greeks calculation api,
sebi greeks, nse greeks, nifty indices greeks
```

### Natural Language Retrieval Phrases

```
"how does delta change with implied volatility"
"what is gamma scalping and how does it work"
"how to calculate delta hedge ratio"
"what happens to gamma near expiry"
"why do short options have positive theta"
"relationship between vega and implied volatility"
"how to use greeks for options selling"
"greeks for nifty weekly expiry trading"
"delta gamma theta vega explained"
"how to read greeks from nse option chain"
"what is the difference between vanna and vomma"
"how to hedge delta using futures"
"what is a delta neutral strategy"
"how to profit from gamma scalping"
"why are atm options the most sensitive to iv"
"how does theta accelerate near expiry"
"what is the gamma theta trade off"
"how to calculate portfolio greeks"
"greeks for iron condor strategy"
"how to use vega for volatility trading"
```

### Question-Answer Retrieval Phrases

```
"how does delta change when the underlying moves"
"what is the typical range of gamma for atm options"
"how much theta does a 30 day nifty option have"
"what is vega per 1% iv change for nifty"
"how does high iv affect gamma"
"what happens to delta near expiry"
"why is gamma highest for atm options"
"how to delta hedge a long call position"
"what is the difference between charm and color"
"how do greeks behave in high vix environments"
"what greek measures time decay"
"what greek measures volatility sensitivity"
"how to be gamma neutral"
"what is the theta of a short put option"
"how does vega change with time to expiry"
"what is the rho of a 7 day nifty option"
"how to calculate expected move from vega"
"what greeks matter for weekly expiry trading"
"how to use greeks for risk management"
"what is the gamma of a deep otm option"
```

### Knowledge Graph Nodes

```
Option Greeks, Delta, Gamma, Theta, Vega, Rho,
Charm, Vanna, Vomma, Volga, Speed, Color, Zomma, Ultima,
First Order Greeks, Second Order Greeks,
Delta Hedging, Gamma Scalping, Delta Neutral,
Portfolio Greeks, Greek Profile,
Intrinsic Value, Extrinsic Value, Time Value, Volatility Premium,
Black-Scholes Model, Option Pricing Model,
Nifty 50 Greeks, Bank Nifty Greeks, Stock Greeks,
Implied Volatility, India VIX, Volatility Surface,
Option Buyer, Option Seller, Market Maker,
Iron Condor, Straddle, Strangle, Calendar Spread, Butterfly,
Risk Management, Position Sizing, Hedge Ratio
```

### Knowledge Graph Edges

| Source Node | Relationship | Target Node |
|-------------|--------------|-------------|
| Option Greeks | derived_from | Black-Scholes Model |
| Delta | measures | Underlying Price Sensitivity |
| Gamma | measures | Delta Sensitivity |
| Theta | measures | Time Decay |
| Vega | measures | Volatility Sensitivity |
| Rho | measures | Interest Rate Sensitivity |
| Delta | used_for | Hedge Ratio |
| Gamma | used_for | Gamma Scalping |
| Theta | used_for | Income Generation |
| Vega | used_for | Volatility Trading |
| Charm | is_a | Second Order Greek |
| Vanna | is_a | Second Order Greek |
| Vomma | is_a | Second Order Greek |
| Speed | is_a | Second Order Greek |
| Color | is_a | Second Order Greek |
| Zomma | is_a | Second Order Greek |
| Ultima | is_a | Second Order Greek |
| Gamma | related_to | Theta |
| Gamma | related_to | Implied Volatility |
| Vega | related_to | Implied Volatility |
| Delta | used_in | Delta Hedging |
| Gamma | used_in | Gamma Scalping |
| Greeks | displayed_in | NSE Option Chain |
| Greeks | calculated_for | Nifty 50 |
| Greeks | calculated_for | Bank Nifty |
| Greeks | calculated_for | Stock Options |
| Portfolio Greeks | aggregated_from | Position Greeks |
| Greeks | used_for | Risk Management |
| Greeks | used_for | Strategy Selection |

---

## 19. Metadata

### Document Metadata

| Field | Value |
|-------|-------|
| **Document ID** | GREEKS-REF-v1.0 |
| **Title** | Option Greeks — Reference Document |
| **Version** | 1.0 |
| **Status** | Initial Release |
| **Category** | Options Risk Analysis / Derivatives Pricing |
| **Domain** | Derivatives / Options Risk Management / Trading Strategies |
| **Difficulty** | Intermediate to Advanced |
| **Prerequisites** | Understanding of options basics, option pricing, implied volatility |
| **Primary Source** | [https://www.nseindia.com](https://www.nseindia.com) (official NSE website — Option Chain) |
| **Supporting Sources** | [https://www.niftyindices.com](https://www.niftyindices.com) (Nifty Indices), [https://www.sebi.gov.in](https://www.sebi.gov.in) (SEBI), Natenberg (Option Volatility & Pricing), McMillan (Options as a Strategic Investment), Sinclair (Option Trading, Positional Option Trading, Volatility Trading) |
| **Source Authority** | NSE Limited (primary data); SEBI (regulator); Natenberg, McMillan, Sinclair (theoretical reference) |
| **Last Reviewed** | 2026-07-18 |
| **Review Cycle** | 6 months (or earlier when significant market structure or regulatory changes occur) |
| **Maintainer** | AI Trading Knowledge Base |
| **Confidence Level** | Verified (at time of writing) |
| **RAG Category** | Options Risk Analysis / Derivatives Pricing / Trading Strategies |
| **Dependencies** | NSE.md, OPTION_CHAIN.md, OPEN_INTEREST.md, PUT_CALL_RATIO.md, MAX_PAIN.md, IMPLIED_VOLATILITY.md, INDIA_VIX.md, NIFTY.md, BANKNIFTY.md |
| **Successor Documents** | VOLATILITY_SURFACE.md, VOLATILITY_SMILE.md, IV_RANK.md, IV_PERCENTILE.md, MARGIN.md, SETTLEMENT.md |
| **Repository Path** | `knowledge_base/indian_market/OPTION_GREEKS.md` |

---

## 20. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-18 | AI Trading KB | Initial creation. All sections populated from NSE, Nifty Indices, SEBI, Natenberg, McMillan, and Sinclair official sources. |

---

## 21. Disclaimer

> **Important Legal Notice:**
> 1. This document is for **informational and educational purposes only**. It does not constitute trading advice, investment recommendations, or solicitation to trade.
> 2. All Greek values, contract specifications, and market conditions are **subject to change** at any time via SEBI or NSE circulars.
> 3. The authors and maintainers of this document **accept no liability** for any trading losses incurred from using this information.
> 4. Always verify current Greek values, option chain information, and regulatory rules from the **official NSE website**, **Nifty Indices website**, and **SEBI circulars** before trading.
> 5. Greeks are **analytical tools**, not guaranteed predictive indicators. They are model-dependent and based on assumptions that may not hold in all market conditions.
> 6. Derivative trading involves **substantial risk** and is not suitable for all investors. Past performance is not indicative of future results.
> 7. Markets evolve. Dynamic information must always be verified from official NSE publications before making trading decisions.

---

## Appendix A: Greek Symbols Quick Reference

| Greek | Symbol | Type | Measures | Unit |
|-------|--------|------|----------|------|
| **Delta** | Δ | First Order | Underlying price sensitivity | Points per ₹1 move |
| **Gamma** | Γ | Second Order | Delta sensitivity to price | Δ change per ₹1 move |
| **Theta** | Θ | First Order | Time decay | Points per day |
| **Vega** | ν | First Order | IV sensitivity | Points per 1% IV change |
| **Rho** | ρ | First Order | Rate sensitivity | Points per 1% rate change |
| **Charm** | — | Second Order | Delta sensitivity to time | Δ change per day |
| **Vanna** | — | Second Order | Delta sensitivity to IV | Δ change per 1% IV change |
| **Vomma** | — | Second Order | Vega sensitivity to IV | ν change per 1% IV change |
| **Speed** | — | Third Order | Gamma sensitivity to price | Γ change per ₹1 move |
| **Color** | — | Third Order | Gamma sensitivity to time | Γ change per day |
| **Zomma** | — | Third Order | Gamma sensitivity to IV | Γ change per 1% IV change |
| **Ultima** | — | Third Order | Vomma sensitivity to IV | Vomma change per 1% IV change |

---

## Appendix B: Greek Values Reference (Nifty 50 ATM, Illustrative)

### ATM Greek Values by Time to Expiry

| DTE | Delta | Gamma | Theta | Vega | Rho |
|-----|-------|-------|-------|------|-----|
| **60** | 0.52 | 0.0025 | −7 | 40 | 8 |
| **45** | 0.52 | 0.0029 | −9 | 35 | 6 |
| **30** | 0.52 | 0.0035 | −12 | 28 | 4 |
| **14** | 0.51 | 0.0055 | −22 | 19 | 2 |
| **7** | 0.51 | 0.0085 | −38 | 13 | 1 |
| **3** | 0.50 | 0.0140 | −65 | 9 | 0.5 |
| **1** | 0.50 | 0.0250 | −95 | 5 | 0.1 |

### ATM Greek Values by IV Level (30 DTE)

| IV | Delta | Gamma | Theta | Vega |
|----|-------|-------|-------|------|
| **12%** | 0.51 | 0.0048 | −8 | 22 |
| **15%** | 0.52 | 0.0035 | −12 | 28 |
| **20%** | 0.52 | 0.0026 | −18 | 35 |
| **25%** | 0.53 | 0.0021 | −25 | 42 |
| **30%** | 0.54 | 0.0017 | −32 | 48 |
| **40%** | 0.56 | 0.0013 | −45 | 55 |

---

## Appendix C: Official Resource Links

| Resource | URL |
|----------|-----|
| **NSE Option Chain** | [https://www.nseindia.com/option-chain](https://www.nseindia.com/option-chain) |
| **NSE Live Market** | [https://www.nseindia.com/market-data/live-equity-market](https://www.nseindia.com/market-data/live-equity-market) |
| **NSE F&O Market Data** | [https://www.nseindia.com/market-data/derivatives-market](https://www.nseindia.com/market-data/derivatives-market) |
| **NSE Historical Data** | [https://www.nseindia.com/market-data/historical-data](https://www.nseindia.com/market-data/historical-data) |
| **NSE Circulars** | [https://www.nseindia.com/regulations/market-timing](https://www.nseindia.com/regulations/market-timing) |
| **NSE Clearing** | [https://www.nseclearing.in](https://www.nseclearing.in) |
| **NSE Clearing Circulars** | [https://www.nseclearing.in/circulars](https://www.nseclearing.in/circulars) |
| **Nifty Indices Dashboard** | [https://www.niftyindices.com/dashboard](https://www.niftyindices.com/dashboard) |
| **Nifty Indices Methodology** | [https://www.niftyindices.com/methodology](https://www.niftyindices.com/methodology) |
| **SEBI Circulars** | [https://www.sebi.gov.in/circulars](https://www.sebi.gov.in/circulars) |

---

> _End of OPTION_GREEKS.md — Option Greeks Reference Document_