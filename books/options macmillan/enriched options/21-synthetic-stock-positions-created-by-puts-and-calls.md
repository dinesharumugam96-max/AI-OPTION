# Chapter 21: Synthetic Stock Positions Created by Puts and Calls

## Chapter summary
This chapter explains how options can replicate stock ownership or short exposure through synthetic positions. It covers the construction, margin implications, and practical uses of synthetic long and synthetic short structures.

## Key concepts
- A synthetic long position is built by buying a call and selling a put at the same strike and expiration.
- A synthetic short position is built by selling a call and buying a put.
- Synthetic positions mimic stock payoff while often requiring different capital or margin.
- They can be used for capital efficiency, tax planning, or to exploit pricing differences.
- Understanding put-call parity is important for rational synthetic construction.

## Strategy explained simply
Use options to create the same payoff as owning or shorting the underlying. Synthetic long is like owning the stock, while synthetic short is like being short the stock. The advantage is flexibility in capital usage and exposure management.

## When to use this strategy
- When you want stock exposure without holding actual shares.
- When margin or capital efficiency is important.
- When you want to offset an existing position synthetically.
- When you expect pricing inefficiencies in options or dividends.
- When you need a specific directional exposure with limited cash.

## When NOT to use this strategy
- When actual stock ownership is preferable for simplicity.
- When dividends or corporate actions make the synthetic position more complex.
- When options liquidity is poor.
- When margin rules make the synthetic position disadvantageous.
- When pricing deviates significantly from put-call parity.

## Advantages and disadvantages
### Advantages
- Can replicate stock exposure with options.
- Offers potential capital efficiency.
- Flexible adjustment of exposure and timing.
- Can exploit pricing inefficiencies.

### Disadvantages
- Requires option liquidity and careful pricing.
- Synthetic exposure can be more complex than owning stock.
- Margin may still be required.
- Dividend and financing effects may differ.

## Risks
- The synthetic position still carries directional stock risk.
- Early exercise of American options can alter the position.
- Implied volatility and pricing mismatches can affect strategy performance.
- Calls and puts may not be priced perfectly, creating basis risk.

## Important formulas
- Synthetic long = long call + short put
- Synthetic short = short call + long put
- Put-call parity: call - put = stock - strike * e^{-rt}
- Net premium = cost of call - premium from put (for synthetic long)

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Buy one 23,000 NIFTY call and sell one 23,000 NIFTY put to create synthetic long exposure.
- This position behaves similarly to owning 100 shares of the equivalent index exposure.
- Compare the synthetic margin and cost to holding the actual index product.

## Common beginner mistakes
- Treating synthetic position construction as a free arbitrage.
- Ignoring put-call parity and pricing differences.
- Failing to account for dividends or financing costs.
- Using synthetic positions with illiquid strikes.
- Overlooking the need for active management if one leg moves against you.

## Professional risk management tips
- Use synthetic positions when there is a clear capital or exposure benefit.
- Monitor option pricing and maintain the same strike and expiration for parity.
- Understand the dividend and interest implications.
- Keep synthetic trades small until you understand margin.
- Close or convert the position if it becomes mispriced relative to underlying stock.

## Related strategies from other chapters
- Chapter 2: Covered Call Writing — actual stock plus call income comparison.
- Chapter 5: Naked Call Writing — short synthetic short counterpart.
- Chapter 17: Put Buying with Stock Ownership — protective versus synthetic exposures.
- Chapter 28: Mathematical Applications — put-call parity foundations.

## Keywords and tags
`synthetic stock`, `synthetic long`, `synthetic short`, `put-call parity`, `NIFTY`, `BANKNIFTY`, `option replication`, `margin efficiency`, `directional exposure`, `option strategy`

## Quick revision
- Synthetic long = long call + short put.
- Synthetic short = short call + long put.
- These structures mimic stock payoffs with option-based exposure.
- Consider capital, dividend, and liquidity effects.
