P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

C H A P T E R 1 1

Volatility
Trading

V olatility trading, or the misnomer volatility arbitrage, is a trad-

ing strategy that aims to capture the difference between an op-
tion’s implied volatility and the realized volatility of the underlying.
Sometimes this is a stand-alone strategy, but the concepts behind it are
important for all option traders, as every position they take will
in-
escapably expose them to volatility risk. In this chapter we show how to
hedge options to isolate the volatility component. We also look at how we
can expect our proﬁt and loss to evolve as a function of time.

We see in Chapter 4 that the fair price for an option is related to the
standard deviation of the underlying’s returns. But the option market is
forward-looking: the volatility that is used in option pricing models is in
some sense the option markets forecast of volatility over the lifetime of
the option. We can also make a forecast using the historical statistics of
the underlying.

If our estimate of volatility differs signiﬁcantly from that implied by the
option market then we could trade the option accordingly. If we forecast
volatility to be higher than that implied by the option, we would buy the op-
tion and hedge in the underlying market. Our expected proﬁt would depend
on the difference between implied volatility and realized volatility. Equa-
tion 5.23 implies that instantaneously this proﬁt would be proportional to

(cid:1)

S 2(cid:1)

1
2

(cid:2)

σ 2 − σ 2

implied

(11.1)

191

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

192

OPTION TRADING

But from the relationship between gamma and vega (equation 5.32) we

can write this as

(cid:1)

Vega
σ T

(cid:2)

σ 2 − σ 2

implied

(11.2)

This is the expected proﬁt from trading the option, then hedging it. The
other way we can make money is if the implied volatility changes. Vega is
deﬁned as the change in value of an option if implied volatility changes by
one point (e.g., from 19 percent to 18 percent). This means that if we buy
an option at σ implied and volatility immediately increases to σ , we would
make a proﬁt of

(cid:1)

Vega

σ − σ

implied

(cid:2)

(11.3)

However, the gamma is highly dependent on the moneyness of the
option, which obviously changes as the underlying moves around. So the
proﬁt from a hedged option position is highly volatile and path dependent.

HEDGING

We see in Chapter 4 that the idea of hedging is central to the BSM frame-
work. The concept of hedging was used in the derivation of the Black-
Scholes-Merton (BSM) equation and it is necessary to hedge to remove
exposure to the return of the underlying. To isolate our volatility expo-
sure we need to hedge. As we state in Chapter 9, a hedge is designed to
eliminate the risks we do not want and to give us exposure to the ones we
do. Hedging should not be thought of as a way to make money by trading
the direction of the underlying.

Even if a trader can proﬁtably trade both volatility and the direction
of the underlying, he should not forget the fact that these are two separate
strategies. Further, even the best directional traders will not always have
a view on the underlying, while an option trader always needs a hedging
plan. In this chapter we devise such a plan. As always, when devising a
plan we should keep our overall aim in mind.

The aim of hedging an option is to reduce directional risk. Good
hedging is deﬁned as reducing the most risk for the least cost.

If we could trade the underlying in any size we wanted and without
incurring any costs, we should do so and continuously adjust our stock
position to remain delta neutral. Equation 11.1 shows that this would make
our proﬁt a function of the difference between the implied volatility and the

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

193

TABLE 11.1

The Average Proﬁt Realized When Rebalancing
Hedges at Diﬀerent Intervals (In a Perfect BSM
World, We Would Make $10,000)

Hedge Frequency

Average Realized Proﬁt

Weekly hedge
Daily hedge
Twice faily
Five times daily

$9,791
$9,220
$8,830
$7,952

realized volatility. However, in the real world we can trade only in discrete
size, and each trade costs us money in commissions and bid-ask spreads.
This makes continuously adjusting delta impractical.

It is hard to overstate the importance of hedging cheaply and efﬁ-
ciently. Replication risks due to imperfect hedging can easily exceed the
anticipated proﬁts from the perceived implied volatility mispricing. Trans-
action costs from hedging can be large. They are also easy to ignore, as they
accumulate progressively over the lifetime of the trade and are not easily
perceived by traders, who tend to become focused on short-term results.

To see the extent of the issue, consider the following example. We are
short $1,000 of vega of at-the-money options on a stock initially priced at
$100. The options have one year until expiry. Volatility is 40 percent and
we sold it at 50 percent. So according to equation 11.3, before any costs we
expect to make a proﬁt of $10,000 if we hold the position until expiry. How-
ever, the bid-ask spread in the underlying is $0.1, so each time we hedge we
incur costs by crossing this. Table 11.1 shows the total expected proﬁt for
this position if we hedge to a delta-neutral position at various frequencies
(these numbers were the results of a Monte Carlo simulation of this situa-
tion, where we looked at the average result of ten thousand realizations of
this situation)

