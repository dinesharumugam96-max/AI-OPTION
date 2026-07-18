P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

C H A P T E R 6

Option
Strategies

O ne of the appealing features of options is that we can use them to

create positions that reﬂect speciﬁc views of the underlying mar-
ket. If we were limited to trading the underlying we could only ex-
press straightforward views such as being bullish (buying the underlying)
or bearish (shorting the underlying). With options we can do much more.
In this chapter we see how to do this.

When looking for an options strategy, there are three main things to

consider:

1. Our forecast of the direction of the underlying.

2. Our forecast of the volatility of the underlying.
3. The amount of risk we are willing to take.

These are not the only considerations. As we have seen, option values
also depend on interest rates and dividends, so these should also be con-
sidered. However these will generally be of far less importance than the
three factors listed so can be taken into account last.

FORECASTING AND
STRATEGY SELECTION

Bullish Underlying Forecast

If we are bullish we expect the underlying to rise. In this case we want
to select an option strategy that proﬁts when the market rises. So these
strategies need to be long delta.

89

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

90

OPTION TRADING

Bearish Underlying Forecast

If we are bearish we expect the underlying to fall. In this case we want to
select an option strategy that proﬁts when the market declines. So these
strategies need to be short delta.

Neutral Underlying Forecast

In this case we either expect the underlying to remain in a tight range or
we could have no opinion about the underlying at all. So we either design
an option position that proﬁts when the underlying remains range-bound
or we are using options for a different purpose altogether. This could be
trading volatility, hedging another exposure or implementing an arbitrage.

Volatility Forecast

As we brieﬂy mention (in Chapter 4) and also discuss at some length (in
Chapters 8 and 11), there are two types of volatility that options traders
need to consider: realized volatility and implied volatility. A realized volatil-
ity forecast means that we are expecting the underlying’s volatility to be-
have in a certain way. This forecast is expressed through a gamma position.
An implied volatility forecast is a statement about the value of the options
we are trading. This forecast is expressed through a vega position. A sim-
ple option position will generally have the same sign in gamma and vega,
but this is not always true and the difference between implied and realized
volatilities is a crucial one and should never be ignored.

Increasing Realized Volatility

Here we either expect the underlying’s volatility to rise or at least that the
underlying will be more volatile than is predicted by the option market. In
this case we want to select an option strategy that proﬁts from increased
choppiness. These strategies should be long gamma.

Increasing Implied Volatility

Here we expect the implied volatility to rise. In this case we want to select
an option strategy that increases in value when implied volatility increases.
These strategies should be long vega.

Decreasing Realized Volatility

Here we either expect the underlying’s volatility to fall or at least that
the underlying will be less volatile than is predicted by the option market.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

91

In this case we want to select an option strategy that proﬁts from a range-
bound market, or when the underlying becomes less choppy (“quieter”).
These strategies should be short gamma.

Decreasing Implied Volatility

Here we expect the implied volatility to fall. In this case we want to se-
lect an option strategy that increases in value when implied volatility falls.
These strategies should be short vega.

Neutral Volatility

In this case we either have no opinion about future volatility, implied or
realized, or we are actively of the opinion that it will remain unchanged.
These strategies will be both gamma- and vega-neutral.

Risk Tolerance

One of the great appeals (and traps) of option trading is that positions can
be tailored to almost any level of risk. However this topic is too nuanced
to split into two or three categories. As we introduce each strategy we will
discuss the risks associated with it. More generally most of option trading
comes down to managing risk, so it would not be an exaggeration to say
that this entire book is about balancing the risks and rewards of various
option trades and strategies.

A S I D E : O P T I O N N O M E N C L A T U R E

Outside of the basic greeks and strategies, there is no such thing as standard-
option nomenclature. Given the amount of money and risk involved, never as-
sume that another trader, broker, or customer knows what you mean. Names
vary between countries, exchanges, and even trading ﬁrms. For example, the
same strategy of buying puts and selling calls with a diﬀerent strike, can be
referred to as a risk reversal, a combo, or a tunnel. Even more confusingly, the
same name can mean diﬀerent things in diﬀerent places (e.g., a combo or a
roll), so always check. In slow moments traders have even been known to in-
vent strategies solely to confuse brokers. It can be amusing to ask for a price in
a “put antelope.” It can be even more amusing when a broker manages to ﬁnd
one. . . .

It is tempting at this point to introduce some sort of strategy selec-
tion matrix, which categorizes strategies by where they ﬁt on the direction/

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

92

OPTION TRADING

volatility grid. In some cases this is obvious. If you are bullish on direction
and volatility you might want to purchase a call. However there are also
a number of other factors to consider when selecting a strategy, such as
risk tolerance, the correlation of volatility and the underlying and the term
structure of volatility. This can make a mockery of any simple classiﬁcation
scheme.

While generally it is a good thing to have an organizing framework,
this is not always possible. For example, biology became a hard science
after the discovery of evolution, but before then a lot of good work was
done in classifying animals into various families. This chapter does not
really have an organizing idea. It is more like a list that an ornithologist
might make, categorizing various birds by their coloration, habits, and
range. This is messy but also a more realistic approach. It lets us consider
many of the common strategies and discuss the strengths, weaknesses,
and uses of each.

