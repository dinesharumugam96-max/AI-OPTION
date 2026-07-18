P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

C H A P T E R 2

Introduction to
Options

No one said life would be interesting.

—My parents

Boring is good.

—“Squid,” with 15 years’ worth of option-trading
experience

T he fact that many people try to trade without understanding basic

contract speciﬁcations has been illustrated several times in the ETF
space recently.

Consider the case of the ultra-short ETFs. These are funds designed
to return a multiple of the negative daily return of an index. They do this
fairly well. However, due to the ways that returns compound, they will not
deliver the negative return if we look over a longer period. Table 2.1 looks
at the returns of FXI and FXP (which is intended to deliver negative two
times the daily returns of FXI) in October and November of 2008.

We can see from this data that the ETF does a reasonable job of deliver-
ing the negative two times return each day. The relationship is not perfect,
as FXP actually averages −1.75 times the daily return of FXI. This is mainly
due to the large bid ask spread slightly distorting the closing prices. But the
important point to notice is that over the full period, the FXI total return
was 9.0 percent and FXP returned −49.2 percent. This is clearly nowhere
close to negative two times the return of FXI. This is not due to any ne-
farious activity on the part of the fund manager. It is purely the effects of
compounding.

7

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

8

OPTION TRADING

TABLE 2.1 FXI and FXP

Date

10/27/2008
10/28/2008
10/29/2008
10/30/2008
10/31/2008
11/3/2008
11/4/2008
11/5/2008
11/6/2008
11/7/2008
11/10/2008
11/11/2008
11/12/2008
11/13/2008
11/14/2008
11/17/2008
11/18/2008
11/19/2008
11/20/2008

FXI

19.29
23.15
22.34
25.48
24.99
25.28
27.02
24.48
22.54
25.43
26.43
24.88
23.92
27.47
24.98
24.93
24.11
22.13
21.02

FXI %
Returns

20.01
−3.50
14.06
−1.92
1.16
6.88
−9.40
−7.92
12.82
3.93
−5.86
−3.86
14.84
−9.06
−0.20
−3.29
−8.21
−5.02

FXP

183.01
118.7
115.48
87.03
89.00
86.00
75.20
87.00
101.99
76.32
69.50
76.66
82.58
60.40
69.68
69.96
74.61
86.23
93.00

FXP %
Returns

−35.14
−2.71
−24.63
2.26
−3.37
−12.56
15.69
17.23
−25.17
−8.94
10.30
7.72
−26.86
15.36
0.40
6.65
15.57
7.85

Compounding daily leveraged returns is not the same as delivering a
leveraged return over any arbitrary period. This is a mathematical fact. A
fabricated example might make the effect clear. Consider two ETFs, X and
Y. Y is designed to deliver twice the daily return of X. They initially both
trade at $100. On the ﬁrst trading day, X rallies by 10 percent to $110 and Y
accordingly rallies 20 percent to $120. On the second day, X drops back to
$100. This is a decrease of 9.09 percent. Y drops by 18.18 percent, as it is
designed to do. However this brings the price of Y to $98.18. So after two
days, the ﬁrst ETF is unchanged and the second has lost 1.82 percent. This
effect is path dependent and is exacerbated by high volatility.

This should be perfectly obvious to anyone who has read the prospec-
tus. The funds are designed to deliver leveraged, daily returns. They do
this. That this relationship does not hold over longer periods is not the
fund manager’s fault. The fact that customers thought that this should hap-
pen is their fault. They did not do their homework. However, the trading
chat-rooms and message boards indicated that there were plenty of people
who were eager to blame others for their ignorance.

This can never happen to a professional. You simply must know all

details of your instrument’s speciﬁcations.

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

Introduction to Options

9

This chapter will test your ability to grind through some fairly dull ma-
terial. It is, however, vital material. You can forget about exploiting the
nuances of trading if you do not know the basic contract speciﬁcations.

OPTIONS

Options are a type of derivative. A derivative is a ﬁnancial instrument
whose value is derived from the value of another asset: the underlying. An
option gives the option owner the right, but not the obligation, to buy or
sell the underlying asset at a speciﬁed price any time during a designated
period or on a speciﬁed date. To gain this right, the owner pays the seller a
payment called the option premium.

