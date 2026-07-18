P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

C H A P T E R 9

General
Principles of
Trading and
Hedging

T o be a good option trader, one must ﬁrst be a good trader. Sometimes

the particular complexities of managing an option position can blind
us to this fact. In order to be successful, we have to put ourselves in

situations where we can buy low and sell high.

Humans have been trading forever. Despite this, there is no consen-
sus about what good trading practices are. Perhaps when it comes to
speciﬁcs this is to be expected. By its nature successful trading can de-
stroy the anomalies that make it possible. However, at a more general level
we can state the essential characteristics that all successful trades must
have. Further, it is almost certainly a better idea to improve upon a method
that others have found to be successful than to try to ﬁnd something
completely new.

I want to emphasize the place of this chapter. This is meant to comple-
ment innate trading skill, which I certainly believe exists. I do think that
a solid grasp of the quantitative analysis of probability and strategies can
beneﬁt any trader, but knowing all of these things is not enough to make a
good trader. Traders already do a lot of quantitative analyses, often subcon-
sciously. Good traders can read patterns and prices in ways that statistical
analysis still ﬁnds too hard. As I have stated several times, measurements in
markets are very context-dependent, and a good trader often has keen in-
sight into what variables are currently important. Too many quantitatively
driven traders dismiss the decisions of intuitive traders as merely arbitrary
and little more than guesswork. But at least some intuitive traders make
very thorough analyses of the situations they see. That this is subjective
is generally because it is the best or only way to quickly amalgamate the

153

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

154

OPTION TRADING

data, place it into context and produce a conclusion. Granted, many more
traders think they have this skill than actually do, but we should never
totally dismiss the idea. Some intuitive traders, like some statisticians or
some scientists, are not very good. They are irrational or even just stupid.
But for those who are not, I hope this chapter helps them a little.

This chapter is about general trading principles. We may use option
examples in places, but the concepts are more broadly applicable. The
speciﬁcs of trading options will be covered in later chapters.

EDGE

You must have a deﬁnite source of edge. This is something that gives your
trades positive expected value. Very loosely speaking, for something to be
a source of edge it must be correct and not widely known. This second part
is often forgotten. If you know only what others know, this is valueless. It
will already be priced into the market. This is why, even if I was so inclined,
it would be impossible for me to give you a recipe for proﬁtable trades. The
publishing of the recipe would render the trades generated from it almost
immediately useless.

Looking for positive expected value is not the same as making only
trades that we expect to win. This ﬂawed thinking leads to the nonsense,
“You only have to win more often than you lose.” This is simply wrong. The
winning percentage of a trader is not enough to know if he has been, let
alone will be, successful. A similar error is perpetrated by those who refuse
to buy options, on the basis that most expire out-of-the-money. This is a
mistake made by even the most experienced traders. Jim Rogers, commod-
ity trader extraordinaire and cofounder of the Quantum fund with George
Soros, is quoted as follows in Market Wizards by Jack Schwager:

I don’t buy options. Buying options is another fast way to the
poorhouse. Someone did a study for the SEC and discovered that
90 percent of all options expire as losses. Well, I ﬁgured out that
if 90 percent of all long option positions lose money, that meant
that 90 percent of all short option positions make money.∗

I do not know what SEC study Rogers refers to. The 90 percent ﬁg-
ure he gives may be true, but it is irrelevant. Proﬁtability is the important
thing to consider, not winning percentage. The 10 percent of winning trades

∗Jim Rogers, In Jack D. Schwager, Market Wizards: Interviews with Top Traders,
New York: HarperBusiness (1993).

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

General Principles of Trading and Hedging

155

might have won so much that they made more money than the 90 percent of
losing trades lost. Similarly, when considering a potential trade, expected
value is the crucial metric, not the percentage of winning trades.

Equally incorrect is the adage, “Let your proﬁts run and cut your losses
short.” This is based on the ﬂawed idea that if your winners are bigger than
your losers, all will be well. But this is not true if your losses sufﬁciently
outnumber your winners.

