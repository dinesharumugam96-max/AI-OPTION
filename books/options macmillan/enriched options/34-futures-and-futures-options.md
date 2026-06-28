# Chapter 34: Futures and Futures Options

## Chapter summary
This chapter introduces futures contracts and options on futures, explaining their mechanics, pricing, and how they are traded. It provides a foundation for using futures-based options in speculation and hedging.

## Key concepts
- Futures are standardized contracts obligating delivery or cash settlement at a future date.
- Options on futures grant the right to assume a futures position at a predetermined price.
- Futures options combine the leverage of futures with option optionality.
- Futures pricing reflects cost of carry, interest rates, and dividend expectations.
- Settlement conventions differ from equity options and must be understood.

## Strategy explained simply
Trade futures options when you want leveraged exposure to a commodity, index, or financial contract without taking an immediate futures position. Use the option leg to control downside while preserving upside optionality.

## When to use this strategy
- When you want exposure to futures markets with limited option risk.
- When managing directional or spread exposure in commodities, indices, or rates.
- When you need a hedge against futures position moves.
- When you want to avoid owning the underlying asset directly.
- When futures liquidity is strong and pricing is favorable.

## When NOT to use this strategy
- When you prefer direct futures exposure without option cost.
- When option premiums are too expensive.
- When you are unfamiliar with futures settlement conventions.
- When the contract’s margin or rollover cost is excessive.
- When liquidity in the relevant futures option is poor.

## Advantages and disadvantages
### Advantages
- Leverage with limited downside risk.
- Access to futures exposure through options.
- Useful for both speculative and hedging applications.
- Often liquid in major futures markets.

### Disadvantages
- Requires understanding futures pricing and settlement.
- Option premiums can be higher for volatile futures.
- Timing and implied volatility matter significantly.
- Rollover and expiration mechanics can add complexity.

## Risks
- Futures option values can move sharply with underlying futures prices.
- Volatility spikes can increase option cost and margin.
- Settlement differences can create unexpected payoff behavior.
- Carry and financing risks affect futures pricing.

## Important formulas
- Futures price = spot × e^{(r - d)T}
- Option payoff = max(0, futures price - strike) for calls and max(0, strike - futures price) for puts
- Cost of carry = storage/financing costs built into futures pricing
- Option premium = intrinsic value + extrinsic value

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Buy a BANKNIFTY futures option to gain leveraged exposure to the futures contract.
- Use a call option if expecting a rise, or a put if expecting a decline.
- If the futures price moves favorably, the option gains value while limiting loss to the premium.

## Common beginner mistakes
- Confusing futures options with equity options.
- Ignoring futures settlement and expiry mechanics.
- Using options on illiquid futures.
- Forgetting that futures involve a different orientation of carry costs.
- Underestimating the impact of implied volatility.

## Professional risk management tips
- Know the contract specifications and cash settlement rules.
- Choose liquid futures options for execution.
- Use futures options for targeted exposure, not broad speculation.
- Monitor both futures and option prices as expiry nears.
- Understand how roll and margin affect the trade.

## Related strategies from other chapters
- Chapter 35: Futures Option Strategies for Futures Spreads — advanced futures option structures.
- Chapter 29: Index Option Products and Futures — cross-product comparison.
- Chapter 27: Arbitrage — futures and option mispricing.
- Chapter 40: Advanced Concepts — professional futures strategies.

## Keywords and tags
`futures options`, `futures contracts`, `NIFTY`, `BANKNIFTY`, `options on futures`, `hedging`, `speculation`, `carry cost`, `settlement`, `option strategy`

## Quick revision
- Futures options combine futures leverage with option protection.
- Understand futures pricing and settlement conventions.
- Use them for targeted hedges or speculative exposure.
- Manage implied volatility and rollover effects.
