---
title: "Chapter 15 — Computers and Trading Systems"
source: "Technical Analysis of the Financial Markets — John J. Murphy (New York Institute of Finance, 1999)"
chapter: 15
category: Systems & Management
difficulty: Intermediate
tags: [trading-systems, mechanical-systems, trend-following, parabolic-sar, directional-movement, dmi, adx, welles-wilder, optimization, discipline]
keywords: [mechanical trading system, remove emotion, trend-following system, parabolic sar stop and reverse, directional movement dmi, adx line, welles wilder, +di -di, trend filter, testing optimization, computer as a tool, grouping indicators, trading range whipsaw]
last_updated: 2026-07-15
---

# Chapter 15 — Computers and Trading Systems

> **📚 Knowledge-base note:** This is an *enriched study companion* to Murphy's chapter — not a rewrite. All core concepts below are drawn from the original text. Any section labelled **📈 Practical Example (Illustrative)** is an original teaching addition applied to Indian index markets (NIFTY / BANKNIFTY); it is **not** from Murphy's book and uses hypothetical numbers for instruction only.

---

## 1. Chapter Summary

Murphy explains how the computer transformed technical analysis by putting a huge arsenal of studies at the trader's fingertips — but he is emphatic that **the computer is only a tool**. It can make a good technician better; it will not turn a poor one into a good one, and the flood of impressive data can foster a false sense of competence. The chapter reviews how charting software groups its tools, then focuses on two of J. Welles Wilder's mechanical systems — the **Parabolic (SAR)** and the **Directional Movement System (DMI/ADX)** — to illustrate the strengths and weaknesses of **mechanical, trend-following trading systems**. The central lesson: trend-following systems work brilliantly when a market trends (Wilder estimated that happens only ~30% of the time) and whipsaw badly the rest of the time, so the trader needs a **filter** (like ADX) to tell trending from non-trending markets, and should treat system signals as **one confirming input**, not a crutch to be followed blindly.

---

## 2. Key Concepts

- **The computer is a tool, not a crutch** — it speeds up access to studies but does not replace doing the basic homework; much analysis can still be done with chart and ruler.
- **Testing is the most valuable feature** — software lets you back-test studies for profitability and even build systems with little programming (e.g., EasyLanguage on TradeStation).
- **"Too much of a good thing"** — packages offer ~80 studies; the fix is to start with basic tools (price, volume, trendlines, retracements, moving averages, one or two oscillators) and add cycles/Fibonacci only as secondary inputs.
- **Grouping tools and indicators** — software organizes routines into families (basic charts, scales, volume, basic tools, moving averages, oscillators, cycles, Fibonacci, Wilder studies).
- **Mechanical trading systems remove emotion** and impose discipline and consistency, keeping the trader on the right side of the trend.
- **Most mechanical systems are trend-following** — they need major trends to profit and are unprofitable in non-trending (range) markets.
- **The core weakness** — a system cannot recognize when the market has stopped trending or "turn itself off"; preserving capital during ranges matters as much as making money in trends.
- **Parabolic SAR** — Wilder's "stop and reverse" time/price system that is always in the market, with an accelerating trailing stop.
- **Directional Movement (DMI) + ADX** — Wilder's system of **+DI / −DI** lines (direction) plus the **ADX line** (0–100) that rates *how strongly* a market is trending, usable as a stand-alone system or a filter.
- **System signals as discipline and alerts** — even if not traded mechanically, signals keep you trading with the major trend and screen a large universe of markets quickly.

---

## 3. The Method in Simple Language

> *Note: Murphy's chapters describe technical-analysis **methods**, not options strategies. Throughout this knowledge base, "strategy" = the method/technique of the chapter.*

Imagine you hire a rule-following robot to trade for you. It never gets scared, greedy, or bored — it just obeys the rules. That is the appeal of a **mechanical system**: it strips out emotion, enforces discipline, cuts losses, and lets winners run in the direction of the trend.

The catch is that most such robots are **trend-followers**. They make money when the market moves in a sustained direction, and they get chopped to pieces (whipsawed) when the market just wobbles sideways. Wilder's **Parabolic SAR** is one such robot: it plots a trailing stop as a line of dots that starts slow and *accelerates* as the trend runs, flipping your position from long to short (and back) whenever price hits the dot. It is always in the market.

Because the robot cannot tell a trending market from a range, you give it a supervisor: the **ADX line**. ADX rates trend *strength* from 0 to 100 — high/rising means "let the trend-follower run," low/falling means "switch it off and use an oscillator instead." The companion **+DI / −DI** lines tell you the trend's *direction* and can filter out the trend-follower's bad signals. The professional way to use all of this: let the computer confirm and discipline your judgment, not replace it.

---

## 4. When to Use It

- **Strongly trending markets** — the ideal environment for Parabolic SAR and any trend-following system; ride the trend and let profits run.
- **As a discipline/confirmation filter** — allow no shorts while the computer's trend is up, and no longs while it is down, even if you trade discretionarily (or fundamentally).
- **As a screening/alert tool** — automate signals across a large universe of markets and instantly surface recent trend changes and candidates.
- **When you need to remove emotion** — periods where fear/greed or "top-and-bottom picking" have hurt your results.
- **Regime selection with ADX** — trade trend systems on markets with the highest ADX ratings; use oscillators on markets with low directional movement.

