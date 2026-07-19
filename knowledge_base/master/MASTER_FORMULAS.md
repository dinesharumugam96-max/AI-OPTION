# MASTER FORMULAS — AI Trading Copilot

> **Document Type:** Master Formulas — Single Source of Truth for Mathematical Relationships
> **Version:** v1.0.0
> **Status:** Institutional Release
> **Last Updated:** 2026-07-19
> **Maintainer:** AI Trading Copilot Knowledge Engineering
> **RAG Optimization:** Enabled — Full keyword and embedding indexing
> **Knowledge Graph Integration:** Full — Every formula maps to KNOWLEDGE_GRAPH.md nodes
> **Primary Sources:** Natenberg (NAT), McMillan (MAC), Sinclair OTP (SOTP), Sinclair PO (SPO), Sinclair VT (SVT), Hull, NSE India, CBOE, OCC, CME
> **Secondary Sources:** CFA Institute, FRM Curriculum, Macroption (verification only)
> **Total Formulas:** 200+ (v1.0.0)
> **Formula IDs:** FRM-001 through FRM-200+

---

## 1. OVERVIEW

### 1.1 Purpose

This document is the SINGLE SOURCE OF TRUTH for every mathematical formula used throughout the AI Trading Copilot knowledge base. It standardizes notation, variable definitions, units, and conventions across all documents, ensuring mathematical consistency for AI reasoning, quantitative validation, and cross-document linking.

### 1.2 Scope

- All formulas from options pricing, Greeks, volatility, risk management, technical analysis, portfolio mathematics, margin, settlement, futures, and performance metrics
- Institutional-grade mathematical rigor suitable for quantitative trading systems
- Indian market formulas (NSE, NSE Clearing, SEBI) where applicable
- CBOE, OCC, CME institutional standards

### 1.3 Formula Categories

| Category | ID Range | Description |
|----------|----------|-------------|
| Probability & Statistics | FRM-001 — FRM-020 | Expected value, variance, distributions |
| Options Pricing | FRM-021 — FRM-050 | Payoffs, parity, bounds, BSM |
| Greeks | FRM-051 — FRM-080 | Delta, gamma, vega, theta, rho, higher-order |
| Volatility | FRM-081 — FRM-110 | HV, IV, GARCH, EWMA, range-based estimators |
| Risk | FRM-111 — FRM-130 | VaR, ES, Kelly, drawdown, risk of ruin |
| Market Structure | FRM-131 — FRM-145 | OI, PCR, max pain, breadth |
| Portfolio | FRM-146 — FRM-160 | Return, variance, beta, alpha, Sharpe |
| Margin & Settlement | FRM-161 — FRM-170 | SPAN, MTM, leverage |
| Futures | FRM-171 — FRM-180 | Basis, cost of carry, roll yield |
| Performance | FRM-181 — FRM-195 | Win rate, profit factor, expectancy |
| Technical Analysis | FRM-196 — FRM-210 | MA, EMA, RSI, MACD, Bollinger Bands |
| Position Sizing | FRM-211 — FRM-220 | Kelly, fixed fractional, volatility-adjusted |

### 1.4 Notation Rules

| Rule | Convention | Example |
|------|-----------|---------|
| **Variables** | Italic Latin or Greek letters | S, K, σ, Δ |
| **Constants** | Roman upright | e, π |
| **Functions** | Roman upright | N(x), max(·) |
| **Subscripts** | Descriptive | S_T, σ_imp, Δ_call |
| **Superscripts** | Powers or labels | S², σ², e^(−rT) |
| **Vectors/Matrices** | Bold | **w**, **Σ** |
| **Time** | T (time to expiry in years), t (current time) | |
| **Expectation** | E[·] | E[S_T] |
| **Variance** | Var(·) or σ² | Var(r) |
| **Covariance** | Cov(·,·) | Cov(r_i, r_j) |
| **Correlation** | ρ(·,·) | ρ(r_i, r_j) |

### 1.5 Variable Standards

| Symbol | Meaning | Standard Unit |
|--------|---------|---------------|
| S | Spot price of underlying | Currency (INR, USD) |
| K | Strike price | Currency |
| T | Time to expiry | Years |
| t | Current time | Years |
| σ | Volatility (annualized) | Decimal (e.g., 0.20 = 20%) |
| σ² | Variance (annualized) | Decimal squared |
| r | Risk-free interest rate | Decimal (annualized) |
| q | Dividend yield | Decimal (annualized) |
| C, c | Call option price | Currency |
| P, p | Put option price | Currency |
| Δ, δ | Delta | Dimensionless |
| Γ, γ | Gamma | 1/Currency |
| ν, v | Vega | Currency per volatility point |
| Θ, θ | Theta | Currency per day |
| ρ | Rho | Currency per rate point |
| μ | Mean return | Decimal |
| N | Number of observations | Integer |
| n | Period | Integer |

### 1.6 Mathematical Symbols

| Symbol | Meaning |
|--------|---------|
| max(a,b) | Maximum of a and b |
| min(a,b) | Minimum of a and b |
| Σ | Summation |
| Π | Product |
| ∂ | Partial derivative |
| √ | Square root |
| ln | Natural logarithm |
| e | Euler's number (≈ 2.71828) |
| N(x) | Cumulative standard normal distribution |
| N'(x) | Standard normal probability density function |
| |x| | Absolute value of x |
| ≈ | Approximately equal to |
| → | Approaches |
| ∈ | Element of |
| ∀ | For all |

### 1.7 Greek Symbols

| Symbol | Name | Usage |
|--------|------|-------|
| α | Alpha | Intercept, significance level |
| β | Beta | Systematic risk, GARCH coefficient |
| γ | Gamma | Second derivative, GARCH coefficient |
| δ | Delta | First derivative, dividend yield |
| ε | Epsilon | Error term |
| θ | Theta | Time decay |
| λ | Lambda | Decay factor (EWMA) |
| μ | Mu | Mean |
| ν | Nu | Vega |
| ρ | Rho | Correlation, interest rate sensitivity |
| σ | Sigma | Volatility |
| τ | Tau | Time to expiry (alternative) |
| ω | Omega | Elasticity |
| Γ | Gamma (capital) | Gamma Greek |
| Δ | Delta (capital) | Delta Greek |
| Θ | Theta (capital) | Theta Greek |
| Σ | Sigma (capital) | Summation, covariance matrix |
| Ω | Omega (capital) | Option elasticity |

### 1.8 Dimension Standards

| Dimension | Standard | Notes |
|-----------|----------|-------|
| **Time** | Years (T) | For pricing models. Convert days: T = days/365 |
| **Trading Time** | Years (252 days) | For volatility: T = trading_days/252 |
| **Volatility** | Annualized decimal | 20% = 0.20 |
| **Rates** | Annualized decimal | 5% = 0.05 |
| **Returns** | Decimal | 1% = 0.01 |
| **Prices** | Currency units | INR, USD, etc. |
| **Probability** | Decimal [0,1] | 50% = 0.50 |

---

## 2. PROBABILITY & STATISTICS

---

### FRM-001 — Expected Value (Mean)

| Field | Value |
|-------|-------|
| **Name** | Expected Value |
| **Equation** | E[X] = μ = Σ(x_i × p_i) (discrete); E[X] = ∫ x f(x) dx (continuous) |
| **Variables** | x_i: outcome i; p_i: probability of outcome i; f(x): probability density function |
| **Units** | Same as X |
| **Meaning** | Probability-weighted average of all possible outcomes |
| **Interpretation** | The long-run average value of a random variable |
| **Assumptions** | Probabilities sum to 1; distribution is known |
| **Applications** | Trade expectancy, option pricing, risk assessment |
| **Limitations** | Does not capture risk or dispersion |
| **Example** | Trade: 60% win of ₹100, 40% loss of ₹50; EV = 0.6×100 + 0.4×(−50) = ₹40 |
| **Related Formulas** | FRM-002 Variance, FRM-003 Standard Deviation |
| **Cross References** | MASTER_GLOSSARY.md GLS-633 Expected Value |
| **Knowledge Graph Tags** | Probability, Statistics, Expected Value |
| **AI Retrieval Keywords** | expected value, mean, average, expectation, EV, long-run average |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 4; CFA Institute |

---

### FRM-002 — Variance

| Field | Value |
|-------|-------|
| **Name** | Variance |
| **Equation** | Var(X) = σ² = E[(X − μ)²] = Σ(x_i − μ)² × p_i (discrete); = ∫ (x − μ)² f(x) dx (continuous) |
| **Variables** | X: random variable; μ: mean; p_i: probability; f(x): PDF |
| **Units** | Square of X units |
| **Meaning** | Expected squared deviation from the mean |
| **Interpretation** | Measures dispersion or spread of a distribution |
| **Assumptions** | Mean is defined and finite |
| **Applications** | Risk measurement, volatility calculation, portfolio theory |
| **Limitations** | Sensitive to outliers; units are squared |
| **Example** | Returns: [−2%, 1%, 3%], μ = 0.67%; σ² = [(−2.67)² + (0.33)² + (2.33)²]/3 = 7.56 |
| **Related Formulas** | FRM-003 Standard Deviation, FRM-004 Covariance |
| **Cross References** | MASTER_GLOSSARY.md GLS-635 Standard Deviation |
| **Knowledge Graph Tags** | Probability, Statistics, Variance |
| **AI Retrieval Keywords** | variance, dispersion, spread, second moment, squared deviation |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 4; CFA Institute |

---

### FRM-003 — Standard Deviation

| Field | Value |
|-------|-------|
| **Name** | Standard Deviation |
| **Equation** | σ = √Var(X) = √(E[(X − μ)²]) |
| **Variables** | X: random variable; μ: mean |
| **Units** | Same as X |
| **Meaning** | Square root of variance; measures dispersion in original units |
| **Interpretation** | Primary measure of volatility in finance. ~68% of observations within ±1σ (normal) |
| **Assumptions** | Variance is defined and finite |
| **Applications** | Volatility measurement, risk assessment, confidence intervals |
| **Limitations** | Assumes symmetry; sensitive to outliers |
| **Example** | Variance = 7.56; σ = √7.56 = 2.75% |
| **Related Formulas** | FRM-002 Variance, FRM-081 Historical Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-635 Standard Deviation |
| **Knowledge Graph Tags** | Probability, Statistics, Standard Deviation, Volatility |
| **AI Retrieval Keywords** | standard deviation, volatility, sigma, dispersion, risk measure |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 4; CFA Institute |

---

### FRM-004 — Covariance

| Field | Value |
|-------|-------|
| **Name** | Covariance |
| **Equation** | Cov(X,Y) = E[(X − μ_X)(Y − μ_Y)] = Σ(x_i − μ_X)(y_i − μ_Y) × p_i |
| **Variables** | X, Y: random variables; μ_X, μ_Y: respective means |
| **Units** | Product of X and Y units |
| **Meaning** | Measures how two variables move together |
| **Interpretation** | Positive: variables move in same direction. Negative: opposite direction. Zero: no linear relationship |
| **Assumptions** | Linear relationship; finite second moments |
| **Applications** | Portfolio diversification, hedging, correlation calculation |
| **Limitations** | Scale-dependent; difficult to interpret magnitude |
| **Example** | Cov(r_NIFTY, r_BANKNIFTY) > 0 (both are Indian equity indices) |
| **Related Formulas** | FRM-005 Correlation, FRM-146 Portfolio Variance |
| **Cross References** | MASTER_GLOSSARY.md GLS-636 Correlation |
| **Knowledge Graph Tags** | Statistics, Covariance, Portfolio |
| **AI Retrieval Keywords** | covariance, co-movement, joint variability |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

### FRM-005 — Correlation

| Field | Value |
|-------|-------|
| **Name** | Correlation Coefficient |
| **Equation** | ρ(X,Y) = Cov(X,Y) / (σ_X × σ_Y) |
| **Variables** | Cov(X,Y): covariance; σ_X, σ_Y: standard deviations |
| **Units** | Dimensionless [−1, +1] |
| **Meaning** | Standardized measure of linear dependence |
| **Interpretation** | +1: perfect positive; −1: perfect negative; 0: no linear relationship |
| **Assumptions** | Linear relationship; finite variances |
| **Applications** | Diversification analysis, hedging ratio, risk decomposition |
| **Limitations** | Only captures linear relationships; non-stationary |
| **Example** | ρ = 0.85 between NIFTY and BANKNIFTY (high positive correlation) |
| **Related Formulas** | FRM-004 Covariance, FRM-146 Portfolio Variance |
| **Cross References** | MASTER_GLOSSARY.md GLS-636 Correlation |
| **Knowledge Graph Tags** | Statistics, Correlation, Portfolio |
| **AI Retrieval Keywords** | correlation, rho, linear dependence, diversification |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

### FRM-006 — Normal Distribution PDF

