P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

C H A P T E R 3

Arbitrage
Bounds for
Option Prices

B efore we even consider any models for pricing options, we can make

some statements about option values. These are based on the prin-
ciple of no arbitrage.

This is probably the closest thing ﬁnance has to a fundamental law.
Sometimes known as the “law of one price,” this states that if two securi-
ties are the same, then they will have the same price. If they do not, then
traders called arbitrageurs will trade the securities and make a risk-free
proﬁt. Making money with no risk is very difﬁcult, so these opportunities
tend to arise infrequently. Moreover, once these divergences from value
do occur, the trading action of arbitrageurs tends to eliminate the discrep-
ancy. Thus the law of no arbitrage is somewhat self-fulﬁlling. This concept
is crucially important so we will look at some simple examples.

First, imagine we can buy a share of Microsoft on one exchange for
$32.00 and sell it immediately on another for $32.02. These shares are ex-
actly the same, so by doing this we would make 2 cents with no risk. Note
that to do this our trading costs would need to be less than one cent per
share (as we have traded two shares in total). Sometimes what appears to
be an arbitrage opportunity is merely a situation with larger than antici-
pated transaction costs. Second, there will be an instant when we own a
share and have not yet sold one (or vice versa). If the price changes in this
time we can lose money. This is an example of execution risk.

A far more common form of arbitrage is where two securities are not
identical, but they have a well-deﬁned ﬁnancial relationship that allows us

21

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

22

OPTION TRADING

to construct a risk-free portfolio from combinations of the securities. The
simplest example of this type is a forward contract.

Imagine that we have an asset, say a stock with a current price of S,
which we want to sell at a certain time in the future, T. What is the price,
F, at which we would be indifferent about agreeing to sell it? By this we
mean that neither we nor our counterparty have any obvious advantage in
the trade. In the case where the stock pays no dividends

F = S exp(rT)

(3.1)

where r is the risk-free interest rate.

As an example, let’s assume we have a stock trading at $100, interest
rates are 5 percent, and we want to calculate the fair value for a one year
forward. Equation 3.1 gives this value as

F = $100 exp(0.05) = $105.13

We will prove that equation 3.1 holds, by assuming it does not and

showing that this leads to possible arbitrage proﬁts. First assume that

F < S exp(rT)

To make a proﬁt we

(cid:1)

(cid:1)

(cid:1)

(cid:1)

we

(cid:1)
(cid:1)

(cid:1)
(cid:1)

Buy the futures contract and sells the underlying. We invest the pro-
ceeds from the sale.
On the expiration date, we take the money out of the bank. It will have
grown at the risk-free rate, r.
We then receive the underlying and pay the agreed forward price using
the matured investment to do so.
The difference between the two amounts is the arbitrage proﬁt.

If

F > S exp(rT)

Sell the futures contract and buy the underlying with borrowed money.
On the expiration date, we deliver the underlying, and receive the
agreed forward price, F.
We then repay the lender the borrowed amount plus interest.
The difference between the two amounts is the arbitrage proﬁt.

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

Arbitrage Bounds for Option Prices

23

We see that if equation 3.1 does not hold we can make a risk-free proﬁt.
So by the law of no arbitrage, equation 3.1 must be true. There are a few
things to note:

(cid:1)

(cid:1)

(cid:1)

(cid:1)

(cid:1)

(cid:1)

The underlying must be an asset we can actually trade. We need to be
able to buy it and also to sell it short. If only one of these conditions
held we would have an inequality rather than an equality.
We have assumed that the interest rate we can borrow at and lend at is
the same. This is clearly not the case and if we took this into account
we would arrive at no arbitrage bands, instead of at a single value.
We have assumed that holding the underlying gives the owner no ben-
eﬁts. This would be untrue if it was a stock that paid a dividend. In this
case we would need to adjust equation 3.1 so that we considered the
value of the stock minus the present value of the dividend.

F = (S − PVD) exp(rT)

(3.2)

