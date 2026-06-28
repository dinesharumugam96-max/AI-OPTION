# Chapter 15: Put Option Raises

## Chapter summary
This chapter explains the forces that drive put option prices, especially the impact of dividends, time, and volatility. It provides essential context for using puts in speculative, protective, and synthetic stock positions.

## Key concepts
- Put options give the right to sell the underlying at a strike price.
- Put prices move opposite the underlying’s price and rise with higher volatility.
- Dividends increase put value by lowering the expected future stock price.
- Time decay and interest rates also affect put premiums.
- Understanding put pricing is crucial for selecting and managing put-based strategies.

## Strategy explained simply
A put becomes more valuable when the underlying falls, when volatility rises, or when dividends are expected. Traders use this knowledge to pick the right put strike, expiration, and trade structure for either protection or directional bearish exposure.

## When to use this knowledge
- When you are buying or writing puts.
- When you want to compare puts to equivalent stock positions.
- When dividends are material to the trade.
- When selecting protective puts for long stock.
- When analyzing option pricing differences across expirations.

## When NOT to use this knowledge
- As a standalone strategy without applying it to real trades.
- When you ignore dividends in underlying stocks that do pay them.
- When you assume all puts behave like calls.
- When you overlook the effect of time decay on short-dated puts.
- When you fail to use implied volatility in pricing decisions.

## Advantages and disadvantages
### Advantages
- Provides a foundation for informed put trading.
- Helps identify fair value in put prices.
- Improves comparison between puts, stock, and synthetic positions.
- Makes dividend-sensitive option pricing easier to understand.

### Disadvantages
- The topic is conceptual, not a direct trade.
- Puts still require active decisions when used in strategies.
- Misunderstanding dividends or volatility can lead to poor pricing choices.

## Risks
- Mispricing puts relative to dividends can lead to poor trades.
- Confusing intrinsic versus extrinsic value encourages wrong strategies.
- Ignoring volatility changes can cause unexpected losses.
- Failing to account for early exercise risk on deep in-the-money puts.

## Important formulas
- Put value = intrinsic value + time value
- Put-call parity: put - call = strike * e^{-rt} - spot + present value(dividends)
- Dividend impact on put premium = expected dividend payments discounted to present value

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- A BANKNIFTY trader expects a dividend-like event in the index futures and observes higher put premiums for nearby strikes.
- Understanding why the 43,000 put is richer than the 42,000 put helps choose which strike to buy for protection.
- The trader adjusts strike selection based on implied volatility and expected event impact.

## Common beginner mistakes
- Treating puts as if they were priced the same as calls.
- Ignoring the effect of dividends on put value.
- Using only the strike and underlying price when selecting puts.
- Forgetting that time value can dominate for out-of-the-money puts.
- Assuming put-call parity never holds in practice.

## Professional risk management tips
- Analyze implied volatility and dividend expectations before buying puts.
- Use put pricing knowledge to compare protective puts versus collars.
- Remember that deep in-the-money puts may be subject to early exercise.
- Consider synthetic equivalents when evaluating cost and exposure.
- Keep trades simple until you are comfortable with option pricing drivers.

## Related strategies from other chapters
- Chapter 16: Put Option Buying — applies put pricing to actual purchases.
- Chapter 17: Put Buying with Stock Ownership — uses pricing to build protection.
- Chapter 22: Basic Put Spreads — uses put pricing to construct spreads.
- Chapter 28: Mathematical Applications — option pricing fundamentals.

## Keywords and tags
`put pricing`, `put option`, `dividends`, `time decay`, `put-call parity`, `NIFTY`, `BANKNIFTY`, `volatility`, `option mechanics`, `protective puts`

## Quick revision
- Put price is driven by intrinsic value, time value, volatility, and dividends.
- Dividends make puts more expensive relative to equivalent calls.
- Understanding put pricing improves trade selection and risk assessment.
