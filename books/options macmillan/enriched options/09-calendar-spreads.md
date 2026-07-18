# Chapter 9: Calendar Spreads

## Chapter summary
Calendar spreads are time-based strategies that profit from the relative decay of a short-term option versus a longer-term option at the same strike. This chapter explains how to choose strikes, manage the structure, and use volatility differences across expirations.

## Key concepts
- A calendar spread buys a longer-dated option and sells a shorter-dated option at the same strike.
- Profit is highest when the underlying remains near the strike at the front-month expiration.
- Time decay usually favors the sold short-term option.
- Implied volatility shifts can affect both legs differently.
- Calendar spreads can be neutral or slightly directional depending on strike choice.

## Strategy explained simply
Sell a short-term option and buy a longer-term option at the same strike. If the underlying stays close to the strike, the front-month option decays faster, while the back-month option retains value. The goal is to capture premium from time decay while keeping the position limited in risk.

## When to use this strategy
- When the outlook is neutral or mildly biased.
- When implied volatility is expected to remain stable or rise for the long-term option.
- When you want a strategy that benefits from time decay.
- When the underlying is likely to stay near the selected strike.
- When liquidity allows trading both expiration series.

## When NOT to use this strategy
- When a strong directional move is expected.
- When implied volatility is collapsing across expirations.
- When the short-term option is too expensive relative to the long-term option.
- When the strike is far from the expected price range.
- When you cannot manage the position during the short leg’s expiration.

## Advantages and disadvantages
### Advantages
- Defined risk from the long option leg.
- Potential to collect premium from time decay.
- Can be used in neutral or slightly directional markets.
- Flexible strike selection for bias.

### Disadvantages
- Limited profit range near the strike.
- Sensitive to implied volatility changes.
- May lose if the underlying moves sharply away from the strike.
- Requires careful calendar management, especially close to expiration.

## Risks
- Sharp moves in the underlying can make the spread lose value.
- Volatility changes can hurt the long leg more than the short leg.
- The position may require a roll if the short option expires in the money.
- Execution and liquidity risk across different expirations.

## Important formulas
- Break-even is not fixed but depends on the long option’s retained value and credit received.
- Maximum loss = premium paid for the long option minus any credit if structured as a debit calendar.
- Time decay advantage = theta(short) - theta(long)

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Buy a NIFTY 23,500 call expiring in two months and sell a 23,500 call expiring next week.
- If NIFTY remains near 23,500, the near-term call decays faster and the position can gain value.
- If NIFTY moves far above or below 23,500, consider rolling the short leg or closing the spread.

## Common beginner mistakes
- Choosing the wrong strike for the expected range.
- Ignoring volatility term structure between expirations.
- Holding the position through a sharp move without adjustment.
- Overlooking the risk of the short leg expiring in the money.
- Failing to monitor the spread as the short leg enters the final week.

## Professional risk management tips
- Pick a strike close to your anticipated price level, not just the cheapest option.
- Watch the volatility between the two expiration series.
- Roll the short leg if it becomes threatened by a sharp move.
- Keep trades small while learning calendar behavior.
- Be ready to adjust or close if the underlying exits the expected range.

## Related strategies from other chapters
- Chapter 10: The Butterfly Spread — another limited-risk neutral strategy.
- Chapter 12: Combining Calendar and Ratio Spreads — an advanced hybrid.
- Chapter 28: Mathematical Applications — volatility and time-value modeling.

## Keywords and tags
`calendar spread`, `time spread`, `theta`, `implied volatility`, `NIFTY`, `BANKNIFTY`, `neutral strategy`, `option timing`, `expiration management`, `spread trading`

## Quick revision
- Calendar spreads sell a near-term option and buy a longer-term option at the same strike.
- Best when the underlying stays near the strike.
- Risk comes from sharp moves and volatility shifts.
- Manage the short leg carefully as expiration approaches.