Similarly, we have assumed that holding the underlying does not incur
storage costs. For most commodities this is not the case. These costs
would behave like a negative dividend.
We have assumed that the interest rate is paid by an entity that will not
default. This is the deﬁnition of the risk-free rate. Such a situation does
not exist. United States government securities are normally used as
a proxy for risk-free bonds, but these are neither riskless nor always
available in the correct duration. In practice, traders borrow from or
lend funds to their clearing ﬁrm. As different ﬁrms will have slightly
different rates this means that each trader may have a slightly different
idea of fair value for the futures contract.
We have assumed that the interest rate is constant. This is impor-
tant when we are considering the difference between forward con-
tracts and futures. Technically, what we have done here is price a for-
ward, not a future. Forwards are agreed upon between counterparties,
whereas futures have an exchange as a central counterparty. Futures
are marked to market each day and the amount of collateral a trader
needs to post is hence adjusted daily. If interest rates and the under-
lying are positively correlated, futures contracts will be worth slightly
more than forward contracts. This is because when the underlying in-
creases, the holder of the future makes an immediate gain in his ac-
count because of the daily settlement. The positive correlation makes
it likely that rates have also increased, so the gain can be invested at
a higher rate. So gains will be invested at higher rates and losses at
lower rates. A forward will not be affected in this way, so a future will
be worth more than a forward in this case. Negative correlation will

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

24

OPTION TRADING

(cid:1)

imply that futures are worth less than forwards. However, in general
this difference is too small to bother with and in practically every case
we can assume futures are priced as forwards.
Something that is very important to note is that nowhere have we ap-
pealed to a forecast of the future price of the asset. The future con-
tract’s price is not the expected price in the future. It is merely the
price that allows no arbitrage. If the price is expected to be higher in
the future it will have to be higher now to prevent arbitrage.

This is an example of arbitrage through static replication. We did a
trade, and then held it until the derivative contact expired. We will see in
Chapter 4 that option pricing is based on the idea of dynamic replication,
where a position needs to be rebalanced in order to maintain the riskless
nature of the arbitrage. Obviously, any position that needs to be adjusted
will have more risk than one that needs only to be traded once, so at this
point we are not dealing with true arbitrage any more.

P S E U D O A R B I T R A G E

Incidentally, you will often encounter this situation in trading, where a risky
trading strategy is referred to as an arbitrage. Other examples include statisti-
cal arbitrage, where a relationship should hold on average. At least this fairly
accurately describes the situation. A less honest example is risk arbitrage; the
practice of buying shares in a company that has been taken over before the
transaction has closed. In such situations, the share price generally does not
immediately rise to the announced takeover price but stays a little lower. This
is because not all announced transactions are completed. Risk arbitrage traders
hope that enough mergers are completed to make up for the times where the
deal falls apart completely. This is a valid example of statistical arbitrage, but
it is not a true arbitrage at all.

We will now look at the bounds that this principle implies for option
prices. If an option price violates these bounds, we would be able to make
a risk-free proﬁt. These arbitrage bounds give relationships between calls
and puts and the underlying, also between options with different strikes,
maturities, and expiration types.

The results in this section need to become second nature, but it is also
important to be familiar with the arguments we use for establishing them.
This type of thought process will need to be used when a trader has to
trade a previously unfamiliar security. As options are now often embed-
ded in other ﬁnancial products, this process is probably as important to

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

Arbitrage Bounds for Option Prices

25

understand as merely remembering the results. Another way to put this is
that this chapter is repetitive and dull, but it is also very important. One
could argue that traders do not really need to understand pricing mod-
els (the argument would be incorrect but at least some defense could be
mounted), but all traders need to understand these arbitrage relationships.

AMERICAN OPTIONS COMPARED
TO EUROPEAN OPTIONS

An American option is always worth at least as much as a European option.
We always have the right to exercise the American option before expira-
tion, but we do not have to. If we hold it until expiry it will be a European
option. If we ever ﬁnd an American option trading for less than an equiva-
lent European option we can create a risk-free proﬁt by buying the Amer-
ican option, selling the European option, then holding the position until
expiration. So, using the notation where capital letters denote American
options and lowercase letters denote European options, we have

for calls and

for puts.

c ≤ C

p ≤ P

(3.3)

(3.4)

ABSOLUTE MAXIMUM AND
MINIMUM VALUES

