# MASTER GREEKS — AI Trading Copilot

> **Document Type:** Master Greeks — Single Source of Truth for Option Risk Sensitivities
> **Version:** v1.0.0
> **Status:** Institutional Release
> **Last Updated:** 2026-07-19
> **Maintainer:** AI Trading Copilot Knowledge Engineering
> **RAG Optimization:** Enabled — Full keyword and embedding indexing
> **Knowledge Graph Integration:** Full — Every Greek maps to KNOWLEDGE_GRAPH.md nodes
> **Primary Sources:** McMillan (MAC), Natenberg (NAT), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT)
> **Secondary Sources:** CBOE, OCC, CME, NSE India, Hull, CFA Institute
> **Total Greeks:** 20+ (v1.0.0)
> **Greek IDs:** GRK-001 through GRK-025+

---

## 1. INTRODUCTION

### 1.1 Purpose of Greeks

Greeks are partial derivatives that measure the sensitivity of an option's price to changes in market conditions. They are the primary tools for:

- **Risk Measurement:** Quantifying exposure to different risk factors
- **Hedging:** Determining how to offset unwanted risks
- **Position Sizing:** Calculating appropriate trade sizes
- **Strategy Selection:** Understanding how strategies perform under different scenarios
- **P&L Attribution:** Decomposing profit/loss into its sources

### 1.2 Why Greeks Exist

Option prices are non-linear functions of multiple variables: underlying price (S), strike price (K), time to expiry (T), volatility (σ), interest rates (r), and dividends (q). Greeks decompose this multi-dimensional sensitivity into individual, manageable components.

### 1.3 History

| Year | Development |
|------|-------------|
| 1900 | Louis Bachelier derives first option pricing formula (no Greeks) |
| 1973 | Black-Scholes-Merton model published — Delta and Gamma derived |
| 1973 | Chicago Board Options Exchange (CBOE) opens — practical need for Greeks |
| 1980s | Vega, Theta, Rho become standard industry terms |
| 1990s | Higher-order Greeks (Vanna, Charm, Vomma) enter institutional use |
| 2000s | Exotic Greeks for barrier, digital, and volatility derivatives |
| 2010s+ | Machine learning Greeks, model-free Greeks |

### 1.4 Applications

| Domain | Application |
|--------|-------------|
| **Trading** | Strategy selection, entry/exit timing, position adjustment |
| **Hedging** | Delta-neutral positioning, gamma scalping, vega hedging |
| **Risk Management** | Exposure limits, stress testing, VaR calculation |
| **Portfolio Management** | Net Greek exposure, diversification, rebalancing |
| **Market Making** | Inventory management, spread capture, risk transfer |
| **Quantitative Analysis** | Model validation, P&L attribution, strategy backtesting |

---

## 2. CLASSIFICATION OF GREEKS

### 2.1 By Order

| Order | Definition | Greeks |
|-------|------------|--------|
| **First Order** | First derivative of option price with respect to a variable | Delta, Vega, Theta, Rho, Epsilon, Lambda |
| **Second Order** | Second derivative with respect to one variable, or cross-derivative | Gamma, Vanna, Vomma, Charm |
| **Third Order** | Third derivative with respect to one variable | Speed, Zomma, Color, Ultima |

### 2.2 By Risk Factor

| Risk Factor | Primary Greek | Second-Order Greek |
|-------------|---------------|-------------------|
| Underlying Price | Delta (Δ) | Gamma (Γ), Speed |
| Volatility | Vega (ν) | Vomma, Ultima |
| Time | Theta (Θ) | Charm |
| Interest Rate | Rho (ρ) | — |
| Dividend Yield | Epsilon (ε), Phi (φ) | — |
| Strike Price | Dual Delta | Dual Gamma |

### 2.3 By Practical Importance

| Tier | Greeks | Usage |
|------|--------|-------|
| **Essential** | Delta, Gamma, Vega, Theta | Every option trader uses these daily |
| **Important** | Rho, Vanna, Vomma | Institutional traders, longer-dated positions |
| **Specialized** | Charm, Speed, Zomma, Color, Ultima | Quantitative analysts, exotic options |
| **Academic** | Lambda, Dual Delta, Epsilon, Phi | Research, model development |

---

## 3. COMPLETE GREEK CATALOGUE

---

### GRK-001 — Delta (Δ)

| Field | Value |
|-------|-------|
| **Definition** | First derivative of option value with respect to the underlying asset price. Measures the rate of change of option price for a one-unit change in the underlying. |
| **Purpose** | Primary measure of directional exposure. Used as a hedge ratio. |
| **Formula** | Δ_call = ∂C/∂S = e^(−qT) × N(d₁); Δ_put = ∂P/∂S = e^(−qT) × (N(d₁) − 1) |
| **Variable Explanation** | C: call price; P: put price; S: spot price; q: dividend yield; T: time to expiry; N(d₁): cumulative standard normal at d₁ |
| **Units** | Dimensionless. Calls: [0, +1]. Puts: [−1, 0]. |
| **Interpretation** | ATM calls: Δ ≈ 0.50. ATM puts: Δ ≈ −0.50. Deep ITM calls: Δ → 1. Deep OTM calls: Δ → 0. |
| **Positive Meaning** | Position profits from rising underlying price (long calls, short puts) |
| **Negative Meaning** | Position profits from falling underlying price (long puts, short calls) |
| **How It Changes** | Increases with S (gamma effect). Decreases with time for OTM options (charm). Changes with volatility (vanna). |
| **Sensitivity** | Most sensitive for ATM options. Least sensitive for deep ITM/OTM. |
| **Behaviour** | ITM: Δ → ±1. ATM: Δ ≈ ±0.50. OTM: Δ → 0. Near expiry: ITM Δ → ±1, OTM Δ → 0. |
| **Practical Example** | NIFTY 24000 Call, S=24200, Δ=0.61. If NIFTY moves to 24300, call price increases by approximately 0.61 × 100 = ₹61. |
| **Trading Application** | Delta hedging: buy Δ shares per short call to neutralize directional risk. Position sizing: delta measures equivalent stock exposure. |
| **Portfolio Application** | Net portfolio delta = Σ(position delta). Delta-neutral portfolio has net Δ ≈ 0. |
| **Risk Management Application** | Delta limits control maximum directional exposure. Delta-based stop-losses trigger when delta changes significantly. |
| **Advantages** | Intuitive, additive across positions, directly usable for hedging |
| **Limitations** | Local measure (changes with S). Not valid for large moves. Does not capture convexity. |
| **Common Mistakes** | Confusing delta with probability of expiring ITM (they are numerically similar but conceptually different). Using delta for large price changes. |
| **Related Greeks** | GRK-002 Gamma, GRK-006 Vanna, GRK-007 Charm |
| **Related Strategies** | Long Call, Long Put, Covered Call, Protective Put, Delta Hedging |
| **Related Formula IDs** | FRM-051, FRM-052, FRM-063 |
| **Related Glossary IDs** | GLS-151 |
| **Knowledge Graph Tags** | Greeks, Delta, Directional Risk, Hedge Ratio |
| **AI Retrieval Keywords** | delta, option delta, hedge ratio, directional sensitivity, N(d1), call delta, put delta, position delta, net delta, delta hedging |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |
| **Difficulty Level** | Intermediate |

---

### GRK-002 — Gamma (Γ)

| Field | Value |
|-------|-------|
| **Definition** | Second derivative of option value with respect to the underlying asset price. Measures the rate of change of delta for a one-unit change in the underlying. |
| **Purpose** | Measures convexity or non-linearity of option price. Determines how often a delta hedge needs rebalancing. |
| **Formula** | Γ = ∂²V/∂S² = e^(−qT) × N'(d₁) / (Sσ√T); where N'(d₁) = e^(−d₁²/2) / √(2π) |
| **Variable Explanation** | V: option value; S: spot; q: dividend yield; T: time to expiry; σ: volatility; N'(d₁): standard normal PDF; d₁: BSM parameter |
| **Units** | Change in delta per 1-unit change in underlying (1/Currency) |
| **Interpretation** | Highest for ATM options. Increases as expiry approaches (ATM gamma → infinity). Long options have +Γ. Short options have −Γ. |
| **Positive Meaning** | Position becomes more bullish as market rises, more bearish as market falls (long options). Profits from volatility (gamma scalping). |
| **Negative Meaning** | Position becomes more bearish as market rises, more bullish as market falls (short options). Loses from volatility. |
| **How It Changes** | Decreases as options move ITM or OTM. Increases dramatically near expiry for ATM options. Decreases with higher volatility. |
| **Sensitivity** | Maximum at ATM. Minimum at deep ITM/OTM. Increases with 1/√T. |
| **Behaviour** | ATM: highest Γ. ITM/OTM: lower Γ. Near expiry: ATM Γ → ∞, OTM Γ → 0. High vol: lower Γ. Low vol: higher Γ. |
| **Practical Example** | NIFTY 24000 ATM Call, Γ = 0.000111. If NIFTY moves from 24200 to 24300, delta increases by approximately 0.000111 × 100 = 0.0111. |
| **Trading Application** | Gamma scalping: long gamma positions profit from re-hedging as the underlying oscillates. Short gamma positions lose from re-hedging. |
| **Portfolio Application** | Net gamma determines portfolio convexity. Positive gamma benefits from trending markets. Negative gamma benefits from range-bound markets. |
| **Risk Management Application** | Gamma limits control convexity risk. High gamma positions require active management near expiry. |
| **Advantages** | Captures non-linearity that delta misses. Directly related to volatility trading P&L. |
| **Limitations** | Changes rapidly near expiry. Not additive in the same way as delta (scaling differs). |
| **Common Mistakes** | Ignoring gamma for large moves. Assuming gamma is constant. Not adjusting gamma for contract multiplier. |
| **Related Greeks** | GRK-001 Delta, GRK-009 Speed, GRK-010 Zomma, GRK-008 Color |
| **Related Strategies** | Long Straddle, Short Straddle, Gamma Scalping, Delta Hedging |
| **Related Formula IDs** | FRM-053, FRM-064, FRM-067 |
| **Related Glossary IDs** | GLS-152 |
| **Knowledge Graph Tags** | Greeks, Gamma, Convexity, Second Derivative |
| **AI Retrieval Keywords** | gamma, convexity, second derivative, gamma scalping, gamma risk, N'(d1), position gamma, net gamma, gamma hedging |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; SVT Ch. 1, 6; Hull Ch. 17 |
| **Difficulty Level** | Advanced |

---

### GRK-003 — Vega (ν)

