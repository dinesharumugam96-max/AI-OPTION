P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

C H A P T E R 1 0

Market Making
Techniques

I n this chapter we will introduce and discuss the basic trading tech-

niques that a high-frequency trader uses to extract value from his mar-
ket. High frequency only makes sense as a relative term. It is the fre-
quency where market microstructure is more important than any forecast
of future market direction or volatility. This varies from product to prod-
uct. If trading is analogous to a game of poker, high-frequency trading
is the part of the game where we are playing our opponents rather than
our cards.

Typically our aim in this type of trading is to capture the bid-ask
spread. All traders try to buy low and sell high, but here “low” means on
the bid and “high” means on the offer. This adds liquidity to the market.
It is liquidity provision that these traders are paid for. Recently, this kind
of trader has received a lot of bad press. Most of it was poorly informed
and most of it was by people who do not have the ability to compete in
this area. The disdain should not be too surprising. If the markets are an
ecosystem, high frequency traders are the scavengers and decomposers.
Their life is not glamorous or particularly noble, but they provide a service
and markets would not function without them.

Some markets are far more amenable to the kind of techniques we
describe here than others. There is no point attempting these maneuvers
in a very illiquid product. In order to play games you need someone to
play against. Liquid futures, where speculators and liquidity providers trade
most of the volume, are ideal. You should also try to be aware if you are
trading something that is typically used as part of a spread. This does not
necessarily make the ideas useless, but it can change things. For example,

165

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

166

OPTION TRADING

it is only possible to move an index future so far before the index arbi-
trageurs trade and push it back. But we can also use this type of infor-
mation. In fact we should try to take advantage of any consistent trading
patterns.

MARKET STRUCTURE

Markets can be set up in a number of ways. As professional traders will be
intimately involved with market structure and the price formation process,
they need to have a good grasp of these differences. These differences can
be signiﬁcant, not only in the mechanics of placing an order, but also in the
price series that result. There really is no such thing as a market, there are
a number of different market types and they have different strengths and
weaknesses. A trader should know the way orders are matched and prices
are formed in his market. This knowledge is necessary for any theoretical
analysis or analysis of price data.

There are two basic market structures:

(cid:1)

(cid:1)

Order-driven markets, where traders submit a mix of market orders
and limit orders. Here all traders can announce prices at which they
are willing to buy or sell, possibly through brokers.
Dealer-driven markets, where only market makers or specialists can
give quotes and other traders must take them or leave them.

These two market types can also be combined to form a mixed mar-
ket, where anyone can submit orders but there are also designated market
makers or specialists to supply liquidity.

The dealer-driven market is now largely conﬁned to some currency
and OTC products. The greater ﬂexibility and openness of the order-driven
paradigm seems to be winning, and all American exchanges are now of this
type.

The Order-Driven Market

The two basic order types are the limit order and the market order.

(cid:1)

(cid:1)

A limit order speciﬁes a price at which it is to be executed. An example
would be “buy 1,000 shares up to a price of $100.”
A market order has no such price restriction. An example would be
“buy 1,000 shares.”

All limit orders, which have not been ﬁlled or cancelled, are collected
together and form the order book. Thus the order book is the collection

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

167

TABLE 10.1 The Order Book for QQQQ, at 12:52 CST on February 25, 2009

Bid Size

Bid Price

Ask Price

Ask Size

5,947
1,686
1,796
1,409
1,225
1,136
9,960
1,033
1,028
9,390

28.68
28.67
28.66
28.65
28.64
28.63
28.62
28.61
28.60
28.59

28.69
28.70
28.71
28.72
28.73
28.74
28.75
28.76
28.77
28.78

1,320
1,172
1,854
1,631
1,648
1,136
1,090
1,042
9,440
1,020

of all the placed bids and offers for a given underlying. This is illustrated
above in Table 10.1 for the QQQQ.

Pre-Opening Auction The trading day begins with a pre-opening pro-
cess. Here the exchange or a specialist runs an opening auction process
to determine the opening price. The exact details vary, but the important
thing is that this is purely an algorithmic process; no discretion is applied.
“Everyone knows” that prices are created by supply and demand. Un-
fortunately, like most of the things that “everyone knows,” this is too vague
to help in anything more than a very general sense. I am unaware of any
work that has rigorously applied the economists’ concept of the intersec-
tion of a supply curve and a demand curve to calculate the correct price
of a stock (some recent work in econophysics has studied the statistical
properties of the buy and sell orders entering a marketplace with the aim
of calculating a clearing price, but this work is different in spirit and prac-
tice from classical economics).

The one major exception to this is when we have an auction market.
This is generally how stocks are opened each day and can be a fully auto-
mated process. Several European stock exchanges also operate a midday
auction and a closing auction. A similar process is involved when an IPO
price is being established.

The process works like this.

(cid:1)
(cid:1)
(cid:1)

(cid:1)

The buy orders form the demand function.
The sell orders form the supply function.
The trading price is set to maximize the trading volume. The ﬁlled vol-
ume at any particular price is Min(Supply, Demand).
All buy orders at or above this price are ﬁlled and all sell orders at or
below this price are ﬁlled.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

168

OPTION TRADING

TABLE 10.2 A Pre-open Order Book

Price

Total Demand

Bid Size

Ask Size

Total Supply

Filled Volume

105
104
103
102
101
100
99
98
97
96
95

(cid:1)

2
2
14
24
29
37
58
73
91
134
147

2
0
12
10
5
8
21
15
18
43
13

36
12
18
8
12
6
7
0
0
4
0

103
67
55
37
29
17
11
4
4
4
0

2
2
14
24
29
17
11
4
4
4
0

Generally there will be a situation where the volume maximizing price
does not have equal supply and demand. In this case not all orders will
be ﬁlled and the earliest submitted orders will be ﬁlled ﬁrst.

Consider the orders submitted in Table 10.2.
We can also display this graphically and see where the supply and de-

