# Chapter 3: Call Buying

## Overview
Call buying is a directional option strategy where the trader purchases call options to profit from an expected rise in the underlying stock. The chapter focuses on the choice of call contracts, the importance of delta and time horizon, and how to rank option candidates using expected stock moves and volatility.

## Key Concepts
- Delta measures how much the option price is expected to change for a small move in the underlying stock.
- Higher delta calls behave more like the underlying and are preferred for shorter-term trading.
- Lower delta calls are more appropriate for intermediate- and longer-term strategies when timing is less precise.
- Time value premium is not simply time decay; volatility expectations often dominate the option’s price when significant time remains.
- A call-buying decision should be made based on the option strategy’s time horizon (day trading vs. short-term vs. long-term).

## Trading Logic
- For day trading, choose a near-term, in-the-money call with a high delta (0.80 or higher) to capture quick stock moves.
- For a short-term holding period of a week or two, still favor a high-delta option to keep responsiveness high.
- For intermediate-term trades, select a call with a smaller delta, since precise timing is harder and the position can tolerate larger moves.
- For very long-term or buy-and-hold-style strategies, out-of-the-money or long-term calls (LEAPS) may be considered, but the delta will be low.
- Rank call candidates by estimating how the underlying stock is likely to move over a fixed period (30/60/90 days) and estimating the resulting call prices.
- Compare options using volatility-adjusted expectations, not merely percentage change of the underlying.

## Parameters and Decision Criteria
- Stock price and expected move over the chosen holding period
- Call strike relative to the stock price (in-the-money vs. out-of-the-money)
- Option delta
- Volatility of the underlying stock and implied volatility in call pricing
- Time remaining until expiration
- Expected premium decay and realistic profit potential before expiration
- Commissions and transaction costs

## Practical Advice
- Do not overtrade options for day trading if the bid-ask spread is wide; the underlying stock may be a better vehicle.
- Use delta information from data services or brokerages rather than calculating deltas manually.
- If a call becomes overvalued or overpriced, consider alternative strategies that reduce cost while preserving upside.
- Overvalued/undervalued calls matter more to market makers than small retail buyers; focus on expected stock move and volatility.
- Set follow-up actions: sell losing calls promptly, take profits when gains are adequate, and avoid holding calls to expiration unless the move is strong.

## Example Rules
- If the stock is expected to rally quickly, a deep in-the-money call may offer better responsiveness than an out-of-the-money call.
- If volatility is high and the underlying is expected to rise by a moderate amount, choose a call with a delta that balances responsiveness and cost.
- Rank calls for purchase by estimating potential final prices, then comparing reward/risk for a realistic holding time, such as 90 days rather than expiration.

## Related Topics
- Time value premium and volatility are explored further in later chapters.
- Advanced selection and pricing methods are covered in Chapter 28.
