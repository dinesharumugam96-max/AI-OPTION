# Chapter 4: Volatility Forecasting — Enriched Study Notes

> **Source:** Euan Sinclair, *Volatility Trading* (2nd ed., Wiley, 2013) — Chapter 4.
> **Purpose:** Enrichment notes for an AI Options Trading Knowledge Base. Practical examples are editorial additions and are clearly marked.

## 1. Chapter Summary

Chapter 2 showed how to *measure* volatility as it stands today. Chapter 4 tackles the harder problem: **forecasting the realized volatility that will actually occur over the life of an option**, so that this forecast can be compared to the option's implied volatility. That comparison — forecast realized vol versus implied vol — is the source of a volatility trader's edge.

The chapter first asks *why* volatility should be forecastable at all when underlying returns are close to unpredictable. Sinclair answers via the Efficient Market Hypothesis: Fama's three sufficient conditions for efficiency (no transaction costs, perfect information flow, agreement on the price implications of news) are clearly violated in option markets, so it is reasonable to believe volatility markets are inefficient enough to trade profitably.

He then walks up a ladder of forecasting techniques, from crude to sophisticated:

- **Moving window** (assume the next N days look like the last N) — simple but corrupted by jumps that stay in the window then drop out abruptly.
- **EWMA** (exponentially weighted moving average) — smooths jumps but ignores mean reversion and only cosmetically handles outliers.
- **GARCH family** — adds a long-run variance the process reverts toward, producing a volatility *term structure*; fitted by maximum likelihood estimation (MLE).

Crucially, Sinclair argues a **point forecast is not what an option trader actually needs**. What matters is placing the forecast into the *distribution* of possible outcomes, done through **volatility cones**. He supplements time-series methods with **fundamental forecasting** (Sridharan 2012) and closes with the **variance premium** — the persistent tendency for implied volatility to sit above forecast realized volatility (Bakshi and Madan 2006) — which must be understood and *de-biased out* before you can tell whether an option is genuinely expensive.

## 2. Key Concepts

- **Forecasting is the whole game.** "Successful trading demands successful forecasting." All trading involves prediction, whether explicit or implicit; volatility is far more predictable than price, so it should be forecast explicitly.
- **Why volatility is forecastable.** Option markets fail Fama's (1970) three efficiency conditions — transaction costs are large (and dynamic hedging adds more), information flow is imperfect (insider trading in equity options), and there is disagreement about what news means (option prices can take weeks to adjust). Inefficient enough to trade, and likely to remain so.
- **Two stylized facts to respect** (from Chapter 3): volatility has more large moves *up* than down; volatility is locally **mean-reverting** (pulled toward a long-term mean).
- **Moving window method.** Volatility over the past N days is used as the forecast for the next N. Fatally sensitive to one-off jumps (e.g., earnings) that linger for N days then vanish.
- **EWMA.** A recursive weighted average of the latest squared return and the previous variance; λ typically 0.9–0.99. Smooths but does not truly *reason* about outliers, and assumes tomorrow's forecast variance equals the forecast for every future day (no mean reversion).
- **GARCH(1,1).** Adds a long-term variance V; if variance is high now it stays high near-term but eventually reverts. EWMA is a special case (γ = 0). Fitted by MLE.
- **Volatility term structure.** GARCH generates a forecast curve that *exponentially* decays toward the long-term mean. It **cannot** reproduce the humped term structures often seen in the market — evidence the option market "does not believe" in GARCH.
- **Maximum Likelihood Estimation (MLE).** Choose parameters that make the observed data most likely. Illustrated by the cab-number and biased-coin examples. GARCH's log-likelihood is notoriously **flat**, making fitting unstable; **variance targeting** helps.
- **GARCH is a family, not a model.** EGARCH, GJR-GARCH, IGARCH, TGARCH, AGARCH, CGARCH — many variants, none definitively best, and re-estimated parameters show little persistence. This is itself a mark against the approach for a *predictive* tool.
- **A point forecast is not enough.** Selling 15% implied against a 12% forecast looks great until you learn one-month realized has ranged 11%–35%. You need the forecast *in the context of a distribution*.
- **Volatility cone** (Burghart and Lane 1990). Plots the historical range (min/25th/median/75th/max) of realized volatility across horizons (e.g., 20/40/60/120/240 days). Short horizons fan out more widely than long ones — the "cone."
- **Overlapping-data bias.** Rolling windows induce artificial correlation and bias variance estimates; the **Hodges–Tompkins (2002)** adjustment factor corrects for it so cones can be built from rolling windows.
- **Context matters twice.** Judge implied vol against (a) its own historical cone *and* (b) the broad market — use the index implied/realized spread as a benchmark for the edge you demand elsewhere.
- **Fundamental forecasting** (Sridharan 2012). Accounting variables carry volatility information; best for longer-dated, *relative* forecasts.
- **The variance premium.** Implied vol is a persistently upward-biased estimate of realized vol (a risk/insurance premium). You must subtract the "usual" spread to de-bias forecasts. The existence of the premium does **not** mean you can always profit by selling vol.

