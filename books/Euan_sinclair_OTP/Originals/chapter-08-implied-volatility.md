P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

C H A P T E R 8

Implied
Volatility

O ption traders need to be aware of two types of volatility. The ﬁrst

is realized volatility, the actual volatility of the underlying over the
lifetime of the option. We looked at how to measure and forecast
this quantity in the previous chapter. The second type of volatility is im-
plied volatility, the volatility input to an option-pricing model that gives
the market price of the option. A simple gambling example might make
this clear.

Let’s say that we have studied a baseball game. We have examined
each side’s hitters and forecast their batting averages, number of walks,
and chances of hitting a home run. We have also forecast the performance
of the pitchers, and then combined these results to arrive at a forecast for
the game. We decide that the Cubs have a 55 percent chance of beating the
Cardinals. This is our forecast of the result. It is analogous to an option
trader’s forecast of the realized volatility.

Now we ﬁnd that the bookmakers have the Cubs at even money, so
if we bet on them we stand to win $100 for each $100 we wager. This
means that they think the Cubs have a 50 percent chance of winning. This
is the market’s forecast of the result. It is analogous to an option’s implied
volatility.

Neither one of these forecasts are particularly interesting on their own.
What is interesting is the relationship between the two. When our opinion
is different from that of the rest of the market we have a chance to trade
and proﬁt.

137

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

138

OPTION TRADING

THE IMPLIED VOLATILITY CURVE

For any given underlying there is no single implied volatility. Options at
each different strike and maturity have their own implied volatility. (Note
that for put call parity to hold, European calls and puts of the same strike
and maturity need to have the same implied volatility. This relationship
need not hold for American options, but in practice it generally does.) This
gives rise to the volatility surface. Figure 8.1 shows the shape of volatility
curves (implied volatility as a function of strike) that we would expect for
an equity index and a stock.

Some features of the curves are

(cid:1)

(cid:1)
(cid:1)
(cid:1)
(cid:1)

Lower strikes tend to have higher implied volatilities than higher
strikes.
The implied curve is convex
The lowest part of the curve is either at-the-money or slightly above it.
Also, but not obvious from the pictures below
Options with less time to expiration have steeper and more convex
implied volatility curves as a function of strike.

In order to deduce why each of these has the shape it does, we need to
look at the reasons why the curve exists at all. Why don’t all options have
the same implied volatility?

Model Misspeciﬁcation

In Chapter 4 we develop two option pricing models, the Black-Scholes-
Merton (BSM) model and the Binomial Tree model. In both of these we as-
sume that the distribution of returns followed a normal distribution. After
hedging away the return, the only other parameter needed is the volatility
(see Appendix A for a discussion of statistical distributions).

But we know that volatility is not constant. In many instruments it
has a relationship to the level of the underlying. For example, in equity
indices volatility tends to increase as the underlying falls. So options with
strike prices below the at-the-money are given a higher implied volatility,
because if they become the at-the-money strikes we expect volatility to
be higher.

Further, the assumption of normal returns is wrong. Returns display
both skewness and excess kurtosis. For example, from 1979 to the end of
2008 the Dow Jones Industrial Index had a skewness of negative 1.74 and
a kurtosis of 42. To see how this leads to an implied volatility curve, let’s
just consider kurtosis (the same basic argument applies to skewness, but
in that case we would think only about outsize returns of one sign).

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

Implied Volatility

139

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

Strike

(a)

Strike

(b)

FIGURE 8.1 (a) A Typical Implied Volatility Curve for an Index and (b) a Typical
Implied Volatility Curve for a Stock

Kurtosis is caused by the presence of large moves. When we include
these large deviations with the rest of the data set they inﬂate the measured
standard deviation, thus making a higher proportion of the data fall within
one standard deviation of the mean than would be expected under a normal
distribution. This causes the “peakiness” of the distribution, while the large
outliers themselves make up the “fat tails.”

The presence of these fat tails means that far out-of-the-money options
are a lot more likely to pay off than would be the case if the distribution
were normal. So they are more valuable. The only way our simple model
can account for this is to put in a higher implied volatility. This creates the

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

140

OPTION TRADING

“smile.” A similar argument concerning outsize down moves leads to the
slope present in indices.

It is sometimes said that implied volatility is the wrong number that