The fact that an option holder is under no obligation to do anything is
worth stressing. The owner of an option can also choose not to exercise
the option and to let it expire worthless. This creates an asymmetry that
is one of the great appeals of options. The owner can beneﬁt from a fa-
vorable move in the price of the underlying, yet does not suffer due to an
unfavorable move.

The seller takes the opposite side of this risk in return for the premium.
He is obligated to fulﬁll the terms of the contract if the owner exercises it.
Because options are contracts they can be created without limit (At
least this is true in theory. In reality, a market participant’s position will
be limited by his ability to collateralize it). An option market can never
be cornered, and a seller does not have to borrow an option from another
person in order to short it.

SPECIFICATIONS FOR AN
OPTION CONTRACT

The speciﬁcations that deﬁne an option contract are: option type, underly-
ing asset, strike price, expiration date, exercise style, and contract unit.

Option Type

There are two basic types of options, calls and puts. A call option gives
the holder the right, but not the obligation, to buy the underlying asset
at a predetermined price on or by a certain date. A put option gives the
holder the right, but not the obligation, to sell the underlying asset at a
predetermined price on or by a certain date.

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

10

Underlying Asset

OPTION TRADING

Options are available on a number of underlying assets including stocks,
indices, and various futures. The underlying asset of a stock option is a
certain number of shares of the underlying stock. The underlying asset of
an index option is an amount of cash equal to some multiple of the index
value (this is sometimes referred to as cash settled). The underlying asset
of a futures option is a future.

Strike Price

The strike, or exercise, price is the price at which the option owner can
buy or sell the underlying asset.

Expiration Date

The expiration date is the last date on which the option exists.

Exercise Style

The two most common exercise styles are American and European. Amer-
ican options can be exercised at any time before the expiration date (or
more practically at a given time on any trading day before the expira-
tion date), while European options can be exercised only on the expira-
tion date. Bermudan options, so named because they fall somewhere be-
tween American and European, can be exercised on a given number of
days before the expiration date. There are many other options named for
geographical areas (for example, Asians, Russians, Israelis, Hawaiians, and
Parisians), but these refer to features other than exercise style.

Contract Unit

The contract unit is the amount of the underlying asset that the option
owner can buy or sell upon exercise. In the United States, the contract
unit for individual stock options is usually 100 shares of stock. For index
options, it is an amount of money equal to $100 times the index. For futures
options it is one futures contract.

So if a stock option is traded at a price of $3.00, the buyer would need

to pay $3 × 100 for each option.

Traders need to be aware of how the contract units and strike price for
equity options can be adjusted as a result of corporate actions. If a stock
undergoes an integer split, the number of open contracts increases by the
split factor, and the stock price and strike price will decrease. For example,

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

Introduction to Options

11

if the stock splits two-for-one, the split ratio is two, so the strike and under-
lying both halve while the number of open contracts doubles. However, if
the split is not by an integer ratio, the contract unit increases and the num-
ber of open contracts remains unchanged. For example if the stock splits
in a 3 to 2 ratio, the contract unit increases to 150 shares, while the stock
price and strike price decrease by two thirds. In each case the product
of open contracts, contract units, and the strike price remains constant.
Other corporate actions such as special dividends, recapitalizations, and
rights offerings will be treated in similar fashion.

USES OF OPTIONS

Options have nonlinear payoffs. This allows users to create risk reward
proﬁles that are speciﬁcally tailored to their needs (or at least their wants).
We look at these strategies in Chapter 6. We also see (in Chapter 4) that the
theory of option pricing uses the idea that we can replicate an option po-
sition by dynamic trading in the underlying, but this is generally expensive
and in practice has many limitations. It also requires continuous monitor-
ing and specialized knowledge. For these reasons, options are not redun-
dant securities. They give traders the ability to do new things.

Option trades can usually be split into hedging trades or speculative
trades. Hedges are designed to mitigate current risks, while speculation is
designed to create proﬁts. In practice the distinction is one of degree rather
than type.

