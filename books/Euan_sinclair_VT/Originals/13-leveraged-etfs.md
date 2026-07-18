# Chapter 13: Leveraged ETFs

C H A P T E R 1 3

Leveraged ETFs

Recently, many leveraged exchange-traded fund (ETFs) have been listed.

These aim to magnify the daily returns of a given reference product.
For example, SSO returns twice the daily return of the S&P 500. The
leverage ratio is speciﬁed in the prospectus and is ﬁxed. Leverage ratios of
3, 2, −1, −2, and −3 are available. The crucial point to note is that the
relevant returns for most such products are daily returns (a smaller number
of ETFs that leverage monthly returns are also available). This leads to
confusion as many people misunderstand the way returns compound.

The confusion leads to the following myth: Leveraged ETFs decay to

zero.

Posts that promulgate this can be found all over the internet, but the
following from elitetrader.com are typical in their misunderstanding, even
if they are more quotable than many others.

‘‘Designed mathematically to go to zero’’ and ‘‘these toys/pieces of crap

are for those who will be separated from their money soon.’’

In this chapter we show that this myth is false. These instruments are
actually perpetual realized volatility products and that understanding them
leads to several volatility dependent trades.

The effect of volatility can easily be seen by considering a simple example.
Consider a traded instrument that on the ﬁrst day goes up 5 percent and
then on the second day it drops by 5 percent. So if it were initially trading
at $100 its price series would be $100, $105, $99.75. Even though we have
had two equal-size percentage moves in opposite directions, a long position
would have lost money. Algebraically this can be expressed as

(1 + x)(1 − x) = 1 − x2 < 1
(where x is the daily return). This is called volatility drag and occurs for all
instruments. But if we have leverage the returns are larger and the effect

(13.1)

Volatility Trading,   Second Edition.    Euan Sinclair
© 2013 Euan Sinclair. Published 2013 by John Wiley & Sons, Inc.

231

is larger as well. Also in the case of leveraged ETFs we have a reference
product to compare results to and the effect is more obvious.

As an example, consider FXI and FXP, two iShares ETFs. FXI is designed
to track the FTSE/Xinhua China 25 Index and FXP is intended to deliver
−2 times the daily returns of this Index. Table 13.1 shows the returns of
FXI and FXP in October and November 2008.

We can see from this data that FXP does a reasonable job of delivering
the negative two times return each day. However, over the full period the
FXI total return was 9.0 percent and FXP returned −49.2 percent. This is
due to volatility drag.

The goes to zero myth arises from a misunderstanding of the implications
of volatility drag. The idea is that the leverage of the volatility drag pulls the
ETF toward zero. But why isn’t a leverage of one a problem? What is the
critical leverage if there is one? To try to straighten out this confusion we
need to look a little more deeply at the mathematics of compounding. This
analysis is largely based on Zhang (2010).

Ignoring funding and transaction costs, the return of our leveraged ETF,
L, is λ (the leverage ratio) times the return on the reference instrument, S.

232

S
F
T
E
D
E
G
A
R
E
V
E
L

TABLE 13.1 Daily Returns of FXI and FXP

Date

10/27/2008
10/28/2008
10/29/2008
10/30/2008
10/31/2008
11/3/2008
11/4/2008
11/5/2008
11/6/2008
11/7/2008
11/10/2008
11/11/2008
11/12/2008
11/13/2008
11/14/2008
11/17/2008
11/18/2008
11/19/2008
11/20/2008

FXI

19.29
23.15
22.34
25.48
24.99
25.28
27.02
24.48
22.54
25.43
26.43
24.88
23.92
27.47
24.98
24.93
24.11
22.13
21.02

FXI %
Returns

20.01
−3.50
14.06
−1.92
1.16
6.88
−9.40
−7.92
12.82
3.93
−5.86
−3.86
14.84
−9.06
−0.20
−3.29
−8.21
−5.02

FXP

183.01
118.7
115.48
87.03
89.00
86.00
75.20
87.00
101.99
76.32
69.50
76.66
82.58
60.40
69.68
69.96
74.61
86.23
93.00

FXP %
Returns

−35.14
−2.71
−24.63
2.26
−3.37
−12.56
15.69
17.23
−25.17
−8.94
10.30
7.72
−26.86
15.36
0.40
6.65
15.57
7.85

That is,

