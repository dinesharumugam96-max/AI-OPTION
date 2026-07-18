Stock Index Futures and Options 303

If an index is capitalization weighted, in percent terms the stocks which will have
the greatest effect on the index are those with the greatest market value. These are often
stocks which are very widely held, even though they may not be the highest priced
stocks.

For convenience, when an index is first introduced it is common to set the index
value equal to some round number, most often 100. In order to achieve this number,
the actual value of the index must be either multiplied or divided by some number. For
example, when we calculated the price weighted value of our four-stock index, the
value was 274. To transform the index value to 100, we solve:

274/x = 100
x =2.74

This number, 2.74, is referred to as the index divisor, and is used in all subsequent
index calculations. Whenever a new value of the index is calculated, that value will
always be divided by 2.74 to yield the published index value. If we wanted to set the
value of our capitalization weighted index to 100, we solve:

3,630,000/x = 100
X = 36,300
In this case, the index divisor is 36,300.

An index divisor is not constant, but can change as the capitalization of the index
changes. If stocks in the index split or declare special stock dividends, or if stocks are
replaced by other stocks due to buyouts, liquidations, or bankruptcies, the index value
might go up or down, even though the market prices of the stocks making up the index
remain unchanged. To offset this effect, when any capitalization change occurs in the
stocks making up the index, the divisor is changed to reflect the relative value of index,
and to ensure that the index value represents a true picture of price changes in the
marketplace.

Regardless of the method used to calculate an index, prices for each of the
component stocks must be determined. If a stock is traded on only one exchange, there
is never any doubt as to the stock’s price. It is simply the last trade price. But what if a
stock is traded on more than one exchange? If the last trade for a stock on one exchange
is $52, while the last trade on a different exchange is $521, what price should be used
in calculating the index? The answer is usually specified in the index prospectus, and is
most commonly the primary marketplace for that stock. In the United States the primary
Marketplace for many stocks is the New York Stock Exchange, although this is not
always the case. Some stocks may be primarily traded on the American, Chicago,
Pacific, or Philadelphia Stock Exchanges, or in the over-the-counter market. A trader
who follows a stock index should always know the source of the stock prices used to
calculate that index.


304 Chapter 15
REPLICATING AN INDEX

Suppose a trader wanted to create a holding of stocks that exactly replicated the value

of the index. What would he have to do?

If each point in our four-stock price weighted index is worth exactly $1, then the
total value of the index is $274. A trader could simply purchase one share of each stock
in the index to exactly replicate the index. Very often, however, for trading purposes
the value of each point is assigned a value other than $1. If, for example, each point in
the index is assigned a value of $100, the total dollar value of the index is:

274 x $100 = $27,400
Now in order to exactly replicate the index, a trader would have to purchase 100 shares
of each stock. The value of his holding would then be:
(125 + 80 + 524 17) x 100 = $27,400

Not only must a trader consider the value of each point in an index, he must also
consider the effect the divisor will have on the index. Suppose that instead of 274, the
index in our example has been set to 100 by using a divisor of 2.74. If the point value
of the index is still $100, then the total value of the index is:

100.00 (index value) x $100 (point value) = $10,000
Now if we purchase 100 shares of each stock, the dollar value of our stock holding
($27,400) greatly exceeds the dollar value of the index ($10,000). Clearly, our stock
holding does not replicate the index. Notice, however, that the index value of $10,000
is simply our stock value of $27,400 divided by the divisor of 2.74. In other words, if
we divide each purchase of 100 shares of stock by 2.74, we will have a stock holding
equal to the value of the index. To achieve this, we need to purchase 100/2.74, or
approximately 361/) shares of each stock.! If we do, the value of our stock holding will
replicate the value of the index since:
(125 + 80+ 52 +17) x 36.5 = $10,000

The procedure is slightly more complex if we are attempting to replicate a
capitalization weighted index. Consider our four-stock capitalization weighted example
with a divisor of 36,300. Suppose each point in the index has a value of $500, so that
the dollar value of the index is:

100.00 {index value) x $500 (point value) = $50,000
How can we create a capitalization weighted stock holding with a value of $50,000?

In our price weighted example, we purchased shares of stock equal to the point
value divided by the divisor. We can take the same approach with a capitalization
weighted index, with one important change: we must multiply the resulting number by
1. Obviously, one cannot trade fractional shares of stock. In the real world, a trader attempting to replicate

the sample index would have to buy either 36 or 37 shares of each stock.


Stock Index Futures and Options 305
the total number of outstanding shares of the stock. The proper number of shares of
each stock required to replicate our capitalization index is:
Outstanding Point Required
Shares Value Divisor Shares
stock 1: 10,000 x 500 + 36,300 = 137.7
stock 2: 5,000 x 500 + 36,300 = 68.9
stock 3: 25,000 x 500 + 36,300 = 344.4
stock 4: 40,000 x 500 + 36,300 = 551.0

We can see that this replicates the $50,000 value of the index since:

(137.7 x 125) + (68.9 x 80) + (344.4 x 52) + (551.0 x 17) = 50,000

Summarizing, the number of shares of each stock required to replicate an index

for a price weighted index: point value / index divisor
for a capitalization weighted index: outstanding shares x point value / index divisor
STOCK INDEX FUTURES

In theory one can create a futures contract on a stock index in exactly the same way
that futures contracts have been created on traditional commodities. At expiration, the
holder of a long stock index futures position would be required to take delivery of all
the stocks, in their correct proportions, which make up the index. The holder of a short
position would be required to make delivery of the stocks.

In fact, very few stock index futures contracts are settled through the physical
delivery of the stocks making up the index. Such a process, requiring the delivery of the
correct number of shares of many different stocks, would be unmanageable for most
Clearing organizations. To be perfectly fair, such a settlement procedure might require
the delivery of fractional shares of stock, which is impossible.

For all these reasons, exchanges have chosen to settle stock index futures at
expiration in cash. Since futures contracts are settled daily in cash, the final cash transfer
between the buyer and seller of a stock index futures contract is equal to the difference
between the expiration value of the index and the previous day’s settlement price. For
example, suppose an index is at 462.50 at the moment of expiration and the previous
day’s settlement price for the futures contract was 461.00. If each point in the index is
worth $100, the holder of a long position will be credited with a final payment of $150,
Since (462.50 — 461.00) x $100 = $150. The holder of a short position will be debited
by the same amount.

What should be the fair value of a stock index futures contract?

Recall from Chapter 1 that an important difference between a futures contract and
Stock is the settlement procedure. Whereas the purchase of stock requires the buyer to
actually pay cash, the purchase of a futures contract requires only an initial margin
deposit. The cash paid for the stock will result in an interest cost, while the margin
deposit results in no such interest loss. Moreover, any profits or losses resulting from


306 Chapter 15
stock trading are only paper profits or losses until the stock position is liquidated. In
futures markets, however, profits and losses accrue whenever the price of the futures
contract fluctuates, regardless of whether the position is closed out. These profits or
losses are typically calculated daily from the settlement price of the futures contract.
Such profits and losses result in variation, the amount of cash which is credited to or
debited from a trader’s account based on the daily price fluctuation. Variation and
margin requirements are separate and distinct. Margin in theory entails no carrying
costs, while credits or debits resulting from daily variation do indeed earn (in the case
of a credit) or lose (in the case of a debit) interest.

Clearly, the purchase of a futures contract offers one important advantage over the
purchase of the component stocks: no cash outlay is required to purchase a futures
contract. Consequently, there is an interest rate savings equal to the cost of borrowing
sufficient cash to purchase all the stocks in the index.