## 3. The Core Method in Simple Language

Think of an option as a bet on how much the underlying will *move* between now and expiry. The seller of the option is quoting a price that translates into an **implied volatility** — the market's guess of future movement. Your job is to make your *own* independent guess of how volatile the underlying will really be, and trade only when the two disagree by enough to matter.

The naïve way is to look backward: "It moved 20% over the last month, so it'll move 20% next month." That is the moving-window method, and it breaks the moment something abnormal happens — a one-day earnings jump makes the last month *look* wild even though the jump is over and won't repeat tomorrow.

EWMA improves the look by weighting recent days more heavily, so old shocks fade instead of dropping off a cliff. But Sinclair's point is sharp: fading a shock *exponentially* is a cosmetic dodge. An earnings jump is a single event; there won't be a slightly smaller earnings jump tomorrow and a smaller one the day after. The honest move is to *decide* whether the event was a genuine one-off (exclude it) or a repeatable risk (weight it), not to let a decay parameter pretend to reason for you.

GARCH is the grown-up version: it says today's variance depends on yesterday's shock, yesterday's variance, *and* a long-run "normal" level it drifts back toward. That lets you draw a whole **term structure** — a forecast for 1 month, 2 months, 3 months out — instead of one number. It is genuinely useful for risk assessment (it won a Nobel Prize), but Sinclair insists it "isn't the breakthrough an option trader needs."

Why not? Because a single number — even a good one — hides the *range* of outcomes. Selling implied vol at 15% against a 12% forecast sounds like free money, but if realized vol routinely swings between 11% and 35%, you are one bad month from disaster. So the practical core method is: **forecast, then place the forecast inside the historical distribution using a volatility cone.** Ask "is this implied vol at the 90th percentile of its two-year history?" rather than "is this implied vol above my GARCH point estimate?" The percentile question is a tradeable plan; the point-estimate question is not.

Finally, before comparing forecast to implied, remember the deck is tilted: implied vol is almost always *above* realized vol because you are selling insurance. That gap (the **variance premium**) is a fee, not free edge. Subtract the usual premium first, then see whether the option is *still* rich. Only then do you have a measurable, understandable edge worth acting on.

## 4. When to Use This Method

- **Whenever you are about to trade volatility.** You cannot decide if an option is cheap or rich without an independent forecast of realized vol to compare against implied.
- **Position / swing trading rather than continuous market making.** Context-adjusted volatility cones let a position trader monitor vol and *wait* to establish a trade near the highs, exactly when market makers are eager to lighten up.
- **Time-series methods (EWMA, GARCH)** for shorter-horizon, price-driven forecasts, especially with plenty of clean **daily** data (GARCH generally wants ≥ 1,000 data points; daily is the natural timescale).
- **Volatility cones** to translate any forecast into a percentile — the recommended default for stocks and many futures, where the impact of *news* dominates and the historical distribution is more informative than a fitted model.
- **Fundamental forecasting** for **longer-dated** horizons and for ranking the *relative* volatility of stocks (fundamental data arrives far less frequently than price), and it fits commodities well too.
- **The Bakshi–Madan variance-premium model** to form a view on *why* an implied/realized spread is wide or narrow (risk aversion, skew, fat tails) and to compare relative richness across indices.