dL = Lλ dSt
S

(13.1)

Strictly, this applies to a continuously rebalanced strategy but it is
a reasonable approximation to daily rebalancing. Now assume that the
reference ETF follows GBM so that

dS = µSdt + σSdz
(13.2)
where, as usual, µ is the drift term, σ is the volatility, and z is a Brownian
motion.

The crude idea behind the rebalancing strategy is to obtain a payoff of the
(cid:2)λ

(cid:1)

form

We use this to guess the form of the evolution of the leveraged ETF
(cid:1)

value,

S
S0

L = L0

(cid:2)λ

S
S0

(13.3)

(13.4)

233

L
E
V
E
R
A
G
E
D
E
T
F
S

dL =

∂L
dt +
∂t
(cid:1)

Applying It¯o’s lemma to this ansatz gives us
dS + 1
2

∂L
∂S
+ 1
2
which is clearly not the desired solution (Equation 13.3). Hence we need
to modify our guess by including a variance term.
(cid:1)

σ2S2dt
(cid:2)

λ (λ − 1) σ2dt

λ dS
S

∂ 2L
∂S2

(13.5)

= L

(cid:2)

L = L0

exp

λ (λ − 1) σ2t

(13.6)

(cid:2)λ

S
S0

(cid:1)
−1
2

Applying It¯o’s lemma directly shows that this fund evolution replicates
the trading strategy required by Equation 13.1. Note that this has two
distinct parts: the naive leveraged return and the drag due to realized
variance. This is why the myth is an oversimpliﬁcation. It is quite possible
for the ﬁrst term to dominate the second and cause the leveraged ETF to
have overperformance. Consider the case of TLT and UBT, ETFs designed
to give respectively the daily return and twice the daily return of the Barclays
Capital U.S. 20+ Year Treasury Index. Between June 1, 2011, and June
1, 2012, TLT gained 37.9 percent while UBT gained 82.1 percent, an
overperformance of 6.3 percent.

■ Leveraged ETFs as a Trade-Sizing Problem

A complimentary way of thinking about leveraged ETFs is in terms of trade
sizing. The fund issuers are making a leveraged bet on the underlying. As
we have seen in Chapter 8, these bets can be too big: leveraged to the
point where growth becomes negative. During the period of 2008 that
we presented in Table 13.1, FXI had a return of 9 percent and a realized
annualized volatility of 146 percent. Assuming an interest rate of 0 percent,
Equation 8.14 gives the critical amount of leverage (according to the Kelly
criterion) as 0.04. So clearly a leverage of 2 was going to be a problem.

■ A Long-Short Trading Strategy

If leveraged ETFs were merely another example of inappropriate leverage
choice they might not be very interesting. However, because they exist as
distinct products, we can combine them with a position in the reference fund
to create a perpetual position that is only dependent on realized volatility.
Let’s buy one dollar of L and sell short λ dollars of S (if λ <0 this would
mean that we would be buying L). At any given time our account equity is
− λ S
S0
(where the last term is the cash credit or debit for initiating the position).
Equation 13.6 then implies

E = L
L0

− (1 − λ)

(13.7)

E =

exp

λ (λ − 1) σ2t

(cid:1)

(cid:2)λ

S
S0

(cid:1)
−1
2

(cid:2)

− λ S
S0

− (1 − λ)

(13.8)

234

S
F
T
E
D
E
G
A
R
E
V
E
L

For concreteness and simplicity we now choose λ to be 2. In this case

(cid:1)

(cid:2)
2

E =

S
S0

exp(−σ2t) − 2

+ 1

S
S0

(13.9)

This is a parabolic function of the scaled reference fund value.
This portfolio behaves like a long straddle: Large moves make money but
we also incur time decay. But we are also short realized variance. To make
money we need steady, persistent moves. The breakeven levels are given
by

(cid:3)

= exp(σ2t)(1 ±

1 − exp(−σ2t))

(13.10)

S
S0

■ Options on Leveraged ETFs

Because we have Equation 13.6 describing L as a function of S, we can price
options on L as a compound option on S. Carr and Madan (1998) showed
that any payoff function g(S) can be replicated as

g(S) = g(c) + g(cid:1)(c)(S − c) +

g(cid:1)(cid:1)(X)(X − S)

+

dX

c(cid:4)

∞(cid:4)