you put into the wrong model to give the right option price.

Supply and Demand

The idea that prices are set by the interaction of supply and demand is
fundamental in economics, but this was never mentioned in our derivation
of option pricing models. The fact that we have the ability to use different
implied volatilities for different strikes allows us to incorporate supply-
and-demand effects in the prices we charge for each option. Options that
are in more demand will command higher relative values.

In many products the typical “end user” is long and will naturally buy
downside protection. We see in Chapter 2 that someone who owns stocks
may want to purchase out-of-the-money puts as insurance. This drives up
their prices, and hence their implied volatility. This is a static cause: it
would exist even if the underlying didn’t trade. It is basically driven by the
need of people to buy insurance for what they own.

Also, people who own stocks may decide to sell calls. This creates
selling pressure that lowers the implied volatility of strikes above the at-
the-money.

There is also a dynamic cause: the realized volatility of the underlying
is strongly linked to the movement of the underlying. In equities, volatility
generally increases when the underlying drops and decreases when it ral-
lies. This is reﬂected in the implied curve where lower strikes have higher
implied volatilities than higher ones. However, this effect is opposite in
many commodities where panic and higher volatility is associated with
higher prices. This applies in energy products, most agricultural products,
and metals.

These features cause the slope of the curve. Convexity is caused by
excess demand for out-of-the-money options relative to at-the-money op-
tions. Again there are several causes.

(cid:1)

(cid:1)

Far out-of-the-money options are normally thought of in tick or price
terms rather than in volatility terms (this is somewhat inconsistent
with the rest of option trading practice, but it is reality nonetheless).
Many traders will be overwilling to pay a few cents for options, buying
them even after they represent statistically poor bets, just because the
potential payoff is so vast. Even more traders will never short these
options. This creates an asymmetric supply-and-demand scenario and
drives up the implied volatilities.
In equities, upside strikes often trade at a premium to the at-the-money
strike due to the implied chance of a takeover.

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

Implied Volatility

141

(cid:1)

Mortgages generally contain an embedded prepayment option. This
means that if rates drop many mortgages will be reﬁnanced and the
original loans paid off. This is bad for the mortgage issuers. If rates
drop, bond prices will rise so mortgage issuers will often buy bond op-
tion calls to hedge this. This raises their implied volatilities.

If the implied curve starts to change shape dramatically it is often be-
cause of a new source of supply or demand of this type. For this reason, it
is important for a trader to stay aware of what types of structured products
are currently fashionable.

Dynamic Hedging

If supply and demand is such that customers are long puts and short calls
then of course the market makers will be short puts and long calls. Most
customers don’t hedge (more accurately, the options are their hedge) and
the market makers do. At least some of their hedging is dynamic. If the
market drops toward their shorts the market makers will become short
gamma and will be forced to sell the underlying. This selling pressure
will tend to exaggerate the move and increase volatility. The opposite oc-
curs if the market rallies towards their longs. In this sense the smile is a
self-fulﬁlling prophecy of the dependency of volatility on the level of the
underlying.

Implied Correlation

In equity indices the slope of the implied volatility curve is more pro-
nounced than in the individual stocks that make up the index. This is be-
cause of implied correlation.

The volatility of an index, σ , is related to the volatility of the compo-

nents, σ i, by

σ 2 =

N(cid:1)

i=1

w2
i

σ 2
i

+ 2

N(cid:1)

N(cid:1)

i=1

j=i+1

wiw jρijσiσ j

(8.1)

Where wi are the component weights and ρij are the correlations be-

tween the components.

So we can see that there are two ways the index volatility can in-
crease, either the component volatilities can increase or the correlation
can increase. Equation 8.1 is equally applicable to realized volatility and
correlation or implied volatility and correlation. So the implied volatility
of an index also contains an implied correlation effect. Even if all the

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

142

OPTION TRADING

components have ﬂat implied volatility surfaces, the index can exhibit a
smile if correlation is expected to increase as the underlying moves. And
it is a generally held belief that correlation between stocks increase in
crashes or sharp downward moves.

PARAMETERIZING AND MEASURING THE
IMPLIED VOLATILITY CURVE

