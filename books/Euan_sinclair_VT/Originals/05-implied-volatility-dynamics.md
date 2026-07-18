# Chapter 5: Implied Volatility Dynamics

C H A P T E R 5

Implied Volatility
Dynamics

67

In the previous chapters, we have looked at ways to measure and forecast

realized volatility. In a sports gambling context, this would be akin to
our forecasting which team would be most likely to win the game. In this
chapter, we look at the ways implied volatility can move. This would be
the equivalent of predicting how the bookmakers’ line might move before
the game. Remember that we are not trading either realized or implied
volatility directly. We are trading the spread between the two, so edge can
be found on both sides.

It is difﬁcult to talk about the characteristics of the implied volatility
because there are a number of implied volatilities; generally each distinct
put/call pair has its own volatility. This forms the well-known volatility
surface. Figure 5.1 shows a typical volatility surface for a set of index
options, the NASDAQ-100 Trust Series 1 exchange-traded fund (QQQQ).
It has signiﬁcant structure both across strikes and maturity. We separately
show the strike and term structure in Figures 5.2 and 5.3.

Before we analyze the shapes that the surface takes, let’s take a moment to
remember what is important to us as traders. When trading vanilla options
we are primarily interested in things that move. Shapes are less important
to us. Changes in shapes may be important. If we were trading structured
products this may well not be the case. Here the volatility smile would
be an input to another model, and taking the shape into account could be
necessary to avoid arbitrage. We look at such an example in Chapter 13
where we discuss options on leveraged exchange-traded funds (ETFs).

One way of determining the relative importance of different types of
movement is principal component analysis (PCA). This is a mathematical

Volatility Trading,   Second Edition.    Euan Sinclair
© 2013 Euan Sinclair. Published 2013 by John Wiley & Sons, Inc.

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

0.45

0.4

0.35

0.3

0.25

0.2

0.15

0.1
0.05

0

68

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55

Strike

142

16

Time (Days)

FIGURE 5.1 The Implied Volatility Surface for QQQQ on August 1, 2007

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

0.5

0.45

0.4

0.35

0.3

0.25

0.2

0.15

0.1

0.05

0

40

41

42

43

44

45

46

47

48

49

50

51

52

53

54

55

Strike

FIGURE 5.2 The Implied Volatility of the August Options as a Function of Strike for
QQQQ on August 1, 2007

technique used to reduce the dimensionality of data sets. For an introduction,
refer to Alexander (2001a). Derman and Kamal (1997) applied PCA to
S&P 500 and Nikkei options. They examined the daily change in the
volatility surface where it was parameterized by delta and time to maturity.
Skiadopoulos, Hodges, and Clelow (2000) applied PCA to changes of S&P
500 implied volatilities for given maturity buckets, using both strike and
moneyness metrics. Alexander (2001b) applied PCA to daily changes in the
deviations of strike volatilities from the at-the-money (ATM) volatilities.
Alexander’s work is most directly useful to us. She showed that a parallel
shift of the implied volatility smile accounted for between 65 and 80 percent

l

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

i
l

p
m

I

M
T
A

0.228

0.227

0.226

0.225

0.224

0.223

0.222

0.221

0.22

0.219

0.218

0.217

0

20

40

60

80

100

120

140

160

Time (Days)

FIGURE 5.3 The Term Structure of Implied Volatility for the At-the-Money Options
for QQQQ on August 1, 2007

of the total variation of volatility. A tilting of the curve explained a further
5 to 15 percent of the variation, and the curvature component explained
about another 5 percent of the changes. So the most important thing to
understand is the dynamics of the overall level of volatility, followed by the
slope of the curve. Don’t ever forget this point. The dynamics of the smile
can be seductive, and many very smart people have spent a lot of time and
money examining its dynamics, but the level of volatility is many times more
changeable and hence more economically signiﬁcant.

The fact that the overall level of implied volatility is the dominant risk
factor also partially addresses the objection that the at-the-money implied
volatility is not the correct thing to compare to our realized volatility
forecast. Technically this is correct. We should compare our volatility
forecast to the implied volatility swap, a structure consisting of the weighted
average of a continuum of option prices. But in practice this isn’t really
a good way to go about trading the implied/realized spread, for several
reasons:

■ The number of available strikes is usually very limited so the constructed

swap will not be particularly close to its ideal.

■ The bid/ask spread in the options that needs to be crossed makes

construction of the swap very expensive.

■ At-the-money volatility movement dominates the movement of the

implied volatility surface.

69

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

Short Straddle

t
i
f
o
r
P

2.5

2

1.5

1

0.5

0

−0.5

−1

−1.5

−2

−2.5

70

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

80

85

90

95

100

105

110

115

120

Moneyness

FIGURE 5.4 The Payoff of a Short Straddle Position
Note: This is proﬁtable if the underlying doesn’t move too much or is not volatile. This is the option
traders’ working deﬁnition of volatility.

■ Visual inspection of the payoff structure of a straddle position should
clearly show that this position is dependent on the absolute movement
of the underlying (see Figure 5.4). Remember that in Chapter 1 we
stated that we were only thinking of volatility as a crude proxy for
this movement. All ﬁnite samples have volatility. It is just a simple
measurement of an admittedly far more complex phenomenon.

