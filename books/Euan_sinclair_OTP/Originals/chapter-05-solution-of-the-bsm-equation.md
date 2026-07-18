P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

C H A P T E R 5

The Solution of
the Black-
Scholes-Merton
(BSM) Equation

I t is very important that traders understand how option prices and the

various greeks (derivatives of the option prices) behave. It is under-
standable if a trader cannot derive a pricing model, but all traders need
a thorough knowledge of how option values change in response to changes
in the inputs to the model. Here we give equations that describe various as-
pects of option behavior. We illustrate these results graphically and discuss
them. Then we can use our knowledge to look further at the theory of op-
tion trading that we introduce in Chapter 4 during our derivation of the
Black-Scholes-Merton (BSM) model.

Some of the discussion in this chapter might seem like overkill, and
indeed many successful traders only know the characteristics of the major
greeks: delta, gamma, theta, and vega. Normally this is all that is required
and focusing on the higher-order greeks is distracting. An analogy that I
heard recently might be useful. A good pilot normally ﬂies a plane by look-
ing out the window, and by watching and feeling the aircraft’s movement
and orientation. He rarely glances at the instruments. However, if he needs
to ﬂy through a cloud the visual method is useless and his spatial percep-
tion will fail. Now he needs to rely on the instruments and he needs to
understand what they do. This is not a good time to learn what an altimeter
does. Similarly, there will come a time in a trader’s career (possibly in a job
interview) when he needs to understand the more esoteric greeks and he
will not have the time to look them up.

Most options are American. Unfortunately there are no closed-form
solutions for American options, so in order to develop intuition we will ex-
amine the solution for European options. Obviously there are differences

63

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

64

OPTION TRADING

between the two expiration types but these are generally minor. Being able
to look at closed-form solutions more than makes up for the slight incon-
venience of having to make note of the occasional American wrinkle not
captured by the BSM model.

We can solve the generalized BSM model to get closed-form solutions

for European calls and puts.

c = S exp((b − r) t) N(d1) − X exp(−rt) N (d2)
p = −S exp((b − r) t) N(−d1) + X exp(−rt) N(−d2)

(5.1a)

(5.1b)

where

(cid:1)

(cid:1)

ln

ln

S
X

S
X

(cid:2)

(cid:1)

+

σ

+

(cid:2)

b +

√

(cid:1)

t

b −

√

t

σ

(cid:2)

(cid:2)

t

t

σ 2

2

σ 2

2

d1 =

d2 =

= d1 − σ

√

t,

(5.2a)

(5.2b)

b is a generalized cost of carry parameter.
b = r gives the Black-Scholes stock option model
b = 0 gives the Black futures option model
b = r − q, where q is a dividend yield, allows us to price options on
stock indices where we can approximate the dividend stream by a
continuous yield. It also allows us to adjust the effective interest
rate for stocks that are hard to borrow.

And N(x) is the cumulative normal distribution function,

N (x) =

1
√
2π

x(cid:3)

(cid:1)

exp

−

z = −∞

(cid:2)

dz

z2
2

(5.3)

The relationship between the call value and the underlying is shown in

Figure 5.1. We also plot the intrinsic value.

The relationship between the put value and the underlying is shown in

Figure 5.2. We also plot the intrinsic value.

These ﬁgures show that another way to think of the BSM equation
is that it is a way to smoothly interpolate between the values the option
takes when deep in-the-money, the intrinsic value, and when far out-of-the-
money, zero.

Equation 5.1 can also be read in a way that gives more intuition. A call
is made up of N(d1) units of the (appropriately discounted) underlying and
N(d2) units of cash. Similarly a put is made up of N(−d1) short units of the

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

65

60

50

40

30

20

10

0

e
u
a
V

l

l
l

a
C

–10

40

60

80

100
Spot Price

120

140

160

FIGURE 5.1 Call Value as a Function of the Underlying Price

This is for a 100-day option. The strike is 100, interest rates and dividend yield are
zero, and volatility is 30 percent.

(appropriately discounted) underlying and a short position of N(−d2) units
of cash.

The relationship between an at-the-money call option and time to ex-

piration is shown in Figure 5.3.

The relationship between an at-the-money put option and time to expi-

ration is shown in Figure 5.4.

60

50

40

30

20

10

e
u
l
a
V

t
u
P

0

40

60

80

100

120

140

160

Spot Price

FIGURE 5.2 Put Value as a Function of the Underlying Price

This is for a 100-day option. The strike is 100, interest rates and dividend yield are
zero, and volatility is 30 percent.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

66

OPTION TRADING

l

e
u
a
V

t
u
P
M
T
A

14

12

10

8

6

4

2

0

0

50

100

150

200

250

300

350

400

Time (days)

FIGURE 5.3 At-the-Money (ATM) Call as a Function of Time until Expiry

The strike is 100, interest rates and dividend yield are zero, and volatility is
30 percent.