Now that we have seen why the implied volatility curve exists, we need
to ﬁnd a way to parameterize it so we can sensibly compare skews across
products and among expirations in the same product. If we merely want
to visually inspect the curve then using the forms of Figure 8.1, where we
just plot volatility as a function of strike, is ﬁne, but this fails as a comp-
arison tool.

Along the Y-axis of the implied volatility curve, we can just use the
implied volatility or at least the relative implied volatility (the strike’s
implied volatility divided by the volatility of the at-the-money strike).
There is another opportunity for confusion here if we aren’t careful with
nomenclature. If we say “this strike is 10 percent higher than the at-
the-money strike,” do we mean it is 0.5 and the at-the-money is 0.4 because
we know implied volatility is measured in percentages? Or do we mean it
is 0.44 and the at-the-money is 0.4 because we mean 10 percent higher than
the at-the-money volatility? To avoid this confusion I always try to refer to
implied volatility levels in the units of “vols” rather than in percentages.

The bigger problem is what to do with the X-axis. Clearly it makes no
sense to just use strikes. If a stock is trading at $20 the relationship be-
tween the 15 and 20 strikes will be very different from the situation where
a stock is trading $100 and we need to compare the 95 and 100 strikes.
Using percentages to parameterize is also bad. A 5 percent move is very
different if the underlying has a volatility of 10 percent from the situation
in which it has a volatility of 100 percent.

The easiest sensible measure for a trader to use is the delta of the

option.

Plotting the volatility as a function of delta has several good points.

(cid:1)

(cid:1)

(cid:1)

(cid:1)

Delta is a function of strike and expiration, so we can directly compare
volatilities with different maturities as a function of a single variable.
Delta is related to the risk-neutral probability of ﬁnishing in the money,
so it is a sensible measure of “moneyness.”
Traders often informally use delta as a moneyness parameter, for ex-
ample referring to the 10-delta put instead of to any speciﬁc strike.
One bad aspect is that delta is a function of volatility, so the X-axis is
not independent of the Y-axis.

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

Implied Volatility

143

TABLE 8.1

The Raw and Scaled Implied Volatilities of the QQQQ Options as a
Function of the Out-of-the-Money Delta from the Morning of
September 13, 2007

Oct.
Raw
Vol.

35.8
31.2
28.8
26.3
24.4
23.5
22
20.8
18.7

Nov.
Raw
Vol.

35.5
30.4
27.8
26
24.2
23.4
21.8
20.2
18.6

Dec.
Raw
Vol.

33
29.2
26.5
24
22.6
22.2
20.7
19.2
17.8

Mar.
Raw
Vol.

32
28
25.7
23.5
22.2
21.8
20.3
18.9
17.6

Oct.
Scale
Vol.

Nov.
Scale
Vol.

Dec.
Scale
Vol.

Mar.
Scale
Vol.

1.47
1.28
1.18
1.08
1
0.96
0.9
0.85
0.77

1.47
1.26
1.15
1.07
1
0.97
0.9
0.83
0.77

1.46
1.29
1.17
1.06
1
0.98
0.92
0.85
0.79

1.44
1.26
1.16
1.06
1
0.98
0.91
0.85
0.79

Delta

10
20
30
40
50
40
30
20
10

We have to be a little careful here to use call delta or put delta across
the entire curve. If we choose to use the out-of-the-money options we will
get into trouble around the at-the-moneys because the 50-delta call will
not have the same strike as the 50-delta put, so we will have two possible
implied volatilites for this part of the delta curve.

We parameterize the smile by the delta of the option, and then divide
all of the volatilities in a given month by the at-the-money volatility of that
month. This gives a curve that is remarkably constant across expirations.
This has long been a trick market makers have used to compare volatili-
ties. This is quite possibly the only reason it has any validity: another self-
fulﬁlling prophecy. Table 8.1 shows this method using the example of the
QQQQ options.

Note than in delta terms the curves are relatively constant across time
even though in strike terms the shorter expirations have much steeper
curves.

We see in Chapter 3 that call spreads cannot have negative values. In

the limit of small strike differences, this can be written as

∂C
∂ X

≤ 0

(8.2)

But in the situation where implied volatility is a function of strike this

leads to

∂C
∂ X

+

∂C
∂σ

∂σ
∂ X

≤ 0

(8.3)

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

144

OPTION TRADING

