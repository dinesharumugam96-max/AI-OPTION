P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

C H A P T E R 4

Pricing Models

Essentially, all models are wrong, but some are
useful.

—George Box, in “Robustness in the Strategy of
Scientiﬁc Model Building.” In R. L. Launer
and G. N. Wilkinson, eds., Robustness in
Statistics. New York: Academic Press, 1979.

O ption pricing involves reasonably complex mathematics. How

deeply does a trader need to delve into this? To answer this we need
to understand what a model does. What is a model?

A model is a map. It simpliﬁes the world, keeping the detail we need
and excluding the rest. It is not meant to be a perfect representation of
reality. The only way a map can be perfect is if it is the same size as the
world. Then we have gained nothing.

Options are complex. Their prices are dependent on a number of vari-
ables and the prices change very quickly. Add to this the fact that one un-
derlying may have hundreds of options associated with it and that these
all have relationships to each other, and having a model to make things
simpler seems clearly advantageous. That is not to say a model is essential.
Many retail option traders, and even some professionals, trade without one,
either using options as leveraged directional instruments or to implement
the static strategies we look at in Chapter 6.

But a model, used intelligently, greatly simpliﬁes things. It expresses
the fast moving option prices as functions of more slowly evolving param-
eters. It also enables us to compare options of different strikes, maturities
and underlyings in a simple framework.

41

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

42

OPTION TRADING

This cannot be overemphasized. A model is a framework for thinking
about trades. It need not say anything real about the world. It is a language
for thinking about options, not a scientiﬁc theory of their behavior. When
used correctly, a pricing model can add to a trader’s knowledge of options,
but it is knowledge of options that can make money, not knowledge of
pricing models.

This is precisely why the models discussed in this chapter are so use-
ful. They are not useful because they are accurate depictions of reality.
They are actually fairly poor representations of reality. These models are
convenient, arbitrage free ways of interpolating between the boundary con-
ditions (a deep-in-the-money option is an underlying position and a far-
out-of-the-money option is worthless) and encapsulating all of our uncer-
tainty into a single parameter.

So what does a trader need to understand about his model?
Clearly a trader needs to be aware of the assumptions behind the
model, but this knowledge is only useful if he is also aware of how the
imperfection of these assumptions affects the model’s prices. In many
cases this seems to be the missing step. It is easy to recall that the Black
Scholes Merton model assumes that the underlying can be shorted and the
proceeds invested at a given rate. It is another thing to know what happens
to the price of a put when this is not the case.

This will be our focus. We will look at two option-pricing models: the
Black-Scholes-Merton (BSM) model and the Binomial Tree model. These
are complementary approaches and provide the basis for more complex
methods. If a trader really understands these he will be in a good position
to understand other models (and will be well ahead of his competitors).

Neither of these models is presented so the trader can use them as
practical pricing tools. The BSM partial differential equation has only a
closed form solution for European options, and these form only a small
subset of tradable options. The binomial model can form the basis of a
practical pricing algorithm but it needs to be slightly reformulated in order
to converge quickly and smoothly. These models are presented to aid un-
derstanding. Few traders need to program their own models anymore, but
all should understand modeling assumptions.

But before we can look at particular models we need to discuss mod-
eling in general, and in particular what variables a sensible option-pricing
model needs to use.

GENERAL MODELING PRINCIPLES

Traders are not quants, and they should not be expected to have the same
depth of modeling ability or expertise. It would be unreasonable to expect

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

43

an option trader to come up with an option-pricing model. However, a good
trader needs to be able to understand models and modeling to a level where
he can point out failings and suggest improvements (the process is analo-
gous to that of a race-car driver giving feedback to the engineers). Here we
will give a general overview of what to look for in a model. It will consist
of a number of parts.

(cid:1)
(cid:1)

(cid:1)

Have we used the correct mathematical or statistical methods?
Do the variables we have chosen on which to base our model make
sense?
How should we interpret the results?

Choosing the Tools

Too often we see models where it is obvious the modeler has applied a
technique because he is an expert in that method, rather than because it is
suitable for the problem. A couple of recent examples I have seen include
using quantum ﬁeld theory to rederive the Black-Scholes-Merton equation,
and using the path integral approach to quantum mechanics to predict bas-
ketball games. So how should we decide which tool to use?