As we can see, Figures 5.3 and 5.4 are identical: when the effects of
rates are ignored, the time evolution of at-the-money puts and calls is
the same.

A rough approximation for the value of at-the-money options is

c ≈ 0.4S exp((b − r) t) σ
p ≈ 0.4S exp((b − r) t) σ

√
t
√
t

(5.4a)

(5.4b)

given by

e
u
l
a
V

t
u
P
M
T
A

14

12

10

8

6

4

2

0

0

50

100

150

200

250

300

350

400

Time (days)

FIGURE 5.4 At-the-Money (ATM) Put as a Function of Time until Expiry

The strike is 100, interest rates and dividend yield are zero, and volatility is
30 percent.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

67

This approximation is easy enough for a trader to estimate in his head.
For example, if carry and the interest rate are both zero, this approximation
says that the value of a one-year option with volatility at 30 percent is about
12 percent of the value of the underlying. The true value is 11.92 percent.

DELTA

Delta is the partial derivative of the option price with respect to the un-
derlying. It is also our hedge ratio. If the options are priced using the BSM
model, the call delta is given by the expression

(cid:3)c =

∂c
∂ S

= exp((b − r) t) N (d1)

(5.5a)

This is always positive.
And the put delta is

(cid:3) p =

∂ p
∂ S

= − exp((b − r) t) N (−d1)

(5.5b)

This is always negative.
We can approximate the derivative in the deﬁnition of delta by a differ-

ence to get the approximation,

(cid:3) =

∂c
∂ S

≈

c (S2) − c (S1)
S2 − S1

(5.6)

This is the slope of the tangent in the graph that shows the option price
as a function of the underlying (Figure 5.1). This is illustrated in Figure 5.5.
The relationship between a call delta and the underlying is shown in

Figure 5.6.

The relationship between a put delta and the underlying is shown in

Figure 5.7.

These ﬁgures show that the magnitude of the put delta is large when
the call delta is small and vice versa. This follows naturally from put-call
parity. If we start with the standard form of the put-call parity equation,

c − p = S exp((b − r) t) − X exp(−rt)

(5.7)

and take the partial derivative with respect to the underlying, we get

(cid:3)c − (cid:3) p = exp((b − r) t)

(5.8)

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

68

e
u
l
a
V

l
l
a
C

60

50

40

30

20

10

0

–10

40

OPTION TRADING

60

80

100
Spot Price

120

140

160

FIGURE 5.5 Call Value as a Function of the Underlying Price

Also plotted is the tangent representing the delta of the at-the-money option.

So for the special case of nondividend paying stocks we have the rela-

tionship (where b = r),

(cid:3)c − (cid:3) p = 1

(5.9)

This is a very useful approximation in the general case (even for Amer-

ican options).

The relationship between an at-the-money call delta and time to expi-

ration is shown in Figure 5.8.

a
t
l
e
D

l
l
a
C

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

40

60

80

100

120

140

160

Spot Price

FIGURE 5.6 Call Delta as a Function of the Underlying Price

This is for a 100-day option. The strike is 100, interest rates and dividend yield are
zero, and volatility is 30 percent.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

69

a
t
l
e
D

t
u
P

0

–0.1

–0.2

–0.3

–0.4

–0.5

–0.6

–0.7

–0.8

–0.9

–1

40

60

80

100
Spot Price

120

140

160

FIGURE 5.7 Put Delta as a Function of the Underlying Price

Parameters are the same as those for Figure 5.6.

Time has a different effect on put deltas. This should be apparent from
the delta form of the put-call parity relationship (equation 5.8). The rela-
tionship between an at-the-money call put delta and time to expiration is
shown in Figure 5.9.

So at the limit of inﬁnite time (or volatility), the call delta will tend
toward one and the put delta will tend toward zero. This asymmetry is due
to the fact that at high volatility, the stock price is expected to move much
higher, but it is bounded on the downside by zero.

a
t
l
e
D

l
l
a
C
M
T
A

0.57

0.56

0.55

0.54

0.53

0.52

0.51

0.5

0

50

100

150

200

250

300

350

400

Time (days)

FIGURE 5.8 At-the-Money (ATM) Call Delta as a Function of Time until Expiry

Parameters are the same as those for Figure 5.6.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

70

–0.43

–0.44

–0.45

–0.46

–0.47

–0.48

–0.49

a
t
l
e
D

t
u
P
M
T
A

–0.5

0

OPTION TRADING

50

100

150

200

250

300

350

400

Time (days)

FIGURE 5.9 At-the-Money (ATM) Put Delta as a Function of Time until Expiry

Parameters are the same as those for Figure 5.6.

If we ignore the effects of interest rates, volatility and the square root
of time always appear in the same places in the BSM world. Volatility needs
time in which to act, so extending (the square root of) time is the same as
raising volatility. So the effect of volatility changes is also to raise the delta
of a call.