The amount of interest saved by purchasing a stock index futures contract rather
than the actual stocks in the index can be calculated by multiplying the current index
value by the risk-free interest rate, and then multiplying this number by the amount of
time remaining to expiration of the futures contract. By adding the resulting number to
the index value, we have the fair value of the futures contract based on carrying costs.

For example, suppose there are three months remaining to expiration with our
four-stock index at 274.00. If the risk-free interest rate over this period is 8%, what are
the carrying costs on the index?

8% x 3/12 x 274.00 = 2% x 274.00 = 5.482
If carrying costs are the only consideration, the fair value for the futures contract will
be the 274.00 value of the index plus the 5.48-point carrying cost to expiration, or
279.48.

What other advantages or disadvantages are associated with holding a futures
contract?

If we buy a futures contract, we may have a very good substitute for the stocks in
the index, but we don’t actually own the stocks. Since ownership of a stock is necessary
for the receipt of a stock dividend, if we buy a futures contract we will have to give up
any dividends which the stocks in the index might pay. If the stocks in the index are
non-dividend paying, or will not pay any dividends prior to expiration of the futures
contract, no further calculations are necessary. The fair value will simply be the current
index value plus carrying costs to expiration. More often, however, some, and perhaps
all of the stocks in the index will pay dividends prior to futures expiration. In this case
we must deduct the amount of dividends lost by holding a futures position rather than
the actual stocks.

Suppose that the stocks in our four-stock index are expected to pay the following
dividends prior to expiration of the futures contract:

2. For simplicity we assume simple interest payments. We can be slightly more accurate by assuming
compound interest (see Appendix B).


Stock Index Futures and Options 307
Stock Price Expected Dividend
1 125 $1.80
2 80 0
3 52 $.90
4 AZ $.35

If we buy one share of each of the four stocks which make up the index, we will

receive by futures expiration a total dividend payout of:

$1.80 + $.90 + $.35 = $3.05
If we buy the futures contract instead of the stocks we will have to forego this 3.05.
Therefore, we will want to pay 3.05 less for the futures contract. Taking into considera-
tion carrying costs, we showed that with the index at 274.00, the fair value of the
futures contract was 279.48. Deducting the dividends, the fair value of the futures
contract is:
274.00 (index value) + 5.48 (carrying costs) ~ 3.05 (expected dividends) = 276.43

If we own the stocks in the index we not only receive the dividends paid by the
stocks, we also have use of the dividend funds. If we own stock 1, we will receive a
dividend of $1.80 on the ex-dividend date and, in theory, we can also earn interest on
this amount to expiration of the futures contract. If the dividend will be paid two months
prior to expiration and interest rates are 8%, the interest earnings are:

1.80 x 2/12 x 8% = .02
To calculate an exact futures price, in addition to deducting the dividends themselves,
we must also deduct the interest earnings from each dividend payment. This could
become a rather complicated exercise, but in practice the interest earnings on dividends
are so small in relation to the actual index that most traders simply deduct the dividend
Payments themselves from the index value, and ignore the accompanying interest
earnings.

If the index is price weighted, replication of the index requires an equal number of
shares of each stock. So the total dividend payout is simply the sum of all the dividends.
If the index is capitalization weighted, replication of the index requires a different
number of shares for each stock. In that case, the total dividend payout will be the
dividend payout for each stock multiplied by the number of shares required for
replication.

Given the apparently complex dividend calculations, as well as the interest consid-
erations on the index and dividends, determining the exact fair value of a futures
contract might seem a daunting task. In practice, however, active trading firms have
computers which can quickly, and continuously, calculate the fair value for futures
contracts on most commonly traded stock indices.

Even when it is not possible to calculate the exact fair value, many traders find it
almost as effective to estimate the fair value by adding the carrying cost to the index and
subtracting the average dividend payout. For example, suppose there are nine weeks


308 Chapter 15
(63 days) to expiration on a stock index futures contract with the underlying index
currently at 425.00. If interest rates are 8% annually, and the average annual dividend
payout on the stocks making up the index is 6%, we have:
(8% — 6%) x 63/365 x 425.00 = 1.47

Therefore, the approximate fair value of the futures contract is 425.00 + 1.47 = 426.47.
The reader should be aware that this is only an estimate. If it turns out that a large
number of stocks do not pay their regular dividends during this nine-week period, or if
the dividend payout is unusually large, this estimate could prove to be far from accurate.

The daily dividend payout for the S&P 500 index for one quarterly cycle, from
March 1993 to June 1993 expiration, is shown in Figure 15-1. Note the large amounts
which were paid at the beginning of May, compared to the relatively small amounts
paid during April. The cumulative effect of this dividend payout, in terms of the total of
dividends expected to June expiration, is shown in Figure 15-2. The line drops only
slightly during April, but declines sharply during the first two weeks in May. A trader
who intended to initiate some type of arbitrage strategy either just prior to, or just after,
a large dividend payout, would need more than a rough estimate of the fair value of an
S&P 500 futures contract. If he were not aware of the exact dividend payout, a strategy
which he expected to be profitable might turn out to be just the opposite.

It is also possible to reverse the calculations and ask, given an observed futures
price, where would the index have to be for the futures to be fairly valued? For example,
(March 1993 to June 1993 Expiration)

; ee |
0.20
: 015
8 0.10 |
° | |
005
| | |
0.00 | !
Mech 30 5 10 bl 20 25 30 5 10 May 20 25 30 5 10 Jue


Stock Index Futures and Options 309
Figure 15-2: S&P 500 Dividends to Expiration
(March 1993 to June 1993 Expiration)
350
3 00 _ TTT
pO OT LT
S
§ DO
0.00
25 30 5 10 15 20 25 30 5 10 15 20 25 30 5 10 15
March April May June
if the futures price is 432.70, and we assume that it is trading at fair value, what should
the index price be if there are 6 weeks (42 days) to expiration, interest rates are 6%, and
the expected dividend payout is 2.23? First we can add the dividend payout of 2.23 to
the futures price of 432.70, giving a value of 434.93. Then we can deduct the carrying
costs on this amount over the next six-weeks:
434.93 x 42/365 x 6% = 3.00
The implied index value is therefore 434.93 -— 3.00 = 431.93.
INDEX ARBITRAGE
In theory, the price of a futures contract should always reflect the fair value of holding
the futures contract rather than holding the stocks making up the index. But markets
are not always one hundred percent efficient. If the futures price doesn’t reflect the fair
value, a trader can execute a profitable arbitrage by purchasing the undervalued asset,
either the basket of stocks or the futures contract, and selling the overvalued asset. If a
trader believes that the fair value of a stock index futures contract is 386.75, and finds
that the futures contract is trading at 387.40, he will attempt to buy all the stocks in
their correct proportion and simultaneously sell the futures contract. If the trader
succeeds, and if the point value of the futures contract is $500, for each futures contract
he executes he will show a theoretical profit of:
(387.40 — 386.75) x $500 = .65 x $500 = $325


310 Chapter 15
Of course, this profit will only be fully realized at expiration, when the futures contract
is automatically settled at the index value. At the same time, the trader will also have
to liquidate his stock holdings to ensure that at the moment of expiration both his
futures position and stock position zero out. This can be done by placing a market on
close order, guaranteeing that the last trade price for each stock which determines the
final index value will be the liquidation price for the trader’s stock holdings.

What would happen if the fair value for the stock index futures contract were
386.75, but the futures contract were actually trading at 385.95? Now the trader would
take just the opposite position, buying the undervalued futures contract and selling the
basket of stocks. The theoretical profit would be:

(386.75 — 385.95) x $500 = .80 x $500 = $400