The answer to this lies in having a fundamental understanding of the
problem. For example, the value of an option is clearly (at least after having
read the previous chapters) related to the value of the underlying. So a
natural way to price options would be to simulate the underlying or to look
at its price distribution. The ﬁrst way of thinking will lead you to Monte
Carlo– or tree-based methods, and the second to the Black-Scholes-Merton
world. I do not see how anyone could start from a statement of the problem
and conclude that quantum ﬁeld theory was the natural framework for a
solution.

Using Suitable Variables

Starting with the wrong variables will inevitably lead to a poor model. Ex-
perience is essential here.

A trivial example can illustrate the problem. Imagine we are trying to
forecast the number of games a particular NBA team will win next sea-
son (which consists of 82 games). We decide that the relevant variables to
consider are winning percentage, ﬁeld goal percentage, and free-throw per-
centage (ignore for a moment why we would think that these variables are
any more predictable in themselves). If we run a regression using historical
data we will obtain the regression results

wins = 82 × win% + 0 × F G% + 0 × F T%

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

44

OPTION TRADING

According to this model, shooting ability has absolutely no effect on
teams’ results. You do not need to know a lot about basketball to be suspi-
cious of this conclusion. What has gone wrong?

The problem is that winning percentage is also a function of the two
shooting percentages (the technical term for this is multicolinearity). It is
important that the variables we choose are, as much as possible, indepen-
dent of one another. In ﬁnance this can be very difﬁcult, as it often is not
obvious what anything is a function of. In other cases, the same variable
will enter a problem in two distinct ways. For example, interest rates are
necessary variables in all derivative pricing problems as they are needed
for discounting future cash ﬂows to their present values. However they
also are believed to be determinants of the underlying price, so these two
variables are not independent. As we clearly need to incorporate both rates
and the underlying, we cannot avoid this problem. However this is not an
ideal situation and if the effect of rates on the underlying were stronger, it
could cause real problems.

Identifying relevant variables is something of an art form. But a general

guide is to:

(cid:1)
(cid:1)

(cid:1)

Think about possible codependence between the variables.
Consider if the data that is available is a sensible measure of the effect
you are trying to include. For example, a lot of trading strategies in-
clude as a factor a variable that measures whether a particular under-
lying is trending. However, there are many ways to actually measure
“trendiness.” Does your choice make sense? Is there a better one?
Decide if you have left anything important out. There will always be
something, but are the omissions so important that the results are use-
less? For example, we know that underlying price is an important vari-
able for an option-pricing model. We also know that stock prices dis-
play a day of the week effect, where returns on certain weekdays are
stronger than others. Is this a strong enough effect to include?

Interpretation of Results

To do this a trader needs to have the ability to translate the results from
the particular mathematical form of the solution into something intuitive.
In the case of the BSM pricing model this is usually done by graphically
displaying the results. A trader need not be able to solve the differential
equation, but he has to be able to understand the results.

The next step is to use the results of the modeling to gain insight. If the
model does not help us do this, we have gained nothing. We will just have
been playing mathematical games. We go through this process in Chapter
5, where we interpret the solutions of the BSM model.

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

45

CHOICE OF DEPENDENT VARIABLES

What variables do we need to consider when pricing options? And how
must our model’s output depend on these inputs? In Chapter 3 we look at
arbitrage relationships between options and the underlying. Here we look
at how individual options depend on other variables. Obviously there is
some overlap. For example, the relationships between options with differ-
ing times to expiry could also have gone here to show how option prices
vary with time. However, the interesting thing about that relationship is
that it could potentially form the basis for an arbitrage, whereas knowing
how an option price varies with the underlying could not, as there is only
one underlying for each class of options.

Dependency on the Underlying

Calls are increasing functions of the underlying.

∂C
∂ S
∂c
∂ S

> 0

> 0

The reason for this is that the call payoff is

Max(0, S − X)

That is, the option pays off linearly above the strike. If the stock rises,
the option has a greater probability of paying off so it will be worth more.

Conversely, puts are decreasing functions of the underlying.

∂ P
∂ S
∂ p
∂ S

< 0

< 0

Dependency on the Strike

For vanilla options, strike is a ﬁxed parameter rather than a variable. How-
ever, the payoff of an option is deﬁned relative to the strike—that is, the
relevant argument in the payoff function is S − X, rather than S. So the

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

46

OPTION TRADING

dependency of option prices on strikes is opposite that of the dependency
on the underlying.

∂C
∂ X
∂c
∂ X
∂ P
∂ X
∂ p
∂ X

