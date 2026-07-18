P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

C H A P T E R 7

Volatility
Estimation

Although it is always perilous to assume that the fu-
ture will be like the past, it is at least instructive
to ﬁnd out what the past was like. Experience sug-
gests that for predicting future values, historic data
appear to be quite useful with respect to standard
deviations, reasonably useful for correlations, and
virtually useless for expected returns.

—William Sharpe, “Asset Allocation,”
in John L. Maginn and Donald L. Tuttle, eds.,
Managing Investment Portfolios:
A Dynamic Process, 2nd ed. (New York:
Warren, Gorham & Lamont, 1990)

I t is generally accepted by academics that asset returns are unpre-

dictable. This is the basis for the efﬁcient market theory. Here we will
not get into the long-running and contentious arguments over the de-
gree of correctness of this theory, except to note that they can quickly take
on aspects of debates between atheists and religious fundamentalists.

My view is that the theory is correct in the same way that the theory
that the earth is spherical is correct. The earth is not perfectly spheroid, but
from a sufﬁcient distance it looks spherical. The planet’s bumps and irregu-
larities are small and the idea of a spherical earth is a far better descriptive
theory than the one it replaced, the idea that the earth was ﬂat. Using the
spherical earth theory has allowed us to do many useful things such as ﬂy-
ing around the world. However, a pilot who blindly believed in the theory

117

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

118

OPTION TRADING

would put us in grave danger: his theory has no place for “anomalies” such
as mountains. The efﬁcient market theory is similar. Taking it as a starting
point has allowed us to do many things, such as price futures and options
using the principle of no arbitrage. But a good trader makes money by ex-
ploiting the small deviations from the theory without bothering to argue
that markets are totally inefﬁcient.

One reason that returns are so nearly perfectly unpredictable is that
if there were exploitable patterns, smart traders would take advantage of
these and soon the anomalies would be traded away. Imagine a stock is
trading at $100, but smart traders know it will soon rise to $105. They will
buy it. They will continue to buy it until it gets to $105. Acting on their
prediction makes their prediction come true. Their action then renders the
prediction worthless. In the limit of many traders acting quickly, knowing
a stock will rise to a certain level will cause it to instantaneously be at that
level. The proﬁt motive eliminates predictability.

Why would the same argument not apply to the prediction of volatility?
The principal reason is that the linkage between a correct prediction of
volatility movement and proﬁtability is far weaker than with purely direc-
tional instruments and directional predictions. Indeed it is quite possible to
predict realized volatility correctly and lose substantial amounts of money
when trading options. So the smart trader argument for bringing about mar-
ket efﬁciency is less persuasive. The availability of variance swaps should
serve to make the volatility market more efﬁcient, but as of the time of writ-
ing these are relatively illiquid and only available to the interbank market
(even moderately large hedge funds will have trouble trading and clearing
variance swaps). The VIX futures (futures on the CBOE implied volatility
index) do not add anything signiﬁcant to this debate, as these are futures
on implied volatility, not on future realized volatility, which would be far
more useful.

The next thing to consider is that volatility is not directly observable.
An asset’s price can be directly observed. At any time we can see its bid,
ask, and last prices. These may be old, wide, or for small size, but at least
they are real. Volatility is not like this. There is no such thing as the volatil-
ity. Volatility is deﬁned in terms of the average deviation from another av-
erage. So we need to specify what averaging period we are using. There are
many different ways to estimate volatility (using closing prices over differ-
ent time periods, using daily ranges, using various combinations of opens,
closes, highs and lows, etc.) but they are all just estimates. So much of
the art of volatility prediction involves carefully measuring volatility. This
is not an issue when trying to predict returns. This means that volatility
prediction can be proﬁtable because it is a hard problem

Once we have estimated current volatility, rough forecasts are sur-
prisingly easy to make. Tomorrow’s volatility will be the same as today’s.

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

119

Very long-term volatility will be what it always has been. Anything between
these two points is just a matter of interpolation.

DEFINING AND MEASURING VOLATILITY

Measuring volatility is not like measuring price. Price is something that
can be directly observed. Instantaneous volatility is unobservable. Volatil-
ity needs time to manifest itself. Measuring it is something of an art form
and we need to choose between various statistical estimators. But trying to
ﬁnd a deﬁnitive estimator is probably a fool’s errand. Instead we will look
at several different estimators, learn their strengths, deﬁciencies, and how
each should best be applied.

The standard deﬁnition of volatility is as the square root of the vari-

ance. Variance is deﬁned as

s2 =

1
N

N(cid:1)

i=1

(xi − x)2

Where xi are the logarithmic returns,

xi = ln

(cid:2)

(cid:3)

Si
Si−1

(7.1)

(7.2)

W H Y U S E L O G R E T U R N S ?

We have an asset that starts at $100 and moves to $99. There are a number of
ways to characterize this $1 price change.