mand curves intersect. This is shown in Figure 10.1.

Here we see that the price where supply and demand are equal is 101
and 29 shares trade at that price. All bids up to and including 101 are
matched with all offers below and including 101. The market is left in the
state shown in Table 10.3.

y
t
i
t
n
a
u
Q

160

140

120

100

80

60

40

20

0

Supply

Demand

94

96

98

100

Price

102

104

106

FIGURE 10.1 The Supply and Demand Curves Implied by the Pre-Open Order
Book

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

169

TABLE 10.3 The Order Book Immediately After the Open

Price

Bid Size

Ask Size

36
12
18
8

105
104
103
102
101
100
99
98
97
96
95

8
21
15
18
43
13

Normally the exchanges will publish indicative opening prices as the
pre-opening period takes place. If traders see that a security is projected to
open at an attractive price they will put in more orders until they drive the
price to a point where they have no more interest.

The Trading Day After the opening period the order book would look
something like that of Table 10.1. It would contain bids below the current
market price and offers above it. The difference between the best bid and
the best offer is known as the bid-ask spread.

The supply demand curves meet in a characteristic V shape, called the
market depth, which tells a trader how many shares can be executed up to
a given price. The market depth for the order book of Table 10.1 is shown
in Figure 10.2.

At this point any market participant can place an order. If they are a
buyer, they might choose to lift an offer to assure a ﬁll or they might join the
bid. This could save them one cent per share, but there is also the risk that
the market might move higher and they do not get ﬁlled at all. This issue
is the main conundrum of execution that traders must face. Its existence
leads to the presence of an entire class of traders and strategies: market
making.

MARKET MAKING

Market making is a trading strategy where a trader tries to capture the
bid-ask spread. Other traders willingly pay the spread so they can execute
immediately. The market maker is paid to create liquidity. Each trade will

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

170

OPTION TRADING

40,000

35,000

30,000

25,000

20,000

15,000

10,000

5,000

y
t
i
t
n
a
u
Q

Supply

Demand

0
28.55

28.6

28.65

28.7

28.75

28.8

Price

FIGURE 10.2 The Market Depth for QQQQ, at 12:52 CST on February 25, 2009

be an immediate winner when it is compared to the current midmarket
price, but by trading he will accumulate inventory. Consequently, the most
important part of his risk management is managing this inventory.

Let’s ﬁrst clear up some common misconceptions:

(cid:1)

(cid:1)

(cid:1)

(cid:1)

Market making is not the same as being a broker. A broker executes
a clients order. A market maker is someone whose principal trading
method is to quote a two-sided market (a bid and an offer).
Generally they are not guaranteed to be able to buy at the bid or sell
at the offer: they try to but they are in competition with the rest of
the market. In an order-driven market they are in competition with ev-
eryone, but even in a dealer-driven market they will have competing
dealers.
Market makers have very little power to manipulate or push a market.
Usually they are far more at the mercy of the public than the other
way around. (A good way to detect whether someone is really aware
of market microstructure is to ask his opinion on why a certain move
happened on expiration day. A popular conspiracy theory is that option
market makers were moving the stock so that their shorts would expire
worthless. This is as valid as most other conspiracy theories.)
Making markets is not a risk-free way to make money. Managing inven-
tory is crucial and not particularly easy.

As we have already said, the aim of market making is to collect the bid-
ask spread. This is our compensation for the service of providing liquidity.
Not only is the bid-ask spread what we are trying to get, it is the only thing
in our favor. As we will see in this chapter, everything else will hurt us.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

171

The spread is our only advantage, so the worst thing that can happen to a
market maker is that he becomes unable or unwilling to make a market.
It is partly due to machismo and a sense of professional pride, but mainly
due to this simple fact of market microstructure that the best market mak-
ers will always make a market. During times of great turbulence it can be
frightening to make a market, but these are also generally the best times
to trade in. A market maker is running a shop. No good shopkeeper closes
when his customers want to do business.

(cid:1)

Always be able to make a market.

Amadeo Giannini, the founder of the Bank of Italy in San Francisco,
displayed a legendary example of this attitude. His bank was destroyed in
the earthquake of 1906. The city was in tatters. His customers desperately
needed a bank, both for security and to borrow funds for rebuilding. To
keep his bank open he set up two barrels on the North Beach docks and laid
a plank between them to make a desk. One barrel was labeled “deposits”
and the other “withdrawals.” He handwrote a sign, “Loans are available.
The Bank of Italy is open for business.”

He recognized the risks. He had four guards armed with shotguns. But
he also recognized the need to keep trading. Mr. Giannini is a role model
for all market makers and indeed all traders.

Market making in derivatives is a little different from market making in
stocks or physical commodities. There is no need to maintain an inventory
of product to ﬁll demand, as contracts can be created as needed. However,
the trader still has limits imposed on him by his clearing member, both on
the long and short sides. So it is as if an inventory restriction existed.

With most trading strategies the crucial question is “How do I make
money?,” but with market making it is trivial to make money. It is just very
hard to keep it. If a market maker is trading, he will be making money.
Clearly this proﬁt will be dependent on the width of the bid-ask spread and
on the number of trades. Every time we complete a round-trip trade, a buy
followed by a sell or vice versa, we collect the spread if the midmarket
price has not changed.

For example, if we buy 100 shares at $100 and sell them at $101 we
make $1 times 100 = $100. Even if we do not sell them, if the midmarket
price (the midpoint of the bid price and the ask price) is $100.5, we will
have a marked-to-market proﬁt of $50.

In order to keep trading, we need to keep our inventory between our
limits. The crucial issue for a market maker is not managing his strategy, it
is managing his inventory.

The market maker’s problem is this: When I do a trade, how do I adjust
my bid and offer prices? In fact, if he does this well, his initial quote will

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

172

OPTION TRADING

not be particularly crucial to his success. He may make an opening bid that
is too high and this will be hit, but now he will take this into account and
lower subsequent bids (and offers).