HEDGING IN PRACTICE

Hedging at Regular Time Intervals

A very common hedging strategy is to pick a time interval and at the end of
each period do a trade in the underlying to make the net delta position zero.
This has the advantage of being simple to understand and implement. It has
the disadvantage of being totally arbitrary in the choice of time interval.
Obviously, hedging more often decreases risk. Equally obviously, hedging
less often decreases costs. This is merely replacing intuition with a ﬁxed,
arbitrary rule. It is not clear that we have gained anything by doing this.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

194

OPTION TRADING

Hedging to a Delta Band

This is a strategy commonly used by market makers or traders who trade
only a few products. Here we choose a ﬁxed delta that we are able to tol-
erate. When our delta exceeds this, we hedge. This is also arbitrary.

Hedging Based on Underlying Price Changes

When using this strategy, the trader rebalances the delta after the underly-
ing has moved by a certain amount. This is based on the sensible idea that
the risk in the portfolio is due to underlying moves, so these should form
the basis for rebalancing decisions. However, we are still left searching for
a method that tells us how to choose the appropriate price change. Traders
also need to decide whether to calibrate the method based on percentage
changes, dollar changes, technical levels of “importance,” or implied or his-
torical standard deviations.

Utility-Based Methods

Hedging is a tradeoff between reducing risk and incurring costs. The eco-
nomic concept of utility gives us a way to quantify our risk aversion.

Stewart Hodges and Anthony Neuberger recognized that as BSM really
prices the replication strategy rather than the option directly, they could
do the same thing but incorporate transaction costs. The most important
idea in their work is that there comes a point where the option trader is in-
different to holding the risk associated with the mishedged option and the
cost associated with hedging it. If we incur more risk than this we rehedge
until we are again indifferent. If we can specify our level of risk aversion
this strategy is optimal.

The particular form of the utility function they worked with was expo-
nential, although it was later shown that this choice was largely immaterial.
This has the form

U (W ) = − exp(−γ W )

(11.4)

where U is utility, W is our wealth, and γ is the risk-aversion parameter.
Examples of this utility function are shown in Figure 11.1.

The important things to understand about utility theory are

(cid:1)
(cid:1)
(cid:1)
(cid:1)

The absolute value of the utility is not important.
Utility rises (we prefer more to less).
It is concave (we do not like risk).
Higher-risk aversion (higher gamma in the case of the exponential util-
ity function) gives a more concave utility.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

195

y
t
i
l
i
t

U

0

–0.2

–0.4

–0.6

–0.8

–1

–1.2

Gamma = 1

Gamma = 0.2

FIGURE 11.1 The Exponential Utility Function

Wealth

The mathematics required to formulate and solve the hedging problem
are complex and well beyond the scope of this book. Also the resulting
valuation equation has no analytic solution and needs to be solved numer-
ically. Even this is not easy. The required computations are prohibitively
time consuming. There is no practical way to use this methodology as a
real-time hedging guide.

But because it is the optimal solution, its properties are important to
understand. Figures 11.2 a and b show the hedging bandwidth for a long
call position and a short call position. When our position’s delta moves
outside the band, we hedge to bring our delta back to the edge of the band.
The parameters chosen are not particularly realistic. They have been cho-
sen to exaggerate the properties of the solution. We chose the case of a
one-year option with volatility of 0.3, transaction costs of 2 percent, zero
interest and carry rates, and a risk aversion of one.

Several points are immediately obvious.

(cid:1)

(cid:1)

The short and long positions should be hedged differently. The band
for the short position is narrower. So we hedge our short positions
more defensively. We have time decay on our side so we take less
chance with delta, whereas when we are hedging long positions we
need to “let our deltas run.” This is in complete accordance with trader
folklore. Traders are generally more defensive with short gamma posi-
tions.
The optimal delta band does not span the BSM delta. A perfectly
hedged portfolio in the BSM world may need to be adjusted when
transaction costs are present.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

OPTION TRADING

Long Call Hedging Bands

196

s
d
n
a
B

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

0.2

0.4

0.6

0.8

1

Call Delta

(a)

Short Call Hedging Bands

s
d
n
a
B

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

0.2

0.4

0.6

0.8

1

Call Delta

(b)

