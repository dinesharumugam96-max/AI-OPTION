# Formulas and Calculations

## Trend, patterns, and targets

| Calculation | Formula / rule | Source |
| --- | --- | --- |
| Retracement | `Retracement % = Distance Retraced ÷ Prior Move × 100`; common zones: 33–38%, 50%, 62–66%. | [Ch. 4](../enriched/04-basic-concepts-of-trend.md) |
| Trendline confirmation | Major break: close about 3% beyond level; short-term filter: 1%; alternate: two successive closes beyond. | [Ch. 4](../enriched/04-basic-concepts-of-trend.md) |
| Reversal-pattern target | `Target = Breakout/Breakdown ± Pattern Height`; height is the vertical distance from pattern extreme to neckline/support. | [Ch. 5](../enriched/05-major-reversal-patterns.md) |
| Triangle / rectangle target | `Target = Breakout Price ± Height of pattern base/range`. | [Ch. 6](../enriched/06-continuation-patterns.md) |
| Flag / pennant target | `Target = Pattern Breakout ± Flagpole`; flagpole is the sharp prior move. | [Ch. 6](../enriched/06-continuation-patterns.md) |
| Measured move | In an uptrend, `D = C + (B − A)`; analogous projection applies downward. | [Ch. 6](../enriched/06-continuation-patterns.md) |
| P&F reversal | `Reversal Amount = Reversal Boxes × Box Size`. | [Ch. 11](../enriched/11-point-and-figure-charting.md) |
| P&F horizontal count | `Target = Base Low + (Columns × Reversal Boxes × Box Value)`; subtract from top for downside. | [Ch. 11](../enriched/11-point-and-figure-charting.md) |

## Moving averages and bands

| Calculation | Formula | Source |
| --- | --- | --- |
| SMA | `SMA(n) = (P1 + P2 + … + Pn) ÷ n` | [Ch. 9](../enriched/09-moving-averages.md) |
| WMA | `WMA(n) = [n×Pn + (n−1)×Pn−1 + … + 1×P1] ÷ [n + (n−1) + … + 1]` | [Ch. 9](../enriched/09-moving-averages.md) |
| EMA | `EMA(today) = Close(today)×K + EMA(yesterday)×(1−K)`; `K = 2 ÷ (n+1)`. | [Ch. 9](../enriched/09-moving-averages.md) |
| Envelope | `Upper = MA×(1+p)`; `Lower = MA×(1−p)`. | [Ch. 9](../enriched/09-moving-averages.md) |
| Bollinger Bands | `Upper = SMA(n)+k×SD`; `Lower = SMA(n)−k×SD`; source example uses `n=20`, `k=2`. | [Ch. 9](../enriched/09-moving-averages.md) |

## Oscillators, volume, and breadth

| Calculation | Formula | Source |
| --- | --- | --- |
| Momentum | `M = V − Vx` | [Ch. 10](../enriched/10-oscillators-and-contrary-opinion.md) |
| ROC | `ROC = 100×(V ÷ Vx)` | [Ch. 10](../enriched/10-oscillators-and-contrary-opinion.md) |
| RSI | `RSI = 100 − [100 ÷ (1+RS)]`; `RS = Average Up Closes ÷ Average Down Closes`. | [Ch. 10](../enriched/10-oscillators-and-contrary-opinion.md) |
| Stochastic %K | `%K = 100×[(C−L14) ÷ (H14−L14)]`; `%D` is 3-period MA of %K. | [Ch. 10](../enriched/10-oscillators-and-contrary-opinion.md) |
| Williams %R | `%R = 100×[(H−C) ÷ (H−L)]` | [Ch. 10](../enriched/10-oscillators-and-contrary-opinion.md) |
| MACD | `MACD = EMA(12) − EMA(26)`; signal = `EMA(9)` of MACD; histogram = MACD − signal. | [Ch. 10](../enriched/10-oscillators-and-contrary-opinion.md) |
| OBV | Up close: `OBVprev + Volume`; down close: `OBVprev − Volume`; unchanged close: `OBVprev`. | [Ch. 7](../enriched/07-volume-and-open-interest.md) |
| Relative strength | `Market A Price ÷ Market B Price` | [Ch. 17](../enriched/17-intermarket-analysis.md) |
| A/D line | `AD(today) = AD(yesterday) + (Advances − Declines)` | [Ch. 18](../enriched/18-stock-market-indicators.md) |
| TRIN | `(Advances ÷ Declines) ÷ (Advancing Volume ÷ Declining Volume)` | [Ch. 18](../enriched/18-stock-market-indicators.md) |

## Systems and money management

- `SAR(tomorrow) = SAR(today) + AF×(EP−SAR(today))`; AF begins at 0.02, increases by 0.02 on new extremes, and caps at 0.20. [Ch. 15](../enriched/15-computers-and-trading-systems.md)
- `+DI = 100×(smoothed +DM ÷ smoothed TR)`; `−DI = 100×(smoothed −DM ÷ smoothed TR)`; `DX = 100×|+DI−−DI| ÷ (+DI+−DI)`; ADX is smoothed DX. [Ch. 15](../enriched/15-computers-and-trading-systems.md)
- `Reward-to-Risk = (Profit Objective−Entry) ÷ (Entry−Protective Stop)`; source guideline: at least 3:1. [Ch. 16](../enriched/16-money-management-and-trading-tactics.md)
- `Max Contracts = (5%×Equity) ÷ [(Entry−Stop)×Contract Multiplier]`. [Ch. 16](../enriched/16-money-management-and-trading-tactics.md)
