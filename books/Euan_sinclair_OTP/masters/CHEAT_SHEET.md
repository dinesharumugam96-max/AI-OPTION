# Quick Reference Cheat Sheet

## Core Rules

- Understand the contract before trading it. See [Chapter 2](../enriched/chapter-02-introduction-to-options.md).
- Define the maximum loss before entry.
- A trade needs an edge and a reason to exist. See [Chapter 9](../enriched/chapter-09-general-principles-of-trading-and-hedging.md).
- Models are tools, not prophecy. See [Chapter 4](../enriched/chapter-04-pricing-models.md).
- Greeks matter for monitoring and hedging. See [Chapter 5](../enriched/chapter-05-solution-of-the-bsm-equation.md).

## Key Payoffs

- Long call: $\max(S-K,0)$
- Long put: $\max(K-S,0)$

## Key Pricing Relationships

- Forward with no dividends: $F = S e^{rT}$
- With dividends: $F = (S - PV(Dividends)) e^{rT}$

## Key Volatility Concepts

- Volatility is estimated, not directly observed.
- Log return: $r_i = \ln(S_i / S_{i-1})$
- Implied volatility is the market’s pricing of uncertainty, not a certainty about the future.

## Risk Management Reminders

- Monitor delta, gamma, theta, and vega.
- Adjust early when assumptions break.
- Near expiry, be extra careful with gamma and pinning risk.
- Preserve capital first.