Unfortunately, some practical problems might affect the workability of this strategy. If
the trader wants to sell stock which he doesn’t own, he will have to borrow it. If no
stock is available, or if the market in which he is dealing does not freely permit the short
sale of stock, he may not be able to execute the arbitrage, no matter how mispriced the
futures contract. Finally, a trader might not earn full interest on the short sale of stock.
If the actual interest earned is less than the interest rate used to calculate the fair value
of the futures contract, the fair value of the futures contract, for trading purposes, may
be less than the presumed fair value of 386.75.

This type of trading strategy, where one buys or sells a mispriced stock index futures
contract and takes an opposing position in the underlying stocks, is one type of index
arbitrage. Since computers can often be programmed to calculate the fair value of a
futures contract, and to execute the arbitrage when the futures contract is mispriced,
such a Strategy is also commonly referred to as program trading. A buy program consists
of buying the stocks and selling the futures contract, anda sell program consists of selling
the stocks and buying the futures contract.

How great a mispricing of a futures contract relative to the price of the underlying
stocks justifies futures arbitrage? If markets are totally frictionless, a trader would
attempt to execute an arbitrage if there were any mispricing, no matter how small.
Unfortunately, markets are not totally frictionless. An arbitrage which in theory is
profitable because of a mispriced futures contract may be unprofitable when transaction
costs are factored in. If a trader believes that it will cost approximately '% index point
to execute all the trades required for an arbitrage, he will not attempt to enter into a
program trade unless the futures contract is at least 50 too expensive or too cheap. If
he also considers the problems associated with the short sale of stock, he may decide
that the futures contract must be .75 too cheap before he will initiate a sell program.
With the fair value of the futures contract at 386.75, the trader will initiate a program
trade only if the price of the futures contract is outside the range

386.75 — .75 and 386.75 + .50
or less than 386.00 and more than 387.25.

Even if the quoted index price is 386.75, and the futures contract is higher than

387.25 or lower than 386.00, the trader cannot be certain that a profit opportunity


Stock Index Futures and Options 311
exists. In order to execute an arbitrage, it is necessary to trade all the stocks at a price
consistent with the index value of 386.75. But there is a bid price and an offer price for
each individual stock, and it is likely that the last trade price for some of the stocks in
the index took place at the bid price, some at the ask price, and some at prices in
petween. If a trader wants to immediately execute a buy program, he will have to
purchase every stock in the index at the ask price, and this may be at a price well above
the quoted index value.

Moreover, the quoted index price can sometimes present a distorted picture of
actual market conditions. The index itself may be quoted at 386.75, but does that
represent the price at which all the stocks in the index are trading? Perhaps trading in
some of the stocks has been halted due to pending news. Or perhaps the last sale for
one or more of the stocks took place at a price outside the current market for the stock.
The last sale in a stock may have been at 3814, but if the market in the stock is falling
very quickly, the offered price for the stock may be 3734. The index value is based on
the last sale price of 381/4, but the actual price is at least as low as 3754, and possibly
even lower. If a trader hopes to profit from a mispriced futures contract he must know
the true market for all the stocks which underlie that contract.

Assuming the trader can execute all purchases and sales at theoretically profitable
prices, is there anything which could go wrong with a program trade consisting of stocks
against stock index futures? Suppose a trader buys an underpriced futures contract and
simultaneously sells the underlying stocks. If the index starts to fall, and the futures
contract follows, the trader will show a profit on his stock trades and a loss on his futures
trade, and presumably these two components will offset each other. Unfortunately, the
Stock trades, being subject to stock-type settlement, only result in a paper profit, while
the futures trade, being subject to futures-type settlement, results in a cash loss. If the
index drops far enough, and the trader must borrow cash to meet the variation
requirements for the futures contract, the interest cost may be so great that the arbitrage
which initially appeared profitable actually turns into a loss. This is similar to the
settlement risk for a conversion or reversal in the futures option market described in
Chapter 11.

From this, we can see that a program trade always wants the market to move in
the direction of the futures contract so that cash will flow into the trader’s account. This
will increase the trader’s potential profit, since he will be able to earn interest on this
Cash over the life of the futures contract. In this respect, we can apply the concept of
the delta to futures contracts in much the same way we do to an option contract. The
delta is the rate at which a contract will change its theoretical value with respect to
Movement in the underlying contract. For example, assume that a stock index is quoted
at 300.00. If there are three months to expiration, with interest rates at 8%, and an
expected dividend payout of 4.50, the fair value of a futures contract is approximately:

300.00 + (300.00 x 3/12 x .08) - 4.50 = 301.50
Suppose the index immediately rises 10% to 330.00. The new fair value of the futures
contract is:


312 Chapter 15
330.00 + (330.00 x 3/12 x .08) - 4.50 = 332.10

The index rose 30.00 while the futures contract rose 30.60. The delta of the futures

contract is therefore 102, since 30.60/30.00 = 1.02. The futures contract is changing

its value at 102% the rate of the underlying index.

If we assume that the dividend payout remains constant, the delta of a futures
contract is simply a function of interest rates. The extra two deltas associated with the
futures contract results from an interest rate of 8% and a time to expiration of three
months, since 3/12 x .08 = .02. As the amount of time to expiration changes, or as
interest rates change, the delta of the futures contract will also change.

We can now express in delta terms the amount by which a program trade is
unbalanced. If a trader buys 50 futures contracts, each with a delta of 102, and sells an
appropriate amount of the underlying stocks, his delta total position is

(SO x 102) — (50 x 100) = +100
He is long as if he had purchased stock outright corresponding to one index contract. If
he wants to be exactly delta neutral, he must sell a basket of stocks corresponding to
one index contract.

A change in interest rates will not only affect the delta of the futures contract, but
can also affect the profitability of a program trade. If a trader institutes a buy program
(buy the stocks, sell the futures), he is effectively borrowing cash in order to purchase
the stocks. If the cost of funds is tied to a floating interest rate, any increase in rates will
hurt his position and any decrease will help. If he institutes a sell program (sell the
stocks, buy the futures) he is effectively lending cash. Now any increase in rates will
help his position and any decrease will hurt. If the change in interest rates is sufficiently
large, an initially profitable program trade might become unprofitable. This can be
especially true if the program trade consists of very long-term futures contracts. In such
a case, the interest considerations are magnified because of the increased costs of
borrowing or lending over extended periods. In the same way, because of reduced
interest considerations, changes in interest rates are unlikely to affect program trades
consisting of short-term futures.

We have thus far assumed that the dividend payout of all the stocks in an index
remains constant, but this is not necessarily true. Companies can have good years and
bad years, and their dividend policies can change accordingly. In a buy program (buy
the stocks, sell the futures), any increase in dividends will help the position, and any
decrease will hurt. In a sell program (sell the stocks, buy the futures), the effect is just
the opposite. In a broadly based index consisting of hundreds of stocks it is unlikely that
a change in the dividend policy of any one company, or even several companies, will
have a significant impact on the profitability of a program trade. But in a narrowly based
index consisting of only a few stocks, a change in the expected dividend payout of even
one firm can alter the potential profitability of the trade. In sucha case, the trader must
carefully consider beforehand the possibility of a dividend change in the companies
making up the index.


Stock Index Futures and Options 313
INDEX OPTIONS
There are really two types of stock index options, those where the underlying is a stock
index futures contract, and those where the underlying is the index itself. Although they
are alike in many respects, they also have unique characteristics which set them apart
from each other. For this reason, we will look at each market separately.
Options on Stock Index Futures