FIGURE 11.2 The Optimal Hedging Bands as Functions of the BSM Delta Which
Is Shown as a Dashed Line

Not evident from the ﬁgure, but the essential feature of the model, is
that the width of the hedging band is dependent on the risk aversion. A
large risk aversion parameter means that the trader wants to accept little
risk. So he wants tight hedging bands and will hedge often. Conversely a
trader with a small risk aversion parameter will be prepared to hedge less
frequently, accepting risk to reduce hedging costs. Neither of these choices

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

197

is more correct than the other. As with all hedging methods we need to
decide how risk averse we are. But given this choice, the HN formalism
gives us the optimal balance between risk and reward.

Another important aspect of the model is that it is dependent on the
magnitude of the gamma. More gamma means that we need to be prepared
to hold more deltas. Another way of stating this is that what it means to be
“ﬂat” delta is dependent on how much gamma we have.

Choosing the Risk-Aversion Parameter

There are two ways of doing this. One way is to directly estimate the pa-
rameter from the trader’s stated risk preferences. The other is to back out
the parameter from the amount of delta risk he is comfortable with. This is
a similar situation to the estimation of volatility, where we can either use
time series methods or the option’s implied value.

The Direct Method Suppose the distribution of future wealth has a
mean, µ, and a standard deviation, σ . For example, µ = $20,000 and σ =
$5,000.
So

E [U ] = E [− exp (−γ W )]

(cid:3)

(cid:3)

≈ − exp

−γ

µ −

(cid:4)(cid:4)

γ σ 2

1
2

So the certainty equivalent,W 0, is given by

W0 = µ −

γ σ 2

1
2

(11.5)

(11.6)

(11.7)

This is the amount of utility that we would have to receive to be indif-

ferent between that payoff and a uncertain future distribution.

This can be inverted to give an expression for the risk aversion, γ .

γ =

2 (µ − W0)
σ 2

(11.8)

Now suppose that the trader is indifferent between this distribution of

wealth and a certain outcome of $15,000, that is, W 0 = $8,000.

Here

γ =

2 (20,000 − 15,000)
5,000 · 5,000

= 0.0004

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

198

OPTION TRADING

The Implied Method Here we solve the problem for a range of risk-
aversion parameters and then compare the hedging bands that this gives
us to what the trader would have done in a given situation. For example,
we could ask “If you were long 1,000 one-year at-the-money calls on MSFT,
how many deltas would you not bother to hedge?” We then compare his an-
swer to the model-generated values and see what risk-aversion parameter
it corresponds to.

If we are just going to replicate the trader’s current method, have we
even gained anything? Actually we have. While a trader might be able to
answer a simple question like this, he will have trouble making his an-
swers consistent across different situations. How many deltas should he
hold if he has a six-month option? What if volatility changes? In this regard
a hedging method is like a pricing model: it gives a consistent framework
to think within (an astute reader will by now have realized that this is how
we think of all ﬁnancial models: they are frameworks not representations
of reality).

The Asymptotic Solution of Whalley and Wilmott

We have already said that the optimal solution of Hodges and Neuberger
(HN) is practically unusable. So now we try to ﬁnd approximations that
can be used that still retain most features of the ideal solution. To do this
we assume that the transaction costs are small relative to the value of the
option. Now it is possible to derive some approximate solutions to the full
problem. This was ﬁrst done by Elizabeth Whalley and Paul Wilmott (WW).
They show that the boundaries of the no transaction regions are given by

(cid:4) =

∂ V
∂ S

±

(cid:3)

3
2

exp (−r (T − t)) λS(cid:1)2
γ

(cid:4) 1

3

(11.9)

Where λ is the proportional transaction cost, that is, transaction costs

are of the form

tc = λ |N| S

(11.10)

Where N is the total number of shares traded.
This solution has a number of pleasingly sensible aspects. An example
of the resulting hedging bands is shown in Figure 11.3. This was for the case
of a one-year option with volatility of 0.3, transaction costs of 2 percent,
zero interest and carry rates, and a risk aversion of one.

(cid:1)

As transaction costs decrease, the hedging bandwidth decreases. In-
deed as costs go to zero, the BSM delta is recovered.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

199

Call Hedging Bands

s
d
n
a
B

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

0.2

0.4

0.6

0.8

1

Call Delta

FIGURE 11.3 The Approximate Hedging Bands from the WW Asymptotic Method
as Functions of the BSM Delta

(cid:1)

(cid:1)

(cid:1)

(cid:1)

As risk aversion increases, the hedging bandwidth decreases as in the
full HN theory.
The method can also deal with transaction costs with different struc-
tures.