This form of the delta, one that takes the volatility curve into account,
is known as shadow delta. It is the correct hedge ratio when a volatility
curve is present.

Using this inequality, we can obtain an upper bound on the volatility

slope of

∂σ
∂ X

≤ −

∂C
∂ X
∂C
∂σ

and we know that

and

So we get

= X exp (−rT)

√

Tn(d2)

∂C
∂σ

∂C
∂ X

= − exp (−rT) N (d2)

similarly the condition

leads to the lower bound

∂σ
∂ X

≤

N (d2)
√

X

Tn(d2)

∂ P
∂ X

≥ 0

∂σ
∂ X

≥ −

N (−d2)
√
X

Tn(d2)

(8.4)

(8.5)

(8.6)

(8.7)

(8.8)

(8.9)

And ﬁnally, we can recast the butterﬂy no-arbitrage condition (equa-
tion 3.35) in volatility terms to get the somewhat more complicated bound
on the convexity

∂ 2σ
∂ X2

≥ −

1
X2σ

−

2d1
√

Xσ

T

∂σ
∂ X

−

d1d2
σ

(cid:3)
2

(cid:2)

∂σ
∂ X

(8.10)

It is rare, but not unheard of, for these limits to be approached. This
generally happens in periods of extreme panic. One notable example oc-
curred on October 27, 1997, when Victor Niederhoffer’s S&P 500 option
positions were liquidated by his clearing ﬁrm. Market makers were able to
pay negative amounts for put spreads.

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

Implied Volatility

145

Generally, traders will notice this arbitrage by observing option prices
rather than the volatilities but the volatility form of the no arbitrage condi-
tion is also useful as a safety condition for automated volatility trading and
market making systems.

THE IMPLIED VOLATILITY CURVE AS A
FUNCTION OF EXPIRATION

The relative behavior of the level of the at-the-money implied volatility in
different months is less consistent than the shape of the smile. There are
several reasons for this.

The arbitrage-based constraints on the spread between volatility in dif-
ferent months is far looser than across different strikes. The implied volatil-
ity between time T 1 and T 2 is given by

(cid:4)

σ12 =

2 T2 − σ 2
σ 2
T2 − T1

1 T1

(8.11)

Example
If the far expiry has a time until expiry of six months (T 2 = 0.5) and a
volatility of 30 percent and the front expiry has a time until expiry of three
months (T 2 = 0.25) and a volatility of 15 percent, then the forward volatility
is 39.69 percent.

Because the argument of the square root function cannot be negative
equation 8.11 gives a lower bound for the second month’s volatility. Specif-
ically

σ2,min = σ1

(cid:4)

T1
T2

(8.12)

So in this case the minimum possible volatility for the second expira-

tion is 10.61 percent.

Sometimes the different months can actually have different underly-
ings. This is the case in many commodities where, for example, the later
months are options on an entirely different crop, or on oil that has yet to
be extracted. But it is also true for stocks, where later months are options
on a stock expected to pay a dividend, which in itself is an uncertain payout
(although we generally do not model it as such).

The front part of the curve is much more volatile than the back. The
front is mainly driven by the short-term ﬂuctuations of the underlying

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

146

OPTION TRADING

0.6

0.5

0.4

0.3

0.2

0.1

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

0

60

70

80

90

100

110

120

130

140

Strike (% of ATM)

FIGURE 8.2 Two Volatility Curves That Diﬀer by a Shift in the Level

whereas the back part of the curve stays close to the long term volatility
which, as we saw in the section on volatility cones, is much more stable.

IMPLIED VOLATILITY DYNAMICS

Now that we have some idea what the curve looks like, we need to know
how it moves. The ﬁrst thing to emphasize is that most of the movement
of the curve is a simple shift of the level of the curve. In fact studies have
shown that about 75 percent of the volatility changes can be described
by a shift and a further 15 percent by a twist. The remainder is due to a
convexity shift and higher order effects. Figures 8.2 to 8.4 show what we
mean by these movements.

0.6

0.5

0.4

0.3

0.2

0.1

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

0

60

70

80

90

100

110

120

130

140

Strike (% of ATM)

FIGURE 8.3 Two Volatility Curves That Diﬀer by a Twist

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

Implied Volatility

147

