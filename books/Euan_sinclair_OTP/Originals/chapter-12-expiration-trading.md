P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

C H A P T E R 1 2

Expiration
Trading

T here are some risks that are unique to expiration. The good news is

that in addition to generating speciﬁc risks, expiration also leads to
some new opportunities for making proﬁtable trades.

Some traders mistakenly believe that the Black-Scholes-Merton (BSM)
model “breaks down” around expiration. This isn’t true. The model can
only “break” if it ever “worked.” Our point of view, that the model is a
framework for organizing thoughts, still applies around expiration. How-
ever, it is more important than ever to understand the limitations of the
assumptions underlying the model, as some of these assumptions are less
applicable than usual.

PINNING

When the underlying settles at, or very close to, a strike at expiration it is
said to have been pinned. This happens far more than we would expect if
the price action were random and the strike prices were nothing special.
For example, if strikes were $5 apart we would expect to be within 10 cents
of a strike 0.2/5 = 0.04 of the time.

I conducted a study of the 30 stocks currently in the Dow Jones Indus-
trial Index and the 100 stocks in the NASDAQ 100. I looked at the num-
ber of times the stock settled within ﬁxed distances of a strike. This was
done from January 2002 until June 2009 (the start date was chosen so that
all of the stocks were priced in decimals). The results are summarized in
Table 12.1.

215

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

216

OPTION TRADING

TABLE 12.1 Pinning in American Stocks

Dow

Distance to Strike

10 cents

20 cents

% of Stocks
Expected % if no pinning
T-score

5.65
4
3.62

9.97
8
3.50

NASDAQ

Distance to Strike

10 cents

20 cents

% of Stocks
Expected % if no pinning
T-score

5.35
4
4.26

9.48
8
3.22

As we can see, pinning is a real effect. A stock is about to expire within
10 cents of a strike more often than we would expect due to chance alone
(the t-scores indicate that these results are statistically signiﬁcant at the 5
percent level).

We also did the same study for all nonexpiration days. These results

are shown in Table 12.2.

In each case the t-score is positive but less than two. This means
that, while there might be a tendency for stocks to settle near strikes, we
have less evidence for this than would normally be considered statistically

TABLE 12.2 Nonexpiration Days

Dow

Distance to Strike

10 cents

20 cents

% of Stocks
Expected % if no pinning
T-score

4.2
4
1.57

8.08
8
0.41

NASDAQ

Distance to Strike

10 cents

20 cents

% of Stocks
Expected % if no pinning
T-score

4.06
4
0.83

8.03
8
0.22

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

Expiration Trading

217

signiﬁcant. Any pinning is certainly less than it is on expiration days. Fi-
nally, other studies have shown that no such pinning effect occurs with
stocks that have no options listed on them.

This suggests that the pinning effect is unique to expiration, and is
somehow affected by the option market. Something happens on this day
that causes the stocks to be “pulled” toward the strike prices.

Pinning occurs often, but not always. Why does it occur at all and why

does it not occur in every stock?

The ﬁrst thing to state is that this effect is not the result of option mar-
ket makers colluding in an effort to have their short option positions expire
worthless. Deliberate manipulation of underlying prices certainly does oc-
cur, and this has been done around expiration. However, this is a costly
exercise as a lot of stock needs to be traded. This generally puts this type
of manipulation beyond the ﬁnancial means of market makers. Also, pin-
ning by deliberate manipulation would be easier in illiquid securities. But
this is not where most pinning occurs. The pinning effect is indeed due to
the activities of market makers but in a more complex way, and unless they
are careful it can easily be to their detriment.

To make the situation as simple as possible, assume that the entire
option market consists of a customer and a single market maker. Assume
that the customer sells an option to the market maker. Many customers
trade options to obtain directional exposure so they will not hedge, or will
at least hedge less frequently than the market maker who will be actively
delta hedging his position. If the underlying is below the strike, the market
maker will be a buyer of the underlying, and if the underlying is above the
strike, the market maker will be a seller. As we approach expiration the
market maker’s gamma will grow if we are close to a strike. His hedges will
become larger. This creates pressure pulling the price toward the strike,
and the effect becomes stronger as the time to expiry decreases.

Note that we will be pulled toward the strike purely from the depen-
dence of delta on time. Assume we are long a 100 strike call and the mar-
ket is trading 96. With ﬁve days until expiration and an implied volatility of
50 percent, these have a delta of 0.25, so we need to be short 25 shares
as a hedge. With three days remaining, the delta is 0.19 so even if nothing
else had happened we would need to buy six units of stock to rebalance
our hedge. This pushes us towards the strike. Alternatively, if we are trad-
ing 104 with ﬁve days left, the call delta is 0.76 and so our hedge is to be
short 76 shares. With three days remaining the delta has changed to 0.81.
Again our hedging has exerted pressure toward the strike. A similar anal-
ysis shows that the same effect holds when we are long puts: the passing
of time causes us to adjust our hedges in a way that moves us toward the
strike.

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

