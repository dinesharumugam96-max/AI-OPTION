# Chapter 7: Distribution of Hedged Option Positions — Enriched Study Notes

> **Source:** Euan Sinclair, *Volatility Trading* (2nd ed., Wiley, 2013) — Chapter 7.
> **Purpose:** Enrichment notes for an AI Options Trading Knowledge Base. Practical examples are editorial additions and are clearly marked.

## 1. Chapter Summary

This chapter addresses a crucial but often misunderstood point: even when a trader is correct about realized volatility on average, the actual profits and losses from a hedged option position can be highly dispersed. The chapter shows that a volatility trade is not a smooth “expected value” trade. It is path-dependent because the hedge is rebalanced only at discrete times, and the timing of market moves changes the P&L outcome.

The central insight is that two paths with the same realized volatility can produce very different results. A jump early in the life of a trade is not equivalent to a jump just before expiry. That is why a trader can be right about volatility and still lose money. Sinclair uses this to emphasize that volatility trading is statistical and path-dependent, not deterministic.

## 2. Key Concepts

- **Path dependence** — The P&L depends on the order and timing of moves, not just their total magnitude.
- **Discrete hedging** — Real-world hedges are rebalanced at intervals, not continuously.
- **Same realized volatility, different outcome** — A path with a large early move and a path with a late move can have very different hedging results.
- **Gamma exposure** — The sensitivity of delta to price changes creates nonlinearity in the hedged position.
- **Moneyness and expiry** — The effect is strongest near the strike and near expiry.
- **Expected value vs. realized outcome** — The average outcome can be zero or modestly positive while individual outcomes are highly variable.

## 3. The Core Idea / Strategy in Simple Language

You might think that if the market’s realized volatility ends up where you expected, your volatility trade should be profitable. But that is not how hedged options behave. The order of the moves matters. A large move early in the life of the trade can make the hedge much more effective than the same move late in the trade.

In plain English, volatility trading can be very “lumpy.” The average result may be reasonable, but the real-world distribution of outcomes is wide. That is why professional traders do not judge the quality of a trade from a single outcome. They judge it from the process and the distribution of results across many similar trades.

## 4. When to Use This Method

- **When evaluating whether a volatility edge is real.**
- **When you want to understand the distribution of outcomes rather than only the average expectation.**
- **When assessing the effect of hedging frequency and timing.**
- **When sizing positions for a volatility strategy.**

## 5. When NOT to Use This Method

- **When you only care about a single trade and not the statistical process.**
- **When you assume a volatility forecast guarantees a smooth profit.**
- **When you ignore the need to manage path risk and gamma.**

## 6. Advantages & Disadvantages

| Advantages | Disadvantages |
|---|---|
| Helps explain why “correct” volatility views can still lose money. | Makes the trade look more complicated than a simple expected-value problem.
| Forces the trader to think about path dependence and hedge timing. | The distribution can be difficult to model precisely in live markets.
| Improves risk awareness and position sizing. | The real distribution may be wider than the trader expects.

## 7. Risks

- **Path risk** — The sequence of market moves matters.
- **Gamma risk** — Hedge quality changes as the option moves in or out of the money.
- **Tail risk** — Large moves can produce outsized losses even if the average view is good.
- **Timing risk** — An early jump and a late jump are not equivalent.

## 8. Important Formulas

- **Hedged option P&L definition**

  $$P/L = C(T) - C(0) - \sum \Delta(t) \times (S(t) - S(t-1))$$

  This expression shows that the option’s change in value is offset by the hedge’s change in value.

- **Difference in P&L from two paths**

  $$\Delta(P/L) = (\Delta_1 - \Delta_2) \times (S(T) - S(0))$$

  This captures the simple point that the hedge can differ depending on the timing of the move.

## 9. Practical Example (NIFTY / BANKNIFTY)

> **Editorial addition — not from the book.** Illustrative numbers only.

Imagine you sell a one-month NIFTY straddle and your realized volatility forecast is correct. If the market has a large move early in the period, your hedge may be more effective and the position may work well. If the market stays calm for most of the month and then makes a large move near expiry, your hedges may be less effective and the position may suffer even though the final realized volatility was in line with your expectation.

The same logic applies to BANKNIFTY around event dates. A single sharp gap before expiry can be far more damaging than an earlier move that would have allowed the hedge to adapt.

## 10. Common Beginner Mistakes

- **Assuming a correct volatility view guarantees a profit.** It does not.
- **Ignoring path dependence.** The timing of moves matters.
- **Forgetting that hedging is discrete.** The real hedge is not perfect.
- **Treating the average outcome as the expected path.** The average can hide a wide range of outcomes.

## 11. Professional Risk-Management Tips

- **Think in distributions, not single outcomes.**
- **Expect path dependence and size accordingly.**
- **Use the hedge schedule to manage gamma risk, not just delta risk.**
- **Stress-test a trade for both average and adverse paths.**

## 12. Related Strategies / Chapters

- **Chapter 6** — The hedging mechanics that create path dependence.
- **Chapter 8** — Position sizing in the presence of wide distributions.
- **Chapter 9** — Recording and evaluating the full spread of outcomes.
- **Chapter 14** — Managing a trade from entry to exit.

## 13. Keywords & Tags (for AI Search)

path dependence, discrete hedging, gamma, delta, hedged option positions, distribution of P&L, volatility trade, NIFTY, BANKNIFTY

## 14. Quick Revision

- A correct volatility forecast does not guarantee a profit.
- Hedged option P&L is path-dependent.
- The timing of moves matters.
- Discrete hedging creates dispersion around the expected result.

## 15. Fidelity Note

Sections 1–8 and 10–14 are faithful to Chapter 7’s emphasis on the dispersion of hedged-option P&L and the importance of path dependence. Section 9 is an editorial illustration using simplified NIFTY/BANKNIFTY examples.