Since an option on a stock index futures contract is often evaluated in the same way as
4 traditional futures option, a trader in such a market has all the usual problems which
go with futures option evaluation. He must pick a suitable pricing model, determine the
correct inputs into the model, choose appropriate strategies, and consider the risks that
go with these strategies. Since exercise or assignment of a futures option contract will
result in the trader taking a long or short position in the stock index futures contract,
the trader might logically use the current futures price as the underlying price input into
his theoretical pricing model. But a futures option trader is often faced with a new
problem. Should he also use the current price of the futures contract as his price input
if the futures contract is clearly mispriced and trading at other than fair value?

For example, if a stock index futures contract is trading at 424.00 but an option
trader believes that the fair value is 425.00, which value should the trader feed into his
theoretical pricing model? If the trader really believes that the futures contract ought to
be trading at 425.00, and also believes that all the assumptions upon which the
theoretical pricing model is based are valid, then he might very well choose to use
425.00 as the underlying price in his model. He can then take option positions, whether
outright or spread positions, by purchasing options which he believes are underpriced
and selling those which he believes are overpriced.

Notice, however, that with the futures contract trading at 424.00, he cannot use
425.00 as his price input and still use the futures contract to hedge his option position.
If he were to do so, whatever positive theoretical edge he achieved because of his option
trades would automatically be offset by the negative theoretical edge resulting from his
futures trades. This becomes obvious when we recall the basic synthetic relationship for
futures options from Chapter 11:

call price — put price = futures price ~ exercise price
{f the trader believes the underlying futures contract ought to be trading at 425.00, then
he also believes that the 425 call and the 425 put ought to be trading at an identical
Price. The difference between the presumed futures price and the exercise price is zero,
so the difference between the call price and put price ought to also be zero. But with
the underlying futures market actually trading at 424.00, the call price will be approxi-
mately 1.00 less than the put price. If the 425 call is trading for 8.50 and the 425 put
is trading for 9.50, the call will appear too cheap to the trader and the put will appear
too expensive. Unfortunately, if the trader buys the call for 8.50 and sells the put for
9.50, he has no way to lock in his presumed profit of 1.00. If he attempts to complete
the reverse conversion (buy the call, sell the put, sell the underlying), he will have to


314 Chapter 15
do so by selling the futures contract at 424.00. What he makes on the options he will
give back on the futures contract.

If a trader simply wants to execute volatility or directional spreads based on a
presumed underlying price of 425.00, then it might very well make sense to use that
price as the input into the theoretical pricing model. But professional option traders rely
heavily on arbitrage relationships for many of their trading strategies. If a price other
than the actual underlying price is used, these arbitrage relationships will no longer be
valid. Because the choice of underlying price may vary from trader to trader, many
on-line option evaluation services give traders the choice of using either the actual
futures price or the theoretical futures price as the basis for theoretical evaluation.

Although the ultimate decision about the underlying price is the trader’s, in a stock
index futures option market a trader should be very careful about using an underlying
futures price different from the quoted price. As we have already seen, the theoretical
value of a stock index futures contract depends on information which may not be readily
available to the trader. If he is wrong about the price at which the index is actually
trading because the individual stock prices do not reflect the true market, his theoretical
evaluation of the futures contract will be incorrect. Most traders have learned through
experience that the apparent mispricing of a stock index futures contract is often
illusory, or at least smaller than it appears.

Options on a Cash Index
The exercise or assignment of a stock option requires the buyer or seller to take delivery
or make delivery of the underlying stock. In theory there is no reason why the exercise
or assignment of a stock index option could not be treated the same way. If a trader
were to exercise such an option, he would take delivery or make delivery of all the
stocks in the index, in their correct proportion, at a price equivalent to the value of the
index. The trader who was assigned would take an opposing position at the same price.

While this sounds reasonable, in practice it presents the same problems that would
arise if we were to settle a stock index futures contract through the physical delivery of
all the stocks. The delivery of many different stocks, in their appropriate amounts (which
might include fractional shares), would overwhelm the clearing organization. As with
futures, the popular solution is to settle the contract in cash rather than through physical
delivery. If a trader holds a 440 call and exercises it with the index at 450, he is credited
with a cash amount equivalent to 10 index points. If each index point has a value of
$100, his account is credited with $1,000. The account of the trader who is assigned
on the same call is debited $1,000. In the same way, ifa trader exercises a 475 put with
the index at 450, his account will be credited with $2,500. The account of the trader
who is assigned will be debited $2,500.

In theory, if the index option is American, carrying with it the right of early
exercise, the cash settlement should be based on the index value at the time the trader
exercises his option. But this is impractical since exercise is not an instanteneous
transaction. An exercise notice must be filled out by the trader, submitted to the clearing
firm, and then submitted to the clearing house. Even if one could pinpoint the precise
time at which an option was exercised, it might be difficult to ascertain the exact value


Stock Index Futures and Options 315
of the index. For all these reasons, the exercise or assignment value for an index option
is calculated from the index value at the end of the trading day.> Whether an exercise
notice is submitted at 10:00 AM or 3:00 PM, both traders will be credited with cash equal
to the difference between the exercise price and the index value at the close of trading
on that day.4
Evaluating a Cash Index Option
The most common method for evaluating cash options on a stock index is based on the
assumption that the underlying contract for a cash index option is a basket of stocks
which, taken together, have the characteristics of one individual stock. Therefore, a
trader might logically choose to evaluate options on an index using a traditional stock
option model, the Black-Scholes model for European options or the Cox-Ross-Ruben-
stein model for American options. In either case, it will be necessary to feed into the
model the usual information: time to expiration, exercise price, underlying price,
interest rates, volatility, and dividend payout. Unfortunately, the dividend payout
presents a problem which we have already touched upon in the discussion of stock
index futures. If the options are European, with no possibility of early exercise, the total
amount of dividend payout expected to expiration is sufficient for theoretical evaluation.
But if the options are American, where early exercise is a possibility, we need to know
the exact date of the dividend payout. There is, however, no one exact date since
dividends on different stocks are paid at different times. In order to accurately evaluate
American options, we need to create a matrix of dividend payouts with the dates and
amounts, and then feed this into our theoretical pricing model. Ifa trader wants an exact
evaluation of a stock index option, he will need software which is capable of exact
dividend calculations.
A less accurate method, but one which might be practical for many traders, is to
assume a constant dividend payout. A trader can attempt to determine the average
percent dividend paid by each stock, deduct this from the interest rate component, and
use the result as the interest rate input. For example, if the average dividend payout is
4%, and interest rates are 6%, the trader can ignore the dividend input and simply use
an interest rate of 2%. Some models allow the user to enter the interest rate and the
dividend payout (as a percent) individually, and from these inputs the model calculates
the value of an American option. In both cases, however, the value of early exercise will
be distorted since stock option calls are often exercised just prior to a dividend payout,
and puts are often exercised just after a dividend payout. When no exact dividend date
has been entered into the model, optimum early exercise cannot be calculated. The
distortion can sometimes be quite large if many stocks in the index happen to pay a large
3. Because of the order imbalances which can occur in individual stocks when a large number of stock
index arbitrages are liquidated at the same time, some exchanges have chosen to settle stock index
options and futures on expiration day based on the opening index price. This opening price is
determined by the opening prices of each stock in the index on that day. Since stocks can open at
different times, the index value may not represent simultaneous stock trades.

4. There is usually a cut-off time after which an index option may not be exercised on a given day. In the
United States this is usually within an hour after the index has been fixed at the end of the trading day.


316 Chapter 15
dividend on the same date, or pay no dividend for an extended period. Figure 15-1
shows that this is often the case for the S&P 500.
A Phantom Variable

In some markets, stocks or their derivative products continue to trade after the closing
index price has been fixed for the day. In the United States, most stock indices are fixed
at 4:00 PM Eastern Time when trading ceases on the New York Stock Exchange.
However, many of the stocks in the index continue to trade on regional stock
exchanges, and futures and options on the indices may also continue to trade for some
period after the close. The fact that the underlying index may be fixed while options
and futures on the index continue to trade results in an anomaly concerning early
exercise.

Suppose a trader owns a stock which settles at a price of $50 when trading ceases
at 4:00 PM on the primary stock exchange. Suppose also that the trader has the right to
sell that stock to someone at the settlement price of $50 until 12:00 midnight the same
day. If the trader’s intention is to hold onto the stock, their is no reason for him to
exercise this right. But suppose some negative news on the stock comes out at 4:30 PM,
and he finds that the stock is now trading on other exchanges at $48. What will he do?
If he decided that he wanted to sell the stock because of the bad news, the trader would
certainly exercise his right to sell at $50 rather than selling it at $48 on some other
exchange. Even if he wanted to retain ownership of the stock, he would immediately
realize that he could show an extra $2 profit by exercising his right to sell at $50, and
buying the stock back at $48. Indeed, he would be foolish not to do so since if he did
not, he would be throwing away $2.

A similar situation occurs in stock index options where early exercise is a possibil-
ity, and where alternative instruments are available on the index after the index has
been fixed at the close of the trading day. To see what can happen, consider an option
market on a very simple, non-dividend paying index which has been fixed at 400.00
when the stock exchange ceases trading at 4:00 PM. If there are 30 days remaining to
expiration, with implied volatility at 14%, interest rates at 6%, and no dividend
expected, option prices and implied deltas might be the following:

Index = 400.00

Time to June expiration = 30 days = Implied volatility = 14%

Interest rates=6% Dividend = 0

Exercise Call Call Put Put
Price Price Delta Price Delta

380 22.44 92 59 -8
390 13.98 78 2.12 23
400 7.42 56 5.62 -46
410 3.24 32 11.71 72
420 1.14 14 20.12 -94


Stock Index Futures and Options 317
Suppose that at 4:05 PM some very negative economic news comes out. Stocks start
to fall on other exchanges which are still open, and traders in the index futures and
option markets, which continue to trade after 4:00 PM, react as if the index will open
10 points lower the next morning. If the option market does open the next day at
390.00, option prices and deltas might then look like the following:
Index = 390.00
Time to June expiration = 29 days =‘ Implied volatility = 14%
Interest rates=6% Dividend = 0
Exercise Call Call Put Put
Price Price Delta Price Delta
380 13.70 79 1.95 —22
390 7.10 55 5.40 —46
400 2.98 31 11.55 ~73
410 .98 13 20.08 —95
420 29 4 30.00 —100

Suppose a trader originally owned ten 380 calls. What should he do when the
negative news hits the market? If he holds his calls, and the market does open at 390.00
the next morning, his calls will be trading at 13.70. He will show a loss of 22.44 —
13.70, or 8.74 per call. But if he exercises his calls today, he will receive 20.00 points,
the difference between the exercise price of 380 and that day’s index settlement price
of 400.00. If he exercises, his loss will only be 22.44 - 20.00, or 2.44 per option. If he
fails to exercise, he will automatically show an additional loss of 6.30.

Anytime after the index value has been fixed for the day, a trader who finds that
the next day’s presumed theoretical value is less than parity will be better off exercising
an index option early rather than holding it. In this scenario the 390 calls will also
become early exercise candidates, although the savings will not be as great as with the
380 calls. Prior to the news, the 390 calls might be trading for 13.98. But if the market
drops to 390.00 the next morning, the 390 calls will only be trading for 7.10. If the
trader owns 390 calls and doesn’t exercise, he will lose 13.98 — 7.10, or 6.88 per call.
If he does exercise, he will lose only 13.98 — 10.00, or 3.98. He will save 2.90 per call
through early exercise.

Of course, implied volatility might increase following such a violent drop in the
market. But even if implied volatility jumps to 18%, the prices of the 380 and 390 calls
the next morning will only be 15.06 and 8.84, respectively. This is still less than parity,
So a trader holding these calls would still want to exercise them early.

Although it does seem that stock index markets are more susceptible to bad news
than good, puts might also become early exercise candidates if the market were to jump
following unusually bullish news. If, in our example, there was a perception that the
Market would open the next morning 10 points higher, at 410.00, the option prices
might look like this:


318 Chapter 15

Index = 410.00

Time to June expiration = 29 days — Implied volatility = 14%

Interest rates=6% Dividend = 0

Exercise Call Call Put Put
Price Price Deita Price Delta

380 31,92 98 12 ~2
390 22.45 92 61 —8
400 14.01 78 2.16 —23
410 7.46 55 5.67 —46
420 3.28 32 11.75 -72

Now the 410 and 420 puts have become early exercise candidates. Based on the
closing index price of 400.00, their parity values are 10.00 and 20.00. But with the
index perceived to be at 410.00 their prices are only 5.67 and 11.75. Even if implied
volatility were to rise to 18%, their prices would only be 7.49 and 13.37, respectively.
This is still well below parity, so a trader would want to exercise the puts rather than
hold them.

In a market where early exercise is a possibility, options should never trade for less
than parity. If a stock index option market remains open after the index has been fixed
for the day (as it does for 15 minutes in the United States), even if traders begin to trade
the options as if the market will open the next morning at a price significantly different
than that day’s closing index price, all options must trade at a price of at least parity. If
this were not true, there would be an immediate arbitrage opportunity. If the 390 call
were really trading at 7.04 as a result of the negative news, a trader would buy as many
calls as possible and immediately submit exercise notices, in the process collecting 10
points per option. He would realize an immediate profit of 2.96 per option.

What would happen if the marketplace were wrong about where the index would
open the next morning? Suppose that traders believe the market will open the next
morning 10 points lower, but in fact the market opens unchanged, or even several
points higher. Wouldn’t a trader who exercised the 380 or 390 calls regret his actions?
Regardless of what happens the following morning, a trader will always be better off
exercising as long as he takes action to offset the effects of the exercise.

For example, suppose the trader initiated the following delta neutral ratio spread
before the negative news reached the market:

long 10 June 390 calls at 13.98 delta = 78
short 25 June 410 calls at 3.24 delta = 32
If the trader holds the position, including his 390 calls, and the market opens the next
morning at 390, he will show a loss of 12.75, since:
—10 x (13.98 — 7.10) +25 x (3.24 - .98) = -12.30
But suppose the trader decides to exercise his 390 calls. He still needs to balance his
delta position by taking in the 780 deltas which disappeared when he exercised his calls.


Stock Index Futures and Options 319
One way to do this is to simply close out the spread by buying back the 410 calls at their
new price of .98. If he does this, he will show a profit of 16.85, since:

-10 x (13.98 — 10.00) +25 x (3.24 ~ .98) = +16.70
If the trader does not want to liquidate his short position in the 410 calls, he can look
for another way of taking in 780 deltas. If other stock exchanges are still open and the
trader can purchase the stocks making up the index at the new, lower prices and in the
correct proportion, he might consider buying stock equivalent to eight index contracts
(800 deltas) to make up his loss of 780 deltas. Or, if a futures contract is available on
the index, and the futures market, in reaction to the negative news, is now trading 10
points lower, he might buy eight futures contracts since each contract will have
approximately 100 index deltas.°

It may seem odd, but in fact it doesn’t matter whether the index opens the next
morning at a higher price, lower price, or unchanged. What matters is that the
marketplace believes that the market will change, and that all contracts are priced
accordingly. In such a case, the trader must exercise those options which, given the
perceived change in the underlying price, now have a value less than parity, and replace
them with other contracts which are not limited by parity constraints.

There is clearly an additional early exercise value associated with cash index
options, a value which does not result from the usual early exercise considerations of
dividends or interest. This value arises because under some circumstances a trader can
exercise index options and replace them with other instruments at more favorable
prices. How much is this replacement value worth? The answer depends on the
probability of some significant event occurring between the time the index is fixed and
the close of trading in other instruments linked to the index: stocks, futures, and options.
Itis doubtful that anyone really knows how to quantify that probability, and traders tend
to regard the possibility of a significant event occurring as a phantom variable. No one
knows how to evaluate it, but everyone agrees that it exists.

The extra early exercise value resulting from this phantom variable is most evident
in the trading of boxes in an index option market. Suppose we are interested in buying
a 420/430 box (buy the 420 call and 430 put, sell the 420 put and 430 call). If the box
is made up of European options where early exercise is not a possibility, the value of the
box is simply the 10-point difference between exercise prices less the carrying cost on
10 points to expiration. If there are four weeks to expiration and interest rates are 6%,
the value of the box is approximately:

10.00 — (28/365 x 6% x 10.00) = 9.95
If these are American options there will be some early exercise value attached to them
because of dividend and interest considerations. The extra value will be greatest for the
420 call and 430 put, so the value of the box will be slightly greater than 9.95. Using a
binomial model, and given a normal dividend payout, we might find that a 10-point box
in the S&P 100 (OEX) market has a value of approximately 10.05. Yet such boxes in the
5. For simplicity, we ignore the likelihood that the trader who continues to hold a spread position will
make adjustments to his delta position as a result of the movement in the underlying index.


320 Chapter 15
S&P 100 market often trade for as much as 101% to 103. The additional amount over
expected theoretical value is the value the marketplace places on the possibility of early
exercise after the index has been fixed at the end of the day.

If the right of early exercise can represent an additional reward to the holder of a
stock index option, then the possibility of early assignment must represent an additional
tisk to the seller of such an option. Indeed, the risk to the seller of an index option may
seem even greater than the reward to the buyer. The seller is not only at the mercy of
the buyer in terms of when the option will be exercised; he may not even find out that
he has been assigned until it is too late to take protective action.

The problem for the seller is that index options are settied in cash, and cash does
not carry a delta value. When a trader is assigned in a normal stock option market, the
assignment may result in a loss to the trader in terms of dividends or interest costs, but
at least it does not upset his delta position. If the stock option is deeply enough
in-the-money to be exercised, it probably has a delta very close to 100. When the option
is exercised, the 100 deltas associated with the option disappear, but they are immedi-
ately replaced with the 100 deltas associated with the stock contract. But when a trader
is assigned on an in-the-money stock index option, not only does assignment cause a
negative cash flow, but the deltas associated with the assigned options completely
disappear. If the trader knows immediately that he has been assigned, he might be able
to do something to rebalance his delta position. Unfortunately, exercise notices are
processed overnight, so the trader will not find out that he has been assigned until the
next trading day. If he is short deeply in-the-money index options and is assigned, the
following day he may find himself with a big positive or negative delta position, perhaps
much bigger than he would like. If the market moves substantially on the opening, the
trader could find himself with severe losses before he ever has a chance to take any
defensive action.

Synthetic Relationships
Suppose a stock is trading at 100. With two months to expiration, interest rates at 6%,
and no dividend expected prior to expiration, what should be the relationship between
the 100 call and the 100 put? If we ignore the possibility of early exercise, we know
from the synthetic relationship in Chapter 11 that the call price should exceed the put
price by approximately the carrying costs on the exercise price of 100:
call price — put price = exercise price — stock price + carrying costs
Since the carrying costs on the exercise price are
100 x 6% x 2/12 = 1.00
we know that the call should be 1.00 more expensive than the put. If the put is trading
for 4.00, the call should be trading for 5.00.

Suppose that the stock is trading for 100 and the put 4.00, but the call is actually
trading for 4.25. What should a trader do? Regardless of the trader’s opinion about
volatility, it’s clear that the call is .75 too cheap with respect to the put. A trader familiar
with synthetic relationships will attempt to take advantage of this relative mispricing by


Stock Index Futures and Options 321
executing a reverse conversion: buy the call for 4.25, sell the put for 4.00, sell the stock
for 100. The result will be a profit at expiration of .75 when the trader closes out the
position by either exercising the put or being assigned on the call.

True arbitrage relationships are unlikely to be violated in an option market where
there is a well defined and freely traded underlying contract. If such a relationship is
violated, a trader can always trade the underlying instrument against the mispriced
arbitrage relationship and essentially lock in a profit equal to the mispricing. The
cumulative effect of all traders attempting to profit from a mispriced relationship is that
the mispricing quickly disappears.

Now consider a trader who encounters a similar mispricing in a stock index option
market where the options are settled in cash. Suppose that the index is at 400 and that,
according to the synthetic relationship, the 400 call should be 3.00 greater than the 400
put. With the 400 put trading at 6.00, the trader would expect to see the 400 call
trading at 9.00. What should he do if he finds that the 400 call is actually trading at
7.50?

The trader would like to take the same action in the index that he would take if he
were dealing with options in an individual stock: buy the call for 7.50, sell the put for
6.00, and sell the index for 400.00. This ought to result in a profit of 1.50, the amount
by which the call and put are mispriced relative to each other. Is this a practical strategy
in the index option market?

Certainly the trader can buy the 400 call and sell the 400 put. But when the trader
goes to sell the index he may find that it is not as easy as he originally thought.
Depending on how broadly based the index is, the trader may have to sell several
hundred stocks in various proportions. It might be possible to do so, but it will certainly
not be as easy as selling one stock.

Even if he is able to sell all the stocks in the index in the right proportion, has he
executed a true reverse conversion? A true reverse conversion consists of being long a
call and short a put, and short the underlying instrument, where the underlying
instrument is the instrument to be delivered when an option is exercised. If the basket
of stocks were the true underlying instrument, the trader would make delivery of, or
take delivery of, the basket if the 400 call or 400 put were exercised. But this is not
what happens in an index market. If the trader exercises the call, or is assigned on the
put, there is a cash transfer. But the trader is still left holding the basket of stocks.

The fact that the index is settled in cash can make a conversion or reverse
conversion a much riskier strategy in an index option market than in an individual stock
option market, especially if the options are American. Moreover, arbitrage strategies are
typically done in large size because of their narrow profit margin. If a trader executes
such a strategy and finds himself assigned overnight, his position might become horribly
unbalanced. The next day even a small adverse move in the index could prove
disastrous.

If a trader could execute all the stocks in the index, and could be certain of holding
the position to expiration, he would still have to physically liquidate his stock position.
Since the option values at expiration are determined by the closing index value, and
since the index value is determined by the closing trades in each individual stock, the


322 Chapter 15
trader must ensure that he closes each of his individual stock positions at the closing
price on the exchange from which the index is calculated. In many cases, he can
accomplish this by placing market-on-close (MOC) orders for each individual stock. But
he must be very careful. If he fails to close out each stock position at the appropriate
price, his arbitrage may not produce the profit originally expected.

Because it can be difficult to trade a complete and correctly proportioned basket of
stocks, and because there is the additional risk of early exercise after an index arbitrage
has been executed, mispriced synthetic relationships are not as easy to exploit in index
option markets as in other option markets. Not only do such mispricings occur more
frequently in index option markets, they can persist for long periods of time.

Finding a Substitute for the Index
Regardless of the difficulty in executing arbitrage strategies, if a synthetic relationship
appears to be sufficiently mispriced a trader will look for some way to exploit the
situation, even with the additional risks that go with such a strategy. This means either
trying to execute the basket of stocks underlying the index, or looking for an acceptable
substitute for the basket.

If the index is narrowly based, with only 20 or 30 stocks, it may not be unreason-
able to try and execute a complete basket of stocks. If the index is more broadly based,
with several hundred stocks, the difficulties of executing every stock in the right
quantity may make it impractical to execute a complete basket. In such a case, a trader
may question whether a complete basket is really necessary for his purposes. In most
indices not every stock has the same weighting. If an index is very broadly based, price
changes in the smallest companies may have very little impact on the index. It may be
possible to eliminate these companies and still have a basket which is almost identical
to the index.

In the search for an acceptable tradeoff between ease of execution and correlation
with the index, traders are always experimenting with different pseudo-baskets, a
selection of stocks in the index which can be easily bought or sold, and which will react
to changing market conditions in a way which is almost identical to the actual index.
The primary question for most traders is one of correlation. What degree of correlation
is sufficient for the trader’s purposes? 100 percent? 99%? 95%? A correlation of 99%
between a pseudo-basket and the index may sound good. But if the index is at 400.00
and a trader executes a conversion with the synthetic market mispriced by 1.00, the
99% correlation means he could be wrong by as much as 1% of 400.00, or 4.00. Under
some conditions, his presumed profit of 1.00 might turn into a loss of 3.00. Of course,
the laws of probability are still in the trader’s favor. The pseudo-basket’s deviation from
the true index could also work in the trader’s favor, occasionally giving him a profit
greater than 1.00. Arbitrages tend to be done in large size because they are supposed to
be very low-risk strategies. If the trader executes a large number of conversions or
reverse conversions using a pseudo-basket in place of the actual index, he may find that
the correlation risk has a greater impact than he expected.

Another possible substitute for the index is a futures contract on the index which
underlies the cash options. If such a contract is available, a trader can use the futures


Stock Index Futures and Options 323
contract in place of the underlying basket in his arbitrage strategies. The futures contract
is not only easier to execute than a basket, with lower transaction costs, but there will
pe a 100% correlation between the futures contract and the actual index. If the futures
contract and the index expire at the same time, the futures contract and the option
values will converge to the same price at expiration. Moreover, the trader will not have
to worry about liquidating either his option or futures position. The clearing house will
automatically settle all contracts in cash at expiration.

Providing that the futures contract and the options expire at the same time, a
futures contract on the same index which underlies the cash option market is a perfect
substitute for the basket. Indeed, if the options are European with no chance of early
exercise, an arbitrage between the futures contract and options is virtually riskless. Once
the trader has completed his arbitrage, he Knows that the futures contract and index
will correlate perfectly and will converge at expiration. In the United States, traders in
the S&P 500 options market at the Chicago Board Options Exchange often treat the S&P
500 futures contract traded at the Chicago Mercantile Exchange as the underlying
contract in their strategies.° Traders take a similar approach on many European and
Asian exchanges which trade index options on cash and where a futures contract with
the same underlying index is also available.

If the futures contract offers an acceptable substitute for the index basket, the
problem then becomes one of the prices at which an arbitrage can be executed. While
it may be easy to buy and sell a futures contract, can it be done at prices which make a
conversion or reverse conversion profitable? If the synthetic market is mispriced by 1.00
in the index option market, and we can trade the futures contract at exactly its fair
value, there is no problem. But is that likely to be the case? If it were, everyone in the
Marketplace would line up to buy or sell a synthetic in the option market, and take an
opposing position in the futures market. This activity would force the markets back to
fair value, and any arbitrage opportunity would quickly disappear. Traders find that if
contracts are mispriced in one index market, they are often mispriced by an equal
amount in other index markets. If a synthetic underlying position (long call, short put)
is 1.00 too cheap in the option market, a trader usually finds that the futures contract
is also 1.00 too cheap. If this were not the case, everyone would take advantage of the
Situation by purchasing the cheaper contract, either the synthetic or futures contract,
and selling the more expensive. In this respect, markets are typically very efficient. A
Mispricing in one market usually means a similar mispricing in all related markets.

If it can be traded at the right price, a futures contract on an index is perhaps the
best substitute an option trader can find. If such a contract is not available, a trader might
instead consider a futures contract on a different, but similar, index. For example, the
largest index option market in the United States is the S&P 100 (OEX) market at the
Chicago Board Options Exchange. Traders in this market are always searching for an
acceptable substitute for the underlying basket of 100 stocks. A futures contract on this
6. Options on S&P 500 futures are also traded at the CME. Because there Is so little early exercise premium

in futures options, and because the S&P 500 cash options traded at the CBOE are European, it turns

out that the markets for both the futures options and cash options are almost identical.


324 Chapter 15
index would be an ideal substitute but, unfortunately, one does not exist.” However,
there is a strong correlation between the S&P 100 and S&P 500 indices and, as noted
earlier, a futures contract on the latter index is actively traded at the Chicago Mercantile
Exchange.

Using an alternative index futures contract as a substitute for the actual underlying
index presents several problems. The first is correlation. Just as a pseudo-basket may not
correlate exactly, not all indices correlate exactly, even those with many of the same
stocks. Figure 15-3 shows the spread between two highly correlated indices, the S&P
500 and the S&P 100, during 1992 and 1993. Note that the spread had a range of almost
20 index points over this period. Moreover, it was not uncommon for the spread to
change by as much as five points over a period of several weeks. This highlights the
trading risk that can arise when one index is used as a substitute for another.

In addition, not all indices expire at the same time. S&P 100 options are settled
from the closing stock prices on the last trading day, while the S&P 500 futures are
settled from the opening stock prices on the same day. Because of this, holding an S&P
100 option versus an S&P 500 futures position to expiration represents a substantial and,
for most traders, unacceptable risk. If a trader uses S&P 500 futures as a hedge against
S&P 100 options, he will almost certainly close one side of the position prior to
expiration. Traders have found that using S&P 500 futures contracts as a hedge against
S&P 100 options is a short-term solution at best.

The best solution for most index option traders is to avoid using substitute index
contracts whenever possible, and to attempt to execute all strategies within the same
index market. For arbitrage traders, this means focusing on boxes and jelly rolls, and the
time spreads, vertical spreads, and butterflies from which these strategies are con-
structed. For example, a trader might buy a call time spread, and then try to sell the
companion put time spread, thereby creating a jelly roll. Or he might buy a bull vertical
call spread, and then try to buy the companion bear vertical put spread, thereby creating
a box. Or he might look for butterflies which he believes are mispriced, and try to
combine them later with other butterflies to create relatively low risk strategies which
act much like an arbitrage.

But even boxes and jelly rolls can present problems. Both carry the risk of early
exercise. And a trader who executes a jelly roll still has to decide what to do with his
near-term synthetic position as near-term expiration approaches. For example, suppose
a trader is long the March/June 410 jelly roll:

short March 410 call long June 410 call

long March 410 put short June 410 put
At March expiration the March synthetic will be settled in cash, and the trader will be
left with the June synthetic position. If he wants to hold the position and convert it into
a reverse conversion, he will have to sell the underlying basket or a suitable substitute.
When he tries to do this he will encounter the same problems we have already
7. In the early 1980s the Chicago Mercantile Exchange did trade an S&P 100 futures contract. But the

contract was delisted due to insufficient activity.


Stock Index Futures and Options 325
A
®

: : c

w

Ss

(se)

pt

5)

