---
title: "Chapter 3 — Chart Construction"
source: "Technical Analysis of the Financial Markets — John J. Murphy (New York Institute of Finance, 1999)"
chapter: 3
category: Foundations
difficulty: Beginner
tags: [chart-construction, bar-chart, line-chart, candlesticks, point-and-figure, arithmetic-scale, logarithmic-scale, volume, open-interest, ohlc, timeframes]
keywords: [chart construction, daily bar chart, line chart, candlestick chart, point and figure, open high low close, ohlc, arithmetic versus logarithmic scale, semilog scale, volume bars, futures open interest, weekly monthly charts, price time chart, closing price tic, opening price tic]
last_updated: 2026-07-15
---

# Chapter 3 — Chart Construction

> **📚 Knowledge-base note:** This is an *enriched study companion* to Murphy's chapter — not a rewrite. All core concepts below are drawn from the original text. Any section labelled **📈 Practical Example (Illustrative)** is an original teaching addition applied to Indian index markets (NIFTY / BANKNIFTY); it is **not** from Murphy's book and uses hypothetical numbers for instruction only.

---

## 1. Chapter Summary

This chapter is the mechanical foundation of the whole book: it explains how raw price data becomes a chart before any analysis begins. Murphy surveys the main chart types — the **daily bar chart** (the most widely used), the **line (close-only) chart**, the **point and figure chart**, and the increasingly popular **candlestick chart** — and shows how each encodes the same underlying data differently. He details how a single bar records four prices (open, high, low, close), how the horizontal and vertical axes represent time and price, and how **volume** and (for futures) **open interest** are plotted beneath the price. He also contrasts **arithmetic** and **logarithmic (semilog)** price scaling, and extends the bar chart across timeframes — intraday, daily, weekly, and monthly. The closing thought: the chart itself is only a recording tool — like a scalpel or a paintbrush, it has little value until the analyst knows how to use it.

---

## 2. Key Concepts

- **Bar chart** — each day's range is a single vertical bar from high to low; a **tic on the right** marks the close and a **tic on the left** marks the open. It encodes all four values: open, high, low, close (OHLC).
- **Line (close-only) chart** — connects successive closing prices into a solid line; favoured by chartists who see the close as the most important price of the day.
- **Point and figure chart** — a compressed, time-independent view using alternating columns of **X's (rising prices)** and **O's (falling prices)**; buy/sell signals are more precise (covered fully in Chapter 11).
- **Candlestick chart** — the Japanese version of bar charting; same four prices, but a thin **shadow** shows the high–low range and a wider **real body** shows the open-to-close distance. White (or hollow) body = close above open; black (or filled) body = close below open. The **open–close relationship** is the key.
- **Arithmetic scale** — equal vertical distance for each unit of price change (every point equidistant).
- **Logarithmic / semilog (ratio) scale** — equal vertical distance for equal *percentage* moves; often better for very long-range trend analysis.
- **Price-and-time framework** — vertical (y) axis = price; horizontal (x) axis = time. Most services use five-day weeks; closed/holiday days are left blank.
- **Volume** — total trading activity for the period, plotted as vertical bars along the bottom.
- **Open interest (futures)** — total outstanding contracts held by one side (longs *or* shorts), plotted as a solid line above volume, below price. Stocks show volume but not open interest.
- **Timeframes** — the same construction method scales from intraday (as short as 5 minutes) to daily, weekly (~5 years of history), and monthly (~20 years).

---

## 3. The Method in Simple Language

> *Note: Murphy's chapters describe technical-analysis **methods**, not options strategies. Throughout this knowledge base, "strategy" = the method/technique of the chapter.*

A chart is just a picture of "what price did, and when." Time runs left-to-right along the bottom; price runs bottom-to-top up the side. For each trading day you draw one **vertical bar** from the day's low up to its high — that's the range. Add a little tic on the **left** for where trading opened and a tic on the **right** for where it closed, and one bar now tells you the open, high, low, and close at a glance. Move one step right and draw the next day.

If you only care about closes, join them into a **line chart**. If you want to *see* whether buyers or sellers won the day, use **candlesticks**: the fat body shows the distance from open to close, coloured light when price rose and dark when it fell. Underneath the price you stack **volume** bars (how much traded), and for futures a line for **open interest** (how many contracts are still open). Finally, decide how to space the price scale: **arithmetic** (every point the same height) or **logarithmic** (every *percentage* move the same height) — the log scale keeps long, multi-year trends honest.

---

## 4. When to Use It