## 5. When NOT to Use This Method

- **Do not trade on a point forecast alone.** A single GARCH/EWMA number without a distributional context (a cone or a realized range) is not a sound basis for sizing a vol trade.
- **Do not rely on GARCH to produce term-structure shapes it cannot make.** GARCH term structures only decay exponentially to the mean; if the market shows a *humped* term structure, GARCH will mislead you.
- **Do not fit GARCH on thin or ill-suited data.** With far fewer than ~1,000 points, poor initial values, or **intraday** data (persistent seasonality), the fit is unreliable — you may be better off choosing parameters that "look right."
- **Do not use EWMA as if it reasons about outliers.** It only smooths them cosmetically; a genuine one-off (earnings) should be *excluded or specially weighted* by judgment, not decayed.
- **Volatility cones are often useless — even irritating — to market makers** and very active traders: by the time the cone confirms implied vol is historically high, you are already short it and losing. Cones reward *selective* traders who can choose when to have a position.
- **Do not treat the variance premium as a standing sell signal.** The premium exists, but "we can always profit by selling implied volatility" is the *wrong* conclusion (revisited in Chapter 11). Option sellers, unlike insurers, cannot reinvest the premium.
- **Do not over-invest in refining a point forecast** with neural nets, genetic algorithms, or elaborate ARMA models — Sinclair has seen no conclusive evidence they predict volatility well, and they are easy to misuse.

## 6. Advantages & Disadvantages

**Advantages**

- **Quantifies your edge.** An explicit realized-vol forecast versus implied vol tells you *how much* edge you have and your confidence in it.
- **EWMA:** simple to compute and understand; a single intuitive parameter (λ).
- **GARCH:** captures volatility clustering and mean reversion; produces a *term structure*; can be motivated by microstructure arguments; the framework is a recognized risk tool.
- **Volatility cones:** turn a forecast into an intuitive percentile; place realized, implied, and their spread into historical context; robust and practical once the overlapping-data bias is corrected.
- **Fundamental forecasting:** uses information the market's time-series models ignore; good for relative ranking and longer horizons.
- **Variance-premium awareness:** lets you de-bias forecasts and avoid mistaking a normal insurance premium for genuine mispricing.

**Disadvantages**

- **Moving window:** contaminated by one-off jumps that persist for N days then vanish abruptly.
- **EWMA:** ignores mean reversion (same forecast for every future day) and only cosmetically handles outliers.
- **GARCH:** cannot produce humped term structures; log-likelihood is very flat (hard, unstable fitting); vulnerable to retrospective curve-fitting; re-estimated parameters lack persistence; a whole *family* exists with none clearly best.
- **Point forecasts in general:** hide the distribution of outcomes, which is what actually governs trade risk.
- **Volatility cones:** backward-looking (contaminated by the same jump problem in the realized series); unhelpful to active market makers.
- **Fundamental forecasting:** slow to pay off (long stretches of poor performance, like value investing); better for relative than absolute forecasts.
- **Variance-premium models:** Bakshi–Madan is "interesting but probably incomplete" — it fails to explain that S&P spreads *narrow* as VIX rises.

## 7. Risks

