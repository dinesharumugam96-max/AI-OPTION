# Chapter 3: Stylized Facts About Returns and Volatility — Enriched Study Notes

> **Source:** Euan Sinclair, *Volatility Trading* (2nd ed., Wiley, 2013) — Chapter 3.
> **Purpose:** Enrichment notes for an AI Options Trading Knowledge Base. Practical examples are editorial additions and are clearly marked.

## 1. Chapter Summary

Chapters 1 and 2 covered *why* we measure and forecast volatility and *how* we estimate it. Chapter 3 asks a more basic question: **how does volatility actually behave?** The answer is given through *stylized facts* — statistical features that recur so consistently across markets that they are treated as broadly true, even though they are qualitative generalities rather than precise laws.

The central message is that financial returns and volatility do **not** conform to the simple assumptions baked into the Black-Scholes-Merton (BSM) model (constant volatility, normally distributed returns). Instead:

- Volatility is not constant — it **clusters**, **mean-reverts**, and shows **long memory**.
- Returns are **not normal** — they have **fat tails** (excess kurtosis) and are usually **negatively skewed**.
- Volatility and returns are **negatively correlated** (the **leverage effect**), and this relationship is **asymmetric** — falling prices raise volatility more than rising prices lower it.
- Volatility and **volume** are strongly positively correlated.
- The **distribution of volatility** itself is roughly **log-normal** (right-skewed).

Sinclair is explicit that he is not trying to build a single model that captures all of these. Rather, these facts are the empirical foundation that justifies the "tweaks and fudges" the rest of the book applies to BSM and to the volatility-estimation problem. As a volatility trader, knowing these facts is non-negotiable regardless of how quantitative your approach is.

## 2. Key Concepts

