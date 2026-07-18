# Cheat Sheet

## Core idea

- A volatility trade is mainly a bet on realized volatility versus implied volatility.
- Direction is often hedged away; the real question is whether the market will move more or less than expected.

## Quick rules

- If you expect realized volatility to exceed implied volatility, consider buying volatility and hedging.
- If implied volatility looks rich relative to your forecast, consider selling volatility only if you have a strong risk plan.
- Do not use a pricing model as if it were a risk-control tool.
- Use a forecast range or volatility cone rather than relying on a single point estimate.
- Hedge quality matters as much as the original thesis.

## Key formulas

- Delta-hedged P&L lens: $$\frac{1}{2}S^2\Gamma(\sigma^2 - \sigma^2_{implied})$$
- Vega lens: $$\text{vega} \cdot (\sigma - \sigma_{implied})$$
- EWMA: $$\sigma_t^2 = \lambda\sigma_{t-1}^2 + (1-\lambda)r_{t-1}^2$$
- GARCH(1,1): $$\sigma_t^2 = \gamma V + \alpha r_{t-1}^2 + \beta \sigma_{t-1}^2$$
- Kelly fraction: $$f^* = \frac{bp - q}{b}$$

## Risk reminders

- Tail risk is often larger than a normal model implies.
- Path dependence can make a “correct” volatility view lose money.
- Hedging is not free and can be expensive in poor liquidity.
- Size the trade so that a bad path does not destroy the portfolio.