Because the underlying typically moves around much faster than im-
plied volatility or rates, delta is generally the greek that we need to stay
most concerned about. We saw in the BSM derivation, that the delta is the
amount of the underlying that makes us hedged. A trader needs to con-
stantly monitor the delta of his position and make adjustments to avoid
becoming unhedged. This is the basis of volatility trading.

Sometimes traders think of the delta as a probability, speciﬁcally that
a call delta is the probability that the call expires in the money (in this in-
terpretation the delta of a put is the negative of the probability that the
option expires in the money). This interpretation is incorrect. Mathemati-
cally speaking, delta behaves like a probability, but it does not have such a
clean ﬁnancial interpretation.

In fact, N(d2) is the probability that the option expires in the money in
the risk-neutral world. The probability that a call option will be exercised
is the probability that S (at expiry) > X, and this is the same probability
that ln S (at expiry) > ln X. This is N(d2).

What does this say about probabilities in the real world? Not much. A
higher delta call will have a greater chance of expiring in the money than
one with a lower delta, but the actual numbers do not tell us anything.
Clearly in the real world the probability of exercise involves the drift of the

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

71

underlying, which does not appear at all in the BSM equation (we could
replace the risk-neutral drift with the actual drift and use this to calculate
a “real” N(d2), but this is highly unlikely to be correct. If we were this good
at calculating expected drifts, we would ﬁnd easier ways to make money
than trading options).

Given that N(d2) is the probability of ﬁnishing in the money in a risk-

neutral world, can we say anything interesting or useful about delta?

As we have seen, the BSM equation for a call is

c = S exp((b − r) t) N(d1) − X exp(−rt) N(d2)

(5.10)

Let’s ignore the discounting factors to make the following imprecise argu-
ment a little easier to follow. If delta was the same as N (d2) we could write
this as

c = probability of exercise × (S − X)

(5.11)

But this could clearly lead to negative option values, which, as we see
in Chapter 3, cannot happen. The only way around this is to insist that
N(d1) > N(d2). In this last equation we have assumed that all the uncer-
tainty is in the probability of exercise, and that we know exactly what we
will get at that time. This is true for binary options but not in general. Gen-
erally we are uncertain about both whether we get anything and what we
will get. N(d2) reﬂects the ﬁrst uncertainty and N(d1) reﬂects the second.
The upper limit for the value of delta can also be a source of confusion.
For a call option, as volatility or time becomes larger, the delta approaches
one as the call option takes on the characteristics of the underlying (in the
limit of inﬁnite volatility all calls will be in the money). However for a put
option the delta will approach zero as the put takes on the characteristics
of the strike, which is ﬁxed.

The at-the-money approximation for option values given by equations
6.4, imply an approximation for at-the-money deltas as well. We differenti-
ate these equations to get

(cid:3)c ≈ exp((b − r) t)

(cid:3) p ≈ exp((b − r) t)

(cid:4)

(cid:4)

√
t

(cid:5)

(cid:5)

0.5 + 0.2σ
√

0.2σ

t − 0.5

(5.12a)

(5.12b)

Revisiting the example of a one-year option with volatility of 30 per-
cent, equation 5.12a gives a call delta of 0.56 and 5.12b gives a put delta of
−0.44. The true values are 0.5596 and 0.44032 respectively.

An even rougher approximation for the delta of at-the-money options,

is that the call has a delta of 0.5 and the put has a delta of −0.5.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

72

GAMMA

OPTION TRADING

Gamma is the partial derivative of the delta with respect to the underlying.
If the options are priced using the BSM model, the call gamma is given by
the expression

(cid:5)c =

∂(cid:3)c
∂ S

=

This is always positive.
And the put gamma is

exp((b − r) t) n(d1)
√

Sσ

t

(5.13a)

(cid:5) p =

∂(cid:3) p
∂ S

=

exp((b − r) t) n(d1)
√

Sσ

t

= (cid:5)c

(5.13b)

The relationship between gamma and the underlying is shown in

Figure 5.10.

Gamma is high for at-the-money options and is roughly normally dis-
tributed. The reason it is not symmetric with respect to the at-the-money
price is that it is scaled by the underlying price, S. Gamma is the change in
delta for a given absolute move in the underlying. This deﬁnition can cause
a few counterintuitive results.

First, traders often think that gamma is highest for at-the-money op-
tions. This is a workable approximation for short times (or low volatilities)
but the maximum is actually at

(cid:1)

(cid:1)

S(cid:5) max = X exp

−

b +

(cid:2)

(cid:2)

t

3σ 2
2

(5.14)

In the example shown in Figure 5.10, this tells us that gamma is maxi-
mized when the underlying is 96.37. This effect can become very problem-
atic when either time until expiry or volatility is large and we are looking
at the gamma of a far out-of-the-money option. In this case, the peak of the
gamma distribution gets pulled closer to zero. This is shown in Figure 5.11.
For these parameters the gamma is maximized at an underlying price