y
t
i
l
i
t
a
o
V
d
e

l

i
l

p
m

I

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

60

70

80

90

100

110

120

130

140

Strike (% of ATM)

FIGURE 8.4 Two Volatility Curves That Diﬀer in Convexity

The relative strength of these types of move sometimes surprises op-
tion traders. This is probably due to the fact that the effects of the non-
linear shifts are reasonably signiﬁcant for them, even if the magnitude of
the shift is small. Nonetheless the most important feature to study is the
dynamics of the overall level of implied volatility. To study this we will use
the VIX index. This is a model-free implied volatility index for the S&P 500
published by the Chicago Board Options Exchange (CBOE). This uses all
the options, not just the at-the-money options, but its level is strongly cor-
related to the at-the-money implied volatility. Certainly it is close enough
that we can make some broadly correct statements. Figure 8.5 shows the
VIX from its inception at the start of 1990 until the end of May, 2009.

A couple of important features can be seen immediately.

(cid:1)

(cid:1)

There are more large moves up than down; volatility tends to spike
abruptly higher, then relax lower over a longer period.
It looks to be mean reverting.

A commonly accepted idea among traders is that the volatility of
volatility increases along with the level of volatility. This is true, but the
relationship is far weaker than many believe. Figure 8.6 shows the rolling
30-day volatility of the VIX. Comparing this to Figure 8.5, it is difﬁcult to
see much of a relationship at all. The correlation is positive, but at around
45 percent it is certainly not what one would consider strong. In the
absence of anything else, we expect implied volatility to become more
volatile as it increases, but there is almost always something else happen-
ing. This is why volatility increases in the ﬁrst place.

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

148

OPTION TRADING

X
V

I

90
80
70
60
50
40
30
20
10
0

0
9
9
1
/
2

/
1

1
9
9
1
/
2

/
1

2
9
9
1
/
2

/
1

3
9
9
1
/
2

/
1

4
9
9
1
/
2

/
1

5
9
9
1
/
2

/
1

6
9
9
1
/
2

/
1

7
9
9
1
/
2

/
1

8
9
9
1
/
2

/
1

9
9
9
1
/
2

/
1

0
0
0
2
/
2
/
1

1
0
0
2
/
2
/
1

2
0
0
2
/
2
/
1

3
0
0
2
/
2
/
1

4
0
0
2
/
2
/
1

5
0
0
2
/
2
/
1

6
0
0
2
/
2
/
1

7
0
0
2
/
2
/
1

8
0
0
2
/
2
/
1

9
0
0
2
/
2
/
1

FIGURE 8.5 The VIX Implied Volatility Index

Date

But we can say a few things about the volatility of implied volatility.
Equation 7.7 gives the uncertainty in measured realized volatility due to
sampling error.

var(s) ≈

σ 2

2N

(8.7.7)

This gives an expression for the conﬁdence interval of the measured
volatility. This can also be used as the basis for relating implied volatilities
of different maturities to each other (we state this result without any justiﬁ-
cation in Chapter 5). Let’s assume that the movement in implied volatilities

X
V

I

f
o
y
t
i
l
i
t
a
o
V

l

2.5

2

1.5

1

0.5

0

0
9
9
1

/

2
1

/

1
9
9
1

/

2
1

/

2
9
9
1

/

2
1

/

3
9
9
1

/

2
1

/

4
9
9
1

/

2
1

/

5
9
9
1

/

2
1

/

6
9
9
1

/

2
1

/

7
9
9
1

/

2
1

/

8
9
9
1

/

2
1

/

9
9
9
1

/

2
1

/

0
0
0
2

/

2
1

/

1
0
0
2

/

2
1

/

2
0
0
2

/

2
1

/

3
0
0
2

/

2
1

/

4
0
0
2

/

2
1

/

5
0
0
2

/

2
1

/

6
0
0
2

/

2
1

/

7
0
0
2

/

2
1

/

8
0
0
2

/

2
1

/

9
0
0
2

/

2
1

/

Date

FIGURE 8.6 The Volatility of the VIX

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

Implied Volatility

149

is driven by ﬂuctuations in the realized volatility, and that both maturities
have the same true unobserved volatility.

The volatility beta of the maturity T 1 to the reference month T ref is

given by

β = ρ1,re f

