P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

C H A P T E R 1 3

Risk
Management

You can’t be perfect, but if you don’t try you won’t be
good enough.

—Paul Halmos, I Want to be a Mathematician
(New York: Springer Verlag, 1985)
In preparing for battle I have always found that
plans are useless, but planning is indispensable.

—General Dwight D. Eisenhower, quoted in
“Krushchev,” in Six Crises by Richard Nixon
(New York: Doubleday, 1962)

M any professional option traders ﬁnd that making money is rela-

tively easy, but keeping it is much harder (this is characteristic of
any trader who makes money principally as a liquidity provider).
As we state in Chapter 10, a “me, too” strategy in which we simply mimic
the quotes of another trader can be very successful. As anyone can do this,
there must be another aspect to option trading that has been overlooked so
far; otherwise, every trader would be successful. This aspect is risk man-
agement. Most of what professional option traders do is risk management;
playing defense and trying to keep money. If a market maker can manage
to keep a third of the bid-ask spread, he will be very successful in the long
run. The stress on risk containment is a key differentiator between ama-
teurs and professionals.

227

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

228

OPTION TRADING

There are two things to remember when putting risk management into

context.
(cid:1)

Sometimes it is good to “take a shot” when making a trade. This could
be for a number of reasons. You might want to start trading a new
strategy. You may have a hunch that you simply cannot get the hard ev-
idence to conﬁrm. Or you may need to do a trade to help out a broker.
No one trade should hurt you (with the caveats involving appropriate
sizing that we discuss in Chapter 9). However, it is never appropriate
to “take a shot” when managing risk. Risk management is far too im-
portant to take chances with. You really need to have no tolerance for
mistakes.
Professional option trading is not about making big, memorable trades.
It is about grinding out small, consistent proﬁts and keeping risks un-
der control.

(cid:1)

In a general sense, this entire book is about risk management. The dis-
cipline that is normally referred to as risk management is really the pro-
cess of risk measurement. Traders are the ones who actually manage risk.
They do this by making trades to mitigate and lower the risks that ear-
lier trades have led to. Many of the trades—both in the underlying and in
options—which an option trader makes are of this type: not designed to
make money, but designed to keep it.

What counts as “risk” is different for different types of traders. Gener-
ally speaking, risk is an unintended consequence of a trade. If a volatility
position trader sells a straddle, his vega position is not really a risk: It is in-
tended and he expects to make money from it. But by selling the straddle,
he will also have an exposure to interest rate changes. This would properly
be thought of as a risk. In contrast, an option market maker aims to make
money by collecting the bid/ask spread, so any inventory at all is a risk.
Consequently, most of the discussions in this chapter will be relevant to
market makers, but all option traders will incur at least some risks. Position
traders normally have an easier time than market makers with risk manage-
ment. Normally their positions are quite simple, so to manage risk they can
normally just trade out of the position or at least reduce its size. A slight
exception to this is when the market has not quite gone according to plan,
but neither is it a total disaster. In this case, we may just want to slightly
modify the position. This is sometimes referred to as “position repair.”

EXAMPLE OF POSITION REPAIR

Option trades more often than not are neither unqualiﬁed successes
nor outright failures. Their outcomes tend to be more nuanced. Also,

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

229

after the trade is initiated, we will have many opportunities to make ad-
justments. This is an example of how a trader might adapt to changing
circumstances.

Imagine that the stock of ABC Corporation is trading $100. We sold
1,000 of the two-month 110 calls and bought 1,000 of the 90 puts. We hedged
the position to become delta-neutral. We did this because we thought that
the underlying would rally, and this would cause the implied volatility of
the calls to drop. We would then proﬁt from our short vega position and
also collect theta each day. We bought the puts as insurance, because the
biggest uncertainty in our forecast was over the direction of the underlying.
Although we thought the most likely scenario was a slow, easy rally, we
also could not deﬁnitively rule out a horriﬁc crash.

We were right about the rally. Unfortunately, over the next few weeks
we rallied too far and too fast. We went to a price of 120. The realized
volatility in the underlying over this period was higher than we had fore-
cast. Hedging our accumulated deltas on the close each day gave us a
loss. Even worse, we are now above our call strike. We expect out of the
money calls on an index to have a lower implied volatility than the at-
the-money strike, but the 110 calls were now synthetically out-of-the-
money puts and were hence priced at a higher implied volatility than the
at-the-money strike. Finally, our long puts were too far away to serve as
much protection.

In summary, despite being correct about our directional prediction, we
were wrong with respect to both realized and implied volatility movements,
and hence lost money both on gamma and vega. However, we still think the
initial forecast of a slow move higher is most likely at this point.

What are our options?

(cid:1)

(cid:1)

