Option Arbitrage 215

Suppose an underlying contract is trading at 102.00 and we want to take a long
position in the market. We can simply go into the underlying market and buy the
contract at 102.00. But we now have an additional choice. We can take a long synthetic
position by purchasing a June call and selling a June put at the same exercise price.
Which of these strategies is best? As with any option strategy, the decision depends on
the prices of the options in the marketplace. Suppose the June 100 call is trading at 5.00
and the June 100 put is trading at 3.00. If we buy the June 100 call for 5.00 and sell
the June 100 put for 3.00, we will show an immediate debit of 2.00. If at expiration the
underlying contract is at 110.00, we will show a credit of 10.00 when we exercise our
June 100 call, for a total profit of 8.00. If we ignore interest considerations, this is
identical to the profit we would have realized had we instead bought the underlying
contract at 102.00. This is shown in Figure 11-1.

Suppose the underlying contract is still trading at 102.00, but now the June 100
call is trading at 4.90 and the June 100 put is trading at 3.05. If we take a synthetic long
underlying position by purchasing the June 100 call and selling the June 100 put, we
will show a debit of 1.85. Now if the underlying contract is at 110.00 at expiration we
will show a total profit of 8.15 (the debit of 1.85 from the option trades, plus the
10-point credit when we exercise the 100 call}. This is .15 better than we would do by
taking a long position in the underlying contract at 102.00.

As long as the price of the June 100 call is exactly two points greater than the price
of the June 100 put, the profit or loss resulting from a synthetic position will be identical
Figure 11-1

20
7 buy a 100 call at 5.00 and sell a 100 put at 3.00
15 or
buy an underlying contract at 102.00
— eA

5 “

g sell a 100 put at 3.00 —~ a aaa _
~ a ia te buy a 100 call at 5.00
5) <——

10 a | |

“15

-20

80 85 90 95 100 105 110 115 120
Underlying Price


216 Chapter 11
to an actual position taken in the underlying contract at a price of 102.00. The difference
between the call and put price is often referred to as the synthetic market. In the absence
of any interest or dividend considerations, the value of the synthetic market can be
expressed as:
call price — put price = underlying price — exercise price

If this equality holds, there is no difference between taking a position in the underlying
market, or taking an equivalent synthetic position in the option market. With the June
100 call at 5.00 and the June 100 put at 3.00, we can write:

5.00 - 3.00 = 102.00 — 100.00

2.00 = 2.00
There is no difference between the synthetic and its real equivalent. |
With the June 100 call at 4.90 and the June 100 put at 3.05, we can write:
4.95 — 3.05 # 102.00 — 100.00
: 1.90 # 2.00 HO

Here the synthetic side is cheaper, and we therefore prefer to take a long underlying
position synthetically by purchasing the call and selling the put.

Now suppose the price of the June 100 call is 5.15 and the price of the June 100
put is 2.90, with the underlying contract still trading at 102.00. We have:

5.15 — 2.90 # 102.00 — 100.00
2.25 # 2.00
Now the real side is cheaper, so we prefer to take a long position by purchasing the
actual underlying contract. On the other hand, if we want to take a short underlying
position, we will prefer to sell the underlying contract synthetically by selling the call
and purchasing the put. If we do this, we are selling a contract which is only worth 2.00
for 2.25.

The reader may have noted that the synthetic and real markets will be the same
when the time value of the call and the time value of the put are identical. In our
example, the synthetic and real markets are identical when the June 100 call and the
June 100 put both have the same amount of time value. If this is not true, there is always
a synthetic position which is either too cheap or too expensive with respect to its real
equivalent.

The three-sided relationship between a call, a put, and its underlying contract
means that we can always express the value of any one of these contracts in terms of
the other two:

underlying price = call price — put price + exercise price
call price = underlying price + put price — exercise price
put price = call price — underlying price + exercise price
This three-sided relationship is sometimes referred to as put-call parity.


Option Arbitrage 217
CONVERSIONS AND REVERSALS

If we take a synthetic long or short underlying position, our primary concern, as with

an actual underlying position, is the direction of the market. If the market moves in our

favor, we expect to show a profit; if it moves against us, we expect to show a loss. If we

execute the synthetic at favorable prices we may gain more or lose less, but it is still

primarily the direction of the market in which we are interested.

Suppose, as before, the underlying contract is trading at 102.00, the June 100 call
is trading at 5.10, and the June 100 put is trading at 2.85. The synthetic market should
be 2.00 (underlying price less the exercise price}, but is actually 2.25. If we wanted to
take a short position in the underlying market, we would certainly prefer to do so
synthetically (sell the call, buy the put}. Suppose we are not interested in taking a
directional position. Is there any way we can profit from the difference in price between
the real and synthetic markets?

When a trader identifies two contracts which are essentially the same but which
are trading at different prices, the natural course is to execute an arbitrage by purchasing
the cheaper contract and selling the more expensive. Since the synthetic position and
its real equivalent are essentially the same, and since they are trading at different prices
(2.25 vs. 2.00), an option trader might try to purchase the cheaper contract (the
underlying contract) and sell the more expensive (the synthetic equivalent). That is, he
might try to purchase the underlying contract for 102.00, and simultaneously sell the
call for 5.10 and buy the put for 2.85. The cash flows from these transactions are:

Transaction Cash flow
underlying purchase ~102.00 7
Call sale +5.10
put purchase . -2.85
exercise or assignment (at 100) at expiration +100.00
total +.25

No matter what happens in the underlying market, the underlying position will do
exactly .25 better than the synthetic position. The entire position will therefore show a
profit of .25, regardless of movement in the underlying market. This is shown in Figure
11-2.

The foregoing position, where the purchase of an underlying contract is offset by
the sale of a synthetic position, is known as a conversion. The opposite position, where
the sale of an underlying contract is offset by the purchase of a synthetic position, is
Known as a reverse conversion or, more commonly, a reversal. A reversal would be
profitable if the underlying contract were trading at 102.00, and the difference between
the prices of the June 100 call and June 100 put were less than 2.00. For example, with
the June 100 call at 4.90 and the June 100 put at 3.05, the synthetic price is 1.85. By
purchasing the synthetic at 1.85 (buy the call at 4.90, sell the put at 3.05), and selling
the underlying contract at 102.00, the reverse conversion would lock in a profit of .15.
This is shown in Figure 11-3.


218 Chapter 11
Figure 11-2
3
Vv A
_ short a 100 call at 5.10
2 i long a 100 put at 2.85 a
_ . am“ (synthetic short) - “
combined positions > :
17 (conversion) N. —
9 —a—_ HHH >
ow fé) COT TT ee aa mg
6 o “ NS
Oo A
. a : N long an underlying
-2 — contract at 102.00 —~
Va
39 100 101 102 103 104 105
Underlying Price
Summarizing:
conversion = long underlying + synthetic short underlying
= long underlying + short call + long put
reversal = short underlying + synthetic long underlying
= short underlying + long call + short put
As before, we assume that the call and the put have the same exercise price and
expiration date.