We will spend most of the rest of this book discussing the uses of op-
tions. Here we give some simple examples of using options for directional
trading, hedging, volatility trading, and as part of a structured product.

Hedging a Long Position with a Put

If we have a long position in the underlying, we can protect ourselves
against its price falling by purchasing a put.

For example, we own 1,000 shares of Microsoft (MSFT), which is cur-
rently trading at $22. We are worried that it may fall in the short term so we
purchase 10 of the one-month $20 puts for a price of $32 each (the quoting
convention gives the price as option per share, so these would be offered
on the exchange as 0.32). As each option has a contract unit of 100 shares
this means we have secured the right to sell all of our shares for $20 for the
next month. This is exactly the same as buying insurance.

A fair question at this point is “If the owner thinks the shares are going
to fall, why don’t they just sell them?” The simplest answer is that maybe

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

12

OPTION TRADING

they can’t. An analogous question is, “If you think your house is going to
burn down why not just sell it? Why buy insurance?” The reason is that
you need somewhere to live. Further, you hope that even though you have
insurance, your house won’t burn down. Similarly, sometimes people own
large blocks of stock that they cannot sell. During the dot-com boom, a
number of companies were acquired in all stock deals where the company
owners were given stock in the acquiring company but not allowed to sell it
until a certain lock-up period was over. So they would buy puts as a hedge.
They hoped that the puts would expire worthless just as we do when we
buy house insurance.

This is the simplest way of seeing the fallacy in methods that use the
number of outstanding puts or calls to predict the direction of an underly-
ing security. Just because a trader owns some puts does not imply that he
expects the underlying to fall. There are too many ways of using options
to tell.

It might also be that puts are the cheapest way of protecting the posi-
tion. The owner could enter a stop order with a broker directing him to sell
the shares if the price dropped below $20, but stops have a slightly differ-
ent payoff to a put. A stop will always be executed if the price reaches a
certain level. An option holder may decide not to exercise his option and in
fact will usually not do so as soon as the exercise price is reached. Options
can act as a stop but they are not the same as a stop order in the underlying.
Although the theory of option pricing is based on the idea that we can
replicate an option position by dynamically trading the underlying, this is
just an approximation. In practice the subtle distinctions between option
behavior and the behavior of the replicating strategy are where profes-
sional traders can make money.

Buying a Put (Call) to Speculate on a Fall (Rise)

If we think a stock will fall (rise) we can buy a put (call). This gives us the
possibility of making a large proﬁt and only exposes us to the loss of the
option premium. Further, by purchasing out of the money puts (calls) (op-
tions that would be worthless if exercised against the current underlying
price) we give ourselves more leverage than we could obtain by shorting
the underlying directly.

Buying a Call as a Hedge

Sometimes our risk is not that an asset will decrease in price. If we are a
mortgage provider we will be at risk if interest rates decline. Someone with
a ﬁxed rate mortgage will want to reﬁnance if rates fall. The borrower has
the option to reﬁnance, so the lender is short this option. He can hedge this

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

Introduction to Options

13

by buying bond calls (a bond goes up if interest rates go down). His risk is
that bonds increase in value, so the call is a hedge.

Creation of Structured Products

When options are available and liquid, it is possible to use them to create
products that are speciﬁcally designed for certain classes of investors. An
example is the equity-linked note.

Investors are torn between fear and greed. The ideal product is one
that allows us to participate in an investment’s upside while giving them
protection against price falls. It is possible to use vanilla options to con-
struct such a product.

As an example, let’s consider the construction of a principal protected,
equity-linked note. This product guarantees that at its maturity the holder
will receive his principal plus a return that is tied to the performance of
an equity index, which we assume initially has a level of 1,000. The note-
holders will participate in the return on the index once it increases by more
than a certain percentage.

Now the structuring ﬁrm (generally a bank or investment fund) will
take the interest on the principal and use it to buy calls. Assume that this
interest income can buy the one-year calls with an 1,100 strike. At the end
of the year, if the index is below this level, the note holder gets his money
back. Above this level he will make money as the stock market rises.

Investors love these products because they can be carefully tailored to
match their psychological concerns about money. People tend to be scared
of losses and resentful if they miss out on large market rallies. On the other
hand, the note issuers can make money on these products by taking in a
structuring fee that is bigger than their transaction costs. This is a case
where both parties beneﬁt.