- **Every time you analyse a market** — construction is the prerequisite for every tool in later chapters.
- **Bar or candlestick charts** when you need the full OHLC picture and intend to apply patterns, trendlines, or indicators.
- **Line charts** when you want the cleanest read of the trend using only closing prices, or to de-clutter noisy intraday ranges.
- **Weekly and monthly charts** for longer-range trend analysis and perspective (5–20 years) that daily charts miss.
- **Intraday charts** (down to 5-minute bars) for short-term timing.
- **Logarithmic scaling** for very long-range charts or instruments that have moved through large percentage ranges.
- **Volume (and open interest for futures)** to confirm the conviction behind price moves.

---

## 5. When NOT to Use It

- This chapter is **purely foundational** — it teaches recording, not forecasting; do not expect entry/exit signals from construction alone.
- **Open interest** does not apply to stocks — only to futures and options-style contracts with a fixed supply of contracts.
- **Arithmetic scaling** can visually distort long, multi-year moves — a doubling early on looks much smaller than a smaller absolute move later; prefer log scaling there.
- **Log scaling** on a short-range daily chart adds little and can confuse beginners; arithmetic is usually fine short-term.
- Do not over-rely on a **single timeframe** — a daily chart alone can hide the larger weekly/monthly trend.
- In futures, remember early-life and near-expiration volume/open-interest distortions (see §7) — don't read direction into them.

---

## 6. Advantages & Disadvantages

**Advantages**
- Simple and universal: bar-chart construction is "extremely simple" yet captures all four key prices.
- **Interchangeable tools** — anything you can do on a bar chart you can also do on a candlestick chart.
- Flexible across every timeframe with the same method (intraday → monthly).
- Point-and-figure and candlestick views offer alternative lenses (precision signals; open–close emphasis).
- Volume and open interest add a second dimension of information beyond price.