Conversions and reversals are classified as arbitrage strategies because of their
similarity to traditional arbitrage. Typically, an arbitrageur will attempt to simultane
ously buy and sell the same items in different markets to take advantage of price
discrepancies between the two markets. He might, for example, buy gold in New York
for $389 per ounce, and sell it in London for $392 per ounce. The profit margin of $3,
while small, is secure since the risk of a trade in one market is almost immediately offset
by an identical but opposing trade in another market. Unlike a speculator, who usually
hopes to make a large profit on a small number of trades, an arbitrageur hopes to make
a small profit on a large number of trades. An arbitrageur is willing to do much greater
size than the speculator because the risk is much smaller.

Like traditional arbitrages, conversions and reversals involve buying and selling the
same thing in different markets. A conversion involves buying the underlying instru-


Option Arbitrage 219
Figure 11-3

3

2 NN short an underlying wo :

— contract at 102.00 a
NN -_. “
1 combined position “ . a
(reversal) a a

OQ SE —
g a NN.

-1 ; a NN

Pa a. long a 100 call at 4.90 oN
a “ “ short a 100 put at 3.05 ~,
2 vo (synthetic long) NN
-3
99 100 101 102 103 104 105
Underlying Price

ment, whether a stock or commodity, in the underlying market, and selling the
underlying instrument, synthetically, in the option market. A reversal involves selling
the underlying instrument in the underlying market, and buying the underlying instru-
ment, synthetically, in the option market. The profitability of these strategies is deter-
mined by the relationship between the synthetic price and the actual underlying price.
Synthetic positions are often used to execute conversions and reversals, so traders
sometimes refer to the synthetic market (the difference between the call price and put
price) as the conversion/reversal market.

All experienced traders are familiar with the price relationship between a synthetic
position and its underlying contract, so that any imbalance in the conversion/reversal
market is likely to be short-lived. If the synthetic is overpriced, all traders will want to
execute a conversion (buy the underlying, sell the call, buy the put). If the synthetic is
underpriced, all traders will want to execute a reversal (sell the underlying, buy the call,
sell the put). Such activity, where everyone is attempting to do the same thing, will
quickly force the synthetic market back to equilibrium. Indeed, imbalances in the
conversion/reversal market are usually small and rarely last for more than a few
seconds. When imbalances do exist, an option trader is usually willing to execute
conversions and reversals in very large size because of the low risk associated with such
Strategies.


220 Chapter 1 1
We initially broke down a synthetic position into its component cash flows,

enabling us to identify the basic relationship between a synthetic and its underlying
instrument:

call price — put price = underlying price — exercise price
However, when and how the component cash flows occur can alter this relationship.
Since there can be different settlement procedures associated with different underlying
instruments as well as with options, in order to calculate the exact value of a synthetic
position we need to consider how these settlement procedures affect the basic synthetic
relationship.

Futures Option Markets

If the cash flow resulting from an option trade and a trade in the underlying instrument
is identical, the synthetic relationship is simply:

call price — put price = underlying price — exercise price
This will be true if interest rates are zero, or in futures markets where both the
underlying contract and options on that contract are subject to futures-type settlement.
In the latter case there is no interest component because no cash changes hands when
either the futures contract or the options on that contract are traded. This is currently
the procedure on many non-U.S. exchanges.

In futures markets, where options are subject to stock-type (cash) settlement, while
no cash will change hands when the futures contract is traded, there will be an
exchange of cash when options are traded. The interest considerations on the credit or
debit will therefore have to be taken into consideration when calculating the value of a
synthetic position.

Using our earlier example, with the June futures contract at 102.00, the June 100
call at 5.00, and the June 100 put at 3.00, we have:

call price — put price = underlying price — exercise price
5.00 - 3.00 = 102.00 - 100.00
2.00 = 2.00

At these prices there does not appear to be any profit opportunity from either a
conversion or reversal. If we do either of these strategies, the credit and debits from the
two sides of the equation exactly offset each other.

Suppose, however, that we decide to do a reversal by selling the underlying futures
contract for two points (underlying price minus exercise price) and buying the synthetic
for two points (call price minus put price}. Suppose also that the options are subject to
stock-type (cash) settlement, as is generally true in U.S. futures markets. We will lay out
2.00 on the option trades, and we will not get this money back until expiration when
we will buy the underlying futures contract, which we originally sold at 102, for 100.
If interest rates are currently 8% per annum, and there are three months remaining to
expiration, there will be a 2% carrying cost on the two-point debit resulting from the
option trades. Based on the simple synthetic relationship, we expected to break even on


Option Arbitrage 221
the conversion. In fact we will end up losing 2% x 2.00, or .04, because of the cost of
carrying the debit to expiration. If we really want to break even, we will have to find
some way to offset this interest cost of .04. We might, for example, purchase the call
for .04 less (4.96), or sell the put for .04 more (3.04), or sell the futures contract for .04
more {102.04}. Or we might use a combination of these three transactions, for example
by purchasing the call for 4.98, selling the put for 3.01, and selling the futures contract
for 102.01. The result is a savings of .04, an amount equal to the carrying cost on the
debit resulting from the option trades.

Assuming that all options are European (no early exercise permitted), we can now
express the synthetic relationship in futures markets where the options are settle in cash
as follows:

call price — put price = futures price — exercise price — carrying costs
where the carrying costs are calculated on either the difference between the futures
price and the exercise price, or the difference between the call price and put price, both
of which will be approximately the same. In our example, if the call is trading for 4.98,
the put for 3.01, and the futures contract for 102.01, the synthetic market is exactly
balanced since:
4.98 — 3.01 = 102.01 - 100.00 - .04
1.97 = 1.97

Using put-call parity, we can always calculate a call, put, or underlying futures price
when we know the prices of any two of the other contracts. For example, with a June
futures contract at 102.00, and the June 100 put at 2.75, we have:

call price = futures price — exercise price + put price — carrying costs
= 102.00 - 100.00 + 2.75 — .04
= 4,71
With the June 100 call at 5.35 and the June futures contract at 101.90, we have:
put price = call price + exercise price — futures price + carrying costs
= 5.35 + 100.00 — 101.90 + .04
= 3.49
Finally, with the June 100 call at 3.25 and the June 100 put at 1.25, we have:
futures price = call price— putprice + exercise price + carrying costs
= 3,25-1.25+ 100.00+ .04
= 102.04
Stock Option Markets
Consider a stock trading at 103, with a June 100 call trading at six and a June 100 put
trading at three. If there are no interest or dividend considerations, the synthetic market
seems to be balanced since:


222 Chapter 11
call price — put price = stock price — exercise price
6-3= 103-100
3=3

Suppose we decide to do a conversion by purchasing the stock for 103 and selling
the synthetic for three points (call price minus put price). We will lay out 103 for the
stock, take in six for the call, and lay out three for the put. These trades will create a
total debit of 100, a debit which we will have to carry to expiration, at which time we
will sell the stock for 100, either through exercise of the put or assignment of the call.
Since interest rates in the real world are not zero, there will be a cost associated with
carrying this debit. If interest rates are currently 8% per annum, and there are three
months remaining to expiration, there will be a 2% carrying cost on the 100-point debit
resulting from the trades. Based on the simple synthetic relationship, we expected to
break even on the conversion. But in fact we will end up losing 2% x 100, or two points,
because of the cost of carrying the debit to expiration. If we really want to break even,
we will have to find some way to offset this two-point interest cost. We might do this
by selling the call for two points more (8), or by purchasing the put for two points less
(1}, or by purchasing the stock for two points less (101). Or we might use a combination
of these three transactions, for example by selling the call for 7, purchasing the put for
24%, and purchasing the stock for 102'%. The result is a savings of two points, an
amount equal to the carrying cost on the debit resulting from the trades.

