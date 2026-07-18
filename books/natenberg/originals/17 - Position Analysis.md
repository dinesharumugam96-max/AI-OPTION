Position Analysis _

When a trader first enters an option market, his initial concern is usually finding
strategies with sufficient profit potential to justify making a trade. As a trader becomes
more actively involved in options, he finds that an increasingly greater portion of his
time is spent analyzing the positions he has already taken. What are the risks to the
position? What are the rewards? And what action should be taken if market conditions
change either in the trader’s favor or against him? Simple volatility spreads, directional
spreads, or arbitrage strategies are relatively easy to analyze. As positions become more
complex, the risks associated with the position may not be as easy to identify.

The first step in analyzing a position is to determine how the position will react to
changing market conditions. One way to accomplish this is by looking at the total risk
sensitivities of the position (delta, gamma, theta, vega, rho). Unfortunately, the risk
sensitivities are only reliable under narrowly defined market conditions. Since it is often
dramatic changes in market conditions about which a trader must be concerned, simply
looking at the risk sensitivities rarely enables a trader to grasp fully the risks associated
with a position. Moreover, most traders find it easier to interpret graphic information
than a series of numbers. For all of these reasons, it is oftenuseful to graph a position’s
value under a variety of market conditions.

SOME SIMPLE EXAMPLES
Let’s start with a simple position:!
Stock price = 99.00; — Time to June expiration = 7 weeks
Volatility = 20%; Interest rate = 6%; Dividend = 0
Option Option Option Option
Position Price Th. Val. Delta Imp. Vol.
long 10 June 95 calls 6.25 5.82 76 23.7
short 30 June 105 calls 1.63 1.08 26 24.5
The position is a typical ratio vertical call spread which we might take if we feel that
implied volatility is too high, as it appears to be here. The total theoretical edge is:
-10 x (6.25-5.82) + 30 x (1.63-1.08) = +12.20
1. The analyses in this chapter were done using elther the Black-Scholes mode! for stock options or the
Black model for futures options.
353


354 Chapter [7
While the position is currently delta neutral, we know that a ratio vertical spread has a
negative gamma, positive theta, and negative vega. The gamma, theta, and vega
sensitivities of the spread confirm this:

Option Gamma Theta Vega

June 95 call . 4,3 —.0344 113

June 105 call 4.4 -.0278 117

position totals -89.0 +.4900 ~2.380

The negative gamma is an indication that any large move in the underlying stock
will hurt the position. This is shown in Figure 17-la. Under current conditions, if the
stock price begins to fall and we want to remain delta neutral, for each point decline in
the stock price we will need to sell approximately 89 shares of stock (or take some
similar negative delta action). If the stock begins to rise, for each point rise in the stock
price, we will need to buy approximately 89 shares of stock.

A ratio vertical spread also has a positive theta, so the passage of time will help the
position. This is confirmed in Figure 17-1b where the value of the position is shown as
the time remaining to expiration grows shorter. Note that not only does the position’s
potential profit change as time passes, the risks associated with the position also change.
AS time passes the deltas of options tend to move away from 50, with the delta of
in-the-money options moving towards 100 and the delta of out-of-the-money options
Figure 17-1a: Long 10 June 95 Calls @ 6.25
Short 30 June 105 Calls @ 1.63

20
10 —
0
ea
-10
E
= -20
°
2
8 30
= -40
-50
-60
-70

90 92 94 96 98 100 102 104 106 108 110

stock price


Position Analysis 355
Figure 17-1b: Long 10 June 95 Calis @ 6.25
Short 30 June 105 Calls @ 1.63
400
at expiration
80 | NA a “ \ 1 week to expiration
= -20 ee 4 weeks to expiration \ .
A \
\.
-40 7 weeks to expiration
-60
-80
90 92 94 96 98 100 102 104 106 108 110
stock price
moving towards zero. The net effect is that with the stock price anywhere below 105
our delta position will be getting longer as time passes. If, however, the stock price rises
above 105, the 95 call and the 105 call will be in-the-money, and the deltas of both
options will move towards 100. This will cause our delta position to become shorter
with the passage of time. This is shown in Figure 17-1b where the downward slope of
the graph above 105 becomes more pronounced as time passes.

Gamma can also change as time passes. At-the-money options always have the
highest gamma, and the gamma of an at-the-money option can increase rapidly as
expiration approaches. As time passes note how the curvature of the position becomes
more severe around the stock price of 105. If the stock should rise to 105 and remain
there as expiration approaches, the position will take on increasingly greater gamma
risk.

Since a ratio vertical spread has a negative vega, any rise in volatility will hurt the
position, and any decline will help. The theoretical value of the position at various
volatilities is shown in Figure 17-1c. Under current conditions the position has an
implied volatility of approximately 25%, the volatility at which the position approxi-
mately breaks even, showing neither profit nor loss. (We can also approximate the
implied volatility of the position by dividing the total theoretical edge of 12.20 by the
vega of 2.38, and adding the result to the 20% volatility we are currently using.) If the
stock price should change, the implied volatility of the position will also change. At a


356 Chapter 17
Figure 17-1c: Long 10 June 95 Calls @ 6.25
Short 30 June 105 Calls @ 1.63
40
volatility = 15%
20 -
a PA
0 —. aa cect ooo~ NN
&  -20 oo ~e. > x \
3 volatility = 20% ma / Sy ‘
-60 vs S,
volatility = 25% ON
-B0 A ‘ %, ‘
volatility = 30% ‘
-100 :
90 92 94 96 98 100 102 104 106 108 110
stock price
stock price of 104, the position has an implied volatility of approximately 20%. At a
stock price of 106, the position has an implied volatility of approximately 15%. As the
stock price rises, we hope for a lower and lower volatility.
The delta risk will also change as volatility changes since deltas move away from
50 as volatility falls and towards 50 as volatility rises. If volatility falls, the position will
become delta positive; if volatility rises, the position will become delta negative. We can
see this by looking at the slope of the graph at the current stock price of 99. With a
volatility below 20%, the graph has a positive slope; with a volatility above 20%, the
graph has a negative slope.
Let’s look at another position:
Stock price = 100.00
Time to expiration: June = 7 weeks, September = 20 weeks
Volatility = 20%; Interest rate = 6%; Dividend = 0
Option Option Option Option
Position Price Th. Val. Delta Imp. Vol.
long 20 June 105 calls 1.88 1.35 30 24.0
short 20 September 110 calls 3.13 2.22 30 24.1


Position Analysis 357
This position is a diagonal spread, but with both options having equal deltas the position
will tend to act like a short time spread. The total theoretical edge is:
—20 x (1.88—1.35} + 20 x (3.13-2.22) = +7.60
We know that a short time spread has a positive gamma, negative theta, and negative
vega. The gamma, theta, and vega sensitivities of the spread are:
Option Gamma Theta Vega
June 105 call 4.3 -.0308 128
September 110 call 2.8 -.0200 216
position totals +30.0 -.2160 -.760
The positive gamma means that movement in the underlying stock price is working in
our favor, as shown in Figure 17-2a. As the stock price rises, our delta position is
becoming longer, and as the stock price falls, it is becoming shorter. If we want to stay
delta neutral we will need to sell stock as the price rises, and buy stock as the price falls.
Since a positive gamma is always accompanied by a negative theta, the passage of
time will work against us, as shown in Figure 17-2b. Under current conditions, for each
day that passes with no movement in the underlying stock price, our position will
deteriorate by approximately .216. We can also see that with the stock below 105 the
slope of the graph becomes negative as time passes, reflecting the fact that our delta
Figure 17-2a: Long 20 June 105 Calls @ 1.88
Short 20 September 110 Calls @ 3.13
90
B |
8 |
z= 50
g ,
3 |
= 40
= 30
20
10 |
°B0 85 90 95 100 105 110 415 120 125 130
stock price


358 Chapter 17
Figure 17-2b: Long 20 June 105 Calls @ 1.88
Short 20 September 110 Calis @ 3.13
100 |
60 | EL
8 7 weeks to June expiration | US
& 40 | vy,
8 4 weeks to June expiration Z
E oy a | Y / .
of}
-20 \ bo 1 week to June expiration
v wn at June expiration
-40 |
80 85 90 95 100 105 110 115 120 125 130
stock price
position is becoming shorter with the passage of time. If the stock price should rise above
105, our delta position becomes longer with the passage of time. At June expiration we
want the stock to be as far away from 105 as possible.