It also has some unfortunate aspects.

The asymmetry of long and short gamma positions that came out of
the full HN solution is lost. Only the magnitude of gamma is relevant to
the asymptotic solution.
The hedging band is now centered on the BSM delta, losing another
feature of the full HN solution.

It can be difﬁcult to estimate the parameters for this model. In par-
ticular, it can be difﬁcult in practice to distinguish between volatility and
transaction costs. To a trader these can look the same. They both make
the underlying more “whippy” and hedging more difﬁcult. However the im-
pact in these models (HN and WW) is very different. For an at-the-money
option, increasing the volatility will lower the gamma, which leads to a
tighter hedging band. But increasing the bid-ask spread (the proportional
transaction cost) leads to a wider hedging band. This is an important dif-
ference!

The discrepancy is caused by the fact that these models explicitly in-
corporate risk aversion. Volatility is a traded quantity and it provides both

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

200

OPTION TRADING

risk and reward. When volatility is high these models tell us to fear the
worst and hedge often. But the bid-ask spread is purely a cost. It has no
rewarding aspects. If the bid-ask spread is wide, the models tell us to avoid
hedging to avoid multiple “whipsaw losses.” The trader needs to consider
this and think carefully about what aspect of the market is really chang-
ing. Volatility is not the same as transaction costs at all. This can be seen
because even a perfect, frictionless market has volatility as a result of its
movement. Volatility and trading costs might look the same at ﬁrst glance
but they are fundamentally different.

The Double-Asymptotic Method of Zakamouline

The WW approximation is very useful. It is simple enough for a trader to
be able to remember its results for particular instances of interest. For ex-
ample, he might know that if he is long 1,000 MSFT gamma he wants to
hedge when he gets to a delta of more than 2,000, and if he is long 200
he will hedge at a delta of 700. However this model loses some of the ap-
pealing aspects of the full HN model. More crucially, numerical simulations
show that the approximation can signiﬁcantly underperform the full strat-
egy, that is, for a given level of transaction costs a portfolio hedged with
the WW model will experience more variance than one hedged according
to the HN model.

Valeri Zakamouline examined the stylized facts of the nature of the
utility based hedging strategies (essentially the bullet points above) and
proposed a functional form for a hedging strategy that preserved the most
important features. The hedging bands take the form

(cid:4) =

∂ V (σm)
∂ S

± (H1 + H0)

(11.11)

Immediately we can see that instead of being centered on the BSM
delta, it is based on the BSM delta evaluated at the modiﬁed volatility, σ m.

σ 2
m

= σ 2(1 − K)

(11.12)

H1 will be a gamma-dependent term, similar in effect to that in the
WW model. The exact numerical solution of the HN model shows that
even for very far out-of-the-money options (with practically no gamma),
the width of the hedging band does not go to zero. This feature is not cap-
tured by the WW model. This means that we need to introduce the H0 term.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

201

Zakamouline postulated the functional form of the solution and then used
numerical analysis to ﬁt the parameters. The results were

H0 =

λ
γ Sσ 2T

H1 = 1.12λ0.31T 0.05
(cid:3)

Kσ = −4.76

λ0.78
T 0.02

(cid:3)

exp (−rT)
σ

(cid:4)

0.25

(cid:3)

(cid:4)

0.5

|(cid:1)|
γ

exp (−rT)
σ

(cid:4)

0.25 (cid:1)

(cid:2)0.15

γ S 2 |(cid:1)|

(11.13)

(11.14)

(11.15)

An example of the resulting hedging bands is shown in Figures 11.4a
and b. These were for the case of a one-year option with volatility of 0.3,
transaction costs of 2 percent, zero interest and carry rates, and a risk aver-
sion of one.

As can be seen from Figures 11.4, Zakamouline’s method gives results
that look much closer to the HN result than those of WW. In particular, the
middle of the no-transaction region does not coincide with the BSM delta.
This comes about from using a modiﬁed hedging volatility.

Numerical simulations show that Zakamouline’s approximation clearly
dominates that of Whalley and Wilmott. By this we mean that for a given
level of risk, the strategy costs the least to implement.

A further consideration when choosing a hedging strategy is that not
all are equally easy to implement. The Hodges-Neuberger scheme is at one
extreme, in that it is the optimal solution but practically impossible to use.
The Zakamouline scheme is a better approximation to this ideal than is
the Wilmott-Whalley method, but it is also more difﬁcult to use in practice
as some trading software does not easily facilitate its implementation (in
particular the change in delta with respect to volatility is not calculated by
many off-the-shelf trading systems).

