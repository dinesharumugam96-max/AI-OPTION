# Cheat Sheet

## Core rules

- Option value is fundamentally about uncertainty, not just direction. See [Chapter 1](../enriched/02-chapter-01-options-enriched.md).
- Markets are mostly efficient, so true edge is usually subtle and fragile. See [Chapter 2](../enriched/03-chapter-02-efficient-market-hypothesis-enriched.md).
- Every trade is an implicit forecast, especially for volatility. See [Chapter 3](../enriched/04-chapter-03-forecasting-volatility-enriched.md).
- Implied volatility often exceeds realized volatility, which helps explain short-volatility edges. See [Chapter 4](../enriched/05-chapter-04-variance-premium-enriched.md).
- A good trade needs edge, not just a story. See [Chapter 5](../enriched/06-chapter-05-finding-trades-positive-ev-enriched.md).

## Quick formulas

- Volatility edge: $\text{Edge} \approx \text{forecasted volatility} - \text{market-implied volatility}$
- Variance premium: $\text{Variance Premium} = \sigma_{\text{implied}} - \sigma_{\text{realized}}$
- Expected value: $\text{Expected Value} = \sum p_i \times \text{payoff}_i - \text{costs}$
- Short-volatility P/L: $\text{Short-volatility P/L} \propto \text{implied volatility} - \text{realized volatility}$

## Strategy reminders

- Long call/put: use for clear directional views with enough time for the move.
- Spreads: use when cost control and defined risk matter.
- Short straddle/strangle: use when you expect realized volatility to be lower than implied, but be careful with tail risk.
- Covered call/short put: use when premium income is attractive and the trader accepts capped upside or downside exposure.

## Risk reminders

- Size conservatively when uncertainty is high.
- Monitor the Greeks and transaction costs.
- Respect liquidity, crowding, and path dependence.
- Protect the account from operational, counterparty, and currency risk as well as market risk.