Volatility Trading

By trading options and dynamically hedging them with the underlying, a
trader can take a position that is dependent only on the difference in volatil-
ity implied by the option market and the volatility that actually occurs in
the underlying during the lifetime of the option.

This can either be used as a stand-alone strategy or to manage the risk

in a market maker’s position.

Structured Product Arbitrage

Many ﬁnancial products contain options or option-like features. We
have already mentioned the prepayment option that is present in most

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

14

OPTION TRADING

mortgages. Another example is a convertible bond. This is a bond where
the holder receives a slightly lower coupon than a similar but nonconvert-
ible bond, but has the right to convert the bond into the stock of the issu-
ing company at a ﬁxed price. This position could be replicated by buying a
bond and a call option. As these positions are the same, they should have
the same price. If the price of the components diverges sufﬁciently from
that of the convertible bond, we can proﬁtably sell the real bond and buy
the synthetic one, or vice versa.

MARKET STRUCTURE

Exchanges can have slightly different structures both on the trading side
(ﬂoor trading, electronic or hybrid, market maker or specialist, continu-
ously quoted or response to request, etc.) and in their corporate structure
(ownership by members, banks or the public, etc.). There is no way we can
cover all of these extensively. This would be boring and fairly pointless. A
trader should understand how the general process works and then check
on the details of his own markets. Here we will examine the structure of the
United States equity option market because it is deep, broad, likely to be
useful to most readers, and it is the market with which I am most familiar.

An Option Account

In order to make an option trade, a trader must open an account with a
broker. To do this, he must complete the following documents.

(cid:1)
(cid:1)
(cid:1)

A securities account agreement
An options account agreement
The OCC (The Options Clearing Corporation, whose role we will look
at later) risk-disclosure agreement, “Characteristics and Risks of Stan-
dardized Options”

After this, the trader can place an order.

An Option Order

When placing an order, the trader must specify several things. The order
could either be given to a broker over the phone (in which case give the or-
der and have him repeat it to conﬁrm that there are no mistakes) or through
the trading software. The trader must specify the following.

(cid:1)
(cid:1)

Whether the trade is a buy or a sell
Whether we are trading a call or a put

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

Introduction to Options

15

(cid:1)
(cid:1)
(cid:1)
(cid:1)
(cid:1)
(cid:1)

The number of option contracts
The underlying stock
The strike
The expiration month
The account number
Whether the option is a market order or a limit order. A market order
is one that will be executed as soon as the order reaches the exchange.
A limit order will only be ﬁlled at the speciﬁed price (or better). A limit
order may also have further limitations placed upon it such as how
long it is to be effective.

Market Execution

Once the brokerage ﬁrm receives the order, it either sends it to a ﬂoor bro-
ker (for an open outcry exchange) or routes it to the exchange computer
(for an electronic exchange). The actual mechanics of the trade depend on
the type of exchange.

In an open outcry exchange, the order will be yelled into the pit that
trades options on the appropriate stock. For example, “I need a market for
March 20 calls on Microsoft!” Market makers (traders who aim to make
money by collecting the bid-ask spread) respond with a bid price and an
ask price: “One bid at one point one.” Then the broker shows his size and
direction of the customer’s trade, “I’ll pay one point one for 100.”

In an electronic exchange there will be a continuously posted bid and
offer for each price. Here the customer will see the current price on his
trading software and can enter his order directly, just as he would if he
was trading a stock with an online brokerage.

Currently there are six U.S. equity option exchanges.

1. Boston Options Exchange, Inc. (BOX)
2. The Chicago Board Options Exchange (CBOE)

3. The International Securities Exchange (ISE)
4. NASDAQ Options Market (NSDQ)

5. NYSE Alternext U.S.
6. The Philadelphia Stock Exchange (PHLX)

These markets are linked together on a real-time basis through a net-
work capable of transporting orders between each market. This obligates a
market maker (or specialist) either to match another exchange’s price for
an order or else route the order to the exchange offering the best price.