■ Volatility Level Dynamics

First we look at the dynamics of the overall level of implied volatility. We
could examine the actual volatility of the ATM options, but this is tricky.
First note that there generally is no actual at-the-money option. There
is a strike slightly below the actual ATM point and another above it. Each
strike has a put and a call. Finally, each option has a bid price and an offer
price. So to get the ATM volatility we need to construct an appropriately
weighted average of these eight implied volatilities. Next, we have to
average this number with that obtained from another maturity to get a
constant maturity implied volatility. The details and choices involved in
this process can signiﬁcantly alter the ﬁnal number.

Alternatively, we can use a model-free implied volatility such as the
Volatility Index (VIX) index published by the CBOE (this is based on
the S&P 500 index, but indexes based on similar methodologies are
available from commercial vendors such as ivolatility.com). This used to

I

X
V

50

45

40

35

30

25

20

15

10

5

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

FIGURE 5.5 The VIX Implied Volatility Index

be constructed from averaged option implied volatilities but is now based
on the concept of model-free volatility. Figure 5.5 shows the VIX from its
inception at the start of 1990 until the end of July 2007.

So we do the broad analysis of implied volatility by using volatility indices,
but we have to trade the level given by the at-the-money option. This is just
another example of the messiness inherent in trading.
Several crude features can be seen immediately:

■ The level of the VIX has two regimes: a high and volatile regime where it
oscillates between 20 and 40, and a regime where it is quieter and stays
between 10 and 20.

■ The volatility of the index is positively related to the level.

■ There are more large moves up than down.

■ It seems to be, locally at least, mean-reverting.

This last statement needs further elaboration, as it is something that is

often said but equally often left undeﬁned. (See accompanying box.)

71

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

Mean Reversion

Traders and analysts often say that volatility is a mean-reverting process
(this was a reason that we preferred the generalized auto regressive
conditional heteroskedasticity [GARCH] model to the exponentially
weighted moving average model [EWMA] for forecasting realized

volatility), but there is often a lack of precision in what they mean.
Here we look at several different deﬁnitions of mean reversion so we
can have some unambiguous things to look for when discussing the
dynamics of implied volatility. (Incidentally, the same ambiguity exists
when discussing trends in ﬁnancial markets. It often seems obvious
in retrospect that a trend has occurred but traders ﬁnd it difﬁcult to
deﬁne in advance exactly what one is).

Informal Deﬁnition
A time series is mean-reverting if it falls after reaching a maximum
and rises after reaching a minimum.

This deﬁnition is intuitively appealing. All that needs to be done
is to look at the series, ﬁnd the extreme values, and then see if the
series subsequently reversed from these. According to this thinking,
the equity market was clearly undervalued in the early 1980s and
drastically overvalued in the middle of 1987. Unfortunately, this
deﬁnition is also self-fulﬁlling. It is a truism to say that a series will
be lower after its maximum. This applies to any series at all. We will
need to come up with something more falsiﬁable.

More Formal Deﬁnition
A time series is mean-reverting if its returns have negative autocorre-
lation.

Under this deﬁnition, a below-average return in one period is
compensated for by a higher-than-average return in subsequent peri-
ods. The VIX is mean-reverting under this deﬁnition. It has a daily
autocorrelation of −0.04, weekly of −0.21, and monthly of −0.12.

This model can be simply expressed as

Rt

= ρ(Rt−1

− µ) + µ + σZt

(5.1)

where

R is the returns at time t
ρ is the autocorrelation
µ is the mean return
σ is the volatility of the returns
Z is a draw from a standard normal distribution

A realization of this process is given in Figure 5.6.

72

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

t

R

10

8

6

4

2

0

−2

−4

−6

−8

−10

1 3 5 7 9

1
1

3
1

5
1

7
1

9
1

1
2

3
2

5
2

7
2

9
2

1
3

3
3

5
3

7
3

9
3

1
4

3
4

5
4

7
4

9
4

1
5

Time

FIGURE 5.6 A Mean-Reverting Random Process as Described by Equation 5.1
(The parameters were µ = 0, ρ = −0.2, and σ = 2.8)

Now contrast this with Figure 5.7.

t

R

10

8

6

4

2

0

−2

−4

−6

−8

1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 51

FIGURE 5.7 Weekly Returns of the VIX in 1990

Time

This is obviously not proof of anything, but it is certainly suggestive
that this form of mean reversion is applicable to the VIX, at least for
short periods.

A Trader’s Deﬁnition
A time series is mean-reverting if it can be proﬁtably traded by
methods that assume that moves tend to reverse instead of continue.
This deﬁnition allows for many different processes. It is far broader
than assuming negative autocorrelation. A number of the classical

73

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

technical indicators can form the basis for such a system. (Please note
that we are asserting nothing about the general efﬁcacy of technical
analysis; it is just being used as a test in this speciﬁc case.)