(@)

oO

D>

3

ia)

rs)

@

;

oa.

Ss <<
had
oOo.

rs)

os

c

3 we

= oe]
E
fo)

Oo ray)

i )

oO 6

on oO

a .

@
2 a

& @

Q =

Sel

3
ray]

uv ®

~ rot

S <

ih

o
rat]

a ®

& c

ub 2 fo) to fo) lo oO 8

1 t (oo) ro) ra] a7

2
=}

B=

re


326 Chapter 15
discussed. This means that jelly rolls, involving two expiration months, can be mispriced
in the same way a simple synthetic relationship can be mispriced within one expiration
month. If the March 410 synthetic is 1.00 too cheap, while the June 410 synthetic is
1.50 too cheap, the March/June 410 jelly roll will be .50 too cheap. But this is only in
theory, since to take advantage of the mispricing, a trader would have to be able to carry
the underlying index from March to June expiration. But there is usually no true
underlying available, only reasonable substitutes.
BIASES IN THE INDEX MARKET

Although there can be widespread mispricing of synthetic relationships in an index
option market, especially where early exercise is a possibility and options are subject to
cash settlement, we might assume that this mispricing is random. Sometimes synthetic
markets will be too expensive and sometimes they will be too cheap compared to their
theoretical values. In the real world, however, synthetic markets always seem to be
under pressure. That is, the synthetic market tends to trade at less than theoretical value.
If the synthetic market (the difference between a call price and its companion put price)
is worth 1.00, the actual market price usually seems to be something less than 1.00.
What causes this systematic, downward bias?