Taking into consideration the interest rate component, we can express the syn-
thetic relationship as:

call price — put price = stock price — exercise price + carrying costs
where the carrying costs are calculated on the exercise price.! In our example, if the
call is trading for 7, the put for 2', and the stock for 102'4, the synthetic market is
exactly balanced since:
7-2'4= 1024-10042
4, = 4h

Now suppose that prior to expiration the stock will pay a dividend of 112. When we
did our conversion we purchased stock, so we will receive an extra 1! points when
the dividend is paid. Given this, we can afford to pay up to 1'% points more for the
conversion and still do no worse than break even. We could, for example, sell the call
for 51, or buy the put for four, or buy the stock for 104. Or, as before, we might
combine these three trades by selling the call for six, buying the put for 314, and buying
the stock for 1031/4.

Assuming that all options are European (no early exercise permitted), and taking
into consideration both interest rates and dividends, we can now express the full value
of the synthetic relationship in the stock option market as:

1. The exact value depends on the discounted price, or present value, of the exercise price. For a more
detailed explanation, see Appendix B.


Option Arbitrage 223
call price — put price = stock price — exercise price + carrying costs — dividends
where the carrying costs are calculated on the exercise price and the dividends are those

expected prior to expiration.

Using put-call parity, we can always calculate a call, put, or underlying stock price
when we know the prices of any two of the other contracts. For example, with the stock
at 102 and the June 100 put at 314, we have:

call price = stock price — exercise price + put price + carrying costs — dividends
= 102-100+34+2-1%
= 5%
With the June 100 call at 614 and the stock at 1011/4, we have:
put price = call price + exercise price — stock price — carrying costs + dividends
= 614+100-101%4-24+1%
= 4%
Finally, with the June 100 call at 7 and the June 100 put at 134, we have:
stock price = call price — put price + exercise price — carrying costs + dividends
= 7-1%4+100-2+1%
= 104%
ARBITRAGE RISK
New option traders are often instructed to go into the market and concentrate on
executing conversions and reversals because these strategies are riskless. Beware: 7here
are no riskless strategies. There are only strategies with greater or lesser risk. The risks
of doing conversions or reversals may not be immediately apparent, but they exist
nonetheless.
Interest Rate Risk
Whenever there is a cash flow associated with a trade, the value of the trade depends
on the interest which can be earned on a credit or which must be paid to carry a debit
over the life of the trade. This is a function of interest rates, and since interest rates may
not be constant, the interest considerations can change over time. If part of the expected
profit from a trade depends on our earning 8% ona credit balance, a reduction in interest
rates to 6% will certainly reduce our profit, and might even result in a loss. If part of the
expected profit from a trade depends on our paying 7% on a debit balance, an increase
in interest rates to 10% will likewise reduce our profit. In practice, large changes in
interest rates over the limited life of most options? are the exception rather than the
2. Weare referring here primarily to exchange traded options with expirations up to approximately nine
months. Long-term options with expirations of up to several years will obviously be much more
sensitive to changes in interest rates.


224 Chapter 11
rule. For this reason the interest rate risk associated with conversions and reversals is
relatively small.

Note also that synthetic strategies in the stock option market are much more
sensitive to interest rates than the same Strategies in the futures option market. A stock
option conversion or reversal includes the cash flow from the underlying stock, while a
similar trade in the futures option market includes no such cash flow. The cash flow
from a stock trade is always greater than the cash flow from an option trade since the
price of stock is always greater than the price of the options.

Execution Risk
Since no market participant wants to give away money, a trader is unlikely to be offered
a profitable conversion or reversal all at one time. Consequently, he will have to execute
one or two legs of the strategy, and hope to be able to execute the final leg(s) at a later
time. He may, for example, initially purchase the underlying contract and puts, and later
hope to complete the conversion by selling calls. However, if call prices begin to fall, he
may never be able to profitably complete the conversion. Even a professional trader on
an exchange, who would seem to be ina good position to know the prices of all three
contracts, can be fooled. He may purchase a call and sell a put (synthetic long
underlying) at what he thinks are good prices. However, when he tries to sell the
underlying contract to complete the reversal, he may find that the price is much lower
than what he thought it was. Anytime a strategy is executed one leg at a time, there is
always the risk of an adverse change in prices before the strategy can be completed.
Pin Risk

When we introduced the concept of a synthetic position, we assumed that at expiration
either the underlying market would be above the exercise price, in which case any call
would be exercised, or below the exercise price, in which case any put would be
exercised. But what will happen if the underlying market is exactly equal, or pinned,
to the exercise price at the moment of expiration?

Suppose a trader has executed a June 100 conversion: he is short a June 100 call,
long a June 100 put, and long the underlying contract. If the underlying market is above
or below 100 at expiration, there is no problem. He will either be assigned on the call
or will exercise the put. In either case he will offset his long underlying position so that
he will have no market position on the day following expiration.

Now suppose that at the moment of expiration the underlying market is right at
100. The trader would like to be rid of his underlying position. If he doesn’t get assigned
on the call, he plans to exercise his put; if he does get assigned on the call, he will let
the put expire worthless. In order to make a decision, he must know whether the call
will be exercised. Unfortunately, he won’t know this until the day after expiration,
when he either does or does not receive an assignment notice. But then it will be too
late because the call will have expired.

It may seem that an option which is exactly at-the-money at expiration will never
be exercised since, in theory, it has no value. In fact many at-the-money options do get
exercised. Even though such an option has no theoretical value, it does have some


Option Arbitrage 225
practical value. For example, suppose the owner ofa call which is exactly at-the-money
at expiration wants to take a long position in the underlying contract. He has two
choices. He can either exercise the call or buy the underlying contract. Since most
exchanges where options are traded include the right of exercise in the original
transaction cost, it is almost always cheaper to exercise the call. Even if there is a charge
for exercise, it will be less than the cost of trading the underlying contract. Anyone
owning an at-the-money option, and choosing to take a long or short position at
expiration, will find that it is cheaper to exercise the option than buy or sell the
underlying contract.

Clearly, the trader who is short an at-the-money option at expiration has a problem.
What can he do?

One course might be to guess whether the trader will be assigned. If the market
appears to be strong on the last trading day, the trader might assume that it will continue
higher on the day following expiration. If the person who holds the call sees the situation
similarly, it is logical to assume that the call will be exercised. Hence, the trader will
choose not to exercise the put. Unfortunately, if the trader is wrong, and he does not
get assigned on the call, he will find himself with a long underlying position which he
would rather not have. Conversely, if the market appears to be weak on the last trading
day, the trader might make the assumption that he will not be assigned on the call. He
will therefore choose to exercise the put. But again, if he is wrong and does get an
assignment notice, he will find himself with an unwanted short underlying position on
the day following expiration.

The risk of a wrong guess can be further compounded by the fact that conversions
and reversals, because of their low risk, are usually done in large size. If the trader
guesses wrong, he may find himself naked long or short not one, but several hundred
underlying contracts.