The VIX also passes this test. A simple Bollinger band strategy
where we sell two standard deviations above an EWMA or buy two
standard deviations below an EWMA and exit at the close of the next
day would have been a solid winner. It has produced 62.2 percent
winning trades with average winners being 1.05 points and average
losers being 0.93 points since January 1990. This could be made better
by tweaking the parameters, and by setting the buy level differently
to the sell level to take the asymmetry of movement into account,
but that isn’t the point here. We don’t aim to make a viable trading
system. We just claim that the VIX does what a trader expects a
mean-reverting time series to do. (This system is useless in practice,
as the spot VIX index doesn’t trade. Sadly, things that are easy to price
are usually hard to trade.)
However, the central

idea behind this very simple system is
important. Large implied volatility moves will often reverse. This
should be kept in mind when we enter option positions.

More formal time series models give mixed results. Some researchers
have claimed success in their predictions of implied volatility (Ahoniemi
2006; Brooks and Oozeer 2002), but the models seem to be of limited
practical use as trading tools.

However, there are clear regularities in the evolution of at-the-money
implied volatilities that can form the basis of trades. An example is the
evolution of implied volatilities before a company’s earnings announcement.
The front-month volatility will almost always rise signiﬁcantly in the weeks
before the earnings release. An example is shown in Figure 5.8, where we
see the evolution of the front-month volatility for Apple (AAPL) for the
month before the second-quarter earnings announcement after the close
on April 25, 2007. This pattern of implied volatility rising before the
announcement, then dropping once the news is released, is ubiquitous.

It certainly appears that there is a trading opportunity here. Actually
there are two. The ﬁrst idea is to buy implied volatility a few weeks before
earnings in anticipation of implied volatility rising. This can sometimes
work. Remember, though, that while implied volatility will be rising, the
actual prices of the options will probably not be: You will need the vega
proﬁts and the proﬁts from scalping the long gamma to offset the decay of
the options due to the passing of time. This is certainly worth looking for,

74

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

0.36

0.34

0.32

0.3

0.28

0.26

0.24

0.22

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

0.2
3/19/2007

3/24/2007

3/29/2007

4/3/2007

4/8/2007

4/13/2007

4/18/2007

4/23/2007

4/28/2007

5/3/2007

Date

FIGURE 5.8 The AAPL Front-Month Volatility around the Second Quarter 2007
Earnings Release

although transaction costs limit the applicability of the idea to the more active
stocks.

A direct test of this idea is simple if tedious. Before earnings, we buy the
straddle and hope that the increase in implied volatility and movement of
the underlying compensates us for the time decay in the position.

■ Buy a front-month straddle 10 days (or as close as possible) before earnings
are announced and sell on the close of the day before the announcement.

■ Normalize results by dividing by the price of the underlying (so the results

are independent of the stock price).

We tested this on a sample of 73 stocks (large capitalization stocks with
continuous prices and option data) from Q1 2005 until Q3 2010. Assuming
a bid/ask spread of two cents (this reﬂects costs now, not necessarily what
they were in the past, so these results are of what might be possible now
and going forward and don’t reﬂect what the strategy may have made in
real trading historically), the results are:

■ Forty-three percent of trades were proﬁtable.

■ Win size/loss size is 1.70.

■ The results are skewed positively (skewness of 5.4) and fat-tailed (excess

kurtosis of 76.6).

We need to convert these results into trades. We put a $10,000 notional
size bet on each trade. So, for example, on a $100 stock we would buy one
straddle ($100 stock price times the 100 shares that each option is on). The
results of this are shown in Figure 5.9.

75

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

)
$
(

L
P

40,000

35,000

30,000

25,000

20,000

15,000

10,000

5,000

0

76

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23

FIGURE 5.9 Results of the Long Straddle Strategy

Time Period

It is important to note that Figure 5.9 shows proﬁts on an earnings cycle

basis. The daily variation would be higher.

Although this trade is clearly proﬁtable, we can improve it by looking
at the types of stocks that do well. We noted in Chapter 4 that grouping
stocks by their fundamentals helped us forecast volatility. Are similar effects
in play here?

We analyzed the results as functions of price-to-earnings ratio (PE),
market cap, dividend yield, number of analysts covering the company, and
the dispersion of the analyst earnings estimates, which are deﬁned as (high
estimate-low estimate)/average estimate.

The ﬁrst thing to note is that any relationship is nonlinear and won’t be
captured by correlation. This can be seen in Figure 5.10, where we plot the
P/L as a function of analyst dispersion.

However, we can use a more robust method to look for relationships.
We divide the sample of companies into quartiles for each factor and look
at the average PL. This is shown in Table 5.1.

As we can see, there is no clear pattern when we sort the results by
quartiles for PE, capitalization, yield, or the number of analysts. However,
the relationship to dispersion is interesting. Stocks with high dispersion are
more proﬁtable. High dispersion literally means that the analysts disagree
about the unreleased earnings. This means we are in a situation of uncer-
tainty. The implied volatility of the options increases because of this and
we make money being long volatility. This doesn’t happen instantaneously
because it takes time for the analysts to report their forecasts and the market
to realize that they don’t agree.

5

4

3

2

1

0

)

%

