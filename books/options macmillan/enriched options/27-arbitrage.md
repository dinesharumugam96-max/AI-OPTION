# Chapter 27: Arbitrage

## Chapter summary
This chapter covers options arbitrage, including put-call parity, dividend-driven trades, conversions, reversals, and box spreads. It explains how traders can exploit pricing inefficiencies while managing execution and financing risks.

## Key concepts
- Put-call parity defines a fundamental relationship between calls, puts, stock, and strike price.
- Dividend arbitrage exploits mispriced options around expected dividend payments.
- Conversions and reversals create synthetic long or short stock with minimal risk.
- Box spreads lock in financing returns through offsetting option positions.
- Arbitrage relies on precise pricing and near-riskless execution.

## Strategy explained simply
Identify where options and stock prices deviate from theoretical relationships, and trade the imbalance so the position should converge to a known value over time. Proper execution and cost control are crucial.

## When to use this strategy
- When put-call parity or other pricing relationships are mispriced.
- When dividends or interest rate assumptions create arbitrage opportunities.
- When you can execute multiple legs quickly and with low cost.
- When you want a low-risk, relative-value trade.
- When you understand the financing and settlement requirements.

## When NOT to use this strategy
- When transaction costs wipe out the expected arbitrage profit.
- When liquidity is too low.
- When execution risk is high.
- When financing rates or dividend assumptions are uncertain.
- When the pricing mismatch may persist due to structural reasons.

## Advantages and disadvantages
### Advantages
- Can produce low-risk returns if executed correctly.
- Relies on measurable pricing relationships.
- Useful for professional traders with good execution.
- Can take advantage of short-term mispricings.

### Disadvantages
- Execution and financing costs are critical.
- Mispricing may persist longer than expected.
- Requires precise, often multi-leg trading.
- Not suitable for most retail traders without the right infrastructure.

## Risks
- Execution risk and slippage.
- Financing and carry costs may erode profit.
- Dividend estimates may be wrong or change.
- Options may have liquidity or settlement issues.
- Regulatory or corporate action events can alter outcomes.

## Important formulas
- Put-call parity: call - put = stock - strike * e^{-rt}
- Conversion = long stock + long put - short call
- Reversal = short stock + long call - short put
- Box spread value = strike difference * discount factor
- Risk-adjusted arbitrage return = theoretical value - actual cost

## Practical NIFTY / BANKNIFTY example
> Example is illustrative.
- Use NIFTY options around a known dividend event or index futures financing cost.
- Compare the synthetic stock constructed from long call + short put to actual stock/futures prices.
- If there is a consistent mispricing, execute the conversion or reversal to lock in the spread.

## Common beginner mistakes
- Ignoring transaction and financing costs.
- Assuming arbitrage is always easy.
- Using illiquid strikes or expiration dates.
- Mis-reading dividend timing or interest assumptions.
- Over-leveraging a “riskless” opportunity.

## Professional risk management tips
- Confirm all pricing inputs before executing.
- Use tight execution and low-cost venues.
- Monitor financing rates and dividend schedules.
- Keep position sizes conservative relative to capital.
- Close arbitrage positions promptly when convergence occurs.

## Related strategies from other chapters
- Chapter 21: Synthetic Stock Positions — replicating stock with options.
- Chapter 26: Buying Options and Treasury Bills — fixed-income option pairing.
- Chapter 28: Mathematical Applications — valuation and parity relationships.
- Chapter 40: Advanced Concepts — professional structured trading techniques.

## Keywords and tags
`arbitrage`, `put-call parity`, `conversion`, `reversal`, `box spread`, `NIFTY`, `BANKNIFTY`, `dividend arbitrage`, `option pricing`, `relative value`

## Quick revision
- Arbitrage trades exploit pricing mismatches in options and stock relationships.
- Execution and cost control are critical.
- Use parity formulas and synthetic positions to identify opportunities.
- Keep risk small and close positions on convergence.
