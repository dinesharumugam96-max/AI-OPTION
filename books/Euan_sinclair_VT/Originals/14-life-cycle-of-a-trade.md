# Chapter 14: Life Cycle of a Trade

C H A P T E R 1 4

Life Cycle
of a Trade

In this chapter we examine a single trade in detail. We begin with the

pretrade process of ﬁnding a prospective trade, measure and forecast
volatility, then execute and hedge the options. Most of the actual trading
consists of rehedging according to our predetermined plan and constantly
reevaluating the position so that our exposure is a reﬂection of our current
thoughts. Finally, we exit the trade and go through the posttrade analysis.

239

■ Pretrade Analysis

The pretrade planning and analysis is usually the most important part of any
trade. This is especially true for trading volatility, as our edge will only be
accumulated slowly and noisily. Without a good plan in place, it is very easy
to second guess ourselves during the trade.

June 25, 2007

Apple computer (AAPL) was a darling of the market. Positioned at the
conﬂuence of the fashion and technology industries, it could seemingly do
no wrong as its share price increased to more than $125 per share. Over
the previous ﬁve years it had rallied on a split-adjusted basis from $8.57,
an increase of 1,358 percent, as compared to a gain of 54 percent for
the S&P 500. The iPod was a cultural phenomenon and the Mac versus
PC commercials were generally adored. The iPhone launch scheduled for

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
e
s
o
C
-
o
t
-
e
s
o
C

l

l

0.6

0.5

0.4

0.3

0.2

0.1

0

240

E
D
A
R
T
A
F
O
E
L
C
Y
C
E
F
I
L

3/24/2006

7/2/2006

10/10/2006

1/18/2007

4/28/2007

8/6/2007

FIGURE 14.1 The 30-Day Close-to-Close Volatility

Date

June 29 was expected to be the catalyst for another explosive burst.1
Apple was a perfect example of the stock that people many expected
to rally and rally big. Conversely, the hype was attracting the standard
number of contrarian types who were predicting a huge impending ﬂop.
This is the sort of situation that can easily result in overpriced options as
directional traders bet on large moves, bidding up the value of both puts
and calls.

July implied volatility had been going progressively more bid for several
weeks, rallying from the mid-twenties to the high thirties. Figures 14.1 to
14.5 show the various volatility measurements.

Table 14.1 shows the numerical values of all the volatility estimates,
and Figure 14.6 uses the volatility cone to put the current situation into a
historical context.

After some discussion and eyeballing the data, we arrived at a consensus
forecast of 29 for realized volatility over the next three weeks (the duration
of the July option contracts). July implied volatility was 41 bid. This gave
an edge of 41 percent. The normal spread for AAPL was around 20 to 25
percent. To put this in context of the overall market, the VIX was trading
16.5 and our forecast volatility was 12.6 percent for an edge of 31 percent.
This spread was a little higher than usual but not dramatically so.

1An excellent appraisal of the attitudes of the ﬁrst group of iPhone buyers was provided by
Charles Golvin of Forrester Research on CNBC’s Morning Call on July 2, 2007. He noted
that Apple had to sell to others beyond this hardcore group who bought the iPhone for
‘‘fantasy fulﬁllment’’ and ‘‘the realization of all their dreams.’’ This comment reﬂects both
the bullish hype from one group and the bearish response from another.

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
n
o
s
n
k
r
a
P

i

0.4

0.35

0.3

0.25

0.2

0.15

0.1

0.05

0

3/24/2006

7/2/2006

10/10/2006

1/18/2007

4/28/2007

8/6/2007

FIGURE 14.2 The 30-Day Parkinson Volatility

Date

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
s
s
a
l
K
-
n
a
m
r
a
G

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

3/24/2006

7/2/2006

10/10/2006

1/18/2007

4/28/2007

8/6/2007

FIGURE 14.3 The 30-Day Garman-Klass Volatility

Date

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

l
l

e
h
c
t
a
S
-
s
r
e
g
o
R

0.4

0.35

0.3

0.25

0.2

0.15

0.1

0.05

0

3/24/2006

7/2/2006

10/10/2006

1/18/2007

4/28/2007

8/6/2007

FIGURE 14.4 The 30-Day Rogers-Satchell Volatility

Date

241

L
I
F
E
C
Y
C
L
E
O
F
A
T
R
A
D
E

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
g
n
a
h
Z
-
g
n
a
Y

0.6

0.5

0.4

0.3

0.2

0.1

0

3/24/2006

7/2/2006

10/10/2006

1/18/2007

4/28/2007

8/6/2007

FIGURE 14.5 The 30-Day Yang-Zhang Volatility