| Field | Value |
|-------|-------|
| **Definition** | First derivative of option value with respect to implied volatility. Measures the sensitivity of option price to a 1% change in implied volatility. |
| **Purpose** | Measures volatility exposure. Used to size volatility trades and manage volatility risk. |
| **Formula** | ν = ∂V/∂σ = S√T × e^(−qT) × N'(d₁) |
| **Variable Explanation** | V: option value; σ: implied volatility; S: spot; T: time to expiry; q: dividend yield; N'(d₁): standard normal PDF |
| **Units** | Change in option price per 1 percentage point change in implied volatility (Currency per vol point) |
| **Interpretation** | Highest for ATM options. Increases with time to expiry. Long options have +ν. Short options have −ν. |
| **Positive Meaning** | Position profits from rising implied volatility (long options, long calendar spreads) |
| **Negative Meaning** | Position profits from falling implied volatility (short options, short calendar spreads) |
| **How It Changes** | Increases with T (longer-dated = higher vega). Highest at ATM. Decreases as options move ITM/OTM. Changes with volatility itself (vomma). |
| **Sensitivity** | Maximum at ATM. Increases with √T. Decreases with higher volatility (for ATM). |
| **Behaviour** | ATM: highest ν. ITM/OTM: lower ν. Long-dated: high ν. Short-dated: low ν. Near expiry: ν → 0. |
| **Practical Example** | NIFTY 24000 ATM Call, ν = ₹6,510. If IV increases from 20% to 21%, call price increases by approximately ₹65.10. |
| **Trading Application** | Vega positioning: long vega to profit from rising IV, short vega to profit from falling IV. Vega-neutral strategies isolate other risk factors. |
| **Portfolio Application** | Net vega measures portfolio volatility exposure. Vega limits control maximum volatility risk. |
| **Risk Management Application** | Vega risk is significant before events (earnings, data releases). Vega hedging protects against IV changes. |
| **Advantages** | Direct measure of volatility exposure. Essential for volatility trading. |
| **Limitations** | Vega is not a true Greek (volatility is not a traded variable). Vega changes with volatility (vomma). Vega assumes parallel shift in IV across all strikes. |
| **Common Mistakes** | Confusing vega with gamma (they are linked but different). Ignoring vega for short-dated options. Assuming vega is constant across strikes. |
| **Related Greeks** | GRK-011 Vomma, GRK-012 Ultima, GRK-006 Vanna |
| **Related Strategies** | Long Straddle, Short Straddle, Volatility Arbitrage, Calendar Spread |
| **Related Formula IDs** | FRM-054, FRM-065, FRM-068 |
| **Related Glossary IDs** | GLS-153 |
| **Knowledge Graph Tags** | Greeks, Vega, Volatility, Volatility Risk |
| **AI Retrieval Keywords** | vega, volatility sensitivity, vol exposure, vega risk, N'(d1), position vega, net vega, vega hedging, vol point |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; SVT Ch. 1; Hull Ch. 17 |
| **Difficulty Level** | Advanced |

---

### GRK-004 — Theta (Θ)

| Field | Value |
|-------|-------|
| **Definition** | First derivative of option value with respect to time. Measures the rate of time decay of an option's price as expiration approaches. |
| **Purpose** | Quantifies the cost of holding an option position over time. Theta-positive strategies profit from time decay; theta-negative strategies lose from it. |
| **Formula** | θ_call = −[Sσe^(−qT)N'(d₁)]/(2√T) − qSe^(−qT)N(d₁) + rKe^(−rT)N(d₂); θ_put = −[Sσe^(−qT)N'(d₁)]/(2√T) + qSe^(−qT)N(−d₁) − rKe^(−rT)N(−d₂) |
| **Variable Explanation** | S: spot; σ: volatility; T: time; q: dividend yield; r: risk-free rate; K: strike; N(·): cumulative normal; N'(·): normal PDF |
| **Units** | Change in option price per unit of time (typically reported per day) |
| **Interpretation** | Usually negative for long options (time decay is a cost). Positive for short options. ATM options have highest absolute theta. Decay accelerates near expiry. |
| **Positive Meaning** | Position profits from the passage of time (short options, credit spreads, theta-positive strategies) |
| **Negative Meaning** | Position loses from the passage of time (long options, debit spreads, theta-negative strategies) |
| **How It Changes** | Increases (becomes more negative) as expiry approaches. Highest absolute value at ATM. Decreases as options move ITM/OTM. |
| **Sensitivity** | Maximum absolute value at ATM. Scales with 1/√T (accelerates near expiry). |
| **Behaviour** | ATM: highest |θ|. ITM/OTM: lower |θ|. Near expiry: ATM θ → −∞ (in absolute value). Far from expiry: θ is small. |
| **Practical Example** | NIFTY 24000 ATM Call, θ = −₹12 per day. Each day the option loses approximately ₹12 in time value, all else equal. |
| **Trading Application** | Theta harvesting: selling options to collect time premium. Theta-positive strategies (credit spreads, short straddles) profit from time decay. |
| **Portfolio Application** | Net theta measures portfolio time decay. Positive theta portfolios benefit from holding positions overnight. |
| **Risk Management Application** | Theta risk is highest for short-dated options. Theta accelerates in the final weeks before expiry. |
| **Advantages** | Predictable decay pattern. Theta-positive strategies have high probability of profit. |
| **Limitations** | Theta is not constant — accelerates near expiry. Theta assumes all other variables constant. Theta and gamma are linked (gamma/theta trade-off). |
| **Common Mistakes** | Assuming theta is linear. Ignoring theta acceleration near expiry. Not converting theta to daily decay. |
| **Related Greeks** | GRK-002 Gamma, GRK-007 Charm |
| **Related Strategies** | Short Straddle, Credit Spreads, Covered Call, Calendar Spread |
| **Related Formula IDs** | FRM-055, FRM-066, FRM-067 |
| **Related Glossary IDs** | GLS-155 |
| **Knowledge Graph Tags** | Greeks, Theta, Time Decay, Time Value |
| **AI Retrieval Keywords** | theta, time decay, time value decay, theta decay, daily theta, position theta, net theta, theta-positive, theta-negative, premium decay |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |
| **Difficulty Level** | Advanced |

---

### GRK-005 — Rho (ρ)

| Field | Value |
|-------|-------|
| **Definition** | First derivative of option value with respect to the risk-free interest rate. Measures the sensitivity of option price to changes in interest rates. |
| **Purpose** | Measures interest rate exposure. Most relevant for long-dated options and interest rate derivatives. |
| **Formula** | ρ_call = ∂C/∂r = KTe^(−rT)N(d₂); ρ_put = ∂P/∂r = −KTe^(−rT)N(−d₂) |
| **Variable Explanation** | C: call price; P: put price; r: risk-free rate; K: strike; T: time to expiry; N(·): cumulative normal |
| **Units** | Change in option price per 1% change in interest rate |
| **Interpretation** | Positive for calls (higher rates → higher call prices). Negative for puts (higher rates → lower put prices). Small for short-dated options. |
| **Positive Meaning** | Call positions profit from rising interest rates |
| **Negative Meaning** | Put positions profit from falling interest rates |
| **How It Changes** | Increases with T (longer-dated = higher rho). Increases with moneyness (ITM options have higher rho). |
| **Sensitivity** | Most significant for LEAPS and long-dated options. Negligible for short-dated options (< 30 days). |
| **Behaviour** | ITM calls: highest ρ. OTM calls: lower ρ. Long-dated: significant ρ. Short-dated: ρ ≈ 0. |
| **Practical Example** | NIFTY 24000 Call, T=1 year, ρ = ₹130. If interest rates rise from 6% to 7%, call price increases by approximately ₹1.30. |
| **Trading Application** | Rho is typically ignored for short-term equity/index options. Important for fixed-income options and long-dated LEAPS. |
| **Portfolio Application** | Net rho measures portfolio interest rate exposure. Relevant for portfolios with significant long-dated options. |
| **Risk Management Application** | Rho risk is managed for interest rate-sensitive portfolios. Rho hedging uses interest rate futures or swaps. |
| **Advantages** | Simple interpretation. Important for long-dated positions. |
| **Limitations** | Least important Greek for most equity/index traders. Small magnitude for short-dated options. Interest rate changes are infrequent. |
| **Common Mistakes** | Ignoring rho for LEAPS. Confusing rho sign (positive for calls, negative for puts). |
| **Related Greeks** | GRK-013 Epsilon (dividend sensitivity) |
| **Related Strategies** | LEAPS, Covered Call (long-dated), Fixed-income options |
| **Related Formula IDs** | FRM-056 |
| **Related Glossary IDs** | GLS-156 |
| **Knowledge Graph Tags** | Greeks, Rho, Interest Rate, Carry |
| **AI Retrieval Keywords** | rho, interest rate sensitivity, rate risk, rho call, rho put, position rho |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |
| **Difficulty Level** | Advanced |

---

### GRK-006 — Vanna

| Field | Value |
|-------|-------|
| **Definition** | A second-order cross-Greek measuring the sensitivity of delta to changes in implied volatility, or equivalently, the sensitivity of vega to changes in the underlying price. |
| **Purpose** | Captures the interaction between directional and volatility exposure. Important for managing skew risk and dynamic hedging. |
| **Formula** | Vanna = ∂Δ/∂σ = ∂ν/∂S = −e^(−qT) × N'(d₁) × d₂ / σ |
| **Variable Explanation** | Δ: delta; σ: implied volatility; ν: vega; S: spot; q: dividend yield; T: time; N'(d₁): normal PDF; d₂ = d₁ − σ√T |
| **Units** | Change in delta per 1% change in volatility (or change in vega per 1-unit change in S) |
| **Interpretation** | Positive for OTM calls and ITM puts. Negative for ITM calls and OTM puts. Zero for ATM options. |
| **Positive Meaning** | Delta increases as volatility rises (OTM calls, ITM puts). Vega increases as underlying rises (same). |
| **Negative Meaning** | Delta decreases as volatility rises (ITM calls, OTM puts). Vega decreases as underlying rises. |
| **How It Changes** | Maximum absolute value away from ATM. Changes sign at ATM. Decreases with time to expiry. |
| **Sensitivity** | Highest for options 1–2 standard deviations OTM/ITM. Zero at ATM. |
| **Behaviour** | OTM calls: +Vanna. ITM calls: −Vanna. OTM puts: −Vanna. ITM puts: +Vanna. ATM: Vanna = 0. |
| **Practical Example** | NIFTY 24200 Call (OTM), Vanna = −0.28. If IV increases from 20% to 21%, delta decreases by approximately 0.0028. |
| **Trading Application** | Vanna is critical for skew trading. When volatility changes, delta changes — vanna captures this. Important for dynamic hedging of volatility positions. |
| **Portfolio Application** | Net vanna measures how portfolio delta changes with volatility. Important for portfolios with significant skew exposure. |
| **Risk Management Application** | Vanna risk is significant during volatility regime changes. Vanna hedging protects against delta shifts from IV changes. |
| **Advantages** | Captures important delta-volatility interaction. Essential for professional volatility trading. |
| **Limitations** | Second-order effect. Often ignored by retail traders. Requires BSM assumptions. |
| **Common Mistakes** | Ignoring vanna when delta-hedging volatility positions. Assuming delta is independent of volatility. |
| **Related Greeks** | GRK-001 Delta, GRK-003 Vega, GRK-007 Charm |
| **Related Strategies** | Skew Trading, Risk Reversal, Volatility Arbitrage |
| **Related Formula IDs** | FRM-057 |
| **Related Glossary IDs** | GLS-157 |
| **Knowledge Graph Tags** | Greeks, Vanna, Cross-Greek, Delta-Vol, Skew |
| **AI Retrieval Keywords** | vanna, delta-vol sensitivity, cross-greek, vanna effect, skew risk, delta change with vol |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1; Hull Ch. 17 |
| **Difficulty Level** | Expert |