(cid:5)1
(cid:5)re f

(8.13)

where these volatilities, (cid:5), are the standard deviations of the implied
volatilities.

Now we assume that the implied volatilities are perfectly correlated,

so

β =

(cid:5)1
(cid:5)re f

(8.14)

using equation 7.7 as a proxy for the volatility of volatility and equating the
sample size to the time until expiration, we get

(cid:5)√

σ
(cid:5)(cid:6)

σ

2T1
2Tre f

(cid:4)

=

Tre f
T1

(8.15)

β =

This is the theoretical volatility beta. We have assumed:

(cid:1)
(cid:1)

(cid:1)

The true unobservable volatility is the same in all months.
Implied volatility changes are driven only by realized volatility
changes.
Implied volatilities are perfectly correlated.

In many cases these assumptions will not hold. It is up to the trader
to decide to use this theoretical volatility beta or to use a beta derived
from historical data. This will have the same problems associated with it
as calculating volatility or correlation from historical data, that is, sampling
errors, data availability issues, and the fact that the past may not be a good
predictor of the future.

If we plot the S&P 500 price on the same graph as the VIX, as we do in
Figure 8.7, we can see another very important feature of implied volatility.

(cid:1)

When the underlying drops, the implied volatility is high and vice versa.

Again it is important not to overstate this fact. Other factors are always
present, but generally large downward moves in the underlying will lead to
a rise in implied volatility.

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

150

OPTION TRADING

0
0
5
P
&
S

1800
1600
1400
1200
1000
800
600
400
200
0

90
80
70
60
50
40
30
20
10
0

X
V

I

0
9
9
1
/
2
/
1

2
9
9
1
/
2
/
1

4
9
9
1
/
2
/
1

6
9
9
1
/
2
/
1

8
9
9
1
/
2
/
1

0
0
0
2
/
2
/
1

2
0
0
2
/
2
/
1

4
0
0
2
/
2
/
1

6
0
0
2
/
2
/
1

8
0
0
2
/
2
/
1

FIGURE 8.7 The VIX and the S&P 500

A trader needs to have a view on what happens to the implied volatility
curve when the underlying moves. There are two major schools of thought
here.

(cid:1)

(cid:1)

The curve remains ﬁxed in strike space, so that the volatility of a given
strike is constant. This is sometimes known as a ﬁxed strike model.
The curve “ﬂoats” so that the at-the-money volatility stays anchored to
the current underlying price. This is sometimes known as a ﬁxed-delta
model.

As is usually the case where there are two competing views that have
persisted for a while, neither is correct. Sometimes markets ﬂoat and some-
times they stay ﬁxed. This isn’t a very satisfying conclusion but it is just
the way markets are. Remember that the implied curve is really just the
consensus view of a particular option market and so it can vary as the par-
ticipants change their views.

A ﬁxed curve means that the at-the-money straddle is priced at a higher
volatility if the underlying drops. This corresponds to reality. However, a
ﬁxed curve doesn’t correctly reﬂect the behavior of the risk reversal, it
often looks like out-of-the-money puts become cheap on a break when us-
ing a ﬁxed curve. In contrast, a ﬂoating model works well for the shape
of the curve (the risk reversals) but doesn’t correctly reﬂect price strad-
dles. One way to combine these features is to ﬂoat the volatility curve on
a “path”: a line that gives the relationship between ATM volatility and the
underlying price.

Estimating the slope of the path can be tricky. As we showed above,
the statistical relationship between the level of volatility and the movement

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

Implied Volatility

151

in the underlying is difﬁcult to measure. Many traders like to use a slope
that is equal to the at-the-money tangent of the implied volatility curve. This
seems to ﬁt many markets reasonably well.

SUMMARY

(cid:1)

(cid:1)
(cid:1)

The most important implied volatility for a trader is the at-the-money
level. Most of the implied volatility movement is a shift in the level of
volatility. The slope and curvature of the implied curve are of dimin-
ishing variability (and hence importance).
Implied volatility is mean reverting.
The shape of the implied volatility curve tends to be relatively stable
in a given product, although the actual reason for the smile can vary
dramatically between products.

P1: OTA
c08

JWBT294-Sinclair

May 6, 2010

21:43

Printer: Courier Westford, Westford, MA

152

