# Master Strategies — Options as a Strategic Investment

This master strategy reference distills the strategy explanations, use cases, risks, and distinguishing features found in the enriched chapter summaries.

## 1. Conservative income and protection strategies

### Covered Call Writing
- Buy a stock and sell a call against it to generate premium income.
- Best when the outlook is neutral to mildly bullish.
- Pros: income generation, lowered cost basis, defined upside.
- Cons: caps upside, retains downside stock risk, requires active management.
- Key risk: assignment if stock rallies above strike.
- Source: [Chapter 2](../enriched options/02-covered-call-writing.md)

### Protective Put
- Keep stock ownership and buy a put to cap downside.
- Best when you want downside protection while retaining upside.
- Pros: defined downside, simple hedge.
- Cons: premium cost, reduced returns if stock rises modestly.
- Key risk: expensive insurance if implied volatility is high.
- Source: [Chapter 17](../enriched options/17-put-buying-with-stock-ownership.md)

### Naked Call Writing
- Sell a call without owning the underlying to collect premium.
- Best when you expect the underlying to stay below the strike.
- Pros: immediate premium income.
- Cons: unlimited risk if the underlying rallies.
- Key risk: margin and assignment exposure.
- Source: [Chapter 5](../enriched options/05-naked-call-writing.md)

### Put Writing
- Sell a put to receive premium and potentially buy the stock at an effective discount.
- Best when you are neutral to mildly bullish and willing to own the underlying.
- Pros: income generation, potential stock acquisition at lower cost.
- Cons: downside risk if the underlying falls below the strike.
- Key risk: assignment and margin if the underlying declines.
- Source: [Chapter 19](../enriched options/19-sale-of-a-put.md)

## 2. Directional and leveraged strategies

### Call Buying
- Buy a call to profit from an expected upward move.
- Best when you expect a strong bullish move in a defined timeframe.
- Pros: limited loss, leveraged upside.
- Cons: time decay and the need for movement.
- Key risk: implied volatility collapse or lack of price movement.
- Source: [Chapter 3](../enriched options/03-call-buying.md)

### Put Buying
- Buy a put for bearish directional exposure.
- Best when you expect a meaningful decline.
- Pros: defined risk, leveraged downside.
- Cons: time decay and premium cost.
- Key risk: the underlying may not fall enough before expiration.
- Source: [Chapter 16](../enriched options/16-put-option-buying.md)

### Synthetic Long/Short
- Use option combinations to replicate stock exposure.
- Best when you want capital-efficient directional exposure or to exploit pricing differences.
- Pros: flexible exposure, can mimic stock payoff.
- Cons: complexity, margin, and parity risk.
- Key risk: pricing mismatches and dividend/financing effects.
- Source: [Chapter 21](../enriched options/21-synthetic-stock-positions-created-by-puts-and-calls.md)

### Other Call Buying Strategies
- Use long calls to protect short stock or create conditional hedges.
- Best when short stock needs protection or you want volatility exposure without outright long stock.
- Pros: risk-managed short exposure, potential margin benefits.
- Cons: premium cost and complexity.
- Key risk: strike selection and managing the combined position.
- Source: [Chapter 4](../enriched options/04-other-call-buying-strategies.md)

## 3. Spread strategies with defined risk

### Bull Call Spread
- Buy a lower strike call and sell a higher strike call.
- Best when the outlook is moderately bullish.
- Pros: defined risk, lower cost than long call.
- Cons: capped upside.
- Key risk: the underlying not moving enough.
- Source: [Chapter 7](../enriched options/07-bull-spreads-using-call-options.md)

### Bear Call Spread
- Sell a lower strike call and buy a higher strike call.
- Best when the outlook is bearish or neutral.
- Pros: defined risk and credit income.
- Cons: limited profit and loss if the underlying rallies.
- Key risk: strong upside move.
- Source: [Chapter 8](../enriched options/08-bear-spreads-using-call-options.md)

### Calendar Spread
- Buy a longer-dated option and sell a shorter-dated option at the same strike.
- Best in neutral or slightly biased markets with favorable time decay.
- Pros: time decay advantage, defined risk.
- Cons: sensitive to volatility shifts and expiration management.
- Key risk: sharp underlying moves away from the strike.
- Source: [Chapter 9](../enriched options/09-calendar-spreads.md)

