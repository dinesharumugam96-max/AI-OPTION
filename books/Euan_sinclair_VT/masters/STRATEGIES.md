# Strategy Comparison

The enriched chapters support a small set of strategy families rather than a large catalog of exotic structures. The table below reflects only what the source chapters explicitly support.

| Strategy | Market Bias | Maximum Profit | Maximum Loss | Risk Level | Implied Volatility Preference | Time Decay Impact | Suitable Market Conditions | Related Chapter(s) |
|---|---|---|---|---|---|---|---|---|
| Long volatility (buy option and delta-hedge) | Volatility up; direction largely hedged away | Not covered in the source chapters | Not covered in the source chapters | Medium to high | Prefer realized volatility above implied volatility | Negative; theta decays value | When you expect realized volatility to exceed implied volatility and can hedge | [Chapter 1](../enriched/01-option-pricing-enriched.md), [Chapter 6](../enriched/06-hedging-enriched.md) |
| Short volatility (sell option and hedge) | Volatility down; direction largely hedged away | Not covered in the source chapters | Not covered in the source chapters | High | Prefer implied volatility to be rich relative to expected realized volatility | Positive; theta helps the seller | When implied volatility is high relative to your forecast and you can manage tail risk | [Chapter 1](../enriched/01-option-pricing-enriched.md), [Chapter 11](../enriched/11-generating-returns-through-volatility-enriched.md) |
| Relative-value surface trade | Skew or term-structure change | Not covered in the source chapters | Not covered in the source chapters | Medium | Prefer one part of the surface to be rich or cheap relative to another | Depends on the specific structure | When the surface is liquid and one wing or maturity is mispriced relative to another | [Chapter 5](../enriched/05-implied-volatility-dynamics-enriched.md) |
| VIX futures / term-structure trade | Volatility level or volatility curve | Not covered in the source chapters | Not covered in the source chapters | Medium to high | Use the VIX as a market-based benchmark for expected volatility | Not a pure theta trade; roll and curve shape matter | When you want a market-based volatility instrument and understand futures curve effects | [Chapter 12](../enriched/12-the-vix-enriched.md) |
| Leveraged ETF as a volatility-aware exposure | Directional with strong path dependence | Not covered in the source chapters | Not covered in the source chapters | High | Not a direct implied-volatility strategy | Not the main issue; volatility drag is the key risk | When you want short-horizon leverage and understand that volatility drag can hurt returns | [Chapter 13](../enriched/13-leveraged-etfs-enriched.md) |

## Notes

- The chapters are much more explicit about the logic of buying or selling volatility than about exact payoff formulas.
- The highest-risk ideas are the ones that rely on short volatility, large gaps, or poor hedging.
- The safest interpretation is that these strategies are tools for expressing a forecast of realized versus implied volatility, not simple directional bets.