Static Hedging

Another complication is that an option position will often have a gamma
proﬁle that changes sign as a function of the underlying. This can result
in situations where we are better off not hedging in the underlying. For
example, consider a long butterﬂy.

Imagine that we managed to somehow enter this position for zero cost.
We are now in the fantastic situation of having a position that can only
make money because a butterﬂy can never become negative in value. But
dynamically hedging can ruin this situation. If the underlying ﬂuctuates be-
tween the wing strikes, we will always be short gamma. So if we hedge the
deltas that we accumulate, buying high and selling low, we can easily lose
money.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

OPTION TRADING

Long Call Hedging Bands

0.2

0.4

0.6

0.8

1

1.2

Call Delta

(a)

Short Call Hedging Bands

202

1.2

1

0.8

0.6

0.4

0.2

0

s
d
n
a
B

–0.2

0

s
d
n
a
B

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

0.2

0.4

0.6

0.8

1

Call Delta

(b)

FIGURE 11.4 The Approximate Hedging Bands from the Zakamouline Asymp-
totic Method as Functions of the BSM Delta

This example tells us two very important things. First, the dynamic
hedging strategy needs to take the global gamma proﬁle into account. Sec-
ond, if we can cheaply work into a static hedge with other options, this
is vastly preferable to dynamic hedging with the underlying. In practice
we aim to statically hedge as much as possible and dynamically hedge our
residual risk.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

203

There is a more important point that needs to be made here. As we
emphasize throughout this book, it is vital to ﬁgure out exactly what one
is trying to achieve at any point in the trading process. Speciﬁcally, what
is the point of hedging? Superﬁcially it is to remove exposure to the di-
rection of the underlying market. More generally it is to remove expo-
sure to risks we do not wish to accept while keeping exposure to those
we do. If we are market-making options, our edge comes from collect-
ing the bid-ask spread. To keep as much of this as possible, we should
hedge as much of our volatility exposure as we can by trading other options
(preferably by collecting the spread on these as well). However, if we are
attempting positional volatility arbitrage and explicitly set out to take a po-
sition on the spread between realized and implied volatilities, then we will
not want to remove volatility risk. Here that “risk” is actually our source
of edge.

THE P/L DISTRIBUTION OF HEDGED
OPTION POSITIONS

Now that we know how to hedge, we need to know what our proﬁt-
and-loss (P/L) distribution can be expected to look like. This is important
for two reasons.

(cid:1)

(cid:1)

We need to have an idea of the expected volatility of our proﬁt, so we
know how much leverage we can employ safely.
It is important to understand what “normal” looks like. Many traders
start to second-guess themselves and change their strategy because
they think they are trading a losing strategy, when in actual fact they
are just in a perfectly expected drawdown and their overall strategy is
still sound.

Our expected proﬁt is given by

P/L = Vega

(cid:1)

σimplied − σrealized

(cid:2)

(11.16)

This is true only on average. There are wide ﬂuctuations around this
amount. In this section we look at the causes and magnitude of these, so
we know exactly what we can expect as the results of our trades.

The central insight in the BSM argument is that an option can be repli-
cated by trading the underlying. Figure 11.5 shows the results of 100 simu-
lations, where we actually try to replicate this one-year option, where the

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

204

OPTION TRADING

50

100

150

200

50000

0

0

–50,000

–100,000

–150,000

–200,000

l

e
u
a
V
o

i
l

o
f
t
r
o
P
g
n
g
d
e
H

i

FIGURE 11.5 100 Realizations of the Hedging Strategy for the One-Year Option

Terminal Stock Price

underlying has a volatility of 30 percent, and we hedge once a day. As
we are long a call, the replicating portfolio should look like a short call
position.

So things are approximately what we expect. This indeed looks like
the payoff from a short call position struck at 100. But the replication is
not perfect. There is signiﬁcant dispersion around the true value. The dis-
persion is dependent on the ﬁnal underlying price, with the most variability
occurring when we expire near the strike.

The ﬁrst thing to note is that in this simulation (and indeed in real life)
we are not hedging continuously. Discrete hedging makes our nondirec-
tional strategy very path-dependent. Two sample paths with exactly the
same realized volatility can lead to different P/Ls. Consider an extreme ex-
ample where all the movement of the underlying is due to one jump. In the
ﬁrst path the jump happens on the ﬁrst day. In the second path the jump
happens right before expiration.

Path 1

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

Path 2

205