As the stock price moves toward 105, the curvature of the position also becomes
more severe, reflecting the fact that the gamma of an at-the-money option increases with
the passage of time.

In Figure 17-2c we can see how the position’s value declines (rises) with rising
(falling) volatility. The implied volatility of the position is just under 25%.

While changing volatility can affect the delta and gamma of a position, we can see
in Figure 17-2c that in this spread the delta and gamma are generally unaffected by
changes in volatility. Regardless of volatility, the delta position remains neutral at the
current stock price of 100, becomes shorter anywhere below 100, and becomes longer
anywhere above 100. Moreover, the graphs all have the same general shape, reflecting
the fact that the position’s gamma is not particularly sensitive to changes in volatility.

GRAPHING A POSITION
Every trader should know what a graph of his position looks like, if not in minute detail
at least the approximate characteristics of the position. Sometimes, if a computer is
unavailable to do the graphing for us, we might have to mentally visualize such a graph.


Position Analysis 359
Figure 17-2c: Long 20 June 105 Calls @ 1.88
Short 20 September 110 Calls @ 3.13
100
80 | a ~
| Oo |
/ volatility = 15 / a
{ oa a
. , ~ o .
3 | volatility = 20% = ao —
§ | y “ : “ “
$ Se | “ “ hae volatility = 25%
OS a oo . a : ua ° ho volatility = 30%
-20 |
80 85 90 95 100 105 110 115 120 125 130
stock price
From the foregoing examples, perhaps we can formulate some rules which will enable
us to do this.

Using, as before, a grid where the horizontal! axis (x-axis) represents movement in
the underlying contract and the vertical axis (y-axis) represents profit or loss, we can
interpret the theoretical edge, delta, and gamma as follows:

1. Theoretical Edge—The graph of a position with a positive theoretical edge will

cross the current underlying price at a point above the zero profit & loss line. This

is the first thing a trader should look for. When a trader is right about market
conditions, he wants to know that his position will be profitable.

2. Delta (Figure 17-3a)—A positive delta is theoretically equivalent to a long

position in the underlying contract. The graph of such a position will cross the

current underlying price at an angle extending from the lower left to the upper
right. A negative delta is theoretically equivalent to a short position in the underly-
ing contract. The graph of this position will cross the current underlying price at an
angle extending from the upper left to the lower right. The exact slope of the graph
as it crosses the current underlying price is determined by the magnitude of the
delta. As the delta position becomes larger, the slope becomes more severe; as the
delta position becomes smaller, the slope becomes less severe. The graph of a


360 Chapter 17
Figure 17-3a: Positive and Negative Delta (Slope)
positive delta / <=
(graph extends from lower (graph extends from upper
left to upper right) left to lower right)

position which is delta neutral will be exactly horizontal as it crosses the current

price of the underlying contract.

3. Gamma (Figure 17-3b)—A positive gamma position will begin to bend upward

as the underlying price moves away from the current price in either direction. This

reflects the fact that a positive gamma position likes movement. The graph of such

a position will take on a generally convex shape (a smile). A negative gamma

position will begin to bend downward as the underlying price moves away from

the current price in either direction. This reflects the fact that a negative gamma
position prefers for the market to sit still. The graph of such a position will take on

a generally concave shape (a frown).

In order to complete a graph there is one other piece of information we need.
Suppose the underlying contract makes such a large upward move that all calls go
into-the-money and all puts go out-of-the-money, or such a large downward move that
all puts go into-the-money and all calls go out-ofthe-money. In other words, what will
the graph of a position look like at the extreme right or left tail? We can determine this
by adding up our contract or lot position. This is a measure of how many contracts a
position will be naked long or short if the underlying market makes such a large move
that either all calls or all puts act like underlying contracts.

On the upside (extreme right tail) all puts will collapse to zero while all calls will
eventually act like long underlying contracts. The graph of a position which is long more


Position Analysis 361
Figure 17-3b: Positive and Negative Gamma (Curvature)
) positive gamma
(a smile)
\ / negative gamma
(a frown)

calls than short will angle up and to the right infinitely far (unlimited upside profit). The
graph of a position which is short more calls than long will angle down and to the right
infinitely far (unlimited upside risk). If the number of long and short calls are equal, or
if the position consists only of puts, the position will eventually flatten out (limited
upside risk/reward).

On the downside (extreme left tail) all calls will collapse to zero while all puts will
eventually act like short underlying contracts. The graph of a position which is long
more puts than short will angle up and to the left infinitely far (unlimited downside
profit). The graph of a position which is short more puts than long will angle down and
to the left infinitely far (unlimited downside risk). If the number of long and short puts
are equal, or if the position consists only of calls, the position will eventually flatten out
(limited downside risk/reward).

The value of a position may also change over time or as volatility conditions change.
The changes will be determined by the theta and vega associated with the position:

4, Theta (Figure 17-3c)—As time passes a positive theta position wil! become

more valuable, and the graph of such a position will shift upward. As time passes

a negative theta position will become less valuable, and the graph will shift

downward.

5. Vega (Figure 17-3d)—A positive vega position will be helped by increasing