of 2.48.

But note that if the underlying were at 2.48, the gamma number would
overstate our risk. This is because gamma measures the change in delta due

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

73

0.03

0.025

0.02

0.015

0.01

0.005

a
m
m
a
G

0

40

60

80

100

120

140

160

Spot Price

FIGURE 5.10 Gamma as a Function of the Underlying Price

Parameters are the same as those for Figure 5.6.

to an absolute (i.e., dollar) move in the underlying. If the underlying were
at 2.48, a one-dollar move would correspond to a 40 percent change. This
is clearly a very different magnitude event than a one-dollar change if the
underlying was 100. To avoid this issue we can deﬁne a relative gamma by

(cid:5)r = S(cid:5) =

exp((b − r) t) n(d1)
√
t

σ

(5.15)

0.03

0.025

0.02

0.015

0.01

0.005

a
m
m
a
G

0

0

20

40

60

80

100

120

Spot Price

FIGURE 5.11 Gamma as a Function of the Underlying Price

This is for a 10,000-day option. Strike is 100, interest rates and dividend yields are
zero and volatility is 30 percent.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

74

a
m
m
a
G

0.012

0.01

0.008

0.006

0.004

0.002

0

0

OPTION TRADING

50

100

150

200

250

300

350

400

Time (days)

FIGURE 5.12 Gamma as a Function of Time until Expiry for an Out-of-the-Money
Option

This is for an 80 strike put when the underlying is 100. Interest rates and dividend
yield are zero and volatility is 30 percent.

This could also be more useful for comparing gamma numbers across
different stocks. Otherwise the stock with the higher underlying will al-
ways appear to have less gamma than an otherwise identical stock with a
smaller underlying.

Options are nonlinear instruments: their payoff function is not a
straight line. As gamma is the rate of change of delta, it is also a measure of
this nonlinearity. It can be thought of as a measure of an option’s option-
ality. This interpretation can guide us when we think about what happens
to gamma as we approach expiration. If an option is far out of the money,
close to expiry it is worthless and is likely to remain worthless. Its delta
is zero and is likely to remain so. This means gamma is zero. If an option
is deep in the money close to expiry it will behave like the underlying. Its
delta is approximately one and is likely to remain so. This means gamma
is zero. However, if an option is at-the-money, its delta will be changing
rapidly between zero and one as we cross the strike. This means the gamma
of an at-the-money option will become very large as we approach expiry.
This is shown below in Figures 5.12 and 5.13.

Gamma Scalping or Gamma Trading

Gamma is important because it tells us how our delta changes in response
to moves in the underlying. The fact that the delta changes means that
we have to periodically adjust our hedge. This leads to the idea of gamma
scalping.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

75

0.12

0.1

0.08

0.06

0.04

0.02

a
m
m
a
G

0

0

50

100

150

200

250

300

350

400

Time (days)

FIGURE 5.13 Gamma as a Function of Time until Expiry for an At-the-Money
Option

This is for a 100 strike put when the underlying is 100. Interest rates and dividend
yield are zero and volatility is 30 percent.

Example Let’s assume we have bought 1,000 of the at-the-money call op-
tions that we have been discussing here. These are the 100 strike, 100-day
calls when interest and carry rates are zero and the volatility is 30 percent.
These cost $6.53. Let’s assume that these are standard U.S. equity options,
so each option contract is on 100 shares. The delta of these options is 0.531.
So our hedge is to sell short 0.531 × 1,000 × 100 = 53,100 shares.

Now the underlying rallies to $105. At this level our delta is 0.651, so
to achieve delta neutrality we need to sell an additional 12,000 shares (so
our total short share position is equal to 65,100). With an underlying price
of $105 our calls are now worth $9.22. So our total proﬁt is given by

Option P/L + Stock P/L = 1,000 × 100 × ($9.22 − $6.53)

+ 53,100 × ($100 − $105) = $3,500

The fact that we made a proﬁt has nothing to do with the fact that
we were long calls and the market went up. A similar result would have
occurred had the market declined. To see this, let’s assume that the market
declined by 5 percent instead. Against an underlying price of $95, our calls
would only be worth $3.92, so our proﬁt would be

Option P/L + Stock P/L = 1,000 × 100 × ($3.92 − $6.53)

+ 53,100 × ($100 − $95) = $4,500

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

76

(cid:1)
(cid:1)

OPTION TRADING

So we make money in either case. The two obvious questions are

Why do we make money on a hedged position?
Why do we make a different amount, for equal sized up and down
moves?

The reason we make money is that while our position started off
hedged, the effect of gamma caused it to become unhedged and, no matter
which way the underlying market moved, we were not carrying a sufﬁcient
amount of stock. If we recall the interpretation of delta as the tangent of
the call value (Figure 5.5), then it is obvious that this value changes as the
underlying moves.