Date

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
z
i
l
a
u
n
n
A

0.6
0.55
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

30

60

90

120

Time (Days)

FIGURE 14.6 The Two-Year Volatility Cone for AAPL

TABLE 14.1 Volatility Estimates

Yang-Zhang
Close-to-close
Parkinson
Garman-Klass
Rogers-Satchell
GARCH
High-frequency

31.1
28.3
27.2
29.9
27.4
36.1
21.0

At this point, we were reasonably conﬁdent that we had an edge in the
spread between implied volatility and realized volatility, both on absolute
and relative levels. We also had a clear catalyst that had caused this spread
and which we thought was being overplayed by the popular media. We
decided to go short AAPL implied volatility.

242

E
D
A
R
T
A
F
O
E
L
C
Y
C
E
F
I
L

The Trade During the afternoon of June 25 we started to sell. We sold a 12
lot of July 125 calls at 5.1 and bought 500 shares at 124.08 (giving an implied
volatility of 41.2). Later, as the market broke, we sold 50 of the July 125
straddles at 10.7 and sold 300 shares at 122.27 (implied volatility of 40.85).
At the end of the day we were short $1,450 vega, giving us an expected proﬁt
of roughly $16,000. Our hedging band, using the Zakamouline scheme, was
initially 800 shares around the Black-Scholes-Merton (BSM) delta (so we
considered any position within 800 shares of ﬂat to be not worth hedging).

Daily Position

Underlying
122.34

Delta
106

Gamma
−346

Theta
1,135

Vega
−1.451

Haircut
Daily P/L
Total P/L

$51,015
$(121)
$(121)

June 26, 2007

AAPL opened slightly higher at 123.97, in line with a slight rally in the
overall market. The stock dropped later in the morning. We sold 50 more
125 calls (at an implied volatility of 42) and underhedged them slightly to
stay within the delta band. Our total expected P/L (proﬁt and loss) was
now $20,000 and our hedging band had widened to 1,000 shares. The stock
came off further later in the day.

Daily Position

Underlying
119.65

Delta
180

Gamma
−470

Theta
1,666

Vega
−1.191

Haircut
Daily P/L
Total P/L

$68,893
$(4,832)
$(4,953)

June 27, 2007

This was a very quiet day. No hedging was required.

Daily Position

Underlying
121.99

Delta
−562

Gamma
−519

Theta
1,716

Vega
−1,995

Haircut
Daily P/L
Total P/L

$89,645
$5,338
$385

243

L
I
F
E
C
Y
C
L
E
O
F
A
T
R
A
D
E

June 28, 2007

This was another very quiet day. No hedging was required.

Daily Position

Underlying

120.56

Delta
−56

Gamma
−552

Theta

1,569

Vega
−1,869

Haircut

Daily P/L

Total P/L

$80,582

$7,044

$7,429

June 29, 2007

There was a slight rally in the stock and some general choppiness, as
iPhone-related chatter seemed to be having some effect. We had to buy in
400 shares on the rally.

Daily Position

Underlying

122.04

Delta
−298

Gamma
−566

Theta

1,707

Vega
−1,911

Haircut

Daily P/L

Total P/L

$84,623

$(823)

$6,606

July 2, 2007

There was practically no movement at all in the stock today. Volatility
softened considerably to 34 and we tried to buy some back on the bid. We
were not ﬁlled.

Daily Position

Underlying

121.26

Delta

714

Gamma
−654

Theta

1,446

Vega
−1,683

Haircut

Daily P/L

Total P/L

$86,127

$7,044

$7,429

July 3, 2007

This morning, we decided to liquidate the position if at all possible. Implied
volatility had softened, we had realized a good proportion of our expected

244

E
D
A
R
T
A
F
O
E
L
C
Y
C
E
F
I
L

P/L, and we had few other positions in our book. This gave us an issue
with lack of diversiﬁcation and we had to be more risk-averse, particularly
with the July 4 holiday coming up. Further, we expected volatility to soften
before the holiday, which would make our liquidation easy even if we had
to lift offers.

We bought back our shorts at an average implied volatility of 29.

Daily P/L

Total P/L

$11,783.75

$18,389.75

■ Posttrade Analysis

In seven days, we made $18,390 on an average haircut of $76,805, thus
giving a return on haircut of 23.9 percent (we can neglect the effect of
interest here as it was only about $100). We lost money on three days, but
on the ﬁrst of these we were incurring costs by actively crossing the bid/ask
spread in the options, and on the second day we were happy enough to sell
more on the offer as the implied volatility went slightly more bid. We don’t
really have enough data points to break this particular trade down further.
This trade was unreasonably successful. We made almost exactly what we
hoped for and did it in seven days, instead of having to hold the position until
expiration as we had planned. This is vastly preferable and is a compelling
reason to look for trades with speciﬁcally timed catalysts that could cause
implied volatility to move your way. Having to hold a trade until expiration
obviously exposes us to more risk.