volatility and hurt by declining volatility. The graph of such a position will shift


362 Chapter 17
Figure 17-3c: Positive and Negative Theta (Time Decay)
positive theta - ,
\,__ the graph shifts upward over time /
a A/a
\
\
\
/ \
negative theta - \
the graph shifts downward over time *
Figure 17-3d: Positive and Negative Vega (Volatility)
positive (negative) vega - the graph shifts upward with higher (lower) volatility
/ —~
\ / ON |
/ / \
/ .
\
\ / / /
\\\
\ J ffi \\s
\ / / / \ \
\ \
er \
~ A / \
\
negative (positive) vega - the graph shifts downward with higher (lower) voiatility


Position Analysis 363
upward when volatility increases and downward when volatility decreases. A
negative vega position will be hurt by increasing volatility and helped by declining
volatility. The graph of this position wil! shift downward when volatility increases
and upward when volatility decreases.

Note that time and volatility have similar effects on an option position. But unlike
time, which can only move in one direction, volatility can either rise or fall. If a trader
has a positive (negative) gamma position, he will necessarily have a negative (positive)
theta position. He need only worry about one or the other, either gamma or theta. But
a trader can have a positive or negative gamma position and still be concerned with
volatility. A positive gamma position can still be hurt by a rise in volatility (e.g., a short
time spread), while a negative gamma position can still be hurt by a decline in volatility
(e.g., a long time spread).

Let’s try to put these graphing principles together to analyze a position.

Stock price = 98.75; Time to June expiration = 7 weeks

Volatility = 20%;  Interestrate=6%; Dividend = 0

Option Option Option Option
Position Price Th. Val. Delta Imp. Vol.
long 20 June 105 calls 75 1.02 25 17.6
short 20 June 95 puts 1.38 112 = -2a 22.1
short 10 stock contracts?

Even though the position is delta neutral, it does not appear to fall into any easily

recognized category. The calls appear to be underpriced and the puts appear to be

overpriced, and the position combines trades in both these options. The total theoretical
edge is:
20 x (1.02-.75) + 20 x (1.38-1.12) = +10.60

The sensitivities of the position are:

Option Gamma Theta ~ Vega
June 105 call 4.3 ~.0270 114

June 95 puts 4.4 —.0192 115 .
position totals -2.0 -.1560 ~—.020

First we ought to try to visualize what the graph of this position looks like. Since
the position has a positive theoretical edge of 10.60, it will cross the current stock price
of 98.75 at a point 10.60 above the zero P&L line. The position is delta neutral, so the
graph will be exactly horizontal at this point. The position is also very close to gamma
neutral at this point, so the graph will have no curvature. This means that it is bending
neither upward (concave) nor downward (convex).

2. Since the number of shares in an underlying stock contract varies from market to market, we simply

express the underlying in terms of contracts. In U.S. markets where one option contract typically
controls 100 shares of stock, this position would be short 1,000 shares.


364 Chapter 17

To complete the graph we need the upside and downside contract position. If the
market makes a large upward move, all the puts will eventually collapse to zero while
the calls will act like long underlying contracts. In our example the 20 long calls will
act like 20 long stock contracts. These will be partially offset by the actual 10 short
underlying contracts, but the total will still be an upside contract position which is long
10. If the market moves up far enough the position will take on a slope of +10. For each
point the stock price rises, the position will gain ten points in value.

If the market makes a large downward move, all the calls will eventually collapse
to zero while the puts will act like short underlying contracts. Since a short put is a long
market position, our short 20 puts will act like 20 long stock contracts. These will be
partially offset by the actual 10 short underlying contracts, but the total will still be a
downside contract position which is long 10 contracts. If the market moves down far
enough the position will take on a slope of +10. For each point the stock price falls, the
position will lose ten points in value.

The initia! characteristics of our spread are shown in Figure 17-4a.

We know that the characteristics of a position are likely to change as market
conditions change. How might our position change as time passes? Since deltas move
away from 50 with the passage of time, if no movement takes place in the underlying
stock, the deltas of both the 95 put and 105 call (currently at -25 and +25) will move
Figure 17-4a: Long 20 June 105 Calls @ .75
Short 20 June 95 Puts @1.38
Short 10 Stock Contracts @98.75

40
35 | yy
30 | upside contract position of +10
o position is gamma neutral
2 (graph is bending neither upward nor |
3 20 downward at current underlying price),
= |
a 45 oN |
« | pes
8 10 current underlying price)
/ 5 | } +10.60 (theoretical edge)
|
° /. downside contract position of +10
5 y
. °30 92 94 96 98 100 102 104 106 108 110
stock price


Position Analysis 365
towards zero. This means our position will act more and more like a position which is
naked short 10 stock contracts. Therefore, as time passes the slope of the graph is
becoming more and more negative between the exercise prices of 95 and 105 (Figure
17-4b).

What about changes in the gamma with respect to stock price movement? If the
stock price remains near the current price of 98.75, the gamma (curvature) of the
position remains near zero. As the price moves toward either the 95 or 105 exercise
price, the position takes on greater gamma characteristics as time passes. As the stock
approaches 95 the position begins to act like a short straddle (negative gamma), and as
it approaches 105 the position begins to act like a long straddle (positive gamma).

Since the gamma of our position at the current price of 98.75 is very close to zero,
we might expect the theta to also be close to zero. In this case the theta is actually
—.1560. This means the position is becoming less valuable each day. The reason is that
the sale of stock has resulted in a cash credit, a credit on which we can earn interest.
As time passes the amount of interest which we expect to earn declines, so the expected
profit also declines. This would not be the case if the underlying instrument were a
futures contract, since the sale of a futures contract does not result in a cash inflow, and
consequently no interest can be earned. The theta of such a position would therefore
be close to zero.

Figure 17-4b: Long 20 June 105 Calls @ .75
Short 20 June 95 Puts @1.38
Short 10 Stock Contracts @98.75
50 ~ |
f * ‘ 7 weeks to expiration
20 a mS,
8 10 va
€ ; “ . 2 weeks to expiration /
5 “10 a ae 4 .
-40 at expiration \ . / é
-50 NA

90 92 94 96 98 100 102 104 106 108 110

stock price


366 Chapter 17

Changes in volatility will also affect the characteristics of the position. Falling
volatility is similar to the passage of time. All deltas will move away from 50, and the
total delta position will become shorter around the current price of 98.75. If volatility
rises all deltas will move towards 50, and the total delta position will become longer.
As volatility rises (falls), the position looks more and more like a position which is naked
long (short) 10 stock contracts (Figure 17-4c).