---

### GRK-007 — Charm

| Field | Value |
|-------|-------|
| **Definition** | A second-order Greek measuring the sensitivity of delta to changes in time (time decay of delta). Also known as delta decay. |
| **Purpose** | Captures how directional exposure changes as time passes. Important for managing positions over time. |
| **Formula** | Charm = ∂Δ/∂T = −e^(−qT) × N'(d₁) × [2(r − q)T − d₂σ√T] / (2Tσ√T) |
| **Variable Explanation** | Δ: delta; T: time to expiry; N'(d₁): normal PDF; d₂ = d₁ − σ√T; r: risk-free rate; q: dividend yield; σ: volatility |
| **Units** | Change in delta per unit of time |
| **Interpretation** | Positive for OTM calls and ITM puts (delta increases toward 0 as time passes). Negative for ITM calls and OTM puts (delta decreases toward 0). |
| **Positive Meaning** | Delta becomes less negative (puts) or more positive (calls) as time passes |
| **Negative Meaning** | Delta becomes less positive (calls) or more negative (puts) as time passes |
| **How It Changes** | Maximum absolute value for ATM options. Decreases as options move ITM/OTM. Changes sign at ATM. |
| **Sensitivity** | Highest for ATM options. Decreases with time to expiry. |
| **Behaviour** | ATM: charm ≈ 0. ITM calls: −Charm (delta decreases). OTM calls: +Charm (delta increases toward 0). |
| **Practical Example** | NIFTY 24000 ATM Call, Charm = −0.001 per day. Each day, delta decreases by approximately 0.001 (becomes slightly less bullish). |
| **Trading Application** | Charm is important for calendar spreads and positions held over time. Delta changes as time passes even if S doesn't move. |
| **Portfolio Application** | Net charm measures how portfolio delta evolves with time. Important for longer-term positions. |
| **Risk Management Application** | Charm risk affects delta-hedged positions over time. Requires periodic delta rebalancing. |
| **Advantages** | Captures time-dependency of delta. Important for multi-day positions. |
| **Limitations** | Second-order effect. Small magnitude for short-dated options. |
| **Common Mistakes** | Assuming delta is constant over time. Ignoring charm for multi-day positions. |
| **Related Greeks** | GRK-001 Delta, GRK-004 Theta, GRK-006 Vanna |
| **Related Strategies** | Calendar Spread, Diagonal Spread, Delta Hedging |
| **Related Formula IDs** | FRM-058 |
| **Related Glossary IDs** | GLS-158 |
| **Knowledge Graph Tags** | Greeks, Charm, Delta Decay, Time |
| **AI Retrieval Keywords** | charm, delta decay, delta time sensitivity, charm Greek, delta change with time |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Difficulty Level** | Expert |

---

### GRK-008 — Color

| Field | Value |
|-------|-------|
| **Definition** | A third-order Greek measuring the sensitivity of gamma to changes in time (time decay of gamma). Also known as gamma decay. |
| **Purpose** | Captures how convexity changes as time passes. Important for managing gamma over time. |
| **Formula** | Color = ∂Γ/∂T = −e^(−qT) × N'(d₁) / (2SσT√T) × [1 + d₁(d₂ − d₁)/(σ√T)] |
| **Variable Explanation** | Γ: gamma; T: time; N'(d₁): normal PDF; S: spot; σ: volatility; d₁, d₂: BSM parameters |
| **Units** | Change in gamma per unit of time |
| **Interpretation** | Positive for ATM options (gamma increases as time passes). Negative for ITM/OTM options. |
| **Positive Meaning** | Gamma increases as expiry approaches (ATM options become more convex) |
| **Negative Meaning** | Gamma decreases as expiry approaches (ITM/OTM options become less convex) |
| **How It Changes** | Highest absolute value for ATM options. Changes sign away from ATM. Increases dramatically near expiry for ATM options. |
| **Sensitivity** | Maximum at ATM. Increases with 1/T² near expiry. |
| **Behaviour** | ATM: +Color (gamma increases). ITM/OTM: −Color (gamma decreases). Near expiry: ATM Color → +∞. |
| **Practical Example** | NIFTY 24000 ATM Call, Color = +0.000005 per day. Each day, gamma increases by approximately 0.000005. |
| **Trading Application** | Color is important for gamma scalpers who hold positions over multiple days. Gamma changes as time passes. |
| **Portfolio Application** | Net color measures how portfolio convexity evolves with time. |
| **Risk Management Application** | Color risk is significant near expiry for ATM options. Gamma can increase dramatically in the final days. |
| **Advantages** | Captures time-dependency of gamma. Important for near-expiry position management. |
| **Limitations** | Third-order effect. Very small magnitude. Only significant near expiry for ATM options. |
| **Common Mistakes** | Assuming gamma is constant over time. Ignoring color for near-expiry ATM positions. |
| **Related Greeks** | GRK-002 Gamma, GRK-009 Speed, GRK-010 Zomma |
| **Related Strategies** | Gamma Scalping, Near-Expiry Trading |
| **Related Formula IDs** | FRM-053 (Gamma) |
| **Related Glossary IDs** | GLS-152 (Gamma) |
| **Knowledge Graph Tags** | Greeks, Color, Gamma Decay, Third-Order |
| **AI Retrieval Keywords** | color, gamma decay, gamma time sensitivity, color Greek, gamma change with time, third-order Greek |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Difficulty Level** | Expert |

---

### GRK-009 — Speed

| Field | Value |
|-------|-------|
| **Definition** | A third-order Greek measuring the sensitivity of gamma to changes in the underlying price (third derivative of option value with respect to underlying price). |
| **Purpose** | Captures the rate of change of gamma. Important for understanding how convexity changes with the underlying price. |
| **Formula** | Speed = ∂Γ/∂S = −e^(−qT) × N'(d₁) / (S²σ√T) × [d₁/(σ√T) + 1] |
| **Variable Explanation** | Γ: gamma; S: spot; N'(d₁): normal PDF; σ: volatility; T: time; d₁: BSM parameter; q: dividend yield |
| **Units** | Change in gamma per 1-unit change in underlying |
| **Interpretation** | Positive for OTM calls and ITM puts. Negative for ITM calls and OTM puts. Zero for ATM options. |
| **Positive Meaning** | Gamma increases as underlying rises (OTM calls, ITM puts) |
| **Negative Meaning** | Gamma decreases as underlying rises (ITM calls, OTM puts) |
| **How It Changes** | Maximum absolute value away from ATM. Changes sign at ATM. Increases near expiry. |
| **Sensitivity** | Highest for options 1–2 standard deviations from ATM. Zero at ATM. |
| **Behaviour** | OTM calls: +Speed. ITM calls: −Speed. OTM puts: −Speed. ITM puts: +Speed. ATM: Speed = 0. |
| **Practical Example** | NIFTY 24200 Call (OTM), Speed = +0.000002. If NIFTY rises by 100 points, gamma increases by approximately 0.0002. |
| **Trading Application** | Speed is important for gamma scalpers who need to understand how their gamma changes as the underlying moves. |
| **Portfolio Application** | Net speed measures how portfolio convexity changes with the underlying. |
| **Risk Management Application** | Speed risk is significant for large positions near expiry. Gamma can change rapidly as S moves. |
| **Advantages** | Captures third-order convexity. Important for precise gamma management. |
| **Limitations** | Third-order effect. Very small magnitude. Only significant for large positions. |
| **Common Mistakes** | Assuming gamma is constant as S changes. Ignoring speed for large moves. |
| **Related Greeks** | GRK-002 Gamma, GRK-010 Zomma, GRK-008 Color |
| **Related Strategies** | Gamma Scalping, Large Position Management |
| **Related Formula IDs** | FRM-059 |
| **Related Glossary IDs** | GLS-159 |
| **Knowledge Graph Tags** | Greeks, Speed, Third-Order, Gamma Rate |
| **AI Retrieval Keywords** | speed, gamma rate, third derivative, speed Greek, gamma change with price, third-order Greek |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Difficulty Level** | Expert |

---

### GRK-010 — Zomma

| Field | Value |
|-------|-------|
| **Definition** | A third-order Greek measuring the sensitivity of gamma to changes in implied volatility. |
| **Purpose** | Captures how convexity changes with volatility. Important for managing gamma in changing volatility environments. |
| **Formula** | Zomma = ∂Γ/∂σ = e^(−qT) × N'(d₁) × [d₁d₂ − 1] / (Sσ²√T) |
| **Variable Explanation** | Γ: gamma; σ: implied volatility; N'(d₁): normal PDF; d₁, d₂: BSM parameters; S: spot; T: time; q: dividend yield |
| **Units** | Change in gamma per 1% change in implied volatility |
| **Interpretation** | Positive for ATM options (gamma increases as volatility rises). Negative for deep ITM and deep OTM options. |
| **Positive Meaning** | Gamma increases as volatility rises (ATM options become more convex) |
| **Negative Meaning** | Gamma decreases as volatility rises (deep ITM/OTM options become less convex) |
| **How It Changes** | Highest absolute value for ATM options. Changes sign for deep ITM/OTM. Decreases with time to expiry. |
| **Sensitivity** | Maximum at ATM. Decreases away from ATM. |
| **Behaviour** | ATM: +Zomma. ITM: −Zomma (deep). OTM: −Zomma (deep). |
| **Practical Example** | NIFTY 24000 ATM Call, Zomma = +0.000001. If IV increases from 20% to 21%, gamma increases by approximately 0.00001. |
| **Trading Application** | Zomma is important when volatility changes significantly. Gamma exposure changes with IV. |
| **Portfolio Application** | Net zomma measures how portfolio convexity changes with volatility. |
| **Risk Management Application** | Zomma risk is significant during volatility regime changes. Gamma can change substantially when IV spikes. |
| **Advantages** | Captures gamma-volatility interaction. Important for volatility regime management. |
| **Limitations** | Third-order effect. Small magnitude. |
| **Common Mistakes** | Assuming gamma is independent of volatility. Ignoring zomma during volatility spikes. |
| **Related Greeks** | GRK-002 Gamma, GRK-003 Vega, GRK-009 Speed |
| **Related Strategies** | Volatility Trading, Gamma Scalping, Straddle |
| **Related Formula IDs** | FRM-060 |
| **Related Glossary IDs** | GLS-160 |
| **Knowledge Graph Tags** | Greeks, Zomma, Gamma-Vol, Third-Order |
| **AI Retrieval Keywords** | zomma, gamma-vol sensitivity, gamma change with vol, zomma Greek, third-order Greek |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Difficulty Level** | Expert |