- **Stylized fact** — A feature of financial data consistent enough to be generally accepted as truth; a qualitative generality, not a precise statement.
- **Volatility clustering** — Large moves follow large moves, small follow small (Mandelbrot, 1963); squared and absolute returns show significant, slowly decaying autocorrelation.
- **Long memory** — The slow decay of the autocorrelation function of absolute/squared returns.
- **Mean reversion of volatility** — Short-term volatility reverts toward a longer-term mean; detectable via the variance ratio test (Campbell, Lo, MacKinlay, 1997).
- **The moving/uncertain mean** — Volatility mean-reverts, but the level of the mean itself drifts slowly and is often not obvious (baseball-hitter analogy: revert to last year's .277 or the career .300?).
- **Absence of autocorrelation in returns** — Raw returns are essentially uncorrelated across lags (≈ 0), unlike their absolute/squared values — this is why price is much less predictable than volatility.
- **Fat tails / excess kurtosis (leptokurtosis)** — Large moves occur far more often than a normal distribution predicts.
- **Negative skew** — Returns are usually skewed to the downside.
- **Overnight kurtosis** — Most of a stock's kurtosis comes from close-to-open (overnight) returns, driven by news released when markets are closed (e.g., earnings).
- **Leverage effect** — Volatility rises when price falls; negative return–volatility correlation, **asymmetric** (down moves raise vol more than up moves lower it); strongest in equity indices, absent in currencies.
- **Volatility–volume relationship** — Strong positive correlation across all timescales; causality is unclear but the link is robust.
- **Log-normal volatility distribution** — Volatility is heavily right-skewed; it spends far more time in low states than high states, and its level differs sharply between bull and bear regimes.
- **Aftershocks** — Large returns tend to be followed by further large returns (a consequence of clustering).

## 3. The Core Ideas in Simple Language

**Volatility has a memory; price does not.** If today was wild, tomorrow will probably be wild too. If today was calm, tomorrow is probably calm. This is why option traders say "tomorrow's volatility will be about the same as today's" — and that rule of thumb works surprisingly well. But the *direction* of tomorrow's price move is essentially unpredictable from today's move (returns have almost zero autocorrelation). So we can forecast *how much* the market will move far better than *which way* it will move.

**But volatility doesn't run away forever — it snaps back.** A period of high volatility eventually calms down, and a period of dead-calm volatility eventually wakes up. Volatility reverts to some average level. The catch: that "average level" is itself a slowly moving target. The mean in a calm decade is not the mean in a crisis decade.

**Big moves happen more often than the textbook normal curve says.** Markets crash and spike far more than a bell curve allows. The 1987 crash (−20.47% in a day) was, under a normal distribution, roughly a once-in-forever event (probability ~10⁻⁸⁸) — yet it happened. That is what "fat tails" means.

**Fear moves faster than greed.** When prices fall, volatility jumps hard. When prices rise, volatility drifts down only gently. This asymmetry (the "leverage effect") is why equity index options carry a downside volatility skew.

**When everyone trades, everything moves.** High volume and high volatility go together, always.

**Calm is the norm, chaos is the exception.** Volatility spends most of its life in low states, punctuated by occasional violent spikes — so its distribution leans heavily to the right (log-normal-ish).

## 4. When to Use / Apply These Facts

These facts are not a strategy — they are the empirical bedrock you apply *whenever* you forecast volatility or price options. Concretely, apply them when:

- **Forecasting short-horizon volatility.** Clustering justifies using recent realized volatility as a baseline forecast ("today ≈ tomorrow").
- **Building longer-horizon forecasts.** Mean reversion justifies pulling long-dated volatility forecasts *toward* a long-run mean rather than extrapolating current levels.
- **Sizing tail risk.** Fat tails and negative skew justify assuming that extreme moves are more likely than a normal model implies — size positions and stress tests accordingly.
- **Understanding the volatility skew/smile.** Fat tails + downside asymmetry are precisely what the implied-volatility surface prices in (studied in Chapter 5).
- **Trading equity indices specifically.** The leverage effect is most prominent here, so a negative price–vol correlation should be assumed.
- **Filtering signals with volume.** Because volume and volatility co-move, volume can act as a confirmation filter to avoid false volatility signals.
- **Regime-aware trading.** Because the volatility distribution differs in bull vs. bear markets (e.g., S&P median 30-day vol was 21.6% below the 200-day MA vs. 12.1% above it), condition your expectations on the current regime.

## 5. When NOT to Rely on These (Caveats)

- **They are generalities, not guarantees.** A stylized fact is "consistent enough to be generally accepted," not a law. Any single day, stock, or period can violate any of them.
- **The leverage effect is asset-specific.** It is strong in equity indices, present in single stocks, bonds, and many commodities — but **does not generally apply to currencies**. Don't assume negative return–vol correlation in FX.
- **The mechanism behind the "leverage effect" is not settled.** The financial-leverage story "sounds plausible but doesn't seem to explain the effect in practice" (Figlewski and Wang, 2000). Use the *pattern*, not the *explanation*.
- **The long-run mean is a moving target.** Mean reversion is real, but reverting to the *wrong* mean (last year's vs. the decade's vs. the regime's) can be worse than not reverting at all.
- **Volume causality is undetermined.** Volume and volatility co-move, but you cannot cleanly say one causes the other — treat volume as a correlate/filter, not a driver.
- **Clustering strength varies by market and regime.** It is larger in developed than emerging markets, more pronounced in bear markets than rallies, and its autocorrelation *decays fastest* during crashes — so the "today ≈ tomorrow" persistence weakens exactly when it matters most.
- **The exact volatility distribution is uncertain.** Some studies say log-normal, others say a power-law tail; Sinclair notes the precise form is "probably unimportant" — so don't over-fit to one parametric choice.

## 6. Advantages & Disadvantages (of trading on these facts)

**Advantages**

- **Universality.** They hold across indices, single stocks, commodities, and currencies (with noted exceptions), so lessons transfer across products.
- **Predictability of volatility.** Clustering + mean reversion make volatility genuinely forecastable — the core edge for a volatility trader.
- **Model correction.** They tell you precisely *where and how* BSM's normality assumption fails, so you know which adjustments (skew, kurtosis, regime) matter.
- **Robustness.** Most are robust to how volatility is estimated and to measurement choices (e.g., the bull/bear split is robust to the moving-average length used).

**Disadvantages**

- **Qualitative, not precise.** They give direction, not exact numbers; you gain breadth but "lose some ability to make precise statements."
- **No unifying model.** No single tractable model captures all of them at once, so practice relies on approximations and fudges.
- **Regime dependence.** Their strength changes with market state, so a static application misfires during transitions.
- **Ambiguous causation.** Several (volume–volatility, the leverage-effect mechanism) are correlations of uncertain cause, limiting how far you can lean on them predictively.

## 7. Risks

The risks here are risks of *misapplying* the facts, not risks of a specific trade:

- **Underestimating tail risk.** Trusting a normal/BSM model understates crash probability by astronomical margins (the 1987 example: ~10⁻⁸⁸ under normality vs. actually occurring). Short-volatility positions are especially exposed.
- **Assuming volatility persistence during panics.** Clustering suggests calm-follows-calm, but autocorrelation decays fastest in crashes — persistence assumptions can break exactly when losses concentrate.
- **Reverting to the wrong mean.** Anchoring on an outdated long-run volatility mean can cause systematically wrong forecasts as the true mean drifts.
- **Ignoring overnight gap risk.** Most single-stock kurtosis is overnight (earnings, halted-then-reopened stocks). Positions held over the close/earnings face fat-tailed gap risk that intraday behavior masks.
- **Directional overconfidence.** Because volatility is predictable, traders may wrongly assume *direction* is too — but returns are essentially uncorrelated across lags.
- **Symmetry assumption in equities.** Treating up-vol and down-vol as symmetric ignores the leverage effect and mis-hedges/mis-prices skew.
- **Over-relying on volume signals.** Because causality is unclear, treating volume as a reliable predictor rather than a confirming filter can generate false signals.

## 8. Important Formulas

> The chapter is largely qualitative and does not derive formulas; it *names* several statistical quantities and reports their values. Below are the clean standard definitions of the quantities the chapter actually invokes, plus the numerical facts it states.

**Excess kurtosis** (the "fat tails" measure the chapter reports throughout):

$$\text{Excess Kurtosis} = \frac{E\left[(r - \mu)^4\right]}{\sigma^4} - 3$$

A normal distribution has excess kurtosis = 0. Positive values indicate fat tails. Chapter values include: S&P 500 daily log returns 1950–2011 ≈ **21.3**; and from Table 3.1: Gold 5.1, WTI Oil 2.1, Nasdaq 9.9, DAX 30 4.5, FTSE 100 7.9, Silver 5.1, Hang Seng 32.7, IBM 9.9, MSFT 6.4, GOOG 8.8.

**Autocorrelation function (ACF) at lag k** (used to demonstrate clustering / long memory):

$$\rho(k) = \frac{\text{Cov}(x_t,\, x_{t-k})}{\text{Var}(x_t)}$$

The chapter applies this to **squared returns** $r_t^2$ and **absolute returns** $|r_t|$ (both significantly positive and slowly decaying → clustering and long memory), and to **raw returns** $r_t$ (≈ 0 at all lags). Absolute returns are more highly autocorrelated than squared returns.

**Skewness** (the chapter notes returns are "usually negatively" skewed):

$$\text{Skewness} = \frac{E\left[(r - \mu)^3\right]}{\sigma^3}$$

**Mean-reversion via the variance ratio** (variance ratio test, Campbell, Lo, MacKinlay, 1997 — stated verbally in the chapter): volatility measured from **daily** returns exceeding volatility measured from **longer-period** returns signals mean reversion. The chapter's VIX figures (annualized) illustrate this:

$$\sigma_{\text{daily}} = 0.96 \;>\; \sigma_{\text{weekly}} = 0.84 \;>\; \sigma_{\text{monthly}} = 0.59 \quad (\text{VIX, 1990–2011})$$

**Leverage-effect asymmetry** (illustrated numerically, not via a formula): SPY 2000–2011 average positive daily return 0.008891 vs. average negative daily return 0.01007 (negatives ~13% larger); QQQ 0.013418 vs. 0.01504 (~12% larger).

## 9. Practical Example (NIFTY / BANKNIFTY)

> **Editorial addition — not from the book.** Illustrative numbers only.

The following applies Chapter 3's facts to Indian index options using realistic conventions: **NIFTY lot = 75, BANKNIFTY lot = 35**, prices in points, weekly and monthly expiries, and India VIX as the implied-volatility gauge.

**Setup.** Suppose over the last few weeks NIFTY 30-day realized volatility has been running at ~10% (annualized) with India VIX near 11 — a calm, low-volatility regime. NIFTY spot is 24,000.

**(a) Clustering → volatility forecast.** Applying "tomorrow ≈ today," you expect the near-term realized volatility to stay around 10%. A weekly NIFTY straddle would therefore be priced off roughly this level. At 10% annualized, the expected one-week move is about:

$$24{,}000 \times 0.10 \times \sqrt{\tfrac{7}{365}} \approx 24{,}000 \times 0.0138 \approx 332 \text{ points.}$$

So an at-the-money weekly straddle "should" cost on the order of ~330 points. On a 75 lot, that is ~₹24,750 of premium per lot.

**(b) Mean reversion → term-structure view.** India VIX at 11 is well below its multi-year mean (say ~15). Mean reversion suggests longer-dated (monthly) implied volatility should sit *above* spot realized — you'd expect the monthly straddle to price in vol closer to the ~15 mean than the ~10 spot realized. A trader might prefer to *own* longer-dated vol and *sell* the very front week, expecting reversion upward over time (while respecting that the "mean" itself drifts).

**(c) Leverage effect → skew and gap risk.** Because index leverage effect is strong, a sharp NIFTY drop would spike India VIX far more than an equivalent rally would compress it. Suppose global risk-off hits and NIFTY gaps down 3% (−720 points) overnight: India VIX might jump from 11 to 20+. A short-straddle seller who assumed symmetric, persistent low vol is now hit on both the delta (the gap) and the vega (the vol spike). This is the fat-tail + asymmetry combination.

**(d) Overnight kurtosis → event risk.** Most tail risk in Indian single names (and index gaps) arrives *between* sessions — global cues, RBI policy, results season, or geopolitical news over the weekend. A BANKNIFTY short strangle carried over an RBI policy date faces overnight-kurtosis risk: an intraday-calm week says nothing about the policy-day gap.

**(e) Volume filter.** If India VIX and NIFTY option volumes are both rising together, treat that as confirmation that a genuine volatility expansion is underway (volume–volatility co-movement) rather than noise — a reason not to fade the move too early.

**Position-sizing takeaway (illustrative).** Because a normal model would grossly understate the gap scenario in (c), a BANKNIFTY short-vol seller should size to survive, say, a 4–5% overnight index gap — *not* the 1–2% a bell curve would call "extreme." On a 35 lot with BANKNIFTY at 52,000, a 4% gap is ~2,080 points ≈ ₹72,800 of underlying move per lot before Greeks — the number to stress against, not the "typical" day.

## 10. Common Beginner Mistakes

- **Assuming constant volatility.** Treating the market as if BSM's flat-vol world were real, and being blindsided when vol clusters and spikes.
- **Using a normal distribution for risk.** Sizing tail risk with a bell curve and therefore massively underestimating crash odds.
- **Confusing volatility predictability with price predictability.** Volatility is forecastable; direction (returns) is essentially not.
- **Extrapolating current vol indefinitely.** Ignoring mean reversion and pricing long-dated options off a transient spike or lull.
- **Assuming up/down symmetry in equities.** Missing the leverage effect and therefore the downside skew in index options.
- **Ignoring overnight/event gaps.** Judging risk from calm intraday action while most kurtosis lives in the overnight/earnings gaps.
- **Applying the leverage effect to currencies.** It generally doesn't hold in FX.
- **Believing the "financial leverage" story literally.** The name explains the label, not the mechanism (which is unsettled).
- **Treating stylized facts as exact laws.** They are robust generalities, not precise, always-true rules.

## 11. Professional Risk-Management Tips

- **Anchor short-term vol forecasts on recent realized vol, then blend toward a long-run mean for longer horizons** — this operationalizes clustering + mean reversion.
- **Stress-test against fat tails, not normal tails.** Assume extreme moves are far more likely than Gaussian math implies; ensure short-vol books survive multi-sigma gaps.
- **Assume asymmetry in equity/index vol.** Hedge and price for volatility rising faster on the way down; respect the downside skew.
- **Carry explicit overnight/event-gap risk budgets**, especially around earnings and scheduled announcements, since that is where kurtosis concentrates.
- **Condition on regime.** Track a trend filter (e.g., 200-day moving average) and expect materially higher median volatility in bear phases than bull phases.
- **Use volume as a confirmation filter** for volatility signals to reduce false positives — "even just as a final filter."
- **Re-estimate the long-run mean periodically.** The mean drifts; a stale anchor produces biased forecasts.
- **Expect faster autocorrelation decay in crises.** Don't over-rely on volatility persistence exactly when a panic is underway.

## 12. Related Strategies / Chapters

- **Chapter 1 — (Why measure/forecast volatility):** motivates the need to understand volatility; Chapter 3 supplies the empirical behavior.
- **Chapter 2 — (How to estimate/forecast volatility):** these facts (clustering, mean reversion) are what make estimation and forecasting work; the chapter explicitly links the leverage-effect asymmetry to the *first-exit-time* volatility idea from Chapter 2 (Jensen, Johansen, Simonsen, 2003).
- **Chapter 5 — (The implied volatility surface):** fat tails and the return-distribution asymmetry are precisely what the implied-volatility surface (skew/smile) reflects — Sinclair points forward to Chapter 5 for this.
- **Downstream methods:** these stylized facts justify the "tweaks and fudges" applied to the BSM framework throughout the rest of the book.

## 13. Keywords & Tags (for AI Search)

stylized facts, volatility clustering, long memory, autocorrelation, squared returns, absolute returns, mean reversion, variance ratio test, fat tails, excess kurtosis, leptokurtosis, negative skew, non-normal returns, leverage effect, return-volatility correlation, asymmetric volatility, overnight kurtosis, gap risk, earnings risk, volume-volatility relationship, log-normal volatility, volatility distribution, bull bear regime, 200-day moving average, VIX, India VIX, Mandelbrot, Campbell Lo MacKinlay, Black-Scholes-Merton assumptions, tail risk, aftershocks, volatility forecasting, NIFTY, BANKNIFTY

## 14. Quick Revision

- **Volatility clusters** — big moves follow big moves; squared and absolute returns are autocorrelated (absolute more so); raw returns are not. Rule of thumb: tomorrow's vol ≈ today's.
- **Volatility mean-reverts** — it snaps back toward a long-run mean, but that mean drifts slowly and is often unclear.
- **Returns are non-normal** — fat tails (S&P excess kurtosis ≈ 21.3) and usually negative skew; the 1987 −20.47% day was "impossible" (~10⁻⁸⁸) under normality yet happened.
- **Leverage effect** — vol rises when price falls, asymmetrically (down > up); strong in equity indices, absent in currencies; mechanism unsettled.
- **Overnight kurtosis** — most single-stock tail risk arrives between sessions (earnings/news); Exxon and Chevron are exceptions (news arrives intraday).
- **Volume ↔ volatility** — strongly positively correlated across all timescales; causality unknown; useful as a filter.
- **Volatility distribution** — right-skewed/log-normal; spends most time low, occasionally spikes; higher median in bear than bull markets (21.6% vs. 12.1% for S&P, 1990–2011).
- **Bottom line** — these facts show *why* BSM's constant-vol, normal-return world is wrong, and they make volatility (not direction) forecastable.

## 15. Fidelity Note

Sections 1–8 and 10–14 report Chapter 3's content and figures faithfully (clustering, mean reversion, fat tails/kurtosis, negative skew, overnight kurtosis, the leverage effect and its asymmetry, the volume–volatility link, and the log-normal volatility distribution), with the chapter's cited numbers preserved. The formulas in Section 8 are the standard textbook definitions of statistics the chapter names verbally (the chapter itself derives no formulas). Section 9 (NIFTY/BANKNIFTY) is an editorial illustration using invented but realistic numbers and is not from the book.
