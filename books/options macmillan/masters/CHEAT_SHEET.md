# Options Cheat Sheet — Fast Reference

This cheat sheet gives quick access to core option formulas, strategy signatures, and key decision points from the enriched MacMillan notes.

## 1. Basic option formulas

- Call intrinsic value = max(Underlying - Strike, 0)
- Put intrinsic value = max(Strike - Underlying, 0)
- Option time value = Option price - Intrinsic value
- Call break-even = Strike + Premium paid
- Put break-even = Strike - Premium paid
- Covered call break-even = Stock cost - Premium received
- Naked call break-even = Strike + Premium received
- Naked put break-even = Strike - Premium received

## 2. Directional trades

### Long Call
- Use when bullish and a strong upward move is expected.
- Risk: premium paid.
- Break-even = Strike + Premium.
- Quick guide: buy if IV isn’t too high and the move fits the expiration.

### Long Put
- Use when bearish and a meaningful decline is expected.
- Risk: premium paid.
- Break-even = Strike - Premium.
- Quick guide: buy if volatility is stable/rising and the downside path is clear.

### Bull Call Spread
- Use when moderately bullish and you want defined risk.
- Max profit = Strike width - Net premium paid.
- Max loss = Net premium paid.
- Break-even = Long strike + Net premium.

### Bear Put Spread
- Use when moderately bearish with defined risk.
- Max profit = Strike width - Net premium paid.
- Max loss = Net premium paid.
- Break-even = Long put strike - Net premium.

## 3. Income and covered positions

### Covered Call
- Use when you own stock and expect neutral-to-mildly-bullish action.
- Max profit = (Strike - Stock cost) + Premium.
- Max loss = Stock cost - Premium.
- Break-even = Stock cost - Premium.

### Naked Call Writing
- Use only with strong bearish conviction and strict risk controls.
- Max profit = Premium collected.
- Risk = unlimited above strike.
- Break-even = Strike + Premium.

### Naked Put Writing
- Use when neutral-to-bullish and willing to own stock.
- Max profit = Premium collected.
- Risk = substantial if price falls below strike.
- Break-even = Strike - Premium.

## 4. Neutral and range strategies

### Short Straddle
- Use when market is expected to stay near the strike and IV is rich.
- Max profit = Premium collected.
- Risk = large on both sides.
- Breakevens = Strike ± Premium.

### Long Straddle
- Use when a large move is expected but direction is uncertain.
- Risk = Total premium paid.
- Profitable if price moves outside Strike ± Premium.

### Long Strangle
- Use when volatility is expected but you want lower entry cost.
- Risk = Total premium paid.
- Breakevens = Call strike + Total premium, Put strike - Total premium.

### Iron Condor
- Use when range-bound action is expected.
- Max profit = Net credit - costs.
- Max loss = Width of one wing - Net credit.
- Use wide defined ranges and keep adjustments ready.

### Butterfly Spread
- Use when a specific target price is expected at expiration.
- Max profit = Wing width - Net debit.
- Max loss = Net debit.
- Keep size modest and monitor target proximity.

### Calendar Spread
- Use when neutral or slightly biased and time decay favors the short leg.
- Risk = premium paid for the long leg minus any credit received.
- Advantage = Theta(short) - Theta(long).
- Closely manage the short-leg expiration.

## 5. Volatility and hybrid strategies

### Straddle / Strangle (Long Volatility)
- Use when implied volatility is low relative to expected move.
- Keep exposure small and define exits by move size or time decay.
- Straddle gives symmetric exposure; strangle lowers cost for a wider move.

### Short Volatility
- Use when implied volatility is high and a stable range is likely.
- Use conservative strikes, small size, and contingency plans.
- Consider defined-risk alternatives like iron condors instead of pure short straddles.

### Synthetic Positions
- Use call/put combinations to replicate stock or adjust risk exposure.
- Synthetic long = Long call + short put.
- Synthetic short = Long put + short call.
- Watch parity, dividends, and equivalent exposure.

## 6. Risk & execution checklist

- Define thesis: direction, range, or volatility.
- Confirm time frame and expected move.
- Check implied volatility versus realized volatility.
- Choose strikes that match the outlook and risk tolerance.
- Keep position size aligned to account risk.
- Use liquid strikes and expirations.
- Predefine exits, rolls, and adjustment triggers.
- Monitor margin, assignment risk, and expiration dynamics.

## 7. Fast strategy selection guide

- Bullish and high conviction: Long call or bull call spread.
- Bearish and high conviction: Long put or bear put spread.
- Neutral range with defined risk: Iron condor or butterfly.
- Event-driven volatility: Long straddle/strangle if IV is low.
- Income in stable markets: Covered calls, put writing, or short condors.
- Protection for stock: Protective put or collar.

## 8. Quick reminders

- Time decay hurts long options and long volatility trades.
- Selling premium can work only if the underlying remains within range.
- Defined-risk structures simplify risk control.
- The best strategy is the one that fits your outlook and you can manage.
- Use a repeatable decision process, not a favorite-strategy bias.

---

This cheat sheet is designed to help you move quickly from view and risk profile to the right option structure.