−∞

+

g(cid:1)(cid:1)(X)(S − X)

+

dX

c

(13.11)

and the value of the option O(g) is given by

c(cid:4)

∞(cid:4)

O(g) = g(c) + g(cid:1)(c)(C − P) +

g(cid:1)(cid:1)(X)P(X)dX +

g(cid:1)(cid:1)(X)C(X)dX

(13.12)
for any scalar, c. Now we consider the option on S to be L (i.e., g(S) = L)
and choose c = 0 to get

0

c

O(g) = 2

L0
S0

∞(cid:4)

exp(−σ2t)

C(X)dX

(13.13)

c

So if we want to replicate L using options on S, we need to use a basket
of equally weighted calls. In other words, L is a power option on S with the
decay factor exp(−σ2t).

235

L
E
V
E
R
A
G
E
D
E
T
F
S

A similar approach can be used to price European options on L. First take

λ >0. If the strike (in terms of L) is k the payoff function is
(cid:2)λ

(cid:6)+

(cid:5)

(cid:1)

(cid:1)

(cid:2)

g(S) =

L0

exp

σ2t

− k

(13.14)

S
S0

λ − λ2

2

Taking derivatives and substituting into Equation 13.11, we eventually

arrive at the value of a call on L, CL, in terms of calls on S, CS.

(cid:2)

(cid:1)

λ − λ2

2

CL

λ exp

= L0
S0

(cid:9)


(cid:10)λ−1CS(S0k

∗

∗

k

σ2t

∞(cid:4)



, t) + (λ − 1)
k∗

λ−2CS(S0X, t)dX

X

 (13.15)

(cid:1)

λ − λ2

(cid:2)(cid:2) 1
λ

σ2t

(13.16)

where

∗ =

k

(cid:1)

k
L0

exp

Similarly, for λ < 0
(cid:1)

CL

|λ| exp

(cid:2)

σ2t

λ − λ2

2

∗

(cid:10)λ−1PS(S0k

∗

, t) + (1 − λ)

and the puts for λ > 0 are
λ − λ2

(cid:1)

PL

λ exp

(cid:2)

σ2t

2

∗

(cid:10)λ−1PS(S0k

∗

, t) + (λ − 1)

= L0
S0

(cid:9)
k



= L0
S0

(cid:9)
k



PL

and for λ < 0
= L0
S0

(cid:9)

k

∗

|λ| exp

(cid:1)

λ − λ2

2

(cid:2)

σ2t

(cid:10)λ−1CS(S0k

2

k∗(cid:4)

0

k∗(cid:4)

0

0(cid:4)



λ−2PS(S0X, t)dX

X

 (13.17)



λ−2PS(S0X, t)dX

X

 (13.18)



∗

, t) + (1 − λ)
k∗

λ−2CS(S0X, t)dX

X

 (13.19)

The most important quantity here is k*. S0k* is ‘‘the most likely strike’’:

According to equation Z, if L = L0 then

(cid:1)

(cid:1)

S = S0

exp

λ2 − λ

2

(cid:2)(cid:2) 1
λ

σ2t

(13.20)

is the most likely place for S to be. This gives us the recipe for comparing
volatilities on the leveraged ETF and the reference product. The leveraged
ETF, L, should have λ times the volatility of the option on the reference
product, S, with strike S0k*. The option markets are generally fairly close to
this value. Figure 13.1 shows the front-month implied volatilities for SSO
(from July 23, 2012) together with the theoretical value from this model.

236

S
F
T
E
D
E
G
A
R
E
V
E
L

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

30

Theoretical SSO vol

Market SSO vol

50

70

90

SSO Strike

FIGURE 13.1 Market-Implied Volatilities and Theoretical-Implied Volatilities for SSO

■ Summary

Leveraged ETFs may initially seem simple and uninteresting, but they
are actually fairly complex. Not only do they have exposure to realized
volatility, but they are also products that do not expire. Understanding
this lets us trade them more successfully but also lets us construct various
volatility dependent spreads.

■ Compounding creates a volatility drag for all instruments.

■ This is exacerbated by leverage.

■ Leveraged ETFs behave like perpetual power options.

■ To compare options on leveraged ETFs to those on the reference product,

we need to compute the most likely terminal price of the ETF.

237

L
E
V
E
R
A
G
E
D
E
T
F
S