< 0

< 0

> 0

> 0

Dependency on Interest-Rate Changes

The effect of interest rates is generally far smaller than other parameters.
This is both because rates tend to be more stable and also because changes
in rates tend to correlate with changes in the underlying and it will be this
second effect that dominates. This correlation can be nearly perfect in the
case of bonds and interest rate futures: strong as in the case of equities or
complex to varying degrees as in the case of many commodities. However,
if we consider the effect of rates while holding all other variables constant,
we can say a few things.

Calls on equities are affected positively by rising rates. The owner of a
call will receive either zero or S − X when it is exercised. If rates increase,
the present value of the amount of cash we need to allocate to buying the
asset decreases, so the call is worth more.

∂C
∂r
∂c
∂r

> 0

> 0

This is not true for futures options, as here no cash outlay is required
to “purchase” the underlying. Here the interest rate effect is entirely due to
the cost of carry of the option premium. This is always negative.

Puts are affected negatively by rising rates. The owner of a put will
receive either zero or X − S when it is exercised. If rates increase, the
present value of the amount of cash we will receive decreases, so the put
is worth more.

∂ P
∂r
∂ p
∂r

< 0

< 0

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

47

So the difference in rate sensitivity is that in one case we pay cash and

in the other we will receive cash.

Dependency on Volatility Changes

While it is probably obvious that option prices should depend on the level
of the underlying, the effect of volatility probably is not as evident. Even
before we precisely deﬁne what we mean by volatility, we can state that
options need to depend on risk.

If the underlying had no risk, that is if it was perfectly predictable, there
would be no need to pay for a product that only had value in certain states
of the world. It is only because we are uncertain about the future of the
underlying that options have any value at all. And it follows that the more
uncertain we are, the more valuable options must be.

∂C
∂σ
∂c
∂σ
∂ P
∂σ
∂ p
∂σ

> 0

> 0

> 0

> 0

Dependency on Time Changes

The effect of time on option prices is complicated because it enters in two
places. On the one hand, time and volatility have similar effects. Volatility
only creates risk if it has time to act; so longer time to expiration leads
to more risk and higher option prices. However time also appears with in-
terest rates to act as a discounting factor. Thus longer time to expiration
tends to lower option prices. These two opposite effects must both be con-
sidered.

Dependency on Dividend Changes

Whether a dividend is paid discretely as in the case of stocks or whether
they occur so frequently that we approximate them by a continuous yield
(this is often done with indices), the effect of a dividend is to lower the
effective underlying price. The holder of an option does not receive the
dividend, so he is interested in the price minus the dividend (or discounted

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

48

OPTION TRADING

by the dividend yield). Thus a larger dividend decreases the value of calls
and raises the value of puts.

∂C
∂div
∂c
∂div
∂ P
∂div
∂ p
∂div

< 0

< 0

> 0

> 0

Other Pricing Variables

We have seen that option prices are functions of underlying price, strike,
rate, dividends, time, and volatility. Can we make a plausible argument for
including any other parameters? Let’s go over where we got these inputs.

(cid:1)
(cid:1)

(cid:1)

Strike and underlying appear in the payoff function.
Rates, dividends, and time are needed for discounting and because
holding the underlying has different costs and beneﬁts from holding
the option. From our work on pricing forwards in Chapter 3, we know
that this could also include generalized carry costs that can include
storage, dividends, and convenience yields.
The underlying price is a function of volatility and time. Actually the
underlying price is a random function that has a certain distribution.
So anything else that may plausibly inﬂuence option prices through
the underlying and its risk will enter the analysis here. For example,
stock prices are inﬂuenced by earnings, seasonality effects, prices of
raw materials, and currency prices, but these can all be viewed as con-
tributors to the shape of the stock’s return distribution and do not need
to be modeled separately.

With this preamble behind us, we can look at two speciﬁc option-

pricing models.

THE BINOMIAL MODEL

Examining the binomial model (or binomial tree) is the easiest way to get
intuition about option pricing. It is also a very good way to price general
options with more complex expiration conditions or payoff structures than
the standard exchange traded vanilla options. First we will look at a very

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

49

101

e
c
i
r
P

100

99

0

1

Time

FIGURE 4.1 The Evolution of the Stock Price in the One-Step Binomial Tree

simple “toy” version of the model. Then we will show how it can be ex-
tended into a more realistic form.

