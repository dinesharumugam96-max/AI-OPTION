# Glossary

This glossary consolidates the key terms used across the enriched chapters.

## Core Option Concepts

- **Implied volatility** — The market’s estimate of future volatility, inferred from option prices. Related: [realized volatility](#realized-volatility), [variance premium](#variance-premium), [vega](#vega).
- **Realized volatility** — The volatility that actually occurs over a period. Related: [implied volatility](#implied-volatility), [volatility forecasting](#volatility-forecasting), [volatility cone](#volatility-cone).
- **Delta** — The sensitivity of an option’s price to a small change in the underlying. Related: [delta hedging](#delta-hedging), [gamma](#gamma).
- **Delta hedging** — Trading the underlying to offset directional exposure and leave a position that is mainly about volatility. Related: [delta](#delta), [gamma](#gamma), [theta](#theta).
- **Gamma** — The sensitivity of delta to changes in the underlying price; it makes hedged option P&L path-dependent. Related: [delta hedging](#delta-hedging), [path dependence](#path-dependence), [vega](#vega).
- **Theta** — Time decay; the loss of option value as time passes. Related: [time decay](#time-decay), [long volatility](#long-volatility), [short volatility](#short-volatility).
- **Vega** — The sensitivity of an option’s price to changes in implied volatility. Related: [implied volatility](#implied-volatility), [variance premium](#variance-premium).
- **Rho** — Sensitivity to interest rates; usually smaller than other Greeks for short-dated options. Related: [financing cost](#financing-cost).
- **Moneyness** — The relationship between the underlying price and the option strike. Related: [gamma](#gamma), [volatility smile](#volatility-smile), [skew](#skew).

## Volatility Structure

- **Volatility surface** — The set of implied volatilities across multiple strikes and expiries. Related: [volatility smile](#volatility-smile), [skew](#skew), [term structure](#term-structure).
- **Volatility smile** — A pattern in which implied volatilities rise for options away from the at-the-money level. Related: [volatility surface](#volatility-surface), [skew](#skew).
- **Skew** — The asymmetry in implied volatility across strikes, especially important in equity index options. Related: [volatility smile](#volatility-smile), [leverage effect](#leverage-effect).
- **Term structure** — The difference in implied volatility across maturities. Related: [volatility surface](#volatility-surface), [volatility forecasting](#volatility-forecasting).
- **Strike structure** — The variation of implied volatility by strike within a given maturity. Related: [term structure](#term-structure), [surface dynamics](#surface-dynamics).
- **Surface dynamics** — The way the implied-volatility surface changes over time. Related: [principal component analysis](#principal-component-analysis), [relative-value trading](#relative-value-trading).
- **Principal component analysis (PCA)** — A method for reducing the movement of many surface points to a few dominant patterns. Related: [surface dynamics](#surface-dynamics).

## Statistical Concepts

- **Volatility clustering** — Large moves tend to be followed by other large moves, and calm periods tend to be followed by calm periods. Related: [mean reversion](#mean-reversion), [autocorrelation](#autocorrelation).
- **Mean reversion** — Volatility tends to revert toward a longer-run average over time. Related: [volatility clustering](#volatility-clustering), [volatility forecasting](#volatility-forecasting).
- **Autocorrelation** — The tendency for a series to be correlated with its own lagged values. Related: [volatility clustering](#volatility-clustering), [long memory](#long-memory).
- **Long memory** — The slow decay of volatility autocorrelation over time. Related: [volatility clustering](#volatility-clustering).
- **Fat tails / excess kurtosis** — A greater-than-normal frequency of large moves. Related: [skewness](#skewness), [tail risk](#tail-risk).
- **Skewness** — A measure of asymmetry in the distribution of returns. Related: [fat tails](#fat-tails), [leverage effect](#leverage-effect).
- **Leverage effect** — The tendency for volatility to rise more sharply when prices fall than when they rise. Related: [skew](#skew), [asymmetric volatility](#asymmetric-volatility).
- **Volatility cone** — A historical range of realized volatility across horizons used to put a current estimate into context. Related: [realized volatility](#realized-volatility), [volatility forecasting](#volatility-forecasting).

## Forecasting and Premium Concepts

- **Volatility forecasting** — Estimating what realized volatility will be over the life of an option. Related: [realized volatility](#realized-volatility), [implied volatility](#implied-volatility), [volatility cone](#volatility-cone).
- **EWMA** — Exponentially weighted moving average; a simple volatility forecast that weights recent observations more heavily. Related: [GARCH](#garch), [volatility forecasting](#volatility-forecasting).
- **GARCH** — A family of models that captures clustering and mean reversion in variance. Related: [EWMA](#ewma), [volatility forecasting](#volatility-forecasting).
- **Variance premium** — The tendency for implied volatility to be higher than realized volatility on average. Related: [implied volatility](#implied-volatility), [realized volatility](#realized-volatility), [short volatility](#short-volatility).
- **Model-free implied variance** — A variance measure inferred from a broad set of option prices rather than a single model. Related: [VIX](#vix), [variance swap](#variance-swap).
- **VIX** — A market-based index that measures expected volatility in the S&P 500 over the next 30 days. Related: [model-free implied variance](#model-free-implied-variance), [VIX futures](#vix-futures).
- **VIX futures** — Futures whose value depends on the future level of the VIX. Related: [contango](#contango), [backwardation](#backwardation), [basis trade](#basis-trade).
- **Contango / backwardation** — The slope of the VIX futures curve. Related: [VIX futures](#vix-futures).
- **Basis trade** — A trade that uses the difference between related volatility instruments or their expected convergence. Related: [VIX futures](#vix-futures), [term structure](#term-structure).

## Risk and Trading Process

- **Path dependence** — The outcome depends not only on the total move but also on when and in what sequence the moves occur. Related: [gamma](#gamma), [delta hedging](#delta-hedging), [hedged option P&L](#hedged-option-pl).
- **Hedged option P&L** — The profit or loss of a hedged option position after accounting for the hedge. Related: [path dependence](#path-dependence), [discrete hedging](#discrete-hedging).
- **Discrete hedging** — Rebalancing the hedge at finite intervals rather than continuously. Related: [delta hedging](#delta-hedging), [transaction cost](#transaction-cost).
- **Transaction cost** — Spreads, commissions, and slippage that reduce hedge quality and P&L. Related: [discrete hedging](#discrete-hedging), [bid/ask bounce](#bidask-bounce).
- **Bid/ask bounce** — A spread effect that can create losses even when the underlying price does not move much. Related: [transaction cost](#transaction-cost).
- **Tail risk** — The risk of extreme moves that are much larger than a normal model would imply. Related: [fat tails](#fat-tails), [short volatility](#short-volatility).
- **Position sizing** — The decision of how much capital to allocate to a trade. Related: [Kelly criterion](#kelly-criterion), [risk of ruin](#risk-of-ruin).
- **Kelly criterion** — A framework for sizing trade size according to estimated edge. Related: [position sizing](#position-sizing), [bankroll](#bankroll).
- **Bankroll** — The capital available for trading. Related: [position sizing](#position-sizing), [drawdown](#drawdown).
- **Drawdown** — A decline from a prior equity peak. Related: [risk of ruin](#risk-of-ruin), [trade evaluation](#trade-evaluation).
- **Risk of ruin** — The possibility that a sequence of losses wipes out the account. Related: [drawdown](#drawdown), [position sizing](#position-sizing).
- **Trade evaluation** — The practice of reviewing trades using records and metrics rather than memory. Related: [drawdown](#drawdown), [process over outcome](#process-over-outcome).
- **Process over outcome** — Judging a trader by the quality of the process rather than by a single result. Related: [trade evaluation](#trade-evaluation).
- **Volatility drag** — The erosion of returns in leveraged products caused by the path of returns and compounding. Related: [leveraged ETF](#leveraged-etf).
- **Leveraged ETF** — A fund that aims to deliver a multiple of the daily return of an underlying, but is path-dependent and subject to volatility drag. Related: [volatility drag](#volatility-drag).

## Strategy Terms

- **Long volatility** — A position that benefits when realized volatility exceeds implied volatility and the position is hedged to isolate volatility. Related: [short volatility](#short-volatility), [delta hedging](#delta-hedging).
- **Short volatility** — A position that benefits when implied volatility is rich relative to expected realized volatility, but carries larger tail risk. Related: [long volatility](#long-volatility), [variance premium](#variance-premium).
- **Relative-value trading** — Trading one option or part of the surface against another when one area is rich or cheap relative to another. Related: [volatility surface](#volatility-surface), [skew](#skew).