(cid:1)
(cid:1)
(cid:1)

As a simple return, $99 − $100= −$1.
As a percentage return, −$1/$100= −1 percent
As a logarithmic return, ln($99/$100) = −0.0100503

Which should we use? The choice becomes important when we consider the

eﬀect of compounding. The mean return is deﬁned as

r = 1
N

N(cid:1)

i=1

ri

Imagine that our asset price series is $100, $99, $104.94, and $115.43.
This corresponds to three successive daily returns of −1 percent, 6 percent, and
10 percent. The mean return is

r = 1
3

(−1% + 6% + 10%) = 5%

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

120

OPTION TRADING

However, after three days we have accumulated $115.43, so the total return

is 15.43 percent. Total return is deﬁned by

r =

N(cid:4)

i=1

(1 + ri ) − 1

One of the great beneﬁts of using the slightly less intuitive logarithmic
returns is that compounding is much easier to handle. To get the N-period
logarithmic return, we simply add the consecutive single-period log returns.
Returning to our initial example, the daily logarithmic returns are −0.0100503,
0.0582689, and 0.0953101. The sum of these is 0.1435287. Inverting the log-
arithmic return equation we get a ﬁnal price of

S = $100 exp (0.1435287) = $115.43

So using log returns means we can easily construct the total return from
the daily returns. For small returns logs are approximately equal to percentages
but logs compound far more nicely.

x is the mean return in the sample and N is the sample size,

x =

1
N

N(cid:1)

i=1

xi

(7.3)

Example: The daily closing price of Microsoft (MSFT) from the 1st of
October, 2008 until the 31st of October 2008 is tabulated in Table 7.1. We
also calculate the logarithmic returns, the mean and the squared difference
of the log return and the mean.

So our estimate of the standard deviation is

(cid:5)

1
22

× 0.71333 = 0.0569

When looking at ﬁnancial time series, it is very difﬁcult to distinguish
mean returns (the drift or trend of the price) from variance, and estimates
of the mean return are notoriously noisy, especially for small samples. So
we generally set the mean return in equation 7.1 to zero. This increases
accuracy of measurement by removing a source of noise. Note that we
are not claiming that ﬁnancial instruments have zero drift. We are merely

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

121

TABLE 7.1 MSFT Prices and Returns

Date

10/1/2008
10/2/2008
10/3/2008
10/6/2008
10/7/2008
10/8/2008
10/9/2008
10/10/2008
10/13/2008
10/14/2008
10/15/2008
10/16/2008
10/17/2008
10/20/2008
10/21/2008
10/22/2008
10/23/2008
10/24/2008
10/27/2008
10/28/2008
10/29/2008
10/30/2008
10/31/2008

MSFT
Price

26.48
26.25
26.32
24.91
23.23
23.01
22.3
21.5
25.5
24.1
22.66
24.19
23.93
24.72
23.36
21.53
22.32
21.96
21.18
23.1
23
22.63
22.33

Logarithmic
Return

Mean
Return

Squared
Diﬀerence

−0.00872
0.00266
−0.05506
−0.06982
−0.00952
−0.03134
−0.03653
0.17063
−0.05647
−0.06161
0.06534
−0.01081
0.03248
−0.05659
−0.08158
0.03604
−0.01626
−0.03617
0.08678
−0.00434
−0.01622
−0.01335

−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
−0.00774818
sum

9.44431E-07
0.00010833
0.002238408
0.003852911
3.13934E-06
0.000556574
0.000828393
0.031818776
0.002373816
0.002901095
0.005341882
9.37473E-06
0.001618307
0.002385523
0.005451137
0.001917405
7.2451E-05
0.0008078
0.008935577
1.16157E-05
7.17717E-05
3.13804E-05
0.071336611

acknowledging that trying to simultaneously estimate return and variance
leads to unacceptably noisy results.

s2 =

1
N

N(cid:1)

i=1

(xi)2

(7.4)

This is the sample variance. To estimate the population variance from

this sample variance were need to make the conversion.

σ 2 =

N
N − 1

s2

(7.5)

Unfortunately some authorities choose to avoid this step by directly

deﬁning the sample variance to be

s2 =

1
N − 1

N(cid:1)

(xi − x)2

i=1

(7.6)

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

122

OPTION TRADING

so that is already an unbiased estimator for the population variance. It is
very important to know exactly which deﬁnition you are dealing with and
this seems to be a recurring source of confusion. Always check for the
N−1 factor in the denominator. The Excel function, Var, uses this second
convention.

If we choose not to incorporate the mean into our estimate of the MSFT
volatility, we obtain 0.0575 instead. Further, if we apply the sample size
adjustment of equation 7.5, we measure the volatility to be 0.0588.