Do nothing. This is a bad idea because the current position does not
reﬂect the market forecast. We still want to be short calls and long puts.
If we rally further, we will be going further away from the short vega,
so we will not beneﬁt as much from a decline in volatility. Clearly, if
volatility does not decline we will continue to lose money. And ﬁnally,
if the underlying market declines we could lose money as well, because
we would drop through the short call position and the puts are now so
far away as to be useless as protection.
Completely roll the position so that the current vega proﬁle is the same
as the one we wanted initially. This would involve trading a call spread
and a put spread. We would buy back the short 110 calls and sell the
130 calls. We would also sell the 90 puts and buy some 110 puts. This
plan involves trading a lot of options (four separate strikes) and we
need to trade an in-the-money option that may have a relatively wide
bid-ask spread.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

230

OPTION TRADING

(cid:1)

(cid:1)

Exit the trade. But we still think the initial forecast is likely to be cor-
rect in the end. We’ve lost money, but not so much that we are scared
of going bankrupt. The big problem is that the current position will not
proﬁt from the forecast. There is no reason to give up at this point.
The initial forecast is basically still valid. We have not been proven
wrong.
Adjust the position. We look at the current available options and
choose a trade that gets us close to where we want to be. We do not
need perfection. We decide to buy the two-month 110 puts instead
of the calls, because we could get a better price in these more liq-
uid options. Next we sell some three-month 130 calls to reestablish
our short upside vega position. We decide to just live with our two-
month 90 puts and not buy any others. Now we return to delta hedging
each day.

This is the type of scenario analysis that option traders do continually.
You start with an idea and put on an option position to beneﬁt from this
idea. Then things start to evolve, never exactly as you foresaw, and you
need to start adjusting. This cycle never ends. And the line between “trade”
and “hedge” becomes increasingly blurred.

The correct way to think about the cost of repairing a position varies.
If the position was intended to be a directional play (that is, the options
were deliberately used to create a delta position), the cost of repair is the
price of any options we need to purchase. However, if we are repairing
a volatility position, the options will be hedged, so the cost is the bid-ask
spread in the option: We do not expect to lose the entire premium.

Options depend on a number of variables and parameters and hence a
single number cannot describe their risk. There is no single risk measure
that captures all of the risk. Attempts have been made to do this, particu-
larly within the VaR (value at risk) methodology. This technique attempts
to give a threshold value that we expect to give a bound to our losses on
a certain percentage of days. For example, if we have a one-day 5 percent
VaR of $1 million, there is a 5 percent probability that we would lose more
than $1 million on any given day. VaR has its uses, but it needs to make
many distributional and relational assumptions to come up with this single
number. An experienced option trader, who is willing to accept the need
for many risk measures, should be able to do much better. In addition, VaR
will not tell us how exactly to reduce risks. The approach we will outline
is designed speciﬁcally to do this.

Note that it is not a bad thing that we cannot categorize risk by a
single number. It is not really possible, in any situation complex enough
to be interesting, to use a single measure. For example, how do you de-
cide if a car is good? There is no single measure. Instead you need to

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

231

consider speed, mileage, cost, reliability, depreciation, and expert opinion.
Good option traders understand this concept and accept that options are
multidimensional.

We should attend to risks in the order of their riskiness. We can split

risks into three categories.

1. Primary Risks
Inventory
Delta

(cid:1)
(cid:1)

2. Secondary Risks

Gamma
Jump risk
Vega (including skew and calendar risk)

(cid:1)
(cid:1)
(cid:1)

(cid:1)
(cid:1)
(cid:1)
(cid:1)
(cid:1)
(cid:1)
(cid:1)

3. Tertiary Risks

Correlation risk
Rho
Dividend risk
“Buy-in” risk
Early exercise
Strike risk
Pin risk

The exact order of these risks is open to a little interpretation but this
is basically how I view things. If anyone wants to make an argument that
rho is less risky than dividend risk, I will not put up much of a ﬁght.

Further, the importance of the risks changes over time. On the day of
expiration, vega, rho, and skew become far less important, and strike risk
and pin risk become far more important.

I have also assumed that the trades are denominated in the trader’s
currency of determination. If he is trading options denominated in another
currency, he will also have to take the exchange rate risk into account.
Foreign exchange can be hedged, so the overall effect on the trader’s prof-
itability will be somewhere around the level of interest rate risk.

A very important metarisk is liquidity. If markets for the underlying
or the options become illiquid, a trader’s options for reducing risk become
correspondingly reduced. There is really not much that a trader can do
about this. It is often said that traders should “be careful” or “not trade too
big.” Unfortunately, what these terms mean typically only becomes clear
after the event. The threat of liquidity holes just seems to be something we
need to accept. In fact, some have claimed that everything that happens in
markets is due to liquidity and its creation. This seems too extreme, but it is
an ever-present fact of trading. It is not always a bad thing either: in Chap-
ter 10 we see how creating and manipulating small spots of illiquidity can

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

232

OPTION TRADING

be a source of edge in market-making and other forms of high-frequency
trading.

Although it can be a source of their edge, liquidity risk is also most
dangerous to market makers. They are paid to create liquidity. So when
they need to exit a trade, liquidity will clearly be lower than normal as
there will be one fewer liquidity provider than usual. Further, if one market
maker is forced to liquidate his position it is likely that others are also in
trouble. This can lead to situations where literally no one is willing to make
a two-sided price.