There are two basic frameworks for addressing this issue. The ﬁrst is to
directly adjust on the basis of the accumulated inventory. In this paradigm
we do whatever is necessary to minimize inventory. Having too much in-
ventory is the ultimate risk because if that happens we can no longer trade.
The second idea is to adjust on the basis of information. If I quote a
bid price and someone else hits that bid, it is obvious that the counter-
party thought my price was too high. This should somehow be taken into
account.

Of course in practice these methods are used in conjunction with each
other. Also, both approaches cause us to move our quotes in the same di-
rection, as a counterparty giving us inventory is correlated with his forecast
of the price movement.

Inventory-Based Market-Making

Imagine that the underlying has an initial value of 100 (perhaps this value
has been reached by an auction process like that described above). We will
make markets using these rules.

(cid:1)
(cid:1)
(cid:1)

(cid:1)
(cid:1)

The initial price is 99/101.
We always need to make a price that is no more than 2 ticks wide.
All trades are in single units (this is not essential, but makes analysis
easier).
After a buy, we lower both the bid and the offer by one.
After a sale, we raise both the bid and the offer by one.

Under these rules the inventory is the sole determinant of the quotes.
We simulate this strategy assuming that buy-and-sell orders arrive ran-
domly and with equal probability. Some sample paths for the midmarket
price are shown in Figure 10.3.

Note that the underlying moves a considerable amount, just due to the
fact that random orders are arriving and the market maker is doing his best
to keep his inventory ﬂat.

After running 10,000 simulations of 100 trades each we have the fol-
lowing distribution of market maker results. This is shown in Figure 10.4.
As we would expect, on average we make almost no money doing this.
We make basically the bid-ask spread associated with one trade. After the
initial trade, all we are doing is managing inventory. The average proﬁt
is actually 0.92, which is roughly as we would expect (we would expect
to make half the bid-ask spread, or half of two ticks). What is far more

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

173

1

11

21

31

41

51

61

71

81

91

Trade

(a)

1

11

21

31

41

51

61

71

81

91

Trade

(b)

e
c

i
r
P
-
d
M

i

115

110

105

100

95

90

85

80

e
c
i
r
P
-
d
M

i

110

105

100

95

90

85

115

110

e
c
i
r
P
-
d
M

i

105

100

95

90

1

11

21

31

41

51

61

71

81

91

Trade

(c)

FIGURE 10.3 Some Underlying Price Paths in Our Market Maker Simulation

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

OPTION TRADING

174

y
c
n
e
u
q
e
r
F

1
0.9
0.8
0.7
0.6
0.5
0.4
0.3
0.2
0.1
0

0
5
.
3
4
6
–
:

0
0
.
0
8
6
–

0
0
.
7
0
6
–
:

0
5
.
3
4
6
–

0
5
.
0
7
5
–
:

0
0
.
7
0
6
–

0
0
.
4
3
5
–
:

0
5
.
0
7
5
–

0
5
.
7
9
4
–
:

0
0
.
4
3
5
–

0
0
.
1
6
4
–
:

0
5
.
7
9
4
–

0
5
.
4
2
4
–
:

0
0
.
1
6
4
–

0
0
.
8
8
3
–
:

0
5
.
4
2
4
–

0
5
.
1
5
3
–
:

0
0
.
8
8
3
–

0
0
.
5
1
3
–
:

0
5
.
1
5
3
–

0
5
.
8
7
2
–
:

0
0
.
5
1
3
–

Profit

0
0
.
2
4
2
–
:

0
5
.
8
7
2
–

0
5
.
5
0
2
–
:

0
0
.
2
4
2
–

0
0
.
9
6
1
–
:

0
5
.
5
0
2
–

0
5
.
2
3
1
–
:

0
0
.
9
6
1
–

0
0
.
6
9
–
:

0
5
.
2
3
1
–

0
5
.
9
5
–
:

0
0
.
6
9
–

0
0
.
3
2
–
:

0
5
.
9
5
–

0
5
.
3
1
:

0
0
.
3
2
–

0
0
.
0
5
:

0
5
.
3
1

FIGURE 10.4 The Proﬁt and Loss Distribution for the Market Maker

interesting is the shape of the distribution. Most of the time (69 percent)
the market maker will show a proﬁt, but the maximum proﬁt is 50 while
the largest loss is 680. This nasty skew is very typical of market maker
proﬁt distributions.

It is instructive to look at the relationship between the inventory size

and the proﬁt of the market maker. This is shown in Figure 10.5.

A market maker does far better when he has no inventory. This is be-
cause he accumulates inventory when the orders are all coming from one
direction: either a preponderance of buys or sells. If orders alternate sign
he will buy at 99, lower his bid, and offer then sell at thus 100 earning one

t
i
f
o
r
P

100

50

0

–50

–100

–150

–200

–250

–300

–350

–400

40

30

20

10

–450

0
Inventory

10

20

30

40

FIGURE 10.5 Proﬁt as a Function of Inventory for the Market Maker

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

175

tick. But if two sell orders arrive in succession, he will also buy at 98. After
lowering his bid and offer to 97 and 99, the midmarket price will be 98 so
he will be sitting on a loss of one tick from his ﬁrst trade (his buy at 99) and
be long two units. This is the most important thing to remember.

Another way to look at this is through the lens of option theory. The
market maker is paid a fee, the spread, but in turn is short two options: a
put struck at the bid and a call struck at the offer. Figure 10.5 does indeed
look a lot like the proﬁt from a short strangle position (it may actually look
more like a short straddle but this is just because the two “strikes,” the
bid and the ask, are so close together). The market maker wants the fee to
be large, which means a large spread, and volatility to be low so that the
value of his short options is low. This should seem sensible. A wide spread
in a product that has a small range should provide good opportunities for
market makers.

(cid:1)

(cid:1)

(cid:1)