Index markets, with their great liquidity, are the most popular of all option markets.
They offer all types of traders—directional, volatility, arbitrage—a chance to make
decisions based on general market conditions rather than on the unique factors which
can affect individual stocks. True or not, most traders believe that the general market is
less subject to manipulation than individual stocks, so that index options markets offer
a more level playing field.

One especially active participant in index markets is the portfolio manager. A
portfolio manager is responsible for going into the market and generating a maximum
return on capital with a minimum amount of risk. Historically, portfolio managers have
achieved this goal in the equity markets by maintaining a portfolio of stocks which the
manager believed would outperform the general market. As the manager identified new
stocks which met this criteria he added them to the portfolio, while at the same time
selling off other stocks in the portfolio which had either met his performance goals or
ceased to perform as expected.

A manager with an equity portfolio might naturally want to protect his holding by
taking advantage of the hedging opportunities in an option market. For example, he
might want to buy puts to protect the stocks in the portfolio, or sell calls to enhance the
stocks’ performance. Until the introduction of index options he had to execute the
hedging strategy for each individual stock within that stock’s option market. If he owned
40 stocks and wanted to execute a uniform hedging strategy for the portfolio, the
manager had to go into the individual option markets for the 40 different stocks and
execute each hedging strategy separately. This was not only time consuming, but the
transaction costs tended to reduce the expected benefits of the hedge.

