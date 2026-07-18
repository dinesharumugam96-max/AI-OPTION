# Master Decision Tree — Choosing the Right Option Strategy

This decision tree synthesizes the book’s strategy selection guidance into a practical workflow. Use it to match market outlook, volatility view, and risk tolerance with the best option family.

## 1. Start with your market view

1. What is your directional outlook?
   - Bullish → go to Section 2.
   - Bearish → go to Section 3.
   - Neutral / Range-bound → go to Section 4.
   - Volatility-driven / Event trade → go to Section 5.

## 2. If you are bullish

2.1. How strong is your bullish conviction?
   - Strong and fast move expected → consider directional long options.
   - Moderate or uncertain move → use defined-risk bullish spreads.
   - Mildly bullish but income-oriented → consider covered calls or put writing.

2.2. Directional bullish options
   - Strong bullish move with limited risk tolerance: buy a call.
   - Expect a moderate rise and want defined risk: buy a bull call spread.
   - Own the underlying and want extra income: write covered calls.
   - Want stock exposure with option leverage: synthetic long via calls and puts.

2.3. Bullish alternative decision points
   - If implied volatility is high and premium is expensive: favor spreads over outright calls.
   - If you want capital efficiency and lower premium: choose a bull call spread rather than a naked call.
   - If you want downside protection while keeping stock: pair stock ownership with protective puts.

## 3. If you are bearish

3.1. How strong is your bearish conviction?
   - Strong and fast decline expected → buy a put.
   - Moderate bearish view with a desire for defined risk: use put spreads.
   - Neutral to mildly bearish and want income: write puts.

3.2. Bearish direction choices
   - Pure bearish directional bet: long put.
   - Defined-risk bearish position: buy a bear put spread.
   - Income + conditional stock acquisition: sell a put.
   - Hedged stock ownership: buy a put against long stock.

3.3. Bearish strategy selection notes
   - When time decay is a concern, prefer spreads or insurance buys to naked puts.
   - When implied volatility is high, selling puts or structures may be more attractive if range-bound.
   - Avoid long puts when the outlook is only mildly bearish and volatility is expensive.

## 4. If you are neutral / range-bound

4.1. Do you expect stability around a target price?
   - Yes, the underlying should stay near a level: consider butterflies, iron condors, or calendar spreads.
   - Yes, but you want premium and can let upside or downside be limited: consider iron condors or short straddles/strangles.
   - No, you expect a defined range with a target center: consider butterflies or condors.

4.2. Neutral range strategies
   - Wide neutral range with defined risk: iron condor or iron butterfly.
   - Precise target price near expiration: butterfly spread.
   - Time-decay edge with neutral outlook: calendar spread.
   - Income from a stable underlying with strong volatility premium: sell a short straddle or strangle (only with strong risk management).

4.3. Neutral strategy selection notes
   - Use defined-risk multi-leg spreads when you want controlled downside.
   - Avoid pure short straddles/strangles unless you can manage large moves and margin.
   - Prefer calendars when you expect the underlying to stay near a strike and volatility term structure is favorable.

## 5. If volatility is the key driver

5.1. Is the outlook volatility-expanding or volatility-contracting?
   - Expect volatility to rise and a large move in either direction: buy straddles or strangles.
   - Expect volatility to fall and the underlying to stay range-bound: sell straddles, strangles, or credit condors.
   - Expect a specific term structure change: use calendar spreads or ratio calendars.

5.2. Volatility-focused strategies
   - Long volatility, uncertain direction, low implied volatility: buy a straddle or strangle.
   - Short volatility, high implied volatility, range-bound outlook: sell a straddle or strangle with robust adjustment plans.
   - Neutral outlook with term-structure edge: use a calendar spread or ratio calendar spread.
   - Volatility skew or rich expirations: consider reverse spreads or synthetic positions if you understand the term structure.

5.3. Volatility strategy notes
   - Straddles are symmetric and fit when a large move is expected from a known event.
   - Strangles lower cost but require a wider move to profit.
   - Calendar spreads profit if short-term decay outpaces long-term decay and volatility remains stable or rises.
   - Short-volatility trades carry large risk on unexpected moves; use defined-risk alternatives where possible.

## 6. Risk and execution filters

6.1. Check your risk tolerance and account constraints
   - If you want limited risk: choose defined-risk spreads (bull call spreads, bear put spreads, butterflies, condors, calendars).
   - If you can accept large risk for higher income: selling straddles, strangles, or naked calls/puts may be considered only with strong risk controls.
   - If margin is a concern: prefer debit spreads, long options, or covered positions over naked short legs.

6.2. Check implied volatility and pricing
   - If IV is high relative to expected move: favor premium selling or defined-risk structures.
   - If IV is low and a big move is likely: favor long volatility trades like straddles, strangles, or long calls/puts.
   - If term structure is steep or inverted: consider calendar/ratio calendar spreads or more advanced volatility strategies.

6.3. Liquidity and execution
   - Choose liquid strikes and expirations to minimize cost.
   - Avoid multi-leg structures if the market lacks depth across all required strikes.
   - Always have an exit and adjustment plan before entering.

## 7. Practical decision checklist

Use this checklist to turn the tree into a repeatable process:

- Define market view: bullish, bearish, neutral, or volatility-driven.
- Determine strength of conviction: strong, moderate, or mild.
- Assess implied volatility: high, low, or stable.
- Decide risk tolerance: limited, moderate, or high.
- Choose strategy family: directional, defined-risk spread, neutral structure, or volatility trade.
- Verify liquidity and execution feasibility.
- Confirm the strategy aligns with your timeframe and goals.

## 8. Example decision paths

Example A: Moderately bullish, low volatility, limited risk
- Choose a bull call spread rather than a naked call.
- Use a strike width that matches the anticipated move.
- Keep position size small and define the exit.

Example B: Neutral range, high volatility, defined risk desired
- Choose an iron condor or butterfly instead of a short straddle.
- Structure the wings so the expected range covers the likely price path.
- Monitor the underlying and adjust if the range breaks.

Example C: Event-driven volatility expectation, uncertain direction
- Buy a straddle if IV is reasonable and you expect a big move.
- If premium is expensive, use a strangle to reduce cost while keeping directional flexibility.
- Define exits based on move size or time decay.

## 9. Common mistakes to avoid

- Forcing a favorite strategy into every market environment.
- Ignoring volatility when selecting a strategy.
- Choosing a trade before defining direction, range, or volatility thesis.
- Overlooking the risk profile of the chosen structure.
- Failing to adjust when the market moves or the thesis changes.

## 10. Chapter references

- Chapter 43: The Best Strategy — decision process, market view alignment, and strategy fit.
- Chapter 3: Call Buying — when to use directional bullish long options.
- Chapter 7: Bull Spreads Using Call Options — defined-risk bullish alternative.
- Chapter 16: Put Option Buying — directional bearish long options.
- Chapter 23: Spreads Combining Calls and Puts — neutral and mixed payoff structures.
- Chapter 9: Calendar Spreads — time-based neutral structures.
- Chapter 18: Buying Puts with Call Purchases — volatility trades. 
- Chapter 20: The Sale of a Straddle — short volatility and premium-selling decisions.

---

This decision tree is a concise reference for mapping market thesis to the right option strategy family. Use it alongside the master strategies and glossary for deeper execution detail.