Sequences of orders of the same sign hurt market makers.
This leads to
Trends in prices hurt market makers.
and
Accumulating inventory hurts market makers.

We can slightly change our simulations to explicitly demonstrate this.
If we change the proportion of buy orders to 70 percent we obtain the proﬁt
distribution in Figure 10.6.

Clearly this is far worse than the case of Figure 10.4. In fact on average

we lose 758 ticks here! We lose money in over 99 percent of cases.

y
c
n
e
u
q
e
r
F

0.3
0.25
0.2
0.15
0.1
0.05
0

0
0
.
5
6
4
2
–

(cid:1)
:
(cid:1)

0
0
.
0
0
6
2
–

0
0
.
0
3
3
2
–

(cid:1)
:
(cid:1)

0
0
.
5
6
4
2
–

0
0
.
5
9
1
2
–

(cid:1)
:
(cid:1)

0
0
.
0
3
3
2
–

0
0
.
0
6
0
2
–

(cid:1)
:
(cid:1)

0
0
.
5
9
1
2
–

0
0
.
5
2
9
1
–

(cid:1)
:
(cid:1)

0
0
.
0
6
0
2
–

0
0
.
0
9
7
1
–

(cid:1)
:
(cid:1)

0
0
.
5
2
9
1
–

0
0
.
5
5
6
1
–

(cid:1)
:
(cid:1)

0
0
.
0
9
7
1
–

0
0
.
0
2
5
1
–

(cid:1)
:
(cid:1)

0
0
.
5
5
6
1
–

0
0
.
5
8
3
1
–

(cid:1)
:
(cid:1)

0
0
.
0
2
5
1
–

0
0
.
0
5
2
1
–

(cid:1)
:
(cid:1)

0
0
.
5
8
3
1
–

0
0

.

5
1
1
1
–
(cid:1)
:
(cid:1)
0
0

.

0
5
2
1
–

.

0
0
0
8
9
–

:

.

0
0
5
1
1
1
–

0
0

.

5
4
8
–
(cid:1)
:
(cid:1)
0
0

.

0
8
9
–

0
0
.
0
1
7
–

:
(cid:1)
0
0

.

5
4
8
–

.

0
0
5
7
5
–

.

(cid:1)
:
(cid:1)
0
0
0
1
7
–

0
0

.

0
4
4
–
(cid:1)
:
(cid:1)
0
0

.

5
7
5
–

0
0

.

5
0
3
–
(cid:1)
:
(cid:1)
0
0

.

0
4
4
–

0
0

.

0
7
1
–
(cid:1)
:
(cid:1)
0
0

.

5
0
3
–

.

0
0
0
0
1
(cid:1)
:
(cid:1)
0
0
.
5
3
–

.

0
0
5
3
–
(cid:1)
:
(cid:1)
0
0
.
0
7
1
–

Profit

FIGURE 10.6 The Proﬁt and Loss Distribution for the Market Maker When Orders
Are Unbalanced

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

176

OPTION TRADING

Obviously we cannot control the order in which trades are submitted.
In the short term, we can avoid mark-to-market losses by “standing our
ground” and hoping an offsetting order arrives, but in the long term market
makers are fairly powerless to manipulate markets like this. “Defending a
position” in this way is probably a waste of money.

At this point it may seem that being a market maker is a less than ex-
citing proposition, in which any small trend can cause large losses. How-
ever, the bid-ask spread is a powerful ally and in most situations it is wide
enough and the order ﬂow uncorrelated enough for market makers to be
proﬁtable. This is exactly the case in many options markets.
A good market for a market maker is one in which

(cid:1)
(cid:1)
(cid:1)
(cid:1)
(cid:1)

Volume is high.
The bid-ask spread is large.
The daily range is low.
Orders are uncorrelated.
There are no persistent price trends.

I am reliably informed that the biggest single factor in whether or not a
poker player is successful is his ability to ﬁnd good games. Market making
is the same. Some products are intrinsically much better to make markets
in than others. As a successful trader once told me, “I do not want to be
a famous trader in the biggest product. I want to be a good trader in a
proﬁtable product.”

Information-Based Market-Making

Next we try to improve our market making by considering the information
aspect of trades. We will try to construct a mathematical model of “opti-
mal” market making. Like all of our models, this one will not be particularly
realistic, but it will be a useful guide and can serve as a little framework
around which to organize our thoughts.

Let’s recap the market maker’s problem:

(cid:1)

(cid:1)
(cid:1)

(cid:1)

We start with an idea of the instrument’s value, S, and also some uncer-
tainty associated with this value, σ S. That is, we have our best estimate,
but we also do not claim that it is perfect.
We quote bid and ask prices around this value, Sb and Sa.
We do a trade at one of these prices. Let’s assume we buy at Sb. This
gives us information (someone thinks our price is too high), and of
course inventory (we now have a long position).
Now we need to update our estimate of value.

This problem is perfect for Bayesian analysis, in particular for a tech-

nique known as the Kalman ﬁlter.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

177

B A Y E S ’ S T H E O R E M

Bayes’s Theorem is a way to systematically update our knowledge of the world
when we obtain new information. It combines the new information with our
prior knowledge of an event’s probability to give a new (posterior) probability.
All good traders have a Bayesian model in their head. Traders constantly need
to update their estimates of value as new information arrives.

The theorem is generally stated in terms of conditional probability and can
rapidly become confusing. But the general principle is quite simple and can be
illustrated with a basic example.

A patient goes to a doctor. The doctor performs a test that is 95 percent
reliable. By this we mean that 95 percent of people who are sick will test positive
and 95 percent of the healthy people will test negative. The doctor knows that
only 5 percent of the people in the area are sick. If the patient tests positive,
what are the chances that the patient is actually sick?

We may be tempted to guess 95 percent. But this is incorrect, as it does
not take into account the fact that most people are not sick. We have neglected
the base rate.