With the introduction of index options, a manager with a broadly based portfolio
realized that his holdings often mimicked an index on which derivative instruments


Stock Index Futures and Options 327
were available. If the manager believed that the characteristics of his portfolio were
sufficiently similar to the index, index options now offered a way of hedging the stocks
in the portfolio without the time consuming and costly process of executing a hedging
strategy in each individual stock.

However, the effect of portfolio hedging strategies on stock index derivatives has
been one-sided. Whereas a professional trader will take either a long or short position
in the underlying instrument, as market conditions dictate, the vast majority of equity
portfolio managers take only long positions in equities. Even if a manager believes a
stock will underperform the market, one rarely hears of a manager selling stock short
(selling stock which he doesn’t own) as part of his investment program. Therefore, a
portfolio manager is almost always trying to hedge a long position in the market. This
means that the manager is either buying protective puts, selling covered calls, or
pursuing some combination of these strategies. The result is that there is constant selling
pressure on calls and constant buying pressure on puts.

This downward bias is also evident in stock index futures markets, where a
portfolio manager can pursue a dynamic hedging strategy, such as portfolio insurance,
by selling futures contracts to protect his equity holdings against adverse market
movement. The effect is the same as in option markets—there is always downward
pressure on the markets.

If there were a sure way to profit from this downward bias in the market,
arbitrageurs would take the opposite position in the underlying index. But we have seen
that executing an exact basket is not always possible. Moreover, when the portfolio
manager protects his long equity position by selling calls, buying puts, or selling futures,
a market maker or arbitrageur ends up taking the opposite position. He is long calls,
short puts, or long futures. If he wants to hedge his position with an underlying basket
of stocks, he must sell stocks short. And selling stocks short is never as easy as buying
stocks. While not totally prohibited in the United States, as it is in many markets, traders
who want to sell short are subject to an uptick rule (see Chapter 5). And there is no
guarantee that an uptick will occur in even one stock, let alone several hundred.®
Moreover, most traders are subject to different borrowing and lending rates. Even if a
trader can sell short all the stocks in the basket, the interest earnings from the short
Stock sale may not be the same as the interest cost when stock is purchased.

Given all these factors, the stock index market is not a symmetrical one. Many
More factors seem to result in downward pressure on synthetics and futures than
upward pressure. This does not mean that such markets can never become inflated,
With calls trading for more than expected with respect to puts, or with futures contracts
trading at greater than fair value. But this is by far the exception. In stock index markets
around the world, there tends to be constant downward pressure on derivative
Products.

8. The Chicago Stock Exchange has tried to facilitate the trading of index products by introducing the
Chicago Basket (CMX), a basket of 20 major U.S. stocks which can be traded at one time, and which
is not subject to the uptick rule. Hence, a trader who wants to be short all 20 stocks can sell the basket
without worrying about finding an uptick in each individual stock.


328 ; Chapter 15
isp]
iy

. c
_. ©
ee 8
-~ yen
>< Feeee sssten, 1
® we &
—_= aie)
FS — &
= ee $ _
Lu = 5 $s
oO Se 2 |
= ® ———
2 = ee
oO ae
i 3 3 R 8 b g bs
=
® (%) ANIWEIOA pezipenuuy
he
= }
a
Li


Stock Index Futures and Options 329

Finally, there also tends to be a consistent bias in premium levels in index option
markets. This can be seen in Figure 15-4, a comparison of the 30-day historical volatility
of the OEX with the OEX implied volatility index from 1989 to 1992.9 Note that the
implied volatility is almost always greater than the historical volatility. If one believes
that the traditional theoretical pricing models are reasonably accurate, it is clear that
those who purchase index options are consistently overpaying for them.

While a professional trader would not expect to be very successful if he consistently
paid more for options than their theoretical values, such an approach is not necessarily
unreasonable for a hedger. If one thinks of options as insurance protection, there are
definite benefits that go with owning options. In particular the owner of an option has
limited risk with unlimited profit potential. Regardless of theoretical value, these are
benefits for which hedgers are very often willing to pay an extra amount. To see why,
consider a homeowner who buys insurance to protect his family. Since the insurance
company is in business to make a profit, the homeowner knows that the premiums being
charged are more than the policy’s theoretical value. Nonetheless, the homeowner is
willing to pay the extra premium for the privilege of knowing his family is protected
against calamity. In the same way, a portfolio manager who believes that his selection
of stocks will outperform the market may be willing to pay something more than
theoretical value to protect the value of the portfolio when the market moves against
him. If he believes that his portfolio will consistently appreciate by more than the cost
of the options, he may be willing to overpay since the options will protect him, while
at the same time leaving him ahead in the long run.

9. The OEX volatility index (VIX), disseminated by the Chicago Board Options Exchange, represents the
implied volatility of a theoretical at-the-money OEX option with 30 days remaining to expiration.


S& 16
e