(

/

L
P
e
g
a
r
e
v
A

–1

–2

0

20

40

60

80

Dispersion

FIGURE 5.10 Results of the Long Straddle Strategy as a Function of Analyst Forecast
Dispersion

TABLE 5.1

Proﬁtability ($) of the Long Straddle Strategy
as a Function of Fundamentals

Quartile PE Market Cap Dividend Yield Analysts Dispersion

Lowest
Second
Third
Fourth

51
5
21
7

19
17
41
3

52
−9
10
31

10
23
22
20

3
10
14
48

Next we test the proﬁtability of selling volatility over earnings. Before
earnings we will sell the straddle and hope that the collapse in implied
volatility compensates us for the movement of the underlying.

■ Sell a front-month straddle the day (or as close as possible) before
earnings are announced and buy it back on the close of the day after the
announcement.

■ Normalize results by dividing by the price of the underlying (so the results

are independent of the stock price).

We tested this on the same sample of 73 stocks from Q1 2005 until Q3

2010. The results are:

■ Sixty-four percent of trades were proﬁtable.

■ Win size/loss size is 0.69.

■ The results are skewed negatively (skewness of negative 2.1) and fat-tailed

(excess kurtosis of 12.2).

77

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

30,000

25,000

20,000

)
$
(

L
P

15,000

10,000

5,000

0

–5,000

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23

FIGURE 5.11 Results of the Short Straddle Strategy

Time Period

Sizing in the same way as before, we arrive at the results shown in

Figure 5.11.

As before, we look at the dependence of the results on the fundamental

factors. The results are shown in Table 5.2.

In this case it seems that there is a slight tendency for this strategy to fare
poorly with high PE stocks. Studies have shown that such growth stocks do
react to earnings differently to value stocks and this effect might be related
(He, Lee, and Wei 2010). In any event, the effect observed is weak if it is
even real.

But again we see a link with analyst dispersion: High dispersion leads to
higher proﬁts. There are likely two reasons for this. Remember that we are
trading the implied volatility of the options against the realized volatility of
the stock as it moves in reaction to the news release. As we stated earlier,
high analyst dispersion leads to high implied volatility so we will be selling
the straddle at a good price. But we also beneﬁt from the dispersion with
regard to the actual move of the stock price. Stocks move when news
comes out. News is, by deﬁnition, something that isn’t priced into the stock

78

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

TABLE 5.2

Proﬁtability ($) of the Short Straddle Strategy
as a Function of Fundamentals

Quartile PE Market Cap Dividend Yield Analysts Dispersion

29
Lowest
24
Second
Third
23
Fourth −2

6
30
9
29

16
1
29
30

23
6
20
24

11
14
24
25

already, that is, something contrary to expectations. Wide dispersion is a
reﬂection of the fact that analysts, and hence the market, have no coherent
expectation. There can be no ‘‘surprise’’ if no one agrees on what to expect.
The idea of trading implied volatility’s reaction to impending news
is also applicable to other products. For example, interest rate products
display a similar pattern before large economic releases, and commodity
implied volatilities generally rise before inventory or crop reports. Indeed,
a study by Carr Futures (Panos 1997) showed that from January 1994 until
December 1996, buying delta-neutral straddles at the close on the Monday
of the week of an unemployment report (released on Friday before the
market opens) and selling at the close on Thursday would have realized a
proﬁt of about nine option ticks (a 6.53 percent return).

When we sell options over such an event, it can be helpful to calculate
the jump in the underlying price that is being implied by the option prices.
To ﬁnd the implied jump, we compare the ATM implied volatilities of the
front-month and second-month options. The assumption is that just before
the event, most of the difference will due to the uncertainty because of the
announcement. There may also be other reasons for the difference, but we
hope the event is the dominant one.

First note that if the front-month implied volatility is lower than that of
the second month, the event is not being projected to cause any movement.
If the front month is higher than the second month, we need to ﬁrst
calculate the forward volatility, σ
12, the volatility being implied from the
ﬁrst expiration at T1 until the second expiration at T2. This is

(cid:1)

σ

12

=

σ2
2T2
T2

1T1

− σ2
− T1

(5.2)

where
σ
1 is the implied volatility of the front month
σ
2 is the implied volatility of the second month
The volatility attributed to the event, σ
front-month volatility and the forward volatility.

(cid:2)

(cid:1)

E, is the difference of the

σ

E

=

T1(σ2
1

− σ2

12) =

(σ2
1

− σ2
2)

T1T2
− T1

T2

(5.3)

Now, using Equation 2.12 we ﬁnd that the expected absolute return (the
jump) is

(cid:3)

E(|R|) =

2
π

σ

E

(5.4)

79

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

Using Equation 5.4, we can ﬁnd the expected jump from the front two
implied volatilities and compare this to our estimate of the actual move in
the underlying.

■ The Smile and the Underlying

There are two widely used heuristics that attempt to describe the movement
of the implied volatility smile as a function of the underlying’s moves: the
sticky strike rule and the sticky delta rule. Sticky strike says that the volatility
of a given strike is unchanged as the underlying moves. Sticky delta says that
the smile moves with the underlying so that options with a given delta keep
the same volatility. So, for example, the strike of a 10-delta call will change
but the volatility of the 10-delta call will remain constant. These rules are
also known as ﬁxed skew and ﬂoating or swimming skew respectively.

Neither rule describes real market dynamics particularly well. Derman
(1999) tested the rules by examining S&P 500 options. He found that the
sticky strike rule was used by the market when the underlying was range
bound and the sticky delta rule was used when the market was trending.

In other words, each heuristic works sometimes. This makes sense, as
these rules are really just an encapsulation of the option market’s opinion
at a given time. Traders should be comfortable with both situations and
understand the implications of their choice.

Sticky Strike
Mathematically, this rule says that implied volatility is independent of the
underlying.

∂σ(X)
∂S

= 0

(5.5)

Recall that the instantaneous P/L for a hedged long option position is

1
2

S2(cid:2)(σ2

realized

− σ2

implied)

(Equation 1.7)

Under sticky strike conditions this results makes it possible to set up

portfolios that are arbitrages.

Consider a delta-neutral call spread with the short leg weighted by the

ratio of the individual option gammas.
(cid:2)
(cid:2)

C1(X1) −

C2 (X2)

1

2

(5.6)

80

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

With X1

> X2 and σ(X1) < σ(X2) (i.e., a downward sloping implied
volatility curve). Now if we calculate the PL for this spread, the realized
variance terms cancel and we get

1
2

S2(cid:2)

1(σ2
2

− σ2
1)

(5.7)

This is always positive (we have set up a positive gamma position that

also collects theta).

Sticky Delta
This implied volatility rule also admits arbitrages. Consider a dynamically
hedged, delta-neutral risk-reversal where we are short an out-of-the-money
put and long an out-of-the-money call. Under the assumption of sticky
delta, if the underlying increases, both options’ implied volatilities will
increase. However, the call will now be closer to the at-the-money point
and hence now have more vega than the put. So the call’s value will rise
more than the put’s will fall. The portfolio will make money. Similarly, if
the underlying drops, both options will decrease in value but this time the
short put will fall more and again the portfolio will be proﬁtable.

Another way of seeing that sticky delta can be correct in only a limited
sense is what we have seen in Chapter 3: that realized volatility typically rises
when the underlying falls and that this will lead to a corresponding rise in
the at-the-money implied volatility. Sticky delta doesn’t have this effect: It
keeps the implied volatility of the (changing) at-the-money strike constant.
An attempt to address this is to ﬂoat the volatility curve on a ‘‘backbone’’
or ‘‘path,’’ which is a decreasing function of strike. This is illustrated in
Figure 5.12. The slope of this path can be estimated by regressing historical
implied volatility changes on historical underlying returns, but this is likely
to be fairly inconclusive. In practice the trader normally chooses the gradient
to match current market behavior.

No matter how we have decided to move implied volatility as a function
of the underlying, we should incorporate the volatility change into our
delta. Although formally delta is deﬁned as the partial derivative of the option
price with respect to the underlying, traders typically like it to describe
their total directional exposure, that is, the total derivative.

81

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

dC
dS

=

δC
δS
= ∆

+

BSM

δC
δσ

δσ
δS
+ vega

δσ
δS

(5.8)

l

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

i
l

p
m

I

0.8

0.7

0.6

0.5

0.4

0.3

0.2

0.1

0

82

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

0
8

2
8

4
8

6
8

8
8

0
9

2
9

4
9

6
9

8
9

0
0
1

2
0
1

4
0
1

6
0
1

8
0
1

0
1
1

2
1
1

4
1
1

6
1
1

8
1
1

0
2
1

Strike

FIGURE 5.12 The Implied Volatility and Its Backbone as Functions of Strike

So, for example, if we are using the sticky delta paradigm we would
need to modify the Black-Scholes-Merton (BSM) delta in order to stay
directionally neutral.

■ Smile Dynamics

Next we can examine the nature of the smile. We said earlier that the
smile isn’t as signiﬁcant as the level of volatility. This is true, but it isn’t
totally insigniﬁcant. There are several academic studies that show that smile
effects are proﬁtably tradable if transaction costs are sufﬁciently small (e.g.,
Goncalves and Guidolin 2005; Jha and Kalimipalli 2006). Also, all traders
need to be able to monitor and understand the smile in order to ﬁnd the
best strikes to trade. This becomes most relevant for products with many
strikes, so trades that isolate skewness (ratio spreads and risk reversals)
and kurtosis (butterﬂies and condors) are able to be constructed. It is also
of most relevance to market makers who can enter multilegged positions
without crossing the entire bid/ask spread in the option market.

Smiles exist for a number of reasons (this list is not exhaustive):

■ In many products the typical end user is long and will naturally buy

downside protection.

■ In equity products, longs may also have a propensity to sell calls against

their long stock positions.

■ Upside strikes often trade at a premium to the at-the-money strike in
equities, due to the implied chance of a takeover. (Obviously this will

create a different curve than the previous effect, and which effect is
stronger will be highly product- and period-speciﬁc.)

■ If customers are long puts and short calls, then the market makers will
be short puts and long calls. Typically the customers don’t hedge (the
options are their hedge) and the market makers do. At least some of
this hedging is dynamic, and if the market drops toward their shorts,
the market impact of their hedging will increase volatility. The opposite
occurs if the market rallies toward their longs. In this sense the smile is a
self-fulﬁlling prophecy of the dependency of volatility on the level of the
underlying.

■ In equity indexes the skew will be more pronounced than in the individual
stocks that make up the index. The volatility of an index, σ, is related to
the volatility of the components, σ
i, by

σ2 =

N(cid:4)

i=1

w2
i

σ2
i

+ 2

N−1(cid:4)

(cid:4)

i=1

j>1

wiwj

σ

ρ
ij

i

σ

j

(5.9)

where
wi are the component weights
ρ
ij are the correlations between the components

So we can see that there are two ways the index volatility can increase:
Either the component volatilities can increase or the correlations can
increase. Equation 5.9 is equally applicable to realized volatility and
correlation and to implied volatility and correlation. So the implied
volatility of an index also contains an implied correlation effect. Even
if all the components have ﬂat-implied volatility surface, the index can
exhibit a smile if correlation is expected to increase as the underlying
moves. And it is a generally held belief that correlation between stocks
increases in crashes or sharp downward moves.

■ The actual underlying returns are not normally distributed; they exhibit

both skewness and kurtosis.

All but the last of these reasons are related to the buying (or selling)
pressure in the implied volatility market. This is difﬁcult to predict, but the
net effect tends to reach equilibrium in most markets. That is, the implied
volatility curve will take on a certain shape in a given product and then
basically keep that shape (Hafner and Wallmeier 2000; Cont and da Fonseca
2002).

83

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

We need a way to quantify the shape of the smile so that we can monitor
it for deviations from this equilibrium. At this point, we are not saying what
the skew should be. We are only saying what it typically is.

Before we get a little more technical, I would like to mention a simple
way to parameterize volatility smiles. This lets us compare smiles and is
useful as a quick way to do this across different expiries. It could also be
used to compare products of the same class, such as equity indexes or
government bonds. We parameterize the smile by the delta of the option,
and then divide all of the volatilities in a given month by the at-the-money
volatility of that month. This gives a curve that is remarkably constant
through time. I am not aware of any reason why this should be so—it could
well just be an artifact of how market makers have always propagated their
volatility smiles through time.

Table 5.3 shows the surprising effectiveness of this method using the
example of the QQQQ options. In fact, given the amount of interpolation
needed and the width of the bid/ask spread in volatility terms, one could
make the argument that in these terms all of the months had the same smile.
Not a bad start. However, this gives us no way to compare the implied
volatilities to any properties of the realized distribution.

We set up this problem in a way that is similar to our initial approach to
option pricing. We originally thought that options were only dependent on
the square of moves in the underlying, which leads us to price them based
on volatility. We did not think in terms of absolute moves in the stock price.
We used volatility because it would allow us to compare two underlyings
with very different prices. Now we know that volatility isn’t enough; our
process was misspeciﬁed. We need to extend the BSM methodology to
incorporate skewness and kurtosis.

TABLE 5.3 The Raw and Scaled Implied Volatilities of the QQQQ Options as a

Function of the Out-of-the-Money Delta from the Morning of
September 13, 2007

Oct. Raw
Vol.

Nov. Raw
Vol.

Dec. Raw
Vol.

Mar. Raw
Vol.

Oct. Scale
Vol.

Nov. Scale
Vol.

Dec. Scale
Vol.

Mar. Scale
Vol.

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

35.8
31.2
28.8
26.3
24.4
23.5
22.0
20.8
18.7

35.5
30.4
27.8
26.0
24.2
23.4
21.8
20.2
18.6

33.0
29.2
26.5
24.0
22.6
22.2
20.7
19.2
17.8

32.0
28.0
25.7
23.5
22.2
21.8
20.3
18.9
17.6

1.47
1.28
1.18
1.08
1.00
0.96
0.90
0.85
0.77

1.47
1.26
1.15
1.07
1.00
0.97
0.90
0.83
0.77

1.46
1.29
1.17
1.06
1.00
0.98
0.92
0.85
0.79

1.44
1.26
1.16
1.06
1.00
0.98
0.91
0.85
0.79

84

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

Skewness is deﬁned by the third moment about the mean, normalized by

the standard deviation.

1
N

N(cid:4)

i=1

− x)3