Imagine that we are dealing with the case of a town of 10,000 people. We
know that only 5 percent, or 500 people, are sick, so 9,500 will be healthy. If we
test everyone, the most probable result is that 95 percent of the 500 sick people
test positive. But the test has a 5 percent error rate so it is also probable that
5 percent of the healthy people test positive. So if the doctor sends all those
who tests positive to the national hospital, there will be an equal number of
healthy and sick patients. So given a person who tested positive, there is only
a 50 percent chance this person is sick!

As a slight aside, the basic problem here is that we are searching for some-
thing that is quite rare and using a test that really is not accurate enough to
discriminate. A test needs to have an error rate that is lower than the incidence
of the quality that we are searching for.

So given that intuition is a poor guide, how can we make this process sys-

tematic? This is where the conditional probabilities are necessary.

The short form of Bayes’s Theorem says that for two events E and F

P (F |E ) =

P (E |F ) P (F )
P (E |F ) P (F ) + P (E |F (cid:1)) P (F (cid:1))

(10.1)

Where P(F | E ) means the probability of F happens, given that E has already
occurred. In the example above we want to calculate the probability of a person
being sick, F , given that they have tested positive, E .

So here P(F ) = 0.05, P(E | F ) = 0.95, P(F (cid:1)) = 0.95, and P(E | F (cid:1)) = 0.05 and

equation 10.1 gives P(F | E ) = 0.5 as we thought.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

178

OPTION TRADING

The Kalman ﬁlter is a method for optimally incorporating new infor-
mation into an estimate of value. What exactly we mean by “optimal,” and
the proof that it is indeed optimal, are beyond this text. But we can look at
a toy model and see that it passes a simple reasonability test.

How should we update our estimate of true value, and hence decide

where to quote our new bid and offer prices?

where

and

Snew = S + k (Sb − S)

k =

σ 2
S
+ σ 2
e

σ 2
S

σS,new =

√

1 − kσS

(10.2)

(10.3)

(10.4)

Equation 10.2 says that we update our estimate of value by adding to it
a term proportional to the difference between our original value estimate
and the traded price, in this case the bid price. The factor of proportionality
is deﬁned by equation 10.3. Equation 10.4 is our new estimate for our un-
certainty. As we are learning from our new information, it makes sense that
our estimate of value changes and also that we will become more conﬁdent
in this value. This is a statement of the Kalman ﬁlter result.

σ e is the uncertainty in the measurement. If the measurement was of a
physical quantity, this could be obtained by considering how accurate our
measuring device was, but here we know the bid price we traded exactly.
Uncertainty means something different here. It encapsulates our degree of
conﬁdence that the new trade is meaningful. If we have no conﬁdence that
the trade is telling us anything, σ e (cid:3) σ S so k = 0 and we do not change
our estimate of value at all. Conversely if we think the new trade is very
signiﬁcant, σ e (cid:4) σ S so k = 1 and we change our estimate of value to the
traded price.

In order to make this at all useful, σ e needs to be a function of all
the variables the trader might be worried about. These could include trade
size, current inventory level, and the counterparty’s ability. Here we look at
a very simple example where we judge the signiﬁcance of a trade purely by
its size. This simple model is surprisingly useful. This is possibly because it
partially encompasses our inventory (we will always lower our price if we
get hit on the bid and build up a long position), and the size of a trade has
a positive correlation with the ability of the counterparty. We assume the

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

following form for σ e, as a function of trade size, T.

σe = σS

(cid:1)

(cid:2)

Tmax
T

− 1

179

(10.5)

where T max is the trade size at which we think the size of the new trade
will cause us to move our value to the last traded price. This form has the
correct limits: at T = T max, σ e = 0, and at T = 0, σe = ∞, sok = 0 and we
do not move our price at all.

This type of thought process is useful for a trader when he has a the-
oretical value for a product. In our inventory-based model we did not as-
sume this, but when dealing with options a trader will often feel that he has
a decent idea of the true value, possibly based on his forecast of volatility.
The Kalman ﬁlter can be used as the basis of a completely automated
market making system, but this is not why it is important. The Kalman ﬁlter
is not a model of what a trader should do, it is a model that matches what
good traders actually do.

(cid:1)
(cid:1)

(cid:1)

Adjust as new information arrives.
Some trades should not cause you to adjust value much; others should
cause you to move your value to the traded level.
Information is strongly correlated to size, but other factors are also
relevant.

Varying the Bid-Ask Spread in Practice

We have actually made things more difﬁcult for ourselves than we had to.
In each of these analyses we have kept the bid-ask spread at a constant
width and adjusted the midmarket price, either on the basis on accumu-
lated inventory or information. In practice we would also vary the bid-ask
spread to reﬂect market conditions. Actually we can only vary our bid-
ask spread, not the actual spread in the market. In an order-driven market,
there is nothing to stop other traders posting bids and offers inside a mar-
ket maker’s prices.

To get an idea for how we would go about this, we need to understand
the components of the spread. There are four main reasons why a spread
exists.

(cid:1)

Order-processing costs. In order to make prices, a market maker
needs to pay exchange fees, exchange membership costs, clearing fees,
and interest charges. There is also an opportunity cost that he must
pay. Being a market maker means he cannot be doing something else
with his time.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

180

OPTION TRADING

(cid:1)

(cid:1)

(cid:1)

Asymmetric information costs. If the market maker is systemati-
cally trading against people who know more than he does, he will tend
to make bad trades. Note that many traders think they have superior in-
formation or superior information processing skills. This is irrelevant.
What matters is if they actually do. This tends to be more of an issue in
thinly traded stocks and agricultural commodities, and less of an issue
in broad stock indices and interest-rate products.
Inventory holding costs. Having inventory exposes the market
maker to risk, and he will want to be compensated for this. This risk
is positively correlated to the volatility of the instrument being traded
and the time that the trader expects to have to hold on to his inventory.
Competition. The above reasons would exist even if the market
maker were not looking to make a proﬁt. He needs to charge a spread
merely to break even. However, he also wants to make the spread as
wide as he can in order to make as much money as possible. He is lim-
ited here by his competition: if he quotes too wide a spread another
market maker will get the trade, and also by the willingness of his cus-
tomers to trade: if his spread is too wide he will get fewer trades (and
tend to trade only with informed customers). Remember that what is
important is the spread times the number of trades. Increasing the ﬁrst
factor will decrease the second. In practice a market maker executes a
difﬁcult balancing act trying to maximize this product (in the presence
of competition).