The prices at which the options are quoted and traded must be multi-
ples of some minimum amount that is set by the exchange. This minimum

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

16

OPTION TRADING

price ﬂuctuation is known as a “tick.” Depending on the stock this is either
$0.05 or $0.01.

At exchanges with a specialist system, things are slightly different. The
specialist is a market maker who also operates as the order book ofﬁcial.
As market makers, they fulﬁll the dealer function by maintaining inven-
tory and trading for their own accounts. As order book ofﬁcials, they fulﬁll
the broker function by accepting and executing the customer limit orders.
However, unlike an order book ofﬁcial at the CBOE, the specialist is not re-
quired to show the limit orders to other members. Other traders will also be
present, but being the specialist is enormously advantageous. The advan-
tage is so great that most futures exchanges speciﬁcally prohibit brokers
from also trading for their own accounts. In fact, I have not seen any re-
cent research from a disinterested party that shows or even suggests the
superiority of the specialist system. Its only defenders are the specialists
themselves.

There is also another market that operates in parallel with the ex-
changes. This is the “call-around market” where interdealer brokers call
a number of market makers and try to obtain a price before trading with
the winning market maker on the exchange. This is standard practice for
large orders. It is also of slightly murky legality as most exchanges forbid
prearranged trades. It seems that they are happy to ignore the prearranging
when it happens on private phone lines.

Clearing and the Option Clearing Corporation
(the OCC)

The clearing-house is an organization that ﬁlls the role of a centralized com-
mon counter-party. Instead of traders trading directly with each other, one
sells to the clearing-house and the other buys from it. This has two great
advantages:

(cid:1)

(cid:1)

Traders no longer worry about other traders’ credit worthiness. The
clearing-house is the counter-party to all trades, and a clearing-house
is far more credit worthy than any individual trader or trading ﬁrm.
To close out a trade, a trader does not need to trade with any particular
trader. This greatly increases liquidity.

The United States equity options market is served by a single clearing-
house, the Options Clearing Corporation (the OCC), which the exchanges
collectively own. When a trade is executed on an exchange, it is reported
to the OCC. First the buyer and seller conﬁrm the trade details with the

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

Introduction to Options

17

brokerage ﬁrms involved. If the brokerage is a clearing member, it directly
reports to the OCC. If the brokerage is a nonclearing member then it must
report through a clearing member. To become a clearing member, the bro-
kerage must be an exchange member and also fulﬁll higher capital require-
ments than a nonclearing member. After receiving trade notiﬁcation, the
OCC makes sure that both sides agree. At this point the OCC becomes the
buyer from the original seller and the seller to the original buyer. The ap-
propriate cash transfer happens on the next business day.

The Over-the-Counter Market (OTC)

Over-the-counter trading refers to trades that are conducted directly be-
tween the counterparties without an exchange as an intermediary. There is
one main beneﬁt to trading this way:

(cid:1)

(cid:1)
(cid:1)

(cid:1)

(cid:1)

The terms and conditions of the contracts can be negotiated so that
they more closely hedge the exposures of the customer. This may be as
simple as choosing a strike or expiration that does not match that listed
on the exchange, or it could involve several underlyings, a nonstandard
payoff, and options whose existence is triggered by some other event
(these are known as “knock-in” options).

There are also some disadvantages:

The counterparties are exposed to credit risk.
The trade needs to be closed out with the same counterparty, and it is
unlikely that the side that needs to close will get a good price due to
lack of dealer competition.

There are also some things that are of dubious beneﬁt to the public:

The market is not transparent. This leads to worse prices. In fact, the
banks that were active in the OTC market deliberately kept many prod-
ucts (e.g., variance swaps and credit default swaps) off the exchanges
to keep prices free of unnecessary competition.
There are no universally enforced levels of collateral that need to be
posted. This can lead to banks taking more risk than they can handle.
Much of the subprime crises could have been avoided if the instru-
ments involved were cleared through an exchange and therefore had
to be properly collateralized.

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

18

OPTION TRADING

Exercise and Assignment

When an option holder exercises an option, the seller must fulﬁll his con-
tractual obligations. If the option is a call, he needs to deliver shares. If it is
a put, he must purchase shares at the strike price. The exerciser is required
to pay the strike price if he exercises a call or to deliver the shares if he has
exercised a put.

