# Formulas and Relationships

This document collects the formulas and core relationships explicitly discussed in the enriched chapters.

## 1. Option Price Sensitivity

The chapter on options emphasizes that option value changes through several channels at once:

$$
\Delta C \approx \Delta \cdot \Delta S + \Theta \cdot \Delta t + \frac{1}{2}\Gamma \cdot (\Delta S)^2
$$

Explanation: this is a simplified sensitivity relationship showing that option value changes with movement in the underlying, time decay, and curvature in the option’s value.

## 2. Volatility and Hedged Positions

For a delta-hedged position, the chapter highlights that the expected result is closely tied to the difference between implied and realized volatility:

$$
\text{Expected hedged option P/L} \propto \sigma_{\text{implied}} - \sigma_{\text{realized}}
$$

Explanation: a hedged position can profit or lose based on whether the market’s priced volatility was too high or too low relative to the volatility that actually occurs.

## 3. Variance Premium

The variance premium is the central relationship in the chapter on volatility overpricing:

$$
\text{Variance Premium} = \sigma_{\text{implied}} - \sigma_{\text{realized}}
$$

Explanation: a positive premium means the market is pricing more volatility than is ultimately realized, which helps explain the structural edge of some short-volatility trades.

## 4. Forecast Edge

The forecasting chapter expresses the core idea that a forecast is valuable only if it differs meaningfully from the market’s expectation:

$$
\text{Edge} \approx \text{forecasted volatility} - \text{market-implied volatility}
$$

Explanation: the trader needs a view that is better than the consensus, not merely a view that sounds plausible.

## 5. True Edge After Costs and Risk

The efficient-market chapter frames the concept of edge in practical terms:

$$
\text{True edge} \approx \text{expected return} - \text{risk compensation} - \text{costs}
$$

Explanation: a real edge must survive after transaction costs, risk compensation, and market adaptation.

## 6. Expected Value

The chapter on positive expected value summarizes the central decision test:

$$
\text{Expected Value} = \sum p_i \times \text{payoff}_i - \text{costs}
$$

Explanation: a trade is attractive when the average outcome after costs is favorable.

## 7. Short-Volatility P/L Relationship

The volatility-position chapter expresses the practical relationship in a simple way:

$$
\text{Short-volatility P/L} \propto \text{implied volatility} - \text{realized volatility}
$$

Explanation: selling volatility can be profitable when the market’s implied volatility is higher than the volatility that actually unfolds.

## 8. Directional Trading Relationship

The directional chapter summarizes the main trade-off in a descriptive form:

$$
\text{Directional trade success} \approx \text{move size} + \text{timing} - \text{premium} - \text{time decay}
$$

Explanation: a directional option trade succeeds only if the market move is large enough, fast enough, and cheap enough relative to the premium paid and the time lost.

## 9. Growth-Optimal Sizing

The trade-sizing chapter introduces Kelly-style sizing in terms of growth:

$$
\text{Growth rate} \approx \mathbb{E}[\log(1 + fX)]
$$

Explanation: $f$ is the fraction of capital bet and $X$ is the trade payoff. The chapter emphasizes that this framework is useful but often should be used conservatively.

## 10. Total Portfolio Risk

The meta-risks chapter broadens risk beyond market action:

$$
\text{Total Risk} = \text{Market Risk} + \text{Operational Risk} + \text{Counterparty Risk} + \text{Currency Risk} + \text{Fraud Risk}
$$

Explanation: successful trading depends on more than price movement; governance, custody, and external risks matter too.

## 11. Payoff and Break-Even Notes

The source chapters discuss payoff profiles qualitatively, but they do not provide explicit break-even formulas. The main qualitative points are:

- Long calls and long puts have limited downside and larger upside potential.
- Spreads define risk more tightly but also cap reward.
- Short-volatility structures can collect premium but carry skewed downside risk.

Not covered in the source chapters: explicit numerical break-even equations for specific option structures.
