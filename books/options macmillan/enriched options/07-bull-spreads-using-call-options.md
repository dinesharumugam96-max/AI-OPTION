# Chapter 7: Bull Spreads Using Call Options

## Chapter summary
Bull spreads using call options are defined-risk bullish trades created with a long call at a lower strike and a short call at a higher strike. The chapter explains how to balance profit potential with limited risk and how to choose the right aggressiveness for the outlook.

## Key concepts
- A bull call spread is a debit spread with a long call and a short call of the same expiration.
- The position has limited maximum profit equal to the strike width minus net premium.
- Maximum loss is limited to the net premium paid.
- Strike selection determines how aggressive or conservative the spread is.
- Higher-delta spreads are more aggressive, while lower-delta spreads are more conservative.

## Strategy explained simply
Buy a call at a lower strike and sell another call at a higher strike. You pay a net premium, but your risk is capped. The spread profits when the underlying rises toward the short call strike, and your gain is limited to the difference between strikes.

## When to use this strategy
- When the outlook is moderately bullish.
- When you want defined risk instead of a naked long call.
- When your target move is within a specific strike range.
- When implied volatility is moderate or you want to reduce cost.
- When you prefer limited loss and defined reward.

## When NOT to use this strategy
- When you expect an explosive rally far above the short strike.
- When you want pure upside leverage without restriction.
- When the premium difference between strikes is too low to justify the trade.
- When you cannot close or adjust before expiration.
- When implied volatility is unusually high and the spread is expensive.

## Advantages and disadvantages
### Advantages
- Defined risk and defined reward.
- Lower cost than buying a long call alone.
- Helps manage volatility and time decay.
- Easy to understand and execute.

### Disadvantages
- Profit is capped at the short strike.
- The long call’s upside is offset by the short call.
- Gains can be modest if the underlying does not reach the short strike.
- May still lose the entire premium if the underlying stays below the long strike.

## Risks
- The underlying may fail to move enough before expiration.
- Time decay works against the net debit.
- Implied volatility drops can reduce the spread’s value.
- Early assignment of the short call is possible if it is deep in the money.

## Important formulas
- Maximum profit = strike width - net premium paid
- Maximum loss = net premium paid
- Break-even price = long strike + net premium paid

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Buy a NIFTY 23,000 call and sell a 23,500 call for a net debit of ₹120.
- Maximum profit is ₹380 per unit if NIFTY finishes at or above 23,500.
- Maximum loss is ₹120 if NIFTY stays below 23,000.
- Break-even is 23,120.

## Common beginner mistakes
- Choosing too narrow a spread and limiting profit unnecessarily.
- Forgetting that the short call caps upside.
- Ignoring transaction costs relative to expected gain.
- Holding through expiration with no plan for assignment.
- Using a bullish spread when the outlook is only slightly positive.

## Professional risk management tips
- Pick strikes that match the expected move and desired aggressiveness.
- Monitor the spread as the underlying approaches the short strike.
- Close or roll the spread before expiration if the outlook changes.
- Avoid leaving the short call deep in the money if assignment would be difficult.
- Use position size consistent with the premium at risk.

## Related strategies from other chapters
- Chapter 3: Call Buying — compare to a naked long call.
- Chapter 5: Naked Call Writing — contrast defined-risk buying with high-risk selling.
- Chapter 11: Ratio Call Spreads — another way to structure bullish exposure.
- Chapter 39: Volatility Trading Techniques — understand how volatility affects spread value.

## Keywords and tags
`bull spread`, `call spread`, `defined risk`, `debit spread`, `NIFTY`, `BANKNIFTY`, `option strategy`, `strike selection`, `premium`, `risk management`

## Quick revision
- Bull spreads buy a lower strike call and sell a higher strike call.
- Risk = net premium; reward = strike width minus premium.
- Use when moderately bullish and you want defined risk.
- Close or adjust before expiration if needed.