The reason we make more money on a down move, is because gamma
is greater below the strike. The delta of the options thus changes by more.
As this delta change works in our favor, a bigger change is even better.

(cid:1)

If we are long gamma, underlying moves make us money.

So why isn’t everyone long gamma (by owning options) all the time?
We actually addressed this in our derivation of the BSM equation but it
may not have been apparent at that time. The reason is that gamma has a
cost associated with it, theta.

THETA

Theta is the negative of the partial derivative of the option value with re-
spect to time. If the options are priced using the BSM model, the call theta
is given by the expression

θc = −

= −

∂c
∂t

Sσ exp((b − r) t) n(d1)
√
t
2
− r X exp(−rt) N (d2)

And the put theta is

θ p = −

= −

∂ p
∂t

Sσ exp((b − r) t) n(d1)
√
t
2
+ r X exp(−rt) N (−d2)

− S (b − r) exp((b − r) t) N (d1)

(5.16a)

+ S (b − r) exp((b − r) t) N (−d1)

(5.16b)

Theta is usually normalized so that it represents the amount of change
in the option value over a day. To do this we would divide the raw theta
by 365.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

77

a
t
e
h
T

0

–0.005

–0.01

–0.015

–0.02

–0.025

–0.03

–0.035

40

60

80

100

120

140

160

Spot Price

FIGURE 5.14 Call Theta as a Function of the Underlying Price

Parameters are the same as those for Figure 5.6.

The relationship between call theta and the underlying is shown in Fig-

ure 5.14.

This function has its shape because at-the-money options have greater
volatility value than any others, but by expiry no options will have any
volatility value. For these two statements to be consistent the at-the-money
options need to decay faster than those in the wings.

Theta obtains a minimum value just above the at-the-money strike. For

stock options, where the cost of carry is equal to the interest rate

(cid:1)(cid:1)

Stheta max = X exp

r +

(cid:2)

(cid:2)

t

3σ 2
2

(5.17)

The situation is more complex in general and will be further compli-

cated in the presence of an implied volatility curve.

The expressions for theta each consist of three terms. The meaning of
the second and third terms becomes clearer if we again consider put-call
parity. Either by directly differentiating equation 5.7 with respect to time
or by subtracting equation 5.16b from equation 5.16a we ﬁnd

θc − θ p = (b − r) S exp((b − r) t) + r X exp(−rt)

(5.18)

We know that a long call, short put position has no volatility expo-
sure, but this shows it does have time dependency. The time dependency

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

78

OPTION TRADING

is purely carry. The ﬁrst term is the carry on the underlying. The second
term is the carry on the strike value.

Now we can see that the second and third terms of equations 5.16 just
allocate this carry to the call and put proportionally according to their delta
(the second term) and the probability of ﬁnishing in the money (the third
term).

Generally traders think of their theta as representing the amount of
money that their position bleeds each day. This is not what theta is. It
means no more and no less than “the partial derivative of the option price
with respect to time.” However, we can remove the two carry related terms
and the discounting factor from theta to create a new Greek more in line
with what traders are looking for. This has various names, including modi-
ﬁed theta, decay, volatility theta, and driftless theta.

θ c = θ p = −

Sσ n(d1)
√
t
2

This has a minimum value at

Stheta max = X exp

(cid:1)(cid:1)

σ 2

2

(cid:2)

(cid:2)

− b

t

(5.19)

(5.20)

If we also ignore the carry terms in gamma we can write down a useful

relationship between this volatility gamma and volatility theta

(cid:5) = −

2θ
S 2σ 2

(5.21)

This speciﬁcally shows us that if we want the beneﬁts of owning op-
tions (being long gamma) we pay for it (in the form of the decay from
theta).

The Concept of the Breakeven

The “breakeven” is the amount that the underlying needs to move for us to
have a P/L of zero. For static option positions, this is a trivial calculation.
We will examine a number of examples in Chapter 6.

The concept is also useful when examining the sort of delta-hedged
volatility positions that will typically concern a professional option trader.
These traders must always know how much the underlying needs to move
in any given time interval for their positions to breakeven.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

79

If our position is delta-hedged and volatility is unchanged there are
two Greeks that dominate our P/L (at least for smallish moves). This can
be directly seen from the BSM equation.

1
2

σ 2 S 2(cid:5) + θ + r(C − (cid:3)St) = 0

(5.22)

So for a hedged position

1
2

σ 2 S 2(cid:5) + θ = 0

Or in the version from earlier in our derivation of the BSM

1
2

((cid:3)S )2 (cid:5) + θ = 0

(5.23)

(5.24)

The effects of theta and gamma cancel each other. If we are calcu-
lating the price of an option the BSM equation needs to hold on average.
We do not expect this relationship to hold perfectly on any particular day.
Nonetheless this equation describes the underlying movement required to
make exactly zero proﬁt.

Our daily P/L can be expressed as

P/L = Gamma P/L + Theta P/L + other effects