We are also now going to remind the reader of our statement in the
introduction that parts of this book “will require work and thought.” If there
is only a trivial difference between a long and a short position, we will not
explicitly go though both. Having said that, we must always be cognizant
that any strategy that contains short options is always subject to the risk
of early exercise. This can turn your carefully constructed spread into an
outright long position literally overnight.

We also expect the reader to be able to understand the implications of
put-call parity. You should understand that any call position can be repli-
cated with puts and vice versa.

These two points are interrelated. If a put strategy can be synthetically
replicated by using calls, then why bother with puts at all? First, out-of-the-
money strikes are typically more liquid and hence have smaller transaction
costs associated with them. Second, put-call parity strictly holds for Euro-
pean options. For American options the put and call of a given strike will
be subject to early exercise at different times and prices. This means that
out-of-the-money strikes are far more popular for the implementation of
directional- or volatility-related strategies, as exercise is less of an issue.

It is also important to note that practically none of these strategies is
used in the same way by option market makers and other option traders.
Market makers, and most other professional option traders, will be pri-
marily more interested in a strategy’s volatility characteristics (gamma,
theta, and vega) rather than in constructing directional bets. Nonetheless,
all traders must know what these strategies are. There are several reasons
for this.

(cid:1)

The basic strategies are an important part of the common language
spoken by option traders. All professions need a basic set of deﬁned

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

93

(cid:1)

terms. This is ours. An option trader who was unaware of the term
“butterﬂy” would be as marginalized as a doctor who did not know
the word “aorta.” This is true even if both were aware of all the other
properties and characteristics of the entity.
Market makers often have to quote prices for complete strategies, not
just individual puts and calls. This is still true in the electronic market-
place. Puts and calls are now continuously quoted on computer sys-
tems, but the technology for providing prices for strategies is still in
its infancy, so these are generally priced by brokers contacting market
makers by phone or IM.

THE STRATEGIES

Now we go through the strategies in detail. For each one we will give the
following characteristics.

(cid:1)

(cid:1)

(cid:1)

(cid:1)

Deﬁnition and description. The type, class, and series of options
needed to implement the strategy are given.
Proﬁt and loss diagram. This shows the proﬁt of the position as a
function of the underlying price. Unless stated otherwise we assume
that the underlying is initially at $100.
The proﬁt and loss breakdown. This analysis gives the best case,
worst case, and breakeven scenarios, the general dependence of the
proﬁt on the ﬁnal underlying price, how the proﬁt evolves through time
(and hence how we might select the maturity of the options), and the
effect of varying the strikes and implied volatility of the options.
General discussion of the risks involved.

Constructing a Proﬁt and Loss Graph

Knowing the proﬁt and loss proﬁle of an option position must be second
nature to a trader. From this graph we can begin to understand how all the
greeks will evolve through time, where we would ideally like the underlying
to go, and at what points we might have trouble hedging.

The following rules help us to construct such a graph.

(cid:1)
(cid:1)

(cid:1)

The graph consists of straight lines between the strikes.
Calculate the net outlay for the position. This will be negative if we
have paid for options and positive if we have been a seller of option
premium.
Calculate the proﬁt or loss of the position if the underlying expires in
the regions deﬁned by the intervals between each strike.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

94

(cid:1)

(cid:1)

(cid:1)

OPTION TRADING

Calculate the proﬁt or loss of the position if the underlying expires at
zero or inﬁnity.
In each region the proﬁt or loss of the portfolio will be the value at
expiry plus the original net outlay for the portfolio (we should really
discount the option premium as this money could be invested, but we
will ignore this so that we do not have to carry around discounting
terms).
Connect these points.

Example 1 We buy a 95 call for 6.6 and sell a 100 call for 3.1. What does
the proﬁt and loss graph look like?

Underlying Below 95
Value of 95 call= 0
Value of 100 call = 0
Position value = 0
Position P/L = −3.5

Between 95 and 100
Value of 95 call= S − 95
Value of 100 call = 0
Value of Position = S − 95
Position P/L = S − 95 − 3.5

Above 100
Value of 95 call= S − 95
Value of 100 call = S − 100
Value of Position = S − 95 − S + 100 = 5
Position P/L = 5 − 3.5 = 1.5

We can check our analysis by noting that there should be no disconti-

nuities at the vertices of our graph. This is shown in Figure 6.1.

This method can be used to construct expiration proﬁles for far more

complex positions.

Example 2 We have the following position. We are long two of the 95
puts from 2.1 each, short a 100 put at 4.4, short a 100 call at 4.5, long 3 110
calls from 0.8, and long one share of stock from 100.

The strikes of interest are 95, 100, and 110, and the net premium for

this position is

−2 × 2.1 + 4.4 + 4.5 − 3 × 0.8 − 100 = −98.7

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

95

2

1

0

–1

–2

–3

/

L
P
n
o
i
t
i
s
o
P

–4

90

95

100

105

110

Underlying Price

FIGURE 6.1 The Proﬁt and Loss Diagram for the 95 100 Call Spread

