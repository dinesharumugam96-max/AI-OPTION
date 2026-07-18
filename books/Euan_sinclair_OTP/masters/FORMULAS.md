# Formulas and Core Calculations

This page collects the formulas explicitly introduced or used in the enriched chapters. Where a chapter does not provide a formula, that gap is noted directly.

## 1. Option Payoff at Expiry

- Long call payoff: $\max(S-K,0)$
- Long put payoff: $\max(K-S,0)$

These express the intrinsic value of the option at expiry, where $S$ is the underlying price and $K$ is the strike.

## 2. Forward Pricing Relationships

- Non-dividend-paying asset: $F = S e^{rT}$
- With dividends: $F = (S - PV(Dividends)) e^{rT}$

These relationships show how spot, time, carrying costs, and dividends constrain fair forward value.

## 3. Black-Scholes-Merton Pricing Formulas

- Call: $c = S e^{(b-r)T}N(d_1) - X e^{-rT}N(d_2)$
- Put: $p = -S e^{(b-r)T}N(-d_1) + X e^{-rT}N(-d_2)$

These formulas are the book’s main pricing framework for European-style intuition. The variables include spot, strike, time, volatility, rates, and carry. The exact form of $d_1$ and $d_2$ is treated as part of the model framework rather than reproduced as a standalone formula here.

## 4. Volatility Estimation

- Log return: $r_i = \ln(S_i / S_{i-1})$
- Variance: average of squared deviations from the mean
- Volatility: square root of variance

These are the building blocks for converting historical price data into a volatility estimate.

## 5. Expected Value

- $EV = Pr(win) \times payoff(win) + Pr(loss) \times payoff(loss)$

This is the core decision framework for evaluating whether a trade has positive expected value.

## 6. Strategy-Specific Break-Even Formulas

- Not covered in the source chapters.

The enriched chapters discuss strategy structure and risk profiles, but they do not provide a complete set of break-even formulas for each strategy.
