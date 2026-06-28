# Chapter 12: Combining Calendar and Ratio Spreads

## Chapter summary
Combining calendar and ratio spreads creates hybrid positions that blend time decay with asymmetric strike exposure. This chapter explains how these trades can be used for neutral or directional views while managing the risks of multiple legs and expirations.

## Key concepts
- A ratio calendar spread is a calendar spread with more short options than long options.
- The structure can be neutral, bullish, or bearish depending on strike and ratio choices.
- It benefits from front-month time decay while retaining exposure through the longer-term leg.
- Volatility differences across expirations are a key factor.
- Strike selection and ratio size determine the risk/reward profile.

## Strategy explained simply
Sell more near-term options than you buy in longer-term options at the same or nearby strikes. This earns more front-month premium and creates a position that can profit from time decay and a contained directional view. The long-term leg limits risk relative to naked short options.

## When to use this strategy
- When the outlook is neutral to mildly directional.
- When the front-month premium is attractive relative to the back-month premium.
- When you want to benefit from time decay while controlling risk with the longer leg.
- When you can handle a multi-leg position across expirations.
- When implied volatility term structure supports the trade.

## When NOT to use this strategy
- When you expect a sharp directional move.
- When the term structure is unfavorable (front-month expensive relative to back-month).
- When the strikes or ratio make the position too risky.
- When liquidity is poor across the expirations.
- When you cannot manage multi-leg expiration risk.

## Advantages and disadvantages
### Advantages
- Higher premium potential than a pure calendar spread.
- Defined protection through the long-term leg.
- Flexible structure for neutral or directional views.
- Can be tailored with strike ratios.

### Disadvantages
- More complex than standard calendars.
- Requires careful monitoring of both expirations.
- Potential for asymmetric risk if the underlying moves strongly.
- Adjustment costs can be high.

## Risks
- The underlying may move away from the strike and hurt the short leg.
- Volatility shifts can damage the longer or shorter leg differently.
- The ratio introduces exposure beyond a pure calendar.
- Execution across expirations can be costly.

## Important formulas
- Maximum loss depends on the size of the short positions and long protection.
- Effective strike exposure = sum of short strike exposure - long strike exposure.
- Time decay benefit = theta(short front-month) - theta(long back-month)

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Sell two BANKNIFTY 44,000 calls expiring next week and buy one 44,000 call expiring next month.
- The front-month time decay provides premium, while the back-month call limits losses if BANKNIFTY rallies.
- The position is best if BANKNIFTY stays near 44,000 in the near-term.

## Common beginner mistakes
- Ignoring the term structure between expirations.
- Using too aggressive a ratio without enough long protection.
- Failing to monitor both expiration dates.
- Overlooking how small moves can affect the multiple legs.
- Believing the position is safer than it actually is because it includes a long option.

## Professional risk management tips
- Use conservative ratios until you understand how the position behaves.
- Monitor the front-month option as it approaches expiration.
- Be ready to roll or close the short leg if it becomes threatened.
- Tax the position in terms of total exposure, not just premium received.
- Understand the implied volatility levels of both legs before entry.

## Related strategies from other chapters
- Chapter 9: Calendar Spreads — base time spread structure.
- Chapter 6: Ratio Call Writing — ratio exposure without the calendar aspect.
- Chapter 28: Mathematical Applications — volatility and time-decay modeling.
- Chapter 23: Spreads Combining Calls and Puts — advanced mixed-payoff strategies.

## Keywords and tags
`ratio calendar spread`, `calendar spread`, `time decay`, `term structure`, `NIFTY`, `BANKNIFTY`, `hybrid strategy`, `option ratio`, `multi-leg strategy`, `volatility`

## Quick revision
- Combined ratio calendars sell more short options than long options across expirations.
- Best for neutral or mildly directional markets.
- Manage both expirations and watch volatility term structure.
- Adjust the short leg if the underlying moves significantly.