Now we go through each of the enumerated risks in detail, showing
why they are important and what a trader should look for when evaluat-
ing each one. But I’m also going to warn of an impending bait-and-switch.
After I’ve told a few amusing warning stories about each of these risks,
I’m going to say that we never really look at each in isolation. Option trad-
ing is about doing a lot of things at once. The risks can never be handled
individually.

Of course none of these risks are dangerous in themselves. They are
only risks in that they can cost us money. Having a position with a million
dollars of vega is totally meaningless unless we know how much implied
volatility can move.

In this chapter we will be using examples and we will need some sort of
baseline for deciding what an acceptable amount of money to lose is. I am
going to arbitrarily decide that we are traders looking to make an average
of a thousand dollars a day, or roughly $250,000 a year. This is just to get
a sense of scale. Generally a good rule of thumb is that taking risks that
could cost you a week of proﬁt is acceptable, but risks that could cost you
a month are too big.

INVENTORY

You should always make sure the position at your clearing ﬁrm matches
what you think it should be. You can always chase down errors in prices
later, but if you have an option position that is different from what you
think it is, things can get very ugly, very quickly.

This is the most vital part of option risk management, and it is nothing
more than careful bookkeeping. It is fashionable to point out that deriva-
tives are very complex and subject users to risks due to higher-order mo-
ments in the underlying return distribution. This may well be true, but most
spectacular losses are not due to these effects.

Many of the catastrophic and infamous derivatives losses have been
caused when an institution did not know what its position was. Granted,
the ones that have become newsworthy have been due to a trader hiding

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

233

his position, but there have also been many other smaller cases when indi-
vidual traders have blown out because they were unaware of their position.
Until a trader knows exactly what he has in his position, he is unable to do
anything sensible to mitigate or even to measure risks.

Example 1: Barings Bank

The trader and risk manager, Nick Leeson, lost £827 million in 1995 by tak-
ing unauthorized positions in Nikkei and Japanese government bond fu-
tures and option straddles. Originally, he was trying to make back money
lost due to other errors, but as he lost money he added to his losing posi-
tions.

This is an example of bad risk management for several reasons.

(cid:1)

(cid:1)

(cid:1)

It is bad business practice for a risk manager to also be a trader. While
trading options is indeed largely a matter of risk management, any well-
run ﬁrm will also have a separate risk management section to avoid
conﬂict of interest.
Barings had no way to manage the position because they did not know
what it was.
Leeson’s trading strategy was a classic martingale, where he added to
his losers. Chasing losses is practically never a good idea.

The fact derivatives were involved in this debacle was almost

incidental.

Example 2: Sumitomo

In June 1996 Sumitomo announced that it had lost $2.6 billion due to unau-
thorized copper trades conducted by Yasuo Hamanaka. This was a simple
case of fraud. Mr. Hamanaka forged the documents conﬁrming the forward
trades and did not submit them to the bank’s risk department. Again, the
loss was due to the bank being unaware of its position.

Example 3: Soci ´et ´e G ´en ´erale

In 2008 the French bank Soci ´et ´e G ´en ´erale announced losses of approx-
imately €4.9 billion. This is currently the subject of a legal dispute. The
bank alleges that Jerome Kerviel, who was employed to conduct index ar-
bitrage, “had taken massive fraudulent directional positions” and used his
knowledge of the bank’s back-ofﬁce control systems to hide these from
management. He denies this.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

234

OPTION TRADING

This is an interesting case because the bank’s defense is essentially
an appeal to their own poor risk management. If the bank is found to be
correct, they are still guilty of massive incompetence. They did not know
what their position in the market was.

DELTA

When a trader loses a lot of money very quickly, it is almost inevitably
because his delta position has gone against him. The reason for this may
be different in each case, but the accumulation of a bad delta position is
the end result. If you are ever in any doubt at all (about any aspect of
your position), ﬁrst hedge your delta risk. Hedging the delta buys time.
Other things can hurt, but delta causes the most pain in the least amount
of time.

For an option trader, an unacceptable delta position will generally
arise from an error in a position or a trade, or the delta generated by gamma
as the underlying changes. This is not the same situation as a directional
trader who has made a trade that turned out to be incorrect. Do not ever
try to breakeven or make money on an error. You did not enter the trade
for any valid reason. The ﬁrst thing to do is to get out of it. It may be that
the position is so large or illiquid that it will take time to trade out. This will
obviously give time for reﬂection and it may well be that the trader can de-
termine that the trade is more likely than not to go his way. However, this
does not provide a counterexample to what I said ﬁrst: the overwhelming
priority should still be to get out of the position. This type of situation just
makes the exit more likely to be proﬁtable.

GAMMA

Gamma in itself is not a risk. However, positions with large gamma will
pick up deltas (and hence acquire risk) quickly. We examine in Chapter 5
how gamma changes as a function of time and underlying price. But the
easiest way to see the effect of gamma on an option position is by using
the risk slide.

A risk slide shows how the position evolves as a function of the under-
lying price. To make one, we reprice the portfolio at a range of different
underlying prices. Consider the option position in Table 13.1.

We delta hedge this by buying 700 shares. The risk slide for this posi-

