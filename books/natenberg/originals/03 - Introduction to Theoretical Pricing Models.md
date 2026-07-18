Introduction to Theoretical Pricing Models 47
If we borrow or lend money we expect the interest to accrue every day, no matter that
some of the days are not business days.

It turns out that this is not really a problem. In calculating the “speed” of the market
we observe only the price changes that occur on business days. But we can make slight
changes to this observed value and annualize the number before feeding it into the
theoretical pricing mode]. The result is that we can feed into our model the actual
number of days remaining to expiration knowing that the model will interpret the
number correctly.

PRICE OF THE UNDERLYING
Unlike the exercise price and time to expiration, the correct price of the underlying is
not always obvious. At any one time there is usually a bid price and an asked price, and
it may not be clear whether we ought to use one or the other of these prices, or perhaps
some price in between.

We have noted that the correct use of an option’s theoretical value requires us to
hedge the option position with an opposing trade in the underlying contract. Therefore
the underlying price we feed into our theoretical pricing model ought to be the price at
which we believe we can make the opposing trade. If we intend to purchase calls or sell
puts, both of which are long market positions, we will have to hedge by selling the
underlying contract. In that case we ought to use the bid price since that is the price at
which we can sell the underlying. On the other hand, if we intend to sell calls or buy
puts, both of which are short market positions, we will have to hedge by purchasing the
underlying contract. Now we ought to use the asked price since that is the price at
which we can buy the underlying.

In practice, the bid and offer are constantly changing, and many traders will simply
use the last trade price as the basis for theoretical evaluation. But the last trade price
May not always reflect the present market. Even the settlement price quoted in a
newspaper may not accurately reflect the market at the close of business. The last trade
price may show 751% for a contract, but the market at the close may have been 751%
bid, 7514 offered. A trader who hoped to buy at 751/44 would have very little chance of
being filled because of the difficulty of buying at the bid price. Even a purchase at some
Middle price, say 75%, may be unlikely if the market is very unbalanced with many
more contracts being bid for at 751% than offered at 75!/. For all of these reasons, an
experienced trader will rarely enter an option market without knowing the exact bid
and offer in the underlying market.

INTEREST RATES
Since an option trade may result in either a cash credit or debit to a trader’s account,
the interest considerations resulting from this cash flow must also play a role in option
evaluation. This is a function of interest rates over the life of the option.

The interest rate component plays two roles in the theoretical evaluation of options.
First, it may affect the forward price of the underlying contract. If the underlying


48 Chapter 3
contract is subject to stock-type settlement, as we raise interest rates we raise the
forward price, increasing the value of calls and decreasing the value of puts. Secondly,
the interest rate may affect the cost of carrying the option. If the option is subject to
stock-type settlement, as we raise interest rates we decrease the value of the option. In
spite of the fact that the interest rate plays two roles, in most cases the same rate is
applicable and we need only input one interest rate into the model. If, however,
different rates are applicable, such as would be the case with foreign currency options
(the foreign currency interest rate plays one role, the domestic currency interest rate
plays a different role) the model will require the input of two interest rates. This is the
case with the Garman-Kohlhagen version of the Black-Scholes Model.

The fact that interest rates play a dual role also means that the relative importance
of interest rates will vary, depending on the type of underlying instrument and the
settlement procedure. For example, interest rates have a much greater impact on the
value of stock options than on futures options. As we raise interest rates, we increase
the forward price of stock, but leave the forward price of a futures contract unchanged.
At the same time, assuming stock-type settlement, as we raise interest rates we decrease
the value of options. The option price, however, is usually very small in relation to the
price of the underlying contract.

What interest rate should a trader use when evaluating options? Most traders
cannot borrow and lend at the same rate, so the correct interest rate will, in theory,
depend on whether the trade will create a debit or a credit. In the former case the trader
will be interested in the borrowing rate, while in the latter case he will be interested in
the lending rate. In practice, however, the most common solution is to use the risk-free
interest rate, i.e., the most secure rate. In the United States, the government is usually
considered the most secure borrower of funds, so that the yield on a government
security with a term equivalent to the life of the option is the general benchmark. Fora
60-day option, use the yield on a 60-day treasury bill; for a 180-day option, use the yield
on a 1 80-day treasury bill.

DIVIDENDS
We did not list dividends as an input in Figure 3-4 since they are only a factor in the
theoretical evaluation of stock options, and then only if the stock is expected to pay a
dividend over the life of the option.

In order to accurately evaluate a stock option, a trader must know both the amount
of the dividend which the stock will pay and the ex-dividend date, the date on which a
trader must own the stock in order to receive the dividend. The emphasis here is on
ownership of the stock. A deeply in-the-money option may have many of the same
characteristics as stock, but only ownership of the stock carries with it the right to collect
the dividend.

In the absence of other information, most traders tend to assume that a company
will continue the same dividend policy it has had in the past. If the company has been
paying a 75¢ dividend each quarter, it will probably continue to do so. However, this
is not always a certainty. Companies sometimes increase or decrease dividends, and


Introduction to Theoretical Pricing Models 49
occasionally omit them completely. If there is the possibility of a change in a company’s
dividend policy, a trader has to consider its impact on option values. Additionally, if the
ex-dividend date is expected just prior to expiration, there is the danger that a delay of
several days will cause the ex-dividend date to fall after expiration. For purposes of
option evaluation, this is the same as eliminating the dividend completely. In such a
situation a trader ought to make a special effort to ascertain the exact ex-dividend date.
VOLATILITY

Of all the inputs required for option evaluation, volatility is the most difficult for traders
to understand. At the same time, volatility often plays the most important role in actual
trading situations. Changes in our assumptions about volatility can have a dramatic
effect on an option’s value, and the manner in which the marketplace assesses volatility
can have an equally dramatic effect on an option’s price. For these reasons, we will
devote the next chapter to a detailed discussion of volatility.


oe 4
eqe