In each case the position P/L is the change in the call price minus the

change in the value of the hedge position.

P/L = C (T) − C (0) −

(cid:5)

(cid:4) (t) × (S (t) − S (t − 1))

(11.17)

But in this special case we only need to evaluate the delta immediately

before the jump. For the case of an at-the-money call

Case 1: (cid:4) >0.5
Case 2: (cid:4) = 0.5

So the difference in P/L in these two instances is

(cid:4) (P/L) = ((cid:4)1 − (cid:4)2) × (S (T) − S (0))

(11.18)

So if we are short this call, we do better in the ﬁrst instance because

we are long more stock as a hedge.

This is admittedly an extreme example but the general principle holds.

The timing of a move is very important to the proﬁtability of an option.

Let’s now look in more detail at the size and nature of this effect when
we have more realistic sample paths. Take a stock initially trading at $100.
Assume that rates, dividends, and the drift of the underlying are zero. Again
we buy one-year call options with a total vega of $1,000, at an implied
volatility of 30 percent and simulate 100 paths where the realized volatil-
ity over their lifetime is in fact 30 percent. Speciﬁcally, we use Geometric
Brownian Motion (GBM), so the stock path is given by

S (t + (cid:4)t) = S (t) exp

−

(cid:3)

(cid:4)

√

(cid:4)tε

(cid:4)t + σ

σ 2

2

(11.19)

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

OPTION TRADING

Frequency

206

18

16

14

12

10

8

6

4

2

s
n
o
i
t
a
v
r
e
s
b
O

f
o
e
g
a
t
n
e
c
r
e
P

0
–18,000

–14,000

–10,000

–6,000

–2,000

6,000

10,000

14,000

18,000

2,000
P/L

FIGURE 11.6 The P/L Distribution for $1,000 Vega of Initially At-the-Money Op-
tions When Hedged Once a Week

Where ε is drawn from a standard normal distribution with mean of
zero and standard deviation of one. In Figure 11.6 we hedge weekly. The
results are summarized in Table 11.2.
In Figure 11.7 we hedge daily.
From this crude experiment we can draw some tentative conclusions.

(cid:1)
(cid:1)
(cid:1)

The average P/L is roughly zero.
The distribution of the P/L is roughly normal looking.
The standard deviation is inversely proportional to the hedging fre-
quency; more speciﬁcally, it is approximately proportional to N −1/2
when N is the number of hedges (see Figure 11.8)

We previously state that “realized volatility over their lifetime is in
fact 30 percent.” This is not exactly true. The process that generated the
underlying price DID have a volatility of 30 percent. But we were only

TABLE 11.2 Summary Statistics for the Hedging Experiment

Hedge Frequency

<P/L>

Daily
Weekly

−107.19
−140.36

σ P/L

2615.2
5714.6

Kurtosis

Skew

4.05
3.66

0.25
0.16

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

207

Frequency

s
n
o
i
t
a
v
r
e
s
b
O

f
o
e
g
a
t
n
e
c
r
e
P

35

30

25

20

15

10

5

0

–18,000

–14,000

–10,000

–6,000

–2,000

2,000

6,000

10,000

14,000

18,000

P/L

FIGURE 11.7 The P/L Distribution for $1,000 Vega of Initially At-the-Money Op-
tions When Hedged Once a Day

12,000

10,000

/

L
P

f
o
n
o
i
t
a
i
v
e
D
d
r
a
d
n
a
t
S

8,000

6,000

4,000

2,000

0

0

50

100

150

200

250

300

Number of Hedges

FIGURE 11.8 The Distribution of the Hedging Error as a Function of the Number
of Rebalances

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

208

OPTION TRADING

observing the process at discrete intervals. This introduces sampling error.
From equation 7.7 we know that the sampling error is given by

σmeasured ≈ σ ±

σ
√

2N

(11.20)

So the volatility of the P/L as a function of the initial option value will

be approximated by

σP/L ≈ Vega

σ
√

2N

(11.21)

This argument is appealingly intuitive but is not really correct. The
actual relationship, which does not have as simple an interpretation, is
given by

σP/L ≈

(cid:6)

π

4

Vega

σ
√

N

(11.22)

The important point, is that a trader can be correct about his assess-
ment of realized volatility and still not make money. This is just the risk we
take for not hedging inﬁnitely often and running up an inﬁnite amount of
trading costs. This variability is unfortunate but we can always reduce it by
hedging more frequently. Note that this is when the underlying follows a
diffusive process. If there are jumps, we cannot alleviate the issue by hedg-
ing more often. In the real world there are simply some risks that cannot
be hedged away.