tion is shown in Table 13.2.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

235

TABLE 13.1 An Option Position

Strike

Call Position

Put Position

80
85
90
95
100
105
110

0
0
0
−20
−15
10
23

10
8
0
−18
0
0
1

The underlying is trading $100, interest rates are 2 percent, and
there are 90 days until expiry.

So, if the underlying price drops to $80, our position will be long 558

deltas and will have lost $5,220.

A couple of assumptions have been made to produce this.

(cid:1)

We need to make some assumption about how implied volatility moves
as a function of the underlying. But as we explore in Chapter 8, all op-
tion traders need to make this decision anyway. This choice is impor-
tant. The slide of Table 13.2 assumed that the volatility curve was ﬁxed.
The curve is shown in Figure 13.1.

So if we are keeping this skew ﬁxed and the price drops to $80, the
ATM volatility will rise from 40 percent to 54 percent. If we use a ﬂoat-
ing skew curve, the entire curve shifts down. This will cause all of the
greeks to change (as we discuss in Chapter 5) and our P/L can also be sub-
stantially different. The slide when ﬂoating the volatility curve is shown in
Table 13.3.

TABLE 13.2 The Risk Slide

Price

80

85

90

95

100

105

110 115 120

Delta
Gamma
Vega
Theta
P/l

558
−32
−178
31

392
−33
−231
47

52
−8

236
−28

119
−19

37
2
−238 −200 −129 −44
22
204

38
0

64
9
34
6
444

118
12
94
−7
890

184
14
130
−16
1,639

50
−5,220 −2,847 −1,278 −406

54

The underlying is trading $100, interest rates are 2 percent, and there are 90 days
until expiry.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

236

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

0

75

85

95

105

115

125

Strike

FIGURE 13.1 The Implied Volatility Curve for the Example

As we see, even though the position greeks are identical when valued
against the current price of $100, they differ quite substantially at the other
parts of the slide.

(cid:1)

We need to decide what range of underlying prices is most appropriate
to use. Generally this will have some relationship to the daily standard
deviation. I usually will use gradations of one daily standard deviation,
but I always prefer to see the price expressed in dollar terms. When
I’m in a hurry, or ﬂustered, I really want to know what my risk is if
the stock moves by X dollars, not Y standard deviations. Obviously
these are equivalent, but the dollar change is more readily available
and intuitive.

Now that we have constructed the risk slide (which is a standard fea-
ture of most option trading software), we can look along it and see if there
are any places where we would lose more money than we think is ac-
ceptable. When looking at the slide in Figure 13.3, we can see that our

TABLE 13.3 The Risk Slide When Using a Floating Implied Volatility

Price

80

85

90

95

100

105

110

115

120

Delta
Gamma
Vega
Theta
P/l

761
−27
−108
14

545
−39

302
−37

52
−8
−219 −259 −217 −129
38

125
−23

37
−5,022 −1,728

51
31

50
394

67
3
−40
24

203
9
55
5
0 −467 −568 −147

129
8
22
12

272
9
67
1
772

Parameters are the same as for Figure 13.1.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

237

TABLE 13.4 The Risk Slide after Selling 200 Shares

Price

80

85

90

95

100

105

110

115

120

Delta
Gamma
Vega
Theta
P/l

192
−33

358
−32

−81 −148 −163
36
−8
−19
−28
2
−44
−178 −231 −238 −200 −129
22
38

−16
−136
14
9
130
34
−16
6
0 −796 −1,556 −2,110 −2,361

−82
12
94
−7

50
594

47
153

54
722

31
−1,220

Parameters are the same as for Figure 13.1.

worst-case scenario is if the underlying price goes to $80 (actually it
will continue to get even worse below that). There are several things we
could do.

(cid:1)

(cid:1)

We could sell some stock. This would somewhat equalize our risk be-
tween moves up or down. Selling 200 shares would give us the slide of
Table 13.4.
But this does not help our vega risk, or reduce the short gamma that
caused us to get long the deltas as the underlying dropped. So we
decide instead to buy 10 of the 80 puts. This gives us the slide of
Table 13.5.

Buying those ten options did another very important thing. It made our
net option position positive. We now have nine net options (the sum of all
calls and puts). This is the simplest and most robust of all risk management
rules. Options are good and you should always try to have a net long posi-
tion. If everything goes as badly as could be imagined, being long options
can only help.

This approach is also useful for looking at the effect of jumps in the
underlying price. BSM theory does not think jumps exist, but they most
assuredly do. And these are much more important to take into account

TABLE 13.5 The Risk Slide after Buying 10 80 Puts

Price

80

85

90

95

100

105

110

115

120

Delta
Gamma
Vega
Theta
P/l

117
−13
−21
−14
493

39
−17
−74
2
886

−41
−14
−89
10
883

−96
−7
−62
10
531

−110
1
−6
3
0

−84
9
61
−9
−502

−26
14
123
−20
−789

51
17
167
−29
−731

135
17
190
−34
−265

Parameters are the same as for Figure 13.1.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

238

OPTION TRADING