- **Estimation / sampling error.** Volatility measurements carry sampling error that hits *short* horizons hardest; overlapping windows add artificial correlation and bias (needing the Hodges–Tompkins correction). Skew and kurtosis estimates are especially noisy (Chapter 5), so the variance-premium model cannot make subtle richness distinctions reliably.
- **Model risk / overfitting.** GARCH's flat likelihood and lack of parameter persistence mean a "fitted" model may be curve-fit noise; the model is meant to be *predictive*, and a vol forecast (unlike BSM as a conceptual framework) really must correspond to the future.
- **Regime change.** "Markets are always changing" — a forecast validated in the past can fail out of sample; you can only ever know how you performed historically.
- **Jump / event contamination.** Earnings and other one-off jumps bias backward-looking estimates and forecasts unless explicitly handled.
- **Mistaking the premium for edge.** Selling implied vol purely because it exceeds forecast realized vol ignores that the excess is largely a risk premium; over-selling insurance with borrowed funds is a path to ruin.
- **Being early and short.** Cones confirm "implied vol is high" only after you have been selling it all the way up — you may already be sitting on a losing position at the extreme.
- **Fat tails from the wrong source.** If fat tails are not GARCH effects, a Gaussian GARCH model does not fix the problem — "the model is wrong."

## 8. Important Formulas

All formulas below appear in Chapter 4. Notation: σ² = variance, σ = volatility, r = return, λ = EWMA decay, V = long-term (unconditional) variance, γ risk aversion (in the utility model).

**(4.1) EWMA — exponentially weighted moving average variance**

$$\sigma_t^2 = \lambda\,\sigma_{t-1}^2 + (1-\lambda)\,r_{t-1}^2$$

λ between 0 and 1 (typically 0.9–0.99); lower λ weights recent observations more.

**(4.2) GARCH(1,1), interpretable form**

$$\sigma_t^2 = \gamma V + \alpha\,r_{t-1}^2 + \beta\,\sigma_{t-1}^2$$

**(4.3) Weight constraint**

$$\gamma + \alpha + \beta = 1$$

EWMA is recovered as the special case γ = 0, α = 1 − λ, β = λ.

**(4.4) GARCH(1,1), estimation form**

$$\sigma_t^2 = \omega + \alpha\,r_{t-1}^2 + \beta\,\sigma_{t-1}^2$$

**(4.5) Long-term (unconditional) variance**

$$V = \frac{\omega}{1 - \alpha - \beta}$$

**(4.6) GARCH(p,q)**

$$\sigma_t^2 = \omega + \sum_{i=1}^{p}\alpha_i\,r_{t-i}^2 + \sum_{j=1}^{q}\beta_j\,\sigma_{t-j}^2$$

**(4.7)–(4.9) Iterating GARCH to build a volatility term structure**

$$\sigma_{t+\tau}^2 = \omega + \alpha\,r_{t+\tau-1}^2 + \beta\,\sigma_{t+\tau-1}^2$$

Rearranged around V and using $E[r_t^2] = \sigma_t^2$:

$$\sigma_{t+\tau}^2 - V = \alpha\,(r_{t+\tau-1}^2 - V) + \beta\,(\sigma_{t+\tau-1}^2 - V)$$

Iterating gives the **term-structure forecast**:

$$E[\sigma_{t+\tau}^2] = V + (\alpha + \beta)^{\tau}\,(\sigma_t^2 - V)$$

Because (α + β) < 1, the forecast decays *exponentially* toward V — hence GARCH cannot generate humped term structures. (Book example: MSFT GARCH(1,1) with ω = 0.00000505, α = 0.053, β = 0.884, so α + β = 0.937 — high persistence.)

**(4.10) Binomial probability (used in the MLE coin example)**

$$\Pr(h) = \frac{n!}{(n-h)!\,h!}\,p^{h}(1-p)^{n-h}$$

For N = 10 tosses, h = 6 heads: Pr(p = 1/3) ≈ 0.057; Pr(p = 1/2) ≈ 0.205; Pr(p = 2/3) ≈ 0.228 → the two-thirds coin is the maximum-likelihood choice.

**(4.14) GARCH Gaussian likelihood**

$$L = \prod_{i=1}^{t} \frac{1}{\sqrt{2\pi\sigma_i^2}}\,\exp\!\left(\frac{-r_i^2}{2\sigma_i^2}\right)$$