So in general, the quoted bid-ask spread will be an increasing function
of direct trading costs, interest rates, asymmetric information, volatility,
holding time, and the willingness of customers to pay for immediacy. The
bid-ask will be a decreasing function of competition.

There is another piece of sociology that tends to keep the quoted bid-
ask spread more constant than it should be if it were only a function of
these factors. Brokers tend to become frustrated with traders who widen
out their quotes “too much” (where this is deﬁned by the brokers). This
means these traders will not get given trades. And not just for the volatile
period when the market maker felt compelled to widen his prices. Brokers
have long memories.

The Ultimate Method: Mimicry

If a trader has no clue where to quote a market, a good trick is to iden-
tify a competent trader and post the same prices as him. This will work
both in open outcry settings (holding up the same number of ﬁngers) and
in electronically quoted products (trading software often has a “join” set-
ting which does just this). In fact, when ﬂoor trading was the industry

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

181

standard many otherwise inept traders made a decent living using this
method purely because brokers liked them enough to give them trades.
This will still work in OTC markets.

The identiﬁcation of the “competent” trader is not actually crucial ei-
ther. This trick works purely because it keeps the trader on the general
market and hence collecting the bid-ask spread. And as we saw in the Chap-
ter on volatility trading, even hedging these trades at the current implied
volatility gives as good a result as anything else.

This method is good for generating revenue, however it is poor for
inventory management and traders using it will ﬁnd themselves with prob-
lems as they approach expiration.

Now that we somewhat understand the idea and risk associated with
market making, we can look at some of the tricks and techniques traders
use to increase proﬁts.

TRADING BASED ON
ORDER-BOOK INFORMATION

The “Ratio” Trade

Consider the following state of the order book for a hypothetical future.

Bid Size Bid Price Ask Price Ask Size

1,000

100

101

20,000

This means that to move the offer, 20,000 futures need to be bought at
the market, whereas to move the bid, only 1,000 need to be sold. So if we
assume for the moment that market orders arrive randomly, it is 20 times
more likely for the bid to trade through before the offer. Based only on this,
we should either hit the bid or (preferably) sell at the offer.

Selling the offer relies on establishing good order priority. We want
to be able to be near the front of the order queue. If the order priority
is established on the basis of “time stamp” priority or “ﬁrst-in, ﬁrst-out”
(FIFO), then to take advantage of such a set-up, we would need to seed the
order book by stacking it with bids and offers at all levels, then selectively
canceling these until favorable unbalanced situations occur.

However, if orders are ﬁlled on a pro-rata basis (which, for example, is
the case in Eurodollar futures), then we could take advantage of this order
book by placing a large order on the offer. Then if anything traded at this
price we would be ﬁlled proportionally. For example, if we offered 5,000

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

182

OPTION TRADING

futures at 101 we would then make up 20 percent of the offered amount
(5,000/(20,000 + 5,000)). So if 100 futures were bought at the offer price we
would be allocated 20. This is the straightforward and obvious course of
action. It is sometimes called the ratio trade.

In some markets the bid-ask spread will be wider than a tick and
we can adopt a slightly different strategy. Let’s assume the market order
book was

Bid Size Bid Price Ask Price Ask Size

1,000

100

105

20,000

Again, we expect the large order to cause the market to fall and we
would like to sell. We can step in front of the offer by entering an offer for
100 at 104 so the inside of the order book will now look like

Bid Size Bid Price Ask Price Ask Size

1,000

100

104

100

Note that in making the order book look unbalanced like this, with
much larger size on the bid than the offer, we have made it more likely that
we will be ﬁlled. Anyone who is only looking at the inside of the order book
will think that this is a chance for them to beneﬁt from the ratio trade. In
not seeing the huge 105 offer, they are missing a vital piece of information.
It costs money to get this information, as generally it is more expensive
to access the entire order book. However, if you want to play these order
book games, it is an essential cost of doing business.

This is sometimes known as “ticking” because we have improved the
market by the minimum amount: a tick. This generally annoys other traders
(actually it really only annoys those whom we have ticked). On the other
hand, if they had really wanted to sell at 104 they could have been there in
the ﬁrst place.

If we get ﬁlled, we immediately enter a bid at 101 and hopefully make
three ticks. Note that if we are wrong we hope to have a chance to buy
some of the futures at 105 before the entire size there trades. This is known
as leaning on an order.

This action is sometimes referred to as “front running.” It is not. Front
running is the situation where a trader has been asked to execute an order
for a customer account that is big enough to move the market. To take
advantage of this, he does a trade for his own account, and then executes

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

183

the large order. After this has moved the market, he closes out his smaller
trade for a proﬁt. The problem with this situation is that he is acting on
privileged information. This is unethical and generally illegal. In contrast,
the ratio trade uses only public information. It is true that traders with
faster computers or faster connections to the exchange are more easily
able to beneﬁt, but this does not make the situation wrong. This is simply
a case where people are being rewarded for investment in infrastructure.
People who do not like this situation are more than welcome to buy faster
computers.

Flipping

Now we can bluff. Say we know that other traders are looking for these
set ups. Assume the order book is in the state below and the market is one
with a time-stamp priority system.

Bid Size Bid Price Ask Price Ask Size

1,000

100

101

1,000

We place a large order at the offer to make it look like an unbalanced
order book. For example, we could offer 9,000 at 101 to create the order
book below.