Imagine that we have a stock that is trading $100. It can either move
up $1 with probability, p, or move down $1 with probability, 1 − p. This
situation is illustrated in Figure 4.1.

Now let’s imagine that we own the at-the-money call option. This has
a strike of 100. If the stock rises we will make a proﬁt of $1. If it drops we
make nothing. We will try to hedge this position by selling a quantity, h, of
the underlying.

When we have done this, if the stock rises we will make money on our

call but lose money on our hedge. Our portfolio will be worth

Max (101 − 100,0) − h × 101

(4.1)

If the stock drops we lose money on our option, but our hedge will be

proﬁtable. In this case our portfolio will be worth

Max (99 − 100,0) − h × 99

(4.2)

For this to actually be a hedge we chose the hedge ratio, h, so that

these two expressions are equal. This requires that h = 0.5.

Now we are indifferent to the stock’s movement. The position has been
transformed into one with no risk (this means that we can legitimately

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

50

OPTION TRADING

discount the portfolio value at the risk-free interest rate, but we will ignore
this for now).

So what is the option worth right now? Setting h in expression 4.1 (or
4.2) equal to 0.5, we see that the ﬁnal portfolio value is 48.5. As this is a
risk-free portfolio, this must also be its current value when the stock is at
$100. So the value of the call, C, can be obtained by solving the equation

C − 0.5 × 100 = 49.5

(4.3)

So C = 0.5 is the call value.
Two very important things have happened here:

(cid:1)

(cid:1)

We have introduced the idea of hedging. Valuing a risk-free portfolio is
much easier than trying to value one with sources of risk.
The actual probability, p, of the stock moving up did not enter the ar-
gument at all. By hedging the movement of the underlying, we made
this irrelevant. This is the major breakthrough in option pricing.

To generalize this idea we need to consider the case where the under-

lying can move up by a factor u, or down by a factor d. So

Sup = S0 × u
Sdown = S0 × d

(4.4)

(4.5)

We are going to assume that our call has a value Cu if the underlying
goes to Su, and Cd if the underlying goes to Sd. Now we again want to cal-
culate our hedge, h, that makes our long call/short stock portfolio riskless.
In the upper state this is worth

Cu − h × Su

and in the lower state it is worth

Cd − h × Sd

(4.6)

(4.7)

Equating these expressions and solving for the hedge ratio we obtain

h =

Cu − Cd
Su − Sd

(4.8)

Using this hedge ratio gives us a risk-free portfolio, so it grows at the
risk-free rate, r. Equivalently, the present value of the portfolio will be
given by

(Cu − hSu) exp(−rT)

(4.9)

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

51

where T is the length of the time step in the tree (we could also use the
value at the down state in this argument). But we also know that the cur-
rent value of the portfolio is

C − hS

Equating these, we can solve for C.

C = hS − exp (−rT) (Cu − hSu)

This can be rewritten in a more appealing form if we introduce

p =

exp (rt) − d
u − d

Then

(4.10)

(4.11)

(4.12)

C = exp (−rT) ( pCu − (1 − p) Cd)

(4.13)

The variable, p, looks like a probability (in particular, p + (1 − p) = 1)
and we have written equation 4.13 so that it looks as if the current value
of the option is the discounted probability weighted average of its value in
the up-and-down states of the underlying. But looking at equation 4.12 we
see that the true probability of an up move never enters into our reasoning.
That is, p depends only on the size of the up-and-down moves, not their
actual probabilities. In other words, the true return of the underlying is
irrelevant. This is because we are assuming we can hedge this away. The
underlying may well drift, but this drift will affect our option and our stock
positions equally, so we will be indifferent.

So how do we interpret p? Let’s assume that p really is the probability
of an up move in the underlying. Then the expected value of the stock after
a time step is given by

pSu − (1 − p) Sd = pSu − (1 − p) Sd = S exp (rT)

(4.14)

That is, interpreting p as the probability of the stock moving up is
equivalent to assuming the stock grows at the risk-free rate. This is an ex-
ample of risk-neutral valuation: if we set up a hedged portfolio we can
always assume that the underlying grows at the risk-free rate. This is a very
useful trick because stock returns are very hard to measure and probably
close to impossible to predict, but we need to remember that it means all
of the answers we get will be true in this risk-neutral world and may not
apply in the real world. This is particularly important when we are tempted
to attach probabilistic interpretations to things.

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

52

OPTION TRADING