**(4.15) Log-likelihood (the version normally maximized), up to an additive constant**

$$\ln L \;\propto\; -\sum_{i=1}^{t}\left(\ln \sigma_i^2 + \frac{r_i^2}{\sigma_i^2}\right)$$

**(4.16) Hodges–Tompkins (2002) overlapping-data variance adjustment**

$$m = \frac{1}{\,1 - \dfrac{h}{n} + \dfrac{h^2 - 1}{3n^2}\,}$$

where h = length of each subseries (e.g., 20 days), and n = T − h + 1 = number of distinct subseries from T observations. (Book: 60-day subperiods from 1,006 points → variance factor ≈ 1.06, ≈ 1.03 on volatility.)

**(4.17) Utility function assumed in Bakshi–Madan (written in the book as)**

$$U(W) \propto \exp(-\gamma W)$$

**(4.18) Variance (volatility) premium vs. higher moments of the physical distribution**

$$\frac{\sigma_{rn}^2 - \sigma^2}{\sigma^2} \;\approx\; -\gamma\,\sigma \times \text{skew} \;+\; \frac{\gamma^2 \sigma^2}{2}\,(\text{kurtosis} - 3)$$

where σ²_rn is the risk-neutral variance and σ² the physical variance. The spread is positive (implied above realized) when risk aversion γ is high, skew is negative, and kurtosis exceeds 3 (fat tails).

## 9. Practical Example (NIFTY / BANKNIFTY)

> **Editorial addition — not from the book.** Illustrative numbers only.

This worked example applies Chapter 4's *method* — forecast realized vol, place it in a cone, de-bias for the premium — to Indian index options. Conventions used: NIFTY lot = 75, BANKNIFTY lot = 35, volatility quoted annualized in percent, index moves in points, weekly and monthly expiries.

### 9a. Building a one-month NIFTY volatility cone

Suppose you compute close-to-close realized volatility over rolling 20-, 40-, 60-, 120- and 240-trading-day windows for NIFTY across the last two years, apply the Hodges–Tompkins adjustment (4.16) for the overlap, and tabulate the percentiles (illustrative):

| Horizon | Min | 25th %ile | Median | 75th %ile | Max |
|---|---|---|---|---|---|
| 20-day | 9% | 11% | 13% | 16% | 28% |
| 40-day | 10% | 12% | 13% | 15% | 22% |
| 60-day | 10% | 12% | 13% | 14% | 19% |
| 120-day | 11% | 12% | 13% | 14% | 17% |
| 240-day | 12% | 12.5% | 13% | 13.5% | 15% |

Note the *cone shape*: the 20-day column fans from 9% to 28%, while the 240-day column barely moves — short horizons fluctuate far more widely, exactly as the book describes.

### 9b. Should you sell one-month NIFTY implied vol?

Say monthly ATM NIFTY implied volatility is **17%** and your GARCH/EWMA point forecast of realized vol is **13%**. The naïve read: "sell, there's 4 vol points of edge."

Now apply the chapter's discipline:

1. **Cone context.** 17% sits around the **90th percentile** of the one-month cone (near the top of the 20-day range). That is a genuinely rich reading — a sensible basis for a short-vol plan, unlike selling merely because a point forecast is lower.
2. **De-bias for the variance premium.** Indian index implied vol, like the S&P, typically trades *above* realized. Suppose the historical average NIFTY monthly implied-minus-realized spread is about **3 vol points** (analogous to the book's S&P ≈ 3.09). Subtract it: your *de-biased* implied is 17% − 3% = 14%, versus a 13% forecast — only ~1 point of true edge remains.
3. **Broad-market check.** If BANKNIFTY implied is 22% against realized ~17% (a 5-point raw spread) while its usual premium is ~4 points, the de-biased edge there (~1 point) is similar. Neither is dramatically richer once premiums are removed — a signal to be selective, not to force a trade.

### 9c. Sizing a short-straddle if you do trade

If you decide the NIFTY reading is the cleaner edge and sell one monthly ATM straddle:

- NIFTY at 23,500; one lot = 75. A one-month ATM straddle collecting, say, **420 points** of combined premium ≈ 420 × 75 = **₹31,500** received per lot.
- Your 13% forecast implies a one-standard-deviation monthly move of roughly 23,500 × 0.13 × √(1/12) ≈ **882 points**. The straddle's rough breakevens at ±420 points mean you profit only if realized movement stays *inside* that band — i.e., only if realized vol comes in well below implied, consistent with your edge.
- Because the *distribution* (not the point forecast) is what bites, size so that a move to the cone's **max** (28% → a ~1,900-point one-sigma month) is survivable. This is the practical meaning of "put the forecast in the context of a volatility range."

**Takeaway:** the raw 4-point "edge" shrank to ~1 point after de-biasing, and the cone warns that one-month NIFTY vol has historically spiked to 28%. The method converted a tempting point-forecast trade into a soberly sized, clearly-measured decision — exactly the chapter's message.

## 10. Common Beginner Mistakes

- **Trading on a point forecast.** Selling implied at 17% because a model says realized will be 13%, without checking where 17% falls in the historical cone or how wide realized vol can swing.
- **Confusing measurement with forecasting.** A jump *correctly* raised the trailing 30-day *estimate*; that does not mean future vol is high. Beginners forecast with a contaminated backward-looking number.
- **Letting EWMA "handle" outliers.** Assuming exponential decay is a substitute for deciding whether an event (earnings) was a genuine one-off to exclude.
- **Curve-fitting GARCH.** Reporting a GARCH forecast from a flat likelihood surface on too little data, mistaking an unstable fit for a robust prediction.
- **Expecting GARCH to fit humped term structures** it structurally cannot produce.
- **Ignoring the variance premium.** Treating any implied-above-forecast gap as edge, when most of it is a standing insurance premium that must be subtracted first.
- **"You don't need to predict."** Believing this comforting myth — all trading, even a simple long, is an implicit prediction.
- **Forgetting the broad-market context.** Getting excited about a single-name/single-index spread without benchmarking it against the index's own implied/realized spread.
- **Using intraday data for GARCH** and being defeated by persistent intraday seasonality.

## 11. Professional Risk-Management Tips

- **Forecast a distribution, not a number.** Always translate a forecast into a cone percentile and know the historical realized range for the horizon you are trading.
- **De-bias every forecast.** Subtract the "usual" implied/forecast spread (for the S&P, loosely the VIX minus rolling 30-day realized; the book's average ≈ 3.09) before judging richness. Know this number for each product you trade.
- **Benchmark edge against the index.** Use the index implied/realized spread as the minimum edge you demand elsewhere; don't take single-name risk for index-level compensation.
- **Handle events by judgment, not decay.** Decide explicitly whether a jump is a one-off (exclude) or repeatable (weight); include known future earnings/expiry dates in forward forecasts.
- **Correct for overlapping data.** Apply the Hodges–Tompkins factor when building cones from rolling windows so you don't understate variability.
- **Respect GARCH's data needs.** Prefer daily data, ≥ ~1,000 points, use variance targeting to stabilize fitting, and treat re-estimated parameters skeptically (little persistence = weak description of reality).
- **Be selective — you need not always have a position.** Position traders should wait for a clear, measurable, understandable edge near cone extremes; "lions don't waste energy fighting rhinos."
- **Never treat the premium as automatic profit.** Selling insurance on borrowed funds (no float to reinvest) means the premium alone is not a reason to sell; wait for the option to be rich *after* de-biasing.
- **Combine information sources.** Cross-check time-series forecasts with fundamental signals (especially for longer horizons and relative ranking), remembering even sophisticated models correlate heavily with simple close-to-close.

## 12. Related Strategies / Chapters

- **Chapter 2 — Volatility Measurement:** supplies the estimators (close-to-close, etc.) and the sampling-error results (Table 2.3) this chapter builds forecasts and cones from.
- **Chapter 3 — Stylized Facts about Returns and Volatility:** source of the two features respected here (up-move asymmetry; local mean reversion).
- **Chapter 5 — Implied Volatility Dynamics:** explains that option prices react slowly to news (an efficiency-condition violation cited here) and that skew/kurtosis estimates are noisy (limiting the variance-premium model).
- **Chapter 11 — Generating Returns Through Volatility:** where the variance premium is revisited and the specific cases in which selling implied volatility *is* profitable are examined.
- **Chapter 12 — The VIX:** the VIX is used throughout this chapter as the S&P implied-vol proxy for measuring the variance premium (Tables 4.3, Figures 4.4–4.5).
- **Chapter 1 — Option Pricing (BSM):** the contrast that BSM is a conceptual framework while a volatility forecast must actually correspond to the future.

## 13. Keywords & Tags (for AI Search)

volatility forecasting, realized volatility, implied volatility, forecast vs implied, moving window, EWMA, exponentially weighted moving average, lambda decay, GARCH, GARCH(1,1), GARCH(p,q), ARCH, EGARCH, GJR-GARCH, IGARCH, TGARCH, AGARCH, CGARCH, long-term variance, volatility term structure, mean reversion, volatility clustering, maximum likelihood estimation, MLE, log-likelihood, variance targeting, flat likelihood, volatility cone, Burghart and Lane, percentile, overlapping data bias, Hodges-Tompkins adjustment, sampling error, point forecast, volatility distribution, fundamental forecasting, Sridharan, variance premium, volatility risk premium, Bakshi and Madan, skewness, kurtosis, risk aversion, VIX, efficient market hypothesis, Fama, insurance premium, de-biasing forecasts, position trader, market maker, selective trading, NIFTY, BANKNIFTY

## 14. Quick Revision

- Volatility is forecastable because option markets violate all three of Fama's efficiency conditions (costs, information flow, agreement on news) — enough inefficiency to trade.
- Ladder of point-forecast methods: **moving window → EWMA (smooths jumps, no mean reversion) → GARCH (adds long-run mean and a term structure, fitted by MLE)**.
- GARCH term structures only decay exponentially to the mean and **cannot** be humped; its likelihood is flat and its parameters don't persist — good for risk, not the trader's breakthrough.
- A **point forecast is not enough**: place it in the historical **distribution** with a **volatility cone** (percentiles across horizons; short horizons fan out widest; correct overlap with Hodges–Tompkins).
- Judge implied vol by its cone **percentile** and against the **broad market**, not against a lone model estimate.
- **Fundamental** signals (Sridharan) help for longer-dated, *relative* forecasts using information the market's time-series models ignore.
- The **variance premium**: implied vol is persistently above realized (insurance/risk premium); **de-bias** by subtracting the usual spread (S&P ≈ 3.09) before calling an option expensive — and the premium is *not* a standing sell signal.
- Be selective: forecast explicitly, quantify your edge and your confidence, and wait for a clear, measurable one.

## 15. Fidelity Note

Sections 1–8 and 10–14 faithfully reflect Chapter 4's actual content: the EMH motivation, the moving-window/EWMA/GARCH progression, MLE and the GARCH family, the critique of point forecasts, volatility cones with the Hodges–Tompkins correction, fundamental forecasting (Sridharan 2012), and the variance premium (Bakshi and Madan 2006), with all formulas reconstructed cleanly from the OCR (e.g., "(cid:2)" artifacts resolved) and the book's own MSFT/SPY/EEM figures preserved. Section 9 (NIFTY/BANKNIFTY) is an editorial addition using illustrative numbers and Indian-market conventions to demonstrate the method; its figures are not from the book. Where the brief's template says "the strategy," this is honestly a forecasting/statistics chapter, so those sections describe the core *method* rather than a single named tradable strategy.