than the motion due to continuous diffusion that underlies BSM. A diffu-
sive movement can be hedged; a jump cannot. This is just another example
of an inconsistency between BSM theory and the way that it can be (very
effectively) used in the real world. In the theoretical BSM world, gamma
is the second derivative of the option price due to a small, continuous
(and hence hedgeable) change in the underlying. In the real world a trader
uses gamma to tell him his exposure to a discontinuous and unhedgeable
jump.

An objection that is sometimes raised at this point is that we do not
know what the distribution of returns is going to be, so we cannot ascer-
tain the chance of reaching any particular point on the slide. While this
is technically correct, it misses the point. This is not a trading decision.
This is a risk decision. Can you withstand any possible move? The correct
reasoning is not to get involved in detailed, assumption-laden, risk/return
scenarios here. The correct course of action is to do whatever is neces-
sary to stay in business. If we see a part of the slide where our loss is too
great, we will need to either adjust our delta position with options or the
underlying, or to buy some options so that their gamma can protect us.

VEGA

Implied volatility changes, but it usually does so far more slowly than the
underlying price. Also there is evidence that it is a mean reverting pa-
rameter, so there is a good chance that a move will reverse. So vega is
dangerous, but not as dangerous as gamma. There is an old saying that
“vega wounds, but gamma kills.”

Option traders will also have more tolerance for vega because, even if
they are not actively looking to take a position in implied volatility, they
feel that they are more able to actively manage this risk by trading options
at favorable prices, buying them on the bid, or selling them on the offer.
This view probably has some merit. It would be reasonable that a profes-
sional option trader would have a better-than-average ability to forecast
and manage volatility risk.

There is an aspect of vega risk that is sometimes referred to as “skew
risk.” As we note in Chapter 8, the implied volatility curve’s slope does not
change enormously. Generally at least 75 percent of the change of implied
volatility can be attributed to a change in the level of the whole curve.
Sometimes a trader will enter a trade that is ostensibly designed to proﬁt
from a change in the slope of the implied curve. For example, he may buy
a 30-delta put and sell a 30-delta call on the basis that he expects the curve
to steepen. After delta hedging, this leaves him ﬂat delta, gamma, and vega.
His risk slide is shown below in Table 13.6.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

239

TABLE 13.6 The Initial Risk Slide

Price

90

92.5

95

97.5

100 102.5 105

107.5

110

Delta
Gamma
Vega
Theta
P/l

162
534

−872 −505 −228
90
130
333
455

−58
46
177
−420 −355 −252 −120
49
2,991

1282

384

−717
−52 −201
0
−124
−77
−41
1
−617
2 −178 −349
183
561
330
−42 −337 −1,109 −2,531

−430
−105
−498
458

29
0

The risk slide for a position consisting of long 100 of the 30 delta put and short
100 of the 30 delta call for an underlying of $100, rate of 2 percent, time to
expiration of 30 days, and an implied volatility of 50 percent. With these
parameters, the put strike is 94 and the call strike is 109.

But he is only initially ﬂat vega, As the underlying moves, he will accu-
mulate a signiﬁcant vega position. In this situation, his change in vega due
to a move in the underlying will totally dwarf any change in implied skew.
Let’s look at the relative size of these effects. According to equation 8.10,
an average daily move for this stock would be about $2.5. So, according to
Table 13.6, this expected random move makes him $49 if it is a break and
loses him $42 if it is a rally (assuming it takes place fast enough that we can
ignore theta). But we also expect implied volatility to move, and applying
the approximation of equation 8.7 (as we discuss in Chapter 8), we expect
that a 30-day implied volatility of 50 percent would have a daily standard
deviation of about 6 vols. Now about 75 percent of this (or 4.5 vols) will be
in the overall level of implied volatility. This means that if the price moves
about as much as we expect ($2.5), and volatility moves about as much as
we expect (4.5 vols), we could expect to make or lose about

P/L = 0.5($49 + $42) + 0.5($177 + $178) × 4.5 = $846.5

In contrast, the amount of vega in the 30 delta put is $10 and in the call
is $10. So if the underlying stayed at $100, we would need a skew shift of
40 vols to have a P/L that was in any way comparable to the random slop
we would expect due to normal underlying and volatility moves.

This analysis ignores an important point. Implied volatility will quite
probably decline if the stock market rallies (this relationship between
volatility and underlying is far more complex in the case of commodities)
and the position will make money. But this is not the same as making
money from the skew. As always, make sure you understand where your
edge really is. The relationship between the overall volatility level and the
movement of the underlying is very important. The movement in the slope
of the implied curve generally is not.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

240

OPTION TRADING

Another aspect of vega risk is calendar risk. This occurs when we
have an option position in one month, which is offset by a position in
another month. For example, we might be long one-month options and
short two-month options. These can be far riskier than the total vega seems
to indicate.

We see (in Chapter 5) that it is necessary to weight vega, because the
volatility of implied volatility increases as expiry approaches. This is well
known, but using a poor weighting of vega is not normally the problem with
calendar spreads. The bigger issue should be obvious, but often seems to be
forgotten: different things happen in different months. Different commod-
ity option expirations might actually have different crops as an underlying,
or the oil underlying a later expiration might still be in an oil tanker or even
in the ground. In equities, earnings announcements, special dividends, FDA
announcements, or legal disputes will all affect some expirations far more
than others.