(xi

σ3

µ

3

=

(5.10)

This equation is similar in form to Equation 2.1a. If the distribution is
symmetric the skewness will be zero (so, in particular, a normal distribution
will have zero skewness). If the left tail of the distribution is more
pronounced than the right tail, the distribution has negative skewness. If
the opposite is true it has positive skewness. The variance of the skewness
measured from a sample with size N is given by

3) ≈ 6
N
Kurtosis is deﬁned by the normalized fourth moment about the mean:
N(cid:4)

Var(µ

(5.11)

− x)4

1
N

i=1

(xi

σ4

µ
4

=

(5.12)

85

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

It is a measure of the degree of fat-tailedness of the distribution. The normal
distribution has a kurtosis of 3. Distributions with a kurtosis greater than 3
are called leptokurtic. This includes practically all distributions we encounter
in ﬁnance. Distributions with a kurtosis smaller than 3 are called platykurtic.
Because under this deﬁnition the normal distribution is 3, we sometimes
refer to excess kurtosis: kurtosis minus 3. Confusingly, some authors use this
as a deﬁnition of kurtosis. The Microsoft Excel function KURT actually
calculates excess kurtosis.

The variance of the kurtosis measured from a sample with size N is

given by

(5.13)

Var(µ

4) ≈ 24
N
The ﬁrst attempt to include these moments in option pricing was by
Jarrow and Rudd (1982), who worked with the price distribution. They
perturb the lognormal price distribution and express the new price distribu-
tion as an expansion, using lognormal distributions as basis functions. This
will work, but unfortunately the higher moments of the price distribution
are not constant at different maturities, so we would have time-varying
parameters to keep track of. This is a mathematical artifact and would occur
even if the true distribution didn’t change at all.

A better solution was proposed by Corrado and Su (1996). They
performed an expansion (technically a Gram-Charlier expansion) of the
return distribution. This means that the parameters are time invariant (unless
the distribution really did change shape). The European call price is given by

C = CBSM

+ µ

3Q3

+ (µ

4

− 3)Q4

(5.14)

where
µ
µ
CBSM is the normal BSM call value

3 is the skewness of the returns
4 is the kurtosis

√

√

T − d1)n(d1) + σ2TN(d1))