This is our estimate of the daily volatility. We can also measure
volatility over other time intervals. However, it is conventional to express
all volatility estimates in terms of annualized volatility. To make this
translation we multiply our estimated volatility by the square root of the
number of periods in a year. For example, in the United States equities are
generally open for trading 252 days in a year. (This need not be true for
any given year. For example, the death of a president means the markets
will be closed for a day.) So to convert our daily volatility to annualized
volatility we would need to multiply by the square root of 252. If we had
estimated the weekly volatility, we would use a factor of the square root
of 52 to annualize.

So for our MSFT example, the annualized volatility would be

σ = 0.0588 ×

√

252 = 0.933

(which would often be expressed as “93.3 percent”).

If the historical price series includes the payment of a dividend (or a
stock split), we must adjust the price series. The effect of a stock going ex-
dividend makes it look like volatility existed even though there was none.
It is true that the stock price changes by the amount of the dividend, but
this is only because the dividend has been paid to the stockholder. The
wealth of the stockholder has not changed. If this adjustment is not done
our volatility estimate may well be wrong by a signiﬁcant amount. For ex-
ample, if we have a 3 percent price drop due to the stock going exdividend,
it looks like a 48 percent move on an annualized basis (i.e., 0.03
252). Ob-
viously this is very signiﬁcant.

√

There are several different ways of making this adjustment. The ﬁrst
is to simply subtract the dividend from the price before the exdividend
date. This leaves the absolute values of the day-to-day changes before the
exdividend date unchanged, but if we have enough dividends in the series
this process can lead to negative stock “prices.”

A better method is to multiply by an adjustment factor that leaves the

percentage changes unaffected. This factor is

1 −

dividend
price

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

123

Prices before the exdividend date are multiplied by this factor. This
is “backward adjustment.” Alternatively, it is possible to “forward adjust”
prices, which would mean that the current price will not be the same as the
adjusted price.

B I A S A N D E F F I C I E N C Y

As we have already mentioned, our measurement of volatility will be only an
estimate. Estimates can clearly be good or bad to various degrees. We will chieﬂy
be concerned with two ways of evaluating an estimate: bias and eﬃciency .

Bias

In normal useage it is a criticism to say something is biased. This is not neces-
sarily true in statistics. Bias is deﬁned as the diﬀerence between an estimator’s
expected value and the true value of the parameter being estimated. So if an
estimator consistently over- or underestimates the parameter being measured
it is biased. For example, most mechanical watches run a little fast, so they are
biased estimators of duration.

Note however, that an unbiased statistic is not necessarily an accurate
statistic. If the result of an estimator is sometimes far too high and sometimes
far too low, it could still be unbiased. However it would still be fairly poor.
Conversely, a slightly biased statistic that systematically results in very small
overestimates could be far more useful. This leads us to our second criterion.

Eﬃciency

The eﬃciency of an estimator is the degree that it is stable from sample to
sample. Alternatively, the less prone to sampling error an estimator is, the more
eﬃcient it is. We can also think of the eﬃciency of a statistic as the precision
of the estimate. A more eﬃcient estimator is more precise. It will require fewer
data points to achieve the same degree of precision as a less eﬃcient estimator.

The close-to-close estimator is the most commonly used; however, this
estimator converges to the true volatility slowly. This is a very important
concept to grasp. Figure 7.1 shows the dependence on the variance (of the
sample variance) of various sample sizes.

Sampling error is not the same as measurement error. In a physics ex-
periment we might only be able to measure a certain quantity to a lim-
ited degree of precision, due to the limitations of the measuring device or
the experimental setup. But, at least if we ignore the bid/ask spread, the
price of a stock is an exact number. So the historical volatility is an exact

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

OPTION TRADING

124

0.1

0.09

0.08

0.07

0.06

0.05

0.04

0.03

0.02

0.01