Next we generalize to more than one time step. In particular we want
to connect our values for u and d, to the distribution of the underlying re-
turns that we are considering. Actually we will only try to match the second
moment, the variance. We know that under risk-neutrality the mean can
assumed to be the risk-free rate, r, and we will for the time being ignore
higher order moments. The variance of the return can be written as

var(r) = E

(cid:2)

(cid:1)
r2

−(E(r))2

(4.15)

So from equation 4.14

var (r) = pu2 + (1 − p) d2 − ( pu + (1 − p) d)2

(4.16)

Now we set this equal to σ 2T and substitute the deﬁnition of p from

equation 4.12 to obtain

σ 2T = exp (rT) (u + d) − ud − exp (2rT)

(4.17)

To ﬁrst order in T, this equation has a solution

(cid:3)

u = exp

σ

(cid:3)

d = exp

−σ

(cid:4)

√
t
√
t

(cid:4)

(4.18)

(4.19)

These choices mean that we have matched the mean and standard de-
viation of the underlying price process. However, we have three parame-
ters to choose (u, d, and p) and only two moments to match. This means
we could have made an inﬁnite number of such choices. This choice is
“nice” because it is symmetric with respect to u and d, but it is in no way
fundamental or even the best choice when actually solving problems nu-
merically.

Now that we have speciﬁed the dynamics of the underlying we can
price the options. To do this we ﬁrst construct a tree of underlying prices
using the parameters speciﬁed by equations 4.12, 4.18, and 4.19. Then we
work backward through the tree, pricing the option at each node. An ex-
ample should make this process transparent.

Example We will construct a three-step tree to price a one-year option
on a stock that is initially priced at $100. This means that our time step is
four months or one third of a year. We also want to use a volatility of 0.3
and an interest rate of 0.05.
(cid:4)
(cid:3)
So we have u = exp

=
1
3
0.84, which leads to p = 0.505 from equation 4.12. This gives us enough
to construct our tree of underlying prices. This is shown in Figure 4.2.

= 1.19and d = exp

−0.3 ×

0.3 ×

(cid:5)

(cid:5)

(cid:3)

(cid:4)

1
3

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

53

168.133

141.14

118.911

118.911

100

100

84.10

84.10

70.73

59.48

FIGURE 4.2 The Evolution of the Stock Price in the Three-Step Binomial Tree

Note again that the probability of reaching each node does not appear
here. This tree shows only the possible levels of the underlying, not the
chances of these being reached.

To value the options we start at the terminal nodes, those on the far
right side. Here the option will be worth its intrinsic value. So in the case
of the vanilla call we are valuing here

C = Max (S − X, 0)

(4.20)

To get the value at the other nodes we probability weight these values

and then discount by the interest rate.

C = exp (−rt)

(cid:6)

pCup + (1 − p) Cdown

(cid:7)

(4.21)

This is exactly the same calculation that we did above in the toy exam-
ple of the one-period tree. Figure 4.3 shows this calculation for the top of
the tree.

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

54

OPTION TRADING

C = 68.133

C = exp (– 0.05 × 1/3)[0.505 × 68.133 + 0.495 × 18.911]

FIGURE 4.3 The Pricing of a Call Option at a Single Node in the Binomial Tree

C = 18.911

This process continues back through the tree until we reach the ini-
tial node. This gives the current value of the option. This is shown in
Figure 4.4.

Note that pricing the options is easy and is also easy to generalize. We
can clearly price puts by changing the intrinsic value calculation at the ﬁnal
node to

P = Max (X − S, 0)

(4.22)

Other payoffs can similarly be easily accommodated.
It is also straightforward to add the American exercise feature. This is
in sharp contrast to the differential equation–based methods where path
dependency can be very hard to deal with. All we need to do in the tree
is to check at each node whether the option is worth at least its intrinsic
value. So the node value for an American call is

C = Max(exp (−rt)

(cid:6)

pCup + (1 − p) Cdown

(cid:7)

, (S − X))

(4.23)

Changing the payoff is easy. Most of the difﬁculty in the tree approach
lies in constructing the tree of underlying prices. But this part of the pro-
cess can also be extended to allow for alternative asset prices (refer to the
references given at the end of this chapter for details).