---

### GRK-011 — Vomma (Volga)

| Field | Value |
|-------|-------|
| **Definition** | A second-order Greek measuring the sensitivity of vega to changes in implied volatility (second derivative of option value with respect to volatility). Also known as Volga. |
| **Purpose** | Captures the convexity of option price with respect to volatility. Important for sizing volatility positions. |
| **Formula** | Vomma = ∂ν/∂σ = S√T × e^(−qT) × N'(d₁) × d₁d₂ / σ |
| **Variable Explanation** | ν: vega; σ: implied volatility; S: spot; T: time; q: dividend yield; N'(d₁): normal PDF; d₁, d₂: BSM parameters |
| **Units** | Change in vega per 1% change in implied volatility |
| **Interpretation** | Positive for ATM options (vega increases as volatility rises). Negative for deep ITM and deep OTM options. |
| **Positive Meaning** | Vega increases as volatility rises (ATM options become more vol-sensitive) |
| **Negative Meaning** | Vega decreases as volatility rises (deep ITM/OTM options become less vol-sensitive) |
| **How It Changes** | Highest for ATM options. Decreases away from ATM. Increases with time to expiry. |
| **Sensitivity** | Maximum at ATM. Increases with √T. |
| **Behaviour** | ATM: +Vomma. ITM: −Vomma (deep). OTM: −Vomma (deep). Long-dated: higher Vomma. |
| **Practical Example** | NIFTY 24000 ATM Call, Vomma = ₹5,210. If IV increases from 20% to 21%, vega increases by approximately ₹52.10. |
| **Trading Application** | Vomma is critical for sizing volatility positions. Vega is not constant — it changes with IV. Vomma captures this. |
| **Portfolio Application** | Net vomma measures how portfolio vega changes with volatility. Important for volatility convexity. |
| **Risk Management Application** | Vomma risk is significant during volatility spikes. Vega can increase substantially when IV rises. |
| **Advantages** | Captures volatility convexity. Essential for professional volatility trading. |
| **Limitations** | Second-order effect. Often ignored by retail traders. |
| **Common Mistakes** | Assuming vega is constant. Ignoring vomma when sizing volatility trades. |
| **Related Greeks** | GRK-003 Vega, GRK-012 Ultima |
| **Related Strategies** | Volatility Arbitrage, Short Volatility, Long Volatility |
| **Related Formula IDs** | FRM-061 |
| **Related Glossary IDs** | GLS-161 |
| **Knowledge Graph Tags** | Greeks, Vomma, Volga, Vega Convexity |
| **AI Retrieval Keywords** | vomma, volga, vega convexity, vega change with vol, vomma Greek, volatility convexity |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Difficulty Level** | Expert |

---

### GRK-012 — Ultima

| Field | Value |
|-------|-------|
| **Definition** | A third-order Greek measuring the sensitivity of vomma to changes in implied volatility (third derivative of option value with respect to volatility). |
| **Purpose** | Captures the rate of change of volatility convexity. Important for very sophisticated volatility position management. |
| **Formula** | Ultima = ∂Vomma/∂σ (third derivative of option value with respect to volatility) |
| **Variable Explanation** | Vomma: from GRK-011; σ: implied volatility |
| **Units** | Change in vomma per 1% change in implied volatility |
| **Interpretation** | Positive for short-dated ATM options. Negative for long-dated ATM options. |
| **Positive Meaning** | Vomma increases as volatility rises (short-dated ATM options) |
| **Negative Meaning** | Vomma decreases as volatility rises (long-dated ATM options) |
| **How It Changes** | Changes sign based on time to expiry. Most significant for ATM options. |
| **Sensitivity** | Most significant for ATM options. Decreases away from ATM. |
| **Behaviour** | Short-dated ATM: +Ultima. Long-dated ATM: −Ultima. |
| **Trading Application** | Ultima is a third-order effect used by quantitative analysts for precise volatility position management. |
| **Portfolio Application** | Net ultima is relevant for large institutional volatility books. |
| **Risk Management Application** | Ultima risk is managed by the most sophisticated volatility trading desks. |
| **Advantages** | Captures third-order volatility effects. Complete volatility risk picture. |
| **Limitations** | Third-order effect. Negligible for most traders. Complex to calculate and interpret. |
| **Common Mistakes** | Ignoring ultima for large volatility positions. Overcomplicating risk management with third-order Greeks. |
| **Related Greeks** | GRK-003 Vega, GRK-011 Vomma |
| **Related Strategies** | Institutional Volatility Trading |
| **Related Formula IDs** | FRM-062 |
| **Related Glossary IDs** | GLS-162 |
| **Knowledge Graph Tags** | Greeks, Ultima, Third-Order, Volatility |
| **AI Retrieval Keywords** | ultima, third-order vol Greek, vomma sensitivity, ultima Greek |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |
| **Difficulty Level** | Expert |

---

### GRK-013 — Lambda (Ω) — Option Elasticity

| Field | Value |
|-------|-------|
| **Definition** | The percentage change in option price for a 1% change in the underlying price. Also known as leverage or elasticity. |
| **Purpose** | Measures the leveraged sensitivity of an option to underlying price movements. |
| **Formula** | Ω = (∂C/C) / (∂S/S) = Δ × (S / C) |
| **Variable Explanation** | C: option price; S: spot; Δ: delta |
| **Units** | Ratio (dimensionless). Always > 1 for long calls and puts (in absolute value). |
| **Interpretation** | Ω = 5: option moves 5% for every 1% move in underlying. OTM options have highest Ω. |
| **Positive Meaning** | Option price moves in same direction as underlying (calls) |
| **Negative Meaning** | Option price moves in opposite direction to underlying (puts) |
| **How It Changes** | Increases as options become OTM (lower premium, higher leverage). Decreases as options become ITM. |
| **Sensitivity** | Highest for OTM options. Lowest for deep ITM options (Ω → 1). |
| **Behaviour** | OTM: high Ω (high leverage). ITM: low Ω (low leverage). ATM: Ω ≈ 2–5. |
| **Practical Example** | NIFTY 24000 Call, Δ=0.61, C=₹1,725, S=24,200; Ω = 0.61 × (24200/1725) = 0.61 × 14.03 = 8.56. A 1% move in NIFTY → 8.56% move in option. |
| **Trading Application** | Lambda is used for position sizing and risk assessment. High lambda = high risk, high reward. |
| **Portfolio Application** | Lambda helps compare risk across different options and underlyings. |
| **Risk Management Application** | Lambda-based position sizing ensures consistent risk across different option structures. |
| **Advantages** | Intuitive percentage-based risk measure. Comparable across different underlyings. |
| **Limitations** | Changes rapidly with S. Not additive across positions. Extreme values for OTM options can be misleading. |
| **Common Mistakes** | Confusing lambda with delta. Ignoring lambda for OTM options (very high leverage). |
| **Related Greeks** | GRK-001 Delta |
| **Related Strategies** | All option strategies (leverage assessment) |
| **Related Formula IDs** | FRM-097 |
| **Related Glossary IDs** | GLS-097 |
| **Knowledge Graph Tags** | Greeks, Lambda, Elasticity, Leverage |
| **AI Retrieval Keywords** | lambda, omega, elasticity, leverage, option leverage, percentage sensitivity, gearing |
| **Verification Source** | SOTP Ch. 5; NAT Ch. 6 |
| **Difficulty Level** | Intermediate |

---

### GRK-014 — Dual Delta

| Field | Value |
|-------|-------|
| **Definition** | The sensitivity of option price to a change in the strike price. The negative of the derivative with respect to K. |
| **Purpose** | Measures how option price changes if the strike price changes. Used in strike selection analysis. |
| **Formula** | Dual Delta_call = ∂C/∂K = −e^(−rT)N(d₂); Dual Delta_put = ∂P/∂K = e^(−rT)N(−d₂) |
| **Variable Explanation** | C: call price; P: put price; K: strike; r: risk-free rate; T: time; N(·): cumulative normal |
| **Units** | Dimensionless |
| **Interpretation** | Negative for calls (higher strike → lower call price). Positive for puts (higher strike → higher put price). |
| **Trading Application** | Used in strike selection and relative value analysis. |
| **Related Greeks** | GRK-015 Dual Gamma |
| **Verification Source** | Hull Ch. 17 |
| **Difficulty Level** | Expert |

---

### GRK-015 — Dual Gamma

| Field | Value |
|-------|-------|
| **Definition** | The second derivative of option price with respect to the strike price. |
| **Purpose** | Used in extracting risk-neutral probability distributions from option prices (Breeden-Litzenberger). |
| **Formula** | Dual Gamma = ∂²C/∂K² = e^(−rT) × N'(d₂) / (Kσ√T) |
| **Variable Explanation** | C: call price; K: strike; r: risk-free rate; T: time; N'(·): normal PDF; σ: volatility |
| **Units** | 1/Currency |
| **Interpretation** | Directly related to the risk-neutral probability density function: f(S_T) = e^(rT) × ∂²C/∂K² |
| **Trading Application** | Extracting implied distributions, volatility surface interpolation. |
| **Related Greeks** | GRK-014 Dual Delta |
| **Related Formula IDs** | FRM-098 |
| **Verification Source** | SVT Ch. 5; Hull Ch. 16 |
| **Difficulty Level** | Expert |

---

### GRK-016 — Epsilon (ε)

| Field | Value |
|-------|-------|
| **Definition** | The sensitivity of option price to a change in the dividend yield. |
| **Purpose** | Measures dividend exposure. Important for options on dividend-paying stocks and indices. |
| **Formula** | ε_call = ∂C/∂q = −STe^(−qT)N(d₁); ε_put = ∂P/∂q = STe^(−qT)N(−d₁) |
| **Variable Explanation** | C: call price; P: put price; q: dividend yield; S: spot; T: time; N(·): cumulative normal |
| **Units** | Change in option price per 1% change in dividend yield |
| **Interpretation** | Negative for calls (higher dividends → lower call prices). Positive for puts (higher dividends → higher put prices). |
| **Trading Application** | Important for options on high-dividend stocks and indices. Used in early exercise analysis for American calls. |
| **Related Greeks** | GRK-005 Rho |
| **Verification Source** | Hull Ch. 17 |
| **Difficulty Level** | Expert |

---

### GRK-017 — Phi (φ) — Dividend Sensitivity

| Field | Value |
|-------|-------|
| **Definition** | Alternative measure of dividend sensitivity, sometimes used interchangeably with Epsilon. |
| **Purpose** | Measures the change in option price for a change in the dividend amount (rather than yield). |
| **Formula** | φ = ∂V/∂D (where D is the dividend amount) |
| **Units** | Currency per unit dividend change |
| **Interpretation** | Similar to Epsilon but for discrete dividends rather than continuous yield. |
| **Trading Application** | Used for options on stocks with known discrete dividends. |
| **Related Greeks** | GRK-016 Epsilon |
| **Verification Source** | Hull Ch. 17 |
| **Difficulty Level** | Expert |

