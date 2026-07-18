# Glossary

This glossary consolidates the most important terms from the enriched chapters and links related concepts where appropriate.

## Core Option Terms

- Call option: A contract that gives the buyer the right, but not the obligation, to buy the underlying at the strike price. See also [put option](#put-option) and [strike price](#strike-price).
- Put option: A contract that gives the buyer the right, but not the obligation, to sell the underlying at the strike price. See also [call option](#call-option).
- Option premium: The upfront price paid for the option contract. It is the buyer’s cost and the seller’s immediate receipt.
- Strike price: The agreed price at which the option can be exercised.
- Expiry: The last date on which the contract remains valid.
- Exercise style: The rule for when an option may be exercised. [American option](#american-option) can be exercised before expiry, while [European option](#european-option) can be exercised only at expiry.
- American option: An option that may be exercised at any time before expiry. See also [European option](#european-option).
- European option: An option that may be exercised only at expiry.
- Settlement: The process by which the contract is resolved. The enriched chapters emphasize that contract details matter.
- Payoff: The value of the position at expiry. For a long call, the payoff is $\max(S-K,0)$; for a long put, it is $\max(K-S,0)$.

## Pricing and Market Terms

- Spot: The current price of the underlying instrument.
- Forward contract: An agreement to buy or sell the underlying at a later date at a pre-agreed price. Its fair value is linked to spot, time, and financing conditions.
- No arbitrage: The principle that price relationships must be consistent; otherwise, traders could create a risk-free profit. See also [law of one price](#law-of-one-price).
- Law of one price: If two securities have the same payoff, they should trade at the same price in a frictionless market.
- Carry: The financing and holding cost associated with carrying the underlying. It affects the fair value relationship between spot and forward.
- Dividend adjustment: The adjustment made to fair-value relationships when dividends are expected.
- Risk-free rate: The rate used in the basic pricing relationship between spot and forward.
- Model: A simplified framework for organizing option prices; it is useful even though it is not a perfect description of reality. See [Black-Scholes-Merton model](#black-scholes-merton-model) and [binomial tree](#binomial-tree).
- Black-Scholes-Merton model: A continuous-time pricing framework for option valuation.
- Binomial tree: A discrete-time pricing framework for thinking about option behavior.

## Greeks and Sensitivity Terms

- Delta: Sensitivity of an option’s value to a change in the underlying price.
- Gamma: Sensitivity of delta to a change in the underlying price.
- Theta: Sensitivity of an option’s value to the passage of time; it captures time decay.
- Vega: Sensitivity of an option’s value to a change in volatility.
- Time decay: The erosion of an option’s value as time passes and expiry approaches.

## Volatility Terms

- Volatility: A statistical measure of dispersion in returns. It is central to option valuation but not directly observable.
- Realized volatility: The actual volatility that later occurs in the market.
- Implied volatility: The volatility input that makes an option model price match the market price. See also [realized volatility](#realized-volatility) and [volatility surface](#volatility-surface).
- Volatility surface: The pattern of implied volatilities across strikes and expiries.
- Skew: The difference in implied volatility across strikes. See also [smile](#smile).
- Smile: A pattern in which implied volatility differs across strikes and maturities. See also [skew](#skew).
- Log return: A return computed as $r_i = \ln(S_i / S_{i-1})$, which is preferred for volatility estimation because it compounds cleanly.

## Trading and Risk Terms

- Edge: A clear reason for a trade that can support positive expected value.
- Expected value: The weighted average outcome of a trade, expressed as $EV = Pr(win) \times payoff(win) + Pr(loss) \times payoff(loss)$.
- Hedging: Reducing unwanted exposure so that a position is less sensitive to an undesired risk source. See also [delta hedging](#delta-hedging).
- Delta hedging: A hedging approach that aims to reduce directional exposure by offsetting delta.
- Market making: A trading style focused on providing liquidity and capturing the bid-ask spread.
- Liquidity: The ability to trade without large adverse price impact.
- Order book: The collection of available buy and sell interest in the market.
- Bid-ask spread: The difference between the prices at which a market participant can buy and sell.
- Pinning: The tendency for the underlying to close near a strike as expiry approaches, especially when hedging flows are active.
- Position repair: Adjusting an existing position when the market has moved and the original risk profile has changed.
- Risk management: The discipline of protecting capital, controlling risk, and adjusting trades when assumptions break.
