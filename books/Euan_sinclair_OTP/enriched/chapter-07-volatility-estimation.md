# Chapter 7 — Volatility Estimation

## 1. Chapter Summary
This chapter explains that volatility is central to option valuation but is not directly observable. Because the future is uncertain, traders must estimate volatility using historical data, statistical methods, and judgment. The chapter focuses on why logarithmic returns are useful and how volatility can be measured from a time series of prices.

## 2. Key Concepts
- Volatility is a statistical measure of dispersion in returns.
- Realized volatility is based on observed price moves.
- Volatility is not directly visible like price.
- Log returns are preferred because they compound cleanly.
- Historical estimates can be useful, but they are only estimates.

## 3. Strategy in Simple Language
A trader cannot price or trade options well without some estimate of how much the underlying is likely to move. Volatility estimation turns market movement into a measurable concept that can be used in pricing and risk management.

## 4. When to Use This Knowledge
- When forecasting future volatility.
- When comparing implied volatility to historical volatility.
- When building risk estimates for options positions.

## 5. When Not to Use It
- It is not a guaranteed forecasting method.
- It should not be used as a complete substitute for market context.

## 6. Advantages and Disadvantages
### Advantages
- Provides an objective way to quantify uncertainty.
- Helps compare periods of calm and stress.
- Supports better pricing and hedging decisions.

### Disadvantages
- Historical estimates can be backward-looking.
- Different estimators can give different answers.
- Realized volatility is noisy and difficult to predict perfectly.

## 7. Risks
- Overfitting to a short historical window.
- Ignoring regime changes.
- Assuming volatility will remain constant.

## 8. Important Formulas
The chapter introduces the variance and standard deviation concept:
- Variance = average of squared deviations from the mean.
- Volatility = square root of variance.
For log returns:
- r_i = ln(S_i / S_{i-1})

## 9. Practical NIFTY or BANKNIFTY Example
Illustrative example only; not from the book.

If BANKNIFTY has been moving sharply over the last 20 trading sessions, a historical volatility estimate will likely be high. A trader may then use that estimate to judge whether current option prices reflect excessive or insufficient expected movement.

## 10. Common Beginner Mistakes
- Using raw price changes instead of returns.
- Assuming the past always predicts the future.
- Ignoring sample length and data quality.

## 11. Professional Risk Management Tips
- Use multiple time windows and compare them.
- Combine statistical estimates with market context.
- Review assumptions regularly, especially during regime shifts.

## 12. Related Strategies from Other Chapters
- Chapter 8: Implied volatility.
- Chapter 11: Volatility trading.
- Chapter 13: Risk management.

## 13. Keywords and Tags
volatility estimation, realized volatility, log returns, variance, standard deviation, historical volatility, statistical measures

## 14. Quick Revision
- Volatility is an estimate, not a directly observed quantity.
- Log returns are the standard building block.
- Historical estimates are useful but imperfect.
- Good trading requires both statistical and market judgment.