There can be no certain solution to the problem of pin risk. With many, perhaps
thousands, of open contracts outstanding, some at-the-money options will be exercised
and some won't. If the trader lets the position go to expiration and relies on luck, he is
at the mercy of the fates, and that is a position which an intelligent option trader prefers
to avoid. The practical solution is to avoid carrying conversions and reversals to
expiration when there is a real possibility of expiration right at the exercise price. If the
trader has a large number of June 100 conversions or reversals, and expiration is
approaching with the underlying market close to 100, the sensible course is to reduce
the pin risk by reducing the size of the position. If the trader doesn’t reduce the size, he
may find that he is under considerable pressure to get out of a large number of risky
positions at the last moment.

Sometimes even a careful trader will find that he has some at-the-money conver-
sions or reversals outstanding as expiration approaches. One way to eliminate the pin
risk which still exists is to liquidate the position at the prevailing market prices.
Unfortunately, this is likely to be a losing proposition since the trader will be forced to
trade each contract at an unfavorable price, either buying at the offer or selling at the
bid. Fortunately, it is often possible to trade out of such a position all at once at a fair
price.


226 Chapter [1

Since conversions and reversals are common strategies in all option markets, a
trader who has an at-the-money conversion and is worried about pin risk can be fairly
certain that there are also traders in the market who have at-the-money reversals and
are also worried about pin risk. If the trader with the conversion could find a trader with
a reversal and cross positions with him, both traders would eliminate the pin risk
associated with their positions. This is why, on option exchanges, one often finds traders
looking for other traders who want to trade conversions or reversals at even money.
This simply means that a trader wants to trade out of his position at a price which is fair
to everyone involved, so that everyone can avoid the problem of pin risk. Whatever
profit a trader expected to make from the conversion or reversal presumably resulted
from the initial trade, not from the closing trade.

Certain options, such as stock indices and Eurodollars, are settled at expiration in
cash rather than with the delivery of an actual underlying contract. When such an
option expires, the amount of cash which flows into or out of a trader’s account is simply
the amount by which the option is in-the-money, i.e., the difference between the
underlying price and the option’s exercise price. There is no pin risk associated with
options which settle in this manner because no underlying position results from exercise
or assignment.

Interest rate risk, execution risk, and pin risk are common to all markets, regardless
of the underlying contract. There are, however, certain risks which are unique to a
market depending on the characteristics of the underlying market.

Settlement Risk in the Futures Market
Let’s go back to our original conversion where a trader is short a June 100 call, long a
June 100 put, and long an underlying contract. Suppose the underlying contract is a
June futures contract which is trading at 102.00. If there are three months remaining
to June expiration, interest rates are 8%, and all options are subject to stock-type (cash)
settlement, the value of the June 100 synthetic market (the difference between the June
100 call and the June 100 put) is:
futures price — exercise price — carry on 2 points for 3 months =
102 - 100 -(2 x 3/12 x 8%) = 1.96

Suppose a trader is able to sell a June 100 call for 5.00, buy a June 100 put for 3.00,
and sell a June futures contract for 102.00. If interest rates do not change, and assuming
there will not be a problem with pin risk, at expiration the trader should realize a profit
of .04, since he has done the June 100 conversion at .04 better than its value.

Suppose that shortly after the trader initiates this conversion, the underlying June
futures contract falls to 98.00. The synthetic (short) side of the position will now show
a profit of four points: the short call and long put together will appreciate by four points.
But because the options are settled like stock, the profit on the synthetic side will only
be a paper profit, and will not be fully realized until expiration. On the other hand, the
trader is also long a June futures contract, and this contract, since it is subject to
futures-type settlement, will result in an immediate four point debit when the market
drops four points. To cover this four point debit, the trader will either have to borrow


Option Arbitrage 227
the money or take the money out of an existing, interest-bearing account. In either case
there will be a loss in interest, and this interest loss will not be offset by the paper profit
from the option position. If the loss in interest is great enough, it may more than offset
the profit of .04 which the trader originally expected from the position. And in the most
extreme case, where the trader does not have access to the funds required to feed the
futures position, the trader may be forced to liquidate the position. Needless to say,
forced liquidations are never profitable.

Of course, this works both ways. A rise in the price of the underlying futures
contract to 106.00 will result in a four point loss to the synthetic side: the short call and
long put together will decline by four points. But the loss on the synthetic side will only
be a paper loss, and will not be fully realized until expiration. On the other hand, the
rise in the futures contract will result in an immediate cash credit, a credit on which the
trader can earn interest. This interest will increase his potential profit beyond the
original expected profit of .04.

Most futures option traders think of conversions and reversals as being delta
neutral, but in fact this is not necessarily true. With the underlying futures contract at
102, the deltas in our example might be:

Option Position Delta Position

short June 100 call ~60

long June 100 put ~38

long June futures contact +100

total +2
The two extra deltas reflect the fact that the trader would prefer the market to rise rather
than fall, so that cash will flow into his account from the futures position. The interest
from this cash flow can represent an unexpected profit or loss, in the case of a decline
in the futures price.

Two deltas are really no risk, except when we remember that conversions and
reversals, because of their low risk, are often done in very large size. A trader who
executes 500 conversions has a risk delta equal to 500 x +2 = +1000. This is the same
as being naked long 10 futures contracts. The risk comes from the interest that can be
earned on any cash credit, or which must be paid on any cash debit, resulting from
movement in the underlying futures contract.

The amount by which the delta of a synthetic futures position will differ from 100
depends on the interest risk associated with the position. This in turn depends on two
factors: the general level of interest rates and the amount of time remaining to
expiration. The higher the interest rate and the more time remaining to expiration, the
greater the risk. The lower the interest rate and the less time remaining to expiration,
the less the risk. A 10% interest rate with nine months to expiration represents a much
greater risk than a 4% interest rate with one month remaining to expiration. In the
former case, the deltas of a synthetic position may add up to 94, while in the latter case
the deltas may add up to 99.

Note that there is no settlement risk when both contracts are subject to the same
settlement procedure. If all contracts are subject to stock-type settlement, no cash flow


228 Chapter 11
results from fluctuations in the prices of the contracts prior to expiration. If all contracts
are subject to futures-type settlement, any credit or debit resulting from changes in the
price of the underlying futures contract will be offset by an equal but opposite cash flow
from changes in prices of the option contracts.
Dividend Risk in the Stock Market
Consider a stock trading at 102!4, with three months to June expiration, interest rates
at 8%, and a dividend of 1! expected prior to expiration. The value of the June 100
synthetic (the difference between the 100 call and the June 100 put) is:
stock price — exercise price + carry on 100 to expiration — expected dividends =
102% - 100 + (100 x 3/12 x 8%) -114=3

Suppose a trader is able to sell a June 100 call for 744, buy a June 100 put for
4!/, and buy stock for 1021. If interest rates do not change, and assuming there will
not be a problem with pin risk, at expiration the trader should realize a profit of 1%,
since he has done the June 100 conversion at 1/ better than its value.

Since the trader owns the stock, part of his profit comes from the 1!% point
dividend which he expects to receive when the stock goes ex-dividend. If the dividend
changes unexpectedly, it could affect the trader’s eventual profit. If, for example, the
company is doing poorly and decides to cut its dividend in half, to 94, the trader’s
conversion will be worth 9/4 less, and his profit of 44 will turn into a loss of '4. Of course,
if the company is doing well and decides to increase its dividend to two points, the
conversion will be worth '4 more, and the trader’s profit will increase from 1/4 to 3%.
Clearly, the possibility of a change in the expected dividend represents a risk to a
conversion or reversal. Moreover, if multiple dividends are expected over the life of the
strategy, the impact of a change in the company’s dividend policy can be greatly
magnified.

BOXES
As we have seen, a conversion or reversal entails risk because these strategies combine
a synthetic position in options with a position in the underlying contract. The risk arises
because a synthetic position in options and an actual position in the underlying contract
can have different characteristics, either in terms of settlement procedure, as in the
futures option market, or in terms of the dividend payout, as in the stock option market.
How might we eliminate this risk?

One way to eliminate this risk is to eliminate the position in the underlying

contract. Consider a conversion:
short a call
long a put
long an underlying contract


Option Arbitrage 229
If we want to maintain this position, but would also like to eliminate the risk that goes
with holding an underlying position, we might replace the long underlying position with
something that acts like an underlying contract, but which isn’t an underlying contract.
For example, we might replace the long underlying position with a deeply in-the-money
call. Now our position is:

short a call

long a put

long a deeply in-the-money call

If the deeply in-the-money call has a delta of 100, and therefore acts like a long
underlying contract, the position will have the same characteristics as the conversion.

In the same way, instead of replacing the underlying position with a deeply
in-the-money call, we can sell a deeply in-the-money put:

short a call
long a put
short a deeply in-the-money put
If the deeply in the-money put has a delta of -100, and therefore acts like an underlying
contract, the position will again have the same characteristics as the conversion.

This type of position, where the underlying instrument in a conversion or reversal
is replaced with a deeply in-themoney option, is Known as a three-way. While
eliminating some risks, a three-way is not without its own problems. If a trader sells a
deeply in-the-money option to complete his three-way, he still has the risk of the market
going through the exercise price. Indeed, as the underlying market moves closer and
closer to the exercise price of the deeply in-the-money option, the option will act less
and less like a position in the underlying contract. The combination of contracts will
then act less and less like a true conversion or reversal.

What else acts like an underlying contract but isn’t an underlying contract? A
synthetic underlying position obviously fills the bill. In addition to a three-way, we might
also consider replacing an underlying position in a conversion or reversal with a
synthetic equivalent. For example, our original position might be a 100 conversion:

short a June 100 call
long a June 100 put
long an underlying contract
Suppose we also execute a reversal at 90:
long a June 90 call short a June 100 call
short a June 90 put long a June 100 put
short an underlying contract long an underlying contract
The long and short underlying contracts cancel out, leaving:
long a June 90 call short a June 100 call
short a June 90 put long a June 100 put


230 Chapter 11
We are left with a synthetic long position at the 90 exercise price, and a synthetic short
position at the 100 exercise price. Or we can think of the position as a reversal at one
exercise price, and a conversion at a different exercise price.

This position, known as a 00x, is similar to a conversion or reversal, except that
any risk associated with holding a position in the underlying contract has been
eliminated because the underlying position has been replaced with a synthetic underly-
ing position at a different exercise price. A trader is long (short) the box when he is
synthetically long (short) the lower exercise price and synthetically short (long) the
higher exercise price. The example position is long a June 90/100 box.

At expiration, regardless of the price of the underlying contract, a trader who has
a box will simultaneously buy the underlying contract at one exercise price and sell the
underlying contract at the other exercise price. The value of the box at expiration wil]
therefore be exactly the amount between exercise prices. In our example, at expiration
the 90/100 box will be worth exactly 10 points because the trader will simultaneously
buy the underlying contract at 90 and sell itat 100. If itis worth 10 points at expiration,
how much is it worth today? If the options are subject to stock-type settlement, the value
of the box today will be the value of the box at expiration less carrying costs. If our
10-point box expires in three months with interest rates at 8%, the value today is:

10- (10 x 3/12 x 8%) = 10 — .20 = 9.80

Since a box eliminates the risk associated with carrying a position in the underlying
contract, boxes are even less risky than conversions and reversals, which are themselves
low-risk strategies. When all options are European (there is no risk of early exercise),
and the options are settled in cash rather than through delivery of the underlying
contract (there is no pin risk), the purchase or sale of a box is identical to lending or
borrowing funds over the life of the options. In our example, a trader who sells a
10-point box for 9.80 has essentially borrowed funds from the buyer of the box for three
months at an interest rate of 8%. If a trader were willing to pay a higher rate to borrow
funds, he could sell the box at a lower price, for example 9.70. This corresponds to a
rate over three months of 12%. When no other method is available, a trading firm might
be able to raise needed short-term cash by selling boxes. Since the firm will probably
have to sell the boxes at a price lower than the theoretical value, this will increase the
firm’s borrowing costs. Moreover, if the options can be exercised early, or if there is a
danger of pin risk at expiration, this method of borrowing may not be without its own
risks,

We originally introduced a box as a conversion at one exercise price and a reversal
at a different exercise price. Since the long and short underlying positions cancel out,
we are left with two synthetic underlying positions. The June 90/100 box was written:

long a June 90 call short a June 100 call

short a June 90 put long a June 100 put
The left side of the box is a synthetic long at 90 and the right side is a synthetic short at
100. Instead of dividing the box into right and left sides, we can also divide it into top
and bottom sides. Notice that the top side is a bull vertical call spread (long June 90


Option Arbitrage 231
call/short June 100 call}, while the bottom side is a bear vertical put spread (long June
100 put/short June 90 put). Since a box is a combination of two vertical spreads, the
combined prices of the vertical spreads must add up to the value of the box.
For example, with three months remaining to expiration and interest rates at 8%,
the value of our June 90/100 box is 9.80. Suppose a trader knows that the June 90/100
vertical call spread is trading for six points. Without any additional information, the
trader can estimate the fair market price of for the June 90/100 vertical put spread. He
knows 90/100 box is worth 9.80, and that the value of a call and put vertical spread
must add up to the value of the box. The price of the put spread must therefore be:
9.80 - 6 = 3.80
If the trader believes he can either buy or sell the call vertical spread at six points, and
he is asked for a market in the put spread, he will probably make his market around an
assumed value of 3.80. He might, for example, make a market of 3.50 bid/4.10 ask. If
he is able to buy the put vertical for 3.50, he can then try to buy the call vertical for
6.00. If he is successful, he will have paid a total of 9.50 for a box with a theoretical
value of 9.80. Conversely, if he is able to sell the put vertical for 4.10, he can then try
to sell the call vertical for 6.00. If he is successful, he will have sold a box with a
theoretical value of 9.80 at a price of 10.10.
JELLY ROLLS
Another method of eliminating a position in the underlying contract is to take a synthetic
position in a different expiration month, rather than at a different exercise price as with
a box. For example, suppose we have executed the following reversal:
long a June 100 call
short a June 100 put
short an underlying contract
Suppose we now execute the following conversion: .
short a September 100 call
long a September 100 put
long an underlying contract
If the underlying contract for both June and September is identical, they will cancel out,
leaving us with:
long a June 100 call short a September 100 call
short a June 100 put long a September 100 put
These combined long and short synthetic positions taken at the same exercise prices but
in different expiration months is known as a /elly roll or simply a roll The strategy is
3. This very unscientific sounding term seems to have originated among traders on the Chicago Board
Options Exchange.


