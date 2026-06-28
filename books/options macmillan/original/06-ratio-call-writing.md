# Chapter 6: Ratio Call Writing

## Overview
Ratio call writing combines stock ownership and call selling in a ratio greater than 1:1 (e.g., 2 calls sold per 100 shares owned). It is a hybrid strategy with limited profit potential and upside risk, intended to take advantage of sideways or mildly bullish markets.

## Key Concepts
- Ratio writing blends covered and naked call writing: the position is partly covered and partly naked.
- The profit graph typically resembles a roof shape, with limited upside and a wide profit range.
- Neutral ratio writing seeks a balance between call premiums received and stock risk exposure.
- The strategy is often used when calls are perceived as cheap or the trader expects the stock to trade within a range.
- A variable ratio write (synthetic short strangle) uses different strikes to create a trapezoidal profit region.
- Delta adjustments and equivalent stock position calculations help maintain neutrality as prices move.

## Trading Logic
- Choose ratio writes when implied volatility is sufficient and the trader expects little large stock movement.
- Start with a common ratio like 2:1 and adjust based on the underlying stock price, option delta, and desired bullish/bearish bias.
- Evaluate break-even points: downside break-even at strike minus maximum profit points, upside break-even at strike plus maximum profit points.
- Use stock purchases or selling calls to adjust the ratio as the underlying moves, keeping the position as neutral as possible.
- Roll up or roll down written calls when the stock moves to the edge of the profit range.
- Monitor the position frequently and be prepared to adjust with delta-based calculations.

## Parameters and Decision Criteria
- Stock price and relative distance to chosen strikes
- Number of calls written relative to shares owned (ratio)
- Call delta and whether the position should be bullish, neutral, or bearish
- Implied volatility and time premium of the written calls
- Break-even range on upside and downside for the ratio position
- Required collateral and margin, including both covered and naked portions
- Expected profit range and acceptable follow-up actions

## Practical Advice
- Use ratio writing as a strategic neutral or mildly directional strategy, not for strongly trending stocks.
- If the underlying stock moves too far, adjust by rolling calls or changing the ratio rather than letting the position run unhedged.
- Beware that rolling for credit repeatedly can increase margin requirements and risk over time.
- Larger traders often maintain multiple ratio positions across different stocks to diversify the risk of dramatic moves.
- Compute equivalent stock position (ESP) from option delta to understand the net exposure of the overall position.
- If the stock moves sharply, consider changing the ratio to reduce exposure (e.g., from 2:1 to 1:1) by buying or selling stock/calls.

## Example Rules
- For a 2:1 ratio write with a stock price of 49 and calls sold at 6, downside break-even is 37 and upside break-even is 63.
- If the stock drifts toward the next strike or support/resistance, roll the position up or down to maintain neutrality.
- When the underlying is between the two strikes at expiration, the strategy can realize maximum profit.
- If calls become expensive and the stock rises significantly, reduce the ratio by buying stock or closing calls.
- When the stock falls significantly, increase the ratio by selling more calls or reducing stock exposure.

## Related Topics
- The variable ratio write is discussed as an extension of ratio writing using strikes at different levels to shape the profit curve.
- The comparison between ratio writing and reverse hedges/synthetic long straddles is presented in adjacent chapters.
- Break-even formulas and follow-up actions are also relevant to general option position management and delta hedging.