Recall from our derivation of the BSM equation that

Gamma P/L =

1
2

(cid:5) ((cid:3)S)2

So, ignoring the other effects, we have

P/L =

1
2

(cid:5) ((cid:3)S)2 + θ ((cid:3)t)

(5.25)

(5.26)

where (cid:3)t is the time step that we are concerned about, generally a day.
Using the relationship between gamma and theta (equation 5.24) we can
write

(cid:6)

(cid:5)

(cid:5)S2

P/L =

=

1
2

1
2

((cid:3)S)2 − σ 2
(cid:8)(cid:1)

(cid:2)
2

(cid:3)S
S

implied S 2 ((cid:3)t)

(cid:7)

(cid:9)

− σ 2

implied ((cid:3)t)

(5.27)

(5.28)

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

80

OPTION TRADING

So to breakeven, we need the squared daily return to equal the daily

implied variance. Or

(cid:10)
(cid:10)
(cid:10)
(cid:10)

(cid:3)S
S

(cid:10)
(cid:10)
(cid:10)
(cid:10) = σ

implied

√

(cid:3)t

(5.29)

VEGA

Vega is the partial derivative of the option value with respect to implied
volatility. If the options are priced using the BSM model, the call vega is
given by the expression

Vegac

=

∂c
∂σ

= S exp((b − r) t) n(d1)

√

t

(5.30)

This is the same as the put vega.
This is slightly different in character from the greeks discussed so far.
They were derivatives with respect to variables. Vega involves taking the
derivative with respect to a parameter. If the BSM formalism was actually
correct, the implied volatility would be constant and this Greek could not
even be deﬁned. However in practice, vega is a very important risk number
for a trader.

Vega is typically scaled so that it represents the dollar change in option
value for a one-point change in implied volatility. This involves dividing
the raw vega by 100. The relationship between vega and the underlying is
shown in Figure 5.15.

Vega reaches a maximum at

(cid:1)(cid:1)

SVega max = X exp

−b +

(cid:2)

(cid:2)

t

σ 2

2

(5.31)

Vega is closely related to gamma. This relationship forms the basis of
volatility trading and will be revisited in detail in Chapter 11. The relation-
ship is

Vega = (cid:5)σ S 2t

(5.32)

As vega measures sensitivity to volatility, and volatility requires time to
manifest itself, vega increases as a function of time. This is shown below
in Figure 5.16.

Contrast this with the time evolution of gamma for an at-the-money op-
tion shown in Figure 5.13. We see that long-dated options are more sensi-
tive to vega, and short-dated options are more sensitive to gamma. Because

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

81

(cid:1)

a
g
e
V
d
e
a
c
S

l

0.25

0.2

0.15

0.1

0.05

0

40

60

80

100

120

140

160

Spot(cid:1)Price

FIGURE 5.15 Vega as a Function of the Underlying Price

Parameters are the same as those for Figure 5.6.

of this, traders will often say they are “buying gamma” if they buy short-
dated options and “buying vega” if they are buying long-dated options.

A problem with vega is that all implied volatilities do not move by the
same amount. In particular, longer-dated options will have signiﬁcantly less
volatile implied volatilities than shorter-dated options. So it does not really
make sense to simply add the vegas. A given dollar amount of vega is far

0.45

0.4

0.35

0.3

0.25

0.2

0.15

0.1

0.05

a
g
e
V
d
e
l
a
c
S

0

0

50

100

150

200

250

300

350

400

Time (days)

FIGURE 5.16 Vega as a Function of Time until Expiry for an At-the-Money Option

This is for a 100 strike option when the underlying is 100. Interest rates and dividend
yield are zero and volatility is 30 percent.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

82

OPTION TRADING

more risky if the volatility is expected to be very changeable than if it is
expected to be very stable. To address this, vega is often weighted. There
are two common methods of doing this.

(cid:1)

(cid:1)

Use a theoretical weighting based on the time until expiration. We
choose a base expiration, often the second or third expiration, then
multiply the other vegas by the factor

(cid:11)

Tbase
Ti

wi =

So exposure in a six-month option will be weighted by a factor of

0.71 relative to a three month option.
Use an empirical weighting, based on the observed volatility of implied
volatilities. This could be a better solution but it requires more gather-
ing of data and updating of estimates. It also assumes that the mea-
sured weights have sufﬁciently low sampling error and are relatively
persistent.

I would probably choose the ﬁrst approach in most circumstances.

Rho

Rho is the partial derivative of the option value with respect to the interest
rate. If the options are priced using the BSM model, the call rho is given by
the expression

ρc =

∂c
∂r

= t X exp(−rt) N (d2)

(5.33a)

And the put rho is given by

ρ p =

∂ p
∂r

= −t X exp(−rt) N (−d2)

(5.33b)

Rho is typically scaled so that it represents the dollar change in option
value for a one-point change in the interest rate. This involves dividing the
raw rho by 100.