Part of the art of successful option trading is knowing when one can
safely aggregate positions with different expirations and when one cannot.
And in any event, always look at the individual expiration vegas as well.

Finally, do not forget that eventually the front position will expire, leav-
ing you with only one half of the spread. Failure to plan for this inevitability
is surprisingly common.

CORRELATION

Correlation is sometimes a direct input into an option pricing formula
(examples include quanto options, outperformance options, or basket
options), or the basis of a trading strategy, such as dispersion trading. In
these cases we can deﬁne a measure of sensitivity toward correlation. This
is normally called correlation vega.

Another situation where traders are exposed to correlation is when
they decide to normalize their greeks, expressing them in terms of a base
product. For example, the delta of a Microsoft (MSFT) position might be
expressed in terms of QQQQ shares. The mathematics of this is simple
enough.

Consider the example where we have a stock A with price SA =
100, and an index I with price SI = 1,000. A has a beta relative to the
index, β = 1.2. This means that if the index moves up one percent, A
moves by 1.2 percent. If we are long 1,000 deltas (whether shares or
through option deltas) of A, and the index moves one percent, our proﬁt is
given by

p/l = $0.01 × β × SA × 1,000 = $12 × SA = $1,200

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

241

And for each unit of the index ETF we hold short our loss will be

p/l = −$0.01 × 1,000 = $10

So, to be hedged, we need to hold a short position of 120 ETFs. Equiv-

alently our delta in terms of the ETF is given by

(cid:2)I = β

SA
SI

(cid:2)A

(13.1)

To normalize gamma into ETF terms, write down the change in the

option value as a Taylor expansion.

dC A = (cid:2)AdSA +

(cid:3)A
2

dS 2
A

+ . . .

(13.2)

But

So

dSA = β

SA
SI

dSI

dC A = (cid:2)Aβ

SA
SI

dSI +

(cid:3)A
2

β 2

(cid:2)
2

(cid:1)

SA
SI

dS 2
I

+ . . .

The gamma term has to be

(cid:3)I =

(cid:1)

β2 S 2
A
S 2
I

(cid:2)

(cid:3)A

(13.3)

(13.4)

We could normalize vega in a similar way, but we would in this case
need to know the “volatility beta,” telling us how much volatility in one
product moves in response to a move in the other.

The simplicity of this theory hides some fairly terrible risks. Correla-
tion is troublesome to measure and is neither particularly stable nor a par-
ticularly good way of measuring codependence (refer to Appendix B). I
would generally say this type of normalization should be avoided unless
you are trading products that are exceptionally highly correlated, such as
some equity indices or ETFs, or different interest-rate futures. Further, if
correlation is high enough to do the normalization in the ﬁrst place, I would
be sorely tempted to set the correlation to one to avoid measurement
errors.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

242

RHO

OPTION TRADING

Individual option traders very seldom hedge rho. A trading ﬁrm normally
has many traders and many more positions, and the interest rate risk is
better hedged at the ﬁrm level. This is because rate risk has some charac-
teristics that other risks do not.

(cid:1)

(cid:1)

Option traders are generally not looking to make bets on the direction
of interest rate changes through their rho position. If they wanted to
make an interest-rate bet, this would be more effectively done with
bond or eurodollar options or futures. Rho really is a risk with little
associated reward.
Rho is fungible and can be aggregated across all products denominated
in a given currency. A ﬁrm needs only to hedge the net position, not
each individual position.

Sadly, rho cannot be hedged very well. In theory, the rho of a ﬁve-year
option will be hedged by trading a ﬁve-year, zero-coupon, riskless bond.
However in practice there probably is not a bond of exactly matching du-
ration, let alone a zero coupon bond. We have already mentioned that no
interest-bearing security is risk free. Furthermore, option positions tend to
be funded at the overnight rate no matter what their duration. There really
is not an effective way to hedge exposure to the overnight risk, so a rho
hedge will always have this basis risk.

STOCK RISK: DIVIDENDS AND
BUY-IN RISK

Let’s look at the situation where a company announces a special dividend.
Assume the stock is trading $100 and we are long 1,000 of the one-year
80 strike calls. Assume interest rates are zero and implied volatility is 30
percent. The value of the option is 23.53. If the company announces a div-
idend of a dollar the value of the call drops to 22.73. We immediately lose
$80,000. Note that being hedged in the underlying will not help here. The
dividend is a beneﬁt to those owning the stock, not to those owning the
options.

This does not occur often. but it can be a big problem when it does. In
2004, Microsoft paid a special dividend of $3.08 when the stock was trading
$29.97. Beware of companies that are sitting on a lot of cash.

It is of course perfectly possible to be hurt if we are long stock and an
expected dividend is cut. However, the option market seems to be better at

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

243