Underlying Below 95
Value of 95 puts = 2 (95 − S)
Value of 100 put = −(100 − S)
Value of 100 call = 0
Value of 110 calls = 0
Value of stock = S
Value of position = 2 (95 − S) −100 + S + S = 90
Position P/L = 90 − 98.7 = −8.7

Between 95 and 100
Value of 95 puts = 0
Value of 100 put = −(100 − S)
Value of 100 call = 0
Value of 110 calls = 0
Value of stock = S
Value of position = −100 + S + S = −100 + 2S
Position P/L = −100 + 2S − 98.7 = −198.7 + 2S

Between 100 and 110
Value of 95 puts = 0
Value of 100 put = 0
Value of 100 call = −(S − 100)
Value of 110 calls = 0
Value of stock = S
Value of position = 100
Position P/L = 100 − 98.7 = 1.3

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

96

OPTION TRADING

200

150

100

50

0

/

L
P
n
o
i
t
i

s
o
P

–50

70

80

90

100
Underlying Price

110

120

130

FIGURE 6.2 The Proﬁt and Loss Diagram for a More Complex Strategy

Above 110
Value of 95 puts= 0
Value of 100 put = 0
Value of 100 call = −(S − 100)
Value of 110 calls = 3 (S − 110)
Value of stock = S
Value of position = −S + 100 + 3S − 330 + S = 3S − 230
Position P/L = 3S − 328.7

This is shown in Figure 6.2.
A related diagram is the “payoff diagram.” This has the same shape as
the proﬁt and loss diagram but the initial option premium is not included.
Always make sure what you are looking at.

Now we can examine some common strategies.

Long Call

We buy a call. The proﬁt and loss for this strategy is shown in Figure 6.3.

Maximum proﬁt: Unlimited
Maximum loss: The call premium, C.
Breakeven price: The market must rally above the strike by the amount
it cost to put on the position; therefore the breakeven price is
X + C.

Proﬁt at expiry: −C if S < X
S − X − C if S > X

Proﬁt as a function of time: This position has negative theta and as we
approach expiration the call loses value. This is shown in Figure 6.4, where

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

97

/

L
P

6

4

2

0

–2

–4

–6

–8

90

95

100

105

110

Underlying Price

FIGURE 6.3 The Proﬁt and Loss of a Long Call Position

The strike is equal to 100, so the call is initially at-the-money. In this case we have
chosen the parameters to be such that the initial call premium is 6.25. In the Black-
Scholes-Merton model this corresponds to a volatility of 30 percent, interest rates of
zero, and 100 days to expiry.

we see that the current value of the call “collapses” toward its terminal
value as we get closer to expiry.

Proﬁt as a function of volatility: This position has positive vega and as

implied volatility increases the position increases in value.

Note also that an increase in realized volatility is good for this posi-
tion, because increased volatility means there is a greater chance that the

e
u
l
a
V

l
l

a
C

14

12

10

8

6

4

2

0

90

95

100

105

110

Underlying Price

FIGURE 6.4 The Value of a Long Call Position as It Approaches Expiry

The uppermost line shows the value of the option with 100 days until expiry. The
lower lines show its value with 30 days, then ten days, remaining.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

98

OPTION TRADING

underlying moves further in-the-money (to the right in Figure 6.3). This also
means that there is a greater chance that the underlying moves further out-
of-the-money (to the left) but as our loss is limited, this is not a problem. If
we are long a call, increased volatility can only help us.

The strike and the initial underlying price only have meaning relative
to each other. So when we speak of choosing a lower strike, we will be
examining the same situation as if the underlying increased.

A long call underperforms the underlying by the amount X − S0 + C
if the option expires in-the-money, that is, if S > X. This can be viewed as
a penalty because our losses are limited. As this is a function of strike, we
can see that if we choose a lower strike the underperformance becomes
smaller. However, in this case the call premium will be greater so the risk
is also greater. Also, as the strike gets smaller the strategy becomes more
bullish because the position now more closely resembles the underlying.
This is also reﬂected in the increasing delta as the strike decreases.

The comment above should indicate that a long call is equivalent to a
long put and a long stock position. This was shown more formally when
we derived the put-call parity relationship.

A long call position could be used as a direct stock substitute. This
can be very effective in low volatility environments. Investors can take ad-
vantage of this to buy long-dated calls on stocks that they are bullish on.
They beneﬁt from price appreciation and also if volatility subsequently in-
creases.

Investors can also take advantage of the leverage offered by calls. By
purchasing call options they can obtain a bigger exposure to the underly-
ing than they could if they spent an equal amount of money on the stock
itself. If they are right about direction they can make a lot more money.
They also have the beneﬁt of limited losses. Leverage is a decreasing func-
tion of strike, so to gain the most leverage we should buy options that are
as far out-of-the-money as possible. Naturally this increases the risk that
they will expire worthless. This is a seductive trap.

Note that “limited losses” does not mean it is impossible to go broke
buying options. It is quite possible to lose all of your investment, and if
you trade big enough this could result in bankruptcy. Further, the portfolio
margining given to market makers means that it is possible for them to
be long options through leverage. These traders can also be bankrupted if
implied volatility moves far enough against them.

Short Call

We sell a call. The proﬁt and loss for this strategy is shown in Figure 6.5.

Maximum proﬁt: The call premium, C.
Maximum loss: Unlimited.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