218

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

0.7

0.6

0.5

0.4

0.3

0.2

0.1

0

FIGURE 12.1 Implied Volatility on Expiration Day for Google

This is the implied volatility of the 550 strike on October 16, 2009.

Time

A further factor is that as traders begin to sense which strike we will
settle near, they aggressively sell those options. This causes implied volatil-
ity to collapse and the option holders to gain even more gamma. This im-
plied volatility collapse is shown above in Figure 12.1.

We can see that this effect is due to the underlying price being pinned
to the 550 strike in Figure 12.2. When it becomes obvious that the underly-
ing will expire close to 550, the volatility collapses.

The dynamic hedging carried out by option holders causes pinning. So
for pinning to occur we need large open interest in the option market in
strikes near the underlying price. We also should look for stocks that are
not hard to borrow. These two conditions mean that option holder will

e
c
i
r
P

556

554

552

550

548

546

544

542

FIGURE 12.2 Google Price on October 16, 2009

Time

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

Expiration Trading

219

want to hedge, and that they actually can. The conditions that lead to pin-
ning are summarized below.

(cid:1)
(cid:1)

(cid:1)
(cid:1)

Large open interest in options.
Delta hedging market participants are long at the money options. The
easiest way for a trader to decide that this is the case is to assume
that his position is reﬂective of all of his type of traders. It is nearly
impossible for an active market maker to have the opposite position
from other market makers.
An underlying that is not hard to borrow.
A stock that is a popular vehicle for directional speculation.

There is also some evidence that stocks have a disproportionately large
amount of small returns on expiration day. This would suggest that many
stocks would end up pinned to the strikes that they closed near on Thurs-
day evening.

However, it is also important to note that pinning isn’t the only thing
happening in the market. For example, Google (GOOG) releases earnings
the night before expiration. This will cause a move in the stock price and
it is well known that stocks do not instantaneously adjust to earnings data,
creating post-earnings announcement drift. So Google may move signiﬁ-
cantly during the day and the strike it opens near may not be the one that
it eventually settles near. However, the Google earnings announcement is
a great catalyst for pinning because it means a lot of front-month options
will have been bought for directional speculation. Google is often pinned
(ﬁnishing within 10 cents of a strike about 12 percent of the time), although
picking the pinning strike needs to be done well after the open. Normally
the ﬁnal resting strike begins to become apparent with a few hours of trad-
ing remaining. For many stocks this would be too late to be of direct inter-
est, but because the price of Google shares is so high ($492.48 on Septem-
ber 25, 2009) the options can still have signiﬁcant premium left with only a
few hours left until they expire. This makes Google an excellent candidate
for active expiration trading.

Once it has become apparent that a market is going to be pinned, it
is easy to construct an option position with a good risk reward proﬁle. A
short straddle is often the only practical choice, but ideally we would cap
our losses by using either a butterﬂy or a ratio spread.

PIN RISK

Pin risk occurs when the underlying settles close to an option’s strike
value at expiration. Anyone short these options is exposed to pin risk. The

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

220

OPTION TRADING

speciﬁc risk is that it is impossible to predict whether the option will be
exercised or not. Let’s consider some examples.

Example 1

We are short the 100 calls and the stock settles at 99.98. Theoretically the
calls are not an exercise candidate, as they are two cents out-of-the-money.
Also these calls will now have a delta of zero, so according to a standard
pricing model they will be unhedged. However, at this point we need to
make a purely probabilistic assessment of our chances of assignment. Is
any news coming out? Why would anyone want to pay $100 for an under-
lying that was worth $99.98? There are actually plenty of reasons. Many of
them come down to the fact that the call holder thinks the stock is going
up and will be higher at the next opening. A further consideration is that
by exercising, the call holders will be guaranteed a purchase price of $100
and will not have to take slippage into account.

Example 2

A large customer started buying slightly out-of-the-money bond options on
the day of expiration. He paid a tick for many thousands of puts. After the
bond option traders had sold all they could, traders from other pits were
still begging to sell more. The puts expired out-of-the-money. Then the
holder exercised them. Now the market makers owned the futures. True,
the options were out-of-the-money, so the market makers owned the fu-
tures from slightly below the market. The problem was that they owned so
many that their collective selling pressure would drive the price lower. The
customer had determined that he could buy the puts for less than the mar-
ket impact cost of liquidating the position. As always, if something looks
too good to be true, it probably is.

Note that we are exposed to pin risk whenever we are short any op-
tions with a strike near the underlying price. For example, if we are long
20 calls and short 10 puts of the at-the-money strike we are still exposed
because of the short puts, even though we are net long options. Put-call
parity cannot save us from pin risk.