---

### GRK-018 — Strike Delta

| Field | Value |
|-------|-------|
| **Definition** | The sensitivity of option delta to a change in the strike price. |
| **Purpose** | Used in volatility surface construction and strike selection. |
| **Formula** | ∂Δ/∂K |
| **Units** | 1/Currency |
| **Interpretation** | Measures how delta changes if a different strike is selected. |
| **Trading Application** | Strike selection, volatility surface interpolation. |
| **Related Greeks** | GRK-001 Delta |
| **Verification Source** | Hull Ch. 17 |
| **Difficulty Level** | Expert |

---

### GRK-019 — Forward Delta

| Field | Value |
|-------|-------|
| **Definition** | Delta calculated with respect to the forward price rather than the spot price. |
| **Purpose** | Used when options are priced relative to the forward (common in institutional trading). |
| **Formula** | Δ_forward = ∂V/∂F = N(d₁) (for calls); N(d₁) − 1 (for puts) |
| **Variable Explanation** | V: option value; F: forward price; N(d₁): cumulative normal |
| **Units** | Dimensionless |
| **Interpretation** | Forward delta does not include the discount factor e^(−qT). More convenient for some applications. |
| **Trading Application** | Used by institutional traders who think in terms of forward prices. |
| **Related Greeks** | GRK-001 Delta, GRK-020 Spot Delta |
| **Verification Source** | NAT Ch. 3; SOTP Ch. 5 |
| **Difficulty Level** | Advanced |

---

### GRK-020 — Spot Delta

| Field | Value |
|-------|-------|
| **Definition** | Standard delta calculated with respect to the spot price. |
| **Purpose** | The most commonly used delta measure. |
| **Formula** | Δ_spot = ∂V/∂S = e^(−qT)N(d₁) (calls); e^(−qT)(N(d₁)−1) (puts) |
| **Variable Explanation** | V: option value; S: spot; q: dividend yield; T: time; N(·): cumulative normal |
| **Units** | Dimensionless |
| **Interpretation** | Standard delta used by most traders and platforms. |
| **Trading Application** | Hedging, position sizing, risk assessment. |
| **Related Greeks** | GRK-019 Forward Delta |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5 |
| **Difficulty Level** | Intermediate |

---

### GRK-021 — Cross Gamma

| Field | Value |
|-------|-------|
| **Definition** | The sensitivity of one option's delta to changes in another underlying price. Used for multi-asset options and portfolios. |
| **Purpose** | Measures cross-asset convexity. Important for spread trading and basket options. |
| **Formula** | Cross Gamma = ∂Δ_i / ∂S_j = ∂²V / ∂S_i∂S_j |
| **Variable Explanation** | Δ_i: delta of option on asset i; S_j: price of asset j; V: portfolio value |
| **Units** | 1/Currency |
| **Interpretation** | Positive: options on asset i become more bullish when asset j rises. Negative: opposite. |
| **Trading Application** | Spread trading, pairs trading, basket option hedging. |
| **Related Greeks** | GRK-002 Gamma |
| **Verification Source** | Hull Ch. 17 |
| **Difficulty Level** | Expert |

---

### GRK-022 — Cross Vega

| Field | Value |
|-------|-------|
| **Definition** | The sensitivity of one option's vega to changes in another underlying's volatility. |
| **Purpose** | Measures cross-volatility exposure. Important for correlation trading and multi-asset volatility strategies. |
| **Formula** | Cross Vega = ∂ν_i / ∂σ_j |
| **Variable Explanation** | ν_i: vega of option on asset i; σ_j: volatility of asset j |
| **Units** | Currency per vol point² |
| **Interpretation** | Captures how volatility in one asset affects the vega of options on another asset. |
| **Trading Application** | Correlation trading, dispersion strategies. |
| **Related Greeks** | GRK-003 Vega |
| **Verification Source** | Hull Ch. 17 |
| **Difficulty Level** | Expert |

---

## 4. GREEK RELATIONSHIPS

### 4.1 Primary Relationships

| Relationship | Equation | Interpretation |
|-------------|----------|----------------|
| **Delta ↔ Gamma** | ∂Δ/∂S = Γ | Gamma is the rate of change of delta |
| **Gamma ↔ Theta** | θ ≈ −½ΓS²σ² (for ATM, zero rates) | Gamma and theta are linked in a delta-hedged portfolio |
| **Vega ↔ Gamma** | ν = σTS²Γ | Vega is proportional to gamma (BSM) |
| **Delta ↔ Vega** | ∂Δ/∂σ = Vanna | Vanna measures how delta changes with volatility |
| **Delta ↔ Time** | ∂Δ/∂T = Charm | Charm measures how delta changes with time |
| **Gamma ↔ Time** | ∂Γ/∂T = Color | Color measures how gamma changes with time |
| **Gamma ↔ Price** | ∂Γ/∂S = Speed | Speed measures how gamma changes with price |
| **Gamma ↔ Vol** | ∂Γ/∂σ = Zomma | Zomma measures how gamma changes with volatility |
| **Vega ↔ Vol** | ∂ν/∂σ = Vomma | Vomma measures how vega changes with volatility |
| **Vomma ↔ Vol** | ∂Vomma/∂σ = Ultima | Ultima measures how vomma changes with volatility |

### 4.2 Delta-Gamma-Theta Relationship

For a delta-hedged portfolio, the relationship between gamma and theta is fundamental:

```
θ + ½σ²S²Γ = r(C − ΔS)  (under BSM assumptions)
```

This means:
- **Long gamma positions** (long options) have negative theta (pay time decay)
- **Short gamma positions** (short options) have positive theta (collect time decay)
- The gamma/theta trade-off is the core of volatility trading

### 4.3 Vega-Gamma Relationship

```
ν = σTS²Γ
```

This implies:
- **Long gamma = long vega** (long options are long both)
- **Short gamma = short vega** (short options are short both)
- This is why short volatility strategies are both short gamma and short vega

### 4.4 Greek Dependency Table

| Greek | Depends On | Primary Drivers | Related Greeks |
|-------|------------|----------------|----------------|
| Delta | S, K, T, σ, r, q | S, T, σ | Gamma, Vanna, Charm |
| Gamma | S, K, T, σ | S (ATM peak), T (near expiry) | Speed, Zomma, Color |
| Vega | S, K, T, σ | T, moneyness | Vomma, Vanna |
| Theta | S, K, T, σ, r | T (near expiry), moneyness | Gamma, Charm |
| Rho | K, T, r | T, moneyness | — |
| Vanna | S, K, T, σ | Moneyness (away from ATM) | Delta, Vega |
| Charm | S, K, T, σ, r, q | Moneyness | Delta, Theta |
| Vomma | S, K, T, σ | Moneyness (ATM peak) | Vega |
| Speed | S, K, T, σ | Moneyness (away from ATM) | Gamma |
| Zomma | S, K, T, σ | Moneyness (ATM peak) | Gamma, Vega |
| Color | S, K, T, σ | Moneyness (ATM peak) | Gamma |
| Ultima | S, K, T, σ | Moneyness, T | Vega, Vomma |

---

## 5. GREEK BEHAVIOUR

### 5.1 Across Moneyness

| Greek | Deep ITM | ITM | ATM | OTM | Deep OTM |
|-------|----------|-----|-----|-----|----------|
| **Delta (Call)** | → +1.0 | 0.60–0.90 | ≈ 0.50 | 0.10–0.40 | → 0 |
| **Delta (Put)** | → −1.0 | −0.60 to −0.90 | ≈ −0.50 | −0.10 to −0.40 | → 0 |
| **Gamma** | Low | Moderate | **Highest** | Moderate | Low |
| **Vega** | Low | Moderate | **Highest** | Moderate | Low |
| **Theta** | Low | Moderate | **Highest** | Moderate | Low |
| **Rho (Call)** | **Highest** | High | Moderate | Low | Lowest |
| **Rho (Put)** | **Lowest** | Low | Moderate | High | Highest |
| **Vanna** | Negative (Calls) | Negative | **Zero** | Positive | Positive (Calls) |
| **Charm** | Negative (Calls) | Negative | Near Zero | Positive | Positive (Calls) |
| **Vomma** | Negative | Negative | **Positive** | Negative | Negative |
| **Speed** | Negative (Calls) | Negative | **Zero** | Positive | Positive (Calls) |
| **Zomma** | Negative | Negative | **Positive** | Negative | Negative |

### 5.2 Across Time to Expiry

| Greek | Far Expiry (1yr+) | Medium (3-6mo) | Near (1-4wk) | Expiry Week |
|-------|-------------------|----------------|---------------|-------------|
| **Delta (ATM)** | ≈ 0.50 | ≈ 0.50 | ≈ 0.50 | ≈ 0.50 |
| **Gamma (ATM)** | Low | Moderate | High | **Very High** |
| **Vega (ATM)** | **Highest** | High | Low | Near Zero |
| **Theta (ATM)** | Low | Moderate | High | **Very High** |
| **Rho** | **Highest** | Moderate | Low | Near Zero |
| **Vanna** | Moderate | Moderate | Low | Near Zero |
| **Charm** | Low | Moderate | High | **Very High** |
| **Vomma** | **Highest** | High | Low | Near Zero |

### 5.3 Across Volatility Levels

| Greek | Low IV (10%) | Normal IV (20%) | High IV (40%) | Very High IV (80%) |
|-------|--------------|-----------------|---------------|-------------------|
| **Delta (ATM)** | ≈ 0.50 | ≈ 0.50 | ≈ 0.50 | ≈ 0.50 |
| **Gamma (ATM)** | **Highest** | High | Moderate | Low |
| **Vega (ATM)** | Moderate | High | **Highest** | High |
| **Theta (ATM)** | **Highest** | High | Moderate | Low |
| **Vomma (ATM)** | Low | Moderate | High | **Highest** |

### 5.4 During Volatility Regimes

| Greek | Volatility Expansion | Volatility Crush | Trending Market | Range Market |
|-------|---------------------|------------------|-----------------|--------------|
| **Long Gamma** | Profits (gamma scalping) | Loses | **Profits** | Loses |
| **Short Gamma** | Loses | Profits | Loses | **Profits** |
| **Long Vega** | **Profits** | Loses | Neutral | Neutral |
| **Short Vega** | Loses | **Profits** | Neutral | Neutral |
| **Long Theta** | Loses (short options) | **Profits** | Loses | **Profits** |
| **Short Theta** | **Profits** (long options) | Loses | **Profits** | Loses |

---

## 6. GREEK PROFILES