232 Chapter 11
most common in the stock option market where the underlying for both months is the
same.

What should be the value ofa roll in the stock option market? In our example, the
sale of the June/September 100 roll, the trader will buy stock at 100 at June expiration
and sell the same stock at 100 at September expiration. The value of the roll is the cost
of holding the stock for the three-month period from June to September. If interest rates
are 8%, the holding costs are:

100 x 3/12 x 8% = 2.00
Therefore, the roll should have a value of two points. Expressed another way, the
difference between the June 100 synthetic (the June 100 call less the June 100 put) and
the September 100 synthetic (the September 100 call less the September 100 put)
should be exactly two points.

Now suppose that the stock pays a quarterly dividend of 3% point. Since the trader
will own the stock for the period from June to September, he will receive the 3% point
dividend. The value of the roll is now the two-point carrying cost less the ¥% point
dividend, or 1%. The full value of the roll is:

jelly roll = longterm synthetic — short-term synthetic
= cost of carry — expected dividends
where the cost of carry is calculated on the exercise price over the period between
expiration months.

In the same way that we evaluated a box as the combination of two vertical spreads,

we can also evaluate a jelly roll as the difference between two time spreads:
long a June 100 call short a September 100 call
short a June 100 put long a September 100 put
This is simply a short June/September 100 call time spread and a long June/September
put time spread. Since the roll is a combination of the sale of a call (put) time spread
and the purchase of put (call) time spread, the values of the call and put times spreads
should differ by exactly the value of the roll. If the roll is worth 11/4, the difference
between the call and put time spreads should also be 11%. If the call time spread is
trading for 3'/, the put time spread should be trading for 2. This is logical when we
realize that we can rewrite the jelly roll in a slightly different form:
jelly roll = long-term synthetic — short-term synthetic
= (long-term call — long-term put) — (short-term call — short-term put)
= (long-term call — short-term call) — (long-term put — short-term put}
= carrying costs — expected dividends
The difference between the call and put time spreads should therefore be equal to the
cost of carry on the exercise price less the expected dividends.


Option Arbitrage 233

Since jelly rolls involve holding stock positions for some period of time, they have
risks similar to those affecting conversions and reversals. If interest rates rise, or the
dividend is cut, a jelly roll will become more valuable. If interest rates fall, or the
dividend is increased, a jelly roll will become less valuable.

Finally, we can create a time box by taking opposing synthetic positions at different
exercise prices and expiration dates:

long a June 90 call short a September 100 call
short a June 90 put long a September 100 put
The value of this position is the combined value of purchasing the June 90/100 box and
selling the June/September 100 jelly roll. If the June 90/100 box is worth 934, and the
June/September 100 jelly roll is worth 11/4, the time box should be worth 8.
USING SYNTHETICS IN VOLATILITY SPREADS
A trader need not restrict himself to using synthetics only in arbitrage strategies. He can
also execute a volatility or directional strategy using a synthetic. Consider the following
situation. Dealing in a futures option market where the underlying March futures
contract is trading very actively at 100.00, a trader wants to execute the following
backspread for a one-point credit:
buy 20 March 105 calls
sell 10 March 100 calls
That is, the amount he expects to receive for the sale of one March 100 call less the
amount he expects to pay for two March 105 calls should equal one point. Suppose the
current market in these options is:
Option Bid/ Ask
March 100 call 2.70/2.90
March 105 call 85/.95
If the trader were able sell the March 100 calls at the ask price of 2.90, he would be
willing to pay the ask price of .95 for the March 105 calls, since 2.90 — (2 x .95) = 1.00.
In the same way, if he were able to buy the March 105 calls at the bid price of .85, he
would be willing to sell the March 100 calls at the bid price of 2.70, since 2.70 — (2 x
85) = 1.00.

Suppose that an offer comes into the marketplace to sell March 105 cails at .85.
The trader immediately buys these calls and is about to offer the March 100 calls at
2.70, when suddenly a bid of 2.80 is made for March 100 puts. Does this affect what
the trader might do?

Since the new bid is for the March 100 put, and the trader is interested in selling
the March 100 call, it may seem that the put bid will have no affect on his strategy. But
recall the synthetic relationship:

synthetic short call = short put + short underlying


234 Chapter | I
In the futures market, the value of the call is:
call price = put price + futures price — exercise price — carrying costs
If the underlying March futures contract is trading at 100, there is no carrying cost
associated with a March 100 synthetic because the difference between the futures price
and exercise price is zero. Therefore:
March 100 call = March 100 put + 100- 100-0
March 100 call = March 100 put
In other words, if the trader believes he can trade the March futures contract at 100,
then the prices of the March 100 call and put ought to be identical. He originally
intended to sell the March 100 call at 2.70 to complete his backspread. He is now given
the chance to sell the March 100 call, synthetically, at 2.80. If he sells the March 100
put at 2.80, and simultaneously sells the March futures contract at 100.00, he has
effectively sold the March 100 call at 2.80, which is .10 better than he originally
intended.

Whenever a trader is consideringa strategy, he ought to always ask himself whether
he can do better by executing some part of his strategy synthetically. Usually he won’t
be able to because synthetic relationships tend to be very efficient. But every now and
then the trader will find that the synthetic position is slightly more favorable. Over a
career of trading even small savings can add up.

Using synthetic equivalents, we can also rewrite some volatility spreads in more
familiar terms. For example, we said that call and put butterflies with the same exercise
prices are identical. Suppose we take a typical call butterfly and rewrite it in terms of its
synthetic equivalents:

Contract Synthetic Equivalent
long 1 March 95 call long 1 March 95 put/long an underlying contract
short 2 March 100 calls short 2 March 100 puts/short 2 underlying contracts
long 1 March 105 call long 1 March 105 put/long an underlying contract
Since the long and short underlying contracts in our synthetic equivalent cancel out, we
are left with a put butterfly:
long 1 March 95 put
short 2 March 100 puts
long 1 March 105 put
Using synthetic equivalents, we can also express the following strategy in a more
familiar form:
long 2 March 100 calls
short an underlying contract
This is simply a long straddle, since we can take one of the March 100 calls and rewrite
it synthetically:
long March 100 call = long March 100 put + long underlying contract


Option Arbitrage 235
Jeaving: *
long 1 March 100 call
short an underlying contract
long 1 March 100 put
long an underlying contract
Since the tong and short underlying contracts cancel out, we are left with a typical long
straddle: f
long 1 March 100 call
long 1 March 100 put
TRADING WITHOUT THEORETICAL VALUES
Synthetic relationships can often enable a trader to make logical trading decisions
without the aid of values generated by a theoretical pricing model. Usually all that is
required is an ability to calculate the carrying cost on a position and, in the case of stocks,
to determine the dividend payout.

While a trader can’t always be as certain of a profit as he is with arbitrage strategies
such as conversions, reversals, boxes, and jelly rolls, there are many logical relationships
between options and underlying contracts, or between options and other options, which
enable a trader to identify potentially profitable trading strategies without the use of a
theoretical pricing model.