predicting this. Generally rumors of dividend cuts begin to circulate well in
advance of the actual reduction and the option conversions begin to price
in the lower rate. Finally, normal dividend yields tend to be much lower
than special dividends, so the cutting of a normal dividend will not be as
costly as the announcement of a special.

An even nastier situation occurs when a stock becomes hard to borrow
and we are short stock. Initially this means that the short stock rebate is
reduced. Next we will actually be charged for shorting the stock. This is
unpleasant and costly, but we can deal with this by adjusting our synthetic
dividend rate. The ﬁnal stage is when our short stock is bought in. This
means our clearing ﬁrm forces us to cover our short stock position. This
leaves us unhedged, so we will also need to unwind some of our option
position. Being forced out of a position is never good.

THE EARLY EXERCISE OF OPTIONS

We have seen that American options are always worth at least as much
as European options. Generally they will be worth more. This is due to the
early exercise option that they contain. If we do not know when to exercise
this option we will not gain any beneﬁt from owning it and paying for it. In
fact, if we do not exercise it optimally, we will have paid too much.

There is evidence that a substantial proportion of American options are
not exercised at the optimal time. Part of this can be explained by transac-
tion costs. We will see how this can affect our decision later in this section.
But traders also seem to become confused about exercise, and some of
the “irrationality” of exercise decisions is simply due to faulty thinking and
mistakes.

Deciding whether or not to exercise involves a simple process. You
compare the alternatives and choose the better one. Either you hold the
option or you do not. Whether you have hedged the option or own a portfo-
lio of many options is of secondary importance to this basic question (we
will look at these complicating factors later, but they are only complica-
tions and should not distract us from the central issue).

Simply put, you exercise early if what you will receive has a higher
payout than what you pay, and the difference is more than the time value
of the option. If interest rates are zero, then money has no payout. If the
underlying also has no payout (for example, a stock with no dividends),
then neither calls nor puts should be exercised early. If the underlying has
a positive payout (for example, if it is a stock with dividends or a bond with
coupons), we may be in a situation where calls may be exercised early. If
the underlying has a negative payout (for example, physical commodities
with storage costs), puts may be exercised early. When interest rates are

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

244

OPTION TRADING

nonzero, money also has a payout, so puts may be exercised even on un-
derlyings that have no payout or a positive payout. Now we look at some
examples to clarify this situation.

Exercising a Put on a Stock

A put is exercised to avoid the interest costs of holding the shares until
expiration.

Example Let’s say the underlying is $100 and we own the 120 put. There
are 30 days until expiry and the interest rate is 5 percent. If we do not want
to change our short delta position in the market, we can choose to do one
of the following.

(cid:1)
(cid:1)
(cid:1)

Hold the option
Sell the option and sell the underlying
Exercise the option

Selling the option and the stock will incur transaction costs and we
will end up with the same position as if we exercised, so we really need to
compare holding the option to exercising it.

If we exercise the option, we become short the stock from $120. So we
can invest the cash from this sale for 30 more days than we could if we held
onto the option. So our interest received is

Interest = $120 × 0.05 × 30/365 = $0.49

This is the amount we are foregoing if we do not exercise. So we should
exercise the option if it is trading less than 49 cents above intrinsic value.
From this example, we see that we would tend to exercise options
that are further in the money and when interest rates are higher. Further,
the relevant rate is that at which we can invest the proceeds from our
short sale.

For a given underlying price, volatility, and interest rate we can ﬁnd
the critical strike, X *, above which it is advantageous to exercise a put by
numerically solving the equation,

r X ∗T = P (X ∗) − (X ∗ − S)

(13.5)

This directly equates the amount we gain from interest income (the
left-hand side) with the amount that we lose from foregoing the put’s
volatility value (the right-hand side). One such curve as a function of time
is shown in Figure 13.2.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

245

e
k
i
r
t

S

140

135

130

125

120

115

110

105

0

50

100

150

200

250

Time (Days)

FIGURE 13.2 The Critical Strike for Put Exercise as a Function of Time

The underlying was 100, interest rate was 5 percent, and volatility was 50 percent.

A complication is that we will seldom have a position that consists of
a single put. We will often be in a situation where we need to buy a call of
the same strike as the put so that our risk proﬁle is not too badly altered.
In this case the cost we need to consider is the call price, so equation 13.5
becomes

r X ∗T = C (X ∗)

(13.6)

Because of the American put call parity relationship (equation 3.55)

this gives a higher strike. This is shown in Figure 13.3.

e
k
i
r
t

S

150

145

140

135

130

125

120

115

110

105

0

50

100

150

200

250

Time (Days)

FIGURE 13.3 The Critical Strike for Put Exercise as a Function of Time

Parameters are the same as in Figure 13.2. The upper curve gives the strike when
we need to cover with calls. The lower curve gives the strike when we do not need
to cover.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

246

OPTION TRADING

This is an example of a situation where we need to take the entire
position into account when we decide what to do with a certain option.
But we need to realize that if we cannot exercise a deep-in-the-money op-
tion because we require its protection in our portfolio, we will be paying
for this.

The exercise decision is dependent on the risk of the entire position,

not just what is “best” for the single option.

Exercising a Call on a Future