Regardless of changes in volatility, the gamma will stay close to zero near the
midpoint price of 100. But as we move towards 95 or 105 the gamma begins to increase
as either the 95 put or 105 call becomes more and more at-the-money. At the same time
the gamma of an at-the-money option falls as volatility rises and rises as volatility falls.
The result is that in a low-volatility market any move away from 100 can cause the
gamma risk to increase very quickly, becoming negative as the stock price moves toward
95 and positive as the stock price moves toward 105.

Finally, the contract position remains the same, regardless of the passage of time or
changes in volatility. If the market makes a big move, rising far above 10S or falling far
below 95, we still have the same contract position of +10 (long 10 underlying
contracts).

This last example illustrates an important aspect of spreading. Many traders, in
addition to focusing on delta neutral strategies, will try to construct positions which are
Figure 17-4c: Long 20 June 105 Calls @ .75
Short 20 June 95 Puts @1.38
Short 10 Stock Contracts @98.75

50
volatility = 25% a
volatility = 20% oo
30 a
&s 20 _e™ /
@ 10 en 4
) 7 i
404 a volatility = 15%
200 92 94 96 98 100 102 104 106 108 110
stock price


Position Analysis 367
also gamma neutral or vega neutral. Such strategies may be sensible if a trader is
concerned with a move in the underlying contract, or with a change in volatility. Buta
trader should not make the assumption that if he is delta neutral, gamma neutral, and
vega neutral, there is nothing that can go wrong. Even if a position has a positive
theoretical edge and all the risk sensitivities are small, a profit is not necessarily certain.
A position is only delta neutral, or gamma neutral, or vega neutral if the theoretical
pricing model is itself correct, and if all the information which the trader has fed into
the model is also correct. If any of these assumptions are wrong, the values generated
by the theoretical pricing model are also likely to be wrong. As a result, the trader might
find that a position which initially appears to be neutral in terms of a risk sensitivity is
in fact not neutral at all.
A COMPLEX POSITION

Each of our previous examples consisted of only two different options. A more complex
position may consist of options at several different exercise prices. Consider the position
shown in Figure 17-5.

We can determine many of the characteristics of this position simply by looking at
the total sensitivities. Since the position has a positive gamma, negative theta, and
positive vega, it will initially act like a backspread. In addition, we can see that the
Figure 17-5
Stock price = 202.50; Time to June expiration = 6 weeks; Volatility = 24.0%

Interest rate = 6.00%; Dividend = 0
June Th. Imp.
Contract Position Price Value Delta Gamma _ Theta Vega Vol.
190 call 15.50 15.50 82 1.6 —,077 18 24.0
195 call -23 11.63 11.80 72 2.0 —,088 23 23.3
200 call +55 8.25 8.63 61 2.3 ~.094 26 22.6
205 call -35 5.75 6.06 49 2.4 -.094 27 22.9
210call  -20 4,00 4.08 37 2.3 -.086 26 23,7
215call +41 2.63 2.63 27 2.0 ~.074 23 24.0
190 put —-42 1.63 1.70 -18 1.6 ~.046 18 23.6
195 put +85 2.75 2.95 -28 2.0 —.056 23 23.1
200 put +8 4.5 4.76 -39 2.3 -,062 26 23.0
205put —-18 6.88 7.15 —51 2.4 ~.060 27 23.0
210 put 10.00 10.13 ~63 2.3 -.052 .26 23.5
215put —30 13.75 13.65 ~73 2.0 -.039 23 24.5
stock —18 100
Stock Calls Puts Delta Gamma _ Theta Vega P&L
totals: -18 +18 +3 —277 +50.5 ~2.244 +6.10 +18.82


368 Chapter 17
downside contract position is net short 21 (short 18 stock contracts, long 3 puts) while
the upside contract position is flat (short 18 stock contracts, long 18 calls). The position
has unlimited downside reward and limited upside risk/reward. Based on these
characteristics, the position can essentially be described as a put backspread. The
theoretical graph of the position under current conditions is shown by the solid line in
Figure 17-5Sa.

In Figure 17-5a we also see how the position will change as time passes. Because
the trader is long a large number of June 195 puts and June 200 calls, as expiration
approaches the position will act more and more like a long June 195/200 strangle.
Although the position is now slightly delta short, with the stock at its current price of
202.50, the June 200 calls will tend to dominate, causing the delta position to become
increasingly long as time passes. Should the stock drop below 195, the June 195 puts
will tend to dominate, and the delta will become increasingly short with the passage of
time. Consequently, as time passes the gamma of the position will become very large
with the stock price between 195 and 200. The total delta and gamma of the position
as time passes is shown in Figures 17-5b and 17-5c.

Figure 17-5d shows the sensitivity of the position to a change in volatility. As we
would expect, any increase in volatility will help the position and any decline in
volatility will hurt. Even if we increase or decrease volatility by 20%, to 30% or 18%,
the shape of the position remains essentially the same. While the delta and gamma will
change with changes in volatility, these numbers are not as sensitive to a change in
Figure 17-5a

300
6 weeks to expiration (current) \
200 \h |
SA 3 weeks to expiration |
100 NN :
2 NOS oe
re.) SOS i a ms
5 ‘ a te = arenas eee
1 week to explain /
at expiaion-— ‘ |
0 80 185 190 195 200 205 210 215 220 225 230
stock price


Position Analysis 369
Figure 17-5b
8000
|
|
6000 ar
4000 i | 4
poy \ 3 weeks to expiration
6 weeks to expiration (current) : | ‘
2000 i i \
3 9) —— t= = a a a
8 << —— _ | segeteme™
-4000 f \ i
t week to expiration), j |
-6000 SU at “_
if
|
-8000
180 185 190 195 200 205 210 215 220 225 230
stock price
Figure 17-5c
400
1 week to expiration f . |
300 f ae a
: 5 | 3 weeks to expiration
! $ |
200 ! |
) ~s, [
a “7; ss,
« 100 aan mS \
0 _ —_ ™., a ee
-100 4 _
6 weeks to expiration (current) MS a
-200
180 185 190 195 200 205 210 215 220 225 230
stock price


370 Chapter 17
Figure 17-5d

300 |

250-\ \ |

NS \
2004 * . \
iN \ volatility = 24%
g 150 ‘ NX
= ‘, NS volatility = 30%
Es 100 ‘ \ > /
2 50 ‘ ‘, ae
volatility =18% |

“100 80 185 190 195 200 205 210 215 220 225 230
volatility as they are to the passage of time. The total delta and gamma of the position
as volatility changes is shown in Figures 17-Se and 17-5Sf.

A trader with this position must be concerned with a significant decline in volatility.
He will be especially worried about a slow decline in the market over time. Each day
that passes is costing him 2.244 (the theta) in potential profit, and this number will
accelerate as time passes. If several weeks should pass with little movement in the stock
price, he will come under increasing pressure to reduce his theta risk. If he decides to
take some protective action, he will have to sell some options, either calls or puts. If he
considers a large move in the underlying stock a possibility, he may not want to sell calls
since this will leave him net short contracts on the upside. This will probably lead him
to sell off some of the puts which he is long, either the 195 or 200 puts.

Up to now we have not considered the risk associated with a change in interest
rates or, in the case of stock options, dividends. While these risks are usually small with
respect to the other risks, if the position is large enough we might want to consider how
a change in interest rates or dividends will impact the position.

The sale of 18 stock contracts has created a cash credit for this trader, and the
interest earned on this credit will be a part of his profit. Assuming that he is subject to
a floating interest rate, any increase in rates will help, since he will earn more on his
cash credit, and any decline in interest rates will hurt, since he will earn less on his cash
credit. We can estimate the impact on the position of a 1% change in interest rates by
calculating the interest earned to expiration at the current stock price:


Position Analysis 371
Figure 17-5e
500
|
volatility = 18% bo ee
; Zc ! _ a
-500 . : OO
< KO volatility = 24% Volatility = 30%
Q -
o GP «
8 -1000 q,
2 ea ,
oD oa a
a f
-1500 7 a ;
20004 .
-2500
180 185 190 195 200 205 210 215 220 225 230
: stock price
Figure 17-5f
140
volatility =18%
120 ef ;
A ‘ volatility = 24%
100 if \
80 f io
&£ y :
= 60 , \
s a oo \
= f
E 40 !
o>]
CN .
20 —
volatility = 30% — ee
0 i TT
“ Pf
-40
180 185 7190 195 200 205 210 215 220 225 230
stock price