Bid Size Bid Price Ask Price Ask Size

1,000

100

101

10,000

Then we bid 100 for 50, so the book is in the state below.

Bid Size Bid Price Ask Price Ask Size

1,050

100

101

10,000

At this point we hope that traders playing the ratio trade will sell the
bid or at least that the bid trades out through random market action (re-
member we are last in the offer queue, so 1,000 futures need to trade be-
fore we get ﬁlled on the offer). If things go according to plan, we get ﬁlled
on our bid because we have led other market participants to believe there
is selling pressure. At this point we pull our offer. Hopefully other traders

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

184

OPTION TRADING

realize no genuine selling pressure ever existed and try to buy back the
futures we sold. We can sell our 50 lots into this demand for a small proﬁt.
Creating fake buying or selling pressure is sometimes known as “ﬂip-
ping” and was employed to great success in the German interest rate fu-
tures complex by Paul Rotter. He was immensely proﬁtable. But many
traders were outraged and thought this was disgraceful and dishonest be-
havior. It was not. It was simply good trading. There was nothing dishonest
about it at all and failure to use all legally obtained information is not hon-
orable. It is just stupid.

If we know someone is employing a certain strategy we can always
proﬁt. Let’s assume that someone is ﬂipping. What do we do? We call their
bluff. Remember that in our example above we showed an offer of 9,000 fu-
tures but we did not really want to sell any. However, in modern electronic
exchanges these orders are real. Someone can always trade them. We are
at risk.

Let’s expand the order book to see more than just the best bids and

offers.

Bid Size Bid Price Ask Price Ask Size

1,050
200
200
200
200
200

100
99
98
97
96
95

101
102
103
104
105
106

10,000
200
200
200
200
200

To call the bluff, buy 11,800 futures up to a price of 105. This leaves the

order book looking like this.

Bid Size Bid Price Ask Price Ask Size

1,000

105

106

200

Now the ﬂipper (whom we assume had 9,000 futures at 101) is sitting
on a marked-to-market loss of 9,000 times 4.5 ticks. Further, it looks like
there is still further buying pressure. Hopefully this creates so much pain
for him that he liquidates the position. We will be waiting for this and can
sell our position into his liquidation.

Obviously real situations are never this clear. Real order books are in a
constant state of ﬂux. However, this cycle of trade, bluff, and counterbluff

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

185

is used in the markets and is the basis for a number of successful high-
frequency trading operations.

Stop Hunting

Market makers and other high-frequency day traders will often try to set
off large stop orders. This is not a matter of inside information or collusion.
Like the trading strategies described above, it is a legitimate way of gaming
the structure of the market. Earlier we discussed the importance of not
placing stops in places where other market participants may expect them.
This is why.

Imagine that we are short the stock ABC. In the past week the stock
has made several attempts to rally above $30 and each time it failed. This
point has been established as a point of resistance. Market makers might
think that there are stops above this point. Their reasoning would be that
shorts think an upper limit has been placed at this point, but if the market
rallies through it then their short position would be wrong. The market will
have changed regimes. If the market gets close to this point, the market
makers will buy stock to get a price print above 30 (remember that stops
will be set off by a single price print). If large stop orders are triggered
the price will sharply gap higher and the market makers can cover their
long positions for a decent proﬁt. If there are no stops they will look to sell
as soon as possible. They are aiming to take a few cents of risk and are
hoping to make ten or ﬁfteen cents of proﬁt. Microsqueezes like this can be
a signiﬁcant source of proﬁt for market makers.

Trading Correlated Assets: The Implied
Volatility Surface

Until now we have considered trading a single asset. Market making con-
sisted entirely of trying to buy the bid then sell the offer (or vice versa) in
this one product. When trading options this will not be the case. Here we
will have a large number of put call pairs of various strikes and maturities.
Market makers do not think of these as separate entities. While it would be
ideal to buy one option and then be able to sell the same one, we cannot
restrict ourselves to doing only this. Instead, market makers think of the
entire implied volatility surface as a single element. Option market making
really consists of working in and out of various spreads.

As we see in Chapter 3, there are many arbitrage relationships that hold
amongst options. These would obviously be a market maker’s ﬁrst choice
when he is looking to trade options against each other. For example, if he
bought a call on the bid, he would be happy to sell a put of the same expiry
and strike on the offer and create a reversal.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

186

OPTION TRADING

y
t
i
l
i
t
a
l
o
V
d
e
i
l

p
m

I

0.6

0.5

0.4

0.3

0.2

0.1

0

410

460

510

560

610

660

710

760

Strike

FIGURE 10.7 The Bid and Ask Implied Volatility Curves for the Google February
Option Expiration at 2 P.M. CST on December 21, 2009 (Calls)

But this type of trade is not generally available. More generally, market
makers need to enter volatility spreads. Instead of thinking about option
prices, traders directly think in terms of the implied volatility surface. This
surface also has a bid and an offer associated with it, corresponding to the
bids and offers of the corresponding options. An example of this is shown
in Figure 10.7.

Note that the bid-ask spread in volatility terms tends to be larger for
far away from the money options. This is because the spread tends to stay
relatively constant in price terms over all strikes, and strikes that are far
from the at-the-money have smaller vega. This implies a larger spread in
volatility terms.

Option market makers try to buy the bid of the implied volatility curve
and sell the offer of the curve. They tacitly assume that the shape of the
curve will stay relatively constant. Clearly this is not true. We see in Chap-
ter 8, that the curve changes both level and shape. But we also saw that the
majority of change was due to the level of the curve, so if a trader can sell
options that are close together (so that the trade is vega neutral), most risk
will have been neutralized. In this regard, a 50 delta, 45 delta spread is far
more stable (and hence a sensible piece of hedging) than a 50 delta, 5 delta
spread. Spreads across months are even more precarious.