It is important for a trader to understand how the value of an option
calculated in a tree converges to the “true” value as the tree becomes larger
(“true” is in quotes because in many cases the exact value is unknown and
had to be estimated by some type of numerical method. Generally, conver-
gence is examined by using European options as a test case, because in

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

55

68.133

43.049

25.956

18.911

C = 15.165

9.394

4.667

0

0

0

FIGURE 4.4 The Pricing of a European Call Option in the Binomial Tree

this case the true value can be calculated from the closed-form solution to
the BSM equation.).

As we would hope, in the limit of an inﬁnite number of nodes (or time
steps) the binomial tree converges to the BSM result. The proof of this
result is based on the fact that as the number of draws becomes large, a bi-
nomial distribution tends to resemble a normal distribution. However, the
result should not be particularly surprising, and the proof is not particularly
edifying, so we omit it here.

THE BLACK-SCHOLES-MERTON
(BSM) MODEL

If we already have gone through a perfectly acceptable method for pricing
options, why repeat the process? The tree model gives a simple, reason-
ably intuitive method for pricing an option. It can also form the basis for a
practical numerical algorithm. The BSM approach does not do this as well.

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

56

OPTION TRADING

Deriving the BSM differential equation is only half the problem; we then
need to solve it. However the BSM approach shows the meanings and in-
terrelationships between the Greeks (the dependencies of the option value
on the various model parameters) far more clearly. Return to our analogy
of pricing models as languages. It may be possible to say anything in any
language, but it is far easier to say some things in certain languages. There
are just some situations where the tree approach is more useful than the
differential equation approach, and vice versa.

There are many derivations of the Black-Scholes-Merton equation,
most of which focus heavily on the mathematics. They are typically not
aimed at traders who tend to have more practical applications in mind. We
must always remember that our goal is to identify and proﬁt from mispriced
options. How does the BSM formalism help us do this?

We saw in the previous section how to create a delta-hedged portfolio
and how useful this concept is. Here we will start from the assumption that
a trader holds a delta-hedged portfolio consisting of a call option and (cid:3)
units of short stock. Next we will apply our knowledge of option dynamics
to derive the BSM equation.

We hold the delta-hedged option position,

C − (cid:3)St

(4.24)

Where C is the value of the option, St is the underlying price at time,
t, and (cid:3) is the number of shares we are short. Over the next time step the
underlying changes to St+1. The change in the value of the portfolio is given
by the change in the option and stock positions together with any ﬁnancing
charges we incur by borrowing money to pay for the position. Over a single
time step the change in the option position is

C(St+1) − C(St)

The change in the hedge value is

−(cid:3)(St+1 − St)

And the amount it costs us to ﬁnance the position is

−r (C − (cid:3)St)

(4.25)

(4.26)

(4.27)

(To see why this is true we need to consider our cash ﬂows. We bought
the option, so we need to ﬁnance that cost but we shorted stock so we
receive money for this so over a single time step we gain r(cid:3)St from this.)

So the total change in the position value is

C(St+1) − C(St) − (cid:3)(St+1 − St) − r (C − (cid:3)St)

(4.28)

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

57

The change in the option value due to the underlying price change can
be approximated by a second order Taylor expansion. Also we know that
when “other things are held constant,” the option will decrease due to the
passing of time by an amount denoted by θ.

By saying this we have assumed that we need to consider second
derivatives with respect to price, but only ﬁrst derivatives with respect to
time. Why is this valid? The reason is that underlying price moves are a
source of risk. They are random (at least this is assumed here). The effect
of time is a cost. Time change is predictable.

Confusion abounds about this point. One of the worst trading decisions
an option trader can make is to conclude that selling options purely to
buy them back later when they “will be cheaper” is a good idea. Do these
people really think that they are the only people to realize that time passes?
We will later revisit the relationship between underlying price changes and
theta that resolves this confusion. But in general, when making a trading
decision you need to be correct and you also need to be different. Here the
rest of the market is well aware of the passing of time. Where is your edge?

So we get

(cid:3)(St+1 − St) +

1
2

(St+1 − St)2

∂ 2C
∂ S2

+ θ − (cid:3)(St+1 − St) − r (C − (cid:3)St)

(4.29)

Or, if we deﬁne the second derivative of the option price with respect

to the underlying as (cid:5), we obtain

1
2

(St+1 − St)2(cid:5) + θ − r (C − (cid:3)St)

(4.30)

Where (cid:5) is the second derivative of the option price with respect to
the underlying. Expression 4.30 gives the change in value of the portfolio,
or the proﬁt the trader makes when the stock price changes by a small
amount. It has three separate components.

1. The ﬁrst term gives the effect of gamma. The return is proportional to