### 6.1 Long Call

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | + | 0 to +1 | Bullish directional exposure |
| **Gamma** | + | Positive | Convexity works in your favor |
| **Vega** | + | Positive | Profits from rising IV |
| **Theta** | − | Negative | Pays time decay |
| **Rho** | + | Small+ | Slightly positive for calls |
| **Vanna** | ± | Depends on moneyness | OTM: +Vanna, ITM: −Vanna |
| **Charm** | ± | Depends on moneyness | OTM: +Charm, ITM: −Charm |

### 6.2 Short Call

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | − | 0 to −1 | Bearish directional exposure |
| **Gamma** | − | Negative | Convexity works against you |
| **Vega** | − | Negative | Loses from rising IV |
| **Theta** | + | Positive | Collects time decay |
| **Rho** | − | Small− | Slightly negative for calls |
| **Vanna** | ∓ | Opposite of long call | OTM: −Vanna, ITM: +Vanna |

### 6.3 Long Put

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | − | 0 to −1 | Bearish directional exposure |
| **Gamma** | + | Positive | Convexity works in your favor |
| **Vega** | + | Positive | Profits from rising IV |
| **Theta** | − | Negative | Pays time decay |
| **Rho** | − | Small− | Slightly negative for puts |
| **Vanna** | ± | Depends on moneyness | ITM: +Vanna, OTM: −Vanna |

### 6.4 Short Put

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | + | 0 to +1 | Bullish directional exposure |
| **Gamma** | − | Negative | Convexity works against you |
| **Vega** | − | Negative | Loses from rising IV |
| **Theta** | + | Positive | Collects time decay |
| **Rho** | + | Small+ | Slightly positive for puts |
| **Vanna** | ∓ | Opposite of long put | ITM: −Vanna, OTM: +Vanna |

### 6.5 Covered Call (Long Stock + Short Call)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | + | 0 to +1 (net) | Less bullish than pure stock |
| **Gamma** | − | Negative | Convexity works against you |
| **Vega** | − | Negative | Loses from rising IV |
| **Theta** | + | Positive | Collects time decay |
| **Rho** | ± | Small | Depends on moneyness |

### 6.6 Protective Put (Long Stock + Long Put)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | + | 0 to +1 (net) | Bullish with downside protection |
| **Gamma** | + | Positive | Convexity works in your favor |
| **Vega** | + | Positive | Profits from rising IV (insurance) |
| **Theta** | − | Negative | Pays for insurance (time decay) |
| **Rho** | ± | Small | Depends on moneyness |

### 6.7 Bull Call Spread (Long K1 Call + Short K2 Call)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | + | 0 to +1 (net) | Bullish, less than long call |
| **Gamma** | + | Positive (net) | Convexity works in your favor |
| **Vega** | + | Positive (net) | Slightly long vega |
| **Theta** | − | Negative (net) | Pays time decay (less than long call) |
| **Rho** | + | Small+ | Slightly positive |

### 6.8 Bear Put Spread (Long K2 Put + Short K1 Put)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | − | 0 to −1 (net) | Bearish, less than long put |
| **Gamma** | + | Positive (net) | Convexity works in your favor |
| **Vega** | + | Positive (net) | Slightly long vega |
| **Theta** | − | Negative (net) | Pays time decay (less than long put) |
| **Rho** | − | Small− | Slightly negative |

### 6.9 Bear Call Spread (Short K1 Call + Long K2 Call)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | − | 0 to −1 (net) | Slightly bearish |
| **Gamma** | − | Negative (net) | Convexity works against you |
| **Vega** | − | Negative (net) | Slightly short vega |
| **Theta** | + | Positive (net) | Collects time decay |
| **Rho** | − | Small− | Slightly negative |

### 6.10 Bull Put Spread (Short K2 Put + Long K1 Put)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | + | 0 to +1 (net) | Slightly bullish |
| **Gamma** | − | Negative (net) | Convexity works against you |
| **Vega** | − | Negative (net) | Slightly short vega |
| **Theta** | + | Positive (net) | Collects time decay |
| **Rho** | + | Small+ | Slightly positive |

### 6.11 Long Straddle (Long Call + Long Put, Same K)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | ± | Near 0 (ATM) | Directionally neutral at inception |
| **Gamma** | + | **High** | Strong convexity — profits from large moves |
| **Vega** | + | **High** | Strongly profits from rising IV |
| **Theta** | − | **High negative** | Strong time decay cost |
| **Rho** | ± | Near 0 | Minimal rate exposure |

### 6.12 Short Straddle (Short Call + Short Put, Same K)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | ± | Near 0 (ATM) | Directionally neutral at inception |
| **Gamma** | − | **High negative** | Strong negative convexity |
| **Vega** | − | **High negative** | Strongly loses from rising IV |
| **Theta** | + | **High positive** | Strong time decay collection |
| **Rho** | ± | Near 0 | Minimal rate exposure |

### 6.13 Long Strangle (Long OTM Call + Long OTM Put)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | ± | Near 0 | Directionally neutral |
| **Gamma** | + | Moderate | Less than straddle |
| **Vega** | + | Moderate | Less than straddle |
| **Theta** | − | Moderate negative | Less time decay than straddle |
| **Rho** | ± | Near 0 | Minimal |

### 6.14 Short Strangle (Short OTM Call + Short OTM Put)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | ± | Near 0 | Directionally neutral |
| **Gamma** | − | Moderate negative | Less than short straddle |
| **Vega** | − | Moderate negative | Less than short straddle |
| **Theta** | + | Moderate positive | Less than short straddle |
| **Rho** | ± | Near 0 | Minimal |

### 6.15 Iron Condor (Bear Call + Bull Put)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | ± | Near 0 | Directionally neutral |
| **Gamma** | − | Low negative | Limited convexity risk |
| **Vega** | − | Low negative | Limited volatility risk |
| **Theta** | + | Low positive | Collects time decay |
| **Rho** | ± | Near 0 | Minimal |

### 6.16 Calendar Spread (Long Back-month + Short Front-month)

| Greek | Sign | Magnitude | Interpretation |
|-------|------|-----------|----------------|
| **Delta** | ± | Near 0 (if ATM) | Directionally neutral |
| **Gamma** | ± | Complex | Short-term gamma dominates |
| **Vega** | + | Positive (net) | Long vega (back-month has higher vega) |
| **Theta** | ± | Complex | Short-term theta positive, long-term theta negative |
| **Rho** | ± | Small | Depends on strikes |

---

## 7. PORTFOLIO GREEKS

### 7.1 Net Delta

| Field | Value |
|-------|-------|
| **Definition** | Sum of all position deltas in a portfolio |
| **Formula** | Net Δ = Σ(Δ_i × N_i × M_i) |
| **Units** | Shares or units of underlying exposure |
| **Interpretation** | +100: portfolio behaves like 100 shares long. 0: delta-neutral. |
| **Application** | Delta hedging: trade underlying to bring net delta to target. |

### 7.2 Net Gamma

| Field | Value |
|-------|-------|
| **Definition** | Sum of all position gammas in a portfolio |
| **Formula** | Net Γ = Σ(Γ_i × N_i × M_i) |
| **Units** | Change in net delta per 1-unit underlying move |
| **Interpretation** | Positive: convexity works in favor. Negative: convexity works against. |
| **Application** | Gamma hedging: add options to adjust net gamma. |

### 7.3 Net Vega

| Field | Value |
|-------|-------|
| **Definition** | Sum of all position vegas in a portfolio |
| **Formula** | Net ν = Σ(ν_i × N_i × M_i) |
| **Units** | Change in portfolio value per 1% IV change |
| **Interpretation** | Positive: profits from rising IV. Negative: profits from falling IV. |
| **Application** | Vega hedging: add options to adjust net vega. |

### 7.4 Net Theta

| Field | Value |
|-------|-------|
| **Definition** | Sum of all position thetas in a portfolio |
| **Formula** | Net θ = Σ(θ_i × N_i × M_i) |
| **Units** | Change in portfolio value per day |
| **Interpretation** | Positive: portfolio profits from time passage. Negative: portfolio loses from time passage. |
| **Application** | Theta targeting: structure portfolio for desired time decay profile. |

### 7.5 Greek Neutrality

| Neutrality | Definition | Method |
|------------|------------|--------|
| **Delta Neutral** | Net Δ = 0 | Hedge with underlying or options |
| **Gamma Neutral** | Net Γ = 0 | Add opposite gamma options |
| **Vega Neutral** | Net ν = 0 | Add opposite vega options |
| **Theta Neutral** | Net θ = 0 | Balance long and short premium |
| **Rho Neutral** | Net ρ = 0 | Hedge with interest rate derivatives |

### 7.6 Delta Hedging

| Field | Value |
|-------|-------|
| **Definition** | Neutralizing directional exposure by taking an offsetting position in the underlying |
| **Formula** | Hedge Size = −Net Δ |
| **Frequency** | Continuous (theoretical) or periodic (practical) |
| **Cost** | Transaction costs, slippage, hedging error |
| **Application** | Isolating volatility exposure, reducing directional risk |

### 7.7 Gamma Scalping

| Field | Value |
|-------|-------|
| **Definition** | Profiting from gamma by repeatedly delta-hedging a long gamma position |
| **Mechanism** | Buy underlying as it rises, sell as it falls. Each re-hedge captures a small profit. |
| **Profit Source** | Realized volatility > implied volatility (net) |
| **Risk** | Realized volatility < implied volatility (net loss) |
| **Application** | Long volatility strategies, market making |

### 7.8 Vega Hedging

| Field | Value |
|-------|-------|
| **Definition** | Neutralizing volatility exposure by taking offsetting option positions |
| **Method** | Add options with opposite vega, same or correlated underlying |
| **Challenge** | Vega varies across strikes and expiries (surface) |
| **Application** | Isolating other risk factors, reducing event risk |

### 7.9 Theta Harvesting

| Field | Value |
|-------|-------|
| **Definition** | Structuring a portfolio to have positive net theta (collect time decay) |
| **Method** | Sell options, credit spreads, short straddles/strangles |
| **Risk** | Negative gamma and vega (tail risk) |
| **Application** | Income generation in low-volatility environments |

---

## 8. GREEK RISK MANAGEMENT

### 8.1 Position Sizing Based on Greeks

| Method | Formula | Application |
|--------|---------|-------------|
| **Delta-Based** | Position Size = Risk Budget / (Delta × Stop Distance) | Directional trades |
| **Gamma-Based** | Max Gamma = Risk Budget / (½ × Γ × S² × σ²) | Volatility trades |
| **Vega-Based** | Max Vega = Risk Budget / Expected IV Change | Event trades |
| **Theta-Based** | Max Theta = Daily Income Target / θ per contract | Income strategies |

### 8.2 Volatility Risk (Vega Limits)

| Limit Type | Description | Typical Setting |
|------------|-------------|-----------------|
| **Single Position Vega** | Max vega per trade | 5–10% of account |
| **Total Portfolio Vega** | Aggregate vega exposure | 15–25% of account |
| **Vega by Expiry** | Vega concentration in single expiry | 10–15% of account |
| **Vega by Strike** | Vega concentration in single strike | 5–10% of account |