When we were discussing making markets on a single instrument, we
needed to decide how much to adjust our value after we had performed a
trade. When we are trading options (or any other set of correlated securi-
ties) we need to decide how much to change the implied volatility of the
traded point, then how much to change all of the other points. A given trade
will not only change the implied volatility of the traded option but also

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

187

all those around it, in degrees that depend on the closeness to the traded
point.

The word “closeness” has been left purposely vague. Generally this
means moneyness or delta, and the curve will move as we discuss in
Chapter 8, but in some situations this simple approximation does not
hold. Sometimes certain spreads have traded in such large size relative to
the other strikes that their value is essentially constant. Implied volatility
curves normally do have fairly smooth shapes, but beyond the limits im-
plied by the no-arbitrage conditions they can take on a lot of strange, lumpy
shapes. These will normally be due to abnormally high open interest in the
strikes involved.

If a trade involves a single option it will generally be fairly obvious
how the trader should adjust. Assume we sell some options that according
to the inventory-based scheme is a big enough trade to completely adjust
of theoretical to match the traded price. If this is the at-the-money option,
we can just move the entire implied volatility curve up to this point.

If the option is not at-the-money we have to attribute some of the move-
ment to a shift of the level of volatility but also some to a shift of the slope
and some to a shift in the curvature. Typically most of the shift is attributed
to the level, less to the slope, and a small amount to the curvature, but for
a single trade this is very imprecise.

When trading a strategy that consists of multiple options, the prob-
lem is even more complex. If we trade a call spread consisting of the at-
the-money call and a 5 delta call should we do all volatility adjustment to
the at-the-money strike on the basis that it will have most of the vega? Or
should we move both options’ implied volatilities? Again, for a single trade
we can make a lot of semiplausible arguments, none of which are com-
pletely convincing.

However, once we have started to accumulate an inventory, things
become unambiguous. I can take one look at a market maker’s position
and tell him what adjustments he needs to make to his theoretical val-
ues. If he is long out-of-the-money puts and short out-of-the-money calls,
then his implied curve is too steep. If he is short teeny calls and puts,
then he is running the volatilities of the wings too low. A market maker’s
inventory will grow in direct proportion to how wrong his theoretical
values are.

It might be tempting to think that a trader’s forecast of the underlying’s
realized volatility could be useful when market-making options. It really is
not. Only over the medium-to-long term is there a real relationship between
realized and implied volatilities. A market-maker needs to be aware of re-
alized volatility, but only for position management purposes. The bid-ask
spread will generally be much too tight for forecasting to directly factor
into the market making process.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

188

OPTION TRADING

The other important issue to consider when market-making options is
that as we are trading a surface rather than a single option, we can be less
reactive to each individual trade. If we buy an option we can look to sell any
other option, not just the one we bought. Clearly selling the same option is
best and then we will look to sell those close to it, becoming progressively
less happy with the sale of options further away.
Option market-making can be summarized as

(cid:1)

(cid:1)

(cid:1)

Buy options below their theoretical value and sell options above their
theoretical value.
When you cannot do both, change your theoretical values so that you
can.
A good rule of thumb is that if you do more than three consecutive
trades of the same sign (e.g., three trades that involve buying vega or
three trades that involve taking on skew risk), you should adjust your
theoretical values.

Practicing: The Trading Game

One of the reasons that trading is difﬁcult is that the learning curve is so
steep. There are no minor leagues to practice in. So it is a constant source
of surprise to me that people starting out do not practice more.

In this section we look at a game that has been used for decades by
market-making ﬁrms to help train people. In addition to improving the trad-
ing techniques discussed in this chapter it helps develop record keeping
skills. Further, as the shouting gets louder, the game takes on a realistically
stressful edge. It is important to play this game for money: Even contracts
worth only a cent a tick vastly enhance the realism.
Let’s assume we have ﬁve people playing.

(cid:1)
(cid:1)
(cid:1)

(cid:1)

Take 30 pieces of index cards and number them from 1 to 30.
Give a card to each person.
The idea is to trade the total held by the participants, so if a trader
thinks the total will be over 75 he might start out by shouting “75 bid!”
When a trade occurs the two traders concerned each write down what
they did. For example, the buyer would write, “Paid 75 for 2 from Joe.”

The unconditional statistics of this game are simple. The mean value
of any ﬁve cards chosen randomly will be 5 × 15.5 = 77.5, with a standard
deviation of 17.97. However, each trader has a unique piece of informa-
tion, his card. For example, if a trader is holding a 1, he knows the sum is
expected to be lower than 77.5; speciﬁcally its new expected value is 65.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

Market Making Techniques

189

This is calculated as 1 + (new mean) × 4, where the new mean is the aver-
age value of the 29 cards numbered from 2 to 30, which is 16.

After a few minutes, trading tends to converge to a market consensus.
Now we give the entire group new information by turning over one or more
of the 25 unused cards.

As a further wrinkle, we can introduce option trading. Players can ask

for markets in calls, puts, and various combinations.

We repeat this process for a set time, then calculate the group’s total
to arrive at a settlement price. At this point all transactions can be settled
in cash. For example, if the settlement price in the example we consid-
ered above were 82, Joe would need to pay 14 cents to the buyer. I would
also strongly recommend that a fairly punitive ﬁne be levied against any
traders whose contracts did not clear correctly. A few trades that cannot be
matched can turn a valuable training exercise into a joke. A $5 ﬁne seems
to work wonders in encouraging trade checking.

SUMMARY

(cid:1)

(cid:1)
(cid:1)

(cid:1)

Most markets are order driven. Here market makers are distinguished
primarily by their trading aims, rather than by any institutionalized ad-
vantage.
A market maker must always be able to trade.
His proﬁt will be determined by the number of trades he makes and the
size of the bid-ask spread.
His biggest risk is the accumulation of inventory.

P1: OTA
c10

JWBT294-Sinclair

May 5, 2010

7:19

Printer: Courier Westford, Westford, MA

190