half the square of the underlying price change.

2. The second term gives the effect of theta. The option holder loses

money due to the passing of time.

3. The third term gives the effect of ﬁnancing. We have already seen that

a hedged long option portfolio is equivalent to lending money.

We also see in Chapter 7 that, on average,
(St+1 − St)2 ∼= σ 2 S 2

(4.31)

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

58

OPTION TRADING

Where σ is the standard deviation of the underlyings returns, or volatil-

ity. So we can rewrite expression 4.30 as

1
2

σ 2 S 2(cid:5) + θ − r (C − (cid:3)St)

(4.32)

If we accept that this position should not earn any abnormal proﬁts be-
cause it is riskless and ﬁnanced with borrowed money, the expression can
be set equal to zero. Therefore the equation for the fair value of the option
is

1
2

σ 2S 2(cid:5) + θ − r(C − (cid:3)St) = 0

(4.33)

This is the famous Black-Scholes-Merton differential equation.

Before continuing, we need to make explicit some of the assumptions

that this informal derivation has hidden.

(cid:1)

(cid:1)

(cid:1)

In order to write down expression 4.24, we needed to assume the ex-
istence of a tradable underlying asset. In fact we assume that it can be
shorted and the underlying can be traded in any size necessary without
incurring transaction costs.
Expression 4.27 has assumed that the proceeds from the short sale can
be reinvested at the same interest rate at which we have borrowed to
ﬁnance the purchase of the call. We have also taken this rate to be
constant.
Expression 4.29 has assumed that the underlying changes are continu-
ous and smooth.

But something that we have not made any assumptions about at all is
whether the underlying has any drift, any return. This is remarkable. We
may naively assume that an instrument whose value increases as the un-
derlying asset rises would be highly dependent on its drift. However, the
effect of drift can be negated by combining the option with shares in the
correct proportion. As the drift can be hedged away, the holder of the op-
tion is not compensated for it.

However, note that while the price change does not appear in equation
4.33, the square of the price change does. So the magnitude of the price
changes is central to whether or not the trader makes a proﬁt with a delta-
hedged position. This result holds as long as the variance of returns is ﬁnite.
With appropriate ﬁnal conditions, equation 4.33 holds for a variety of
instruments: European and American options, calls and puts, and many
exotics. It can be solved with any of the usual methods for solving partial
differential equations.

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

59

In this exercise we have derived a form of the BSM equation by work-
ing backward from our trader’s knowledge of how options react to changes
in underlying and time. In doing so, it has given us what we need to know
to trade options from the point of volatility.

It is perfectly acceptable to make simplifying assumptions when de-
veloping a model. It is totally unacceptable to make assumptions that are
so egregiously incorrect that the model is useless, even as a basic guide.
So before we go any further, we look at how limiting our assumptions
really are.

Existence of a Tradable Underlying We assumed that the underly-
ing was a tradable asset. While the BSM formalism has been extended to
cases where this is not true, notably in the pricing of real options, we will be
primarily concerned with options on equities and futures, so this assump-
tion is not restrictive. However on many optionable underlyings liquidity is
an issue, so “tradable” is not always a clearly deﬁned quality. For an option
to be priced in this framework we must be able to dynamically hedge so
liquidity must always be present in the size necessary.

The Existence of a Single, Constant Interest Rate There is really
no such thing as an interest rate. Interest rates have a bid/ask spread. We
cannot invest the proceeds of a sale at the same rate that we borrow at. It
is possible to modify the BSM formalism to allow for this but it makes the
equations intractable. Further, interest rates are not constant. This should
be obvious as options on interest rate futures and bonds are very active
and these would be worthless if interest rates had no volatility.

We generally do not need to take these effects into account because for
short dated options, the risk due to interest charges (rho) is insubstantial
in comparison to other risks. Further, rho can often be hedged either by
trading interest rate futures or option boxes.

Absence of Dividends We assumed that the underlying pays no divi-
dends or any other income, or has any costs associated with it. To see this,
note that in equation 4.27 we associated the risk-free rate, r, with both the
call premium and the hedge value (cid:3)S. We could instead associate another
rate with this second term.

(cid:1)

(cid:1)

If the stock pays a dividend yield, q, this last term would need to be
associated with r − q instead.
The short seller of a stock rarely receives the full proceeds of the sale
for investment, as fees must be paid to borrow the stock. This can be
accounted for synthetically by assuming an extra dividend yield, q, on
the underlying.

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