The important metric is expected value. Expected value is deﬁned as
the probability-weighted value of the payoffs, summed over all possible
outcomes. For example, in the case of a trade that can have only two out-
comes,

EV = Pr (win) × payoff (win) + Pr (loss) × payoff (loss)

(9.1)

So if someone has offered us a bet on the toss of a fair coin, where he
will pay us $1.10 if we win and we pay only $1.00 if we lose, our expected
value is 0.5 × 1.1 − 0.5 × 1 = 0.05. So we expect to win 5 cents, on average,
when we play this game. As this is greater than zero this is a good trade for
us. Note that in no single playing of the game will we win 5 cents. We will
either win $1.10 or lose $1. Expected value is an average.

This is the essence of good trading: ﬁnding, making, and managing
trades with positive expectancy. Everything else: news, business condi-
tions, macroeconomics, technical analysis, psychology, and so on, must be
subservient to this concept. A good trade is identical to one with positive
expected value. Further, a good trader should be prepared to put on any
trade if the price is good enough. For example, even if you think volatil-
ity will increase, you should be prepared to sell options if you get enough
edge.

(cid:1)

If your trades have positive expectancy you will succeed. If not, you
will not.

You must have some idea why a particular trade has positive expected
value. Back-testing an idea will show you that something has worked in
the past, but there are an inﬁnite number of combinations of trade ideas,
parameters, and products. Obviously some of these will have produced
successful trades in the past. We need to know why they will do so in
the future. This gives us conﬁdence, but also tells us when to stop a par-
ticular trade. If you have no knowledge of why something worked in the
ﬁrst place, it is very tough to know that it has stopped working. Evaluating
its diminishing effectiveness just from watching the results can be expen-
sive and is also often difﬁcult, as all trades will go through bad stretches.

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

156

OPTION TRADING

How can you distinguish between a broken trade and a temporary bad run
if you never really understood why the trade worked?

For example, let’s consider market making. As we see in Chapter 10,
this is a very complex trading operation where every trade’s attractiveness
will be contingent on the market maker’s position. One market maker may
be desperate to do a particular trade while another (equally good) market
maker may be totally uninterested. This alone makes market making a very
difﬁcult thing to back test. It is also hard to estimate if a particular trade
would have gone to a given trader. Just because you want to buy at the bid
does not mean you can.

However, there is a very clear theoretical reason why market making
should be successful. If the mid-market price of a liquid option is 10 and
the bid is 9, then if we can buy at the bid we are buying below what the
market thinks is its value. Similarly by selling at the offer we are getting a
slight edge to the market’s idea of fair value. So every trade we do should
have a clearly identiﬁable value: the mid-market price.

So when the minimum tick size for SPY options decreased from $0.05
to $0.01, this was a very clear sign to market makers that their fundamental
source of edge had changed, possibly even disappeared.

Most situations are not this clear cut. Generally, you gain conﬁdence
in your edge by using a combination of back-testing, seeking the reason for
the trade and its realized proﬁts.

Things become more complicated once a trade is made. Generally our
trades are more nuanced than coin ﬂips. We will have chances to modify
our position as the trade plays out. This leads to the concept of hedging.

HEDGING

A hedge is a trade that we enter in order to somehow offset an existing
position. For example, imagine that we buy the 100 call because its implied
volatility is cheap. However, this makes us synthetically long the underly-
ing, so we sell some of the underlying short in order to mitigate our direc-
tional exposure. This is a hedge. We see in Chapter 4 that this idea is at the
core of option pricing, but when should we hedge trades in general? We
need to have an understanding of hedging concepts, so we can deal with
the complexities that will occur in real trading situations.

Ideally, we hedge all of the risks except those that we explicitly want
to be exposed to. In practice this is seldom possible. Even most trades that
we think of as arbitrages will have some minor difference in contact spec-
iﬁcations. This exposes us to risk. Also common is the situation where a
hedging instrument is available, but we have to weigh the beneﬁts of hedg-
ing a risk against the costs of executing and managing another instrument.

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

