# Chapter 23: Spreads Combining Calls and Puts

## Chapter summary
This chapter covers option spreads that combine calls and puts, such as butterflies, condors, and iron condors. It explains how these mixed structures can create defined-risk payoffs for neutral or directional market views.

## Key concepts
- Combining calls and puts builds complex payoff shapes with controlled risk.
- Iron condors use both calls and puts to create a wide neutral range.
- Butterflies focus risk around a target price near expiration.
- These structures often involve multiple strikes and legs.
- Volatility and range expectations drive the choice of spread type.

## Strategy explained simply
Use calls and puts together to create a payoff zone that matches your market forecast. Condors and iron condors profit if the underlying stays within a range, while butterflies profit if the underlying lands near the center strike.

## When to use this strategy
- When the outlook is neutral or range-bound.
- When you want defined risk with limited reward.
- When you can handle multi-leg execution.
- When implied volatility justifies the spread width.
- When you want a structured payoff that fits a specific price target.

## When NOT to use this strategy
- When a strong directional trend is expected.
- When liquidity is poor across multiple strikes.
- When premiums are too low to justify commissions.
- When you cannot manage multiple option legs.
- When you need a simple single-leg strategy.

## Advantages and disadvantages
### Advantages
- Defined risk and flexible payoff shapes.
- Can be tailored for range-bound or target-price outlooks.
- Often cheaper than equivalent single-leg derivatives.
- Allows precise control over profit zones.

### Disadvantages
- More complex to construct and manage.
- Requires multiple legs, increasing transaction costs.
- Profit is limited and depends on precise pricing.
- Adjustment can be tricky if the underlying moves outside the range.

## Risks
- The underlying may move outside the defined profit range.
- Volatility changes can affect the spread value.
- Execution risk is higher with multiple legs.
- Early exercise or assignment can complicate the position.

## Important formulas
- Iron condor max profit = premium collected - transaction costs
- Iron condor max loss = difference in strike widths - net credit
- Butterfly max profit = wing width - net debit
- Butterfly max loss = net debit
- Break-even points depend on strikes and net premium

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Construct an iron condor by selling a NIFTY 23,500 call and a 23,000 put, while buying a 24,000 call and a 22,500 put.
- The trade profits if NIFTY stays between 23,000 and 23,500.
- A butterfly could be built with calls or puts around a target strike to capture price stability.

## Common beginner mistakes
- Building spreads that are too wide or too tight for the expected move.
- Ignoring the impact of commissions on multi-leg trades.
- Overlooking the need for adjustment if the underlying leaves the range.
- Assuming all mixed spreads behave like simple verticals.
- Failing to use the right structure for the market outlook.

## Professional risk management tips
- Choose the structure that matches your outlook and volatility assumptions.
- Keep leg quantities balanced and liquid.
- Monitor the range and adjust before the position becomes one-sided.
- Use defined exits for losses and profit targets.
- Compare iron condors and butterflies to see which gives the best risk/reward for the scenario.

## Related strategies from other chapters
- Chapter 9: Calendar Spreads — time-based alternative for stable markets.
- Chapter 10: The Butterfly Spread — single-side butterfly structure.
- Chapter 22: Basic Put Spreads — put-based spread alternatives.
- Chapter 40: Advanced Concepts — complex mixed-strategy risk management.

## Keywords and tags
`butterfly`, `condor`, `iron condor`, `mixed option spread`, `NIFTY`, `BANKNIFTY`, `defined risk`, `range trading`, `volatility`, `multi-leg strategy`

## Quick revision
- Mixed call-and-put spreads create defined payoff zones.
- Iron condors profit in a range; butterflies target a specific price.
- Manage multi-leg execution and volatility carefully.
- Use the structure that best matches market outlook.