The Maximum Value of a Call

A call cannot cost more than the underlying. That is

c ≤ S

(3.5)

The ﬁrst way to prove this is to use the argument from obviousness:
the right to purchase an item cannot be worth more than the item itself.
However this is both a generally invalid form of proof, and also deprives us
of an opportunity to see a simple example of the more general method. We
will show that this statement is true by assuming it is not, then constructing
a portfolio that can only proﬁt. As we know that arbitrage proﬁts do not

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

26

OPTION TRADING

just sit around, we can consider the statement proved. This is proof by
contradiction and the principle of no arbitrage.

Imagine a European call is trading for more than the underlying. We
then choose to sell the call and buy the underlying at a price of S0. At expi-
ration (time T) our proﬁt will be

c − (S0 − ST )

(3.6)

But the second term has to be less than S0, and our assumption was
that c > S0, so this proﬁt must be greater than zero. We have to make
money. So for there to be no arbitrage we need to have

c ≤ S

This argument can be modiﬁed to apply to American options. Here we
cannot assume that our short option position exists until expiry. The holder
may decide to exercise before this. But all we need to do is replace the
terminal price ST by the price at exercise, Sex. The rest of the argument is
the same.

The Maximum Value of a Put

An American put can never be worth more than the strike price.

P ≤ X

(3.7)

This is because the most value a put can ever have is when the under-

lying goes to zero. In this case the payoff is equal to the strike.

Further, for a European option we know that it will take this maximum
value only at expiry. So we need to discount this amount. This gives the
lesser bound

p ≤ X exp(−rt)

Minimum Value for a Call Option

The lower bound for a European call option is given by

c ≥ S − X exp(−rt)

(3.8)

(3.9)

To see why this needs to be the case we consider two portfolios. The
ﬁrst consists of one share. The second consists of a call and an amount
of cash equal to X exp(−rt). By expiration the cash will have grown to X,
because we will have invested it at the risk-free rater. If the option is in the
money it will be worth S − X, and the entire portfolio will be worth S. If the

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

Arbitrage Bounds for Option Prices

27

option is out of the money the portfolio will be worth X. So this portfolio
has value of

Max(S, X)

(3.10)

at expiry.

Clearly the ﬁrst portfolio will be worth S, so the second portfolio is
always worth at least as much as the ﬁrst. As we are dealing with European
options this must also be true today. So

or

c + X exp(−rt) ≥ S

c ≥ S − X exp(−rt)

(3.11)

(3.12)

Example Consider a one-year European call option with a strike price of
95 when the stock is trading at 100 and interest rates are 10 percent. Then
the lower bound for the option price is

100 − 95 exp(−0.1) = $14.04

Minimum Value for a Put Option

The lower bound for a European put option is

p ≥ X exp(−rt) − S

(3.13)

We can prove this in an analogous way to the argument above. We
consider two portfolios. The ﬁrst consists of a put and a share. The second
consists of an amount of cash equal to X exp(−rt). Again, at expiry this
second portfolio is worth X. At expiry if the underlying is below the strike
we exercise the put and the ﬁrst portfolio is worth X. If the option expires
worthless because the underlying is above the strike the portfolio will be
worth S. So the portfolio has the value

Max(S, X)

at expiry.

So again we have the situation where the ﬁrst portfolio is always worth
at least as much as the second at expiry. And for European options this
relationship holds for all times. So

p + S ≥ X exp(−rt)

(3.14)

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

28

or

OPTION TRADING

p ≥ X exp(−rt) − S

(3.15)

Example Consider a six-month European put option with a strike price
of 105 when the stock is trading at 100 and interest rates are 8 percent.
Then the lower bound for the option price is

105 exp(−0.08 × 0.5) − 100 = $0.88

These arguments do not apply to American options, but we can state
another lower bound for these options. Both American calls and puts have
lower bounds given by their intrinsic values.

C ≥ Max(0, S − X)

P ≥ Max(0, X − S)

(3.16)

(3.17)

Imagine this was not the case and we could buy an American option
for less than intrinsic value. We could immediately exercise the option and
receive the intrinsic value giving us an arbitrage.