99

/

L
P

8

6

4

2

0

–2

–4

–6

90

95

100

105

110

Underlying Price

FIGURE 6.5 The Proﬁt and Loss of a Short Call Position

The strike is equal to 100, so the call is initially at-the-money. In this case we have
chosen the parameters to be such that the initial call premium is 6.25. In the Black-
Scholes-Merton model this corresponds to a volatility of 30 percent, interest rates of
zero, and 100 days to expiry.

Breakeven price: The market must rally above the strike by the amount
of premium we initially received. So the breakeven price is X + C.

Proﬁt at expiry: C if S < X
X − S + C if S > X

Proﬁt as a function of volatility: This position has negative vega and as

implied volatility increases the position loses value.

So far this should be obvious: a short call behaves exactly opposite to
a long call position. The interesting thing is not what the position does; the
interesting thing is why we might choose to do it.

The best reason to sell a call is to take advantage of a high implied
volatility when we also want to take a short position in the underlying.
This way, we will also collect a signiﬁcant premium for selling the option.
Of course the implied volatility will be high for a reason. Generally if the
implied volatility is high, the underlying volatility will also be high, and a
short option position can rapidly become a large loser. However there are
times when this is not the case. Before earnings announcements or impor-
tant news, implied volatility can often increase signiﬁcantly even when the
underlying volatility does not move. In these situations selling the call can
be less risky than shorting the stock, as the call premium we receive gives
us a margin of error over shorting the stock (this assumes that the implied
volatility will drop after the news, so that even if we have to cover the call

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

100

OPTION TRADING

with the underlying higher, we can still somewhat mitigate our losses or
even make a little money).

Another short call strategy is the covered call. Here we own a stock
and sell calls against it, on the assumption that if the stock rallies through
the strike and our stock is called away we would be happy to sell at that
level anyway. If it does not rally, we will just collect the premium and we
would be better off than if we had not sold the call. This last feature is
sometimes referred to as “creating a dividend stream.” There are a number
of things wrong with this strategy.

(cid:1)

(cid:1)

(cid:1)

A short call and a long position in the underlying is synthetically a short
put. So all this strategy does is use two instruments, and hence two sets
of transaction costs, to do something that could be done with one.
How do you know that you would still be willing to sell if the price
did rise through the strike? This decision was made before the stock
rallied. The rally may well have been caused by new information, and
this new information could well have altered your decision.
You have not created a dividend. A company pays a dividend from cash
generated from its operations. This strategy is nothing like this. You
may actually want to sell a put, but at least be smart enough to know
that is what you are doing and honest enough to admit it.

Short Put

We sell a put. The proﬁt and loss for this strategy is shown in Figure 6.6.

Maximum proﬁt: P, the initial premium
Maximum loss: P − X
Breakeven price: The market must drop below the strike by the amount
of premium we initially received. So the breakeven price is X − P.

Proﬁt at expiry: P if S > X
S − X + P if S < X

Proﬁt as a function of time: This position has positive theta and as
we approach expiration the position makes money. The option again co-
alesces towards its intrinsic value, as we saw with the example of a long
call. However, this time it approaches from below.

Proﬁt as a function of volatility: This position has negative vega and as

implied volatility increases the position loses value.

This strategy has a payoff that outperforms owning the underlying by
the amount S0 − X + P when the option expires in-the-money, that is
when S < X. The disadvantage of this strategy is that proﬁts are capped
at P if S > X. AsX gets larger the put will become more in-the-money.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

101

/

L
P

8

6

4

2

0

–2

–4

–6

90

95

100
Underlying Price

105

110

FIGURE 6.6 The Proﬁt and Loss of a Short Put Position

Parameters are the same as in Figure 6.5.

As this happens, the maximum proﬁt increases. The strategy becomes
more bullish (it’s delta increases). The strategy also becomes riskier as
losses are greater if the underlying moves down (this is just another way
of saying that the magnitude of the delta has increased).

A short put position is equivalent to selling insurance. Just like an in-
surance company, in carrying out this trade we take in money initially (the
premium received when we sell the put) and hope not to pay out later.
Sometimes our losses will greatly exceed the premium.

A short put is equivalent to a short call and a long stock position. Our
knowledge of synthetically creating calls from puts and the underlying (or
any one from a combination of the other two) should by now be sufﬁciently
ingrained that we will no longer mention this point every time.

Selling puts is a strategy that should be implemented with caution.
Many markets have underlying moves that are much faster when traveling
downward than upward. So this position can become troublesome quickly.
However, good traders should not completely ignore this strategy. There
should always be a price at which you are willing to do a trade. There are
times when selling a put is a good trade.

One example in which a short put can be a low-risk trade is when we
actually want to purchase the underlying. Selling a put gives us a chance
to acquire the stock for less than the market price. Let’s say that we want
to buy the stock of ABC Corporation. We have been following its business
plan and we are conﬁdent in the company’s long-term prospects. However,
it is currently trading at $100 and we are willing to pay only $92. If we sell
the $95 put for $3.50 and the stock is below $95 at expiry, we will have to

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

102

OPTION TRADING

/

L
P

6

4

2

0

–2

–4

–6

–8

90

95

100

105

110