---

## 5. When NOT to Use It

- **Non-trending / sideways markets** — Wilder estimated strong trends occur only ~30% of the time; trend systems whipsaw constantly the other ~70%.
- **Following a system blindly** — it will not recognize long-term support/resistance, oscillator divergences, or a completed Elliott fifth wave, and will stay long well past the turn.
- **As a substitute for knowledge** — a trader not schooled in the underlying indicators will be overwhelmed and lulled into false confidence.
- **When the market is topping/bottoming** — mechanical systems make no allowance for anticipating reversals; they ride until the trend actually turns.
- **Parabolic SAR alone** — it is very sensitive and generates frequent/early signals; Murphy recommends it should probably not be used unfiltered.

---

## 6. Advantages & Disadvantages

**Advantages (of mechanical systems, per Murphy)**
- Human emotion is eliminated.
- Greater discipline is achieved.
- More consistency is possible.
- Trades are taken in the direction of the trend.
- Participation is virtually guaranteed in every important trend.
- Profits are allowed to run; losses are minimized.

**Disadvantages (of mechanical systems, per Murphy)**
- Most mechanical systems are trend-following.
- Trend-following systems rely on major trends to be profitable.
- They are generally unprofitable when markets are not trending.
- Markets spend long periods *not* trending, so the system underperforms for extended stretches.
- The system cannot recognize a non-trending market or turn itself off, and makes no allowance for anticipating reversals.

---

## 7. Risks

- **Whipsaw risk** — the defining hazard of trend systems in sideways ranges; the Parabolic flips repeatedly, bleeding capital.
- **Failure to preserve capital** — a system judged only on trending-market profits can give it all back in a range; capital preservation off-trend is the real test.
- **Blind-following risk** — ignoring support/resistance, divergences, and pattern context because "the system says so."
- **Over-optimization / curve-fitting** — tuning a system to fit past data so well that it fails on new data (the pitfall behind "test and optimize").
- **False confidence from data overload** — assuming more computer power automatically means better results.
- **Reversal lag** — the system stays in a position until well after the market has changed direction, surrendering open profits.

---

## 8. Key Formulas & Calculations

This chapter is largely conceptual, but it centers on two of Wilder's quantified systems. The mechanics below are the standard Wilder definitions (14 periods is Wilder's default), described accurately as background — Murphy presents them descriptively rather than deriving them.

**Parabolic SAR (Stop-And-Reverse)** — an accelerating trailing stop:

```
SAR(tomorrow) = SAR(today) + AF × ( EP − SAR(today) )

EP = Extreme Point = highest high so far in an uptrend
                     (lowest low so far in a downtrend)
AF = Acceleration Factor: starts at 0.02, +0.02 each time a NEW EP is made,
     capped at 0.20
```
- The stop starts slow (small AF) to give the trend room, then accelerates toward price. When price crosses the SAR, the position **stops and reverses**. Dots sit *below* price in an uptrend, *above* price in a downtrend.

**Directional Movement (DMI) and ADX** — direction + trend strength:

```
+DM = today's High − yesterday's High   (if up-move is larger and positive)
−DM = yesterday's Low − today's Low      (if down-move is larger and positive)
TR  = True Range

+DI = 100 × ( smoothed +DM / smoothed TR )      → upward movement
−DI = 100 × ( smoothed −DM / smoothed TR )      → downward movement

DX  = 100 × | (+DI) − (−DI) | / ( (+DI) + (−DI) )
ADX = smoothed (e.g., 14-period) average of DX      → scale 0–100
```
- **Buy** when **+DI crosses above −DI**; **sell** when **+DI crosses below −DI**.
- **ADX rates trend strength, not direction.** Rising ADX (esp. above ~20 turning up) = trending, favour trend systems / moving averages; falling ADX (esp. dropping from above ~40) = range building, favour oscillators. Murphy notes ADX is essentially a smoothed measure of the spread between +DI and −DI.

---

## 9. 📈 Practical Example — NIFTY / BANKNIFTY (Illustrative, *not* from the book)

> Hypothetical figures for teaching only.

**Using ADX + DMI as a regime filter on a Parabolic trend system.**

Suppose BANKNIFTY has been ranging and then begins to move:

- The **14-period ADX** turns up from **18 to 27** — trend strength is building. This is the green light to let a trend-following approach run.
- The **+DI line crosses above the −DI line** at ~48,000 — direction is *up*. A trend trader now trusts long-side signals only.
- The **Parabolic SAR** dots sit just below price near **47,600** and begin accelerating upward as BANKNIFTY rallies to 50,000; the rising dot becomes the trailing stop-and-reverse level.
- An options trader aligned with this read might favour **bullish, trend-aligned structures** while ADX is rising, and would **ignore Parabolic sell signals** as long as +DI stays above −DI (the DMI filter removes several range-bound whipsaws).

Now the regime changes:

- ADX **peaks above 40 and rolls over** — an early warning the up-move is tiring. The Parabolic is still long, but the supervisor (ADX) says "trend is weakening."
- BANKNIFTY starts chopping 49,000–50,000. A blindly-followed Parabolic would **whipsaw** long/short repeatedly; the disciplined trader instead **switches to oscillators** (e.g., RSI/Stochastic) suited to a range, cutting position size and standing aside from fresh trend bets until ADX turns up again.

**Takeaway:** the mechanical signal (Parabolic) never "knew" the trend ended — the **ADX filter** and the trader's judgment did.

---

## 10. Common Beginner Mistakes

- Believing that **more computer power = better trading**; buying software without learning the indicators.
- **Following a mechanical system blindly**, ignoring support/resistance, divergences, and pattern context.
- Running a **trend-following system in a range** and getting whipsawed, then blaming the system.
- Using **Parabolic SAR alone** rather than filtering it with DMI/ADX.
- **Over-optimizing** a system to past data (curve-fitting) and assuming past profits will repeat.
- Drowning in the **80-study menu** instead of mastering a few basic tools.
- Judging a system only by its trending-market profits, ignoring its **behaviour in ranges**.

---

## 11. Professional Risk-Management Tips

- **Filter before you follow** — use a trending-market detector (ADX line) to decide *when* to deploy a trend system at all.
- **Combine, don't isolate** — pair the sensitive Parabolic with the DMI lines as a screen; take only signals aligned with +DI/−DI direction.
- **Use signals as discipline** — no shorts while the computer trend is up, no longs while it is down; this keeps you off the "top-and-bottom picking" trap.
- **Respect the reversal blind spot** — get defensive and take partial profits at long-term S/R, divergences, or a completed Elliott fifth, rather than waiting for the system to turn.
- **Test honestly, optimize sparingly** — back-test on real data and guard against curve-fitting; a system's ability to *preserve capital* in ranges matters as much as trending profits.
- **Automate alerts, keep judgment** — let the computer screen and flag trend changes across many markets, but make the trade decision yourself.

---

## 12. Related Chapters & Strategies

- **Ch. 2 — Dow Theory** (trend definition; the trend-following foundation these systems mechanize).
- **Ch. 4 — Basic Concepts of Trend** (trendlines, support/resistance the system ignores).
- **Ch. 9 — Moving Averages** (the classic trend tools ADX says to favour when trending).
- **Ch. 10 — Oscillators (and CCI, RSI, Stochastics, %R)** (the tools to use when ADX is falling / markets range; divergences the system can't see).
- **Ch. 13 — Elliott Wave Theory** (the fifth-wave reversal a mechanical system won't recognize).
- **Ch. 17 — The Link Between Stocks & Futures / advanced computer use** (Murphy's forward pointer to neural networks and more sophisticated computer applications).

---

## 13. AI Search — Keywords & Tags

**Keywords:** computers and trading systems, mechanical trading system, remove human emotion, discipline and consistency, trend-following system, Welles Wilder, Parabolic SAR stop and reverse, acceleration factor, Directional Movement System, DMI, +DI −DI crossover, ADX line 0 to 100, trend strength filter, rising ADX moving averages, falling ADX oscillators, whipsaw in trading range, testing and optimization, curve-fitting, EasyLanguage TradeStation, grouping tools and indicators, computer as a tool not a crutch.

**Tags:** `#trading-systems` `#mechanical-systems` `#trend-following` `#parabolic-sar` `#dmi` `#adx` `#directional-movement` `#welles-wilder` `#optimization` `#systems-management` `#intermediate`

---

## 14. Quick Revision (Cheat Sheet)

| Item | Key Point |
|---|---|
| **Big idea** | The computer is a *tool*, not a crutch; it makes a good technician better but won't fix a poor one. |
| **Mechanical pros** | Removes emotion · discipline · consistency · trades with the trend · lets profits run, cuts losses. |
| **Mechanical cons** | Mostly trend-following · need major trends · unprofitable/whipsawed in ranges · can't turn itself off. |
| **Trend reality** | Wilder: strong trends occur ~30% of the time → trend systems fail ~70% of the time. |
| **Parabolic SAR** | "Stop-and-reverse," always in market; accelerating trailing stop (dots below/above price). Sensitive — don't use alone. |
| **DMI (+DI/−DI)** | +DI crosses above −DI = buy; below = sell. Use as a filter on Parabolic. |
| **ADX line (0–100)** | Rates *trend strength*, not direction. Rising = trend (use MAs); falling = range (use oscillators). |
| **Filter rule** | Rising ADX (up through ~20) starts a trend; ADX falling from above ~40 warns trend is weakening. |
| **Pro use** | Signals as discipline/confirmation + alerts; test but don't over-optimize; keep human judgment. |
| **Reversal blind spot** | System ignores S/R, divergences, Elliott 5th — trader must get defensive there. |

---
*Enriched knowledge-base entry · Source: John J. Murphy, "Technical Analysis of the Financial Markets" (NYIF, 1999), Chapter 15. Practical NIFTY/BANKNIFTY illustrations are original additions, not from the book.*