**Disadvantages**
- The chart "only records the data" — by itself it has little value without interpretive skill.
- **Scale choice matters** — arithmetic vs. log can make the same trend look materially different.
- **Futures volume/open interest are reported a day late** — the chartist works with a lag (stocks don't have this problem).
- Contract-life effects distort individual-month futures figures, forcing use of *total* figures.
- Different chart services default to different scales (stock services often log; futures services often arithmetic), creating inconsistency.

---

## 7. Risks

- **Scale-distortion risk** — reading an arithmetic long-range chart as if percentage moves were comparable; a 5→10 move (100%) and a 50→55 move (10%) span the same distance arithmetically.
- **Stale-data risk (futures)** — acting on volume/open-interest figures that are a full day old, or on merely *estimated* volume.
- **Contract-rollover risk** — mistaking rising open interest early in a contract's life, or falling open interest near expiration, for a directional signal when it is just the contract's limited-life feature.
- **Liquidity risk** — trading a futures delivery month with **low open interest**; Murphy's rule is to trade the months with the *highest* open interest.
- **Timeframe blindness** — relying solely on daily charts and losing the longer-range perspective that weekly/monthly charts provide.
- **Missing information** — treating a line chart's single close as the whole story and ignoring the intraday range, gaps, or open.

---

## 8. Key Formulas & Calculations

This chapter is **descriptive/mechanical, not quantitative** — it defines how charts are built, not indicators to compute. There are **no book formulas** here. The load-bearing *rules of encoding* are:

- **Bar chart bar:** vertical line drawn from **day's high → day's low** (the range); left tic = **open**, right tic = **close**.
- **Candlestick:** shadow = high-to-low range; real body = open-to-close distance; **white/hollow** body when *close > open*, **black/filled** body when *close < open*.
- **Point & figure:** column of **X's** = rising prices; column of **O's** = falling prices (box/reversal rules are covered in Chapter 11, not here).
- **Arithmetic scale:** equal distance = equal *price* change (each unit equidistant).
- **Logarithmic (ratio) scale:** equal distance = equal *percentage* change — e.g., 10→20, 20→40, and 40→80 (each a 100% move) occupy the **same** vertical distance.
- **Futures identity behind open interest:** for every long there is a short, so open interest counts **one side only** — not the sum of both.

---

## 9. 📈 Practical Example — NIFTY / BANKNIFTY (Illustrative, *not* from the book)

> Hypothetical figures for teaching only.

**Choosing the right chart and scale for a BANKNIFTY study.** Suppose you are reviewing BANKNIFTY over the last three years for an options thesis.

- On a **daily bar/candlestick chart**, a single day prints: open 51,200, high 51,800, low 50,600, close 51,650. The bar runs 50,600→51,800; the left tic sits at 51,200 (open) and the right tic at 51,650 (close). As a candle, the close (51,650) is above the open (51,200), so the **real body is white/hollow** — buyers won the day.
- Beneath price, a **volume** spike on the up-day would flag conviction; a shrinking volume bar on a push higher would flag a tired move.
- For the **3-year trend**, you flip from arithmetic to **semilog** scaling. On arithmetic scale a rise from 30,000→40,000 looks the same height as 40,000→50,000, even though the first is a ~33% move and the second ~25%. On **log scale**, equal percentage moves get equal height, so a multi-year up-trendline drawn across the lows fits more cleanly — the honest picture for long-range trend work.
- If you were charting a **BANKNIFTY futures** contract, you would watch **open interest**: rising OI into a rally suggests fresh money backing the move, while you'd steer option/futures activity toward the **highest-OI (most liquid) expiry** rather than a thin far-month contract.

**Takeaway:** the *same* price action can look bullish, neutral, or distorted depending on chart type, timeframe, and scale — pick them deliberately before drawing a single trendline.

---

## 10. Common Beginner Mistakes

- Confusing the **open tic (left)** with the **close tic (right)** on a bar chart.
- Misreading candle colour — forgetting that colour is set by the **close vs. open**, not by whether the day was up or down versus the *prior* close.
- Using **arithmetic scaling** for long, multi-year charts and misjudging the size of early moves.
- Ignoring **volume** entirely, or treating a line chart's close as the complete story.
- Expecting **open interest** on stock charts (it applies to futures only).
- Reading direction into **early-life or near-expiration** futures volume/open-interest changes.
- Trading illiquid, **low-open-interest** delivery months.
- Sticking to one timeframe and never checking the **weekly/monthly** context.

---

## 11. Professional Risk-Management Tips

- **Match chart to purpose:** bar/candlestick for full OHLC and pattern work, line for clean trend reads, point-and-figure for precise signal levels.
- **Use log/semilog scaling for long-range charts** so percentage moves — and trendlines — are represented honestly.
- **Read volume alongside price** as a conviction filter, not in isolation.
- In futures, **trade only the highest-open-interest months** and account for the **one-day reporting lag** and estimated-volume caveat.
- **Multi-timeframe check:** confirm the daily setup against the weekly and monthly picture before committing risk.
- Treat the chart as a **recording instrument** — build it correctly first; the interpretive edge comes from the tools in later chapters, not from the drawing itself.

---

## 12. Related Chapters & Strategies

- **Ch. 2 — Dow Theory** (uses closing prices and volume confirmation — the data this chapter plots).
- **Ch. 4 — Basic Concepts of Trend** (the first analytical tools applied to the bar chart built here).
- **Ch. 7 — Volume and Open Interest** (deep dive into the two non-price inputs introduced here).
- **Ch. 8 — Long Term Charts** (why and how to use the weekly/monthly and log-scaled charts).
- **Ch. 11 — Point and Figure Charting** (full treatment of the X/O chart introduced here).
- **Ch. 12 — Japanese Candlesticks** (full treatment of the candlestick chart introduced here).

---

## 13. AI Search — Keywords & Tags

**Keywords:** chart construction, daily bar chart, open high low close OHLC, opening tic closing tic, line chart close-only, candlestick real body shadow, white black candle open close relationship, point and figure X's and O's, arithmetic versus logarithmic scale, semilog ratio scale, equal percentage distance, price and time axes, volume bars, futures open interest one side longs shorts, volume open interest reported a day late, highest open interest liquid contract, weekly monthly bar charts, intraday five-minute bar, long-range trend perspective.

**Tags:** `#chart-construction` `#foundations` `#bar-chart` `#line-chart` `#candlesticks` `#point-and-figure` `#log-scale` `#volume` `#open-interest` `#ohlc` `#beginner`

---

## 14. Quick Revision (Cheat Sheet)

| Item | Key Point |
|---|---|
| **Big idea** | The chart records price over time; build it correctly before analysing. It's a tool, not a forecast. |
| **Bar chart** | Vertical bar = high→low range; **left tic = open**, **right tic = close**. Encodes OHLC. Most widely used. |
| **Line chart** | Connects **closing prices** only; cleanest trend read. |
| **Candlestick** | Shadow = high–low; real body = open–close. **White = close>open**, **black = close<open**. |
| **Point & figure** | Columns of **X (up)** and **O (down)**; time-independent; precise signals (Ch. 11). |
| **Axes** | y = price, x = time; 5-day weeks, holidays left blank. |
| **Arithmetic scale** | Equal distance per **price unit**. |
| **Log / semilog scale** | Equal distance per **percentage move**; best for long-range trends. |
| **Volume** | Total activity; vertical bars at the bottom. |
| **Open interest** | Futures only; outstanding contracts on **one side**; line above volume, below price; reported a day late. |
| **Timeframes** | Intraday (5-min) → daily (6–9 mo) → weekly (~5 yr) → monthly (~20 yr). |

---
*Enriched knowledge-base entry · Source: John J. Murphy, "Technical Analysis of the Financial Markets" (NYIF, 1999), Chapter 3. Practical NIFTY/BANKNIFTY illustrations are original additions, not from the book.*
