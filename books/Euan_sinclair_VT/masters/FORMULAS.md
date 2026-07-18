# Formulas and Core Calculations

This document gathers the formulas explicitly used or discussed in the enriched chapters. Where the source chapters do not provide a formula, the note says so.

## 1. Option P&L and Hedging

### Delta-hedged portfolio value

$$C - \Delta \cdot S_t$$

This is the value of a long call position combined with a short hedge in the underlying. It is the starting point for the delta-hedging framework in Chapter 1.

### Hedged portfolio change over a small step

$$C(S_{t+1}) - C(S_t) - \Delta(S_{t+1} - S_t) - r(C - \Delta \cdot S_t)$$

This expression captures the option P&L, the stock hedge P&L, and the financing cost of the position.

### Approximate delta-hedged P&L decomposition

$$\frac{1}{2}(S_{t+1} - S_t)^2 \Gamma + \theta - r(C - \Delta \cdot S_t)$$

This summarizes the key components of the hedged position: gamma gain, theta decay, and financing cost.

### Volatility-gap view of the edge

$$\frac{1}{2}S^2\Gamma(\sigma^2 - \sigma^2_{implied})$$

A long volatility position profits when realized volatility exceeds the implied volatility embedded in the option price.

### Vega-based P&L lens

$$\text{vega} \cdot (\sigma - \sigma_{implied})$$

This is the more trader-friendly way to think about the edge because it is linear in volatility and easier to use in practice.

### Gamma–vega link

$$\text{vega} = \sigma T S^2 \Gamma$$

This ties the instantaneous gamma view to the total vega view of the same trade.

## 2. Volatility Measurement

### Sample variance

$$s^2 = \frac{1}{N}\sum_{i=1}^{N}(x_i - \bar{x})^2$$

This is the basic variance estimate from sample returns.

### Unbiased variance estimate

$$\sigma^2 = \frac{N}{N-1}s^2$$

This adjusts the sample variance to reduce bias in the standard estimate.

### Annualized volatility

$$\sigma_{annual} = \sigma_{period} \times \sqrt{\text{periods per year}}$$

Used to convert a measured volatility over one period into an annualized figure.

### Log return

$$x_t = \ln(S_t / S_{t-1})$$

Log returns are the standard input for volatility estimation because they are additive and more stable than simple returns.

## 3. Forecasting Models

### EWMA variance forecast

$$\sigma_t^2 = \lambda \sigma_{t-1}^2 + (1-\lambda)r_{t-1}^2$$

A simple recursive forecast that gives more weight to more recent observations.

### GARCH(1,1) forecast

$$\sigma_t^2 = \gamma V + \alpha r_{t-1}^2 + \beta \sigma_{t-1}^2$$

This captures clustering and mean reversion in volatility by combining recent shocks with a long-run variance target.

### GARCH weight constraint

$$\gamma + \alpha + \beta = 1$$

This ensures the variance process is properly scaled.

### Long-term variance

$$V = \frac{\omega}{1 - \alpha - \beta}$$

This is the unconditional variance implied by the GARCH parameters.

### GARCH term-structure forecast

$$E[\sigma_{t+\tau}^2] = V + (\alpha + \beta)^{\tau}(\sigma_t^2 - V)$$

This shows that GARCH forecasts decay exponentially toward a long-run mean.

## 4. Implied-Volatility Surface

### Covariance matrix of surface changes

$$C = \frac{1}{n-1}X^\top X$$

This is the covariance matrix used in PCA to summarize changes in the implied-volatility surface.

### PCA eigen decomposition

$$Cv = \lambda v$$

The eigenvectors describe dominant movement patterns in the surface; the eigenvalues show how much variance each explains.

## 5. Money Management

### Kelly fraction

$$f^* = \frac{bp - q}{b}$$

This is a framework for sizing a trade based on estimated edge and odds.

### Bankroll update

$$W_{t+1} = W_t(1 + f \times \text{return})$$

This shows how position size affects compounding and drawdown.

## 6. Trade Evaluation

### Net P&L

$$\text{Net P/L} = \text{Gross P/L} - \text{Fees} - \text{Borrow Costs} - \text{Other Expenses}$$

This is the practical measure of trade performance after costs.

### Maximum drawdown

$$\text{Max Drawdown} = \max_t\left(\frac{\text{Peak Equity}_t - \text{Equity}_t}{\text{Peak Equity}_t}\right)$$

This measures the worst decline from a prior equity high.

## 7. Leveraged ETF and Path Dependence

### Simple compounding example

$$ (1+x)(1-x) = 1 - x^2 $$

This shows why equal up-and-down moves can leave a leveraged position lower than the starting value.

### Leveraged return with volatility drag

$$L \approx L_0\left(\frac{S}{S_0}\right)^\lambda \exp\left(-\frac{1}{2}\lambda(\lambda-1)\sigma^2 t\right)$$

This captures the basic idea that leverage magnifies both returns and the effect of realized variance.

## 8. Payoffs, Break-Evens, and Specific Strategy Formulas

The enriched chapters do not provide explicit payoff or break-even formulas for common structures such as straddles, strangles, or spreads. The chapters focus on the volatility edge, hedging mechanics, and the distribution of outcomes rather than on mechanical payoff equations.

If a strategy-specific break-even or payoff formula is needed, the source chapters do not provide it; the correct note is: Not covered in the source chapters.