Note that this means that European options can trade below intrinsic
value due to the effects of discounting. This is never the case for American
options.

Unless we are at expiry or interest rates are zero

S − X exp(−rt) > S − X

(3.18)

So, together with the fact that American options are always at least
as valuable as European options, we can see that the lower bound for the
European call must also apply to the American option.

C = Max(0, S − X exp(−rt))

(3.19)

We will discuss the subject of early exercise in more detail (see Chap-
ter 15), but already we have enough to see that we should never exercise
a call on a non–dividend paying stock. This is because an in-the-money op-
tion has a minimum value, if unexercised, of

S − X exp(−rt)

(3.20)

and this is greater than the intrinsic value of S − X.

This may seem counter-intuitive, but if a trader wants to realize the
proﬁts from a deep in the money call position he will be better off selling
the option than exercising it. All we do by exercising early is to pay for

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

Arbitrage Bounds for Option Prices

29

TABLE 3.1 Comparing Calls with Diﬀerent Strikes

Portfolio 1

Instrument

Initial Value

S < X 1

X 1 < S < X 2

S > X 2

Value at Expiration

Long c(X 1)
Short c(X 2)
Total

Portfolio 2

c(X 1)
−c(X 2)
c(X 1) − c(X 2)

0
0
0

S − X 1
0
S − X 1

S − X 1
−(S − X 2)
X 2 − X 1

Instrument

Initial Value

S < X 1

X 1 < S < X 2

S > X 2

Cash

(X 2 − X 1)exp (−rt)

X 2 − X 1

X 2 − X 1

X 2 − X 1

Value at Expiration

the asset before it is actually necessary and, further, to give up the right to
change our mind later.

So long as we never exercise such a call early, the American and Euro-

pean calls will have the same value.

Calls with Different Strikes

What can we say about call options that are identical except for their
strikes? Consider two strikes, X 2 and X 1, where X 2 > X 1.

Now construct two portfolios: the ﬁrst consisting of a long position
in c1 = c(X 1) and a short position in c2 = c (X 2), and the second a cash
position worth (X 2 − X 1) exp(−rt). There are now a number of scenarios
to keep track of. To make this easier we drew up Table 3.1.

The ﬁrst thing to note is that the payoff for Portfolio 1 is always posi-

tive. This means that the initial value must also be positive. So

c(X1) > c(X2)

(3.21)

Does this result also hold for American options? Clearly it does if the
underlying pays no dividends. If also holds in general if we can show that
there is no situation where the call spread can have negative value to us.
Our long call cannot be a problem because we would only ever choose to
exercise it if we made money. Now imagine that the holder exercises our
short call, c(X 2). For this to happen, S must be above X 2, and hence X 1. So
in this case, we could also exercise our call and obtain a payoff of X 2 − X 1.

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

30

OPTION TRADING

This means that early exercise considerations do not change the result. So

C(X1) > C(X2)

(3.22)

The second thing is that the second portfolio is always worth at least

as much as the ﬁrst. This means that

c(X1) − c(X2) ≤ (X2 − X1) exp(−rt)

(3.23)

This argument needs to be modiﬁed a little for American options. If
both calls were exercised early (so S > X 2) we would obtain X 2 − X 1 in
cash and could then invest this. This would make the call spread portfolio
worth more than the cash portfolio. To avoid this we need to structure the
cash portfolio so that it has a current value of X 2 − X 1. This means that if
we are in a situation where exercise is optimal we receive this value and
can then invest it, so the cash portfolio is never dominated due to earned
interest. With this modiﬁcation we see that

C(X1) − C(X2) ≤ X2 − X1

(3.24)

As a practical matter, if a trader can ever buy a call spread and receive
a credit for doing so (for example, receiving money for buying a 100, 105
call spread) he should do as many as possible. In fact if he can do this
trade without an outlay of cash he should do as many as possible. In many
cases, both options will expire out of the money and the trade will make
nothing, but in some cases it will be proﬁtable at expiry. This is a situation
where traders need to take a statistical view. Arbitrage violations will not
be proﬁtable in every case, but on average they are. It is like being given
free lottery tickets.