60

(cid:1)

OPTION TRADING

If the underlying was a physical commodity that required storage at
a rate ofq *, the rate associated with the hedge would need to be in-
creased to r + q*.

If the underlying pays a discrete dividend (a more sensible assumption
than a dividend yield for an individual stock), we can modify the approach
by replacing the underlying by the underlying minus the discounted value
of the dividend.

S → S − D exp(−rtd)

Where td is the time until the dividend, D, is paid. This complicates the form
of the equations, but does not really change the spirit of the argument.

Ability to Short the Underlying We also assumed that the under-
lying asset could be shorted. This is not a problem where the underlying
is a future but when it is a stock, shorting is often more difﬁcult. During
the 2008 ﬁnancial crisis large numbers of stocks were illegal to short. This
completely breaks the replication argument.

Volatility Is Constant We have assumed that volatility is a constant,
neither a function of time nor the underlying price. Not only is this untrue,
but we will be actively trying to trade these changes. There are models
that explicitly take into account volatility changes. However, we choose to
recognize this limitation and learn to use the BSM model anyway. This is
consistent with our philosophy of the model as a framework for organizing
our thoughts rather than as an accurate depiction of reality.

Assumptions about the Distribution of Returns We have as-
sumed that the underlyings changes are continuous so we can continu-
ally adjust our hedge. This is not true. Sometimes the underlying has vast
jumps. For example, it is not uncommon for the shares of a biotech com-
pany to jump by 70 to 80 percent in one day. Modiﬁcations have been made
to the BSM formalism to price options in these circumstances (and in-
deed while our derivation of the BSM equation will fail in the presence of
jumps, other derivations are still possible), but this is not really the point.
These jumps cannot be hedged and the replication strategy fails utterly. We
have to learn to hedge this risk with other options. This is the concept of
semistatic hedging that traders need to use in practice.

We assumed that volatility is the only parameter needed to specify the
distribution of the underlying returns. The mean can be hedged away and
we have ignored higher-order moments. This is the same as assuming a nor-
mal return distribution or a log-normal price distribution. This is incorrect
and is often cited as the biggest failing of the BSM paradigm.

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

Pricing Models

61

In some ways we can compensate for this failing through the use of
a different implied volatility for each option. We revisit this point in some
detail in Chapter 8. But we still need the square of the returns to be ﬁnite
before any of the BSM derivation is mathematically well-deﬁned. We need
the return variance to be well-deﬁned. As we discuss in Appendix A, some
perfectly sensible looking distributions do not have this property. In fact,
the Cauchy distribution has no well-deﬁned moments at all.

However, in practice we will never deal with populations, we will deal
with samples, and all samples have well-deﬁned variances. This is one
of the limits of the BSM model. It may not be philosophically or mathe-
matically consistent, but it should be good enough for us to estimate the
value of an option from the data we have available. And it is certainly good
enough to estimate the relative value of two options. For example, it is very
likely that we have made errors that make our estimate of the one-month
Microsoft 35 call value incorrect. But it is also highly probable that those
same errors impact the price of the 30 call in much the same way, so that
our estimate of the spread value is much more robust.

Estimating the volatility of the underlying and hence the value of op-
tions from data sampled from an unknown (and probably unknowable) dis-
tribution is sensible trading practice. People make these types of estimates
all the time. Most of the estimates and valuations we make in life are far
worse than this. However, using this type of estimation for risk manage-
ment is a disastrous idea. Never think you know enough about the distri-
butions to make statements of the probabilities of extreme moves. This is
of course inconsistent, but you will just need to get over that.

Much of the remainder of this book looks at what happens to option
prices in the “real world,” where these assumptions hold to varying degrees
but certainly never perfectly.

SUMMARY

(cid:1)

(cid:1)
(cid:1)

(cid:1)

(cid:1)

(cid:1)

A model is a framework for simplifying the world. It is meant to leave
some things out.
The assumptions behind the model need to be remembered at all times.
Option pricing models depend on the idea that the directional risk of
the underlying can be hedged.
The magnitude of the underlying price moves cannot be hedged and
are of utmost importance to an option trader.
Option pricing models are most effective for identifying relative price
discrepancies.
Option pricing models are least effective as risk-management tools.

P1: OTA
c04

JWBT294-Sinclair

May 5, 2010

7:13

Printer: Courier Westford, Westford, MA

62