General Principles of Trading and Hedging

157

There are a few situations where we should always at least consider

hedging.

(cid:1)

(cid:1)

(cid:1)

(cid:1)

We enter a trade that has multiple sources of risk and we only have
positive expectation with respect to one of these. Directionally hedging
an option trade to isolate the volatility exposure is an example of this
situation.
Our exposure has grown too big. This could happen as a result of losses
in other parts of your portfolio, or it could occur when one position
performs unexpectedly well. If you originally wanted a position to ac-
count for a certain percentage of your risk, you should consider rebal-
ancing when it signiﬁcantly exceeds this.
We can enter a hedge for no cost. For example, in times of market tur-
moil, it has sometimes been possible to enter long put or call spreads
for zero cost or even a credit. This is a great situation. These spreads
will probably be a long way out of the money. They have a low proba-
bility of making money. But they could pay off, and they cost nothing.
It is like being given free lottery tickets. Such situations happen less
often than they used to, but they still occur, particularly in pit-traded
products.
The hedge was part of the original trade plan. Sometimes we do certain
trades because we are reasonably conﬁdent that an offsetting trade will
present itself before expiration. In 1997, around 11 A.M. London time,
a customer would buy several thousand 20 delta DAX puts in clips of
one hundred. Once we had noticed this pattern we would have a few
hours each morning to work at buying puts on the bid, knowing that
our hedge would appear later. These situations occur frequently, and
give market makers a signiﬁcant source of proﬁt.

All hedging decisions need to be made on the basis of a risk-reward
tradeoff. And as soon as risk is introduced to a situation, personal prefer-
ences matter. What is seen as an unwanted risk by some traders will be
welcomed by others. For a market maker, inventory is a source of risk that
he will pay to remove, but for a position trader inventory is necessary to
make money.

But sometimes we just have a bad position. Part of the art of trading is
recognizing this case and knowing when it is time to start again. In some
types of trading this is all that position management is: merely a matter
of knowing when to take proﬁts and when to stop ourselves out of a bad
position. Option positions are far more complex as they present us with
multiple risks. In fact the ﬂexibility they offer us in being able to tailor our
position to exact views of the market (for example, we might forecast that
the underlying will rally slowly, both implied and realized volatilities will

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

158

OPTION TRADING

decrease, interest rates will remain stable, but a special dividend will be
declared) can mean that we are complicit in getting ourselves into overly
complex situations. Keeping things as simple as possible is a good idea in
most situations. Option traders in particular have a tendency to fall into the
trap of overcomplication.

So, no matter what our views are and how certain we are in their cor-
rectness, we need always to be absolutely clear what it is we are trying to
achieve, when we will admit we are wrong and what we will look to do to
adjust our position as circumstances change. By deﬁnition, unforeseen cir-
cumstances cannot be predicted, however some contingency planning is
always possible and the more it is done, the more effective it will become.

TRADE SIZING AND LEVERAGE

Volatility of a P/L is bad for several reasons. First, high volatility can make
it much harder to know the real amount of edge we have as results will have
more randomness associated with them. Secondly, high volatility leads to
larger drawdowns. This gives a limit to the amount of leverage that we can
safely employ. We may think that a positive expected return will eventually
overwhelm any negative effects due to volatility, but quite the opposite is
true. Volatility is dangerous. If we do not correctly account for the effect
of volatility we will lose all of our bankroll, regardless of long-term expec-
tation. This issue is known as Gambler’s Ruin.

Gambler’s Ruin

How much should we bet on a game of chance? This is a very old question
and asking it has led to the development of much of probability theory. We
will work our way into the general problem by considering a very simple
game.

Our model game is one where we win one dollar with probability, p,
and lose one dollar with probability, 1 − p. As we saw above, the expected
value of a single play is given by the probability weighted average of the
outcomes.

EV = p × $1 − (1 − p) × $1

(9.2)

