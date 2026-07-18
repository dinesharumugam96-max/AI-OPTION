# Chapter 4 — Pricing Models

## 1. Chapter Summary
This chapter explains that pricing models are not perfect descriptions of reality. They are simplified frameworks that help traders organize option prices around a manageable set of variables. The two main models discussed are the Black-Scholes-Merton model and the binomial tree model, both of which are useful for understanding option behavior even though they are imperfect.

## 2. Key Concepts
- A model is a framework for thinking, not a perfect mirror of reality.
- Option prices depend on spot, strike, time, volatility, rates, and dividends or carry.
- Black-Scholes-Merton is a continuous-time model.
- Binomial trees are discrete-time models.
- A model should be judged by its usefulness, not by whether it is perfect.

## 3. Strategy in Simple Language
A pricing model turns a messy option price into a few understandable inputs. It does not tell you the future, but it does help you compare options, understand sensitivity, and identify when prices look unusual.

## 4. When to Use This Knowledge
- When comparing options across strikes and maturities.
- When evaluating whether implied volatility looks rich or cheap.
- When building a framework for risk and hedging decisions.

## 5. When Not to Use It
- When treating the model as an exact predictor of future prices.
- When ignoring the assumptions behind the model.
- When trading a product that violates the assumptions badly.

## 6. Advantages and Disadvantages
### Advantages
- Provides structure and comparability.
- Helps traders think about Greeks and hedging.
- Simplifies complex option relationships.

### Disadvantages
- Assumptions are simplified.
- Real markets can deviate from the model due to skew, jumps, and liquidity effects.

## 7. Risks
- Model misspecification.
- Wrong volatility assumptions.
- Hidden assumptions about rates, dividends, and borrowability.
- Overconfidence in a model’s precision.

## 8. Important Formulas
The Black-Scholes-Merton call and put formulas are introduced in the book:
- Call: c = S exp((b - r)T)N(d1) - X exp(-rT)N(d2)
- Put: p = -S exp((b - r)T)N(-d1) + X exp(-rT)N(-d2)
where d1 and d2 depend on spot, strike, time, volatility, and carry.

## 9. Practical NIFTY or BANKNIFTY Example
Illustrative example only; not from the book.

If BANKNIFTY is very volatile, a model may assign a much higher price to an at-the-money option than during a calm period. That does not mean the market is “wrong”; it means the market is reflecting a different expectation of future uncertainty.

## 10. Common Beginner Mistakes
- Treating a model like a prophecy.
- Ignoring volatility skew and term structure.
- Using a model without understanding its assumptions.

## 11. Professional Risk Management Tips
- Use the model as a reference, not as a truth source.
- Stress-test assumptions and compare model values to observed prices.
- Keep an eye on changes in implied volatility and market structure.

## 12. Related Strategies from Other Chapters
- Chapter 5: Greeks and sensitivity analysis.
- Chapter 8: Implied volatility.
- Chapter 11: Volatility trading.

## 13. Keywords and Tags
option pricing model, Black-Scholes-Merton, binomial tree, volatility input, option valuation, model assumptions, Greeks, carry

## 14. Quick Revision
- Models simplify reality.
- Option prices depend on several variables.
- BSM and binomial models are useful frameworks.
- Model assumptions matter as much as the formulas.