| Field | Value |
|-------|-------|
| **Name** | Normal Probability Density Function |
| **Equation** | f(x) = 1/(σ√(2π)) × e^(−(x−μ)²/(2σ²)) |
| **Variables** | x: value; μ: mean; σ: standard deviation; π ≈ 3.14159; e ≈ 2.71828 |
| **Units** | Probability density |
| **Meaning** | Density of the normal distribution at point x |
| **Interpretation** | Bell-shaped curve symmetric around μ. Used in BSM for N'(d₁) |
| **Assumptions** | Normal distribution; known μ and σ |
| **Applications** | BSM model Greeks (N'(d₁)), statistical analysis |
| **Limitations** | Financial returns are not normally distributed (fat tails) |
| **Example** | N'(0) = 1/√(2π) ≈ 0.3989 (standard normal density at mean) |
| **Related Formulas** | FRM-007 Normal Distribution CDF, FRM-008 Z-Score |
| **Cross References** | MASTER_GLOSSARY.md GLS-631 Normal Distribution |
| **Knowledge Graph Tags** | Probability, Normal Distribution, Statistics |
| **AI Retrieval Keywords** | normal PDF, normal density, bell curve, Gaussian, N prime |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 3; CFA Institute |

---

### FRM-007 — Normal Distribution CDF

| Field | Value |
|-------|-------|
| **Name** | Cumulative Standard Normal Distribution |
| **Equation** | N(x) = (1/√(2π)) ∫_{−∞}^{x} e^(−t²/2) dt |
| **Variables** | x: z-score value; t: integration variable |
| **Units** | Probability [0, 1] |
| **Meaning** | Probability that a standard normal variable is ≤ x |
| **Interpretation** | N(d₁) and N(d₂) in BSM are cumulative normal probabilities |
| **Assumptions** | Standard normal distribution (μ=0, σ=1) |
| **Applications** | BSM pricing, probability calculations, confidence intervals |
| **Limitations** | No closed-form solution; must be approximated or computed numerically |
| **Example** | N(0) = 0.50; N(1) ≈ 0.8413; N(−1) ≈ 0.1587 |
| **Related Formulas** | FRM-006 Normal PDF, FRM-008 Z-Score, FRM-021 BSM Model |
| **Cross References** | MASTER_GLOSSARY.md GLS-631 Normal Distribution |
| **Knowledge Graph Tags** | Probability, Normal Distribution, BSM |
| **AI Retrieval Keywords** | normal CDF, cumulative normal, N(d1), N(d2), probability |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 3; Hull Ch. 13 |

---

### FRM-008 — Z-Score

| Field | Value |
|-------|-------|
| **Name** | Z-Score (Standardization) |
| **Equation** | z = (x − μ) / σ |
| **Variables** | x: observed value; μ: mean; σ: standard deviation |
| **Units** | Standard deviations (dimensionless) |
| **Meaning** | Number of standard deviations an observation is from the mean |
| **Interpretation** | z = 1: one σ above mean; z = −2: two σ below mean |
| **Assumptions** | Distribution has defined μ and σ |
| **Applications** | Outlier detection, confidence intervals, normalization |
| **Limitations** | Sensitive to non-normality |
| **Example** | Stock return = 3%, mean = 1%, σ = 2%; z = (3−1)/2 = 1.0 |
| **Related Formulas** | FRM-007 Normal CDF, FRM-003 Standard Deviation |
| **Knowledge Graph Tags** | Statistics, Normalization |
| **AI Retrieval Keywords** | z-score, standardization, normalization, standard score |
| **Difficulty** | Beginner |
| **Verification Source** | CFA Institute |

---

### FRM-009 — Log Return

| Field | Value |
|-------|-------|
| **Name** | Log Return (Continuously Compounded Return) |
| **Equation** | r_t = ln(S_t / S_{t−1}) |
| **Variables** | S_t: price at time t; S_{t−1}: price at time t−1 |
| **Units** | Decimal |
| **Meaning** | Continuously compounded return over a single period |
| **Interpretation** | Log returns are time-additive. Preferred for volatility calculations |
| **Assumptions** | Prices are positive |
| **Applications** | Volatility estimation, statistical analysis, BSM model |
| **Limitations** | Not intuitive for small returns (≈ simple return for small values) |
| **Example** | S_t = 105, S_{t−1} = 100; r = ln(105/100) = ln(1.05) ≈ 0.0488 (4.88%) |
| **Related Formulas** | FRM-010 Simple Return, FRM-081 Historical Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-202 Realized Volatility |
| **Knowledge Graph Tags** | Returns, Volatility, Statistics |
| **AI Retrieval Keywords** | log return, continuously compounded return, ln return |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 4; Hull Ch. 13 |

---

### FRM-010 — Simple Return

| Field | Value |
|-------|-------|
| **Name** | Simple Return (Discrete Return) |
| **Equation** | R_t = (S_t − S_{t−1}) / S_{t−1} = S_t/S_{t−1} − 1 |
| **Variables** | S_t: price at time t; S_{t−1}: price at time t−1 |
| **Units** | Decimal |
| **Meaning** | Percentage change in price over a single period |
| **Interpretation** | Intuitive measure of return. Not time-additive |
| **Assumptions** | No dividends or corporate actions in the period |
| **Applications** | Performance reporting, simple P&L calculations |
| **Limitations** | Not time-additive; asymmetric for large moves |
| **Example** | S_t = 105, S_{t−1} = 100; R = (105−100)/100 = 0.05 (5%) |
| **Related Formulas** | FRM-009 Log Return |
| **Knowledge Graph Tags** | Returns, Performance |
| **AI Retrieval Keywords** | simple return, discrete return, percentage return, P&L |
| **Difficulty** | Beginner |
| **Verification Source** | CFA Institute |

---

### FRM-011 — Sample Variance (Historical)

| Field | Value |
|-------|-------|
| **Name** | Sample Variance of Returns |
| **Equation** | s² = (1/(N−1)) × Σ(r_i − r̄)² |
| **Variables** | r_i: individual returns; r̄: mean return; N: number of observations |
| **Units** | Decimal squared |
| **Meaning** | Unbiased estimate of population variance from a sample |
| **Interpretation** | Measures dispersion of historical returns |
| **Assumptions** | Returns are independent and identically distributed |
| **Applications** | Historical volatility estimation, risk measurement |
| **Limitations** | Uses N−1 (Bessel's correction) for unbiasedness |
| **Example** | Returns: [0.02, −0.01, 0.03], r̄ = 0.0133; s² = [(0.0067)² + (−0.0233)² + (0.0167)²]/2 |
| **Related Formulas** | FRM-081 Historical Volatility, FRM-002 Variance |
| **Knowledge Graph Tags** | Statistics, Volatility, Variance |
| **AI Retrieval Keywords** | sample variance, historical variance, Bessel correction |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 4; CFA Institute |

---

### FRM-012 — Bayes' Theorem

| Field | Value |
|-------|-------|
| **Name** | Bayes' Theorem |
| **Equation** | P(A|B) = P(B|A) × P(A) / P(B) |
| **Variables** | P(A|B): probability of A given B; P(B|A): probability of B given A; P(A): prior probability of A; P(B): marginal probability of B |
| **Units** | Probability [0, 1] |
| **Meaning** | Updates probability estimates based on new evidence |
| **Interpretation** | Posterior = (Likelihood × Prior) / Evidence |
| **Assumptions** | P(B) > 0 |
| **Applications** | Bayesian updating of volatility forecasts, trade probability updates |
| **Limitations** | Requires specification of prior distribution |
| **Example** | P(market up) = 0.55; P(positive signal | market up) = 0.70; P(positive signal) = 0.60; P(market up | positive signal) = 0.70 × 0.55 / 0.60 = 0.642 |
| **Related Formulas** | FRM-001 Expected Value, FRM-634 Conditional Probability |
| **Knowledge Graph Tags** | Probability, Bayesian, Inference |
| **AI Retrieval Keywords** | Bayes theorem, conditional probability, posterior, prior, Bayesian updating |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

## 3. OPTIONS PRICING

---

### FRM-021 — Call Payoff at Expiry

| Field | Value |
|-------|-------|
| **Name** | Call Option Payoff |
| **Equation** | Payoff_call = max(0, S_T − K) |
| **Variables** | S_T: underlying price at expiry; K: strike price |
| **Units** | Currency per share/unit |
| **Meaning** | Value of a call option at expiration |
| **Interpretation** | Zero if S_T ≤ K; increases linearly with S_T above K |
| **Assumptions** | European exercise; no early exercise premium |
| **Applications** | Strategy payoff diagrams, P&L calculations |
| **Limitations** | Does not include premium paid (use profit formula for net) |
| **Example** | K = 24,000, S_T = 24,500; Payoff = max(0, 24500−24000) = ₹500 |
| **Related Formulas** | FRM-022 Put Payoff, FRM-023 Call Profit |
| **Cross References** | MASTER_GLOSSARY.md GLS-051 Call Option |
| **Knowledge Graph Tags** | Options, Payoff, Call |
| **AI Retrieval Keywords** | call payoff, call option value at expiry, max(0, S-K) |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 1; MAC Ch. 1 |

---

### FRM-022 — Put Payoff at Expiry

| Field | Value |
|-------|-------|
| **Name** | Put Option Payoff |
| **Equation** | Payoff_put = max(0, K − S_T) |
| **Variables** | S_T: underlying price at expiry; K: strike price |
| **Units** | Currency per share/unit |
| **Meaning** | Value of a put option at expiration |
| **Interpretation** | Zero if S_T ≥ K; increases linearly as S_T falls below K |
| **Assumptions** | European exercise; no early exercise premium |
| **Applications** | Strategy payoff diagrams, P&L calculations |
| **Limitations** | Does not include premium paid |
| **Example** | K = 24,000, S_T = 23,500; Payoff = max(0, 24000−23500) = ₹500 |
| **Related Formulas** | FRM-021 Call Payoff, FRM-024 Put Profit |
| **Cross References** | MASTER_GLOSSARY.md GLS-052 Put Option |
| **Knowledge Graph Tags** | Options, Payoff, Put |
| **AI Retrieval Keywords** | put payoff, put option value at expiry, max(0, K-S) |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 1; MAC Ch. 1 |

---

### FRM-023 — Call Profit

| Field | Value |
|-------|-------|
| **Name** | Call Option Profit (Long Call) |
| **Equation** | Profit_call = max(0, S_T − K) − C_0 |
| **Variables** | S_T: underlying at expiry; K: strike; C_0: call premium paid |
| **Units** | Currency per share/unit |
| **Meaning** | Net profit of a long call position at expiry |
| **Interpretation** | Maximum loss = C_0 (premium). Breakeven = K + C_0 |
| **Assumptions** | Held to expiry; no early exercise |
| **Applications** | Strategy evaluation, risk/reward analysis |
| **Limitations** | Does not include transaction costs or financing |
| **Example** | K = 24,000, C_0 = ₹150, S_T = 24,500; Profit = 500 − 150 = ₹350 |
| **Related Formulas** | FRM-021 Call Payoff, FRM-024 Put Profit |
| **Knowledge Graph Tags** | Options, P&L, Call |
| **AI Retrieval Keywords** | call profit, long call P&L, option profit at expiry |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 2; MAC Ch. 1 |

---

### FRM-024 — Put Profit

| Field | Value |
|-------|-------|
| **Name** | Put Option Profit (Long Put) |
| **Equation** | Profit_put = max(0, K − S_T) − P_0 |
| **Variables** | S_T: underlying at expiry; K: strike; P_0: put premium paid |
| **Units** | Currency per share/unit |
| **Meaning** | Net profit of a long put position at expiry |
| **Interpretation** | Maximum loss = P_0 (premium). Breakeven = K − P_0 |
| **Assumptions** | Held to expiry; no early exercise |
| **Applications** | Strategy evaluation, risk/reward analysis |
| **Limitations** | Does not include transaction costs |
| **Example** | K = 24,000, P_0 = ₹120, S_T = 23,500; Profit = 500 − 120 = ₹380 |
| **Related Formulas** | FRM-022 Put Payoff, FRM-023 Call Profit |
| **Knowledge Graph Tags** | Options, P&L, Put |
| **AI Retrieval Keywords** | put profit, long put P&L, option profit at expiry |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 2; MAC Ch. 1 |

---

### FRM-025 — Intrinsic Value

| Field | Value |
|-------|-------|
| **Name** | Option Intrinsic Value |
| **Equation** | IV_call = max(0, S − K); IV_put = max(0, K − S) |
| **Variables** | S: current underlying price; K: strike price |
| **Units** | Currency per share/unit |
| **Meaning** | Value of option if exercised immediately |
| **Interpretation** | Only ITM options have intrinsic value. ATM and OTM have zero |
| **Assumptions** | Current market prices; no transaction costs |
| **Applications** | Premium decomposition, early exercise decisions |
| **Limitations** | Does not include time value |
| **Example** | S = 24,200, K = 24,000; IV_call = 200; IV_put = 0 |
| **Related Formulas** | FRM-026 Time Value, FRM-027 Option Premium Decomposition |
| **Cross References** | MASTER_GLOSSARY.md GLS-009 Intrinsic Value |
| **Knowledge Graph Tags** | Options, Premium, Intrinsic Value |
| **AI Retrieval Keywords** | intrinsic value, IV, option value if exercised, moneyness value |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 1; MAC Ch. 1 |

---

### FRM-026 — Time Value

| Field | Value |
|-------|-------|
| **Name** | Option Time Value |
| **Equation** | TV = Option Premium − Intrinsic Value |
| **Variables** | Option Premium: market price; Intrinsic Value: from FRM-025 |
| **Units** | Currency per share/unit |
| **Meaning** | Portion of premium attributable to time remaining and volatility |
| **Interpretation** | Highest for ATM options. Decays as expiry approaches (theta) |
| **Assumptions** | Premium > Intrinsic Value (true for all options with time remaining) |
| **Applications** | Premium decomposition, strategy selection |
| **Limitations** | Can be negative for deep ITM American options near expiry |
| **Example** | Call premium = ₹250, S = 24,200, K = 24,000; IV = 200; TV = 250 − 200 = ₹50 |
| **Related Formulas** | FRM-025 Intrinsic Value, FRM-027 Premium Decomposition |
| **Cross References** | MASTER_GLOSSARY.md GLS-011 Time Value |
| **Knowledge Graph Tags** | Options, Premium, Time Value |
| **AI Retrieval Keywords** | time value, extrinsic value, time premium, theta |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 1; MAC Ch. 1 |

---

### FRM-027 — Option Premium Decomposition

| Field | Value |
|-------|-------|
| **Name** | Option Premium Decomposition |
| **Equation** | Option Premium = Intrinsic Value + Time Value |
| **Variables** | Intrinsic Value: from FRM-025; Time Value: from FRM-026 |
| **Units** | Currency per share/unit |
| **Meaning** | Total option price is sum of intrinsic and time components |
| **Interpretation** | Fundamental decomposition of option price |
| **Assumptions** | Market price reflects both components |
| **Applications** | Premium analysis, strategy evaluation |
| **Limitations** | Time value includes volatility value, pure time value, and other factors |
| **Example** | NIFTY 24000 Call: Premium = ₹250 = ₹200 (IV) + ₹50 (TV) |
| **Related Formulas** | FRM-025 Intrinsic Value, FRM-026 Time Value |
| **Cross References** | MASTER_GLOSSARY.md GLS-012 Option Premium |
| **Knowledge Graph Tags** | Options, Premium |
| **AI Retrieval Keywords** | premium decomposition, option price components, intrinsic + time |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 1; MAC Ch. 1 |

---

### FRM-028 — Put-Call Parity (European)

| Field | Value |
|-------|-------|
| **Name** | Put-Call Parity |
| **Equation** | C + Ke^(−rT) = P + S (non-dividend); C + Ke^(−rT) = P + S − PV(Div) (with dividends) |
| **Variables** | C: call price; P: put price; K: strike; S: spot; r: risk-free rate; T: time to expiry; PV(Div): present value of dividends |
| **Units** | Currency units |
| **Meaning** | Fundamental no-arbitrage relationship between call and put prices |
| **Interpretation** | Violations create arbitrage opportunities (conversion/reversal) |
| **Assumptions** | European options; no transaction costs; same K and T |
| **Applications** | Arbitrage detection, synthetic position construction, model validation |
| **Limitations** | Only holds exactly for European options; dividends complicate |
| **Example** | S = 24,200, K = 24,000, r = 6%, T = 0.5; C = ₹500, P = ₹180; Check: 500 + 24000e^(−0.06×0.5) = 500 + 23288 = 23788; P + S = 180 + 24200 = 24380; Difference = 592 (arbitrage if > transaction costs) |
| **Related Formulas** | FRM-029 Forward Pricing, FRM-030 Synthetic Long Stock |
| **Cross References** | MASTER_GLOSSARY.md GLS-053 Put-Call Parity |
| **Knowledge Graph Tags** | Options, Arbitrage, Parity |
| **AI Retrieval Keywords** | put-call parity, PCP, conversion, reversal, synthetic, no-arbitrage |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 3, 11; SOTP Ch. 3; Hull Ch. 9 |

---

### FRM-029 — Forward Price

| Field | Value |
|-------|-------|
| **Name** | Forward Price (Cost of Carry) |
| **Equation** | F = Se^((r−q)T) (with continuous dividend yield); F = Se^(rT) (non-dividend); F = (S − PV(Div))e^(rT) (with discrete dividends) |
| **Variables** | S: spot; r: risk-free rate; q: dividend yield; T: time to expiry; PV(Div): present value of dividends |
| **Units** | Currency units |
| **Meaning** | Theoretical price for future delivery |
| **Interpretation** | F > S: contango (positive carry). F < S: backwardation (negative carry) |
| **Assumptions** | No transaction costs; continuous compounding |
| **Applications** | Option pricing (forward is underlying for BSM), arbitrage |
| **Limitations** | Actual futures prices may differ due to supply/demand |
| **Example** | S = 24,200, r = 6%, q = 1.5%, T = 0.5; F = 24200 × e^((0.06−0.015)×0.5) = 24200 × e^(0.0225) = 24200 × 1.0228 = ₹24,751 |
| **Related Formulas** | FRM-028 Put-Call Parity, FRM-171 Cost of Carry |
| **Cross References** | MASTER_GLOSSARY.md GLS-003 Forward Price |
| **Knowledge Graph Tags** | Pricing, Forward, Futures |
| **AI Retrieval Keywords** | forward price, cost of carry, contango, backwardation, fair value |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 3; SOTP Ch. 4; Hull Ch. 5 |

---

### FRM-030 — Synthetic Long Stock

| Field | Value |
|-------|-------|
| **Name** | Synthetic Long Stock |
| **Equation** | Synthetic Long = Long Call + Short Put (same K, same T) |
| **Variables** | Long Call: buy call; Short Put: sell put; K: strike; T: expiry |
| **Units** | Position |
| **Meaning** | Replicates the payoff of a long stock position using options |
| **Interpretation** | Delta ≈ +1. Profit/loss similar to owning 100 shares |
| **Assumptions** | Put-call parity holds; European options |
| **Applications** | Leveraged exposure, tax management, arbitrage |
| **Limitations** | Has theta and vega exposure unlike actual stock |
| **Example** | Buy 24000 Call + Sell 24000 Put = Synthetic Long NIFTY |
| **Related Formulas** | FRM-028 Put-Call Parity, FRM-031 Synthetic Short Stock |
| **Cross References** | MASTER_GLOSSARY.md GLS-086 Synthetic Long Stock |
| **Knowledge Graph Tags** | Options, Synthetic, Arbitrage |
| **AI Retrieval Keywords** | synthetic long stock, synthetic long, call + short put |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 11; MAC Ch. 21 |

---

### FRM-031 — Synthetic Short Stock

| Field | Value |
|-------|-------|
| **Name** | Synthetic Short Stock |
| **Equation** | Synthetic Short = Short Call + Long Put (same K, same T) |
| **Variables** | Short Call: sell call; Long Put: buy put; K: strike; T: expiry |
| **Units** | Position |
| **Meaning** | Replicates the payoff of a short stock position using options |
| **Interpretation** | Delta ≈ −1. Profit/loss similar to shorting 100 shares |
| **Assumptions** | Put-call parity holds; European options |
| **Applications** | Short exposure without borrowing shares, arbitrage |
| **Limitations** | Has theta and vega exposure unlike actual short stock |
| **Example** | Sell 24000 Call + Buy 24000 Put = Synthetic Short NIFTY |
| **Related Formulas** | FRM-028 Put-Call Parity, FRM-030 Synthetic Long Stock |
| **Cross References** | MASTER_GLOSSARY.md GLS-087 Synthetic Short Stock |
| **Knowledge Graph Tags** | Options, Synthetic, Arbitrage |
| **AI Retrieval Keywords** | synthetic short stock, synthetic short, short call + long put |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 11; MAC Ch. 21 |

---

### FRM-032 — Option Pricing Lower Bound (Call)

| Field | Value |
|-------|-------|
| **Name** | Call Option Lower Bound |
| **Equation** | C ≥ max(0, S − Ke^(−rT)) |
| **Variables** | C: call price; S: spot; K: strike; r: risk-free rate; T: time to expiry |
| **Units** | Currency units |
| **Meaning** | Minimum price of a call option under no-arbitrage |
| **Interpretation** | Call cannot be worth less than its discounted intrinsic value |
| **Assumptions** | European option; no-arbitrage |
| **Applications** | Arbitrage detection, model validation |
| **Limitations** | American calls may have higher lower bound due to early exercise |
| **Example** | S = 24,200, K = 24,000, r = 6%, T = 0.5; Lower bound = max(0, 24200 − 24000e^(−0.03)) = max(0, 24200 − 23288) = ₹912 |
| **Related Formulas** | FRM-033 Put Lower Bound, FRM-028 Put-Call Parity |
| **Cross References** | MASTER_GLOSSARY.md GLS-092 Option Pricing Bounds |
| **Knowledge Graph Tags** | Options, Pricing, Bounds |
| **AI Retrieval Keywords** | call lower bound, option pricing bound, no-arbitrage bound |
| **Difficulty** | Intermediate |
| **Verification Source** | SOTP Ch. 3; Hull Ch. 9 |

---

### FRM-033 — Option Pricing Lower Bound (Put)

| Field | Value |
|-------|-------|
| **Name** | Put Option Lower Bound |
| **Equation** | P ≥ max(0, Ke^(−rT) − S) |
| **Variables** | P: put price; S: spot; K: strike; r: risk-free rate; T: time to expiry |
| **Units** | Currency units |
| **Meaning** | Minimum price of a put option under no-arbitrage |
| **Interpretation** | Put cannot be worth less than its discounted intrinsic value |
| **Assumptions** | European option; no-arbitrage |
| **Applications** | Arbitrage detection, model validation |
| **Limitations** | American puts may have higher lower bound |
| **Example** | S = 24,000, K = 24,200, r = 6%, T = 0.5; Lower bound = max(0, 24200e^(−0.03) − 24000) = max(0, 23488 − 24000) = 0 |
| **Related Formulas** | FRM-032 Call Lower Bound, FRM-028 Put-Call Parity |
| **Cross References** | MASTER_GLOSSARY.md GLS-092 Option Pricing Bounds |
| **Knowledge Graph Tags** | Options, Pricing, Bounds |
| **AI Retrieval Keywords** | put lower bound, option pricing bound, no-arbitrage bound |
| **Difficulty** | Intermediate |
| **Verification Source** | SOTP Ch. 3; Hull Ch. 9 |

---

### FRM-034 — Black-Scholes-Merton Model (Call)

| Field | Value |
|-------|-------|
| **Name** | Black-Scholes-Merton Call Pricing |
| **Equation** | C = Se^(−qT)N(d₁) − Ke^(−rT)N(d₂) |
| **Variables** | d₁ = [ln(S/K) + (r − q + σ²/2)T] / (σ√T); d₂ = d₁ − σ√T; N(·): cumulative standard normal |
| **Units** | Currency units |
| **Meaning** | Theoretical price of a European call option |
| **Interpretation** | Present value of expected payoff under risk-neutral measure |
| **Assumptions** | Constant volatility, constant rates, continuous hedging, no transaction costs, lognormal returns, European exercise |
| **Applications** | Option pricing, implied volatility extraction, Greeks derivation |
| **Limitations** | Assumptions violated in real markets; used as a translation tool (IV) |
| **Example** | S = 24,200, K = 24,000, T = 0.5, σ = 0.20, r = 0.06, q = 0.015; d₁ = [ln(24200/24000) + (0.06−0.015+0.04/2)×0.5] / (0.20×√0.5) = [0.0083 + 0.0325] / 0.1414 = 0.288; d₂ = 0.288 − 0.1414 = 0.147; N(d₁) ≈ 0.613; N(d₂) ≈ 0.558; C = 24200e^(−0.0075)×0.613 − 24000e^(−0.03)×0.558 = 14720 − 12995 = ₹1,725 |
| **Related Formulas** | FRM-035 BSM Put, FRM-051 Delta, FRM-052 Gamma, FRM-053 Vega |
| **Cross References** | MASTER_GLOSSARY.md GLS-054 BSM Model |
| **Knowledge Graph Tags** | Options, Pricing, BSM, Black-Scholes |
| **AI Retrieval Keywords** | Black-Scholes, BSM, call pricing, option pricing model, N(d1), N(d2) |
| **Difficulty** | Advanced |
| **Verification Source** | NAT Ch. 3; SOTP Ch. 4, 5; SVT Ch. 1; Hull Ch. 13 |

---

### FRM-035 — Black-Scholes-Merton Model (Put)

| Field | Value |
|-------|-------|
| **Name** | Black-Scholes-Merton Put Pricing |
| **Equation** | P = Ke^(−rT)N(−d₂) − Se^(−qT)N(−d₁) |
| **Variables** | d₁ = [ln(S/K) + (r − q + σ²/2)T] / (σ√T); d₂ = d₁ − σ√T |
| **Units** | Currency units |
| **Meaning** | Theoretical price of a European put option |
| **Interpretation** | Derived from put-call parity applied to BSM call |
| **Assumptions** | Same as BSM call |
| **Applications** | Put pricing, implied volatility extraction |
| **Limitations** | Same as BSM call |
| **Example** | Using same parameters as FRM-034: N(−d₁) = 1 − 0.613 = 0.387; N(−d₂) = 1 − 0.558 = 0.442; P = 24000e^(−0.03)×0.442 − 24200e^(−0.0075)×0.387 = 10290 − 9295 = ₹995 |
| **Related Formulas** | FRM-034 BSM Call, FRM-028 Put-Call Parity |
| **Cross References** | MASTER_GLOSSARY.md GLS-054 BSM Model |
| **Knowledge Graph Tags** | Options, Pricing, BSM |
| **AI Retrieval Keywords** | Black-Scholes put, BSM put, put pricing, N(-d1), N(-d2) |
| **Difficulty** | Advanced |
| **Verification Source** | NAT Ch. 3; SOTP Ch. 4, 5; Hull Ch. 13 |

---

### FRM-036 — Black Model (Futures Options)

| Field | Value |
|-------|-------|
| **Name** | Black Model for Futures Options |
| **Equation** | C = e^(−rT)[FN(d₁) − KN(d₂)]; P = e^(−rT)[KN(−d₂) − FN(−d₁)] |
| **Variables** | d₁ = [ln(F/K) + (σ²/2)T] / (σ√T); d₂ = d₁ − σ√T; F: futures price |
| **Units** | Currency units |
| **Meaning** | Pricing model for European options on futures |
| **Interpretation** | BSM adapted for futures by setting cost of carry = 0 (dividend yield = r) |
| **Assumptions** | Same as BSM; futures price follows lognormal process |
| **Applications** | Futures options pricing (commodities, currencies, interest rates) |
| **Limitations** | Same as BSM |
| **Example** | F = 24,200, K = 24,000, T = 0.5, σ = 0.20, r = 0.06; d₁ = [ln(24200/24000) + 0.04/2×0.5] / 0.1414 = [0.0083 + 0.01] / 0.1414 = 0.129; d₂ = 0.129 − 0.1414 = −0.012 |
| **Related Formulas** | FRM-034 BSM Call, FRM-029 Forward Price |
| **Cross References** | MASTER_GLOSSARY.md GLS-030 Futures Option |
| **Knowledge Graph Tags** | Options, Pricing, Futures, Black Model |
| **AI Retrieval Keywords** | Black model, futures option pricing, Black-76, options on futures |
| **Difficulty** | Advanced |
| **Verification Source** | NAT Ch. 15; Hull Ch. 15 |

---

### FRM-037 — Straddle Payoff

| Field | Value |
|-------|-------|
| **Name** | Long Straddle Payoff |
| **Equation** | Payoff_straddle = max(0, S_T − K) + max(0, K − S_T) = |S_T − K| |
| **Variables** | S_T: underlying at expiry; K: strike price |
| **Units** | Currency units |
| **Meaning** | Payoff of a long straddle (long call + long put, same K, same T) |
| **Interpretation** | Profits from large moves in either direction. Payoff = absolute deviation from strike |
| **Assumptions** | Held to expiry |
| **Applications** | Volatility trading, event trading |
| **Limitations** | Does not include premium cost |
| **Example** | K = 24,000, S_T = 24,500; Payoff = |24500−24000| = ₹500 |
| **Related Formulas** | FRM-021 Call Payoff, FRM-022 Put Payoff |
| **Cross References** | MASTER_GLOSSARY.md GLS-076 Straddle |
| **Knowledge Graph Tags** | Options, Strategy, Straddle |
| **AI Retrieval Keywords** | straddle payoff, long straddle, absolute deviation, volatility strategy |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 8; MAC Ch. 20 |

---

### FRM-038 — Strangle Payoff

| Field | Value |
|-------|-------|
| **Name** | Long Strangle Payoff |
| **Equation** | Payoff_strangle = max(0, S_T − K_C) + max(0, K_P − S_T) |
| **Variables** | S_T: underlying at expiry; K_C: call strike (higher); K_P: put strike (lower) |
| **Units** | Currency units |
| **Meaning** | Payoff of a long strangle (long OTM call + long OTM put) |
| **Interpretation** | Profits from large moves. Wider break-even than straddle but cheaper |
| **Assumptions** | Held to expiry; K_P < K_C |
| **Applications** | Volatility trading, event trading with lower premium cost |
| **Limitations** | Requires larger move to profit than straddle |
| **Example** | K_P = 23,800, K_C = 24,200, S_T = 24,500; Payoff = max(0, 24500−24200) + max(0, 23800−24500) = 300 + 0 = ₹300 |
| **Related Formulas** | FRM-037 Straddle Payoff |
| **Cross References** | MASTER_GLOSSARY.md GLS-077 Strangle |
| **Knowledge Graph Tags** | Options, Strategy, Strangle |
| **AI Retrieval Keywords** | strangle payoff, long strangle, OTM call + OTM put |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 8; MAC Ch. 23 |

---

### FRM-039 — Bull Call Spread Payoff

| Field | Value |
|-------|-------|
| **Name** | Bull Call Spread Payoff |
| **Equation** | Payoff = max(0, S_T − K₁) − max(0, S_T − K₂); where K₁ < K₂ |
| **Variables** | S_T: underlying at expiry; K₁: lower strike (long); K₂: higher strike (short) |
| **Units** | Currency units |
| **Meaning** | Payoff of a bull call spread (long lower call + short higher call) |
| **Interpretation** | Max profit = K₂ − K₁ − net debit. Max loss = net debit. Breakeven = K₁ + net debit |
| **Assumptions** | Held to expiry; same expiry for both legs |
| **Applications** | Bullish directional trading with defined risk |
| **Limitations** | Capped upside |
| **Example** | K₁ = 24,000, K₂ = 24,500, S_T = 24,300; Payoff = max(0, 24300−24000) − max(0, 24300−24500) = 300 − 0 = ₹300 |
| **Related Formulas** | FRM-021 Call Payoff |
| **Cross References** | MASTER_GLOSSARY.md GLS-070 Vertical Spread |
| **Knowledge Graph Tags** | Options, Strategy, Spread |
| **AI Retrieval Keywords** | bull call spread, vertical spread, debit spread, call spread |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 10; MAC Ch. 7 |

---

### FRM-040 — Bear Put Spread Payoff

| Field | Value |
|-------|-------|
| **Name** | Bear Put Spread Payoff |
| **Equation** | Payoff = max(0, K₂ − S_T) − max(0, K₁ − S_T); where K₁ < K₂ |
| **Variables** | S_T: underlying at expiry; K₁: lower strike (short); K₂: higher strike (long) |
| **Units** | Currency units |
| **Meaning** | Payoff of a bear put spread (long higher put + short lower put) |
| **Interpretation** | Max profit = K₂ − K₁ − net debit. Max loss = net debit. Breakeven = K₂ − net debit |
| **Assumptions** | Held to expiry; same expiry for both legs |
| **Applications** | Bearish directional trading with defined risk |
| **Limitations** | Capped profit |
| **Example** | K₁ = 24,000, K₂ = 24,500, S_T = 23,800; Payoff = max(0, 24500−23800) − max(0, 24000−23800) = 700 − 200 = ₹500 |
| **Related Formulas** | FRM-022 Put Payoff |
| **Cross References** | MASTER_GLOSSARY.md GLS-070 Vertical Spread |
| **Knowledge Graph Tags** | Options, Strategy, Spread |
| **AI Retrieval Keywords** | bear put spread, vertical spread, debit spread, put spread |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 10; MAC Ch. 8 |

---

## 4. GREEKS

---

### FRM-051 — Delta (Call)

| Field | Value |
|-------|-------|
| **Name** | Call Option Delta |
| **Equation** | Δ_call = ∂C/∂S = e^(−qT) × N(d₁) |
| **Variables** | C: call price; S: spot; q: dividend yield; T: time to expiry; N(d₁): cumulative normal at d₁ |
| **Units** | Dimensionless [0, +1] |
| **Meaning** | Sensitivity of call price to a 1-unit change in underlying |
| **Interpretation** | ATM Δ ≈ 0.50. ITM Δ → 1. OTM Δ → 0. Used as hedge ratio |
| **Assumptions** | BSM model assumptions |
| **Applications** | Directional exposure measurement, delta hedging, position sizing |
| **Limitations** | Local measure; changes with S (gamma), σ (vanna), T (charm) |
| **Example** | d₁ = 0.288, N(0.288) ≈ 0.613, q = 0.015, T = 0.5; Δ = e^(−0.0075) × 0.613 = 0.608 |
| **Related Formulas** | FRM-052 Gamma, FRM-057 Vanna, FRM-058 Charm |
| **Cross References** | MASTER_GLOSSARY.md GLS-151 Delta |
| **Knowledge Graph Tags** | Greeks, Delta, Risk |
| **AI Retrieval Keywords** | delta, call delta, hedge ratio, directional sensitivity, N(d1) |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |

---

### FRM-052 — Delta (Put)

| Field | Value |
|-------|-------|
| **Name** | Put Option Delta |
| **Equation** | Δ_put = ∂P/∂S = e^(−qT) × (N(d₁) − 1) = −e^(−qT) × N(−d₁) |
| **Variables** | P: put price; S: spot; q: dividend yield; T: time to expiry; N(·): cumulative normal |
| **Units** | Dimensionless [−1, 0] |
| **Meaning** | Sensitivity of put price to a 1-unit change in underlying |
| **Interpretation** | ATM Δ ≈ −0.50. ITM Δ → −1. OTM Δ → 0 |
| **Assumptions** | BSM model assumptions |
| **Applications** | Directional exposure measurement, delta hedging |
| **Limitations** | Local measure |
| **Example** | d₁ = 0.288, N(0.288) ≈ 0.613, q = 0.015, T = 0.5; Δ = e^(−0.0075) × (0.613 − 1) = 0.993 × (−0.387) = −0.384 |
| **Related Formulas** | FRM-051 Call Delta, FRM-052 Gamma |
| **Cross References** | MASTER_GLOSSARY.md GLS-151 Delta |
| **Knowledge Graph Tags** | Greeks, Delta, Risk |
| **AI Retrieval Keywords** | put delta, delta put, N(d1)-1, -N(-d1) |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |

---

### FRM-053 — Gamma

| Field | Value |
|-------|-------|
| **Name** | Gamma |
| **Equation** | Γ = ∂²V/∂S² = e^(−qT) × N'(d₁) / (Sσ√T) |
| **Variables** | N'(d₁) = e^(−d₁²/2) / √(2π): standard normal PDF; S: spot; σ: volatility; T: time to expiry |
| **Units** | Change in delta per 1-unit change in underlying (1/Currency) |
| **Meaning** | Second derivative of option value with respect to underlying price |
| **Interpretation** | Measures convexity. Highest for ATM options. Increases near expiry |
| **Assumptions** | BSM model assumptions |
| **Applications** | Delta hedging frequency, gamma scalping, convexity risk management |
| **Limitations** | Changes rapidly near expiry for ATM options |
| **Example** | d₁ = 0.288, N'(0.288) = e^(−0.0415)/2.5066 = 0.959/2.5066 = 0.383; S = 24200, σ = 0.20, T = 0.5; Γ = e^(−0.0075) × 0.383 / (24200 × 0.20 × √0.5) = 0.380 / (24200 × 0.1414) = 0.380 / 3422 = 0.000111 |
| **Related Formulas** | FRM-051 Delta, FRM-059 Speed, FRM-060 Zomma |
| **Cross References** | MASTER_GLOSSARY.md GLS-152 Gamma |
| **Knowledge Graph Tags** | Greeks, Gamma, Convexity |
| **AI Retrieval Keywords** | gamma, convexity, second derivative, N'(d1), gamma scalping |
| **Difficulty** | Advanced |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |

---

### FRM-054 — Vega

| Field | Value |
|-------|-------|
| **Name** | Vega |
| **Equation** | ν = ∂V/∂σ = S√T × e^(−qT) × N'(d₁) |
| **Variables** | S: spot; T: time to expiry; q: dividend yield; N'(d₁): standard normal PDF |
| **Units** | Change in option price per 1% change in volatility (Currency per vol point) |
| **Meaning** | Sensitivity of option price to a 1% change in implied volatility |
| **Interpretation** | Highest for ATM options. Increases with T. Long options have +ve vega |
| **Assumptions** | BSM model assumptions |
| **Applications** | Volatility exposure measurement, volatility trade sizing |
| **Limitations** | Vega changes with volatility itself (vomma) |
| **Example** | S = 24200, T = 0.5, N'(d₁) = 0.383, q = 0.015; ν = 24200 × √0.5 × e^(−0.0075) × 0.383 = 24200 × 0.707 × 0.993 × 0.383 = 24200 × 0.269 = ₹6,510 per 1% vol change |
| **Related Formulas** | FRM-061 Vomma, FRM-062 Ultima, FRM-154 Vega-Gamma Relationship |
| **Cross References** | MASTER_GLOSSARY.md GLS-153 Vega |
| **Knowledge Graph Tags** | Greeks, Vega, Volatility |
| **AI Retrieval Keywords** | vega, volatility sensitivity, N'(d1), vega exposure, vol risk |
| **Difficulty** | Advanced |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |

---

### FRM-055 — Theta

| Field | Value |
|-------|-------|
| **Name** | Theta (Time Decay) |
| **Equation** | θ_call = −[Sσe^(−qT)N'(d₁)]/(2√T) − qSe^(−qT)N(d₁) + rKe^(−rT)N(d₂); θ_put = −[Sσe^(−qT)N'(d₁)]/(2√T) + qSe^(−qT)N(−d₁) − rKe^(−rT)N(−d₂) |
| **Variables** | S: spot; σ: volatility; T: time; q: dividend yield; r: risk-free rate; K: strike; N(·): cumulative normal; N'(·): normal PDF |
| **Units** | Change in option price per unit time (typically per day) |
| **Meaning** | Rate of time decay of option price |
| **Interpretation** | Usually negative for long options. ATM options have highest absolute theta. Decay accelerates near expiry |
| **Assumptions** | BSM model assumptions |
| **Applications** | Time decay management, premium selling strategies |
| **Limitations** | Theta is not constant; changes with S, σ, and T |
| **Example** | Using parameters from FRM-034: θ_call ≈ −₹12 per day (annual theta / 365) |
| **Related Formulas** | FRM-053 Gamma, FRM-167 Delta-Hedged P&L |
| **Cross References** | MASTER_GLOSSARY.md GLS-155 Theta |
| **Knowledge Graph Tags** | Greeks, Theta, Time Decay |
| **AI Retrieval Keywords** | theta, time decay, time value decay, theta decay, daily decay |
| **Difficulty** | Advanced |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |

---

### FRM-056 — Rho

| Field | Value |
|-------|-------|
| **Name** | Rho |
| **Equation** | ρ_call = ∂C/∂r = KTe^(−rT)N(d₂); ρ_put = ∂P/∂r = −KTe^(−rT)N(−d₂) |
| **Variables** | K: strike; T: time to expiry; r: risk-free rate; N(·): cumulative normal |
| **Units** | Change in option price per 1% change in interest rate |
| **Meaning** | Sensitivity of option price to changes in interest rates |
| **Interpretation** | Positive for calls (higher rates → higher call prices). Negative for puts. Small for short-dated options |
| **Assumptions** | BSM model assumptions |
| **Applications** | Long-dated option pricing, interest rate derivatives |
| **Limitations** | Least important Greek for most equity/index options |
| **Example** | K = 24000, T = 0.5, r = 0.06, N(d₂) = 0.558; ρ_call = 24000 × 0.5 × e^(−0.03) × 0.558 = 12000 × 0.970 × 0.558 = ₹6,495 per 1% rate change |
| **Related Formulas** | FRM-034 BSM Call, FRM-035 BSM Put |
| **Cross References** | MASTER_GLOSSARY.md GLS-156 Rho |
| **Knowledge Graph Tags** | Greeks, Rho, Interest Rate |
| **AI Retrieval Keywords** | rho, interest rate sensitivity, rho call, rho put |
| **Difficulty** | Advanced |
| **Verification Source** | NAT Ch. 6; SOTP Ch. 5; Hull Ch. 17 |

---

### FRM-057 — Vanna

| Field | Value |
|-------|-------|
| **Name** | Vanna (Delta-Vega Cross Greek) |
| **Equation** | Vanna = ∂Δ/∂σ = ∂ν/∂S = −e^(−qT) × N'(d₁) × d₂ / σ |
| **Variables** | N'(d₁): standard normal PDF; d₂ = d₁ − σ√T; σ: volatility; q: dividend yield; T: time |
| **Units** | Change in delta per 1% vol change (or change in vega per 1-unit S change) |
| **Meaning** | Sensitivity of delta to changes in implied volatility |
| **Interpretation** | Positive for OTM calls and ITM puts. Negative for ITM calls and OTM puts. Zero for ATM |
| **Assumptions** | BSM model assumptions |
| **Applications** | Skew trading, dynamic hedging, volatility surface management |
| **Limitations** | Second-order effect; often ignored by retail traders |
| **Example** | d₁ = 0.288, d₂ = 0.147, N'(d₁) = 0.383, σ = 0.20; Vanna = −e^(−0.0075) × 0.383 × 0.147 / 0.20 = −0.993 × 0.383 × 0.735 = −0.279 |
| **Related Formulas** | FRM-051 Delta, FRM-054 Vega, FRM-058 Charm |
| **Cross References** | MASTER_GLOSSARY.md GLS-157 Vanna |
| **Knowledge Graph Tags** | Greeks, Vanna, Cross-Greek |
| **AI Retrieval Keywords** | vanna, delta-vol sensitivity, cross-greek, skew risk |
| **Difficulty** | Advanced |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1; Hull Ch. 17 |

---

### FRM-058 — Charm

| Field | Value |
|-------|-------|
| **Name** | Charm (Delta Decay) |
| **Equation** | Charm = ∂Δ/∂T = −e^(−qT) × N'(d₁) × [2(r − q)T − d₂σ√T] / (2Tσ√T) |
| **Variables** | N'(d₁): standard normal PDF; d₂ = d₁ − σ√T; r: risk-free rate; q: dividend yield; σ: volatility; T: time |
| **Units** | Change in delta per unit time |
| **Meaning** | Sensitivity of delta to the passage of time |
| **Interpretation** | Positive for OTM calls and ITM puts. Negative for ITM calls and OTM puts |
| **Assumptions** | BSM model assumptions |
| **Applications** | Position management over time, calendar spread analysis |
| **Limitations** | Second-order effect |
| **Related Formulas** | FRM-051 Delta, FRM-055 Theta, FRM-057 Vanna |
| **Cross References** | MASTER_GLOSSARY.md GLS-158 Charm |
| **Knowledge Graph Tags** | Greeks, Charm, Time |
| **AI Retrieval Keywords** | charm, delta decay, delta time sensitivity, charm Greek |
| **Difficulty** | Advanced |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |

---

### FRM-059 — Speed

| Field | Value |
|-------|-------|
| **Name** | Speed (Gamma Rate) |
| **Equation** | Speed = ∂Γ/∂S = −e^(−qT) × N'(d₁) / (S²σ√T) × [d₁/(σ√T) + 1] |
| **Variables** | N'(d₁): standard normal PDF; S: spot; σ: volatility; T: time; d₁: BSM parameter |
| **Units** | Change in gamma per 1-unit change in underlying |
| **Meaning** | Third derivative of option value with respect to underlying price |
| **Interpretation** | Positive for OTM calls and ITM puts. Negative for ITM calls and OTM puts. Zero for ATM |
| **Assumptions** | BSM model assumptions |
| **Applications** | Advanced gamma management, near-expiry position analysis |
| **Limitations** | Third-order effect; negligible for most traders |
| **Related Formulas** | FRM-053 Gamma, FRM-060 Zomma |
| **Cross References** | MASTER_GLOSSARY.md GLS-159 Speed |
| **Knowledge Graph Tags** | Greeks, Speed, Third-Order |
| **AI Retrieval Keywords** | speed, gamma rate, third derivative, gamma change |
| **Difficulty** | Expert |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |

---

### FRM-060 — Zomma

| Field | Value |
|-------|-------|
| **Name** | Zomma (Gamma-Vol Sensitivity) |
| **Equation** | Zomma = ∂Γ/∂σ = e^(−qT) × N'(d₁) × [d₁d₂ − 1] / (Sσ²√T) |
| **Variables** | N'(d₁): standard normal PDF; d₁, d₂: BSM parameters; S: spot; σ: volatility; T: time |
| **Units** | Change in gamma per 1% change in volatility |
| **Meaning** | Sensitivity of gamma to changes in implied volatility |
| **Interpretation** | Positive for ATM options. Negative for deep ITM/OTM |
| **Assumptions** | BSM model assumptions |
| **Applications** | Volatility regime management, gamma exposure forecasting |
| **Limitations** | Third-order effect |
| **Related Formulas** | FRM-053 Gamma, FRM-054 Vega, FRM-059 Speed |
| **Cross References** | MASTER_GLOSSARY.md GLS-160 Zomma |
| **Knowledge Graph Tags** | Greeks, Zomma, Third-Order |
| **AI Retrieval Keywords** | zomma, gamma-vol sensitivity, gamma change with vol |
| **Difficulty** | Expert |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |

---

### FRM-061 — Vomma (Volga)

| Field | Value |
|-------|-------|
| **Name** | Vomma (Volga) |
| **Equation** | Vomma = ∂ν/∂σ = S√T × e^(−qT) × N'(d₁) × d₁d₂ / σ |
| **Variables** | S: spot; T: time; q: dividend yield; N'(d₁): normal PDF; d₁, d₂: BSM parameters; σ: volatility |
| **Units** | Change in vega per 1% change in volatility |
| **Meaning** | Sensitivity of vega to changes in implied volatility (volatility convexity) |
| **Interpretation** | Positive for ATM options (vega increases with vol). Negative for deep ITM/OTM |
| **Assumptions** | BSM model assumptions |
| **Applications** | Volatility position sizing, vega convexity management |
| **Limitations** | Second-order effect |
| **Example** | d₁ = 0.288, d₂ = 0.147, N'(d₁) = 0.383, S = 24200, T = 0.5, σ = 0.20; Vomma = 24200 × √0.5 × e^(−0.0075) × 0.383 × 0.288 × 0.147 / 0.20 = 24200 × 0.707 × 0.993 × 0.383 × 0.0423 / 0.20 = ₹5,210 per 1% vol change |
| **Related Formulas** | FRM-054 Vega, FRM-062 Ultima |
| **Cross References** | MASTER_GLOSSARY.md GLS-161 Vomma |
| **Knowledge Graph Tags** | Greeks, Vomma, Volga |
| **AI Retrieval Keywords** | vomma, volga, vega convexity, vega change with vol |
| **Difficulty** | Expert |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |

---

### FRM-062 — Ultima

| Field | Value |
|-------|-------|
| **Name** | Ultima |
| **Equation** | Ultima = ∂Vomma/∂σ (third derivative of option value with respect to volatility) |
| **Variables** | Vomma: from FRM-061; σ: volatility |
| **Units** | Change in vomma per 1% change in volatility |
| **Meaning** | Sensitivity of vomma to changes in implied volatility |
| **Interpretation** | Positive for short-dated ATM options. Negative for long-dated ATM options |
| **Assumptions** | BSM model assumptions |
| **Applications** | Advanced volatility position management |
| **Limitations** | Third-order effect; negligible for most traders |
| **Related Formulas** | FRM-054 Vega, FRM-061 Vomma |
| **Cross References** | MASTER_GLOSSARY.md GLS-162 Ultima |
| **Knowledge Graph Tags** | Greeks, Ultima, Third-Order |
| **AI Retrieval Keywords** | ultima, third-order vol Greek, vomma sensitivity |
| **Difficulty** | Expert |
| **Verification Source** | SOTP Ch. 5; SVT Ch. 1 |

---

### FRM-063 — Position Delta

| Field | Value |
|-------|-------|
| **Name** | Position Delta |
| **Equation** | Position Δ = Σ(Δ_i × N_i × M_i) |
| **Variables** | Δ_i: delta of leg i; N_i: number of contracts of leg i; M_i: contract multiplier of leg i |
| **Units** | Shares or units of underlying exposure |
| **Meaning** | Aggregate directional exposure of a multi-leg position |
| **Interpretation** | +100 = equivalent to long 100 shares. 0 = delta-neutral |
| **Assumptions** | Deltas are additive (linear approximation) |
| **Applications** | Position risk assessment, delta hedging |
| **Limitations** | Changes as underlying moves (gamma effect) |
| **Example** | Long 1 NIFTY 24000 Call (Δ=0.61, M=50) + Short 1 NIFTY 24000 Put (Δ=−0.38, M=50); Position Δ = 0.61×50 + (−0.38)×50 = 30.5 − 19 = 11.5 |
| **Related Formulas** | FRM-051 Delta, FRM-064 Position Gamma |
| **Cross References** | MASTER_GLOSSARY.md GLS-163 Position Delta |
| **Knowledge Graph Tags** | Greeks, Position, Risk |
| **AI Retrieval Keywords** | position delta, aggregate delta, net delta, portfolio delta |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 17; SOTP Ch. 5 |

---

### FRM-064 — Position Gamma

| Field | Value |
|-------|-------|
| **Name** | Position Gamma |
| **Equation** | Position Γ = Σ(Γ_i × N_i × M_i) |
| **Variables** | Γ_i: gamma of leg i; N_i: number of contracts; M_i: contract multiplier |
| **Units** | Change in position delta per 1-unit underlying change |
| **Meaning** | Aggregate convexity exposure of a multi-leg position |
| **Interpretation** | Positive: position becomes more bullish as market rises. Negative: opposite |
| **Assumptions** | Gammas are additive |
| **Applications** | Convexity risk assessment, gamma scalping |
| **Limitations** | Changes with S, σ, and T |
| **Related Formulas** | FRM-053 Gamma, FRM-063 Position Delta |
| **Cross References** | MASTER_GLOSSARY.md GLS-164 Position Gamma |
| **Knowledge Graph Tags** | Greeks, Position, Risk |
| **AI Retrieval Keywords** | position gamma, aggregate gamma, net gamma, portfolio gamma |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 17; SOTP Ch. 5 |

---

### FRM-065 — Position Vega

| Field | Value |
|-------|-------|
| **Name** | Position Vega |
| **Equation** | Position ν = Σ(ν_i × N_i × M_i) |
| **Variables** | ν_i: vega of leg i; N_i: number of contracts; M_i: contract multiplier |
| **Units** | Change in position value per 1% change in IV |
| **Meaning** | Aggregate volatility exposure of a multi-leg position |
| **Interpretation** | Positive: profits from rising IV. Negative: profits from falling IV |
| **Assumptions** | Vegas are additive |
| **Applications** | Volatility risk assessment, vega hedging |
| **Limitations** | Changes with σ (vomma) |
| **Related Formulas** | FRM-054 Vega, FRM-063 Position Delta |
| **Cross References** | MASTER_GLOSSARY.md GLS-165 Position Vega |
| **Knowledge Graph Tags** | Greeks, Position, Volatility |
| **AI Retrieval Keywords** | position vega, aggregate vega, net vega, portfolio vega |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 17; SOTP Ch. 5 |

---

### FRM-066 — Position Theta

| Field | Value |
|-------|-------|
| **Name** | Position Theta |
| **Equation** | Position θ = Σ(θ_i × N_i × M_i) |
| **Variables** | θ_i: theta of leg i; N_i: number of contracts; M_i: contract multiplier |
| **Units** | Change in position value per day |
| **Meaning** | Aggregate time decay exposure of a multi-leg position |
| **Interpretation** | Positive: profits from time passage (short premium). Negative: loses from time passage (long premium) |
| **Assumptions** | Thetas are additive |
| **Applications** | Time decay management, premium selling strategies |
| **Limitations** | Theta is not constant; accelerates near expiry |
| **Related Formulas** | FRM-055 Theta, FRM-063 Position Delta |
| **Cross References** | MASTER_GLOSSARY.md GLS-166 Position Theta |
| **Knowledge Graph Tags** | Greeks, Position, Time Decay |
| **AI Retrieval Keywords** | position theta, aggregate theta, net theta, portfolio theta |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 17; SOTP Ch. 5 |

---

### FRM-067 — Delta-Hedged P&L (Approximate)

| Field | Value |
|-------|-------|
| **Name** | Delta-Hedged P&L Decomposition |
| **Equation** | δΠ ≈ ½ΓS²[(ΔS/S)² − σ²Δt] + θΔt + r(C − ΔS)Δt |
| **Variables** | Γ: gamma; S: spot; ΔS: change in S; σ: implied volatility; Δt: time increment; θ: theta; r: risk-free rate; C: option price; Δ: delta |
| **Units** | Currency units |
| **Meaning** | Approximate P&L of a delta-hedged option position over a small time interval |
| **Interpretation** | Gamma term: profit from realized vol > implied vol. Theta term: time decay cost. Financing term: carry cost |
| **Assumptions** | Continuous hedging; small moves; BSM assumptions |
| **Applications** | Volatility trading P&L attribution, gamma scalping analysis |
| **Limitations** | Approximation; ignores higher-order Greeks and discrete hedging effects |
| **Related Formulas** | FRM-053 Gamma, FRM-055 Theta, FRM-154 Vega-Gamma Relationship |
| **Cross References** | MASTER_GLOSSARY.md GLS-167 Delta-Hedged P&L |
| **Knowledge Graph Tags** | Greeks, P&L, Hedging, Volatility |
| **AI Retrieval Keywords** | delta-hedged P&L, hedged P&L, gamma-theta decomposition, volatility P&L |
| **Difficulty** | Advanced |
| **Verification Source** | SVT Ch. 6, 7; SOTP Ch. 9 |

---

### FRM-068 — Vega-Gamma Relationship

| Field | Value |
|-------|-------|
| **Name** | Vega-Gamma Relationship |
| **Equation** | ν = σ × T × S² × Γ |
| **Variables** | ν: vega; σ: volatility; T: time to expiry; S: spot; Γ: gamma |
| **Units** | Dimensional consistency check |
| **Meaning** | Mathematical link between vega and gamma in BSM |
| **Interpretation** | Long gamma = long vega. Short gamma = short vega. Explains why short vol strategies are both short gamma and short vega |
| **Assumptions** | BSM model assumptions |
| **Applications** | Volatility position analysis, Greek consistency checks |
| **Limitations** | Only holds exactly under BSM assumptions |
| **Example** | σ = 0.20, T = 0.5, S = 24200, Γ = 0.000111; ν = 0.20 × 0.5 × 24200² × 0.000111 = 0.20 × 0.5 × 585640000 × 0.000111 = 0.20 × 0.5 × 65006 = ₹6,501 (matches FRM-054) |
| **Related Formulas** | FRM-053 Gamma, FRM-054 Vega, FRM-067 Delta-Hedged P&L |
| **Cross References** | MASTER_GLOSSARY.md GLS-154 Vega-Gamma Relationship |
| **Knowledge Graph Tags** | Greeks, Vega, Gamma, Relationship |
| **AI Retrieval Keywords** | vega-gamma relationship, vega = sigma T S^2 gamma, Greek link |
| **Difficulty** | Advanced |
| **Verification Source** | SVT Ch. 1; SOTP Ch. 5 |

---

## 5. VOLATILITY

---

### FRM-081 — Historical Volatility (Close-to-Close)

| Field | Value |
|-------|-------|
| **Name** | Historical Volatility (Sample Standard Deviation) |
| **Equation** | σ_HV = √(252/(N−1) × Σ(r_i − r̄)²); where r_i = ln(S_i/S_{i−1}) |
| **Variables** | r_i: log return; r̄: mean log return; N: number of observations; 252: trading days per year |
| **Units** | Decimal (annualized) |
| **Meaning** | Annualized standard deviation of historical log returns |
| **Interpretation** | Measures actual price variation over the estimation period |
| **Assumptions** | Returns are independent; lognormal distribution |
| **Applications** | Volatility forecasting, comparison with IV, risk measurement |
| **Limitations** | Choice of window (N) significantly affects the estimate |
| **Example** | 20-day HV: daily log returns have σ_daily = 0.012; σ_HV = 0.012 × √252 = 0.012 × 15.87 = 0.19 (19%) |
| **Related Formulas** | FRM-082 Volatility Annualization, FRM-083 Implied Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-202 Realized Volatility |
| **Knowledge Graph Tags** | Volatility, Historical, Risk |
| **AI Retrieval Keywords** | historical volatility, realized volatility, HV, close-to-close, annualized vol |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 4; SOTP Ch. 7; SVT Ch. 2 |

---

### FRM-082 — Volatility Annualization

| Field | Value |
|-------|-------|
| **Name** | Volatility Annualization |
| **Equation** | σ_annual = σ_period × √(Periods per Year) |
| **Variables** | σ_period: volatility over the estimation period; Periods per Year: 252 (daily), 52 (weekly), 12 (monthly) |
| **Units** | Decimal (annualized) |
| **Meaning** | Scales volatility from one period to an annual figure |
| **Interpretation** | Daily vol of 1% → annual vol of 1% × √252 ≈ 15.9% |
| **Assumptions** | Returns are independent and identically distributed |
| **Applications** | Standardizing volatility across different frequencies |
| **Limitations** | Assumes no autocorrelation; √(time) scaling is valid only for i.i.d. returns |
| **Example** | Daily σ = 0.012; Annual σ = 0.012 × √252 = 0.012 × 15.87 = 0.190 (19.0%) |
| **Related Formulas** | FRM-081 Historical Volatility, FRM-084 Variance Annualization |
| **Knowledge Graph Tags** | Volatility, Annualization, Scaling |
| **AI Retrieval Keywords** | volatility annualization, square root of time, annualize vol, scaling vol |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 4; SOTP Ch. 7 |

---

### FRM-083 — Implied Volatility (Root-Finding)

| Field | Value |
|-------|-------|
| **Name** | Implied Volatility (Numerical Solution) |
| **Equation** | Find σ such that: C_market = C_BSM(S, K, T, σ, r, q) |
| **Variables** | C_market: market call price; C_BSM: BSM model price; S, K, T, r, q: standard BSM inputs |
| **Units** | Decimal (annualized) |
| **Meaning** | Volatility implied by market option prices via model inversion |
| **Interpretation** | The market's consensus forecast of future volatility |
| **Assumptions** | BSM model is the correct pricing framework |
| **Applications** | Volatility trading, relative value analysis, market sentiment |
| **Limitations** | Model-dependent; different models give different IVs |
| **Example** | Market call = ₹1,725; BSM with σ=20% gives ₹1,725; IV = 20% |
| **Related Formulas** | FRM-034 BSM Call, FRM-081 Historical Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-201 Implied Volatility |
| **Knowledge Graph Tags** | Volatility, Implied, Options |
| **AI Retrieval Keywords** | implied volatility, IV, model inversion, root-finding, BSM inversion |
| **Difficulty** | Advanced |
| **Verification Source** | NAT Ch. 4, 14; SOTP Ch. 8; SVT Ch. 5 |

---

### FRM-084 — Variance

| Field | Value |
|-------|-------|
| **Name** | Variance (Volatility Squared) |
| **Equation** | σ² = Var(r) |
| **Variables** | σ: volatility; r: returns |
| **Units** | Decimal squared |
| **Meaning** | Square of volatility; the fundamental unit in variance swaps |
| **Interpretation** | Variance is additive across time (unlike volatility). Used in variance premium calculation |
| **Assumptions** | Finite second moment |
| **Applications** | Variance swaps, variance premium, GARCH models |
| **Limitations** | Units are not intuitive |
| **Example** | σ = 0.20 (20%); σ² = 0.04 (4% variance) |
| **Related Formulas** | FRM-081 Historical Volatility, FRM-208 Variance Premium |
| **Knowledge Graph Tags** | Volatility, Variance |
| **AI Retrieval Keywords** | variance, volatility squared, sigma squared, variance swap |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 4; SVT Ch. 11 |

---

### FRM-085 — EWMA Volatility

| Field | Value |
|-------|-------|
| **Name** | Exponentially Weighted Moving Average Volatility |
| **Equation** | σ²_t = λσ²_{t−1} + (1−λ)r²_{t−1} |
| **Variables** | σ²_t: current variance estimate; λ: decay factor (0.94 for daily); r_{t−1}: previous day return |
| **Units** | Variance units |
| **Meaning** | Adaptive volatility estimate giving more weight to recent observations |
| **Interpretation** | λ = 0.94: each observation's weight decays by 6% per day. More responsive than simple historical vol |
| **Assumptions** | λ is fixed; returns have zero mean |
| **Applications** | Risk management (RiskMetrics), real-time volatility estimation |
| **Limitations** | Choice of λ is subjective; assumes zero mean |
| **Example** | σ²_{t−1} = 0.0004, r_{t−1} = 0.02, λ = 0.94; σ²_t = 0.94×0.0004 + 0.06×0.0004 = 0.000376 + 0.000024 = 0.0004; σ_t = √0.0004 = 0.02 (2% daily, 31.7% annual) |
| **Related Formulas** | FRM-086 GARCH, FRM-081 Historical Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-211 EWMA |
| **Knowledge Graph Tags** | Volatility, EWMA, RiskMetrics |
| **AI Retrieval Keywords** | EWMA, exponentially weighted, RiskMetrics, lambda 0.94, adaptive vol |
| **Difficulty** | Intermediate |
| **Verification Source** | SVT Ch. 2; SOTP Ch. 7 |

---

### FRM-086 — GARCH(1,1)

| Field | Value |
|-------|-------|
| **Name** | GARCH(1,1) Volatility Model |
| **Equation** | σ²_t = γV + αr²_{t−1} + βσ²_{t−1}; where γ + α + β = 1 |
| **Variables** | σ²_t: conditional variance; V: long-run variance; r_{t−1}: previous return; α: reaction coefficient; β: persistence coefficient; γ: weight on long-run variance |
| **Units** | Variance units |
| **Meaning** | Models volatility clustering by making variance a function of past returns and past variance |
| **Interpretation** | α measures reaction to new information. β measures persistence. α+β close to 1 = high persistence |
| **Assumptions** | Stationarity (α+β < 1); normally distributed innovations |
| **Applications** | Volatility forecasting, risk management, option pricing |
| **Limitations** | Symmetric response to positive/negative returns (addressed by EGARCH) |
| **Example** | γ = 0.05, α = 0.10, β = 0.85, V = 0.04, r_{t−1} = 0.02, σ²_{t−1} = 0.0004; σ²_t = 0.05×0.04 + 0.10×0.0004 + 0.85×0.0004 = 0.002 + 0.00004 + 0.00034 = 0.00238; σ_t = √0.00238 = 0.0488 (4.88% daily, 77.5% annual) |
| **Related Formulas** | FRM-085 EWMA, FRM-081 Historical Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-209 GARCH |
| **Knowledge Graph Tags** | Volatility, GARCH, Forecasting |
| **AI Retrieval Keywords** | GARCH, GARCH(1,1), volatility forecasting, conditional variance, alpha beta gamma |
| **Difficulty** | Advanced |
| **Verification Source** | SVT Ch. 4; SOTP Ch. 7; Hull Ch. 16 |

---

### FRM-087 — Parkinson Volatility

| Field | Value |
|-------|-------|
| **Name** | Parkinson Range-Based Volatility |
| **Equation** | σ_P = √(1/(4N ln2) × Σ(ln(H_i/L_i))²) |
| **Variables** | H_i: high price; L_i: low price; N: number of periods; ln2: natural log of 2 |
| **Units** | Decimal (annualized) |
| **Meaning** | Volatility estimator using high-low range |
| **Interpretation** | ~5x more efficient than close-to-close. Assumes continuous trading |
| **Assumptions** | Continuous trading; no jumps; lognormal process |
| **Applications** | Efficient volatility estimation, intraday volatility |
| **Limitations** | Biased upward by bid-ask bounce; assumes continuous prices |
| **Example** | H = 102, L = 98; ln(102/98) = ln(1.0408) = 0.04; (0.04)² = 0.0016; 1/(4×ln2) = 1/2.7726 = 0.361 |
| **Related Formulas** | FRM-088 Garman-Klass Volatility, FRM-081 Historical Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-212 Parkinson Volatility |
| **Knowledge Graph Tags** | Volatility, Range-Based, Estimator |
| **AI Retrieval Keywords** | Parkinson volatility, range-based, high-low, efficient estimator |
| **Difficulty** | Intermediate |
| **Verification Source** | SVT Ch. 2 |

---

### FRM-088 — Garman-Klass Volatility

| Field | Value |
|-------|-------|
| **Name** | Garman-Klass Volatility |
| **Equation** | σ_GK = √(1/N × Σ[½(ln(H_i/L_i))² − (2ln2 − 1)(ln(C_i/O_i))²]) |
| **Variables** | H_i: high; L_i: low; O_i: open; C_i: close; N: number of periods |
| **Units** | Decimal (annualized) |
| **Meaning** | Range-based volatility estimator using OHLC data |
| **Interpretation** | More efficient than Parkinson by incorporating open/close |
| **Assumptions** | Continuous trading; no jumps; lognormal process |
| **Applications** | Efficient volatility estimation |
| **Limitations** | Affected by bid-ask bounce and microstructure noise |
| **Related Formulas** | FRM-087 Parkinson Volatility, FRM-081 Historical Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-213 Garman-Klass Volatility |
| **Knowledge Graph Tags** | Volatility, Range-Based, Estimator |
| **AI Retrieval Keywords** | Garman-Klass, OHLC volatility, range-based estimator, open-high-low-close |
| **Difficulty** | Intermediate |
| **Verification Source** | SVT Ch. 2 |

---

### FRM-089 — IV Rank

| Field | Value |
|-------|-------|
| **Name** | Implied Volatility Rank |
| **Equation** | IV Rank = (IV_current − IV_min) / (IV_max − IV_min) |
| **Variables** | IV_current: current implied volatility; IV_min: minimum IV over lookback; IV_max: maximum IV over lookback |
| **Units** | Percentage (0–100%) |
| **Meaning** | Current IV's position within its historical range |
| **Interpretation** | >80%: high IV (favor short vol). <20%: low IV (favor long vol) |
| **Assumptions** | Lookback period is representative (typically 1–3 years) |
| **Applications** | Strategy selection, volatility regime identification |
| **Limitations** | Sensitive to lookback period; can be misleading in trending vol environments |
| **Example** | IV_current = 18%, IV_min = 12%, IV_max = 30%; IV Rank = (18−12)/(30−12) = 6/18 = 0.33 (33%) |
| **Related Formulas** | FRM-090 IV Percentile, FRM-083 Implied Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-223 IV Rank / Percentile |
| **Knowledge Graph Tags** | Volatility, IV, Ranking |
| **AI Retrieval Keywords** | IV rank, implied volatility rank, vol rank, high IV, low IV |
| **Difficulty** | Intermediate |
| **Verification Source** | SPO Ch. 4; SVT Ch. 5 |

---

### FRM-090 — IV Percentile

| Field | Value |
|-------|-------|
| **Name** | Implied Volatility Percentile |
| **Equation** | IV Percentile = count(IV_historical < IV_current) / N |
| **Variables** | IV_historical: historical IV values; IV_current: current IV; N: number of observations |
| **Units** | Percentage (0–100%) |
| **Meaning** | Percentage of trading days IV was below the current level |
| **Interpretation** | 90th percentile: IV is higher than 90% of historical observations |
| **Assumptions** | Lookback period is representative |
| **Applications** | Volatility regime identification, strategy selection |
| **Limitations** | Less sensitive to outliers than IV Rank |
| **Example** | IV_current = 18%, 720 out of 1000 days had IV < 18%; IV Percentile = 720/1000 = 72% |
| **Related Formulas** | FRM-089 IV Rank, FRM-083 Implied Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-223 IV Rank / Percentile |
| **Knowledge Graph Tags** | Volatility, IV, Percentile |
| **AI Retrieval Keywords** | IV percentile, implied volatility percentile, vol percentile |
| **Difficulty** | Intermediate |
| **Verification Source** | SPO Ch. 4; SVT Ch. 5 |

---

### FRM-091 — Volatility Risk Premium

| Field | Value |
|-------|-------|
| **Name** | Volatility Risk Premium |
| **Equation** | VRP = IV − RV (average over time) |
| **Variables** | IV: implied volatility; RV: realized volatility |
| **Units** | Percentage points |
| **Meaning** | Average difference between implied and realized volatility |
| **Interpretation** | Positive VRP means IV > RV on average (structural edge for short vol) |
| **Assumptions** | Sufficiently long sample period |
| **Applications** | Volatility strategy evaluation, edge quantification |
| **Limitations** | Varies over time; can be negative during crises |
| **Example** | Average IV = 20%, average RV = 16%; VRP = 20% − 16% = 4% |
| **Related Formulas** | FRM-083 Implied Volatility, FRM-081 Historical Volatility |
| **Cross References** | MASTER_GLOSSARY.md GLS-095 Volatility Risk Premium |
| **Knowledge Graph Tags** | Volatility, Risk Premium |
| **AI Retrieval Keywords** | volatility risk premium, VRP, IV minus RV, variance premium |
| **Difficulty** | Intermediate |
| **Verification Source** | SPO Ch. 4; SVT Ch. 11 |

---

### FRM-092 — Variance Premium

| Field | Value |
|-------|-------|
| **Name** | Variance Premium |
| **Equation** | VP = E_Q[σ²] − E_P[σ²] |
| **Variables** | E_Q[σ²]: risk-neutral expected variance (from option prices); E_P[σ²]: physical expected variance (statistical estimate) |
| **Units** | Variance units |
| **Meaning** | Difference between risk-neutral and statistical expected variance |
| **Interpretation** | Positive on average. Represents cost of volatility risk |
| **Assumptions** | Risk-neutral and physical measures are distinct |
| **Applications** | Variance swap trading, volatility strategy evaluation |
| **Limitations** | Difficult to estimate precisely |
| **Related Formulas** | FRM-091 Volatility Risk Premium, FRM-220 Variance Swap |
| **Cross References** | MASTER_GLOSSARY.md GLS-208 Variance Premium |
| **Knowledge Graph Tags** | Volatility, Variance, Premium |
| **AI Retrieval Keywords** | variance premium, risk-neutral variance, statistical variance, VP |
| **Difficulty** | Advanced |
| **Verification Source** | SPO Ch. 4; SVT Ch. 11 |

---

## 6. RISK

---

### FRM-111 — Value at Risk (VaR)

| Field | Value |
|-------|-------|
| **Name** | Value at Risk |
| **Equation** | VaR(α, T) = percentile of portfolio P&L distribution at confidence level α over horizon T |
| **Variables** | α: confidence level (e.g., 0.95, 0.99); T: time horizon; P&L: profit/loss distribution |
| **Units** | Currency units |
| **Meaning** | Maximum loss not exceeded with probability α over horizon T |
| **Interpretation** | 95% 1-day VaR of ₹1,00,000: 5% chance of losing more than ₹1,00,000 in one day |
| **Assumptions** | Distribution is known or estimated; stationary |
| **Applications** | Regulatory capital, risk limits, performance evaluation |
| **Limitations** | Does not capture losses beyond VaR (tail risk); not sub-additive |
| **Example** | Portfolio returns: mean = 0.1%, σ = 1.5%; 95% VaR = 0.1% − 1.645×1.5% = −2.37% |
| **Related Formulas** | FRM-112 Expected Shortfall, FRM-003 Standard Deviation |
| **Cross References** | MASTER_GLOSSARY.md GLS-297 Value at Risk |
| **Knowledge Graph Tags** | Risk, VaR, Measurement |
| **AI Retrieval Keywords** | value at risk, VaR, 95% VaR, 99% VaR, regulatory capital |
| **Difficulty** | Intermediate |
| **Verification Source** | SVT Ch. 8; SPO Ch. 9; CFA Institute |

---

### FRM-112 — Expected Shortfall (CVaR)

| Field | Value |
|-------|-------|
| **Name** | Expected Shortfall (Conditional VaR) |
| **Equation** | ES(α) = E[Loss | Loss > VaR(α)] |
| **Variables** | α: confidence level; VaR(α): Value at Risk at level α; Loss: portfolio loss |
| **Units** | Currency units |
| **Meaning** | Expected loss given that the loss exceeds VaR |
| **Interpretation** | Captures tail risk that VaR ignores. Sub-additive (rewards diversification) |
| **Assumptions** | Distribution is known or estimated |
| **Applications** | Regulatory capital (Basel III/IV), tail risk measurement |
| **Limitations** | More sensitive to estimation error than VaR |
| **Example** | 95% VaR = ₹1,00,000; average loss beyond VaR = ₹1,50,000; ES(95%) = ₹1,50,000 |
| **Related Formulas** | FRM-111 Value at Risk |
| **Cross References** | MASTER_GLOSSARY.md GLS-298 Expected Shortfall |
| **Knowledge Graph Tags** | Risk, ES, CVaR, Tail |
| **AI Retrieval Keywords** | expected shortfall, CVaR, conditional VaR, tail risk, ES |
| **Difficulty** | Intermediate |
| **Verification Source** | SVT Ch. 8; CFA Institute |

---

### FRM-113 — Sharpe Ratio

| Field | Value |
|-------|-------|
| **Name** | Sharpe Ratio |
| **Equation** | SR = (R_p − R_f) / σ_p |
| **Variables** | R_p: portfolio return; R_f: risk-free rate; σ_p: portfolio standard deviation |
| **Units** | Dimensionless |
| **Meaning** | Excess return per unit of total risk |
| **Interpretation** | >1: good. >2: excellent. Higher is better |
| **Assumptions** | Returns are normally distributed; risk-free rate is known |
| **Applications** | Strategy evaluation, portfolio comparison, risk-adjusted performance |
| **Limitations** | Penalizes upside volatility; assumes normal distribution |
| **Example** | R_p = 15%, R_f = 6%, σ_p = 20%; SR = (0.15−0.06)/0.20 = 0.45 |
| **Related Formulas** | FRM-114 Sortino Ratio, FRM-115 Treynor Ratio |
| **Cross References** | MASTER_GLOSSARY.md GLS-671 Sharpe Ratio |
| **Knowledge Graph Tags** | Performance, Risk-Adjusted, Sharpe |
| **AI Retrieval Keywords** | Sharpe ratio, risk-adjusted return, excess return per risk, SR |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute; SPO Ch. 9 |

---

### FRM-114 — Sortino Ratio

| Field | Value |
|-------|-------|
| **Name** | Sortino Ratio |
| **Equation** | Sortino = (R_p − R_f) / σ_downside |
| **Variables** | R_p: portfolio return; R_f: risk-free rate; σ_downside: downside deviation (only negative returns) |
| **Units** | Dimensionless |
| **Meaning** | Excess return per unit of downside risk |
| **Interpretation** | Focuses on harmful volatility (downside). Higher is better |
| **Assumptions** | Downside deviation is meaningful measure of risk |
| **Applications** | Strategy evaluation, especially for non-normal return distributions |
| **Limitations** | Requires definition of minimum acceptable return |
| **Example** | R_p = 15%, R_f = 6%, σ_downside = 12%; Sortino = (0.15−0.06)/0.12 = 0.75 |
| **Related Formulas** | FRM-113 Sharpe Ratio |
| **Knowledge Graph Tags** | Performance, Risk-Adjusted, Downside |
| **AI Retrieval Keywords** | Sortino ratio, downside risk, downside deviation, Sortino |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

### FRM-115 — Maximum Drawdown

| Field | Value |
|-------|-------|
| **Name** | Maximum Drawdown |
| **Equation** | Max DD = max(Peak − Trough) / Peak |
| **Variables** | Peak: highest equity value before decline; Trough: lowest equity value after peak |
| **Units** | Percentage |
| **Meaning** | Largest peak-to-trough decline in account value |
| **Interpretation** | Measures worst-case historical loss. 20% drawdown means account lost 20% from peak |
| **Assumptions** | Historical data is representative |
| **Applications** | Risk assessment, strategy comparison, position sizing |
| **Limitations** | Backward-looking; depends on historical period |
| **Example** | Peak = ₹10,00,000, Trough = ₹7,50,000; Max DD = (1000000−750000)/1000000 = 25% |
| **Related Formulas** | FRM-113 Sharpe Ratio, FRM-116 Calmar Ratio |
| **Cross References** | MASTER_GLOSSARY.md GLS-290 Maximum Drawdown |
| **Knowledge Graph Tags** | Risk, Drawdown, Performance |
| **AI Retrieval Keywords** | maximum drawdown, max DD, peak-to-trough, drawdown |
| **Difficulty** | Beginner |
| **Verification Source** | SPO Ch. 9; SVT Ch. 8 |

---

### FRM-116 — Calmar Ratio

| Field | Value |
|-------|-------|
| **Name** | Calmar Ratio |
| **Equation** | Calmar = (R_p − R_f) / Max DD |
| **Variables** | R_p: portfolio return; R_f: risk-free rate; Max DD: maximum drawdown |
| **Units** | Dimensionless |
| **Meaning** | Excess return per unit of maximum drawdown risk |
| **Interpretation** | Higher is better. >1 is good for most strategies |
| **Assumptions** | Max DD is representative of downside risk |
| **Applications** | Strategy comparison, especially for drawdown-sensitive investors |
| **Limitations** | Max DD is path-dependent and sample-dependent |
| **Example** | R_p = 15%, R_f = 6%, Max DD = 25%; Calmar = (0.15−0.06)/0.25 = 0.36 |
| **Related Formulas** | FRM-115 Maximum Drawdown, FRM-113 Sharpe Ratio |
| **Knowledge Graph Tags** | Performance, Drawdown, Risk-Adjusted |
| **AI Retrieval Keywords** | Calmar ratio, return over drawdown, Calmar |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

### FRM-117 — Kelly Criterion

| Field | Value |
|-------|-------|
| **Name** | Kelly Criterion (Optimal Fraction) |
| **Equation** | f* = (bp − q) / b |
| **Variables** | f*: optimal fraction of capital; b: net odds (profit/loss ratio); p: win probability; q: loss probability (1−p) |
| **Units** | Fraction of capital (0–1) |
| **Meaning** | Mathematically optimal fraction to maximize long-term geometric growth |
| **Interpretation** | Full Kelly maximizes growth but is very aggressive. Fractional Kelly (25–50%) recommended |
| **Assumptions** | Known probabilities; independent bets; infinite time horizon |
| **Applications** | Position sizing, money management |
| **Limitations** | Assumes known probabilities; full Kelly is too aggressive for most traders |
| **Example** | Win rate = 60%, risk/reward = 1:1; f* = (1×0.6 − 0.4)/1 = 0.20 (20% of capital) |
| **Related Formulas** | FRM-118 Risk of Ruin, FRM-211 Position Size |
| **Cross References** | MASTER_GLOSSARY.md GLS-289 Kelly Criterion |
| **Knowledge Graph Tags** | Risk, Position Sizing, Kelly |
| **AI Retrieval Keywords** | Kelly criterion, optimal fraction, f*, Kelly formula, position sizing |
| **Difficulty** | Intermediate |
| **Verification Source** | SPO Ch. 9; SVT Ch. 8 |

---

### FRM-118 — Risk of Ruin

| Field | Value |
|-------|-------|
| **Name** | Probability of Ruin |
| **Equation** | ROR = ((1 − R)/(1 + R))^N (for fixed fraction, where R = risk/reward ratio) |
| **Variables** | R: risk/reward ratio (loss per trade / profit per trade); N: number of trades |
| **Units** | Probability (0–1) |
| **Meaning** | Probability of losing all trading capital |
| **Interpretation** | Approaches 1 as position size increases. Even profitable strategies can lead to ruin if oversized |
| **Assumptions** | Fixed fraction sizing; known risk/reward |
| **Applications** | Position sizing, risk management |
| **Limitations** | Simplified model; real trading has variable outcomes |
| **Example** | R = 1 (1:1 risk/reward), N = 100 trades; ROR = ((1−1)/(1+1))^100 = 0^100 = 0 (no ruin risk with 1:1) |
| **Related Formulas** | FRM-117 Kelly Criterion, FRM-211 Position Size |
| **Cross References** | MASTER_GLOSSARY.md GLS-288 Risk of Ruin |
| **Knowledge Graph Tags** | Risk, Ruin, Probability |
| **AI Retrieval Keywords** | risk of ruin, probability of ruin, ROR, ruin probability |
| **Difficulty** | Intermediate |
| **Verification Source** | SPO Ch. 9; SVT Ch. 8 |

---

### FRM-119 — Risk/Reward Ratio

| Field | Value |
|-------|-------|
| **Name** | Risk/Reward Ratio |
| **Equation** | R/R = (Entry − Stop) / (Target − Entry) |
| **Variables** | Entry: entry price; Stop: stop-loss price; Target: profit target price |
| **Units** | Ratio (dimensionless) |
| **Meaning** | Amount risked per unit of potential reward |
| **Interpretation** | R/R = 0.5: risk ₹1 to make ₹2. Lower is better |
| **Assumptions** | Stop and target are predefined |
| **Applications** | Trade selection, strategy evaluation |
| **Limitations** | Does not consider probability of success |
| **Example** | Entry = 24,000, Stop = 23,800, Target = 24,500; R/R = (24000−23800)/(24500−24000) = 200/500 = 0.40 |
| **Related Formulas** | FRM-117 Kelly Criterion, FRM-181 Win Rate |
| **Knowledge Graph Tags** | Risk, Reward, Trade Management |
| **AI Retrieval Keywords** | risk/reward ratio, R/R, reward-to-risk, risk-reward |
| **Difficulty** | Beginner |
| **Verification Source** | MUR Ch. 16; SPO Ch. 5 |

---

### FRM-120 — Expectancy

| Field | Value |
|-------|-------|
| **Name** | Trade Expectancy |
| **Equation** | E = (W% × Avg_W) − (L% × Avg_L) |
| **Variables** | W%: win rate (decimal); Avg_W: average winning trade; L%: loss rate (1−W%); Avg_L: average losing trade |
| **Units** | Currency units |
| **Meaning** | Expected profit or loss per trade |
| **Interpretation** | Positive expectancy = profitable strategy over many trades |
| **Assumptions** | Representative sample of trades |
| **Applications** | Strategy evaluation, edge quantification |
| **Limitations** | Does not consider sequence of returns or drawdown |
| **Example** | W% = 60%, Avg_W = ₹500, Avg_L = ₹300; E = 0.60×500 − 0.40×300 = 300 − 120 = ₹180 per trade |
| **Related Formulas** | FRM-001 Expected Value, FRM-117 Kelly Criterion |
| **Cross References** | MASTER_GLOSSARY.md GLS-633 Expected Value |
| **Knowledge Graph Tags** | Performance, Expectancy, Edge |
| **AI Retrieval Keywords** | expectancy, expected value per trade, edge, positive expectancy |
| **Difficulty** | Beginner |
| **Verification Source** | SPO Ch. 5; MD Ch. 7 |

---

## 7. MARKET STRUCTURE

---

### FRM-131 — Open Interest Change

| Field | Value |
|-------|-------|
| **Name** | Open Interest Change |
| **Equation** | ΔOI = OI_t − OI_{t−1} |
| **Variables** | OI_t: current open interest; OI_{t−1}: previous open interest |
| **Units** | Number of contracts |
| **Meaning** | Change in outstanding contracts from one period to the next |
| **Interpretation** | Rising OI + rising price = new longs (strong trend). Rising OI + falling price = new shorts |
| **Assumptions** | OI data is accurate and timely |
| **Applications** | Trend confirmation, sentiment analysis |
| **Limitations** | Does not distinguish between buyer and seller initiation |
| **Related Formulas** | FRM-132 Put-Call Ratio, FRM-133 Max Pain |
| **Cross References** | MASTER_GLOSSARY.md GLS-021 Open Interest |
| **Knowledge Graph Tags** | Market, Open Interest, Volume |
| **AI Retrieval Keywords** | open interest change, OI change, delta OI, OI analysis |
| **Difficulty** | Beginner |
| **Verification Source** | NAT Ch. 1; MUR Ch. 7 |

---

### FRM-132 — Put-Call Ratio

| Field | Value |
|-------|-------|
| **Name** | Put-Call Ratio |
| **Equation** | PCR = Put Volume / Call Volume (volume-based); PCR = Put OI / Call OI (OI-based) |
| **Variables** | Put Volume: total put contracts traded; Call Volume: total call contracts traded; Put OI: put open interest; Call OI: call open interest |
| **Units** | Ratio (dimensionless) |
| **Meaning** | Ratio of put activity to call activity |
| **Interpretation** | >1.2: excessive bearishness (contrarian buy). <0.5: excessive bullishness (contrarian sell) |
| **Assumptions** | Volume/OI data is accurate |
| **Applications** | Sentiment analysis, market timing |
| **Limitations** | Can be distorted by hedging activity and large institutional trades |
| **Example** | Put Volume = 8,00,000, Call Volume = 10,00,000; PCR = 800000/1000000 = 0.80 |
| **Related Formulas** | FRM-131 Open Interest Change |
| **Cross References** | MASTER_GLOSSARY.md GLS-024 Put-Call Ratio |
| **Knowledge Graph Tags** | Market, Sentiment, PCR |
| **AI Retrieval Keywords** | put-call ratio, PCR, put/call, sentiment indicator, contrarian |
| **Difficulty** | Beginner |
| **Verification Source** | MUR Ch. 15; NSE India |

---

### FRM-133 — Max Pain

| Field | Value |
|-------|-------|
| **Name** | Max Pain Strike |
| **Equation** | Max Pain = argmin_K Σ [OI_call(K) × max(0, S − K) + OI_put(K) × max(0, K − S)] |
| **Variables** | K: strike price; OI_call(K): call OI at strike K; OI_put(K): put OI at strike K; S: underlying price |
| **Units** | Currency units (strike level) |
| **Meaning** | Strike where option buyers lose the most money at expiry |
| **Interpretation** | Price tends to gravitate toward max pain near expiry due to market maker hedging |
| **Assumptions** | OI data is accurate; market makers hedge their positions |
| **Applications** | Near-expiry trading, strike selection |
| **Limitations** | Less reliable for far-dated expiries |
| **Example** | At K=24000: Call OI=50000, Put OI=40000, S=24200; Pain = 50000×200 + 40000×0 = ₹1,00,00,000 |
| **Related Formulas** | FRM-131 Open Interest Change |
| **Cross References** | MASTER_GLOSSARY.md GLS-023 Max Pain |
| **Knowledge Graph Tags** | Market, Max Pain, OI |
| **AI Retrieval Keywords** | max pain, max pain strike, option pain, pin action |
| **Difficulty** | Intermediate |
| **Verification Source** | NSE India; Market convention |

---

### FRM-134 — Volume Ratio

| Field | Value |
|-------|-------|
| **Name** | Volume Ratio |
| **Equation** | VR = Current Volume / Average Volume |
| **Variables** | Current Volume: today's volume; Average Volume: average volume over lookback period (e.g., 20 days) |
| **Units** | Ratio (dimensionless) |
| **Meaning** | Current volume relative to its recent average |
| **Interpretation** | >1.5: unusually high volume (confirms breakout). <0.5: unusually low volume |
| **Assumptions** | Average volume is representative |
| **Applications** | Volume analysis, breakout confirmation |
| **Limitations** | Sensitive to lookback period |
| **Related Formulas** | FRM-131 Open Interest Change |
| **Knowledge Graph Tags** | Market, Volume, Analysis |
| **AI Retrieval Keywords** | volume ratio, relative volume, volume spike, volume analysis |
| **Difficulty** | Beginner |
| **Verification Source** | MUR Ch. 7 |

---

### FRM-135 — Advance-Decline Ratio

| Field | Value |
|-------|-------|
| **Name** | Advance-Decline Ratio |
| **Equation** | AD Ratio = Advancing Issues / Declining Issues |
| **Variables** | Advancing Issues: number of stocks that closed higher; Declining Issues: number of stocks that closed lower |
| **Units** | Ratio (dimensionless) |
| **Meaning** | Breadth of market participation |
| **Interpretation** | >1: more stocks advancing than declining (bullish). <1: bearish |
| **Assumptions** | Data covers representative universe |
| **Applications** | Market breadth analysis, trend confirmation |
| **Limitations** | Does not consider magnitude of moves |
| **Example** | 1500 advancing, 1000 declining; AD Ratio = 1500/1000 = 1.50 |
| **Related Formulas** | FRM-136 Advance-Decline Line |
| **Knowledge Graph Tags** | Market, Breadth, Analysis |
| **AI Retrieval Keywords** | advance-decline ratio, A/D ratio, market breadth, advancing vs declining |
| **Difficulty** | Beginner |
| **Verification Source** | MUR Ch. 15 |

---

### FRM-136 — Advance-Decline Line

| Field | Value |
|-------|-------|
| **Name** | Advance-Decline Line |
| **Equation** | AD Line_t = AD Line_{t−1} + (Advancing − Declining) |
| **Variables** | Advancing: number of advancing stocks; Declining: number of declining stocks |
| **Units** | Cumulative index |
| **Meaning** | Cumulative sum of net advances |
| **Interpretation** | Rising AD Line confirms market uptrend. Divergence (market up, AD Line down) signals weakness |
| **Assumptions** | Consistent universe of stocks |
| **Applications** | Trend confirmation, divergence analysis |
| **Limitations** | Can be misleading in narrow markets (few stocks driving indices) |
| **Related Formulas** | FRM-135 Advance-Decline Ratio |
| **Knowledge Graph Tags** | Market, Breadth, Trend |
| **AI Retrieval Keywords** | advance-decline line, AD line, cumulative breadth, breadth divergence |
| **Difficulty** | Intermediate |
| **Verification Source** | MUR Ch. 15 |

---

## 8. PORTFOLIO

---

### FRM-146 — Portfolio Return

| Field | Value |
|-------|-------|
| **Name** | Portfolio Expected Return |
| **Equation** | R_p = Σ(w_i × R_i) |
| **Variables** | w_i: weight of asset i in portfolio; R_i: return of asset i; Σw_i = 1 |
| **Units** | Decimal |
| **Meaning** | Weighted average return of portfolio assets |
| **Interpretation** | Linear combination of individual asset returns |
| **Assumptions** | Weights sum to 1; returns are known |
| **Applications** | Portfolio construction, performance measurement |
| **Limitations** | Does not capture risk |
| **Example** | 60% NIFTY (R=15%), 40% debt (R=7%); R_p = 0.60×0.15 + 0.40×0.07 = 0.09 + 0.028 = 0.118 (11.8%) |
| **Related Formulas** | FRM-147 Portfolio Variance |
| **Knowledge Graph Tags** | Portfolio, Return, Weighted |
| **AI Retrieval Keywords** | portfolio return, weighted return, portfolio expected return |
| **Difficulty** | Beginner |
| **Verification Source** | CFA Institute |

---

### FRM-147 — Portfolio Variance

| Field | Value |
|-------|-------|
| **Name** | Portfolio Variance (Two-Asset) |
| **Equation** | σ²_p = w²₁σ²₁ + w²₂σ²₂ + 2w₁w₂ρ₁₂σ₁σ₂ |
| **Variables** | w_i: weight of asset i; σ²_i: variance of asset i; ρ₁₂: correlation between assets 1 and 2 |
| **Units** | Decimal squared |
| **Meaning** | Variance of a two-asset portfolio |
| **Interpretation** | Diversification benefit increases as correlation decreases |
| **Assumptions** | Correlation is constant; variances are known |
| **Applications** | Portfolio optimization, diversification analysis |
| **Limitations** | Two-asset simplification; multi-asset requires matrix form |
| **Example** | w₁=0.60, w₂=0.40, σ₁=0.20, σ₂=0.10, ρ=0.50; σ²_p = 0.36×0.04 + 0.16×0.01 + 2×0.60×0.40×0.50×0.20×0.10 = 0.0144 + 0.0016 + 0.0048 = 0.0208; σ_p = √0.0208 = 0.144 (14.4%) |
| **Related Formulas** | FRM-146 Portfolio Return, FRM-005 Correlation |
| **Knowledge Graph Tags** | Portfolio, Variance, Diversification |
| **AI Retrieval Keywords** | portfolio variance, two-asset variance, diversification benefit, portfolio risk |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

### FRM-148 — Beta

| Field | Value |
|-------|-------|
| **Name** | Beta (Systematic Risk) |
| **Equation** | β_i = Cov(R_i, R_m) / Var(R_m) |
| **Variables** | R_i: return of asset i; R_m: return of market; Cov: covariance; Var: variance |
| **Units** | Dimensionless |
| **Meaning** | Sensitivity of asset returns to market returns |
| **Interpretation** | β=1: moves with market. β>1: more volatile than market. β<1: less volatile |
| **Assumptions** | CAPM holds; market portfolio is identifiable |
| **Applications** | Cost of capital, portfolio risk decomposition, hedging |
| **Limitations** | Historical beta may not predict future beta |
| **Example** | Cov(R_stock, R_market) = 0.03, Var(R_market) = 0.025; β = 0.03/0.025 = 1.20 |
| **Related Formulas** | FRM-149 Alpha, FRM-004 Covariance |
| **Knowledge Graph Tags** | Portfolio, Beta, Risk |
| **AI Retrieval Keywords** | beta, systematic risk, market sensitivity, CAPM beta |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

### FRM-149 — Alpha (Jensen's Alpha)

| Field | Value |
|-------|-------|
| **Name** | Jensen's Alpha |
| **Equation** | α = R_p − [R_f + β_p(R_m − R_f)] |
| **Variables** | R_p: portfolio return; R_f: risk-free rate; β_p: portfolio beta; R_m: market return |
| **Units** | Decimal |
| **Meaning** | Excess return above the CAPM-expected return |
| **Interpretation** | α > 0: manager added value. α < 0: manager destroyed value |
| **Assumptions** | CAPM is the correct pricing model |
| **Applications** | Performance evaluation, manager selection |
| **Limitations** | Model-dependent; sensitive to market proxy choice |
| **Example** | R_p = 15%, R_f = 6%, β_p = 1.2, R_m = 12%; α = 0.15 − [0.06 + 1.2(0.12−0.06)] = 0.15 − [0.06 + 0.072] = 0.018 (1.8%) |
| **Related Formulas** | FRM-148 Beta, FRM-113 Sharpe Ratio |
| **Knowledge Graph Tags** | Performance, Alpha, CAPM |
| **AI Retrieval Keywords** | alpha, Jensen's alpha, excess return, CAPM alpha, manager performance |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

### FRM-150 — Information Ratio

| Field | Value |
|-------|-------|
| **Name** | Information Ratio |
| **Equation** | IR = (R_p − R_b) / TE |
| **Variables** | R_p: portfolio return; R_b: benchmark return; TE: tracking error (σ of excess returns) |
| **Units** | Dimensionless |
| **Meaning** | Active return per unit of active risk |
| **Interpretation** | >0.5: good. >1.0: excellent. Measures consistency of outperformance |
| **Assumptions** | Benchmark is appropriate |
| **Applications** | Active manager evaluation, strategy comparison |
| **Limitations** | Sensitive to benchmark choice |
| **Example** | R_p = 15%, R_b = 12%, TE = 4%; IR = (0.15−0.12)/0.04 = 0.75 |
| **Related Formulas** | FRM-151 Tracking Error |
| **Knowledge Graph Tags** | Performance, Active, Risk-Adjusted |
| **AI Retrieval Keywords** | information ratio, IR, active return, tracking error, manager evaluation |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

### FRM-151 — Tracking Error

| Field | Value |
|-------|-------|
| **Name** | Tracking Error |
| **Equation** | TE = σ(R_p − R_b) |
| **Variables** | R_p: portfolio return; R_b: benchmark return; σ: standard deviation of excess returns |
| **Units** | Decimal |
| **Meaning** | Standard deviation of the difference between portfolio and benchmark returns |
| **Interpretation** | Measures how closely a portfolio follows its benchmark |
| **Assumptions** | Excess returns are stationary |
| **Applications** | Passive management evaluation, active risk budgeting |
| **Limitations** | Does not distinguish between positive and negative deviations |
| **Example** | Monthly excess returns: [0.5%, −0.3%, 0.8%, −0.2%, 0.6%]; TE = σ of these = 0.5% |
| **Related Formulas** | FRM-150 Information Ratio |
| **Knowledge Graph Tags** | Performance, Tracking, Risk |
| **AI Retrieval Keywords** | tracking error, TE, active risk, benchmark deviation |
| **Difficulty** | Intermediate |
| **Verification Source** | CFA Institute |

---

## 9. MARGIN & SETTLEMENT

---

### FRM-161 — SPAN Margin (Simplified)

| Field | Value |
|-------|-------|
| **Name** | SPAN Margin Requirement |
| **Equation** | SPAN Margin = max(P&L_scenario) over all scenarios |
| **Variables** | P&L_scenario: portfolio profit/loss under each scenario; scenarios: range of price and volatility changes |
| **Units** | Currency units |
| **Meaning** | Maximum estimated loss over a range of market scenarios |
| **Interpretation** | Margin = worst-case loss across 16 scenarios (typically) |
| **Assumptions** | Scenarios are comprehensive; portfolio can be liquidated |
| **Applications** | Exchange margin calculation, broker margin requirements |
| **Limitations** | Simplified; actual SPAN uses 16+ scenarios with complex parameters |
| **Related Formulas** | FRM-162 Exposure Margin, FRM-163 Leverage |
| **Cross References** | MASTER_GLOSSARY.md GLS-523 SPAN Margin |
| **Knowledge Graph Tags** | Margin, SPAN, Risk |
| **AI Retrieval Keywords** | SPAN margin, Standard Portfolio Analysis of Risk, margin calculation |
| **Difficulty** | Advanced |
| **Verification Source** | NSE India MARGIN; CME Group; SEBI |

---

### FRM-162 — Exposure Margin

| Field | Value |
|-------|-------|
| **Name** | Exposure Margin |
| **Equation** | Exposure Margin = % × Contract Value |
| **Variables** | %: exposure margin percentage (set by exchange); Contract Value = Strike × Lot Size |
| **Units** | Currency units |
| **Meaning** | Additional margin beyond SPAN to cover extreme moves |
| **Interpretation** | Typically 3–5% of contract value for index options |
| **Assumptions** | Percentage is set by exchange/regulator |
| **Applications** | Total margin calculation |
| **Limitations** | Percentage changes with market conditions |
| **Example** | NIFTY 24000 Call, Lot Size = 50, Exposure % = 3%; Exposure Margin = 0.03 × 24000 × 50 = ₹36,000 |
| **Related Formulas** | FRM-161 SPAN Margin, FRM-163 Leverage |
| **Cross References** | MASTER_GLOSSARY.md GLS-521 Initial Margin |
| **Knowledge Graph Tags** | Margin, Exposure, Risk |
| **AI Retrieval Keywords** | exposure margin, additional margin, extreme move margin |
| **Difficulty** | Intermediate |
| **Verification Source** | NSE India MARGIN; SEBI |

---

### FRM-163 — Leverage

| Field | Value |
|-------|-------|
| **Name** | Trading Leverage |
| **Equation** | Leverage = Total Exposure / Capital Used |
| **Variables** | Total Exposure = Contract Value × Number of Contracts; Capital Used = Margin Required |
| **Units** | Ratio (dimensionless) |
| **Meaning** | Magnification of exposure relative to capital |
| **Interpretation** | Leverage = 10: controlling ₹10 worth of assets for every ₹1 of capital |
| **Assumptions** | Margin is the only capital constraint |
| **Applications** | Risk assessment, position sizing |
| **Limitations** | Does not account for options non-linearity |
| **Example** | 1 NIFTY contract (Lot=50, S=24200): Exposure = 24200×50 = ₹12,10,000; Margin = ₹1,00,000; Leverage = 1210000/100000 = 12.1x |
| **Related Formulas** | FRM-161 SPAN Margin |
| **Knowledge Graph Tags** | Margin, Leverage, Risk |
| **AI Retrieval Keywords** | leverage, trading leverage, margin leverage, exposure multiple |
| **Difficulty** | Beginner |
| **Verification Source** | NSE India; SEBI |

---

### FRM-164 — Mark-to-Market (MTM)

| Field | Value |
|-------|-------|
| **Name** | Mark-to-Market P&L |
| **Equation** | MTM P&L = (Current Price − Previous Settlement Price) × Position Size |
| **Variables** | Current Price: current market price; Previous Settlement Price: previous day's closing price; Position Size: number of contracts × multiplier |
| **Units** | Currency units |
| **Meaning** | Daily profit or loss based on price changes |
| **Interpretation** | Positive: profit. Negative: loss. Settled in cash daily for futures |
| **Assumptions** | Reliable price data |
| **Applications** | Daily P&L calculation, margin variation |
| **Limitations** | Does not reflect total P&L from trade inception |
| **Example** | Long 1 NIFTY Future (Multiplier=50), Previous Close = 24,200, Current = 24,300; MTM = (24300−24200) × 50 = ₹5,000 |
| **Related Formulas** | FRM-165 Daily Settlement |
| **Cross References** | MASTER_GLOSSARY.md GLS-501 Cash Settlement |
| **Knowledge Graph Tags** | Settlement, MTM, P&L |
| **AI Retrieval Keywords** | mark-to-market, MTM, daily settlement, daily P&L |
| **Difficulty** | Beginner |
| **Verification Source** | NSE India; OCC |

---

### FRM-165 — Daily Settlement (Futures)

| Field | Value |
|-------|-------|
| **Name** | Daily Futures Settlement |
| **Equation** | Daily Cash Flow = (Settlement Price_t − Settlement Price_{t−1}) × Contract Size × Number of Contracts |
| **Variables** | Settlement Price_t: today's settlement price; Settlement Price_{t−1}: yesterday's settlement price |
| **Units** | Currency units |
| **Meaning** | Daily cash transfer for futures positions |
| **Interpretation** | Profits credited, losses debited daily. Account balance reflects cumulative MTM |
| **Assumptions** | Settlement price is determined by exchange |
| **Applications** | Futures trading, margin management |
| **Limitations** | Intraday price changes not settled until end of day |
| **Related Formulas** | FRM-164 Mark-to-Market |
| **Cross References** | MASTER_GLOSSARY.md GLS-505 Settlement Cycle |
| **Knowledge Graph Tags** | Settlement, Futures, Margin |
| **AI Retrieval Keywords** | daily settlement, futures settlement, MTM cash flow, variation margin |
| **Difficulty** | Beginner |
| **Verification Source** | NSE India; CME Group |

---

## 10. FUTURES

---

### FRM-171 — Basis

| Field | Value |
|-------|-------|
| **Name** | Futures Basis |
| **Equation** | Basis = Spot Price − Futures Price |
| **Variables** | Spot Price: current cash price; Futures Price: current futures price |
| **Units** | Currency units |
| **Meaning** | Difference between spot and futures prices |
| **Interpretation** | Positive basis (backwardation): futures < spot. Negative basis (contango): futures > spot |
| **Assumptions** | Both prices are for the same underlying |
| **Applications** | Arbitrage, hedging, market analysis |
| **Limitations** | Basis converges to zero at expiry |
| **Example** | NIFTY Spot = 24,200, NIFTY Futures = 24,300; Basis = 24200 − 24300 = −100 (contango) |
| **Related Formulas** | FRM-172 Cost of Carry, FRM-029 Forward Price |
| **Cross References** | MASTER_GLOSSARY.md GLS-004 Futures Price |
| **Knowledge Graph Tags** | Futures, Basis, Arbitrage |
| **AI Retrieval Keywords** | basis, futures basis, contango, backwardation, spot-futures |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 15; Hull Ch. 5 |

---

### FRM-172 — Cost of Carry (Futures)

| Field | Value |
|-------|-------|
| **Name** | Futures Cost of Carry |
| **Equation** | F = S × e^((r − q + u − c)T) |
| **Variables** | F: futures price; S: spot; r: risk-free rate; q: dividend yield; u: storage cost; c: convenience yield; T: time to expiry |
| **Units** | Currency units |
| **Meaning** | Theoretical futures price based on carry costs |
| **Interpretation** | F > S: contango (positive carry). F < S: backwardation (negative carry) |
| **Assumptions** | Continuous compounding; no transaction costs |
| **Applications** | Fair value calculation, arbitrage detection |
| **Limitations** | Storage and convenience yields are difficult to estimate |
| **Example** | S = 24,200, r = 6%, q = 1.5%, T = 0.5; F = 24200 × e^((0.06−0.015)×0.5) = 24200 × 1.0228 = ₹24,751 |
| **Related Formulas** | FRM-171 Basis, FRM-029 Forward Price |
| **Cross References** | MASTER_GLOSSARY.md GLS-055 Cost of Carry |
| **Knowledge Graph Tags** | Futures, Carry, Pricing |
| **AI Retrieval Keywords** | cost of carry, futures pricing, carry model, contango, backwardation |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 3, 15; Hull Ch. 5 |

---

### FRM-173 — Calendar Spread (Futures)

| Field | Value |
|-------|-------|
| **Name** | Futures Calendar Spread |
| **Equation** | Calendar Spread = F_{T2} − F_{T1} |
| **Variables** | F_{T2}: futures price with longer expiry; F_{T1}: futures price with shorter expiry |
| **Units** | Currency units |
| **Meaning** | Price difference between two futures contracts with different expiries |
| **Interpretation** | Positive: contango (longer-dated futures are more expensive). Negative: backwardation |
| **Assumptions** | Same underlying asset |
| **Applications** | Term structure trading, roll yield analysis |
| **Limitations** | Affected by different carry costs across time |
| **Example** | F_{next month} = 24,300, F_{far month} = 24,500; Calendar Spread = 24500 − 24300 = ₹200 |
| **Related Formulas** | FRM-174 Roll Yield |
| **Knowledge Graph Tags** | Futures, Spread, Term Structure |
| **AI Retrieval Keywords** | calendar spread, futures spread, term structure, nearby vs deferred |
| **Difficulty** | Intermediate |
| **Verification Source** | NAT Ch. 15; Hull Ch. 5 |

---

### FRM-174 — Roll Yield

| Field | Value |
|-------|-------|
| **Name** | Roll Yield |
| **Equation** | Roll Yield = (F_{nearby} − F_{deferred}) / F_{nearby} (for long positions) |
| **Variables** | F_{nearby}: near-term futures price; F_{deferred}: deferred futures price |
| **Units** | Decimal |
| **Meaning** | Return from rolling futures positions forward in time |
| **Interpretation** | Positive roll yield (backwardation): long positions profit from rolling. Negative roll yield (contango): long positions lose from rolling |
| **Assumptions** | Futures curve remains stable |
| **Applications** | Commodity futures trading, ETF performance analysis |
| **Limitations** | Roll yield is not guaranteed; curve can change |
| **Example** | F_{nearby} = 24,300, F_{deferred} = 24,500; Roll Yield = (24300−24500)/24300 = −200/24300 = −0.0082 (−0.82% negative roll) |
| **Related Formulas** | FRM-173 Calendar Spread |
| **Knowledge Graph Tags** | Futures, Roll, Yield |
| **AI Retrieval Keywords** | roll yield, roll return, futures roll, contango decay, backwardation benefit |
| **Difficulty** | Intermediate |
| **Verification Source** | Hull Ch. 5; CME Group |

---

## 11. PERFORMANCE METRICS

---

### FRM-181 — Win Rate

| Field | Value |
|-------|-------|
| **Name** | Win Rate |
| **Equation** | Win Rate = Number of Winning Trades / Total Number of Trades |
| **Variables** | Winning Trades: trades with positive P&L; Total Trades: all closed trades |
| **Units** | Decimal (0–1) |
| **Meaning** | Percentage of trades that are profitable |
| **Interpretation** | Higher is better, but must be considered with risk/reward |
| **Assumptions** | All trades are closed; P&L is known |
| **Applications** | Strategy evaluation, performance reporting |
| **Limitations** | Does not consider magnitude of wins/losses |
| **Example** | 60 winning trades out of 100; Win Rate = 60/100 = 0.60 (60%) |
| **Related Formulas** | FRM-182 Profit Factor, FRM-120 Expectancy |
| **Knowledge Graph Tags** | Performance, Win Rate, Statistics |
| **AI Retrieval Keywords** | win rate, winning percentage, hit rate, accuracy |
| **Difficulty** | Beginner |
| **Verification Source** | SPO Ch. 5; MD Ch. 7 |

---

### FRM-182 — Profit Factor

| Field |