To gauge the magnitude of pin risk, we have to measure two things.

1. What is the average move from one close to the next open? This is the
amount that the position we are given could go against us. Of course it
could also go in our favor, but as we are talking here about risk (or un-
certainty) we need to think about the average magnitude of the move.
2. What is the likely market impact of those with positions due to assign-

ment having to unwind them? This will always go against us.

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

Expiration Trading

221

These costs can be signiﬁcant and sensible traders will often try to re-
move the possibility of pin risk by paying to liquidate positions in the days
before expiration. Traders should be very wary if the front-month conver-
sions (or reversals) start to trade at what look to be silly prices. This is
generally due to people trying to avoid pin risk.

Note that because pin risk is caused by the possibility of a trader re-
ceiving an unplanned position in the underlying that he then needs to liq-
uidate, it is not an issue with cash-settled options. Here we receive cash
for the intrinsic value of any expiring options. Cash does not need to be
unwound or liquidated when the market reopens. However, cash-settled
options have their own expiration wrinkle.

FORWARD RISK

With most options, when an in-the-money option expires we receive
the corresponding position in the underlying (a long position for long
calls, short position for long puts, short position for short calls, and a
long position for short puts). As we will be holding an offsetting po-
sition in the underlying as a hedge, after expiry we will have no net
position.

This is not the case with cash-settled options. Here we generally hedge
with a future or another traded asset, but at expiry we receive cash. So
our expiration position does not offset our hedge. If we don’t want to have
a directional position we need to ﬂatten our option deltas in the expiring
month.

Example

We are long 100 deep in-the-money April Eurostoxx (ESX) calls. Our best
hedge is the June future, so we are short 100 of these. At April expiration,
the calls will convert into cash and we will be short 100 futures. To avoid
this, we will try to work out of the position by actively looking to sell calls
and buy futures, or by using a broker to ﬁnd a counterparty with the op-
posite position who is also looking to unwind. Note that, unlike pin risk,
forward risk applies to any in-the-money options and it not conﬁned to
times when we are expiring near a strike.

EXERCISING THE WRONG OPTIONS

Failing to exercise options will
shouldn’t be exercised can lose you a lot more.

lose money. Exercising options that

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

222

Example 1

OPTION TRADING

Options on the DAX index did not always exercise automatically if they
expired in-the-money. The trader had to actively exercise any options he
wanted to have exercised. At one expiration, a trader (from a large and
respected American market making ﬁrm) exercised all of his options, not
just those that were in the money. To see the scale of this disaster, remem-
ber that at this time the DAX was trading around 2,000 and strikes were
listed with a range from 600 to 3,000. A tick was 10 Deutschmarks, so each
3,000 call that was exercised would cost around 10,000 DM. Now remember
that a typical option market maker would have large positions in such out-
of-the-money options (often as parts of spreads). This was a multimillion
dollar error.

Example 2

FTSE options also had to be manually exercised. Somewhat unusually for
cash-settled index options, these had both American and European op-
tions listed on the exchange. One trader (from a not-so-large and not-so-
respected market making ﬁrm) exercised not just his expiring in-the-money
options but also those in the second month. This means he lost a month’s
worth of volatility value: an error costing several hundreds of thousands of
pounds.

Example 3

On Friday, September 18, 2009, Lorillard (LO) was trading around $73.6. A
few minutes before the market closed and the September options would
expire, a buy order for 1.5 million shares hit the market and pushed the
price to $75.3. This meant that the 75 calls were now in-the-money and
would be automatically exercised. But would it really be a good idea to
pay $75 for something that until a few minutes previously was worth $73.6?
About 67 percent of the option holders exercised (or, more accurately, they
failed to not exercise). As the options were so far out-of-the-money imme-
diately prior to expiration, their delta would have been practically zero, so
no one would have been carrying any hedge against them. So traders who
were assigned on their short options were now short the stock. On Monday
it opened at $74.66 and they could cover for a windfall proﬁt.

Was it the trader who actually made these errors? This would be un-
likely. Equity options expire on Fridays and traders are far too busy on
Friday evenings to stay in the ofﬁce doing bookkeeping. These were al-
most certainly errors by a junior trading assistant. But would either of these
ﬁrms have allowed the same assistant to make trades that could possibly

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

Expiration Trading

223

lose close to this amount? Again, risk management isn’t very exciting. Much
of it is boring and menial. But that doesn’t mean it isn’t important.

IRRELEVANCE OF THE GREEKS

As expiration approaches, the usefulness of most of the Greeks as risk mea-
sures diminishes. Vega and rho become irrelevant, as they tend toward zero
as time to expiry tends toward zero. More crucially, gamma and theta be-
come quite misleading.

