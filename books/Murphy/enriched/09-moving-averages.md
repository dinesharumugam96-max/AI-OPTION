---
title: "Chapter 9 — Moving Averages"
source: "Technical Analysis of the Financial Markets — John J. Murphy (New York Institute of Finance, 1999)"
chapter: 9
category: Indicators
difficulty: Intermediate
tags: [moving-averages, sma, ema, weighted-moving-average, crossover, golden-cross, dead-cross, bollinger-bands, envelopes, trend-following, lag, support-resistance]
keywords: [moving average, simple moving average, linearly weighted moving average, exponentially smoothed moving average, smoothing constant, double crossover, triple crossover, 4-9-18, golden cross, dead cross, moving average envelopes, bollinger bands, standard deviation, band width volatility, trend-following lag, choosing moving average length, 4 week rule]
last_updated: 2026-07-15
---

# Chapter 9 — Moving Averages

> **📚 Knowledge-base note:** This is an *enriched study companion* to Murphy's chapter — not a rewrite. All core concepts below are drawn from the original text. Any section labelled **📈 Practical Example (Illustrative)** is an original teaching addition applied to Indian index markets (NIFTY / BANKNIFTY); it is **not** from Murphy's book and uses hypothetical numbers for instruction only.

---

## 1. Chapter Summary

The moving average is one of the most versatile and widely used technical indicators — and, because it is easily quantified and back-tested, the foundation of most mechanical trend-following systems. Unlike subjective chart pattern reading, moving-average rules produce **precise, unambiguous buy and sell signals** that can be programmed into a computer. Murphy defines a moving average as an average of a body of data (e.g., the last 10 closing prices) that "moves" forward as each new day drops the oldest value and adds the newest. He walks through the three construction methods — **simple, linearly weighted, and exponentially smoothed** — then shows how to trade with one, two (double crossover), or three (triple crossover, notably the 4-9-18) averages. He covers the key trade-off between sensitivity and reliability, moving-average **envelopes** and **Bollinger Bands** (a volatility-based band using standard deviation), the tie to market cycles, application to long-term charts, and the alternative **weekly (4-week) rule**. The core caution runs throughout: the moving average is a *follower, not a leader* — it lags by construction and works well only when markets trend, failing during the sideways periods that can occupy a third to half of the time.

---

## 2. Key Concepts

- **A smoothing device with a time lag** — averaging price data produces a smoother line that reveals the underlying trend, but that line inevitably *lags* price. The average is a follower, not a leader; it never anticipates, it only reacts.
- **Which price to average** — the *closing price* is most common. Alternatives include the day's midpoint (range ÷ 2), an average of high+low+close ÷ 3, or separate averages of highs and lows to form a band.
- **Simple moving average (SMA)** — the arithmetic mean; every day in the window gets *equal* weight. Two criticisms: it uses only the days inside the window, and it weights old and recent data equally.
- **Linearly weighted moving average (WMA)** — multiplies each price by a rising factor (10, 9, 8 … 1 for a 10-day) so recent prices count more. Fixes the weighting issue but still ignores data outside the window.
- **Exponentially smoothed moving average (EMA)** — assigns greater weight to recent data *and* includes all past data; the smoothing percentage is user-adjustable to set sensitivity.
- **Sensitivity vs. reliability trade-off** — shorter averages hug price, signal earlier, but whipsaw on "noise"; longer averages lag more, signal later, but filter noise. Longer averages work better while a trend runs; shorter averages are better when a trend is reversing.
- **Number of averages** — one average (price crosses the line), two (**double crossover**), or three (**triple crossover**, e.g., 4-9-18).
- **Crossover / golden-cross idea** — a shorter average crossing *above* a longer one signals an uptrend (bullish crossover); crossing *below* signals a downtrend (bearish crossover).
- **MAs as support/resistance** — longer averages (e.g., the 40-week) tend to provide support during bull-market corrections.
- **Envelopes** — fixed-percentage bands above/below the average that flag an overextended market.
- **Bollinger Bands** — bands set at *2 standard deviations* around a 20-period average; they expand and contract with volatility.
- **Trend-following & lagging** — MAs embody "trade with the trend, let profits run, cut losses short," but perform poorly in choppy markets.
- **Cycles & lengths** — popular lengths (5, 10, 20, 40) trace to the ~20-21-day monthly cycle and the harmonic factor-of-two relationship between cycles.

---

## 3. The Method in Simple Language

> *Note: Murphy's chapters describe technical-analysis **methods**, not options strategies. Throughout this knowledge base, "strategy" = the method/technique of the chapter.*