Consider the following option prices with the underlying price at 101.50:

95 call 100 call 105 call
8.00 4.80 1.60
Is there anything wrong with these prices?

If the trader purchases one 95 call for 8.00, sells two 100 calls at 4.80, and
purchases one 105 call for 1.60, he has bought the 95/100/105 butterfly for zero since:
(2 x 4.80) — (8.00 + 1.60) = 9.60 - 9.60 = 0
Since a butterfly can never be worth less than zero at expiration, and in this case might
be worth as much as five points, the purchase of this butterfly represents a riskless

trading opportunity.

Another way of reaching the same conclusion is to realize that a butterfly is made
up of two consecutive vertical spreads. In our example, the purchase of the
95/100/105 butterfly consists or purchasing the 95/100 vertical call spread and selling
the 100/105 vertical call spread. We know that as the market rises, a vertical call spread
goes more deeply into-the-money and becomes more valuable. Therefore, as long as
there is an equal amount between exercise prices, a vertical call spread with lower
exercise prices will always be more valuable than a vertical call spread with higher
exercise prices. The opposite is true of vertical put spreads. Those with higher exercise
prices are always more valuable than those with lower exercise prices. If two vertical
spreads violate this relationship, a trader can take advantage of the situation by


236 Chapter I 1
purchasing the spread which ought to be more valuable, and selling the spread which
ought to be less valuable. In our example, the vertical call spreads are:
95/100 spread = 800-480 = 3.20
100/105 spread = 480-1.60 = 3.20
While both spreads are trading at the same price, the 95/100 spread is intuitively more
valuable than the 100/105 spread. Consequently, a trader will try to purchase the
95/100 spread and sell the 100/105 spread. If he succeeds, he will have purchased the
butterfly for zero. While there is no guarantee that this will be profitable (the underlying
market could finish below 95 or above 105), the strategy still makes sense because there
is no risk associated with it.
Consider a different type of relationship:
Underlying price = 99.75 Interest rate = 0
95 100 105
calls: 6.85 3.70 1.10
puts: 2.10 3.95 6.35
First, we might check to make sure that all the synthetic relationships balance. Since
they do, there is no profit opportunity there. Next, we might check the butterflies. Both
the call and put butterflies are trading for .55. This might or might not be a reasonable
price; without a theoretical pricing model it would be difficult to say. But at least the
butterflies are trading for some positive number, so it is not immediately apparent that
they represent a good trading opportunity. Is there any other logical relationship that
might be violated?
Look at the prices of the straddles:
95 100 105
call + put: 8.95 7.65 7.45
We know that a straddle becomes more valuable as the underlying price moves
away from the exercise price, resulting in one side of the straddle, either the call or put,
going more deeply into-the money. With the underlying price at 99.75, the 95 straddle
should be more valuable than the 100 straddle, and this is reflected in the respective
prices of 8.95 and 7.65. The 105 straddle, being further away from 99.75, should also
be more valuable than the 100 straddle. But here the prices do not reflect the additional
value. The 105 straddle is .30 cheaper than the 100 straddle. Even though we don’t
know the theoretical value of either the 100 or 105 straddle, we do know that the 105
straddle is too cheap with respect to the 100 straddle. Therefore, if given the opportu-
nity, a trader would attempt to purchase the 105 straddle at 7.45 and sell the 100
straddle at 7.65. There is no guarantee that this strategy will be profitable. The
underlying contract could finish above 105, in which case the 100 straddle will be
worth five points more than the 105 straddle. But if we assume that movement is
random, then the sale of the 100 straddle and the purchase of the 105 straddle puts the
laws of probability heavily on the trader’s side.


Option Arbitrage 237

Finally, consider this scenario:

Underlying price = 100.75 Interest rate = 0
95 100 105
March calls: 7.50 3.85 2.35
June calls: 9.65 5.70 3.30
Is there any apparent mispricing here?

First, we might look at the butterflies. The March butterfly is trading for (7.50 +
2.35) — (2 x 3.85) = 2.15. The June butterfly is trading for (9.65 + 3.30) — (2 x 5.70)
= 1.55. Since both butterflies are trading for some positive amount, it isn’t immediately
clear that we should buy or sell either one? What about the prices of the butterflies with
respect to each other? Should the June butterfly, at 1.55, be less expensive than the
March butterfly, at 2.15? It may seem that the June butterfly, with more time to
expiration, ought to be more expensive. In option evaluation we usually associate more
time with greater value. But if the market remains at 100.75, the price of the butterfly
will expand towards 4.25 as time passes. Hence, it is logical that the March butterfly is
more valuable than the June butterfly.

Is there any other relationship we might consider? When we see options with
different expiration dates, time spreads certainly come to mind.

95 100 105
June call less March call: 2.15 1.85 95
Is there anything wrong with these prices?

We know that a time spread maintains its greatest value with the underlying
contract at the exercise price. The 100 time spread, being more at-the-money, is trading
for more than the 105 time spread, as one would expect. The 100 time spread should
also be more valuable than the 95 time spread. Here the 95 time spread is trading at a
greater price, and, again, if we assume random movement in the underlying contract,
this is clearly not logical. Without a theoretical pricing model, we can’t be sure what
each of these spreads is worth. But we do know that the 95 call time spread is too
expensive with respect to the 100 call time spread. If we sell the former and buy the
latter we can’t be certain of a profit, but we do have the laws of probability on our side.

Note that in each of these examples we made an important assumption:

Regardless of the exact theoretical value, there ought to be a uniform
progression of both individual option prices and spread prices in the
marketplace. If this uniform progression is violated, a trader can take
advantage of the situation by purchasing the option or spread which is
relatively cheap and selling the option or spread which ts relatively
expensive.

While the great majority of option traders work with theoretical values, a good
habit for the new trader is to quickly check the relationship of option prices and spreads
in the market to ensure that there are no obvious mispricings. The trader can start with


238 Chapter 1 1
conversions and reversals, then look at vertical spreads and butterflies, and finally
consider straddles and time spreads. Usually there will not be any obvious mispricing.
But if there is, the trader can exploit the situation by purchasing the cheap side of the
relationship and selling the expensive.

Two evaluation tables, demonstrating typical progressions of option prices and
spreads in a stock option and futures option market, are shown in Figures 11-4and 11-5.