Underlying Price

FIGURE 6.7 The Proﬁt and Loss of a Long Put Position

Parameters are the same as in Figure 6.5.

pay $95 for the stock. But we have already collected the option premium,
so our actual purchase price will be $95 − $3.5 = $91.5, which, based on
our previous analysis, is a bargain price. Conversely if the options expire
above $95 we still collect the option premium of $3.5.

This strategy also has risks. The ﬁrst is that some news causes the
stock to drop below the strike price, but also causes us to reevaluate our
fundamental view of the stock so that we would no longer want to buy
the stock. By selling the option we have lost our right to reevaluate. The
second risk is that we were too correct with our opinion on the direction
of the stock. If the stock rallies to $200, we will still only collect our $3.50
premium. This will be scant consolation for missing a 100 percent price
increase in the underlying because our initial valuation was too low by
$8.00.

Long Put

We buy a put. The proﬁt and loss for this strategy is shown in Figure 6.7.

Maximum proﬁt: X − P
Maximum loss: −P, the initial premium
Breakeven price: The market must drop below the strike by the amount
it cost to put on the position. So the breakeven price is X − P

Proﬁt at expiry: −P if S > X
−S + X − P if S < X

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

103

/

L
P

6

4

2

0

–2

–4

–6

90

95

100

105

110

Underlying Price

FIGURE 6.8 The Proﬁt and Loss of the 95 105 Call Spread

Proﬁt as a function of time: This position has negative theta and as we

approach expiration the position loses money.

Proﬁt as a function of volatility: This position has positive vega and as

implied volatility increases the position gains value.

A long put position is equivalent to buying insurance. The further out-
of-the-money the put is struck, the lower the premium we need to pay,
and correspondingly the movement in the underlying will need to be more
extreme for the insurance to have value.

Call Spread

A long call spread is when we buy a call and sell another call with a higher
strike. It is “long” because it is long option premium. The proﬁt and loss for
this strategy is shown in Figure 6.8.

Maximum proﬁt: The difference between the strikes minus the pre-

mium paid, X 2 − X 1 − C(X 1) + C(X 2).

Maximum loss: The call spread premium, C(X 1) − C(X 2).
Breakeven price: The market must rally above the lower strike by the
amount it cost to put on the position. So the breakeven price is X 1
+ C(X 1) − C(X 2).

Proﬁt at expiry: −C(X 1) + C(X 2) ifS < X 1

S − X 1 − C(X 1) + C(X 2) ifX 1 < S < X 2
X 2 − X 1 − C(X 1) + C(X 2) if S > X 2

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

104

OPTION TRADING

a
t
e
h
T

0.015

0.01

0.005

0

–0.005

–0.01

–0.015

70

75

80

85

90

95

100

105

110

115

120

125

130

Underlying Price

FIGURE 6.9 The Theta of the 95 105 Call Spread

Proﬁt as a function of time: This is highly dependent on the choice of
strikes. Normally a call spread is constructed by either choosing
two strikes that are out-of-the-money or one that is at-the-money
and one that is out-of-the-money. In these cases the call spread will
lose value as it approaches expiration. But in general the theta of
a call spread changes sign. When the underlying is close to the
long strike the theta will be negative and the strategy will lose
money with the passing of time. When the underlying is close to
the short strike the theta will be positive and the position will make
money as expiry nears. Obviously, there will be a point between
the strikes where theta is zero. In this case, the single risk mea-
sure of theta fails to give a complete picture of the position’s time
dependence. The theta of a long call spread is shown in Figure 6.9.
An alternative way to state this is that the call spread value
approaches its terminal value from different sides depending on
whether the underlying is near the long or the short strike. This is
shown in Figure 6.10.

Proﬁt as a function of volatility: Again this depends on which strikes
are chosen. If the strikes are both out-of-the-money, or if one is at-
the-money and one is out-of-the-money, the position will be long
vega, and hence gain from an increase in implied volatility. Again
we see that the greek changes sign, so again a single number will
fail to capture the volatility exposure of the position. We will need
to be aware of vega as a function of the underlying. The vega proﬁle
is shown in Figure 6.11.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

105

/

L
P

6

4

2

0

–2

–4

–6

70

80

90

100
Underlying Price

110

120

130

FIGURE 6.10 The Value of a Call Spread Position as It Approaches Expiry

The uppermost line shows the value of the option with 100 days until expiry. The
lower lines show its value with 30 days, then ten days, remaining.

In many ways, a long call spread is just a lower risk, lower reward ver-
sion of an outright long call position. Our loss is still limited to the premium
paid, but we have chosen to make this premium lower than if we had just
bought a call. The cost for this premium reduction is that our maximum
proﬁt is now bounded. A call spread would be appropriate if we expect
the underlying to rally, but not by too much (in this section words such as
“small,” “large,” and “too much” must be understood in the context of the
volatility of the underlying, rather than any absolute amount).

a
g
e
V

0.08

0.06

0.04

0.02

0

–0.02

–0.04

–0.06

–0.08

–0.1

70

75

80

85

90

95

100

105

110

115

120

125

130

Underlying Price

FIGURE 6.11 The Vega of the 95 105 Call Spread

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

106

OPTION TRADING

/