A moving average is just the running average of the last *N* closing prices. Each new day, you drop the oldest close, add the newest, and re-average. Plotting that average as a line gives you a **smoothed version of price** that strips out the daily jitter so the trend stands out. Think of it as a *curving trendline* that bends with the market.

Because it is an average of *past* prices, the line always trails behind current price — that is the built-in lag. A short average (say 10-day) stays close to price and turns quickly; a long average (say 200-day) reacts slowly and stays far from price. Short = early but noisy; long = late but steady.

To trade it, you watch **crossings**. With one average, price closing above the line is a buy, below is a sell. With two averages, you wait for the *fast* line to cross the *slow* line — up for a buy (the popular "golden cross"), down for a sell ("dead cross"). Fewer whipsaws than one line, at the cost of a little more lag. You can also wrap the average in **bands** — fixed-percentage *envelopes* or volatility-based *Bollinger Bands* — to judge when price has stretched too far and become overextended.

---

## 4. When to Use It

- **Trending markets** — the moving average is at its best when a clear trend is in force; "just switch the program to automatic."
- **Building a mechanical, rules-based system** — signals are objective and back-testable, removing subjective judgment.
- **Identifying that a trend has begun, ended, or reversed** — the average's core purpose is trend detection after the fact.
- **Defining dynamic support/resistance** — e.g., using a 40-week average as expected support during bull-market pullbacks.
- **Gauging overextension** — envelopes or Bollinger Bands flag when price has strayed too far from the mean (overbought/oversold).
- **Long-term trend analysis** — 10/13-week with 30/40-week (or 200-day) averages to track the primary trend on weekly charts.
- **Smoothing other data** — the average can be applied to volume, open interest, on-balance volume, ratios, and oscillators.

---

## 5. When NOT to Use It

- **Choppy, sideways, trendless markets** — MAs "perform very poorly" here and generate repeated whipsaws; this can be a third to a half of the time.
- **When you need to catch exact tops or bottoms** — like all trend-following tools, MAs lag and never call the turn.
- **As a sole timing tool in range conditions** — a nontrending oscillator (next chapter) is more appropriate; use ADX (Ch. 15) to tell which regime you're in.
- **Over-reliance in any single market** — because they fail for meaningful stretches, leaning too heavily on the technique is dangerous.
- **Too-short an average on noisy data** — excessive sensitivity turns random "noise" into false signals and piles up commissions.

---

## 6. Advantages & Disadvantages

**Advantages**
- Precise, objective, unambiguous signals — easily programmed and back-tested.
- Enforces sound trading maxims: trade with the trend, let profits run, cut losses short.
- Smooths noise so the underlying trend is easy to see.
- Flexible — one/two/three averages, any length, any data series; extendable with envelopes and bands.
- In a strong trend, hard to beat.

**Disadvantages**
- Lags by construction — always a follower, never a leader.
- Fails in sideways markets, producing whipsaws and false signals.
- Sensitivity trade-off: earlier signals mean more noise; fewer whipsaws mean more lag.
- Longer averages "give back" more of the profit when a trend finally reverses.
- No single best length for all markets; may require optimization (which is no Holy Grail).

---

## 7. Risks

- **Whipsaw risk** — repeated false crossovers in trendless, choppy markets; worst with over-sensitive short averages and with continuous systems that are always in the market.
- **Lag risk** — late entries and late exits; longer averages surrender a large chunk of open profit at reversals.
- **Wrong-length risk** — an average mismatched to the market's dominant cycle produces poor signals.
- **Regime risk** — deploying a trend-following average during a range (or vice-versa) invites losses; the hard part is knowing which regime you're in.
- **Over-optimization / curve-fitting risk** — tuning parameters to past data can fail out-of-sample; proper practice tests optimized values on separate "out-of-sample" data.
- **False overextension reads** — in a strong trend, price can "walk" an envelope or Bollinger Band for a long time; touching a band is not, by itself, a reversal signal.

---

## 8. Key Formulas & Calculations

This chapter *is* quantitative. The three core moving-average formulas plus the band definitions:

**Simple Moving Average (SMA)** — equal weight to each period:

```
SMA(n) = (P₁ + P₂ + ... + Pₙ) / n
```

Rolling update: new SMA = old total + newest close − oldest close, then ÷ n.
Weighting: in a 10-day SMA each day = 10%; in a 5-day SMA each day = 20%.

**Linearly Weighted Moving Average (WMA)** — heavier weight to recent prices:

```
WMA(n) = (n·Pₙ + (n−1)·Pₙ₋₁ + ... + 1·P₁) / (n + (n−1) + ... + 1)
```

For a 10-day WMA the divisor = 10+9+8+…+1 = 55. Most recent close is multiplied by 10, oldest by 1.

**Exponentially Smoothed Moving Average (EMA)** — recent-weighted, but includes all history:

```
EMA_today = (Close_today × K) + (EMA_yesterday × (1 − K))
where the smoothing constant  K = 2 / (n + 1)
```

The two percentage weights sum to 100%. Murphy's illustration: giving the last day 10% (.10) added to the prior value at 90% (.90) is roughly a 20-day equivalent; a smaller 5% (.05) is less sensitive, roughly a 40-day equivalent. Using K = 2/(n+1): a 20-day EMA → K ≈ 0.095 (~10%); a 40-day EMA → K ≈ 0.049 (~5%), matching his examples.

**Moving-Average Envelopes** — fixed-percentage bands:

```
Upper envelope = MA × (1 + p)     Lower envelope = MA × (1 − p)
```

Common: 3% around a 21-day (short-term); 5% around a 10-week; 10% around a 40-week (long-range).

**Bollinger Bands** — volatility bands using standard deviation (developed by John Bollinger):

```
Middle band = SMA(n)              (n usually 20)
Upper band  = SMA(n) + k·σ        Lower band = SMA(n) − k·σ
where k = 2 and σ = standard deviation of price over the last n periods
```

At k = 2 standard deviations, ≈ 95% of price data falls between the bands. Bands **widen** as volatility rises and **contract** as it falls; unusually wide bands often mark a trend ending, unusually narrow bands often precede a new trend.

---

## 9. 📈 Practical Example — NIFTY / BANKNIFTY (Illustrative, *not* from the book)

> Hypothetical figures for teaching only.

**Double-crossover (golden/dead cross) on NIFTY.** A trader plots a 50-day and a 200-day SMA on NIFTY.

- NIFTY's **50-day** average rises from below to **cross above the 200-day** near 22,400 — a *golden cross* (bullish crossover). The trader tilts toward long-side option structures (e.g., buying calls or bull call spreads) while the 50-day stays above the 200-day.
- Months later NIFTY rolls over and the **50-day crosses back below the 200-day** near 24,100 — a *dead cross*. The trend signal flips bearish; long-side conviction is cut.

**Support at the average.** During the uptrend, a pullback to the rising 50-day near 23,000 holds and price turns up — the average acted as *dynamic support*, a lower-risk spot to re-enter with the trend.

**Bollinger Bands on BANKNIFTY (20-day, ±2σ).** Suppose the 20-day SMA = 48,000 and σ = 600.

- Upper band = 48,000 + 2(600) = **49,200**; lower band = 48,000 − 2(600) = **46,800**.
- BANKNIFTY tags **49,200** → overextended/overbought; a range-bound trader might fade it (e.g., a bearish call spread), but *only* with oscillator confirmation, since in a strong uptrend price can ride the upper band.
- If the bands had **narrowed** sharply (say σ collapsing to 200, bands only 47,600–48,400) before this move, that squeeze warned a new trend was about to start — useful for timing long-gamma/long-straddle ideas *before* the expansion.

**Whipsaw caution:** if NIFTY were instead chopping sideways in a 22,800–23,200 range, the 50/200 crossovers would flip repeatedly and generate losing signals — exactly the trendless condition where the method fails.

---

## 10. Common Beginner Mistakes

- **Using MAs in a sideways market** and getting chopped up by whipsaws.
- **Picking too short an average** for sensitivity, then trading the resulting noise.
- **Expecting the average to call the top/bottom** — it lags by design and never anticipates.
- **Treating a band touch as an automatic reversal** — in trends, price "walks the band."
- **Ignoring the reversal handicap of long averages** — they give back a lot when the trend turns.
- **Curve-fitting one "perfect" length** to past data without out-of-sample testing.
- **Running a continuous, always-in system** and staying whipsawed during trendless phases instead of using a noncontinuous filter.
- **Forgetting confirmation** — e.g., not requiring the average line itself to turn, or not filtering with a weekly-rule breakout.

---

## 11. Professional Risk-Management Tips