For example, in a game where p = 0.55, our expected value is ten cents.
Each time we play with a dollar we can expect to win ten cents. In the
absence of any other more compelling opportunities this is a game that we
will want to play. And we will want even more to be able to play the game
repeatedly. But what proportion of our fortune should we bet on each play?

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

General Principles of Trading and Hedging

159

y
c
t
p
u
r
k
n
a
B

f
o
y
t
i
l
i

b
a
b
o
r
P

1.2

1

0.8

0.6

0.4

0.2

0

1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

Number of Trials

FIGURE 9.1 The Probability of Going Bankrupt, When We Have a 55 Percent
Chance of Winning and Are Betting Our Entire Bankroll

If we risk our entire fortune we could make a lot of money. But we
also will be bankrupted by a single loss. In N trials, our chance of being
bankrupted is

P (bankrupt) = 1 − pN

(9.3)

This is shown in Figure 9.1.
So even though we can have positive expected value, the fact that we
can lose any particular game means we will eventually lose. The volatility
has beaten the edge. This prospect is not particularly appealing, but if we
bet very small we will not make any money at all. Clearly the best fraction
is somewhere in the middle. So we imagine that we bet some fraction, f ,
of our bankroll on each bet. We also generalize our game to one where we
increase our bankroll by W percent after a win and decrease it by L percent
after a loss. Now our single-play expected value is given by

EV = fpW − f (1 − p) L

(9.4)

It is clear from equation 9.4 that the expected value of the bet is in-
creasing with f . That is, the larger the proportion of our wealth we bet,
the higher our expected value. But this takes no account of risk. Expected
value is not the same thing as the expected growth of our wealth. Expected
value is a good metric for determining the desirability of any single bet, but
it does not tell us how our wealth will grow. This is our real object of inter-
est: the growth of our bankroll. This distinction is important.

A problem with expected value is that it ignores the relative likelihood
of the bet outcomes. The game above where we win a dollar 55 percent of

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

160

OPTION TRADING

the time and lose a dollar 45 percent of the time, has an expected value of
ten cents. A game where we win $999,999,999, 0.00000011 percent of the
time and lose a dollar 99.99999989 percent of the time also has an expected
value of ten cents. Would anyone really be indifferent to these two games?
The ﬁrst game is a slightly biased coin ﬂip. In the second case, if you won
you would be one of the richest people on earth, but the chances of winning
are inﬁnitesimal. The expected outcome of the second game would be for
your bankroll to shrink by a dollar each time you played. If your bankroll
was $100 and you played 100 times, you would expect to be broke even
though your expected value was 0.1 × $100 = $10.

The fact that maximizing expected value might not be appropriate was
ﬁrst considered by Nicholas Bernoulli in 1713, and was solved indepen-
dently by his brother Daniel in 1738, and by Gabriel Cramer in 1728. It is
referred to as the St. Petersburg Paradox and is posed in the form of a
proposition bet.

We play a game where we toss a fair coin until a head appears. If it
appears on the Nth toss we win 2N dollars. How much should we pay to
play this game?

The expected value of this game can be calculated simply by consider-

ing the two possibilities at each time step.

E [B] =

1
2

× 2 +

1
4

× 4 +

1
8

× 8 +

1
16

× 16 + . . . = 1 + 1 + 1 + 1 + . . . = ∞
(9.5)

But in the real world it is highly unlikely that anyone would pay an in-
ﬁnite amount of money to play a game that pays 2 dollars about half the
time. It is clear that much of the value of the game comes from exceed-
ingly unlikely scenarios that pay off enormous amounts. The probability
distribution of the payoffs is shown in Figure 9.2.

y
t
i
l
i

b
a
b
o
r
P

0.6
0.6
0.6

0.5
0.5
0.5

0.4
0.4
0.4

0.3
0.3

0.2
0.2

0.1
0.1

0
0

2

4

6

8

10

12

14

16

18

20

22

24

26

28

Payoff

FIGURE 9.2 The Probability Distribution of Results of the St. Petersburg Game

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