Puts with Different Strikes

Now we work through a similar analysis for put options of different strikes.
Again we consider two strikes, X 2 and X 1 where X 2 > X 1.

Again we construct two portfolios. The ﬁrst is short a European put
struck at X 1 and a long position in a European put struck at X 2. The second
portfolio consists of the amount of cash, (X 2 − X 1) exp(−rt). Table 3.2
shows all the possible values of these portfolios.

The ﬁrst thing to notice is that the ﬁnal payoff on the put portfolio is
always non-negative. This means that the current value must also be non-
negative. So

p(X2) ≥ p(X1)

(3.25)

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

Arbitrage Bounds for Option Prices

31

TABLE 3.2 Comparing Puts with Diﬀerent Strikes

Portfolio 1

Instrument

Initial Value

S < X 1

X 1 < S < X 2

S > X 2

Value at Expiration

Short p(X 1)
Long p(X 2)
Total

Portfolio 2

−p(X 1)
P(X 2)
P(X 2) − p(X 1)

−(X 1 − S )
X 2 − S
X 2 − X 1

0
X 2 − S
X 2 − S

0
0
0

Instrument

Initial Value

S < X 1

X 1 < S < X 2

S > X 2

Cash

(X 2 − X 1)exp(−rt)

X 2 − X 1

X 2 − X 1

X 2 − X 1

Value at Expiration

That is, European puts with a higher strike price are always worth at

least as much as those with a lower strike price.

We can show that this result also holds for American options if we
can show that the payoff of the put portfolio is never negative, not only at
expiry. If our short put is exercised early, it must be because S < X 1. But
this implies S < X 2 so we could also exercise this put and capture a gain of
X 2 − X 1. So the possibility of early exercise does not change the result.

P(X2) ≥ P(X1)

(3.26)

Next we see that the second portfolio is always worth at least as much

as the ﬁrst. This gives an upper bound on the value of the put spread.

p(X2) − p(X1) ≤ (X2 − X1) exp(−rt)

(3.27)

In the case of American puts we again need to make a small modiﬁ-
cation, just as we did for call spreads earlier. We need to hold a current
value of X 2 − X 1 in cash. Now if our short put is exercised early, we can
in turn exercise our long put and get a payout of X 2 − X 1. This can then
be invested and grow at the risk-free rate. But this will also be happening
to our cash portfolio, so it will grow to a value at least as great as that of
the put portfolio (they will be equal if the puts are exercised as soon as the
portfolios are set up). So for American puts we have the upper bound for a
put spread given by

P(X2) − P(X1) ≤ (X2 − X1)

(3.28)

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

32

OPTION TRADING

The “Butterﬂy” Relationship

There is an important relationship between three options that differ by
strike price. Consider European call options with strikes X 1, X 2, and X 3,
where X 3 > X 2 > X 1. Now we set up two portfolios. The ﬁrst consists of α
units of c(X 1) and (1 − α) units of c(X 3), where α is deﬁned as

α =

(X3 − X2)
(X3 − X1)

(3.29)

From this deﬁnition we can see that α > 0.
The second portfolio consists of one of the middle strike calls, c(X 2).

The payoff scenarios for these portfolios are shown in Table 3.3.

If S < X 1, the portfolios produce the same result. If X 1 < S < X 2, the
ﬁrst portfolio is obviously better. If X 2 < S < X 3, portfolio one is again dom-
inant because X 2 > X 1. In the ﬁnal case where S < X 1 the portfolios are
equal. This is not particularly self-evident but we can check it by substitut-
ing the expression for α and doing a little algebra. So Portfolio 1 is at least
as valuable in all possible states of the world.

αc(X1) + (1 − α) c(X3) ≥ c(X2)

(3.30)

This also applies to American options, because all the payoffs that we

assumed would occur at expiration would just arrive early. So

αC(X1) + (1 − α) C(X3) ≥ C(X2)

(3.31)

The same type of argument also applies to puts.

αp(X1) + (1 − α) p(X3) ≥ p(X2)
α P(X1) + (1 − α) P(X3) ≥ P(X2)

(3.32)

(3.33)