372 Chapter 17
1% x 42/365 x 202.50 = .233
Since the trader is short 18 stock contracts, the total impact of a 1% change in interest
Tates is:
233 x 18 = 4.19

For each percentage point increase in interest rates, his position will increase in value
by approximately 4.19; for each percentage point decline in interest rates, his position
will decline in value by approximately 4.19. If interest rates were to immediately drop
from 6% to 4%, the position’s potential profit would drop by approximately 8.38.

The underlying stock for this position currently pays no dividend, but the trader
may want to consider the possibility that the company will decide to start paying a
dividend. If the company decides to pay a dividend prior to June expiration, the trader,
as a borrower of stock, will be required to pay this dividend amount to the stock lender.
Since he is short 18 stock contracts, for each point increase in the dividend, the trader
will lose 18 times the dividend in potential profit. If the company decides to pay a
dividend of 2.00, the trader’s position will be reduced in value by approximately 36.00.

If the trader believes that the company might in fact decide to pay a dividend prior
to June expiration, or if he feels that interest rates could fall significantly, he will want
to take some action to reduce his risk. Since the risk results from the short stock position,
he can eliminate most of his risk by eliminating the 18 short stock contracts. Assuming
that the trader wants to maintain the same delta position, he can accomplish this by
buying back the short stock and replacing it with either deeply in-the-money options
(buy deeply in-the-money puts or sell deeply in-the-money calls), or by selling synthetic
stock contracts (sell calls and buy puts at the same exercise price). The former strategy
would be the same as executing a three-way; the latter strategy would be the same as
executing a conversion.

The sensitivity of the position to a change in interest rates and dividends is shown
in Figures 17-5g and 17-5h.

FUTURES OPTION POSITIONS
The foregoing positions have all consisted of stock options, but delta, gamma, and vega
characteristics are similar whether a trader is dealing with stock or futures options.
Except for the effect of interest rates and dividends, the analyses of the positions would
be essentially the same for futures options. While futures options are not subject to
dividend considerations, nor are they as sensitive to changes in interest rates as stock
options, there is an additional dimension to the analysis of a futures option position
because the relationship between futures months is often less well defined than with
stock options. For example, consider the position in Figure 17-6.

This is typical of the type of position an active trader often ends up with: a seemingly
disjointed collection of options and underlying contracts which cannot be easily
categorized. Nonetheless, it is important that the trader recognize the risks which the
position currently presents, as well as those risks which might arise if conditions change.


Position Analysis 373
Figure 17-5g :
350
300
|
g 2007 \
a 150 Ie | interest rate = 12%
8 Xo.
5 i interest rate = 9%
5 oe |
£ 100 Noe | interest rate = 6% (current)
50 Ne . Cs Snes
interest rate = 3%
-50
180 185 190 195 200 205 210 215 220 225 230
stock price
Figure 17-5h
300 i
|
250 |
200 \
\
77) -
g 150 N
83 *y
z \ dividend = 0 (current)
3 »
a 100 IN
RB ~\
s a dividend = 2.00
2 50 SON,
P—] ws NN
me . ee a ne
-50 / Tc ane ener sme mm ee eT
dividend = 4.00
-100
180 185 190 195 200 205 210 215 220 225 230
stock price


374 Chapter 17

Za

BEOMOHN KM OtTom NSERVRBOEXS
ma OoN LO + aed : ~ Otro nd w
PASSE SAS NO TIS PPT Pee
ze

EyOn rane NW © Wott NOnR AD
SBrPEonmonwnonrrnret QAQaNwMTOoTN DH OM
28 o0omno tert ww ourrtt te tet et WO WW
EOorrrrrrrerere r- Tre PTeP TP Tr SP TST eT
->

xo HORM MAMMA YtOO OMMAAMAMxtOO

5 ~orwounytode —~-MrNHnNoTOAST

S seee2enoeaoegoe qgeaenaoaeeaed

(co)

i"

-

“0

o

2 cMn~ MoU tnan RMrwvotrOne

c SH OONNOR TA ONONNCeEH =
£oo0oeoeoooo ee eeoVeeoenee
PFeprr yr pyre r pe or vy ry vy pov ry fy

.. ©

Ps E-H reek on® -u ™ SVR OR ©

" Evo Te la w Qj wa STROMA wA

=
Le)

li

& ,

Ss

&

s FEMeMnt~tNRywm B2EZ2ooene & ;
BUW ON OM OY GS Qi Ww TAF OR QD ® s)
ara nK oy Ne rT PPT TPS SF -

eo @

2 24

® = MW On ro trun oO

® ost Lo ono Conn

S$ E£ESteONRHKSFLES SLEEK AGN GOS

io S>O Nm TF = «©  * - ~ NO +
=

Tl ;

c ld

2

ZS

w

=

‘2. 200 00 e-rvtionr

Nw no on oo

Es ZTONRHKSEHSLSS SrTSRANFNCO

° ec ee Pm MN L baa <

—_

@

=

i
6

outa) x
= 2 2 © lo 2 - 9 © +t ee)
ay 795379 7IPR 4 y

oO Pe) + | l |

+ a

fe))

o +

c i

No “