Choosing a Hedging Volatility

In the same way that traders often have ill-considered and incorrect hedg-
ing methods, they can also be confused about what volatility to hedge their
options at, and what the results of this choice are. Here we examine this.

The above analysis has assumed that we were hedging our options at
the true volatility. In practice this is unknown and we need to choose a
hedging volatility. There are two obvious candidates, σ forecast and σ implied.
A simple set of examples shows that the results of this choice are
again very path dependent. Consider the two underlying price paths shown
in Figure 11.9. These have exactly the same annualized volatility (23.44
percent) but in one case the price drifts higher and in the other case it
does not.

When the underlying is drifting and we are long gamma, our hedges are
going to be losers. We will be selling into a rising market. So we want to
hedge less often. If we use a higher volatility, we see a lower gamma, so we
hedge less.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

209

e
c
i
r
P

112

110

108

106

104

102

100

98

96

94

92

1

3

5

7

9

11
Time

13

15

17

19

21

FIGURE 11.9 Two Price Paths with Identical Volatility

Conversely, in a choppy, trendless market our hedges will be winners.
So we want to hedge more often. So if we use a lower volatility we can
“gain” more gamma. The situation is obviously opposite if we are short
options. Traders refer to this hedging trick as “letting their deltas run” if
they are long in a trending market, or “hedging defensively” if they are short
gamma in a trending market. This is summarized in the mnemonic table
below, Table 11.3.

This is good as far as it goes, but in general we will not know if a market
is trending until after the fact. As we state in Chapter 7, volatility is far more
predictable than direction. This is really why trading options can be so lu-
crative. So we need to more generally examine the problem of choosing
a hedging volatility. We assume we sell an option at an implied volatility,
σ i, and we then hedge at the realized volatility, σ r. Let’s examine how the
P/L of this position evolves through time as we hedge it. This is really just
the same argument we use in Chapter 4 when we derive BSM, but now we

TABLE 11.3

The Direction One Should Bias Volatility for
Diﬀerent Option Positions as a Function
of Market Direction

Position

Market

Hedging
Volatility Bias

Short gamma
Short gamma
Long gamma
Long gamma

Trending
Range Bound
Trending
Range Bound

Low
High
High
Low

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

210

OPTION TRADING

need to be very careful whether we are evaluating quantities at the implied
or realized volatilities.

Expression 4.28 gives the value of the hedged portfolio after the ﬁrst
time step. Note that we need to evaluate the option at σ i because we are
interested in the portfolio value as it is marked to market, but (cid:4) needs to
be evaluated at the realized volatility because that is how we have chosen
to hedge. This is the P/L that hits our accounts at the end of each day.

C(St+1, σ i) − C(St, σ i) − (cid:4) (σ r) (St+1 − St) − r (C (σ i) − (cid:4) (σ r) St)

(11.23)

However, we also know that we can evaluate the portfolio at the real-
ized volatility, σ r, and here the option will be valued “correctly” (by deﬁni-
tion) so that

C(St+1, σ r) − C(St, σ r) − (cid:4) (σ r) (St+1 − St) − r (C (σ r) − (cid:4) (σ r) St) = 0

(11.24)

So over one time step our marked to market proﬁt is

dC (σ i) − dC (σ r) + r (C (σ r) − (cid:4) (σ r) S) dt − r (C (σ i) − (cid:4) (σ r) S) dt

(11.25)

Now using the BSM expression we could also write this one step

proﬁt as

(cid:2)

σ 2
i

− σ 2
r

(cid:1)

1
2

S 2(cid:1) (σ i) dt + ((cid:4) (σ i) − (cid:4) (σ r)) ((µ − r) Sdt + σ SdX)

(11.26)

(cid:1)

(cid:1)

(cid:1)

Expression 11.25 tells us that we will make money if σ i > σ r (leaving
aside the issues associated with discrete rebalancing).
Equation 11.26 tells us that this proﬁt does not arrive smoothly. Equa-
tion 11.26 contains a random variable.
The way the proﬁt is realized depends on the drift term, µ.

Figure 11.10 shows ﬁve possible paths for the P/L evolution as a func-
tion of time for an option hedged at realized volatility. This was for the case
of a short position consisting of 1,000 vega of one-year, at-the-money calls,
sold at a volatility of 40 percent and hedged at the realized volatility of
30 percent until expiry. Drift, rates, and dividend yields were zero.