- **Match the tool to the regime** — use MAs when trending, oscillators when ranging; let ADX (Ch. 15) help decide.
- **Prefer two averages (double crossover)** over one — fewer whipsaws for a small increase in lag; add a turn-of-the-line or weekly-rule breakout as confirmation.
- **Choose lengths deliberately** — align to the market's dominant cycle (5/10/20/40 stem from the ~20-day monthly cycle); use longer averages to *hold* trends, shorter ones to *exit* reversals faster.
- **Use bands for placement, not prediction** — envelopes/Bollinger Bands flag overextension; combine with oscillators before fading a move, and watch band-width squeezes for impending trend starts.
- **Trail stops mechanically** — e.g., under a shorter average or a 1-2-week rule low to lock in profit as a trend matures.
- **Optimize sparingly and honestly** — if you follow a handful of markets, experiment; test on out-of-sample data; generalists across many markets should use common parameters. Optimization is not the Holy Grail.
- **Size for the lag** — accept that entries/exits arrive late and structure position size so the missed portion doesn't ruin reward-to-risk.

---

## 12. Related Chapters & Strategies

- **Ch. 2 — Dow Theory** (trend-following foundation; primary-trend context the average tracks).
- **Ch. 4 — Basic Concepts of Trend** (trend definition, support/resistance the average dynamically provides).
- **Ch. 10 — Oscillators & MACD** (nontrending complement; MACD is built from two EMAs — MAs used as an oscillator).
- **Ch. 13 — Elliott Wave** (Fibonacci numbers — 13, 21, 34, 55 — used as MA lengths).
- **Ch. 14 — Time Cycles** (the cycle/harmonics logic behind popular MA lengths and the weekly rule).
- **Ch. 15 — Trading Systems (ADX)** (tells you when a trend-following MA vs. a nontrending oscillator is appropriate).

---

## 13. AI Search — Keywords & Tags

**Keywords:** moving average, simple moving average SMA, linearly weighted moving average WMA, exponentially smoothed moving average EMA, smoothing constant 2/(n+1), which price to average, closing price midpoint, one two three averages, double crossover method, triple crossover method, 4-9-18 moving average system, golden cross, dead cross, bullish bearish crossover, moving average as support resistance, moving average envelopes percentage bands, Bollinger Bands, two standard deviations, band width volatility squeeze, trend-following lag, sensitivity vs reliability, choosing moving average length, cycles harmonics 5 10 20 40, Fibonacci moving averages, long-term weekly moving averages 40 week 200 day, 4 week rule weekly rule, channel breakout, adaptive moving average Kaufman, optimization out-of-sample.

**Tags:** `#moving-averages` `#sma` `#ema` `#weighted-moving-average` `#crossover` `#golden-cross` `#dead-cross` `#bollinger-bands` `#envelopes` `#trend-following` `#lag` `#support-resistance` `#indicators` `#intermediate`

---

## 14. Quick Revision (Cheat Sheet)

| Item | Key Point |
|---|---|
| **Big idea** | A smoothed, lagging trend-follower; a "curving trendline" that reacts, never predicts. |
| **Three types** | SMA (equal weight) · WMA (linear, recent-heavier) · EMA (recent-heavier + all history, K = 2/(n+1)). |
| **Which price** | Closing price most common; also midpoint, (H+L+C)/3, or separate H/L bands. |
| **One / two / three** | 1 line: price crosses line · 2 lines: **double crossover** · 3 lines: **triple crossover** (4-9-18). |
| **Crossover signal** | Fast above slow = buy (golden cross); fast below slow = sell (dead cross). |
| **Popular lengths** | Futures 4/9, 9/18, 5/20, 10/40; stocks 50-day (10-week); long-range 30/40-week (200-day). |
| **Trade-off** | Short = early but noisy; long = late but reliable; long holds trends, short exits reversals. |
| **Support/resistance** | Longer averages (e.g., 40-week) act as dynamic support in bull corrections. |
| **Envelopes** | Fixed % bands (3% / 21-day, 5% / 10-week, 10% / 40-week) → overextension. |
| **Bollinger Bands** | 20-period SMA ± 2σ; ~95% of data inside; widen/contract with volatility; squeeze precedes new trend. |
| **Weakness** | Lags; fails in sideways markets (a third to half the time) → whipsaws. |
| **Formulas** | SMA = ΣP/n · WMA = Σ(w·P)/Σw · EMA = C·K + EMA₋₁·(1−K), K=2/(n+1) · BB = SMA ± k·σ. |

---
*Enriched knowledge-base entry · Source: John J. Murphy, "Technical Analysis of the Financial Markets" (NYIF, 1999), Chapter 9. Practical NIFTY/BANKNIFTY illustrations are original additions, not from the book.*