- 2g CHEPBBPTDBTEE BSBBBBBIBZBIS 8B
@ r=) 6Oo6 06 6 O60 OG oaqaqgdcancaanaaan 5
- 3s FCOnNnDMROrNDWY OnNWDOMOrnAOS =
> — Str rTT Hw www tT+xrt+ 7TH wo wH Hw =]
=

LL =


Position Analysis 375
BEONMANHAMMOEH HOEONAOTE QAM Bath?
SSERSSSSRNS TERBSSSRS Bessey
fo rye rye Ps Eq y". Y
B
0s So tt om
= ono 7 0 w tT MRDARMHYADKRO — |
SSESSRASSSLH FHAUGSSSA Pye 22
aSinnnnnNwW TW Ww nwwww www Ww Ww erg
EOrrrrrrrret rT Tr Kr Kr Kr TK ee 8 a. + +
-> =
-
© b S &
KENOWODONMNR HOW RAOHWNDoOHRWMA
PORDDAAROHDKRO HDR DRBARRAH OD Hm % &
e900 OOCoOaAoOoO CSCKOoOoOGa6SG ®9in ot
+ +
° OMrKOotrnnunrtr OOF OONONR gw
3s ZT OVER LHE OH SORRRBESE Ss 3
2 ® escseooeogcgo SGCOSGO s) aVPY 8
So £269060660086 FGEGGCSEEESS Ent?
S eerrrrrrr py rrr rp yy vs T7!
"
7)
2
2
= p cum
ENON ONRLMON RAN ORLHOND Eggs
WON DRADAANO BNADAHAAAOWN SO i Oo 0
© SHAW +
a S oO} +
3s
°
©
"
> BSPSESONMNR DDH ONAMNDHRNHHR O gene
2 gSSRBSISSRE FERSSRSEKS S BFR
> _ _
ic a rePP TP PSP S a2 94
fa) 1
>
i -
e so ©
x 9 ONN = eo © w+ rr On tr ON OC @ytst oo
@ €S2SHSSlSRRH SHURE GAGSL S2OF
g SST IUNNK eK | . rr NNO adr:
i} D
£
& Zo
& SBomononnw rr OtTDMNONDA WY 20 oO —-
BE B2FABRLHRSLR HEN SHER GS ap O0 8
@ ~
° o
neal P|
o 3
>
ro § g 8
2 lo nonwor otrtroor Oo - © O A
= @ ws tN N - o x
@ + POPS et eV PE F zy +H o
.- ° + + 3 E
i a. re
a) a
feo?) _—
+ fa)
it &
-~ « >
5 eS8S8SSSSESS a6aagngGBaoaaA F£ a & &
= om oOnR Oo Not ONDMOrNNYt FB x) 56 2
2 etrT TT HHOHOHOH ¥¥TTTHHH HOH 3B = 3 3
> oO o82F= 0
3 rFSssager


376 Chapter 17

Since we are analyzing a position which includes two different futures months, we
will have to make some assumptions about the relationship between the two futures
contracts. The simplest relationship is based on a constant cost of carry. The current
spread of .45 (49.85 - 49.40) between the May and July futures months is based on
this relationship, since:

56/365 x 6% x 49.40 = .45

If the spread were based only on cost of carry, and interest rates remained constant at
6%, July futures would always be .92% (56/365 x 6%) greater than May futures.
Unfortunately, many markets, particularly in energy and agricultural products, are
subject to supply and demand forces which often distort the cost of carry relationship
between futures months. For this reason, traders often choose to assume a fixed spread
relationship when analyzing option positions in several different futures months. In our
example, we will make the assumption that the spread between May and July futures
is always .45.

We have also added the assumption that July futures will be slightly more volatile
(16%) than May futures (15%). Even though these volatility assumptions seem to be
slightly higher than the implied volatilities in the marketplace, the trader’s volatility
relationship between May and July is consistent with the marketplace’s opinion where
the July implied volatility seems to be slightly higher than the May implied volatility.

Figures 17-6a through 1 7-6f show the current characteristics of the position, as well
as the characteristics under different time and volatility assumptions. At the current
underlying price (May futures = 49.40, July futures = 49.85), the passage of time or any
decline in volatility will hurt the position (negative theta, positive vega). But if the
underlying market should either decline or rise several points, the passage of time will
begin to help the position (Figure 17-6a). Even though the theta may become positive
with a move of several points, the vega of this position always remains positive (Figure
17-6b). Regardless of underlying price, any increase (decline) in volatility will help (hurt)
the position. The position acts like a long straddle with the underlying close to 50, but
it acts like a long time spread with the underlying close to 46 or 53. This is typical of
how difficult it can sometimes be to classify complex positions. If the position is large
enough, even small changes in market conditions can cause the position to change its
characteristics radically.

Note that if one were to look only at the delta and gamma, it might seem that the
best thing which could happen to this trader would be a swift decline in the underlying
market (negative delta, positive gamma). If, however, the decline is too violent, with
the market falling five or six points, the trader will have to consider his net contract
position. All calls will collapse to zero, but the net total of 46 puts which he is short will
begin to act like long futures. These will be partially offset by the 22 futures which he
is actually short. But the result will be a position which is net long 24 contracts, leaving
the trader with unlimited downside risk. Of course, a violent upside move will never
be a problem since the trader has an upside contract position which is net long 29
contracts (long 51 calls, short 22 futures).


Position Analysis 377
Figure 17-6a ;
200 t
|
150 |
at May expiration 5 weeks to May expiration (current)
7 \ ) \
Q ? A - oe
[e} QC . wes, Ae
5 Un we fz aaa
rs) y aN KO eee
2 fe] ff ———- ?
is) i ‘ ‘
o fp :
4 “ 2 weeks to May expiration
-100 WA
-150
40 42 44 46 48 50 52 54 56 58 60
May futures price
Figure 17-6b
200
150 an current volatility
volatility increases 25% (May= 15%, July=16%)
(May= 18.75%, July=20%)
400 ee —
a
7) a
= 50 a“ ao
eS 0 ‘ ~ ae
5 a S 7
é 4 . ”
-50 Va ~~" NN
a volatility declines 25%
-100 (May=11.25%, July=12%)
-150
40 42 44 46 48 50 $2 54 56 58 60
May futures price


378 Chapter 17
Figure 17-6c
150
| 1 at May expiration
5 weeks to May expiration (current)
g | :
§ 50 poi
Q ~ ¥ . 5
s oP iv vm a a
| 2 weeks to May expiration
-ta0
40 42 44 46 48 50 52 54 56 58 60
May futures price
Figure 17-6d
30
ue eee current volatility
a ao (May= 15%, July= 16%) a
= 10 4 : ‘ fa Ya
3 1 ‘ a
2 . ; x .
3 , :
Q Hi i
s 4 i
© -to : !
4 i volatility increases 25%
\ Fi (May=18,75%, July=20%)}
20-1 volatility declines 25% ss i
(May=1t.25%, July=12%) iN f
-30
40 42 44 46 48 50 52 54 56 58 60
May futures price


