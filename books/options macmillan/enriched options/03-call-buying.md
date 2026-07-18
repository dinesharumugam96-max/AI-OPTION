# Chapter 3: Call Buying

## Chapter summary
Call buying is a directional strategy that profits from expected advances in the underlying. This chapter explains how to select call contracts based on delta, time horizon, and volatility while balancing responsiveness and cost.

## Key concepts
- A call option gives the right to buy the underlying at the strike price before expiration.
- Delta measures the expected option price change for a one-point move in the underlying.
- Higher delta calls are more responsive to price moves but cost more premium.
- Lower delta calls are cheaper but require a larger move to become profitable.
- Time value is affected by both remaining days and implied volatility; longer-term options may cost more because of greater volatility exposure.

## Strategy explained simply
Buy a call when you expect the stock or index to rise enough to cover the premium paid. If the underlying moves higher, the call gains value and can be sold for a profit before expiration. The goal is to choose a strike and expiry that fit the expected move and the timeframe.

## When to use this strategy
- When you have a strong bullish outlook on the underlying.
- When you expect a directional move within a defined timeframe.
- When you want limited downside risk equal to the premium paid.
- When implied volatility is not excessively high relative to expected movement.
- When the underlying is liquid and option spreads are reasonable.

## When NOT to use this strategy
- When the outlook is neutral or uncertain.
- When implied volatility is very high and call premiums are inflated.
- When the expected move is too small to overcome the premium and time decay.
- When liquidity is low and bid/ask spreads are wide.
- When you cannot monitor the position or manage it before expiration.

## Advantages and disadvantages
### Advantages
- Limited loss equal to premium paid.
- Large upside leverage if the underlying rallies.
- Simpler risk profile than owning the underlying.
- Flexible entry with many strike and expiration choices.

### Disadvantages
- Premium decay (theta) works against long calls.
- The underlying must move enough within the option’s life.
- Profit potential is reduced if the move is slower than expected.
- High implied volatility increases cost and reduces probability of profit.

## Risks
- Time decay can erode value even if the underlying is slightly higher.
- The option can expire worthless if the underlying fails to reach the strike.
- Volatility drops can reduce option value even if price moves favorably.
- Early assignment is not a risk for long calls, but liquidity and execution risk still matter.

## Important formulas
- Break-even price = strike price + premium paid
- Intrinsic value = max(underlying price - strike price, 0)
- Time value = option price - intrinsic value

## Practical NIFTY / BANKNIFTY example
> Example is illustrative and not taken directly from the book.
- Buy a NIFTY 23,500 call expiring in one month for ₹220 premium.
- Break-even is 23,720.
- If NIFTY rises to 24,000, the call’s intrinsic value becomes ₹500, producing a gross gain before transaction costs.
- Exit before expiration if the move is strong or if implied volatility declines.

## Common beginner mistakes
- Buying far out-of-the-money calls without a strong expected move.
- Ignoring the impact of time decay on near-term options.
- Choosing strikes based only on low cost rather than probability of profit.
- Failing to consider implied volatility and premium inflation.
- Holding through expiration hoping for a last-minute move.

## Professional risk management tips
- Set a maximum loss and a profit target before entering.
- Choose strikes and expirations aligned with the expected move timeframe.
- Monitor implied volatility and adjust if it falls sharply.
- Avoid overleveraging a single position or underlying.
- Use position size that matches risk tolerance and account size.

## Related strategies from other chapters
- Chapter 2: Covered Call Writing — alternate income strategy with stock ownership.
- Chapter 5: Naked Call Writing — sells calls instead of buys.
- Chapter 7: Bull Spreads Using Call Options — defined-risk bullish alternative.
- Chapter 28: Mathematical Applications — pricing and volatility models.

## Keywords and tags
`call buying`, `directional option`, `delta`, `premium`, `break-even`, `time decay`, `NIFTY`, `BANKNIFTY`, `volatility`, `option selection`, `risk management`

## Quick revision
- Call buying is bullish and limited-risk.
- Use high delta for responsiveness; low delta for cheaper exposure.
- Break-even = strike + premium.
- Time decay is the biggest enemy for long calls.
- Manage with stops, profit targets, and implied volatility awareness.