### 8.3 Event Risk Management

| Event | Greek Impact | Management Strategy |
|-------|-------------|-------------------|
| **Earnings** | IV expansion → vega profit (long), vega loss (short) | Reduce short vega before event |
| **Economic Data** | IV expansion, potential gap | Reduce gamma, use defined-risk structures |
| **Central Bank** | IV expansion, directional move | Reduce vega, use hedged structures |
| **Election** | IV expansion, tail risk | Tail hedges, reduced position size |
| **Black Swan** | IV spike, gap move | Long puts, long vega, tail hedging |

### 8.4 Gamma Risk

| Risk | Description | Management |
|------|-------------|------------|
| **Short Gamma** | Position worsens as market moves | Reduce size, add wings, hedge dynamically |
| **Long Gamma** | Position improves as market moves | Lock in profits, adjust hedge frequency |
| **Expiry Gamma** | Gamma explodes near expiry | Close or roll before expiry week |
| **Pin Risk** | ATM at expiry | Close positions, avoid pin |

### 8.5 Theta Decay Management

| Strategy | Theta Profile | Management |
|----------|---------------|------------|
| **Theta Positive** | Collects daily decay | Monitor gamma/vega risk, close before events |
| **Theta Negative** | Pays daily decay | Ensure sufficient move to overcome decay |
| **Theta Neutral** | Balanced decay | Rebalance as needed |

### 8.6 Assignment Risk

| Greek | Assignment Impact |
|-------|------------------|
| **Delta** | Assignment changes delta by ±100 per contract |
| **Gamma** | Gamma drops to zero after assignment |
| **Theta** | Theta drops to zero after assignment |
| **Vega** | Vega drops to zero after assignment |

### 8.7 Expiry Risk

| Risk | Description | Mitigation |
|------|-------------|------------|
| **Gamma Explosion** | ATM gamma → infinity | Close ATM positions before expiry |
| **Theta Acceleration** | Rapid time decay in final days | Close short options before expiry |
| **Pin Risk** | Settlement at strike | Avoid short ATM at expiry |
| **Liquidity Drop** | Wide spreads in final hours | Close before final hour |

### 8.8 Gap Risk

| Greek | Gap Impact |
|-------|------------|
| **Delta** | Delta hedge becomes misaligned |
| **Gamma** | Gamma P&L from gap is significant |
| **Vega** | IV typically gaps higher |
| **Theta** | Theta continues to decay |

---

## 9. GREEK BEHAVIOUR DURING EVENTS

### 9.1 Earnings Announcements

| Phase | Greek Behaviour |
|-------|-----------------|
| **Before (IV expansion)** | Vega increases (IV rises). Theta decays. Gamma stable. |
| **During (IV crush)** | Vega collapses (IV drops). Gamma may spike. Large delta moves. |
| **After (IV normalization)** | Vega returns to normal. Gamma normalizes. Theta resumes. |

### 9.2 Central Bank Decisions (RBI, Fed)

| Phase | Greek Behaviour |
|-------|-----------------|
| **Before** | IV rises (uncertainty). Vega increases. |
| **During** | IV spikes then crushes. Gamma from directional move. |
| **After** | IV mean-reverts. Vega normalizes. |

### 9.3 Market Crashes

| Phase | Greek Behaviour |
|-------|-----------------|
| **Initial Drop** | Delta becomes strongly negative. Gamma increases (OTM puts become ATM). Vega spikes. |
| **Continuation** | Gamma increases further. Vega remains elevated. Theta accelerates for short-dated. |
| **Recovery** | IV mean-reverts. Vega decreases. Gamma normalizes. |

### 9.4 Short Squeeze

| Phase | Greek Behaviour |
|-------|-----------------|
| **Rapid Rise** | Delta becomes strongly positive. Gamma flips (short gamma positions suffer). |
| **IV Expansion** | Vega spikes. Vomma positive for ATM. |
| **Peak/Collapse** | IV crushes. Vega collapses. Gamma normalizes. |

### 9.5 Volatility Expansion vs. Crush

| Scenario | Vega | Vomma | Gamma | Theta |
|----------|------|-------|-------|-------|
| **Vol Expansion** | Increases | Positive (ATM) | Decreases (ATM) | Decreases |
| **Vol Crush** | Decreases | Negative (ATM) | Increases (ATM) | Increases |

---

## 10. GREEK INTERACTION MATRIX

### 10.1 Complete Dependency Matrix

| Greek | Depends On | Impacts | Affected By | Related Formula | Related Strategy |
|-------|------------|---------|-------------|-----------------|------------------|
| **Delta** | S, K, T, σ, r, q | Position value | S, σ, T | FRM-051, FRM-052 | All strategies |
| **Gamma** | S, K, T, σ | Delta | S, σ, T | FRM-053 | Straddle, Scalping |
| **Vega** | S, K, T, σ | Position value | σ, T | FRM-054 | Vol strategies |
| **Theta** | S, K, T, σ, r | Position value | T, S | FRM-055 | Premium selling |
| **Rho** | K, T, r | Position value | r, T | FRM-056 | LEAPS |
| **Vanna** | S, K, T, σ | Delta, Vega | S, σ | FRM-057 | Skew trading |
| **Charm** | S, K, T, σ, r, q | Delta | T | FRM-058 | Calendar spreads |
| **Speed** | S, K, T, σ | Gamma | S | FRM-059 | Gamma management |
| **Zomma** | S, K, T, σ | Gamma | σ | FRM-060 | Vol management |
| **Color** | S, K, T, σ | Gamma | T | — | Near-expiry |
| **Vomma** | S, K, T, σ | Vega | σ | FRM-061 | Vol sizing |
| **Ultima** | S, K, T, σ | Vomma | σ | FRM-062 | Advanced vol |
| **Lambda** | S, C, Δ | Position risk | S | FRM-097 | Risk assessment |

### 10.2 Greek Interaction Summary

| Interaction | Direction | Magnitude | Importance |
|-------------|-----------|-----------|------------|
| **Delta → Gamma** | Γ = ∂Δ/∂S | High | **Critical** |
| **Gamma → Theta** | θ ≈ −½ΓS²σ² | High | **Critical** |
| **Vega → Gamma** | ν = σTS²Γ | High | **Critical** |
| **Delta → Vega** | Vanna = ∂Δ/∂σ | Medium | Important |
| **Delta → Time** | Charm = ∂Δ/∂T | Medium | Important |
| **Gamma → Time** | Color = ∂Γ/∂T | Low | Specialized |
| **Gamma → Price** | Speed = ∂Γ/∂S | Low | Specialized |
| **Gamma → Vol** | Zomma = ∂Γ/∂σ | Low | Specialized |
| **Vega → Vol** | Vomma = ∂ν/∂σ | Medium | Important |
| **Vomma → Vol** | Ultima = ∂Vomma/∂σ | Very Low | Expert |

---

## 11. STABLE CONCEPTS

The following Greek concepts are **Stable** — their definitions, formulas, and mathematical relationships do not change with market rules or regulations:

| Greek | Stable Aspect | Unchanging Principle |
|-------|---------------|---------------------|
| **Delta** | Definition, formula, range | Δ = ∂V/∂S; Calls [0,1], Puts [−1,0] |
| **Gamma** | Definition, formula, behaviour | Γ = ∂²V/∂S²; Highest at ATM |
| **Vega** | Definition, formula | ν = ∂V/∂σ; Increases with √T |
| **Theta** | Definition, decay pattern | θ = ∂V/∂T; Accelerates near expiry |
| **Rho** | Definition, sign convention | ρ_call > 0, ρ_put < 0 |
| **Vanna** | Definition, sign pattern | Zero at ATM, positive/negative away |
| **Charm** | Definition, sign pattern | Zero at ATM, positive/negative away |
| **Vomma** | Definition, sign pattern | Positive at ATM, negative away |
| **Speed** | Definition, sign pattern | Zero at ATM, positive/negative away |
| **Zomma** | Definition, sign pattern | Positive at ATM, negative away |
| **Color** | Definition, sign pattern | Positive at ATM, negative away |
| **Lambda** | Definition, formula | Ω = Δ × S / C |
| **Vega-Gamma Relationship** | Formula | ν = σTS²Γ |
| **Delta-Gamma-Theta Relationship** | Formula | θ + ½σ²S²Γ = r(C − ΔS) |

---

## 12. DYNAMIC CONCEPTS

The following aspects of Greeks are **Dynamic** — they depend on exchange rules, market conventions, or time-varying parameters:

| Aspect | Dynamic Element | Reason |
|--------|----------------|--------|
| **Delta Value** | Numerical value changes constantly | Depends on S, σ, T which change continuously |
| **Gamma Value** | Numerical value changes | Depends on S, σ, T |
| **Vega Value** | Numerical value changes | Depends on S, σ, T |
| **Theta Value** | Numerical value changes | Depends on S, σ, T |
| **Position Greeks** | Aggregate values change | Position size, contract multiplier |
| **Contract Multiplier** | Affects position Greek calculation | Exchange-specific, subject to revision |
| **Lot Size** | Affects position Greek calculation | SEBI-mandated revisions |
| **Risk-Free Rate** | Affects Rho, Delta (via carry) | Changes with economic conditions |
| **Dividend Yield** | Affects Delta, forward pricing | Changes with dividend declarations |
| **Settlement Method** | Affects exercise/assignment Greeks | Exchange-specific rules |
| **Margin Rules** | Affects capital required for Greek exposure | SEBI/exchange specific |

---

## 13. FORMULA REFERENCES

| Greek | Primary Formula ID | Secondary Formula ID | Master Formulas Section |
|-------|-------------------|---------------------|----------------------|
| Delta (Call) | FRM-051 | FRM-052 | Greeks |
| Delta (Put) | FRM-052 | FRM-051 | Greeks |
| Gamma | FRM-053 | FRM-064 | Greeks |
| Vega | FRM-054 | FRM-065 | Greeks |
| Theta | FRM-055 | FRM-066 | Greeks |
| Rho | FRM-056 | — | Greeks |
| Vanna | FRM-057 | — | Greeks |
| Charm | FRM-058 | — | Greeks |
| Speed | FRM-059 | — | Greeks |
| Zomma | FRM-060 | — | Greeks |
| Vomma | FRM-061 | — | Greeks |
| Ultima | FRM-062 | — | Greeks |
| Position Delta | FRM-063 | — | Greeks |
| Position Gamma | FRM-064 | — | Greeks |
| Position Vega | FRM-065 | — | Greeks |
| Position Theta | FRM-066 | — | Greeks |
| Delta-Hedged P&L | FRM-067 | — | Greeks |
| Vega-Gamma Relationship | FRM-068 | — | Greeks |
| Lambda | FRM-097 | — | Options |
| Dual Gamma | FRM-098 | — | Options |

---

## 14. GLOSSARY REFERENCES