Position Analysis 379
Figure 17-6e
50
40 iL 3
30 ne:
5 weeks to May expiration (current) / j \ \
ge 20 I, | \i 2 weeks to May expiration
® if i ;
fa : ; :
— 10 i | \ oe
sO : | 1 week to May expiration
; |
-40
40 42 44 46 48 50 52 54 56 58 60
May futures price
Figure 17-6f
20
Ay current volatility
i \ (May= 15%, July= 16%)
0 :
' volatility increases 25% i ‘
(May= 8.75%, July=20%) ‘
e a a
uo] i : ea
c ae t . ‘
Ss == r — ‘
10 4
45 Vg volatility declines 25%
, (May= 11.25%, July= 12%)
-20
40 42 44 46 48 50 52 54 56 58 60
May futures price


380 Chapter 17

Figure 17-6 also gives the implied delta for the individual options as well as for the
total position. This can sometimes be a useful number because a trader may want to
take into consideration current market conditions when deciding how to hedge his
position. In this example there is little difference between the trader’s presumed delta
position (-253] and his implied delta position (-242). But this is not always the case. If
the trader’s volatility assumption is dramatically different than the implied volatility in
the marketplace, the presumed delta position might be significantly different than the
implied delta position. Since no one can be sure what the right volatility is, no trader
can be sure that his delta calculations are correct. Given this uncertainty, it is not
uncommon among traders to hedge a position somewhere between the trader’s own
delta and the implied delta. If, for example, a trader calculated his delta position as
+600, but found that the implied delta was +200, he might treat the position as if it had
a delta of +400. If he wanted to get delta neutral, the trader might sell four underlying
contracts.

We made the assumption that the spread between the July and May futures
contracts will remain constant at .45. What will happen if the spread begins to widen
or narrow? The total delta of -252 indicates that the trader would like a decline in the
market. With a July delta of -635 and a May delta of +382, the trader would prefer July
to go down faster than May. The ideal would be for July futures to decline and at the
same time for May futures to rise, but any narrowing of the July/May spread should
help the position. In futures equivalents, we might describe the position as being roughly
short three July/May futures spreads, and short an additional 2! July futures.

Finally, we might want to analyze a total position which consists of contracts which
are not directly related, but which have somewhat similar characteristics. For example,
suppose we have the ratio vertical call spread presented at the beginning of this chapter:
ABC stock price = 99.00; = Time to June expiration = 7 weeks
Volatility = 20%;  Interestrate=6%; Dividend = 0

Option Option Option Option
Position Price Th. Val. Delta Imp. Vol.
long 10 June 95 calls 6.25 5.82 76 23.7
short 30 June 105 calls 1.63 1.08 26 24.5
At the same time, suppose we also have a long strangle in a different stock:
XYZ stock price = 62.00; —_ Time to July expiration = 11 weeks
Volatility = 23%; Interest rate = 6%; Dividend = .50 in 8 weeks

Option Option Option Option
Position Price Th. Val. Delta Imp. Vol.
long 20 July 65 calls 1.38 1.52 36 21.6
long 20 July 60 puts 1.50 1.57 -34 22.3

If we combine these two positions, how might we analyze the overall risk? One
possible method might be to look at the change in value of the two positions per point
move in the underlying stocks. But because the two stocks are trading at different prices,


Position Analysis 381
and because they are expected to have different volatilities, a one-point move in ABC is
unlikely to be matched by a one-point move in XYZ. To equate movement in ABC with
movement in XYZ, it may be more useful to look at price changes in terms of standard
deviations. For example, we can approximate a weekly standard deviation for each
stock by dividing the annual volatility by V52 , and multiplying this by the stock price:

ABC: 20%/7.2 x 99 = 2.75

XYZ: 23%/7.2 x 62 = 1.98
From these numbers we can generate graphs showing the position value given various
standard deviation price changes in each underlying stock. This has been done in Figure
17-7a. Since we have a ratio vertical spread in ABC stock options and a long strangle in
XYZ stock options, it should come as no surprise that the position will show its
maximum theoretical profit when ABC sits still and XYZ makes a big move.

In order to complete our analysis we might want to look at the delta, gamma, theta,
and vega of the position. But, again, with the stocks at different prices it may be difficult
to equate the sensitivities of the ABC options with the sensitivities of the XYZ options.
Since our total position is an intermarket spread, rather than looking at the delta,
gamma, theta, and vega of the position, we might instead look at the $delta, $gamma,
$theta, and $vega sensitivities introduced in Chapter 16. These sensitivities are shown
in Figures 17-7b through 17-7e.°
Figure 17-7a

100 :
XYZ moves down : XYZ moves up
4 st. devs. 4st. devs.
80 eT
60 Ja devs |
® 40 Nw |
S oo = Se
& oe ae ~ SN.
8 oe ne \
© . S
= -20 SON
XYZ moves down an IN
2 st. devs. "OSS
~40 XYZ doesn’t move SM ~~

-60

|

-80

-4 -3 -2 “1 ) 1 2 3 4
ABC Price Movement (st. devs.)
3. In Figures 17-7b through 17-7e we make the assumption that each point is worth $100.


382 Chapter 17
Figure 17-7b
1500
XYZ moves up
4 st. devs.
1000 va
———— ee
ae _—
500 oN XYZ moves up
ce ceueee want oN 2 st. devs.
2 0) a
£ 500 a ON
a ~ — _
sg _ oN
Oo - s, me
2 -1000 — 7
XYZ moves down a ~ me
4 st. devs. _ i
-1500 XYZ moves down SN
2 st. devs. NN
XYZ doesn't move a
-2000 ; ~
-2500
-4 -3 -2 -1 0 1 2 3 4
ABC Price Movement (st. devs.)
Figure 17-7c
200
i
150 Be |
< 100 ON . a XYZ doesn’t move
fe) SO,
a ss .
€ So So,
e 50 XYZ moves nn a
& up or down . a
D> 2 st. devs. N. s ~ ce
\| ay Se _
ae a
XYZ moves
up or down
-50 4 st. devs.
-100
-4 3 -2 -1 Q 1 2 3 4
ABC Price Movement (st. devs.)