At the moment of expiration, gamma is inﬁnite if our option is at-the-
money and zero elsewhere. This is because we are exactly at the point
where the option changes from being equivalent to an underlying position
to being worthless. Its delta will be ﬂipping from one to zero as the underly-
ing price crosses the strike. In order to avoid incurring enormous hedging
costs, the trader should stop thinking in terms of continuous delta hedging
and instead wait until he is reasonably sure the option delta has reached its
expiring value and then hedge. This isn’t as alarming as it sounds, as this
will probably involve only a move of less than a dollar.

Theta also becomes misleading. The lessening of relevance of theta
starts earlier than gamma, often producing fairly bizarre numbers several
days before expiry. The major issue here is that theta has been normalized
to show decay of option value over the period of a day. Normally this is a
good thing as it converts theta into a directly relevant number, but close
to expiry it becomes senseless as the theta changes too quickly over the
period of a day.

Example

We are long the 100 call on a stock that is trading at $100, with an implied
volatility of 50 percent and rates of zero. The theta of this option for the
ﬁve days before expiration is shown in Figure 12.3.

This might not seem unreasonable, until we look at the value of the

option on the same time scale. This is shown in Figure 12.4.

With one day left we have a theta of –1.17, but the entire value of the
option is only 0.466. Clearly our decay cannot be more than the option
value. This problem is caused by the fact that theta is the slope of the op-
tion value when it is a function of time, but it is generally expressed as the
change over a period of a day. Near expiration, theta is changing so rapidly
that this gives nonsensical answers. If we are pricing options using a nu-
merical method, this should not be a problem, as the times step we use to
calculate theta can be made arbitrarily small (no matter what time period
we use to express theta).

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

224

OPTION TRADING

a
t
e
h
T

0

– 0.2

–0.4

– 0.6

–0.8

–1

–1.2

–1.4

0

1

2

3

4

5

6

Time (days)

FIGURE 12.3 Theta as We Approach Expiry

EXPIRING AT A SHORT STRIKE

Option traders have always held that it was the ideal situation to expire at
a short strike. Even more speciﬁcally, they want to move through longs
to shorts. This is an interesting example of a situation where theoreti-
cally traders are incorrect but in the real world they have a point. Let’s
go through the idea.

The most naive expression of this idea is that by expiring at a short
strike the trader will receive the entire option premium as the option ex-
pires worthless. This is certainly true, but it is equally true that if the un-
derlying whips around while we are long options, we can make money.

2.5

2

1.5

1

0.5

e
u
l
a
V

l
l
a
C

0

0

1

2

3

4

5

6

Time (days)

FIGURE 12.4 Option Value as We Approach Expiry

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

Expiration Trading

225

In fact, one of the central results of Chapter 11 is that, while expiring at
a strike dramatically increases the volatility of P/L, we make money if we
are long implied volatility and realized is higher, or if we are short implied
volatility and realized is lower. This rule applies equally at expiration or at
any other time.

However, in the real world things are more complicated. First, if we
are long options we will dampen realized volatility with the market impact
of our delta hedging. This makes it rare that we will be at a strike and
realized volatility will be high: our presence in the market makes this so.
But if we are at a short strike and we gently settle there, then clearly the
implied volatility will have been higher than realized. Almost by deﬁnition
this is a favorable outcome. This situation is also vastly simpler to hedge,
and hence capture the volatility: we just wait and hope.

The situation can be summarized as follows.

(cid:1)
(cid:1)

(cid:1)

(cid:1)

(cid:1)
(cid:1)

Near expiration the practicalities of hedging dominate the market.
Hedging a long position where we are crossing a strike will dampen
volatility.
Hedging a short position where we are rapidly crossing a strike will
increase volatility.
Hedging a short position where we are slowly settling to a strike will
not impact the market as it simply involves waiting and hoping.
We want to be in a position where we don’t need to hedge at all.
This ideal is achieved by going through longs to shorts.

Experienced traders often have important information to convey. What
they say may be true, but the reasons they give can be incorrect. This is a
problem, but we have no choice but to persevere. If you were searching for
water in a desert, would you listen to the advice of a Bushman who thought
water was the tears of the gods, or a geologist who worked in a university
in another country?

SUMMARY

(cid:1)

(cid:1)
(cid:1)
(cid:1)

At expiration an option trader’s hedging activity can dramatically alter
the dynamics of the underlying.
Generally, this will occur in a way that hurts the dynamic hedger.
Pinning is a real effect.
Remember what the option’s underlying is, and what the options are
hedged with. If these are not the same, work to unwind as many for-
wards as possible.

P1: OTA
c12

JWBT294-Sinclair

May 5, 2010

7:21

Printer: Courier Westford, Westford, MA

226