e
c
n
a
i
r
a
V
e
u
r
T
/
)
s
(
r
a
V

0

0

20

40

60

N

80

100

120

FIGURE 7.1 The Convergence of the Variance (of the Sample Variance) to the
True Population Variance as a Function of the Sample Size, N

number. There is no uncertainty due to measurement. But there is uncer-
tainty over whether the measure number is truly representative of the un-
derlying reality. An analogous situation often occurs in sports. When a hit-
ter in baseball goes ﬁve for ﬁve, he did hit 1.000. That is beyond dispute.
But no one would claim he is truly a 1.000 hitter. We have just been lucky
enough to see the portion of his career when he hit well. There will be
other days when he goes hitless. Similarly we need to remember that like
hitting ability, volatility is an unobservable quantity that we can only esti-
mate. Our measurements are distorted reﬂections of the true volatility in
the same way that a handful of plate appearances can only give a partial
picture of a baseball player’s true ability.

Many sports fans are now statistically educated enough to sneer at an-
nouncers who mention a player’s statistics for the previous week as though
they had anything more than very minor signiﬁcance. However many op-
tion traders will still attach signiﬁcance to the volatility of a stock mea-
sured over the last 30 days. How signiﬁcant is this measurement?

A simple approximation for the rate of convergence is given by

var(s) ≈

σ 2

2N

(7.7)

This gives an expression for levels of the conﬁdence interval of
the measured volatility. It is very important to remember this. Volatility

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

125

measurements have signiﬁcant uncertainty associated with them and for
very small sample sizes this can overwhelm any information completely.

Equation 7.7 tells us that using more data (increasing N) will give us
a smaller error. While this is no problem if we are measuring the volatility
of an unchanging process, it is problematic for ﬁnancial markets. If our
data set is too small we will have a noisy measurement of volatility, which
due to sampling error might not be close to the true volatility. Alternatively
if we use too much data we will be using information that is no longer
relevant to the current state of the market. Choosing the right compromise
is something of an art and the most appropriate solution will be dependent
on current market conditions.

However it should be obvious that the commonly used method of mea-
suring volatility from the last 30 closing prices gives an unacceptably large
sampling error. To see this, let’s consider an example. Assume that the true
volatility is 30 percent. Equation 7.7 then tells us that the variance of the
sample standard deviation is 0.32/60 or 0.0015. So the standard deviation is
approximately 0.039. The usual 95 percent conﬁdence interval of two stan-
dard deviations means that we could be off by as much as 0.078. As the
actual volatility was 0.3, this error is about 26 percent of the quantity we
are attempting to measure.

Most traders are completely unaware that this is even a problem. The
fact that they do not know it is a problem is compounded by the fact that
many commonly used systems calculate historical volatility using either 20
or 30 observations. This means the issue the traders are unaware of is quite
large.

A “ Q U I C K A N D D I R T Y ” V O L A T I L I T Y
E S T I M A T O R

Option traders often have to estimate volatility quickly. A useful trick for doing
this is to convert the close-to-close estimator to a form that relates the typical
stock moves to volatility.

We have seen that the standard close-to-close volatility estimator for annu-

alized volatility is

(cid:6)

√

252

σ =

(cid:7) 1

2

1
N

N(cid:1)

t=1

(xt)2

An estimator based on the “typical stock move” is

√

126π

σ =

(cid:6)

(cid:7)

1
N

N(cid:1)

t=1

|Rt|

(7.8)

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

126

OPTION TRADING

where Rt is the range on a given day, that is the logarithmic diﬀerence between
the high and the low. This can be very closely approximated by the percentage
diﬀerence.

This follows because

E [|Rt|] =

(cid:5)

2
π

σ

which means that

average move =

σ S√
126π

≈

σ S
20

(7.9)

(7.10)

This allows a simple translation between daily returns and annualized

volatility.

Multiplying the daily return by 20 gives a useful “quick and dirty” estimate

of annualized volatility.

Example: On the 31st of October 2008 MSFT had a low of 22.12 and a
high of 22.91. The open was 22.53, so this range was 3.51 percent. According
to equation 7.10 we estimate the annualized volatility to be 70 percent.

There are two basic ways of addressing the problem of the large sam-
pling error. The ﬁrst is to use the close-to-close estimator with higher fre-
quency data. This allows us to increase the number of data points without
including inappropriately old data. Alternatively, we can use another esti-
mator that does not throw away all data points other than closing prices.
Each method has limitations. However, using a better estimator is more
generally applicable. If we can ﬁnd such an estimator we could always ap-
ply this to higher-frequency data.

The ﬁrst such estimator was developed by Parkinson. His estimator is

(cid:8)
(cid:9)
(cid:9)
(cid:10) 1

(cid:2)

N(cid:1)

4N ln 2

i=1

(cid:3)
2

ln

hi
li

σ =

(7.11)

Where hi is the high price in the trading period and li is the low price.
As before this would need to be annualized by multiplying it by the square
root of the number of trading periods in a year.

The Parkinson estimator is very similar to our simple “rule of 20.” This

is because to ﬁrst order

(cid:2)

(cid:3)

h
l

ln

≈ 1 −

=

l
h

h − l
h

(7.12)

So the logarithmic range is very close to the percentage range.

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

127

TABLE 7.2 Sampling Error in Parkinson

Variance

Sample Size

Parkinson Variance/
True Variance

5
10
20
50
100
200

0.55
0.65
0.74
0.82
0.86
0.92

It intuitively makes sense that the range could give an estimate of
volatility. That is generally what traders perceive volatility to be. It also
seems likely that this estimate would need fewer time periods to converge
to the true volatility as it uses two prices from each period instead of just
one as with the close to close estimator. This is true. The Parkinson es-
timator is about ﬁve times more efﬁcient at estimating volatility than the
close-to-close estimator.

Unfortunately the Parkinson estimator has a signiﬁcant amount of bias.
Prices are only sampled discretely. This is true both because markets only
trade in discrete units, but more importantly because markets are only
open for part of the day. This means that the unobservable true price may
not make a high or a low when we can actually measure it. So we will
systematically underestimate volatility by using an estimator based on the
observed range. It may seem strange to be speaking of an “unobservable
true price” but we need to remember that volatility is also such an unob-
servable derived variable. Further, one of our assumptions is that markets
are always open and trade continuously. This is a situation where these
incorrect assumptions cause problems.

Table 7.2 gives the underestimation due to discrete sampling as a func-

tion of sample size.

Example If we measure the Parkinson volatility over the last 100 days
to be 0.46, Table 7.2 says that the true volatility would be 0.46/0.86 = 0.535.
The fact that this biases the estimates of volatility low, comes as a sur-
prise to some. There is a pervasive misunderstanding that the Parkinson es-
timator is biased high, as it is impossible to actually trade at the extremes.
The thought process goes something like this. “Using the high and low of
the day the Parkinson estimator says volatility is 30 percent. But I can’t
trade at those prices, so real volatility must be lower than that.” The inabil-
ity to systematically trade at the extremes is true but irrelevant. Parkinson

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

128

OPTION TRADING

makes no claims about being able to trade at the extremes of the range,
just that the range is related to the volatility. It is an estimator of volatility,
not of tradability.

Many other estimators have been proposed. One could argue that we
should spend time on each of these estimators, going through the beneﬁts
and drawbacks of each. I’ve chosen to present only two, because most of
the others are based on either sampling the underlying at ﬁxed time inter-
vals (the close-to-close estimator is the canonical example of this type) or
on using the range as a volatility proxy (the Parkinson estimator is the sim-
plest of this type). As with most things, it is better to deeply understand a
simple concept than to have a superﬁcial grasp of a more complex model.
Surely one of these estimators must be “best”? Not really. All have

weaknesses. All have slightly different strengths.

All of the estimators contain information. Given that we are unable
to decide on purely mathematical grounds, we should consider what the
various estimators are actually telling us and make our choice based on
this criterion. For example, if the Parkinson volatility is 40 percent and
the close-to-close volatility is 20 percent, we can reasonably conclude that
much of the true volatility is being driven by large intraday ranges, and that
the closing prices underrepresent the true volatility of the process. This is
useful knowledge when deciding how best to hedge

Actually it would have been useful knowledge. How useful it will be go-
ing forward is another matter. But it seems reasonable that some classes of
stocks such as ADRs or ETFs based on foreign stocks will have somewhat
predictable Parkinson/close ratios, as much new information is revealed
when these particular stocks are not trading.

It is also useful to remember that the close-to-close volatility is gener-
ally the industry standard. When a trader refers to the historical volatility, it
is almost certainly the close-to-close version to which he is referring. This
can create a trading opportunity if this estimator is signiﬁcantly misesti-
mating the true volatility as in the examples above.

Summary

Close-to-Close Estimator

Good Points
(cid:1)
(cid:1)
(cid:1)

It has well understood sampling properties.
It is easy to correct bias.
It is easy to convert to a form involving “typical daily moves.”

Bad Points
(cid:1)

It is a very inefﬁcient use of data and converges very slowly.

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

129

Parkinson Estimator

Good Points
(cid:1)

Using daily range seems sensible and provides completely separate in-
formation to using time-based sampling such as closing prices.

Bad Points
(cid:1)

It is really only appropriate for measuring the volatility of a Geometric
Brownian Motion process. In particular it cannot handle trends and
jumps.
It systematically underestimates volatility.

(cid:1)

Together, these two estimators work far better than they do individu-

ally. This is mainly because they use completely different information.

FORECASTING VOLATILITY

Now that we have seen how to measure what volatility currently is, we
need to forecast what it will be over the lifetime of the option. This will
obviously be more difﬁcult. We need to always remember that forecasts
are speculative at best, and our degree of conﬁdence in our forecast is as
important as the actual forecast itself.

Practical forecasting is an art rather than a science. There is no sin-
gle correct way to approach the problem. This is the sort of issue that we
deal with in life all the time. How would you estimate the time to make an
unfamiliar journey? Or the length of a home run? Or decide which brand
of car to buy? Statistical and scientiﬁc methods can certainly help, but we
would also use the recommendations and opinions of friends, information
in specialist publications and blogs, and ﬁnally experience and intuition. Fi-
nancial forecasting is the same. Do not become so attached to mathematics
that you forget this basic fact of life.

Before we do any formal forecasting, let’s look at some of the char-
acteristics of what we are trying to forecast. How does realized volatility
behave? Figure 7.2 shows the volatility of the S&P 500 estimated using a
rolling 50-day window from March 1990 until the end of August 2009.

There are some things that seem fairly evident.

(cid:1)

(cid:1)

The volatility of the volatility is positively related to the level: volatility
moves around more at higher levels.
There are more large moves up than down. Volatility tends to spike
higher then slowly relax back down. This is opposite to the behavior

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

130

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
9
9
1
/
5
1
/
3

0
9
9
1
/
4
2
/
2
1

1
9
9
1
/
4
/
0
1

2
9
9
1
/
6
1
/
7

3
9
9
1
/
7
2
/
4

4
9
9
1
/
3
/
2

5
9
9
1
/
8
2
/
8

6
9
9
1
/
7
/
6

7
9
9
1
/
9
1
/
3

4
9
9
1
/
5
1
/
1
1

7
9
9
1
/
9
2
/
2
1

8
9
9
1
/
9
/
0
1

9
9
9
1
/
3
2
/
7

0
0
0
2
/
3
/
5

1
0
0
2
/
3
1
/
2

2
0
0
2
/
2
1
/
9

3
0
0
2
/
5
2
/
6

4
0
0
2
/
6
/
4

5
0
0
2
/
8
1
/
1

1
0
0
2
/
9
2
/
1
1

6
0
0
2
/
0
1
/
8

7
0
0
2
/
4
2
/
5

8
0
0
2
/
6
/
3

5
0
0
2
/
7
2
/
0
1

8
0
0
2
/
5
1
/
2
1

FIGURE 7.2 S&P 500 Volatility

Date

(cid:1)

that we expect from the underlying market, where in most cases we
expect moves down to be sharp and moves upward to be more gradual.
Volatility appears to be mean reverting: the further we get from the
mean value the more we are likely to be pulled back towards it.

These general features need to be kept in mind as we try to make

volatility forecasts.

The simplest forecasting method is to simply assume that the next N
days will be like the last N. So if we have measured the volatility (using
whatever estimator) over the last 30 days to be 20 percent, we will use this
as our forecast for the next 30. This is not a bad place to start and it is the
default forecast for most traders. This is sometimes known as the moving
window method. The obvious problem with this forecast is that a big move
in the stock’s price, for example a jump due to good earnings, will stay
in the volatility estimate for N days, then drop out abruptly. This effect is
shown in Figure 7.3.

This is an artifact of the forecast procedure. Clearly the volatility fore-
cast after the jump should not be 100 percent. The jump, a huge event, has
already happened and is very atypical. Obviously it is biasing the forecast
(note that it is not biasing the measurement of what volatility actually was.
Volatility over the previous 30 days was indeed 100 percent). A standard
way to address this is to use the exponentially weighted moving average
model. This takes the form

σ 2
t

= λσ 2

t−1

+ (1 − λ) r2

(7.13)

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

131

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
y
a
D

-
0
3

1.2

1

0.8

0.6

0.4

0.2

0

6
0
0
2
/
0
2
6

/

6
0
0
2
/
5
/
7

6
0
0
2
/
9
1

/

7

6
0
0
2
/
2
/
8

6
0
0
2
/
6
1

/

8

6
0
0
2
/
0
3

/

8

6
0
0
2
/
4
1

/

9

6
0
0
2
/
8
2

/

9

6
0
0
2
/
2
1
0
1

/

6
0
0
2
/
6
2
/

0
1

6
0
0
2
/
9
/
1
1

6
0
0
2
/
4
2
/

1
1

6
0
0
2
/
8
/
2
1

6
0
0
2
/
2
2
2
1

/

7
0
0
2
/
0
1

/

1

7
0
0
2
/
5
2

/

1

7
0
0
2
/
8
/
2

7
0
0
2
/
3
2

/

2

7
0
0
2
/
9
/
3

7
0
0
2
/
3
2

/

3

7
0
0
2
/
9
/
4

7
0
0
2
/
3
2

/

4

7
0
0
2
/
7
/
5

Date

FIGURE 7.3 The 30-Day Moving Window Close-to-Close Volatility for True Reli-
gion Apparel, Inc. (TRLG), between June 20,th 2006, and May 7, 2007

where λ is a parameter between zero and one. This models the variance
as a weighted average between the most recent squared returns and the
previous variance. A lower value of λ means less emphasis is placed on
the more distant past and more on the most recent observation. Generally
values of between 0.9 and 0.99 are used.

This method has the virtues of being simple to use and understand. It
is useful for smoothing volatility estimates during normal times. However
it is a stupid way to deal with large one-off events. If the event truly was
an outlier we would be better off completely excluding it from our data
set when we forecast what volatility will be in the future. An exponential
weighting may smooth the jumps in our volatility forecast, but it does so
purely to make things look pretty: a better solution is for the trader to de-
cide if the event really was an outlier and if it was to then exclude it or to
treat it as a somewhat special case that could occur again and weight its
contribution accordingly. To postulate that its effect decays exponentially
really just dodges the issue. For example, a jump due to earnings is clearly
an abnormal event. It would be good trading practice to exclude this from
future forecasts (unless they include future earnings dates). Why would it
make sense to use an exponential decay? The earnings announcement was
a single event. There will not be a lesser earnings announcement the next
day as well, and an even smaller one the day after that. Figure 7.4 shows
the volatility of TRLG over the earnings period calculated using both the
EWMA (exponentially weighted moving average) and using a simple rolling
window with the earning date excluded. I would argue that in this situation
simply throwing out the earnings day is a better approach.

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

OPTION TRADING

132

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

1.4

1.2

1

0.8

0.6

0.4

0.2

0

8/22/2006
8/7/2006
7/6/2006
6/20/2006
7/21/2006

9/7/2006
9/22/2006
10/9/2006
11/24/2006
11/8/2006
12/27/2006
12/11/2006
10/24/2006

1/16/2007

1/31/2007

2/15/2007

3/20/2007
3/5/2007

4/4/2007
5/7/2007
4/20/2007

FIGURE 7.4 The 30-Day Moving Window “Jump Excluded” Close-to-Close Volatil-
ity and the EWMA Volatility for True Religion Apparel, Inc. (TRLG), between June 20,
2006, and May 7, 2007

Date

A problem with these methods is that they do not take into account
the context of the most recent measurement. Context is always of utmost
importance to traders. Simply put: the same measurement can mean very
different things at different times. We have already stated that volatility is
a mean reverting process; high volatility is likely to be followed by periods
of lower volatility and vice versa. The EWMA forecast ignores this. The
forecast variance tomorrow is the same as the forecast variance for the
day after and for all days after that.

The famous GARCH (Generalized Auto-Regressive Conditional Het-
eroskedasticity) family of models addresses this by adding a long-term av-
erage variance that we expect variance to revert to, so that if variance is
currently high we may expect it to stay high in the near term (as in the
EWMA model), but that it will eventually revert to normality. This has been
extensively studied but is somewhat beyond the scope of this text.

VOLATILITY IN CONTEXT

Much work has been done trying to predict volatility. The 2003 Nobel Prize
for economics was given for work in this area. However for a trader this
work probably is not very useful. Traders need a forecast of the volatility

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

133

distribution. Selling one-month implied volatility at 15 percent might seem
like a good idea if we have a forecast of 12 percent. It will seem like less
of a good idea if we know that in the previous two years the one-month
realized volatility has had a range of 11 percent to 35 percent, so you will
be selling volatility when it is already very close to the low of its range. It
is not just the forecast that is necessary. It is putting the forecast into the
context of a volatility range. A simple way to do this is through the use of
volatility cones.

As stated by Burghart and Lane in their seminal paper on the subject,
“The purpose of a volatility cone is to illustrate the ranges of volatility ex-
perience for different trading horizons.” Let’s look at the example of MSFT
volatility for the two years ending December 30, 2009.

We calculate volatility (here we use the close-to-close estimator, but
there is no reason another estimator could not be used) over (non-
overlapping) periods of 20 trading days, 40 trading days, 60 trading days,
and 120 trading days. These correspond closely to one calendar month,
two months, three months, and six months. The results are tabulated in
Table 7.3 and displayed in Figure 7.5.

When displayed graphically we can see why this method was called
a volatility cone. The cone shows the tendency for short-term volatilities
to ﬂuctuate more widely than longer-dated volatilities. This is due to the
effects of increased sampling errors for short-term estimates and the fact
that big moves will be averaged away in the longer term.

In order to gain the most information from a given price series it would
generally be necessary to use overlapping data. This will induce an artiﬁ-
cial degree of correlation in the estimates of volatility and will bias our
results somewhat. This is because if I am using a 30-day volatility and
roll this forward by one day, I will still have 29 data points in common
with the ﬁrst data set. The two volatilities I calculate will be highly corre-
lated because they are almost the same. Hodges and Tompkins found that

TABLE 7.3 The Volatility Cone for MSFT, Generated from the Two Years of

Closing Prices Ending on December 31, 2008

20-Day
Volatility

40-Day
Volatility

60-Day
Volatility

120-Day
Volatility

Maximum
75 percent
Median
25 percent
Minimum

0.969
0.370
0.271
0.205
0.123

0.887
0.350
0.306
0.206
0.147

0.807
0.335
0.312
0.201
0.155

0.620
0.327
0.309
0.250
0.178

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

134

OPTION TRADING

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

1.2

1

0.8

0.6

0.4

0.2

0

20

40

60

120

Time (Days)

FIGURE 7.5 The Volatility Cone for MSFT, Generated from the Two Years of Clos-
ing Prices Ending on December 31, 2008

variance measured from overlapping return series needs to be multiplied
by the adjustment factor,

m =

1

+

h2 − 1
3n2

1 −

h
n

(7.14)

Where h is the length of each sub-series (e.g., 30 days) and n = T − h
+ 1 is the number of distinct subseries available for a total number of ob-
servations, T. Using this adjustment factor means we can use rolling win-
dows for estimating volatility, which makes volatility cones a very useful
trading tool.

Sadly, volatility cones are often not very helpful to market makers or
other very active traders. This is because whenever the volatility cone tells
you that implied volatility is historically high, these traders will already be
short it. Generally they will have been selling it all the way up, and will now
be sitting on a losing position. But at least they will now know that implied
volatility is at an all-time high, and now might not be the best time to cover.
Few underlying markets trade completely independently of all others.
When trading equity options in particular, we need to be aware of not just
the stocks we have positions in but also the entire stock market.

The volatility cone is very useful for placing current information from a
stock (realized volatility, implied volatility, and the spread between them)
into historical context. But it does not place this information in the context
of the current overall market. This is also something to monitor. If we had
a choice of selling the MSFT implied volatility at 100 percent when real-
ized volatility is 80 percent, or selling the S&P 500 implied volatility at 60
percent when its realized was 50 percent, we should think carefully. We

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

Volatility Estimation

135

are not getting much more edge (in percentage terms) for selling the sin-
gle stock than we are for the index. You need to use the implied/realized
spread of the index as a benchmark for the amount of edge you look for in
all of your trades.

When making forecasts we will generally ﬁnd that the implied volatility
is equal to or signiﬁcantly above our forecast volatility. For example, it is
not uncommon for our forecasts to be 30 percent below current implied
volatilities, but we practically never see the converse. There are a number
of obvious reasons for this.

(cid:1)

(cid:1)

(cid:1)

By selling implied volatility we are selling insurance. Thus there is a
risk premium associated with this.
Market microstructure encourages implied volatility to be biased high.
Market makers make the bulk of their money by collecting the bid-ask
spread in the options. They will willingly bias their quotes a little too
high to protect their business. In essence they are buying insurance
(they want to be slightly long volatility exposure), as any prudent busi-
ness owner will do.
Perfectly reasonable things could happen that have never happened in
the past. These things will not be taken into account if we base our
forecast only on past data.

B A D T H I N G S H A P P E N

At 9:54 CT on September 8, 2008, a story hit the news wires that said United
Airlines (UAUA) had ﬁled for Chapter 11 bankruptcy. The stock, which had been
trading around $11.80, plummeted. In four minutes it had dropped to as low
as $3.00. In the next seven minutes it rallied back to $7.99, before the stock
was halted. At this point the implied volatility of the September 12.5 straddle
had increased from 135 percent to over 600 percent.

Could a trader have planned for this? To a certain extent all equity options
have the bankruptcy event as part of their risks, but these events do not typically
occur with no warning at all, and typically not without the stock being halted
beforehand.

What happened in this case? The South Florida Sun Sentinel web site some-
how posted a six-year-old story from the Chicago Tribune with the date changed.
This was e-mailed to Bloomberg by a staﬀer for the investment advisory ﬁrm
Income Securities Advisors. This is when the market noticed (apparently The
Florida Sun Sentinel is not read by many traders). It then took time for United
to issue a denial and for the stock to be halted. At 11:30 the stock reopened at
a price of $11.3.

P1: OTA
c07

JWBT294-Sinclair

May 5, 2010

7:17

Printer: Courier Westford, Westford, MA

136

OPTION TRADING

In the confusion, American Airlines had 20 percent wiped from its market
capitalization. So did Continental, Northwest Airlines, and Delta. Even the S&P
500 dropped over 1 percent.

This was not a case of a stock dropping because of bad news. Obviously
that happens. This was a case of a stock dropping because of a “bad” news
story delivered by a reputable news source in the normal way. This was not the
malicious lie of a clearly biased blogger, but a real newspaper. The increasingly
automated nature of digital news services means such events will probably be-
come more common, but to my knowledge this was the ﬁrst time such an event
had moved the market to this degree.

No matter how experienced you become, no matter how careful you are, no
matter the depth of your research, at some point an event will occur that you
have not anticipated. It could well be an event that neither you nor anyone else
could have possibly anticipated. It could be an event that has never occurred
before and will never occur again. These events are one reason the implied
volatility will seem to be biased high.

For a position trader, context adjusted volatility cones can be very use-
ful as these traders can monitor volatility without having to continuously
make markets. They can wait to establish a position as it reaches the highs
(and the market-makers will generally be eager to lighten up their positions
at this point). Position traders have to take advantage of the fact that they
can be selective. They can, indeed they must, wait until an opportunity ap-
pears.

SUMMARY

(cid:1)

(cid:1)

(cid:1)
(cid:1)

(cid:1)

Estimate volatility using a variety of methods, keeping in mind the
strengths and weaknesses of each.
Try to choose a sample length that achieves a balance between includ-
ing data from periods that are no longer relevant and using too little
data so that sampling error dominates.
Place the forecast in context by using a volatility cone.
Further consider the state of the entire market to determine if the par-
ticular implied volatility under examination is at an extreme level or
whether this is just an appropriate level given the state of the broad
market.
Be selective. Wait for an edge that is clear, measurable and understand-
able.

