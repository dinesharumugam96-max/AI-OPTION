# Chapter 14: Diagonalizing a Spread

## Chapter summary
Diagonal spreads combine options with different strikes and different expirations to create flexible directional or neutral positions. This chapter covers construction, strike selection, and active management of these blended time-and-price strategies.

## Key concepts
- A diagonal spread buys a longer-dated option and sells a shorter-dated option at a different strike.
- It is a hybrid of a calendar spread and a vertical spread.
- The strategy can be bullish, bearish, or neutral depending on strike placement.
- The longer-term option provides time and optionality, while the short-term option generates premium.
- Managing the short leg expiration is central to the trade’s success.

## Strategy explained simply
Buy a longer-dated option at one strike and sell a shorter-dated option at a different strike. The long option gives you a directional bias or protection, while the short option helps pay for it. The trade aims to benefit from time decay on the short leg and favorable movement of the underlying.

## When to use this strategy
- When you want a directional bias with some time decay benefit.
- When you expect a moderate move rather than a large trend.
- When you want to control risk with a longer-term support leg.
- When market conditions favor a multi-expiration trade.
- When you can manage the short leg’s expiration.

## When NOT to use this strategy
- When you expect a large, fast-moving trend.
- When the short-term option is too expensive.
- When strike spacing does not align with your outlook.
- When liquidity is poor across the chosen expirations.
- When you are not prepared to roll or adjust the shorter leg.

## Advantages and disadvantages
### Advantages
- Flexible directional exposure.
- Can reduce cost by selling shorter-term premium.
- Offers more control than a simple long option.
- Combines time decay with a directional view.

### Disadvantages
- More complex than simple verticals or calendars.
- Requires monitoring of multiple expirations.
- Execution costs may be higher.
- The position can react unpredictably to volatility shifts.

## Risks
- The underlying may move outside the intended range.
- Volatility changes can affect the long and short legs differently.
- The short leg can become threatened near expiration.
- Adjustment costs can add up if the position requires rolling.

## Important formulas
- Net debit = long option premium - short option premium
- Effective delta ≈ delta(long) - delta(short)
- Break-even depends on the long-leg strike, short-leg strike, and net cost

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Buy a NIFTY 23,000 call expiring in two months and sell a 23,500 call expiring next week.
- If NIFTY rises moderately toward 23,500, the position can gain value while the front-month premium decays.
- Roll the 23,500 short call if it becomes too close to the underlying.

## Common beginner mistakes
- Mis-understanding the hybrid nature of the trade.
- Choosing strikes without considering both time and price risk.
- Ignoring the effect of implied volatility across expirations.
- Letting the short leg expire in the money unintentionally.
- Failing to size the position for adjustment costs.

## Professional risk management tips
- Define your directional bias clearly before selecting strikes.
- Keep the long leg as protection and the short leg as premium.
- Roll the short leg proactively if the underlying moves toward the strike.
- Use the diagonal only when both expirations have good liquidity.
- Track the net delta and gamma exposure through the trade.

## Related strategies from other chapters
- Chapter 9: Calendar Spreads — same expiration difference but same strike.
- Chapter 7: Bull Spreads Using Call Options — simpler vertical alternative.
- Chapter 13: Reverse Spreads — more aggressive term-structure variant.
- Chapter 28: Mathematical Applications — modeling multi-expiration risk.

## Keywords and tags
`diagonal spread`, `multi-expiration`, `option hybrid`, `NIFTY`, `BANKNIFTY`, `directional strategy`, `time decay`, `strike selection`, `risk management`, `option Greeks`

## Quick revision
- Diagonal spreads buy long-term options and sell short-term options at different strikes.
- Best when you want a directional tilt plus time decay.
- Manage the short leg as expiration approaches.
- Monitor volatility and adjust if the underlying moves strongly.