L
P

6

4

2

0

–2

–4

–6

90

95

100
Underlying Price

105

110

FIGURE 6.12 The Proﬁt and Loss of the 95 105 Put Spread

Put Spread

A long put spread is when we buy a put and sell another put with a
lower strike. It is “long” because it is long option premium. This is typi-
cal of option positions: it is quite possible to be long premium and short
the underlying and volatility exposure. This is just another place where
confusion is possible. The proﬁt and loss for this strategy is shown in
Figure 6.12.

Maximum proﬁt: The difference between the strikes minus the pre-

mium paid, X 2 − X 1 − P(X 2) + P(X 1).

Maximum loss: The put spread premium, P(X 2) − P(X 1).
Breakeven price: The market must drop below the higher strike by the
amount it cost to put on the position. So the breakeven price is
X 2 − P(X 2) + P(X 1).

Proﬁt at expiry: X 2 − X 1 − P(X 2) + P(X 1) if S < X 1
X 2 − S − P(X 2) + P(X 1) ifX 1 < S < X 2
−P(X 2) + P(X 1) ifS > X 2

Risk Reversal

We buy a put and sell a call with a higher strike. The proﬁt and loss for this
strategy is shown in Figure 6.13.

Maximum proﬁt: X 1 − P(X 1) + C(X 2).
Maximum loss: Inﬁnite.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

107

/

L
P

30

20

10

0

–10

–20

–30

70

80

90

100

110

120

130

Underlying Price

FIGURE 6.13 The Proﬁt and Loss of the 95 105 Risk Reversal

Breakeven price: There is generally no single breakeven price because
the payoff is horizontal between the two strikes and the strikes are
often chosen so that the initial net cost of the strategy is zero.

Proﬁt at expiry: X 1 − S − P(X 1) + C(X 2) ifS < X 1

−P(X 1) + C(X 2) ifX 1 < S < X 2
−S + X 2 − P(X 1) + C(X 2) ifS > X 2

Proﬁt (time): This is again highly dependent on the choice of strikes.
Often a risk reversal is constructed of options struck equally far
from the current underlying price. In this case the position will of-
ten have a theta near zero. This situation changes as the underlying
moves. If it drops towards the long put strike, the position will be-
come one with negative theta, and as we approach expiration the
position will lose money. Conversely, if the underlying rallies to-
ward the short call position, it will become one with positive theta,
and as we approach expiration the position will make money.
Proﬁt (volatility): This is similar to the statement above on theta. A risk
reversal that is symmetric around the underlying price will usually
have a vega close to zero. If the underlying drops it will behave
more like a long put and have positive vega. If the underlying rises
it will behave more like a short call and have negative vega.

The risk reversal is a similar position to being short stock. We partici-
pate in big moves to the upside and downside and are indifferent to small
moves. This position is often used to hedge a preexisting position in the
underlying. Purchasing a put could do this, but if we also sell a call it re-
duces the overall cost of the position (at the expense of capping our upside

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

108

OPTION TRADING

/

L
P

20

15

10

5

0

–5

–10

–15

70

80

90

100

110

120

130

Underlying Price

FIGURE 6.14 The Proﬁt and Loss of the 100 Straddle

participation). A zero cost risk reversal is a common method used to hedge
the restricted stock given to employees of companies as part of their com-
pensation.

Long Straddle

We buy a put and a call with the same strike. The proﬁt and loss for this
strategy is shown in Figure 6.14.

Maximum proﬁt: Unlimited
Maximum loss: The straddle premium, C + P
Breakeven prices: The market must move away from the strike by the
amount it cost to put on the position. So the breakeven prices are
X − (C + P)
X + (C + P)

Proﬁt (S(T)): S − X − (C + P) if S > X

X − S − (C + P) ifS < X

Proﬁt (time): A long straddle position has negative theta and as we
approach expiration the position loses money. This is because we
need movement, which takes time. As time passes we have less
chance of getting enough movement. This dependency is shown in
Figure 6.15.

Proﬁt (volatility): This position has positive vega and as implied volatil-

ity increases the position gains value.

The straddle is the simplest option strategy that is primarily a play on
volatility. When we are long a straddle we do not care which way the under-
lying moves, only that it does move. This is the simplest version of volatility

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

109

e
u
a
V

l

35

30

25

20

15

10

5

0

70

80

90

100

110

120

130

Underlying Price

FIGURE 6.15 The Dependence of the Straddle Value on Time

The uppermost line shows the value of the option with 100 days until expiry. The
lower lines show its value with 30 days, then ten days, remaining.

trading, but even for professional volatility traders the straddle is of huge
importance. Indeed, in many interest-rate or commodity products the cur-
rent value of the straddle is the most important thing a market maker needs
to be aware of: It is the market’s proxy for volatility.

The straddle is normally implemented using options that are initially

struck at-the-money.

Long Strangle

We buy a put and a call with a higher strike. The proﬁt and loss for this
strategy is shown in Figure 6.16.

Maximum proﬁt: Unlimited
Maximum loss: The strangle premium, P(X 1) + C(X 2)
Breakeven prices: The market must move either below the lower strike
or above the higher strike by the amount it cost to put on the posi-
tion. So the breakeven prices are X 1 − (C + P)
X 2 + (C + P)