Our decision to exit was perfectly timed, as at 9:00 A.M. EST, the stock
began a strong rally to close at 127. This would not have worked out well for
us. Implied volatility rose to 43 and we would have lost money hedging our
short gamma. This would be inevitable regardless of our speciﬁc hedging
policy, as a daily range of this size would imply a volatility of about 110
percent. Being short from 30 would have been a loser.

However, if we held our trade until expiration we would still have made
money. Running the trade as a paper trade until expiration, and hedging
according to the strategy we would have used, gave a P/L proﬁle as shown
in Table 14.2 and Figure 14.7.

This is not the perfect trade that we achieved by exiting early, but it is a
solid winner. As our pretrade analysis indicated, we had enough of a margin
for error that the large move on July 5 wasn’t enough to turn the trade into
a loser.

245

L
I
F
E
C
Y
C
L
E
O
F
A
T
R
A
D
E

TABLE 14.2 The P/L of the Paper Trade Held until Expiry

Date

6/25/2007
6/26/2007
6/27/2007
6/28/2007
6/29/2007
7/2/2007
7/3/2007
7/5/2007
7/6/2007
7/9/2007
7/10/2007
7/11/2007
7/12/2007
7/13/2007
7/16/2007
7/17/2007
7/18/2007
7/19/2007
7/20/2007

P/L ($)

(121)
(4,832)
5,338
7,044
(823)
7,044
321
(21,766)
5,112
(584)
2,618
3,414
2,989
(476)
(9)
3,045
(1,305)
1,160
(1,450)

Total P/L ($)

(121)
(4,953)
385
7,429
6,606
13,650
13,971
(7,795)
(2,683)
(3,267)
(649)
2,765
5,753
5,277
5,268
8,313
7,008
8,168
6,718

246

E
D
A
R
T
A
F
O
E
L
C
Y
C
E
F
I
L

$20,000

$15,000

$10,000

$5,000

$0

/

L
P

l
a
t
o
T

$(5,000)

$(10,000)

6/22/2007 6/27/2007 7/2/2007

7/7/2007 7/12/2007 7/17/2007 7/22/2007

FIGURE 14.7 The Theoretical P/L for the AAPL Trade

Date

We do these trades on the premise that implied volatility is incorrect over
the lifetime of the option. It is average volatility that is important. We can
afford to have a few bad days. The actual close-to-close realized volatility
was 30.1 percent. We sold an average level of about 41.6 percent and our
initial vega was about $1,900. We would have thereby expected to make
$1,900 × (41.6 − 30.1) = $21,850. So we were actually unlucky, but

not because we predicted volatility incorrectly—we were almost exactly
correct in our prediction. We were unlucky because we had a large move
that took us away from our short strike. The move occurred where we were
short gamma, and then it was quiet when we didn’t have much volatility
exposure.

What should we have done if we had not exited the trade on July 3?
We would have taken a nasty hit on July 5. We should then reevaluate
whether we have edge left at the new forecast volatility, the new implied
volatility, and the amount of vega we still have remaining. We should do
this continually for all trades. If we still like the trade we should stick with
it. We may even want to add more.

We should never get stopped out of a trade just because we have lost
money. We exit trades if we no longer like them—losing money, while
deeply unpleasant, should never be the sole criterion for exiting. A basic
trader clich´e is to always have a stop, but this is overly simplistic as it doesn’t
take into account the dynamics of the trade. We expect high volatility to be
transient, so stopping ourselves out after every high-volatility burst is not a
good idea. Instead of a stop based purely on our P/L, we have a plan based
on our edge evaluation and our initial trade size. Trades going bad shouldn’t
be too painful if they are kept small enough.

■ Summary

An old trading adage is to ‘‘plan the trade then trade the plan.’’

■ Look for situations where implied volatility differs signiﬁcantly from your

forecasts, both for the speciﬁc stock and in context of the market.

■ Evaluate the fundamental cause for this divergence.

■ Execute the trade in appropriate size and hedge to within your predeter-

mined hedging bands.

■ Hold until either your edge is realized, your volatility forecast changes

signiﬁcantly, or the position expires.

■ Continually evaluate risk in context of your overall portfolio.

247

L
I
F
E
C
Y
C
L
E
O
F
A
T
R
A
D
E