| Greek | Glossary ID | Glossary Concept |
|-------|-------------|------------------|
| Delta | GLS-151 | Delta |
| Gamma | GLS-152 | Gamma |
| Vega | GLS-153 | Vega |
| Theta | GLS-155 | Theta |
| Rho | GLS-156 | Rho |
| Vanna | GLS-157 | Vanna |
| Charm | GLS-158 | Charm |
| Speed | GLS-159 | Speed |
| Zomma | GLS-160 | Zomma |
| Vomma | GLS-161 | Vomma |
| Ultima | GLS-162 | Ultima |
| Position Delta | GLS-163 | Position Delta |
| Position Gamma | GLS-164 | Position Gamma |
| Position Vega | GLS-165 | Position Vega |
| Position Theta | GLS-166 | Position Theta |
| Delta-Hedged P&L | GLS-167 | Delta-Hedged P&L |
| Greeks-Based Risk Limits | GLS-168 | Greeks-Based Risk Limits |
| Lambda | GLS-097 | Option Elasticity |

---

## 15. OFFICIAL REFERENCES

### 15.1 Book References

| Book | Chapters | Greeks Covered |
|------|----------|----------------|
| **Natenberg — Option Volatility & Pricing** | Ch. 6, 17 | Delta, Gamma, Vega, Theta, Rho, Position Greeks |
| **Sinclair OTP — Option Trading** | Ch. 5 | All first and second-order Greeks |
| **Sinclair VT — Volatility Trading** | Ch. 1, 6 | Vega, Gamma, Delta-Hedged P&L |
| **Sinclair PO — Positional Option Trading** | Ch. 1 | Delta, Gamma, Vega, Theta |
| **McMillan — Options as a Strategic Investment** | Ch. 28, 37 | Delta, Gamma, Vega, Theta |
| **Hull — Options, Futures & Other Derivatives** | Ch. 17, 18 | Complete Greek coverage |

### 15.2 Exchange References

| Exchange | Resource | Greeks Coverage |
|----------|----------|----------------|
| **CBOE** | Options Institute | Delta, Gamma, Vega, Theta basics |
| **OCC** | Margin methodology | Position Greeks for margin |
| **CME** | SPAN margining | Greeks-based risk arrays |
| **NSE India** | OPTION_GREEKS.md | Delta, Gamma, Vega, Theta for Indian markets |
| **SEBI** | Risk management framework | Greeks-based position limits |

---

## 16. KNOWLEDGE GRAPH RELATIONSHIPS

### 16.1 Entity Relationships

```
Option Price (V)
    │
    ├──→ Delta (Δ) = ∂V/∂S ──→ Gamma (Γ) = ∂Δ/∂S ──→ Speed = ∂Γ/∂S
    │                              │
    │                              └──→ Zomma = ∂Γ/∂σ
    │                              └──→ Color = ∂Γ/∂T
    │
    ├──→ Vega (ν) = ∂V/∂σ ──→ Vomma = ∂ν/∂σ ──→ Ultima = ∂Vomma/∂σ
    │         │
    │         └──→ Vanna = ∂ν/∂S = ∂Δ/∂σ
    │
    ├──→ Theta (Θ) = ∂V/∂T ──→ Charm = ∂Δ/∂T
    │
    ├──→ Rho (ρ) = ∂V/∂r
    │
    └──→ Lambda (Ω) = Δ × S / V
```

### 16.2 Concept Dependencies

```
BSM Model (GLS-054)
    │
    ├──→ Greeks (GLS-151–168)
    │       ├──→ Delta (GLS-151) ──→ Gamma (GLS-152) ──→ Speed (GLS-159)
    │       │                                              └──→ Zomma (GLS-160)
    │       │
    │       ├──→ Vega (GLS-153) ──→ Vomma (GLS-161) ──→ Ultima (GLS-162)
    │       │
    │       ├──→ Theta (GLS-155) ──→ Charm (GLS-158)
    │       │
    │       └──→ Rho (GLS-156)
    │
    └──→ Position Greeks (GLS-163–166)
            ├──→ Position Delta (GLS-163)
            ├──→ Position Gamma (GLS-164)
            ├──→ Position Vega (GLS-165)
            └──→ Position Theta (GLS-166)
```

### 16.3 Parent-Child Relationships

| Parent Greek | Child Greeks | Relationship |
|-------------|--------------|--------------|
| Delta | Gamma, Vanna, Charm | Derivatives of delta |
| Gamma | Speed, Zomma, Color | Derivatives of gamma |
| Vega | Vomma, Vanna | Derivatives of vega |
| Vomma | Ultima | Derivative of vomma |

---

## 17. AI RETRIEVAL KEYWORDS

### 17.1 Primary Keywords by Greek

| Greek | Primary Keywords |
|-------|-----------------|
| **Delta** | delta, option delta, hedge ratio, directional sensitivity, N(d1), call delta, put delta, position delta, net delta, delta hedging, delta neutral, delta positive, delta negative |
| **Gamma** | gamma, convexity, second derivative, gamma scalping, gamma risk, N'(d1), position gamma, net gamma, gamma hedging, gamma positive, gamma negative, long gamma, short gamma |
| **Vega** | vega, volatility sensitivity, vol exposure, vega risk, vega hedging, position vega, net vega, long vega, short vega, vol point, vega positive, vega negative |
| **Theta** | theta, time decay, time value decay, theta decay, daily theta, position theta, net theta, theta positive, theta negative, theta harvesting, premium decay, time premium |
| **Rho** | rho, interest rate sensitivity, rate risk, rho call, rho put, position rho |
| **Vanna** | vanna, delta-vol sensitivity, cross-greek, skew risk, delta change with vol |
| **Charm** | charm, delta decay, delta time sensitivity, charm Greek |
| **Vomma** | vomma, volga, vega convexity, vega change with vol |
| **Speed** | speed, gamma rate, third derivative, gamma change with price |
| **Zomma** | zomma, gamma-vol sensitivity, gamma change with vol |
| **Color** | color, gamma decay, gamma time sensitivity |
| **Ultima** | ultima, third-order vol Greek, vomma sensitivity |
| **Lambda** | lambda, omega, elasticity, leverage, option leverage, gearing |

### 17.2 Category Keywords

| Category | Keywords |
|----------|----------|
| **First Order Greeks** | first-order Greeks, primary Greeks, delta, vega, theta, rho |
| **Second Order Greeks** | second-order Greeks, gamma, vanna, vomma, charm |
| **Third Order Greeks** | third-order Greeks, speed, zomma, color, ultima |
| **Position Greeks** | position delta, position gamma, position vega, position theta, net Greeks, portfolio Greeks |
| **Greek Relationships** | gamma-theta relationship, vega-gamma relationship, delta-gamma relationship, Greek neutrality |
| **Greek Risk** | gamma risk, vega risk, theta decay, delta risk, rho risk, convexity risk |
| **Greek Hedging** | delta hedging, gamma hedging, vega hedging, theta harvesting, Greek neutral |

### 17.3 Question-Style Keywords

| Question | Relevant Greeks |
|----------|----------------|
| How much will my option move if the stock moves ₹1? | Delta |
| How does my delta change when the stock moves? | Gamma |
| How much will my option lose each day? | Theta |
| How does my option value change with volatility? | Vega |
| How does my delta change with volatility? | Vanna |
| How does my delta change over time? | Charm |
| How does my gamma change with the stock price? | Speed |
| How does my gamma change with volatility? | Zomma |
| How does my gamma change over time? | Color |
| How does my vega change with volatility? | Vomma |
| How does my vomma change with volatility? | Ultima |
| How much leverage does this option provide? | Lambda |

---

## 18. METADATA

| Field | Value |
|-------|-------|
| **Document ID** | KB-MASTER-GREEKS-001 |
| **Category** | Master Greeks |
| **Difficulty** | Intermediate to Expert |
| **Dependencies** | MASTER_GLOSSARY.md, MASTER_FORMULAS.md |
| **Successor Documents** | MASTER_STRATEGIES.md, MASTER_RISK.md |
| **Maintainer** | AI Trading Copilot Knowledge Engineering |
| **Version** | v1.0.0 |
| **Status** | Institutional Release |
| **Created** | 2026-07-19 |
| **Last Updated** | 2026-07-19 |
| **Review Cycle** | Quarterly |
| **Schema Version** | CONCEPT_SCHEMA.md v1.0 |
| **Knowledge Graph Version** | KNOWLEDGE_GRAPH.md v1.0 |
| **Total Greeks** | 20+ (v1.0.0) |
| **Greek IDs** | GRK-001 through GRK-025+ |
| **Primary Sources** | NAT, SOTP, SPO, SVT, MAC |
| **Secondary Sources** | CBOE, OCC, CME, NSE India, Hull, CFA Institute |

---

## 19. VERSION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| v1.0.0 | 2026-07-19 | AI Trading Copilot Knowledge Engineering | Initial release. Complete Greek catalogue (20+ Greeks), Greek relationships, behaviour tables, strategy profiles, portfolio Greeks, risk management, event behaviour, interaction matrix, cross-references to MASTER_GLOSSARY.md and MASTER_FORMULAS.md. |

### Planned Future Versions

| Version | Target Date | Planned Additions |
|---------|-------------|-------------------|
| v1.1.0 | 2026-08-19 | Add exotic Greeks (barrier, digital). Expand strategy profiles. Add more numerical examples. |
| v1.2.0 | 2026-09-19 | Add model-free Greeks. Add stochastic volatility Greeks. Expand Indian market examples. |
| v2.0.0 | 2026-10-19 | Full integration with enriched books. Machine learning Greeks. Real-time Greek calculation examples. |

---

## 20. DISCLAIMER

This document is a knowledge engineering artifact created for the AI Trading Copilot system. It is intended for institutional and professional use only.

**No Investment Advice:** The Greek definitions and interpretations in this document are for educational and reference purposes only. They do not constitute investment advice, trading recommendations, or solicitation to trade.

**No Warranty:** While every effort has been made to ensure accuracy and consistency with the primary source materials, no warranty is made as to the completeness or accuracy of the information contained herein.

**Source Authority:** In all cases, the primary source books (McMillan, Natenberg, Sinclair) and official exchange/regulatory publications (CBOE, OCC, CME, NSE, SEBI) take precedence over this document. This document is a derivative reference work.

**Model Dependency:** Greek calculations are model-dependent. The formulas presented are based on the Black-Scholes-Merton model unless otherwise stated. Real-world Greek values may differ due to model limitations, market microstructure effects, and discrete hedging.

**AI Usage:** This document is optimized for retrieval-augmented generation (RAG) systems. AI agents using this document should respect the retrieval priority rules defined in RETRIEVAL_RULES.md and should not invent or extrapolate beyond the definitions provided.

**No Liability:** The creators and maintainers of this document accept no liability for any losses or damages arising from the use of this information.

---

*End of MASTER_GREEKS.md — v1.0.0*