Proﬁt (S(T)): S − X 2 − (C + P) ifS > X 2
−P(X 1) − C(X 2) ifX 1 < S < X 2
X 1 − S − (C + P) if S < X 1

The proﬁt as a function of both time and volatility is the same as for
the long straddle position. The only difference is that we need a bigger
move in the underlying for the position to proﬁt. To compensate for this
the premium paid for the position will be smaller than for a straddle.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

110

OPTION TRADING

20

15

10

5

0

–5

/

L
P

–10

70

80

90

100
Underlying Price

110

120

130

FIGURE 6.16 The Proﬁt and Loss of the 95 105 Strangle

The strangle is normally implemented using an out-of-the-money put

and an out-of-the-money call.

A related, if rarely used, strategy is the guts. This is a strangle imple-
mented with an in-the-money call and an in-the-money put. Because in-
the-money options are less liquid, this is normally a more expensive trade
to put on in terms of transaction costs.

Long Butterﬂy

A call butterﬂy is a position where we buy a call, sell two calls with a higher
strike, and buy another call with a still higher strike (we can also construct
a put butterﬂy in an analogous fashion). Another way of saying this is that
a butterﬂy is the difference between two call spreads. The strikes are gen-
erally equally spaced. The payoff for this strategy is shown in Figure 6.17.

Maximum proﬁt: X 2 − X 1 − (C(X 1) − 2C(X 2) + C(X 3))
Maximum loss: The butterﬂy premium, C(X 1) − 2C(X 2) + C(X 3)
Breakeven prices: The market must either move above the lower strike
or below the higher strike by an amount equal to the premium of
the position. So the breakeven prices are
X 1 + C(X 1) − 2C(X 2) + C(X 3)
X 3 − C(X 1) + 2C(X 2) − C(X 3)

Proﬁt (S(T)): − (C(X 1) − 2C(X 2) + C(X 3)) if S > X 3

S + X 3 − premium if X 2 < S < X 3
S − X 1 − premium if X 1 < S < X 2
−(C(X 1) − 2C(X 2) + C(X 3)) if S < X 1

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

111

/

L
P

5

4

3

2

1

0

–1

90

95

100

105

110

Underlying Price

FIGURE 6.17 The Proﬁt and Loss of the 95 100 105 Butterﬂy

Proﬁt (time): A long butterﬂy position has theta that changes sign. If
we are near one of the wings we will be negative theta and as we
approach expiration the position loses money. If we are near the
short strikes the position has positive theta and will collect money
as we approach expiry.

Proﬁt (volatility): This is again similar to the time situation. In the
wings we will be long vega, and at-the-money we will be short vega.

The long butterﬂy is typically implemented as a short volatility position
but unlike the short straddle it has limited downside. The disadvantages
are:

(cid:1)
(cid:1)
(cid:1)

The potential proﬁts are lower.
Suitable strikes may not always be available.
The transaction costs are higher as we need to trade more options.

Iron Butterﬂy

An iron butterﬂy is a position that has the same payoff proﬁle of a but-
terﬂy but is constructed from out-of-the-money options. That is, we will
be long an out-of-the-money put, short a straddle, and long an out-of-the-
money call (equivalently this is long a strangle and short a straddle, or the
difference between a call spread and a put spread). As this position is short
premium it is a short iron butterﬂy. So a short iron butterﬂy has the same
payoff as a long butterﬂy (more room for confusion). The iron butterﬂy

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

112

OPTION TRADING

/

L
P

3.5

3

2.5

2

1.5

1

0.5

0

–0.5

–1

–1.5

90

95

100
Underlying Price

105

110

FIGURE 6.18 The Proﬁt and Loss of the 94 98 102 106 Call Condor

may be more appealing, as the liquidity of out-of-the-money options is nor-
mally greater than that of the in-the-money option of the same strike. This
also means that the transaction costs associated with position entry will be
lower.

Long Condor

A call condor is a position where we buy a call, sell a call with a higher
strike, sell a call with a still higher strike, and buy another call with an
even higher strike (we can also construct a put condor in an analogous
fashion). The strikes should be equally spaced. The proﬁt and loss for this
strategy is shown in Figure 6.18.

Maximum proﬁt: X 2 − X 1 − (C(X 1) − C(X 2) − C(X 3) + C(X 4))
Maximum loss: The condor premium, C(X 1) − C(X 2) − C(X 3) + C(X 4)
Breakeven prices: The market must either move above the lower strike
or below the higher strike by an amount equal to the premium of
the position. So the breakeven prices are
X 1 + (C(X 1) − C(X 2) − C(X 3) + C(X 4))
X 4 − (C(X 1) − C(X 2) − C(X 3) + C(X 4))

Proﬁt (S(T)): −(C(X 1) − C(X 2) − C(X 3) + C(X 4)) if S > X 4

S + X 4 − premium if X 3 < S < X 4
X 2 − X 1 − premium if X 2 < S < X 3
S − X 1 − premium if X 1 < S < X 2
−(C(X 1) − C(X 2) − C(X 3) + C(X 4)) if S < X 1

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

113

10

5

0

/

L
P

–5

–10

–15

–20

70