In order to exercise, a trader must submit an exercise request though
a clearing member ﬁrm to the OCC. This must be received between 10 A.M.
Eastern Time and 8 P.M. Eastern Time before the last trading day. On ex-
piration day notice must be received by 5:30 P.M. Eastern Time. However,
on the expiration day, the OCC will automatically exercise all options that
expire in the money, unless the clearing member gives instructions to the
contrary.

When an option is exercised the OCC randomly assigns the obligation
to a clearing member with the corresponding short position. This clearing
member then assigns the obligation to one of its customers. The underlying
shares must be delivered by 1 P.M. ET on the third business day after the
OCC has accepted the exercise notice.

Trading Costs

Costs are incurred at several points in the trading and clearing process.
Whenever an option is bought or sold, a commission is charged by the bro-
ker. Similarly, commissions are charged on the amount of stock that is
required to be bought or sold, when an option is exercised. Fees are also
charged by the exchanges and clearing ﬁrms each time they handle a cus-
tomer’s order.

Margin

In the options markets the term margin has a different meaning from its
use in the stock market. To buy stocks “on margin,” a trader provides at
least 50 percent of the necessary cash and borrows the rest from his broker.
In the option markets, margin refers to the cash or securities that a trader
posts as collateral to guarantee that he can fulﬁll his obligations under the
options contract. Minimum margin requirements are set by the OCC, but
individual brokerage ﬁrms often charge more than this.

There are two types of margining to consider: strategy-based margin
and portfolio margin. Strategy-based margin is more conservative (from
the point of view of the brokerage ﬁrm) and is usually applied to customer

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

Introduction to Options

19

accounts. Portfolio margin is the standard for market-maker accounts, but
since April 2007, some classes of stocks have been approved for this type
of margining for all customer accounts.

Strategy-Based Margin This consists of a number of rules designed to
insure the broker against the worst-case scenario for each type of position.
Instead of giving every possible case, we will consider some of the more
common positions.

LongCallsorPuts An option must be paid for in full. It is illegal to borrow
money to ﬁnance the purchase.

ShortCallsorPuts The margin is the greater of:

(cid:1)

(cid:1)

The proceeds of the sale plus 20 percent of the value of the underlying
minus the amount the option is out of the money; or
The proceeds of the sale plus 10 percent of the value of the underlying.

The proceeds of the sale can be applied to the initial margin require-

ment.

Example: We sell the 105 call for 3.00 when the underlying is at 100.

First we calculate the greater of

$100 × 3.00 + 0.2 × $100 × 100 − $5 × 100 = $1,800

$100 × 3.00 + 0.1 × $100 × 100 = $1,300

So the total margin is $1,800 − $300 = $1,500.

Short Calls and Long Stock (a Covered Call) The margin is 50 percent
of the value of the equity. The proceeds of the call sale may also be applied
to reduce the necessary margin. No extra margin is required for the call be-
cause any losses due to the option will be offset by an increase in the equity.

Portfolio Margin This margining method uses a pricing model to cal-
culate the loss of a position at different underlying prices above and below
current stock price. The largest loss identiﬁed is the margin of the position.
Stock positions are tested with price changes of up and down 15
percent. Small cap broad-based indices are tested with 10 percent price
changes, and large cap broad-based indices are tested with a move of down
6 percent and up 8 percent. The range is divided into eight equal units, and
the loss on the position is calculated at each of the eight points and the two
high and low points.

P1: OTA
c02

JWBT294-Sinclair

April 21, 2010

13:53

Printer: Courier Westford, Westford, MA

20

(cid:1)
(cid:1)

(cid:1)

OPTION TRADING

This is the basic method but there are several adjustments applied.

There is a minimum margin of $37.50.
“Similar” classes such as SPX and OEX options are assumed to have
offsetting risks.
In addition to the underlying price shift, a volatility shift can also be
applied.

SUMMARY

(cid:1)

(cid:1)

You should never make a trade until you fully understand the contract
speciﬁcations.
When making a trade, err on the side of overchecking the contract
details.