− 1 − 3σ

√

Td2)n(d1) + σ3

T((2σ
√

T((d2
1

Sσ

= 1
6
= 1
24

Sσ

Q 3

Q 4

(5.15)

√

T3N(d1))

(5.16)

where, as usual,

(cid:5)

S
X

ln

=

d1

(cid:6)

(cid:5)

+

r +

(cid:6)

T

σ2

2

√

T

√

σ

T

x(cid:7)

− σ

= d1
d2
N(x) = 1√
2π

−∞

(cid:5)

(cid:6)

dz

−z2
2

exp

is the cumulative normal distribution function and
(cid:6)
−x2
2

n(x) = 1√
2π

exp

(cid:5)

(5.17)

(5.18)

(5.19)

(5.20)

The put/call parity relationship can be used to ﬁnd the value of the put by
P = C − S + X exp(−rT)

(5.21)

Initially, we consider these parameters to be purely implied—that is,
they are only meaningful in the context of the option market and have no
direct relationship to the underlying return distribution. We use the quoted
option prices to back out the option parameters, but now we will not get
an implied volatility for each strike. We will get, from all the options of
a given expiry, an implied volatility, skewness, and kurtosis, reducing our
parameters from one per strike to just three.

To ﬁnd the implied skewness and kurtosis, we work directly from
Equation 5.4, searching for the parameters that minimized the squared

86

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

0.7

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

30

35

40

45

50

55

60

65

70

Strike

FIGURE 5.13 The Mid-Market Implied Volatility of the October Options as a
Function of Strike for GME on September 5, 2007 (ATM Strike Is 49.67)

difference of the quoted market prices and those from the new formula.
Figure 5.13 shows the implied volatility curve for the October 2007 expiry
for GameStop Corp. (GME) on September 5, 2007.

When we minimized the sum of the squares of the differences between
the quoted prices and the Corrado-Su prices from Equation 5.14 by changing
=
the σ, µ
−0.701, and µ

4, we obtained the following results: σ = 0.508, µ
= 4.42.

3, and µ
4

3

Strengths

■ We can now think of implied skewness and implied kurtosis in ways
analogous to implied volatility. So we can maintain records of their
normal ranges and values for the products we trade. We can construct
term structures of skewness and kurtosis.

■ We can directly compare the results with measurements of the realized
moments (again just as we did for volatility). We can construct skew and
kurtosis cones.

Weaknesses

■ The volatility in the Corrado-Su formula is not the at-the-money implied

volatility. This can initially be confusing.

■ The other implied moments don’t really affect the implied smile in the
way we would intuitively want them to. For example, a trader likes to
think of skewness as the linear slope of the implied volatility curve. But

87

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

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

0.8

0.85

0.9

0.95

1

1.05

1.1

1.15

1.2

Strike (as percentage of ATM)

FIGURE 5.14 The Equivalent Implied Volatility as a Function of Moneyness When σ
= 0.50, µ
3

= −0.70, and µ

= 0

4

88

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

if we hold volatility constant, and set the kurtosis equal to zero, the
Corrado-Su model gives a curve of equivalent BSM implied volatilities as
a function of strike, as shown in Figure 5.14.

■ Similarly traders think of kurtosis as causing the convexity of the implied
volatility curve. But if we hold volatility constant and set skewness equal
to zero, the Corrado-Su model gives the curve of equivalent BSM implied
volatilities as a function of strike (see Figure 5.15). Note that it is not
symmetric around the ATM volatility. And the minimum of the implied
volatility occurs below the at-the-money strike.

■ Thus the higher moments are somewhat intertwined in their effects.
We cannot directly attribute a shift in the shape of the curve to either
skewness or kurtosis. See Figure 5.16.

It is possible to obtain negative option prices, and not just for implausible
situations. For example, if the underlying price is 50, there are 50 days
remaining until expiry, interest rates are 5 percent, volatility is 50 percent,
skewness is −0.7, and kurtosis is 0 we would obtain a price of −0.21 for
the 65 strike call. Rubinstein (1998) gives approximate skewness/kurtosis
values where this will not happen. Jondeau and Rockinger (1999, 2001)
use the methods of Barton and Dennis (1952) to derive the boundary in the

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

0.8

0.85

0.9

0.95

1

1.05

1.1

1.15

1.2

Strike (as percentage of ATM)

FIGURE 5.15 The Equivalent Implied Volatility as a Function of Moneyness When σ
= 0.50, µ
3

= 0, and µ
4

= 10

s
s
e
n
w
e
k
S

1.5

1

0.5

0

0

−0.5

−1

−1.5

0.5

1

1.5

2

2.5

3

3.5

4

4.5

FIGURE 5.16 The Skewness/Kurtosis Region, Inside Which the Gram-Charlier
Expansion Is a Probability Density

Excess Kurtosis

skewness/kurtosis space where the Gram-Charlier expansion is positive.
This is shown in Figure 5.16. We see that only relatively mild deviations
from normality are allowable.

The model of Corrado and Su is only directly applicable to European
options, but it is fairly straightforward to implement the idea in a tree
setting where we could apply U.S. (or more general) boundary conditions.
This idea was ﬁrst proposed by Rubinstein (1998), who worked with the
Edgeworth expansion. Haug (2007b) provides code for both Edgeworth
and Gram-Charlier trees.

89

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

■ Term Structure Dynamics

Market makers are typically most focused on order ﬂow and risks in the
shorter maturity options. This is a sensible use of their resources. These
options are both where most volume is and also where trades can change
the overall risk proﬁle most quickly. However, it seems that this attention
on the front months (among other things, obviously) leads to a good trading
opportunity for others.

Because volatility is mean-reverting we would expect one volatility point
change in the front-month options’ implied volatility to be accompanied
by a somewhat smaller one in the back months. However, in practice the
back-month’s implied volatilities tend to move much more than would be
predicted by a rational expectations model: they overreact.

This effect was ﬁrst documented by Stein (1989), but it still exists more
than 20 years later. This suggests to me that there is some psychological
component to the market-makers behavior as the actual methods for trade
execution; volatility surface adjustment and risk management have changed
dramatically over that period.

He hypothesizes that the long-term implied volatility is the average of
the short-term implied volatility and the expected value of the short-term
implied volatility in the future. Speciﬁcally
σl − (cid:4)σ(cid:5) = 1
2

(σs − (cid:4)σ(cid:5) + E(σ

s − (cid:4)σ(cid:5)))

(5.22)

t+∆t

where σl is the long-term implied volatility, σs is the short-term implied
volatility, σ
s is the short-term implied volatility at the future time
t+∆t and <σ> is the long-term average implied volatility. After taking
expectations and rearranging, we get

t+∆t

(σ

t+∆t

s − σs) − 2(σl − σs) = 0

(5.23)

Thus, we can test for misreaction in the implied volatility term structure
by regressing the prediction error (the ﬁrst term of Equation 5.23) onto
the slope of the term structure. According to rational expectations, the
prediction error should be merely noise. Stein showed that this was untrue.
After establishing that the prediction error was systematically biased
he assumed that the instantaneous volatility followed an AR(1) process.
Then he could show that the constant of proportionality relating the levels
of front- and back-month volatilities was too high. The theoretical value
was around 0.85, while in reality it was around 0.95. So the back-month
volatilities substantially overreacted to movement in the shorter duration
options.

90

I

S
C
M
A
N
Y
D
Y
T
I
L
I
T
A
L
O
V
D
E
I
L
P
M

I

Stein actually downplayed the practical implications of the result. He
gave an example where long-term average volatility was 0.15 and the
front-month implied volatility was 0.25. With a proportionality constant of
0.85, the longer dated option should have an implied volatility of 0.15 +
0.85 (0.25 − 0.15) = 0.235. But if the option market was using a constant
of 0.95, the long-dated option’s implied volatility would be 0.245. In 1989,
such a difference was not economically signiﬁcant. In 2012, it certainly is.

■ Summary

Option trading requires knowledge of two types of volatility: realized
volatility, which is a measure of the underlying’s variability; and implied
volatility, which gives the market price of the options. We are interested
in the spread between these two volatilities. Implied volatility dynamics are
also tricky to quantify and forecast. Implied volatilities move more slowly
than realized volatilities, but implied volatilities have a term and strike
structure that also needs to be accounted for. Nonetheless, we can state
some general principles of which the trader should stay cognizant:

■ The most important implied volatility for a trader is the at-the-money
level. Most of the implied volatility movement is a shift in the level of
volatility. The slope and curvature of the implied curve are of diminishing
variability (and hence importance).

■ Implied volatility is mean-reverting.

■ The shape of the implied volatility curve tends to be relatively stable
in a given product, although the actual reason for the smile can vary
dramatically between products.

■ The Corrado-Su model allows us to put implied skewness and implied

kurtosis on the same footing as implied volatility.

91

I

M
P
L
I
E
D
V
O
L
A
T
I
L
I
T
Y
D
Y
N
A
M
C
S

I