80

90

100

110

120

130

Underlying Price

FIGURE 6.19 The Proﬁt and Loss of the 100 105 One by Two Call Spread

The proﬁle of the condor with respect to time and volatility is similar
to the case of the butterﬂy. In most ways the relationship of the condor to
the butterﬂy is the same as that of the strangle with respect to the straddle.
It is the same basic strategy, just stretched out over more strikes.

We can also implement an iron condor using out-of-the-money options.
This would consist of being long a put, short a higher strike put, short a
higher strike call, and long a still higher strike call. Alternatively this could
be stated as being short a put spread and short a call spread, or long a
strangle and short a “tighter” strangle.

Ratio Spread

A ratio spread is a spread where the number of options bought and sold is
not equal. Common ratios are one by two or one by three, and the strategy
can be implemented with either calls or puts. Here we will look in detail at
the 1 by 2 call spread, where we buy one call and sell two at a higher strike.
The proﬁt and loss for this strategy is shown in Figure 6.19.

Here, even more than usual, there is the possibility of confusion when
labeling these spreads as “long” or “short.” Depending on the choice of
strikes and the volatility, buying one call and selling two could result in a
credit or a debit.

This strategy can also be confusing as we can “buy” the strategy and
become short vega. This is because we can become net short options even
while paying premium. This can be used to take advantage of inexperi-
enced traders. If volatility is rapidly rising, traders will be trying to buy
anything they can. If they are not careful they can buy a ratio spread and

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

114

OPTION TRADING

ﬁnd themselves short volatility (this is far more likely to occur in open out-
cry environments than in electronic exchanges).

Maximum proﬁt: The difference between the strikes plus the premium

received, X 2 − X 1 − C(X 1) + 2C(X 2).

Maximum loss: Unlimited
Breakeven price: This strategy can either have one or two breakeven
prices. The lower breakeven is achieved when the market is above
the lower strike by the cost of entering the position. If the position
was entered for a credit there is no lower breakeven. This is the
case for the example shown in Figure 7.20. The higher breakeven
is given by
2X 2 − X 1 − C(X 1) + 2C(X 2).

Proﬁt at expiry: −C(X 1) + 2C(X 2)if S < X 1
S − X 1 −C(X 1) + 2C(X 2) if < S < X 2
S − X 1 + 2 X 2−C(X 1) + 2C(X 2) ifS > X 2

The proﬁle of the ratio spread with respect to time and volatility is
a potential source of confusion. Depending on the choice of strikes the
strategy can be long or short vega and theta. The strategy is probably best
thought of as a butterﬂy with a missing wing. It behaves much more like a
butterﬂy than a call spread.

Ladder

A ladder is a spread where we buy an option, sell one that is more out-
of-the-money, and sell another that is even further out-of-the-money. The
proﬁt and loss of a call ladder is shown in Figure 6.20.

10

5

0

–5

–10

f
f
o
y
a
P

–15

70

80

90

100
Underlying Price

110

120

130

FIGURE 6.20 The Proﬁt and Loss of the 100 105 110 Call Ladder

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

Option Strategies

115

If the ratio spread is a butterﬂy with a missing wing, the ladder is a

condor with a missing wing.

Calendar Spread

A calendar spread is any spread that consists of options in one month and
an offsetting position in another month. For example, a straddle spread
could consist of a long straddle in the front month and a short strad-
dle in a later month. In this case the position would be implemented be-
cause the trader expects short-term volatility to be greater than long-term
volatility.

Because the options expire at different times we cannot make a payoff
diagram analogous to the other ones in this chapter. A trader who under-
stands the characteristics of each month’s position should, with experi-
ence, be able to work out how a calendar position will behave.

Calendars are dangerous for several reasons.

(cid:1)

(cid:1)

(cid:1)

It is difﬁcult to make a forecast of volatility that is equally valid for
different expirations. The relationship between options of different
strikes in a single expiration month is far stronger than the relation-
ship between any options in different expiration months.
Different things happen in different months: different crops, dividend
payments, economic news releases, weather patterns, and earnings an-
nouncements. These make it safer to think of different months as dif-
ferent things, rather than as elements of a spread.
When the front month expires, you will not have a spread at all, just an
outright position. Make sure you have planned for this.

Conversions and Reversals

A conversion consists of a synthetic short position and an offsetting long
position in the underlying. A reversal is a synthetic long position and an
offsetting short position in the underlying.

Conversion = P − C + S
Reversal = C − P − S

These positions have very little risk apart from the interest rate risk.
Market makers generally implement them to make small arbitrage proﬁts
or to manage risk.

Another use would be if the stock were hard to borrow and short. Then
a trader may be forced to enter a synthetic short position through the op-
tions instead.

P1: OTA
c06

JWBT294-Sinclair

May 6, 2010

21:41

Printer: Courier Westford, Westford, MA

116

SUMMARY

OPTION TRADING

(cid:1)

(cid:1)

(cid:1)

Strategies are selected on the basis of the trader’s forecast of the un-
derlying’s return and volatility.
Be aware that an option strategy’s characteristics can change dramati-
cally as a function of both underlying price and time.
A strategy can be both long premium and short (for example) vega.
Never feel embarrassed to check.