### Butterfly Spread
- Combine long and short calls around a central strike.
- Best when you expect little movement and want a defined profit zone.
- Pros: limited risk, targeted payoff.
- Cons: modest profit if the underlying moves outside the wings.
- Key risk: underlying moves too far from the target.
- Source: [Chapter 10](../enriched options/10-butterfly-spread.md)

### Ratio Call Spread
- Buy fewer calls and sell more calls at higher strikes.
- Best in neutral to mildly bullish markets with willingness to accept asymmetric risk.
- Pros: extra premium and some upside.
- Cons: risk above short strikes.
- Key risk: strong rallies beyond the short calls.
- Source: [Chapter 11](../enriched options/11-ratio-call-spreads.md)

### Ratio Calendar Spread
- Combine calendar and ratio structures by selling more near-term options than long-term options.
- Best when term structure supports the trade and you can manage multi-leg expiry risk.
- Pros: higher premium, controlled risk via long-term protection.
- Cons: complexity and asymmetric exposure.
- Key risk: unfavorable term structure and sharp moves.
- Source: [Chapter 12](../enriched options/12-combining-calendar-and-ratio-spreads.md)

### Reverse Spread
- Sell longer-term or extra short options relative to what you buy.
- Best as a contrarian view on volatility term structure.
- Pros: can profit if long-term premium is rich and the underlying stays stable.
- Cons: asymmetric and potentially large risk.
- Key risk: strong directional moves or volatility spikes.
- Source: [Chapter 13](../enriched options/13-reverse-spreads.md)

### Diagonal Spread
- Buy a longer-term option and sell a shorter-term option at a different strike.
- Best when you want directional bias with some time decay benefit.
- Pros: flexible exposure and premium offset.
- Cons: multi-expiration complexity.
- Key risk: managing the short leg near expiration.
- Source: [Chapter 14](../enriched options/14-diagonalizing-a-spread.md)

## 4. Volatility and direction-neutral strategies

### Long Straddle / Strangle
- Buy a call and put together for pure volatility exposure.
- Best before expected big events or when direction is uncertain.
- Pros: profit from large moves in either direction.
- Cons: heavy time decay and premium cost.
- Key risk: low volatility / lack of movement.
- Source: [Chapter 18](../enriched options/18-buying-puts-with-call-purchases.md)

### Short Straddle
- Sell both a call and a put at the same strike.
- Best when the outlook is neutral and implied volatility is high.
- Pros: premium income if the underlying remains range-bound.
- Cons: large risk on either side.
- Key risk: strong moves or event-driven shocks.
- Source: [Chapter 20](../enriched options/20-sale-of-a-straddle.md)

## 5. Pricing and volatility structure strategies

### Put Pricing and Option Valuation
- Use put pricing knowledge to understand how volatility, dividends, and time affect option value.
- Best for informed option selection and comparing hedges.
- Pros: improved pricing insight and strategy selection.
- Cons: conceptual rather than a direct trade.
- Key risk: mispricing due to dividend or volatility assumptions.
- Source: [Chapter 15](../enriched options/15-put-option-raises.md)

### Synthetic Stock Positions
- Replicate stock exposure using call and put combinations.
- Best when capital efficiency or alternative exposure is desired.
- Pros: flexible exposure and potential capital benefits.
- Cons: rely on parity and can be complex.
- Key risk: early exercise, dividend effects, and basis risk.
- Source: [Chapter 21](../enriched options/21-synthetic-stock-positions-created-by-puts-and-calls.md)

## 6. Risk and management guidance

### General management principles
- Match strategy choice to your outlook, risk tolerance, and time horizon.
- Use defined-risk structures when you are uncertain or when event risk is present.
- Monitor implied volatility, time decay, and the underlying’s proximity to key strikes.
- Have a plan for adjustment, exit, and position sizing before entering.
- Avoid overleveraging and keep positions manageable.

### Common trader mistakes
- Choosing a strategy without a clear market view.
- Ignoring the impact of time decay on long option positions.
- Treating complex multi-leg structures as simple premium plays.
- Letting positions drift into expiration without follow-up.
- Failing to account for liquidity, margin, and execution costs.

## Notes
- The chapters in this master file were summarized directly from the enriched source content.
- Strategy categories follow the book’s progression from basic tactics to advanced multi-leg and volatility-based trades.
- This reference is intended as a concise decision guide, not a substitute for the full chapter detail.