General Principles of Trading and Hedging

161

The paradox challenges the idea that people evaluate risky proposi-
tions in terms of expected value. Instead we will explicitly consider the
growth of our bankroll after repeated iterations of the game. (This isn’t ex-
actly the Bernoulli solution. He introduced the idea of utility. What we do
is equivalent to choosing a utility function that maximizes growth, which is
the outcome we were looking for.) Considering bankroll growth to be the
important variable, leads us to the famous (among gamblers, at least) Kelly
Criterion.

Let’s return to our game above where at each play we stand to lose
L percent or win W percent. So if our initial wealth is B0, after a win this
increases to

and after a loss it drops to

B = B0 (1 + f W )

B = B0 (1 − f L)

(9.6)

(9.7)

More simply, each time we win we multiply our bankroll by (1 + f W)
and when we lose we multiply our bankroll by (1 − f L). So for n wins and
m losses the gain factor (the factor we multiply our starting bankroll by) is

G( f ) = (1 + f W )n (1 − f L)m

Or per trade we get

G( f )

1

n+m ≡ g ( f ) = (1 + f W ) p (1 − f L)q

(9.8)

(9.9)

where p = n/(n + m) is the probability of a win and q = m/(n + m) is
the probability of a loss. As n + m tends toward inﬁnity, this becomes the
geometric mean of the gain. For this value of g, the value of our bankroll
after n + m games is given by

B = B0gn+ m

(9.10)

To ﬁnd the value of f such that we maximize g, we differentiate with

respect to f and set this equal to zero.

∂g
∂ f

= pW (1 + f W ) p−1 (1 − f L)q − q L (1 + f W ) p (1 − f L)q−1

(9.11)

So at the maximum

0 = pW (1 − f L) − q L (1 + f W )

(9.12)

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

162

OPTION TRADING

which has the solution

f =

pW − q L
W L

(9.13)

This is the proportion of our bankroll that increases our wealth the
most and the fastest. (We could also work with the gain directly and show
that the same result occurs from trying to maximize the mean of the loga-
rithm of the gain.). Trading more than this amount will reduce the expected
bankroll and if we trade more than twice the Kelly fraction our growth rate
will turn negative.

Example of Kelly Sizing

Consider the two examples above, which both had an expected value of
ten cents. In the ﬁrst we had a 55 percent chance of winning a dollar and a
45 percent chance of losing a dollar. Let’s assume an initial bankroll of $100
(there is a slightly different form of the Kelly criterion if gains and losses
are expressed in absolute dollar terms). Now equation 9.13 implies

f =

0.55 × 1 − 0.45 × 1
1 × 1

= 0.1

In the second case we had a 0.00000011 percent chance of winning
$999,999,999 and a 99.99999989 percent chance of losing a dollar. Here
equation 10.13 implies

f =

0.0000000011 × 999999999 − 0.9999999989 × 1
999999999 × 1

≈ 1 × 10−10

The concept of expected value might not be able to differentiate be-
tween these bets, but the Kelly criterion can, as the expected growth of the
portfolio will be very different in these cases.

Generally in ﬁnance, the results of our trades will not be as simple as
the “bets” we have looked at so far. However this analysis can be easily
extended to cover trades with continuous outcomes.

The Kelly criterion is not the only possible scheme for trade sizing. As it
involves a utility choice (a speciﬁcation of risk appetite), it is quite possible
that a trader might not be comfortable with certain aspects of Kelly sizing.
For example, the results might be uncomfortably volatile. It is also possible
that a trader might not be interested in making the most money in the long
run. Perhaps short-term results are of more relevance.

But a reason often given for dissent is that using Kelly requires ac-
curate estimates of trade win probabilities and win amounts, and that

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

General Principles of Trading and Hedging

163

these numbers are never correct. This objection is irrelevant for several
reasons.

(cid:1)

(cid:1)

