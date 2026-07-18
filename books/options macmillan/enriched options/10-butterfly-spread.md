# Chapter 10: The Butterfly Spread

## Chapter summary
The butterfly spread is a limited-risk, limited-reward strategy that creates a profit zone around a central strike. The chapter explains how to construct the spread, choose strike widths, and manage the trade when the underlying moves away from the target zone.

## Key concepts
- A butterfly spread uses one long call at a lower strike, two short calls at a middle strike, and one long call at a higher strike.
- Maximum profit occurs when the underlying finishes at the middle strike at expiration.
- The maximum loss is limited to the initial net debit paid.
- Strike spacing determines the width and attractiveness of the profit zone.
- Butterflies are best used when the underlying is expected to trade in a narrow range.

## Strategy explained simply
Buy a lower strike call, sell two calls at a mid strike, and buy a higher strike call. You pay a small net debit and aim for the underlying to land near the middle strike at expiration. The result is a defined profit range with limited downside.

## When to use this strategy
- When you expect little movement in the underlying.
- When you want a low-cost, defined-risk trade.
- When implied volatility is moderate and the profit zone is well-defined.
- When you prefer a payoff structure centered on a target price.
- When the underlying is liquid enough to trade multiple strikes.

## When NOT to use this strategy
- When a strong directional move is expected.
- When the underlying is too volatile for a narrow range trade.
- When liquidity is poor across multiple strikes.
- When the net debit is high for the expected reward.
- When you need a trade with wide profit potential.

## Advantages and disadvantages
### Advantages
- Defined risk and defined profit range.
- Lower cost than many directional options.
- Ability to target a specific price.
- Works in low-movement markets.

### Disadvantages
- Profit is usually modest.
- The underlying must be near the middle strike at expiration.
- Can expire worthless if the underlying moves outside the wings.
- Requires trading four contract legs.

## Risks
- The underlying can move outside the profit zone.
- Volatility changes can reduce the spread’s value.
- Execution costs are higher due to multiple legs.
- The position may need adjustment if the market trend changes.

## Important formulas
- Maximum profit = strike width - net debit paid
- Maximum loss = net debit paid
- Break-even points = lower long strike + net debit and upper long strike - net debit

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Buy a NIFTY 23,000 call, sell two 23,500 calls, and buy a 24,000 call.
- If NIFTY finishes at 23,500, the butterfly reaches maximum profit.
- If NIFTY finishes below 23,000 or above 24,000, the spread loses the net debit.

## Common beginner mistakes
- Using too narrow a strike width for a volatile market.
- Ignoring the cost of trading all four legs.
- Failing to account for the middle strike as the profit target.
- Leaving the trade unadjusted when the underlying trends away.
- Overleveraging a butterfly with a large number of contracts.

## Professional risk management tips
- Choose strike widths that reflect reasonable range expectations.
- Keep position size modest while learning butterfly behavior.
- Monitor the underlying’s proximity to the middle strike.
- Close or adjust if the underlying moves strongly away from the target.
- Use butterflies when neutral or range-bound conditions are expected.

## Related strategies from other chapters
- Chapter 9: Calendar Spreads — another limited-risk structure, but time-based.
- Chapter 11: Ratio Call Spreads — a different way to generate premium with asymmetric exposure.
- Chapter 23: Spreads Combining Calls and Puts — mixed payoff shapes for neutral strategies.
- Chapter 39: Volatility Trading Techniques — volatility’s role in complex spreads.

## Keywords and tags
`butterfly spread`, `limited risk`, `profit zone`, `option spread`, `NIFTY`, `BANKNIFTY`, `neutral strategy`, `strike width`, `range trading`, `risk management`

## Quick revision
- A butterfly combines a long call, two short calls, and another long call.
- Best when the underlying is expected to stay near the middle strike.
- Maximum profit is strike width minus debit; loss is the debit.
- Manage and adjust if the market trends away from the target.