The relationship between call rho and the underlying is shown in

Figure 5.17.

As we can see, the magnitude of rho is greater for in-the-money op-
tions. This is because these options have more premium, so the change in
discounting factor is affecting a larger amount.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

83

0.3

0.25

0.2

0.15

0.1

0.05

o
h
R

l
l

a
C

0

40

60

80

100
Spot Price

120

140

160

FIGURE 5.17 Call Rho as a Function of the Underlying Price

Parameters are the same as those for Figure 5.6.

In the case of futures options, where the cost of carry on the underlying

is zero, rho is given by

ρc = −tc
ρ p = −tp

(5.34a)

(5.34b)

Carry Rho

Carry rho is the partial derivative of the option value with respect to the
carry cost. If the options are priced using the BSM model, the call carry
rho is given by the expression

ρc =

∂c
∂b

= tS exp((b − r) t) N (d1)

(5.35a)

And the put carry rho is given by

ρ p =

∂ p
∂b

= −tS exp((b − r) t) N (−d1)

(5.35b)

Interest rates are relatively easy to estimate, as there is a liquid market
in rates and we can price the options using the appropriate part of the yield
curve. Ideally, this is the yield of the zero-coupon government bond with
the same maturity as the option.

Carry rates are not as easy to estimate. Generally the most impor-
tant element is the dividend yield. This generally is not a traded quantity

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

84

OPTION TRADING

(dividend swaps sometimes exist, but not in most products, and even when
they do exist are relatively illiquid). Normally, we estimate future dividends
by simply assuming that they will be the same as they have been in the past.
Sometimes stock analysts can give further guidance.

Another situation in which traders have to be aware of carry rates is
when they need to short stock to hedge their position. A central assump-
tion of the BSM model is that shorting is possible. It generally is, but there
is usually a cost associated with it. That is, we cannot short the stock and
collect interest on the proceeds of the sale without paying the holder from
whom we have borrowed. This process is the basis of the “repo” market.
“Repo” is an abbreviation of “repurchase agreement.” The stock holder
agrees to sell the stock with the agreement to buy it back in the future
at a speciﬁed price. This price will be larger than the original selling price
and deﬁnes the repo rate by

r =

S f
Si

− 1

where Sf and Si are the ﬁnal and initial stock prices respectively.

Normally the cost to borrow a stock would be around 10 basis points
(0.1 percent), but in certain situations where a stock is heavily shorted the
cost can be much greater. In these circumstances the stock is said to be
“hard to borrow.” During the Internet bubble, many stocks had a very low
free ﬂoat and it was difﬁcult to ﬁnd stock to borrow. The repo rate was
often over 20 percent in these cases.

Repo rates have the same effect on forward prices as dividend yields.
A high repo rate lowers the forward. A repo rate is identical to a dividend
yield for a stockholder. It is a payment he receives for owning the stock,
that the forward holder does not receive. So option traders need to adjust
the carry cost in their models to reﬂect this.

Second-Order Greeks

We have emphasized in our discussion of each greek that they are not con-
stant. Some of these changes are important. It should become second na-
ture to a trader to know how gamma changes with respect to the strike
and underlying for instance. However, it will not be necessary to discuss
all of the higher order derivatives. For example, I have never had the need
to think about my positions’ derivative of vega with respect to interest rate.
So here I am only going to discuss in detail the few higher order greeks that
are essential, noting that we have already discussed how delta, gamma,
vega, and theta depend on spot price and time.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

85

l

V
e
d
D

0.012

0.01

0.008

0.006

0.004

0.002

0

–0.002

–0.004

–0.006

–0.008

40

60

80

100

120

140

160

Spot Price

FIGURE 5.18 DdelV as a Function of the Underlying Price

Parameters are the same as those for Figure 5.6.

DdelV This is the sensitivity of an options delta with respect to a change
of volatility. It is given by

∂ 2c
∂σ ∂ S

= −

exp((b − r) t) d2n(d1)
σ

(5.36)

It is normally expressed as the change for a one-point move in volatil-
ity. Because we can reverse the order that we take the derivatives, this is
identical to the derivative of vega with respect to the underlying price. As
vega is the same for calls and puts, so is DdelV. This is shown in Figure 5.18
as a function of the underlying price.

This greek often causes traders to pick up delta positions if they do
not correctly account for the correlation between the direction of the un-
derlying and the implied volatility. For example, assume a trader has a po-
sition in some 30-delta calls on an equity index. As the underlying rallies,
we expect the options gamma to cause the delta to rise. But as we rally the
implied volatility drops (this is a very strong tendency in equity indices).
Lower volatility means that the DdelV reduces the option delta (informally
we can also think of the situation as saying a lower volatility means these
options have a lower chance of expiring in the money and hence a lower
delta). Sometimes this effect is so pronounced that the option delta can
actually be reduced.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

OPTION TRADING

86

l

T
e
d
D

0.0015

