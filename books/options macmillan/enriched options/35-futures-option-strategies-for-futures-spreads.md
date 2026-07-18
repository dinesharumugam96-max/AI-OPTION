# Chapter 35: Futures Option Strategies for Futures Spreads

## Chapter summary
This chapter explains how to use futures options in futures spread strategies. It covers how option structures can express directional or relative-value views across futures contracts.

## Key concepts
- Futures options can be used to create spread trades between related futures contracts.
- Option-based futures spreads combine directional exposure with defined risk.
- They are useful for relative-value and curve trades in futures markets.
- Futures option spreads often involve calendar, intercommodity, or interdelivery strategies.
- Understanding the underlying futures relationships is essential.

## Strategy explained simply
Use options on two correlated futures contracts to take a view on the spread between them. This allows you to express a relative-value trade without fully committing to one side of the futures market.

## When to use this strategy
- When the futures curve or relative pricing seems misaligned.
- When you want defined-risk exposure to futures spread moves.
- When you expect a shift in the relationship between related contracts.
- When direct futures spreads are too risky or capital-intensive.
- When liquidity exists in both futures option legs.

## When NOT to use this strategy
- When the relationship between contracts is unstable.
- When option premium is too high for the expected move.
- When liquidity is poor in either option leg.
- When the cost of the structure outweighs the expected benefit.
- When the spread is better traded through outright futures.

## Advantages and disadvantages
### Advantages
- Provides defined-risk relative-value exposure.
- Can reduce outright directional risk.
- Uses option mechanics to manage downside.
- Useful in curve and intermarket trades.

### Disadvantages
- More complex and multi-legged.
- Requires understanding both futures and option pricing.
- Option costs can be substantial.
- Execution can be more difficult than outright futures.

## Risks
- Spread moves can still result in losses.
- Implied volatility differences affect the option legs.
- Hedge ratio mismatch can create unintended exposure.
- Liquidity and execution risk may be elevated.

## Important formulas
- Spread payoff = value difference between the two option legs
- Net option premium = premium paid for long legs - premium received for short legs
- Breakeven depends on the strike relationship and net premium
- Effective exposure = delta of long leg minus delta of short leg

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Use BANKNIFTY futures options to trade the spread between near-term and next-term contracts.
- Buy a call option on the near-term future and sell a call option on the next-term future if you expect the front month to outperform.
- If the near-term future strengthens relative to the next-term, the spread position can profit.

## Common beginner mistakes
- Confusing outright futures spreads with option-based spreads.
- Ignoring the impact of implied volatility term structure.
- Overlooking the delta exposure of each leg.
- Using a spread that is too tight or too expensive.
- Failing to manage the spread as expiration approaches.

## Professional risk management tips
- Understand the underlying futures relationship before entering the spread.
- Keep the structure balanced and avoid one-sided exposure.
- Monitor implied volatility in both legs.
- Adjust or close if the spread moves against you.
- Use the spread when it clearly expresses a relative-value view.

## Related strategies from other chapters
- Chapter 34: Futures and Futures Options — futures option mechanics.
- Chapter 29: Index Option Products and Futures — broader index futures context.
- Chapter 31: Index Spreading — relative-value index trades.
- Chapter 40: Advanced Concepts — professional futures and option spreads.

## Keywords and tags
`futures option spread`, `futures spreads`, `relative value`, `NIFTY`, `BANKNIFTY`, `calendar spread`, `intercommodity spread`, `defined risk`, `option structure`, `market curve`

## Quick revision
- Futures option spreads trade the relationship between futures contracts.
- Use the structure when you want relative-value exposure with defined risk.
- Monitor implied volatility and maintain the spread balance.
- Adjust before expiration if the spread moves unfavorably.