We do this for the same reason as exercising a put on a stock. The long
future position requires no cash outlay so it is cheaper to hold than the
option. The analysis is exactly the same.

Exercising a Call on a Stock

Given that we saw that puts are exercised to short a stock, why would
we want to exercise a call and be forced to buy a stock and pay carry?
Here the stock could have a beneﬁt associated with it that the option does
not: a dividend. As we want only the dividend we will exercise the call as
soon as possible to the record date, the date where the holder of the stock
receives the dividend. Exercising any earlier means that we have to hold
the stock longer than necessary. Here the exercise decision comes down
to whether the option is worth more to us alive or exercised. If we exercise
the option, we receive the intrinsic value and the dividend, but lose the
remaining volatility value of the option. Or we can hold the option but we
have to value it against the exdividend value of the stock with one day less
to expiry. So the critical value for the strike is given by

C(S − D, T − 1) = S − X ∗

(13.7)

Example Let’s assume we have a stock trading at $100. It is paying a
dividend of one dollar and we own the 30-day call struck at 90 with rates
at 5 percent and volatility of 30 percent. Currently this call has an intrinsic
value of $10. With 29 days remaining and an underlying of $99 the option
will be worth $9. As the value when exercised is greater, we should exer-
cise the call and receive a dollar.

Another situation where we might want to exercise a call is where the
stock is hard to borrow and we have to pay a fee to short the stock. As
we have already seen, this is the same as if the stock paid a continuous
dividend, so holding the stock gives us a beneﬁt that does not accrue to the
owner of the call. Because this beneﬁt is paid continuously, the analysis is
similar to that of deciding to exercise a put.

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

Risk Management

247

Testing whether or not to exercise a call on an easy-to-borrow stock
is simple. It only needs to be done immediately before dividends are paid,
and typically only before the last dividend in an option’s lifetime is paid.
Exercising calls on futures or puts on equities for interest-rate income, or
calls on hard-to-borrow stocks, is more likely to be overlooked because it
needs to be checked every day.

The Dividend Spread

The fact that many options are not exercised optimally leads to trading op-
portunities. One way to take advantage of these opportunities is to do a
dividend spread. Here two traders trade a call spread where both options
are deep in the money. At the appropriate time each trader exercises his
long call. It might seem that there is no money to be made here but this is
not true. The way that option sellers are assigned when an option is exer-
cised means that there can be proﬁt here.

Options are assigned according to the amount of open interest that
they represent. Let’s say the open interest in a strike is 10,000. A trader who
is short 1,000 will be assigned 10 percent of the options that are exercised.
Let’s consider the example above and assume the traders swapped 1,000
of the 85 and 90 calls with the underlying at 100. Each strike has an open
interest of 10,000.

Both traders exercise 1,000 calls. Let’s assume that only 75 percent of
the open interest is exercised, because some option holders do not exer-
cise optimally. This means that each of the traders in the dividend spread
will only be assigned on 750 of his short strike, giving him a net proﬁt of 250
times the dividend as he collects the dividend 1,000 times and only needs
to pay it out 750 times.

Because this relies on other people failing to exercise, it is necessary
to pick strikes with large open interest. We know that each of the traders
participating in the call spread will exercise, so for the trade to be reason-
ably proﬁtable they need to be only a small proportion of the open interest.
If the strikes chosen have small open interest the trade may have to be so
small that the proﬁt is negligible.

The correct timing of exercise decisions is a great example of the nec-
essary attention to detail that being a competent option trader requires.
You have to exercise when you are supposed to; you have to be aware of
when others may not, and you have to avoid egregious mistakes.

Example On September 29, 2009, Chesapeake Energy (CHK) paid a
7.5 cent dividend. The October 2009 12.5 calls were a clear exercise can-
didate as the stock was trading $28.17. The open interest in these calls was
39,000. None were exercised. The total value of the dividends that the call

P1: OTA
c13

JWBT294-Sinclair

May 5, 2010

7:22

Printer: Courier Westford, Westford, MA

248

OPTION TRADING

holders failed to collect was 39,000 × 100 × $0.075, or $292,500. Septem-
ber 28 was Yom Kippur and many traders were either not at work or were
covering unfamiliar positions for someone else. We cannot know that the
Jewish holiday caused this oversight, but it seems likely that someone has
something extra to atone for in 2010.

SUMMARY

(cid:1)

(cid:1)

(cid:1)
(cid:1)
(cid:1)

(cid:1)

Option trading is largely a matter of risk management. Making money
is easy. Keeping it is the mark of a competent professional.
Attend to risks in order of the amount of potential damage they con-
tain.
Try to evaluate risks in a robust, nonparametric way.
Being long net options is the most robust form of risk control.
If in doubt, remember the Rodriguez∗ rule, “Do not have more than
three positions of the same sign together.” So do not be short four con-
secutive strikes. Do not be short four consecutive expirations. Do not
be short rho in four consecutive months, and so forth.
Bad risk management will lead to one catastrophic failure. Good risk
management leads to many small, inconsequential failures.

∗Named after a trader who repeatedly drummed this saying into me.