0.001

0.0005

0

0.0005

–0.001

–0.0015

–0.002

40

60

80

100

120

140

160

Spot Price

FIGURE 5.19 DdelT for Calls as a Function of the Underlying Price

Parameters are the same as those for Figure 5.6.

DdelT This is the sensitivity of an options delta with respect to a change
of time. It is mathematically equivalent to the derivative of theta with
respect to the underlying. It is given by

∂ 2c
∂t∂ S

∂ 2 p
∂t∂ S

= − exp((b − r) t)

(cid:12)

n(d1)
(cid:1)

= exp((b − r) t)

n(d1)

(cid:12)

(cid:1)

d2
2t
(cid:2)

(cid:2)

(cid:13)

+ (b − r) N (d1)
(cid:13)

(5.37a)

− (b − r) N (−d1)

(5.37b)

b
√
t

σ

−

b
√
t

σ

−

d2
2t

It is normally expressed as the change for a one-day move in time. This

is shown above in Figure 5.19 as a function of the underlying price.

As time passes, the optionality of the option becomes less important.
Out-of-the-money options see their delta go to zero and in-the-money op-
tions see their delta approach that of an equivalent position in the underly-
ing, so call deltas approach one and put deltas approach negative one.

This gets a special mention even though we discussed it in the section
on delta, because it is one of the few higher order greeks whose numerical
value a trader must know. If an option has a 0.30 delta but has a DdelT of
0.03 then tomorrow its delta will be 0.33. If a trader does not account for
this, there is a good chance that when he arrives the next day he will be
unhedged. Obviously other things will also have happened. The underlying
will also have moved, so gamma would also have changed the options delta.
However, time is the one deterministic change we have to deal with, so
becoming unhedged purely due to the passing of time is ridiculous.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

The Solution of the Black-Scholes-Merton (BSM) Equation

87

0.009

0.008

0.007

0.006

0.005

0.004

0.003

0.002

0.001

a
h
p
A

l

0

40

60

80

100

120

140

160

180

200

Spot Price

FIGURE 5.20 Alpha as a Function of the Underlying Price

Parameters are the same as those for Figure 5.6.

Alpha This is the sensitivity of an options vega with respect to a change
of volatility. It is given by

∂ 2c
∂σ 2

= S exp((b − r) t) n(d1)

(cid:2)

(cid:1)

√
t

d1d2
σ

= V ega

(cid:2)

(cid:1)

d1d2
σ

(5.38)

This is the same for puts.
It is normally expressed as the change for a one volatility point move.
This is an exceptionally important quantity. The effects of movement in the
underlying are easy to see as the trader normally spends a considerable
amount of time examining risk slides that are designed expressly for this
purpose If we are not careful the effect of volatility changes can sneak up
on us.

The relationship between Alpha and the underlying is shown in

Figure 5.20.

For at-the-money options this is very slightly negative. That is, the vega
of an at-the-money option decreases slightly as the volatility increases.
However, this effect is very small and a good rule of thumb is that the vega
of an at-the-money option is constant with respect to volatility.

Alpha has double local maxima in the out-of-the-money options. I do
not know of a closed form for the location of these maxima. Generally
the options with the highest alpha will be between 5 and 10 delta. We can
see this dependence by plotting alpha as a function of delta. This is shown
below in Figure 5.21.

The shape of this curve is reasonably constant for a wide range of pa-

rameters and can be a useful guide for traders.

P1: OTA
c05

JWBT294-Sinclair

May 6, 2010

21:59

Printer: Courier Westford, Westford, MA

88

OPTION TRADING

a
h
p
A

l

0.009

0.008

0.007

0.006

0.005

0.004

0.003

0.002

0.001

0

0

0.2

0.4

0.6

0.8

1

Call Delta

FIGURE 5.21 Alpha as a Function of the Call Delta

Parameters are the same as those for Figure 5.6.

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

As an option approaches expiration, its value converges to the intrinsic
value. In the money options more closely begin to resemble the under-
lying. Out of the money options become worthless.
Delta is the partial derivative of the option price with respect to the
underlying. It is also the hedge ratio.
Gamma is the partial derivative of the delta with respect to the under-
lying. It is also a good measure of the amount of optionality present.
Gamma is maximized for short-dated, at-the-money options.
Theta is the partial derivative of the option price with respect to time.
Theta is maximized for short-dated, at-the-money options.
If an option is fairly priced, the decay due to theta is compensated for
by the proﬁt due to gamma.
Vega is the partial derivative of the delta with respect to the implied
volatility. Vega is maximized for long-dated, at-the-money options.
Options are usually referred to by their dominant greek. Short-dated
options are called “gamma options.” Long-dated options are called
“vega options.”
Rho is the partial derivative of the delta with respect to the interest
rate.
The greeks are themselves functions of the underlying, time, and
volatility. Traders need to be aware not only of their current greeks,
but also how these will change.

