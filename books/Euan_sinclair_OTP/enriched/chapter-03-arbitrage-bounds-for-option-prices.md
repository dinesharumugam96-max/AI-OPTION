# Chapter 3 — Arbitrage Bounds for Option Prices

## 1. Chapter Summary
This chapter builds the foundation for option pricing by using the principle of no arbitrage. The central idea is that option prices cannot violate basic economic relationships without giving traders an easy way to make risk-free profit. These bounds help explain why an option has a minimum and maximum value under reasonable assumptions.

## 2. Key Concepts
- No arbitrage is the foundation of pricing.
- Two securities with the same payoff should have the same price.
- A forward contract has a fair value linked to spot, interest rate, and time.
- Option prices must respect economic bounds.
- Carry, dividends, and transaction costs matter.

## 3. Strategy in Simple Language
If an option looks obviously too cheap or too expensive relative to the underlying and cash, arbitrageurs will move quickly to correct the mispricing. In practice, this keeps prices disciplined and prevents obvious distortions.

## 4. When to Use This Knowledge
- When checking whether an option is priced reasonably.
- When evaluating whether a spread or synthetic position is attractive.
- When comparing option values across strikes, maturities, and underlyings.

## 5. When Not to Use It
- It is not a substitute for a full market view.
- It is less useful when trading costs, borrow constraints, or liquidity distortions are large.

## 6. Advantages and Disadvantages
### Advantages
- Gives a strong sanity check for option prices.
- Helps traders avoid obvious mispricing.
- Encourages disciplined thinking.

### Disadvantages
- Real markets are not frictionless.
- The simple bounds can be overridden by realistic costs and execution constraints.

## 7. Risks
- Execution risk and slippage.
- Borrowing and lending rate differences.
- Dividend assumptions and carry effects.
- Early exercise for American options.

## 8. Important Formulas
A basic forward relationship is:
- F = S exp(rT)
for a non-dividend-paying asset, where S is spot, r is the risk-free rate, and T is time.
With dividends, the relationship becomes:
- F = (S - PV(Dividends)) exp(rT)

## 9. Practical NIFTY or BANKNIFTY Example
Illustrative example only; not from the book.

If NIFTY is trading at 22,000 and the one-month carrying cost is positive, the fair forward level should be above spot. A trader who sees a futures price far below that level should question whether the pricing is being distorted by liquidity, funding, or other frictions rather than assuming a simple arbitrage exists.

## 10. Common Beginner Mistakes
- Assuming that apparent mispricing is always exploitable.
- Ignoring carry, dividends, and transaction costs.
- Forgetting that arbitrage is only risk-free in theory, not always in practice.

## 11. Professional Risk Management Tips
- Use no-arbitrage relationships as a check, not as a guarantee.
- Include transaction costs and slippage in the analysis.
- Be careful with short-dated or illiquid options.

## 12. Related Strategies from Other Chapters
- Chapter 4: Pricing models.
- Chapter 5: Greeks and valuation behavior.
- Chapter 6: Strategy construction.

## 13. Keywords and Tags
no arbitrage, option bounds, forward pricing, carry, dividend adjustment, arbitrage, law of one price, fair value, transaction costs

## 14. Quick Revision
- No-arbitrage is a core pricing discipline.
- Fair values are constrained by economic relationships.
- Real-world frictions matter.
- Price bounds are useful but not perfect.