Position Analysis 383
A A A TT I TT OL OO
Figure 17-7d
400
XYZ moves down
4 st. devs.
80 \
60 |
XYZ moves down |
2 st. devs.
40 |
fe) an ee
20 wee
a -
$ “ a XYZ moves up
c ae 4, st. devs.
Ss XYZ doesn't move Pa wae
3 é Ae
-20 “2 ¥ a
-40 _ < - a XYZ moves up
X Pea 2. st. devs.
ee
-80 nae
-4 3 -2 4 0 1 2 3 4
ABC Price Movement (st. devs.)
Figure 17-7e
500
4004-0
mS, | XYZ moves up
300 SO, } 2. st. devs.
6 200 \ ~~ ma XYZ doesn't move
fe) SON
a / \ -
(3 XYZ moves down sf oR ON,
& 1007 2 st. devs. CONN a
S SS cae ne meee ee”
Bf} NO
ee ee
XYZ moves down |
-100 4st. devs. |
-200 |
XYZ moves up
4. st. devs.
-300
-4 -3 -2 -1 0 1 2 3 4
ABC Price Movement (st. devs.)


384 Chapter 17

It may initially be difficult to grasp why the $gamma, $vega, and $theta are
changing as they are. If one recalls that the gamma, theta, and vega are always greatest
for an at-the-money option, the position should show its greatest positive $gamma,
negative $theta, and positive $vega when ABC is close to 95 (the position is long ABC
95 calls) and when XYZ is close to either 60 or 65 (the position is long XYZ 60 puts and
XYZ 65 calls). The position should show its greatest negative $gamma, positive $theta,
and negative $vega when ABC is close to 105 (the position is short ABC 105 calls) and
the when XYZ is as far away from 60 and 65 as possible. Since price movement in
Figures 17-7a through 17-7e is expressed in standard deviations, in order to interpret
the graphs we need to know where the exercise prices are in terms of standard
deviations. With ABC at 99 and a one standard deviation price change of 2.75, the ABC
exercise prices in terms of standard deviations are:

95 call: (95-99) / 2.75 =-1.5 st. devs,
105 call: (105 — 99) 72.75 = +2.2 st. devs.
With XYZ at 62 and a one standard deviation price change of 1.98, the XYZ exercise
prices in terms of standard deviations are:
60 put: (60-62) / 1.98 =-1 st. dev.
65 call: (65 —62) / 1.98 = +1.5 st. devs.

With these values in mind, the reader should take some time to study the graphs and
confirm that the $delta, $gamma, $theta, and $vega of the position are in fact consistent
with the principles of option evaluation.

The foregoing example consisted of positions in only two different underlying
markets. If a trader had option positions in several different underlying markets, a
detailed analysis of the total position would require multidimensional graphs. Even if
they could be constructed, such graphs would be too complex for most traders to
interpret. Under such circumstances the only practical solution is to separate positions
by the underlying instrument and do an individual analysis of each market.


O O
“ 18 %

The accuracy of values generated by a theoretical pricing model rests on two points: the
accuracy of the assumptions upon which the model is based, and the accuracy of the
inputs into the model. Thus far, we have tended to focus on the second area, the
accuracy of the inputs. Through attention to the sensitivities of an option position (delta,
gamma, theta, vega, and rho], a trader can identify those inputs which represent the
greatest risk to his position, and thereby prepare to take protective action if things go
wrong. While all the inputs into the model representa risk to the trader, we have placed
special emphasis on volatility, since it is the one input which cannot be directly observed
in the marketplace.

However, the active option trader cannot afford to ignore the first area, the
possibility that the assumptions which form the foundation of the model are themselves
inaccurate or unrealistic. Some of these assumptions pertain to the way business is
transacted in the marketplace, while others pertain to the mathematics of option pricing.

To begin, we might list the most important assumptions built into a traditional
pricing model:!

1. Markets are frictionless

a. The underlying contract can be freely bought or sold, without restriction

b. There are no tax consequences associated with trading

c. Everyone can borrow and lend money freely, and one interest rate applies
to all transactions

d. There are no transaction costs

2. Interest rates are constant over the life of an option

3. Volatility is constant over the life of an option

4. Trading is continuous with no gaps in the price changes of an underlying

instrument

5. Volatility is independent of the price of the underlying contract

6. Over short periods of time the percent price changes in an underlying contract

are normally distributed, resulting in a lognormal distribution of underlying
prices at expiration
1. By “traditional pricing model” we mean those that are most commonly used: the Black-Scholes model
and its variations, the Cox-Ross-Rubenstein model, or the Whaley model.
385


386 Chapter 18
The reader may already have an opinion about the accuracy of these assumptions, but
let’s consider them one by one.
MARKETS ARE FRICTIONLESS

In Chapter 5 we came to the obvious conclusion that markets are not frictionless. The
underlying contract cannot always be freely bought or sold; there are sometimes tax
consequences; a trader cannot always borrow and lend money freely, nor at the same
rate; there are always transaction costs.

In the futures markets the underlying cannot always be freely bought or sold
because exchanges sometimes set daily price limits beyond which a futures contract
may not trade. When that limit is reached, trading is halted until the market comes off
its limit. If it doesn’t come off limit, trading does not resume until the next business day.

The consequences of a locked futures market are usually not severe, and there are
several ways for a trader to circumvent the problem. Instead of trading in the futures
market, a trader might be able to trade in the cash market. Or the trader might be able
to trade the underlying market by trading a futures spread where one side of the spread
is not locked. For example, suppose a trader wants to buy a June futures contract which
is up limit. If a March futures contract is still trading because it is not up its limit, the
trader can buy a June/March spread (buy June, sell March), and then go back into the
market and buy the March futures contract. This leaves him long a June futures
contract, which is what he wanted. Finally, if the underlying futures market is locked,
but the option market is not locked, a trader can trade synthetic long or short futures
contracts.

In the stock market, there may be prohibitions against the sale of stock not actually
owned. Or if short sales are allowed, there may be restrictions on when such sales can
be made. If a trader cannot freely sell stock, put prices become inflated compared to call
prices, and all the conversions and reversals appear to be mispriced with respect to their
theoretical values. If short sales are not freely permitted, many stock option traders try
to carry some long stock so they will always be in a position to sell stock if the need
arises. Also, we saw in Chapter 5 in the discussion of time spreads, and in Chapter 12
in the discussion of boxes, that tender offers for a stock can distort the value of these
positions. In the case of time spreads, traders may be forced to exercise call options with
some time value remaining because no stock can be borrowed to carry a short position.
A box may be trading at greater than its theoretical value if a partial tender offer is made
and early exercise is a possibility.

While there are occasionally tax considerations, for most market participants these
are usually minor. When considering a strategy, a trader is unlikely to ask himself, “If
this trade makes or loses money, what will be the tax consequences?” Nor should most
traders ask such a question. Differences in tax consequences, or changing tax conse-
quences, rarely make one strategy better than another.2
2.  Thisis not to say that tax consequences are always insignificant. Tax considerations can sometimes play

a role in portfolio management. They can also play a role in stock option strategies involving dividends,
when the dividends are subject to different tax rules than the gains or losses from stock or options.
