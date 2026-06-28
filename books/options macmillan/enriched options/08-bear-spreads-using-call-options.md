# Chapter 8: Bear Spreads Using Call Options

## Chapter summary
Bear spreads using call options are bearish credit spreads that profit when the underlying falls or remains below a short strike. The chapter defines the structure, explains strike selection, and emphasizes the limited-risk profile of this strategy.

## Key concepts
- A bear call spread is formed by selling a lower-strike call and buying a higher-strike call with the same expiration.
- The strategy receives a net credit and has limited risk equal to the strike width minus credit.
- Maximum profit occurs when both calls expire worthless.
- Strike spacing and implied volatility determine the trade’s risk/reward.

## Strategy explained simply
Sell a closer strike call and buy a further strike call to cap risk. You keep the premium if the underlying stays below the sold strike. If the underlying rises above the sold strike, the bought call limits your loss.

## When to use this strategy
- When bearish or neutral on the underlying.
- When implied volatility is elevated and call premium is attractive.
- When you want limited downside risk and a defined loss.
- When the underlying is unlikely to rally above the short strike.
- When you prefer credit strategies that can profit from time decay.

## When NOT to use this strategy
- When you expect a strong bullish move.
- When the short strike is too close to the current price.
- When implied volatility is too low to justify the spread.
- When you cannot manage the spread as expiration approaches.
- When the underlying has significant event risk that could spike the price.

## Advantages and disadvantages
### Advantages
- Defined risk and defined reward.
- Immediate premium income.
- Lower margin than a naked short call.
- Works well in neutral to mildly bearish markets.

### Disadvantages
- Profit is limited to the credit received.
- Losses occur if the underlying rallies above the short strike.
- The strategy can still lose money if implied volatility rises.
- Requires monitoring near the short strike and expiration.

## Risks
- Losses increase if the underlying rallies strongly.
- Margin requirements can rise with adverse stock movement.
- Early assignment is possible if the short call becomes deep in the money.
- The position can be difficult to adjust if the market moves rapidly.

## Important formulas
- Maximum profit = net credit received
- Maximum risk = strike width - net credit
- Break-even price = short strike + net credit

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Sell a BANKNIFTY 44,000 call and buy a 44,500 call, receiving ₹120 net credit.
- Maximum profit is ₹120 if BANKNIFTY stays below 44,000.
- Maximum loss is ₹380 if BANKNIFTY finishes above 44,500.
- Break-even is 44,120.

## Common beginner mistakes
- Selling the short call too close to the current price.
- Ignoring the need to cap risk with the long call.
- Failing to calculate the break-even correctly.
- Letting the spread remain open when the market moves sharply against it.
- Overlooking the probability of early exercise on the short leg.

## Professional risk management tips
- Choose strike pairs that fit the expected range and risk tolerance.
- Close or roll the spread before the short call becomes too risky.
- Monitor underlying price movement and option Greeks.
- Use the credit as a guide, but focus on the total risk profile.
- Avoid repeated credit rolls that extend risk indefinitely.

## Related strategies from other chapters
- Chapter 5: Naked Call Writing — contrast with uncovered selling.
- Chapter 7: Bull Spreads Using Call Options — inverse, defined-risk bull structure.
- Chapter 9: Calendar Spreads — time-based alternative with neutral bias.
- Chapter 11: Ratio Call Spreads — hybrid structure with asymmetric exposure.

## Keywords and tags
`bear call spread`, `credit spread`, `limited risk`, `call options`, `BANKNIFTY`, `NIFTY`, `option strategy`, `implied volatility`, `strike selection`, `risk management`

## Quick revision
- Bear call spreads sell a lower-strike call and buy a higher-strike call.
- The trade profits if the underlying stays below the short strike.
- Maximum loss is capped at the strike width minus credit.
- Monitor the short strike and consider rolling or closing if the market rallies.