Traders should be familiar with this situation. These P/L swings essen-
tially are due to other people (the market) marking options against our
position. This is not a conspiracy theory. We traded the options because

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

211

/

L
P

12,000

10,000

8,000

6,000

4,000

2,000

0

–2,000

0

50

100

150

200

250

300

Time (Days)

FIGURE 11.10 Proﬁt as a Function of Time for a Short Position, Hedged at the
Realized Volatility

they were mispriced. They still are. We end up carrying the wrong amount
of stock against our position. We are hedged in our mind but not according
to the market.

Next we look at what happens when we hedge at the implied volatil-
ity. We go through the same analysis as above, but now all the relevant
variables are evaluated at the implied volatility. The one time step mark-to-
market proﬁt is given by

dC(σ i) − (cid:4)(σ i)dS + r(C(σ i) − (cid:4)(σ i)S)dt =

1
2

(σ 2
i

− σ 2

r )S 2(cid:1)(σ i)dt

(11.27)

(cid:1)

(cid:1)

(cid:1)

Equation 11.27 contains no stochastic terms. The proﬁt arrives deter-
ministically.
There are no issues with the options being “marked against us.” What-
ever they are marked at, we hedge accordingly.
This is a viable hedging method even if we do not know how to forecast
volatility very well! If we sell options because our only opinion is that
implied volatility is too high we can still make money.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

212

OPTION TRADING

If we take the present value of the one step proﬁt, then sum over all

time steps, we arrive at the total P/L for the position.

(cid:7)

(cid:2)

(cid:1)

1
2

σ 2
i

− σ 2
r

exp (−rt) S 2(cid:1) (σ i) dt

(11.28)

We can now see the path dependence effect that we observed in
the earlier example. Even if our option is initially struck at-the-money,
the drift in the underlying will take it away from there until the option’s
gamma is small and hence the potential proﬁt (equation 11.28) is small.
This makes sense. We are putting on a volatility bet. We get paid only if
we assume some volatility risk, and if an option is sufﬁciently far from the
at-the-money point we have no volatility exposure left. This is why traders
want to end up near the strike at expiration. The gamma is largest at that
point in time and space. If you are correct in your volatility assessment, you
make the most money there. This is also an argument for trading strangles
or strips instead of straddles. We want to have a volatility position over a
wide enough range of the underlying.

This path dependency is also a reason why different strikes should in-
deed trade at different implied volatilities. The path the underlying takes
has different effects on options of different strikes because their gamma

25,000

20,000

15,000

/

L
P

10,000

5,000

0

–5,000

0

50

100

150

200

250

300

Time (Days)

FIGURE 11.11 Proﬁt as a Function of Time for a Short Position Hedged at Implied
Volatility

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

Volatility Trading

213

proﬁle will be very different. Equation 11.28 tells us that the fair implied
volatility (the volatility that makes the P/L zero) is gamma dependent.

Figure 11.11 shows ﬁve possible paths for the P/L evolution as a func-
tion of time for an option hedged at implied volatility. This was for the case
of a short position consisting of 1,000 vega of one year, at-the-money calls,
sold at a volatility of 40 percent, and hedged at the implied volatility until
expiry. Drift, rates, and dividend yields were zero.

Figure 11.11 shows that hedging at the implied volatility gives a
“smoother” P/L, but the end result is far more variable than when we
hedge at realized volatility. Most traders ﬁnd this a far easier situation to
deal with.

Some other things to note are

(cid:1)

(cid:1)

Out-of-the-money option positions have far more variance than at-
the-money options.
We have less variance if we err on the high side when choosing a hedg-
ing volatility.

SUMMARY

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

Successful hedging removes the most risk for the least cost.
The Hodges-Neuberger formalism solves this problem in theory, but is
too cumbersome to use in practice.
The approximation of Zakamouline is a very good working solution
that retains most of the desirable features of the HN method.
The Whalley-Wilmott approximation is a good rough approximation
that can be implemented within many commercially available pricing
software solutions.
Dynamic hedging should not be relied upon. It must be combined with
static hedging using other options. Only this can offset the risks asso-
ciated with jumps.
Hedged option positions are very path dependent.
Correctly predicting realized volatility is no guarantee of being prof-
itable.
Hedging more frequently can reduce variance in P/L.
Hedging at realized volatility makes our ﬁnal P/L more certain but very
noisy.
Hedging at implied volatility smoothes the P/L but makes the ﬁnal
amount more uncertain.

P1: OTA
c11

JWBT294-Sinclair

May 5, 2010

11:20

Printer: Courier Westford, Westford, MA

214