All trading requires these estimates. To make a trade at all means that
the trader thinks it has positive expected value. How can he reach this
conclusion without estimates for win probabilities and amounts? Equa-
tion 9.1 (expected value) needs the same inputs as equation 9.13 (the
Kelly criterion). Even the most nonquantitative trader should be able
to come up with some range of estimates if pushed hard enough.
Even if a trader does not want to scale his trades by using the Kelly
criterion, it still exists. It speciﬁes an optimal leverage level. The math-
ematics is indisputable: if you trade more than this amount, then in the
long run your growth rate will decline. This applies to any bankroll, not
just one traded according to Kelly, just as the law of gravity applies to
someone even if they have no idea of the mass of the earth.

SCALABILITY AND BREADTH

Some proﬁtable trades just do not turn up often enough to be concerned
about. A coin that turns up heads 51 percent of the time, and that can be
tossed once a day, is much more valuable that one that shows 75 percent
heads, but can be used only once a year. Look for small edges that can be
applied across many products rather than specialized “killer” edges that
have limited applicability across product class or time.

Scalability within Products

Some products are just not big enough to be worth trading. For example,
the VIX futures only trade a few thousand contracts a day. It is very hard to
make any serious money unless you can trade a decent amount of size. Ob-
viously this amount will be dependent on your bankroll and some products
may be appropriate for beginning traders or for those backing themselves,
but not for larger ﬁrms.

This is often forgotten. Mark Cuban made this mistake when he pro-
posed setting up a sports gambling hedge fund. On November 27, 2004,
he stated in his blog (www.blogmaverick.com) that he intended to start
a sports gambling hedge fund. He was convinced that there were some
people who had the ability to proﬁtably bet on sports. There are, but that
misses a more important point. It is simply impossible to make a signiﬁ-
cant amount of money doing this. Even ignoring the fact that successful
gamblers routinely have their bets refused or their accounts closed, the

P1: OTA
c09

JWBT294-Sinclair

May 5, 2010

7:18

Printer: Courier Westford, Westford, MA

164

OPTION TRADING

casinos and gambling web sites will not take enough money for a gambler
to make a decent return.

Let’s assume our hedge fund is running a baseball operation. The major
leagues have 30 teams and they each play 162 regular season games. This
gives 2,430 games (each team plays 162 games, but we need two teams to
make a game, so the total is 162 × 30/2). Bets are widely available on the
game winner and on the total, so we have 4,860 opportunities to ﬁnd good
bets. Let’s be optimistic and say we bet on half of these games. Generally a
casino would take a $5,000 bet on a regular season game. If we have a good
system for placing bets, we might be able to place $20,000 on each bet by
hitting several casinos at the same time. If we can make 5 cents proﬁt for
each dollar wagered we would make

Proﬁt = 2,430 × 2 × 0.5 × 0.05 × $20,000 = $2.43 million

Now consider that the hedge fund manager would receive only 20 per-
cent of this money, or $486,000. This is certainly a nice income, but is there
really any point starting a hedge fund that can only make this amount of
money?

A lot of these numbers are not much better than wild guesses. The edge
of 0.05 could easily be wrong. So could the percentage of games we bet on.
This does not change the main point. It is not important that Mark Cuban
was wrong here (he has been right enough that he has no reason to care
what I think about him). The point is that breadth is as important as quality
when we are assessing a strategy. Furthermore, this type of “back of the
envelope” calculation is essential when contemplating whether to enter a
new trade. Often we can do no better than provide rough estimates, but the
process is essential. In this example, ﬁve minutes was enough to convince
me not to go any further. The fact that Mr. Cuban has still not launched the
fund may mean that he has reached the same conclusion.

SUMMARY

(cid:1)
(cid:1)

(cid:1)
(cid:1)
(cid:1)
(cid:1)

Trades need to have positive expected value.
The fundamental reason for the positive expected value must be un-
derstood.
Hedging is designed to isolate risks.
High volatility is more dangerous than low expected value.
Correct trade size is a function of both edge and variance.
A strategy’s breadth is usually its ultimate limiting factor.