Option Arbitrage 239
* * * 2)
lo Yommts) + co)
goa eo A iB © Sie
a bol 5 od ™ a
a
on Ww wo @
wo oO on &
2 _™ E
+ = ©} a
on ro) oo o o =e
- Sol
2-= & t= AD Or -~ Inu &
bl ol > bl oc
o
on +t © a
mo Oo Tt Oo c
> L 3 cS
o = &- Ss
ot 2 SoM +t wt wo oO i 2 2
o-9 ar Ee wn a @
~ NO rou] +O wo au] =
- bl bl bol Cad)
a
lo or a
Wm oO Om =
- m= ON
°
»w 2 on oO oo - 0 3 oj
ome oO ow Wm m © Ger
-~ 7 oO °o on + Nn >.
= = =o
Oo —
of
a © oO + £5
1 © row 5
A A A a Se
S oO oO fF NN t+ lo A ~ oD
Sao SOQ OF Qo on 23
rot fon) oD WwW + or Eo
_ os3
“3
On On ho
o © © 2%
or N = =o
om se) ln Ww No V9)
1 So re 8A i a oS a?
On a = —- 4 w N 2 o
3 §
+r oOo lo Ww
ee vO 33
oO oO - oO
— Ln
ro) oe
ih wt h- or Oo > wow oO on o ”
La gr 2 woe +t DH ro © ® of
oO < ro o wb i iv] 20
© © - - > - rab)
o> 20 2° =
NO m oO Q D - 2
rT + iS) 53
e .
= wth ter 2° nx oO oO ae
Ses ow OM Or %@Q28 2 N © os
5 or ~ o-- oO N had
wo - - _ N ut “S
<~ 0 23
2 +t oO nO 20
g eo a i 2g
2 + Sg - Oo
o G Bo
2
7 oO - fer) Le + Ro EF
o ger Ss ot sd ao © an
st _ _ oO wr - oO wn
£9 nN xn a nN 3°
Cc os
= 2g
. 2 2 oo SD
c nn ” o
8s. 88 8a GE y 3 cs
— = 3 a a og & Cw ow
vy © f o es ee2a o > = t&
Toe) ay ko] rs = = Y ag
r aN ow > > ov oot Do ao8 oe
- 8x a5 BRBesS #22 2288 o” =
@o =°>s Sa 888% 32s @BaaeE 2 o 2
e 2 Sse seas ofa 629 % Er gs
> $03 2 °o eece ® @ 9 oo @ == o=
> SeS s8 S888 §5 S555 HS a8
iL #aES =a = aaa 55 5555 On . £


240
fo) + mo fe) oO £
+36 So as tT At §
Wg + + t —
3
So
wT Ww N=
2 ® = © =
@
2
Ts) 0 0 on on
e836 a2 38 an 9H F
se) oO inp) oO Po
‘<
a
nw oO WwW
= © N B- c
= ". = « w
£
”
oO 0 - 0 hs oO > oO rh wo
Nas =) © © om Ft B
Nn N rou] o o
a
>
m © No wo
Nes 2 © =
”
ou $
ow On oo on 2
wy T —- 0 a Oo - Oo wo wo o
2o ae) ro)
2 © we py
®
x
_—
aa ro) - - A Q OD
92 8 Ag FF = 88 g
- re: N 3
oo oO Ww 3
iD %, Qe =
®
w= WN oOo wr oO - Oo ow Qa
i i ~ 2 QO =A MOM og
- _ - N ov
©
o
lo t+ 4
NO © o
=
2g o
o oo © ow on oo a + ® gj
i) e.™ =~ oO nh Oo —=N tw or
= A rou ft] oO ow
N s2
M or + + = ©
=>
3 os
~ xh Nr Aw ro or §$D
x FOS G5 2% ok «= £8
Zo) i) a i) wo
Ome) 3
2S od
go lo ow ~ “2
-
Zo 2 O Qo 2s
—_
+s ga
> BG & nN or + + 0 ES
S22 ao Qo = 2 FT Ba
o 0) + + + od
= a
~ oo
- >
o
O-:-: Oo
we oO w a DN wv Qo
2 sg 33 a: ee se
wl RS oo Baw 23s 8n o =o
tr ak 2Eee 2 €¢- 2a 5 ef an
v7 oOo Sr oot o0ottd x7 2 Ss
7 SK il 9» 2228 2922728 o ° 5°
5 o2£ Sas ans Sao anaes Er 8 2
—_
S ses SFFTSTESE FEPZEZ BS HB
iL tes 2asa22ae2 S55555 Oo , %


o * ‘
“ 12 ~
Early Exercise
e e
of American Options

Thus far we have assumed that all option strategies involve holding a position to
expiration. Since the great majority of exchange traded options are American, carrying
with them the right of early exercise, it will be worthwhile to consider some of the
characteristics of American options. Specifically, we will want to answer two questions:

1. Given the opportunity, under what circumstances might a trader consider

exercising an American option prior to expiration?

2. How much more should a trader be willing to pay for an American option over

an equivalent European option?

In order for early exercise to be desirable, there must be some positive cash flow
which will result from early exercise, and the value of this cash must be greater than
the insurance value of the option. Because the cash flow which results from the exercise
of a stock option is significantly different from the cash flow which results from the
exercise of a futures option, the conditions under which early exercise will be desirable
are different. For this reason, we will look at these two situations separately.

FUTURES OPTIONS

From previous discussions (see Chapter 6) we know that in evaluating an option there

are some factors which make the option more valuable and there are some factors which

make the option less valuable. Considera futures option. We might list the factors which

affect its value as follows:

option value = intrinsic value + volatility value — interest rate value

Since the intrinsic value and volatility components can never be less than zero, these

factors always enhance the option’s value. As either rises, the option value rises. Only

the interest rate component might affect the option’s value negatively. As interest

considerations rise, the option’s value falls. If the negative effects of interest rates are

greater than the positive effects of volatility, it might be possible for an option, if it is
241


242 Chapter 12
European, to be worth less than parity.! In such a case, if the option were an American
option it would become an early exercise candidate.

For example, suppose a certain futures contract is trading at 100. Suppose also that
we own an 80 call which will expire in two months, and that this option is subject to
stock-type settlement. When we evaluate the option, we find that it has a theoretical
value of 20 and a delta of 100. This means that the option has essentially the same
characteristics as the futures contract. If the option is American, and we want to
maintain the same delta position, we have three possible choices:

1. Hold the option

2. Exercise the option

3. Sell the option and buy a futures contract
Which of these choices is best?

If we choose the first alternative and hold the position, there is no change to our
account. The position we take home is identical to the one with which we begin the
next trading day.

If we choose the second alternative and exercise the 80 call, it is as if we had gone
into the futures market and purchased a futures contract at 80. Since we now have a
futures position, we are subject to futures-type settlement. If the futures contract which
we purchased at 80 settles at 100, 20 points will be credited to our account—20 points
on which we can earn interest. How much interest will we earn? That depends on the
level of interest rates as well as the amount of time remaining to expiration. If interest
rates are 6%, with two months remaining to expiration, we will earn:

20 x 2/12 x 6% = .20
Through early exercise of the option we will earn an additional .20 in interest over the
time remaining to expiration. Since no trader wants to throw away an additional profit,
exercising the option early makes better sense than simply holding the position.

What about the third choice, selling the option ourselves and buying a futures
contract? If the 80 call is trading at exactly its intrinsic value of 20 points, there is no
difference between exercising the call, or selling the call and buying a futures contract.
Both strategies will result in a 20-point credit, and over the time remaining to expiration
we will earn the same interest of .20. But suppose the 80 call is trading at a price other
than 20. Suppose it is trading at 19.50. Clearly, this price is not possible in a market
where the options are American and can be exercised at any time. Purchasing an 80
call for 19.50 is equivalent to purchasing the futures contract for 99.50. If the futures
contract is trading at 100, this means the call is trading at less than parity. If this were
indeed true, all traders would buy the call, sell the futures contract, and immediately
exercise the call. This would result in a riskless profit of 50, the amount by which the
1. Note that a European option with a theoretical value less than parity will have a positive theta. Its value

will gradually rise to parity as expiration approaches.