In the special case where the strikes are equally spaced X 3 − X 2 =
X 2 − X 1 we can see that α = 0.5. This portfolio is known as a butterﬂy. For
example, a European call butterﬂy would satisfy the relationship

or

c(X1) + c(X3) ≥ 2c(X2)

c(X1) − 2c(X2) + c(X3) ≥ 0

(3.34)

(3.35)

That is, butterﬂies can never be negative. We will return to this later.

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

n
o
i
t
a
r
i
p
x
E
t
a
e
u
l
a
V

s
e
k
i
r
t
S

t
n
e
r
e
ﬀ
D
h
t
i

i

w
s
l
l
a
C
e
e
r
h
T
g
n
i
r
a
p
m
o
C

3

.

3
E
L
B
A
T

1
o
i
l
o
f
t
r
o
P

3
X
)
α
−
1
(
−
1
X
α
−

S

)
3
X
−

S
(
)
α
−
1
(

)
1
X
−

S
(
α

)
1
X
−

S
(
α

0

0

)
1
X
−

S
(
α

)
1
X
−

S
(
α

)
1
X
−

S
(
α

0

0

0

)
3
X
(
c
)
α
−
1
(

+

)
1
X
(
c
α

)
3
X
(
c
)
α
−
1
(

)
1
X
(
c
α

)
3
X
(
c
)
α
−
1
(

)
1
X
(
c
α

g
n
o
L

g
n
o
L

l
a
t
o
T

3
X
>
S

3
X
<
S
<
2
X

2
X
<
S
<
1
X

1
X
<
S

e
u
l
a
V

l
a
i
t
i
n
I

t
n
e
m
u
r
t
s
n
I

n
o
i
t
a
r
i
p
x
E
t
a
e
u
l
a
V

3
X
>
S

3
X
<
S
<
2
X

2
X
<
S
<
1
X

1
X
<
S

e
u
l
a
V

l
a
i
t
i
n
I

t
n
e
m
u
r
t
s
n
I

2
X
−

S

2
X
−

S

0

0

)
2
X
(
c

)
2
X
(
c

g
n
o
L

2
o
i
l
o
f
t
r
o
P

33

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

34

OPTION TRADING

Relationships between Calls with
Different Expirations

Consider two European calls that are identical except for their expiration
dates. One has time until expiry of T 1 and the other has time until expiry
of T 2. We will also assume that T 2 > T 1.

Initially we ignore dividends. At the expiry of the shorter dated option

it will be worth

Max(0, S(T1) − X)

(3.36)

However the longer dated option still has more time remaining. From

equation 3.12 its minimum value is given by

Max(0, S(T1) − X exp(−r (T2 − T1)))

(3.37)

This is greater than the value of the shorter-term option. So

c(T2) ≥ c(T1)

(3.38)

If the underlying pays dividends we need to modify this argument. In

this case the longer dated option has the minimum value

Max(0, S(T1) − D − X exp(−r (T2 − T1)))

(3.39)

This means that the longer dated option could take a value less than
that of the shorter dated option (The way to rationalize this is that if the
underlying pays a dividend and this occurs during the lifetime of one op-
tion and not another, then in some ways these options are on a different
underlying). For American options this could not be true, as the longer
dated call could not be worth less than intrinsic value. So

C(T2) ≥ C(T1)

(3.40)

Relationships between Puts with
Different Expirations

Now let’s think about European puts. When the underlying pays no divi-
dends the shorter dated option is worth

Max(0, X − S)

(3.41)

at expiry.

At this time the longer dated option is worth at least

Max(0, X exp(−r (T1 − T2)) − S)

(3.42)

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

Arbitrage Bounds for Option Prices

35

TABLE 3.4 The Put Call Parity Relationship

Instrument

Initial Value

Long p(X 1)
Short c(X 1)
Long Stock
Total

p(X 1)
−c(X 1)
S
S + p(X 1) − c(X 1)

Value at Expiration

S < X 1

(X 1 − S )
0
S
X 1

S > X 1

0
−(S − X 1)
S
X 1

So in this case the short-term option could be worth more. This result
can be confusing to some traders. It is related to the reason that we will
sometimes decide to exercise an American put early. If we exercise we get
the cash early and can invest it. So in this case holding the option hurts us.
We would rather convert it into the cash position, but this is not allowed
with European options. Here we have to wait to get our money. We will
return to this point when we discuss the effects of interest rates on options.
This argument also applies when dividends are being paid. However

for American options it does not hold. Here

P(T2) ≥ P(T1)

(3.43)

Put Call Parity

Put call parity is an arbitrage relationship between European calls and puts
of the same strike. It states that

c − p = S − X exp(−rT)

(3.44)

To see why this relationship must hold, we construct a portfolio that is
formed by buying a put, selling a call with the same strike, and buying one
share of stock. At expiration this takes the values given in Table 3.4.

So at expiry, this position must be worth the strike price. This means
that it currently must be worth the discounted value of the strike price. So

p − c + S = X exp(−rT)

(3.45)

Rearranging this gives the more common, and easier to remember, ver-
sion above (equation 3.44). This relationship has a number of important
implications.

(cid:1)

We can simply rearrange equation 3.45 to obtain

c = S − X exp(−rT) + p

(3.46)

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

36

(cid:1)

(cid:1)

OPTION TRADING

This says that owning a call is like borrowing money to buy stock
and also owning a put. Or it is a leveraged position in the underlying
with limited downside.
For nonzero interest rates, if the options are struck at the spot price
(S = X) calls are worth more than puts. For the call and put to have
equal value we need

or

S = X exp(−rT)

X = S exp(rT)

(3.47)

(3.48)

That is, the options must be struck at the forward price.

We can replicate the payoff from any position with the other three in-
struments. For example, a call can be replicated with a put, stock, and
cash.

This relationship can easily be modiﬁed if the underlying pays divi-
dends. We just have to consider the underlying minus the present value of
any dividends. The put call parity relationship can be stated as

c − p = S − PVD − X exp(−rT)

(3.49)

Put call parity does not hold for American options. In the portfolio
above where we demonstrated the relationship, we had to sell a call (We
could also construct the opposite portfolio which would have required sell-
ing a put). In order for us to create a risk-free position we must be assured
that this short option will not be exercised. If the underlying pays no div-
idends the short call in our portfolio will not be exercised. However it is
possible that we would want to exercise our put early so we could not be
sure that we would receive X in cash at the expiry date of the option. Again
we set up two portfolios:

Portfolio 1

Value at Expiration

Instrument

Initial Value

S < X1

S > X1

Long c(X 1)
Cash
Total

c(X 1)
X 1
c(X 1) + X 1

0
X 1exp(rt)
X 1exp(rt)

(S − X 1)
X 1exp(rt)
S + X 1exp(rt−1)

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

Arbitrage Bounds for Option Prices

37

The second portfolio consists of a share and a put. It may be optimal
to exercise the put before expiration. We have two situations to keep track
of: one where the put is not exercised and one where it is exercised at time
t*. At this time we sell a share short. We buy this back at the expiration
date.

Portfolio 2: No Exercise

Value at Expiration

Instrument

Initial Value S < X1

S > X1

Long p(X 1)
Long Stock
Total

p(X 1)
S
p(X 1) + S

(X 1 − S)
S
X 1

0
S
S

Portfolio 2: Exercise

Value at Expiration

Instrument

Initial Value S < X1

S > X1

Long p(X 1)
Long Stock
Total

p(X 1)
S
p(X 1)+ S

X 1exp(r(t−t*))−S X 1exp(r(t−t*))−S
S
X 1exp(r(t−t*))

S
X 1exp(r(t−t*))

Clearly at expiration the ﬁrst portfolio is worth at least as much as the

second. So

or

C + X ≥ P + S

C − P ≥ S − X

(3.50)

(3.51)

This gives a lower bound.
To get an upper bound we start with the European put call parity rela-

tionship of equation 3.43, and rearrange slightly to get.

p = c − S + X exp(−rT)

(3.52)

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

38

Also P ≥ p, so

OPTION TRADING

P ≥ c − S + X exp(−rT)

When no dividends are paid c = C, so we get

C − P ≤ S − X exp(−rT)

(3.53)

(3.54)

This gives an upper bound. So for American options on nondividend

paying stocks, the put call parity relationship is

S − X ≤ C − P ≤ S − X exp(−rT)

(3.55)

If the put is closer to an exercise (i.e., the put is deeper in the money)

we will be closer to the lower bound.

Example If S = X = 100, r = 10 percent and T = one year the difference
between the American call and put values is bounded by

0 ≤ C − P ≤ 100 − 100 exp(−0.1) = 9.516

A similar argument establishes a lower bound when the underlying

pays dividends of

C − P ≥ S − PVD − X

(3.56)

where PVD is the present value of the dividends. So, the put call parity
relationship in this case is

S − PVD − X ≤ C − P ≤ S − X exp(−rT)

(3.57)

Boxes

Suppose we have the position where we own c(X 1), are short c(X 2), own
p(X 2) and are short p(X 1). That is, we are long the call spread and also
long the put spread (Quite why we would be interested in this position will
become clear in a moment). This is a box or a box spread. The payoffs for
this strategy are shown below in Table 3.5.

No matter what happens, this strategy is always worth X 2 − X 1 at ex-

piry. So at any time it will be worth the present value of X 2 − X 1. That is

c(X1) − c(X2) + p(X2) − p(X1) = (X2 − X2) exp(−rT)

(3.58)

A box spread is useful because its risk is entirely dependent on the
interest rate. So a trader can manage his interest rate exposure by trading
boxes. Often other traders will be equally eager to trade, so the effective

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

Arbitrage Bounds for Option Prices

39

TABLE 3.5 A Box

Value at Expiration

Instrument

Initial Value

S < X 1

X 1 < S < X 2

S > X 2

c(X 1)
Long c(X 1)
−c(X 2)
Short c(X 2)
Short p(X 1) −p(X 1)
Long p(X 2)
Total

p(X 2)
c(X 1) − c(X 2) − p(X 1) + p(X 2)

0
0
−(X 1 − S )
X 2 − S
X 2 − X 1

S − X 1
0
0
X 2 − S
X 2 − X 1

S − X 1
−(S − X 2)
0
0
X 2 − X 1

interest rate bid ask spread will be far smaller than that charged by the
clearing house. This analysis is unchanged if the underlying pays a dividend
as we are net ﬂat both calls and puts.

Unfortunately, things are not as neat when the options are American.

This can be seen by combining equations 3.24 and 3.28 to get

C(X1) − C(X2) + P(X2) − P(X1) ≤ 2 (X2 − X2)

(3.59)

This is clearly not as restrictive. American boxes are quoted and
traded. Some American options are almost European. If the dividend yield
and interest rates are low the early exercise risk is lessened, and they
become more like a European option. However, traders should be very
careful when selling an American box. It may be the counterparty’s way
of putting on a trade that will proﬁt if a special dividend is paid when an
American call will become far more valuable than it would be without the
dividend.

SUMMARY

We now know a considerable amount about options. In fact, many traders
rely more heavily on these arbitrage-based relationships than on the pre-
dictions of any speciﬁc pricing model. We discuss this in detail in Chapter
10, in which we look at market making tactics and strategies.

Generally these statements are true. In making this summary, I will ig-
nore the differences between American and European options and cases
where dividends are paid, unless explicitly stated otherwise. These are re-
lationships traders rely on and the subtleties that we covered in the text of
this chapter are less important than these generalities.

(cid:1)
(cid:1)

American options are worth more than European options
Longer dated options are worth more than shorter dated options

P1: OTA
c03

JWBT294-Sinclair

April 21, 2010

13:56

Printer: Courier Westford, Westford, MA

40

(cid:1)
(cid:1)

(cid:1)
(cid:1)
(cid:1)
(cid:1)
(cid:1)

OPTION TRADING

Calls cannot be worth more than the underlying.
Puts cannot be worth more than the (appropriately discounted) strike
price.
Call spreads are positive.
Put spreads are positive.
Butterﬂies are positive.
Put call parity allows us to transform puts into calls, and vice versa.
Boxes are the discounted value of the difference between the strike.

