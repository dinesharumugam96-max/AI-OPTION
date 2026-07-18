Volatility Spreads

To take advantage of a theoretically mispriced option, it is necessary to hedge the
purchase or sale of the option by simultaneously taking an opposing market position. In
the examples in Chapter 5, the opposing market position was always taken in the
underlying instrument. It is also possible to hedge an option position with other options
which are theoretically equivalent to the underlying instrument. For example, suppose
we feel a certain call with a delta of 50 is underpriced in the marketplace. If we buy 10
calls, giving us a total delta position of +500, we can hedge our position in any of the
following ways:

Sell five underlying contracts

* Buy puts with a total delta of -500

“+ Sell calls, different than those which we purchased, with a total delta of +500

Combine several of these strategies, such that we create a total delta of -500

With many different calls and puts available, as well as the underlying contract,
there are many different ways of hedging our ten calls. Regardless of which method we
choose, each spread will have certain features in common:

“+ Each spread will be approximately delta neutral.

«+ Each spread will be sensitive to changes in the price of the underlying

instrument.

* Each spread will be sensitive to changes in implied volatility.

“+ Each spread will be sensitive to the passage of time.

Spreads with the foregoing characteristics fall under the general heading of volatil-
ity spreads. In this chapter we will define the basic types of volatility spreads and look
at their characteristics, initially by examining the expiration values of the spread, and
then by considering the delta, gamma, theta, vega, and rho associated with each spread.

Before defining the primary types of spreads, it should be noted that spreading
terminology is not uniform. Traders sometimes use different terms when referring to the
same spread; they sometimes use the same term when referring to different spreads. An
attempt has been made to use the most common terminology, but alternative spread
definitions are also given where appropriate.

137


138 Chapter 8
BACKSPREAD
(also referred to as a ratio backspread or long ratio spread)

A backspread is a delta neutral spread which consists of more long (purchased) options
than short (sold) options where all options expire at the same time. In order to achieve
this, options with smaller deltas must be purchased and options with larger deltas must
be sold. A call backspread consists of long calls at a higher exercise price and short calls
at a lower exercise price. A put backspread consists of long puts at a lower exercise price
and short puts at a higher exercise price.

Typical backspreads and their values at expiration are shown in Figures 8-1 and
8-2. (These, and the example spreads in the following sections, are taken from the
option evaluation table in Figure 8-20.) In each case, a move away from the long
option’s exercise price will increase the value of the spread. Depending on the type of
backspread, movement in one direction may be preferable to movement in the other
direction. In a call backspread the upside profit potential is unlimited; in a put
backspread the downside profit is unlimited. But the primary consideration is that some
movement will occur. If no movement occurs, a backspread is likely to be a losing
strategy.

Typically, a backspread is done for a credit. That is, the amount of premium
received for the sold options is greater than the premium paid for the purchased options.
This ensures that the backspread will be profitable if the market makes a large move in
either direction. If the market collapses in the case of a call backspread, or the market
Figure 8-1: Call Backspread

sell the buy the
lower higher
exercise exercise
price price
% long 30 March 105 calls (24)
A short 10 March 95 calls (78)
long 25 June 110 calls (23)
short 10 June 100 calls (51)


Volatility Spreads 139
Figure 8-2: Put Backspread
buy the sellthe ~
lower higher
exercise exercise
price price
res i long 80 March 90 puts (-6)
om ; short 10 March 100 puts (-48)
long 45 June 95 puts {-30)
short 30 June 100 puts (-46)
explodes in the case of a put backspread, all options will expire worthless and the trader
will keep the credit from the initial transaction.

A trader will tend to choose the type of backspread which reflects his opinion about
market direction. If he foresees a market with great upside potential, he will tend to
choose a call backspread; if he foresees a market with great downside potential he will
tend to choose a put backspread. He will avoid backspreads in quiet markets since the
underlying contract is unlikely to move very far in either direction.

RATIO VERTICAL SPREAD
(also referred to as a ratio spread, short ratio spread,
vertical spread, or front spread)
A trader who takes the opposite side of a backspread also has a delta neutral spread, but
he is short more contracts than long, with all options expiring at the same time. Such a
spread is sometimes referred to as a ratio spread or a vertical spread. However, these
terms can also be applied to other types of spreads. In order to avoid later confusion, we
will designate the opposite of a backspread as a ratio vertical spread.

Typical ratio vertical spreads, and their expiration values, are shown in Figures 8-3
and 8-4. From these graphs we can see that a ratio vertical spread will realize its
maximum profit at expiration when the underlying contract finishes right at the short
(sold) option’s exercise price. Since a ratio vertical spreader assumes the opposite risks
of a backspreader, his risk is unlimited on the upside in a call ratio vertical spread, and


140 Chapter 8
Figure 8-3: Call Ratio Vertical Spread
long 20 March 95 calls (78)
short 30 March 100 calls (51)
= long 10 June 95 calls (67)
° short 30 June 110 calls (23)
°
buy the sell the
lower higher
exercise exercise
price price
Figure 8-4; Put Ratio Vertical Spread
, . long 20 March 95 puts (-21)
: short 60 March 90 puts (-6)
long 15 June 105 puts (-62)
= short 20 June 100 puts (-46)
fo]
a ,
sell the buy the
lower higher
exercise exercise
price price


Volatility Spreads 14]
unlimited on the downside in a put ratio vertical spread. While a ratio vertical spreader
expects the market to remain relatively stable, he will tend to choose either a call or put
ratio vertical spread in order to limit his losses if he is wrong. If he is primarily worried
about a swift rise in the market, he will choose a put ratio vertical spread; if he is
primarily worried about a swift fall in the market, he will choose a call ratio vertical
spread. In both cases, if the market does make a big move, his loss will be limited since
the calls can only collapse to zero if the market falls, and the puts can only collapse to
zero if the market rises.
STRADDLE

A straddle consists of either a long call and a long put, or a short call and a short put,
where both options have the same exercise price and expire at the same time. If both
the call and put are purchased, the trader is said to be long the straddle; if both options
are sold, the trader is said to be short the straddle. Typical long and short straddles, with
their expiration values, are shown in Figures 8-5 and 8-6.

While most straddles are executed with a one-to-one ratio (one call for each put),
this is not a requirement. A straddle can also be ratioed, so that it consists of unequal
numbers of calls and puts. Any spread where the number of long market contracts (long
calls or short puts) and short market contracts (short calls or long puts) are unequal is
considered a ratio spread. The most common types of ratio spreads are backspreads and
Figure 8-5: Long Straddle

buy ‘
= calls and puts
© at the same
oO exercise price
long 10 March 100 calls (51) long 10 June 95 calls (67)
long 10 March 100 puts (-48) long 25 June 95 puts (-30)


142 Chapter 8
Figure 8-6: Short Straddle
short 30 March 105 calls (24) short 20 June 100 calls (51)
short 10 March 105 puts (-75) short 20 June 100 puts (-46)
o
% Y calls and puts
S at the same
; exercise price
ratio vertical spreads. But other spreads, including straddles, can be ratioed. This is
usually done to ensure that the spread is delta neutral.

A long straddle has many of the same characteristics as a backspread. Like a
backspread it has limited risk and unlimited profit potential. With a long straddle,
however, the trader’s potential profit is unlimited in either direction. If the market
moves sharply up or down, the straddle will realize ever increasing profits as long as the
market continues to move in the same direction.

A short straddle has many of the same characteristics as a ratio vertical spread. The
spread will realize its maximum profit if the market stays close to the call and put
exercise price. The spread has a limited profit potential, and unlimited risk should the
market move violently in either direction.

The new option trader often finds long straddles attractive because strategies with
limited risk and unlimited profit potential offer great appeal, especially when the profit
is unlimited in both directions. However, if the hoped for movement fails to materialize,
he soon finds that losing money little by little, even a limited amount, can also be a
painful experience. This is not an endorsement of either long or short straddles. Under
the right conditions either strategy may be sensible. But the intelligent trader’s primary
concern ought to be the total expected return. If the strategy with the greatest expected
return also entails unlimited risk, a trader may have to accept that risk as part of doing
business.


Volatility Spreads 143
STRANGLE .

Like a straddle, a strangle consists of a long call and a long put, or a short call and a short

put, where both options expire at the same time. In a strangle, however, the options

have different exercise prices. If both options are purchased, the trader is long the

strangle; if both options are sold, the trader is short the strangle. Typical long and short

strangles are shown in Figures 8-7 and 8-8.

Strangles have characteristics similar to straddles, and are therefore similar to
backspreads and ratio vertical spreads. Like a long straddle, a long strangle needs
movement to be profitable, and has unlimited profit potential should such movement
occur. Like a short straddle, a short strangle has unlimited risk in either direction, but
will show a profit if the underlying market remains in a narrow trading range.

If a strangle is simply identified by its expiration month and exercise prices, there
may be some confusion as to the specific options involved. A June 95/105 strangle
might consist of a June 95 put and June 105 call. But it might also consist of a June 95
call and a June 105 put. Both these combinations are consistent with the definition of
a strangle. To avoid confusion a strangle is commonly assumed to consist of out-of-the-
money options. If the underlying market is currently at 100 and a trader wants to
purchase the June 95/105 strangle, it is assumed that he wants to purchase a June 95
put and a June 105 call. When both options are in-the-money, the position is sometimes
referred to as a guts.

Figure 8-7: Long Strangle
pute (ealls) calls (puts)
\E TL
= exercise price exercise price
a.
,
S
tong 20 March 105 calls long 30 June 110 calls
long 20 March 95 puts long 15 June 100 puts


144 Chapter 8
Figure 8-8: Short Strangle
short 30 March 110 cails short 10 June 95 calls
short 40 March 90 puts short 10 June 105 puts
5
fe
4!
sell sell .
puts (calls) calls (puts)
at a lower at a higher
a exercise price exercise price

In the absence of other identifying information, strangles, like straddles, are usually
executed with a one-to-one ratio (one call for each put). However, there is no law
against executing a strangle with some other ratio. If the call has a delta of 15 and the
put has a delta of -30, and a trader wants to be delta neutral, it is perfectly acceptable
to trade two calls for each put.

If we ignore the limited or unlimited risk/reward characteristics of backspreads,
long straddles, and long strangles, these spreads essentially differ in the degree of desired
movement. A backspread needs some market movement to show a profit, a long straddle
needs more movement, and a long strangle needs even greater movement. Indeed, a
strangle is usually considered the most highly leveraged of all option positions because
out-of-the-money options are cheap relative to other options. Several strangles can often
be purchased for the price of just one straddle. If significant movement occurs with such
a position, its value can increase dramatically. But there is a tradeoff. If movement fails
to occur, the position will swiftly lose its value through the passage of time.

The same considerations of degree are also true for ratio vertical spreads, short
straddles, and short strangles. A ratio vertical spread, a short straddle, and a short
strangle all want the market to sit still. But again, the strangle is considered the most
highly leveraged of these positions. If a trader sells several strangles and the market does
sit still his profits will usually be greater than if he had sold one straddle or done a
moderate sized ratio vertical spread. If, however, the market makes an unexpectedly
large move, short strangles also entail the greatest risk. All option positions are a tradeoff


Volatility Spreads 145
between risk and reward. If the reward is great, so is the risk; if the risk is small, so is
the reward.

Based on their similar characteristics, it is sometimes convenient to classify long
straddles and long strangles as special types of backspreads. This follows logically from
the definition of a backspread: long more contracts than short, with all options expiring
in the same month. A long straddle or strangle consists only of long options (long calls
and long puts), with all options expiring at the same time. Hence, these positions are
backspreads. (Even though the owner of a put has a short market position, he is said to
be long the put because he has purchased it.}

The same reasoning leads us to classify short straddles and strangles as special types
of ratio vertical spreads. Short straddles and strangles consist only of short options, with
all options expiring at the same time. Hence, the positions conform to our definition of
a ratio vertical spread.

BUTTERFLY

Thus far we have looked at spreads which involve buying or selling two different option
contracts. However, we need not restrict ourselves to two-sided spreads. We can also
construct spreads consisting of three, four, or even more different options. A butterfly
consists of options at three equally spaced exercise prices, where all options are of the
same type (either all calls or all puts) and expire at the same time. In a long butterfly the
outside exercise prices are purchased and the inside exercise price is sold, and vice versa
for a short butterfly.! Moreover, the ratio of a butterfly never varies. It is always 1 x 2
x 1, with two of each inside exercise price traded for each one of the outside exercise
prices. If the ratio is other than 1 x 2 x 1, the spread is no longer a butterfly. Typical
examples of long and short butterflies are shown in Figures 8-9 and 8-10.

Since a butterfly consists of equal numbers of long and short options, it does not fit
conveniently into the backspread or ratio vertical spread category. However, as com-
monly traded, a long butterfly tends to act like a ratio vertical spread and a short butterfly
tends to act like a backspread. To understand why, consider a trader who buys a
95/100/105 call butterfly (long a 95 call, short two 100 calls, long a 105 call). What
will be the value of this position at expiration? If the underlying contract is below 95 at
expiration all the calls will expire worthless, and the value of the position will be zero.
If the underlying contract is above 105 at expiration, the value of the 95 and 105 calls
together will be identical to the value of the two 100 calls. Again, the value of the
butterfly will be zero. Now suppose the underlying contract is somewhere between 95
and 105 at expiration, specifically, right at the inside exercise price of 100. The 95 call
will be worth 5 points, while the 100 and 105 calls will be worthless. The position will
therefore be worth 5 points. If the underlying moves away from 100 the value of the
butterfly will decline, but its value can never fall below zero.

1. The inside exercise price is sometimes referred to as the body of the butterfly, while the outside
exercise prices are referred to as the wings.


146 Chapter 8
——__-  —_—_'—@—-——oO
Figure 8-9: Long Butterfly
long 10 March 95 calls (78) long 30 June 90 puts (-17)
short 20 March 100 calls (51) short 60 June 95 puts (-30)
long 10 March 105 calls (24) long 30 June 100 puts (-46)
=
—
2
re)
buy a sell two buy a
call (put) calls (puts) call (put)
at a lower at a middle at a higher
exercise price exercise price exercise price .
ee
Figure 8-10: Short Butterfly
; sella buy two sell a
call (put) calls (puts) call (put)
at a lower at a middle at a higher
oe exercise price exercise price exercise price ;
oO , ,
8
9
short 20 March 100 puts (-48) short 25 June 95 calls (67)
long 40 March 105 puts (-75) long 50 June 100 calls (51)
short 20 March 110 puts (-91) short 25 June 105 calls (36)


Volatility Spreads 147

At expiration a butterfly will always have a value somewhere between zero and the
amount between exercise prices. It will be worth zero if the underlying contract is
below the lowest exercise price or above the highest exercise price, and it will be worth
its maximum if the underlying contract is right at the inside exercise price.

Since a butterfly has a value between zero and the amount between exercise prices
(5 points in our example), a trader should be willing to pay some amount between zero
and 5 for the position. The exact amount depends on the likelihood of the underlying
contract finishing right at or close to the inside price at expiration. If there is high
probability of this occurring, a trader might be willing to pay as much as 4% or 414 for
the butterfly, since it might very will expand to its full value of 5 points. If, however,
there is a low probability of this occurring, and consequently a high probability that the
underlying contract will finish outside the extreme exercise prices, a trader may only be
willing to pay 1% or 3%, since he may very will lose his entire investment.

Now we can see why a long butterfly tends to act like a ratio vertical spread. If a
trader feels that the underlying contract will remain within a narrow range until
expiration, he can buy a butterfly where the inside exercise price is at-the-money. If he
is right, and the market does stay close to the inside exercise price, the butterfly will
expand to its maximum value (Figure 8-9). A long butterfly tends to act like a ratio
vertical spread since it increases in value as the underlying market sits still.

In contrast, the trader who sells a butterfly wants the underlying market to move
as far away from the inside exercise price as possible so that the position will expire with
the underlying contract either below the lowest exercise price or above the highest
exercise price. In this case, the butterfly will expire worthless and he will be able to
keep the full amount he received when he sold the butterfly (Figure 8-10). A short
butterfly tends to act like a backspread since it increases in value with movement in the
underlying market.

Why are the strategies in Figure 8-9 referred to as “long” butterflies, and the
strategies in Figure 8-10 referred to as “short” butterflies? It is common practice to refer
to a spread which requires an outlay of capital as a long, or purchased, spread. If a trader
initiates a butterfly by purchasing the outside exercise prices and selling the inside
exercise price, he has a position which can never be worth less than zero at expiration.
The trader can therefore expect to lay out some amount of capital for the position when
he initiates it. When the trader does this, he has purchased, or is “long,” the butterfly.
(If a trader can initiate a long butterfly for a credit, he should do it as many times as the
law will allow; he can’t lose.) When the trader sells the outside exercise prices and
purchases the inside exercise price, he can expect to receive some amount of capital.
He has sold, or is “short,” the butterfly.

Since all butterflies are worth their maximum amount when the underlying
contract is right at the inside exercise price at expiration, both a call and put butterfly
with the same exercise prices and the same expiration date desire exactly the same
outcome, and therefore have identical characteristics. Both the March 95/100/105 call
butterfly and the March 95/100/105 put butterfly will be worth a maximum of 5 with
the underlying contract right at 100 at expiration, and a minimum value of zero with
the underlying contract below 95 or above 105. If both butterflies are not trading at the


148 Chapter 8
same price, there is a sure profit opportunity available by purchasing the cheaper and
selling the more expensive.2

If a trader foresees a quiet market, why might he choose a long butterfly over some
other type of strategy, for example a short straddle? An important characteristic of a
butterfly is its limited risk. Ifa trader initiates a long butterfly in the belief that the market
is unlikely to move very far from the current price, the most he can lose if he is wrong
is the amount he laid out to purchase the butterfly. On the other hand, if a trader sells
a straddle and the market makes a large move, his potential risk is unlimited. Regardless
of theoretical considerations, some traders are not comfortable with the possibility of
unlimited risk. If given the choice between purchasing butterflies and selling straddles,
they will prefer the former strategy to the latter.

Of course the straddle, while riskier, also has greater profit potential. If a trader
intends to purchase butterflies but wants a potential profit commensurate with that of
a short straddle, he will have to trade butterflies in much greater size. A trader who is
considering the sale of 25 straddles might decide instead to buy 100 butterflies (100 x
200 x 100). While trading 100 spreads may appear riskier than trading 25 spreads, 100
butterflies may in fact be much less risky than 25 straddles because of the risk
characteristics associated with a butterfly. A trader should never confuse size and risk.
Risk often depends on the characteristics of the strategy, not on the size in which the
Strategy is executed.

TIME SPREAD

(also referred to as a calendar spread or horizontal spread)
If all options in a spread expire at the same time, the value of the spread is simply a
function of the underlying price at expiration. If, however, the spread consists of options
which expire at different times, the value of the spread cannot be determined until both
options expire. The spread’s value depends not only on where the underlying market is
when the short-term option expires, but also on what will happen between that time
and the time when the long-term option expires. Time spreads, sometimes referred to
as calendar spreads or horizontal spreads,? consist of opposing positions which expire
in different months.

The most common type of time spread consists of opposing positions in two options
of the same type (either both calls or both puts) where both options have the same
exercise price. When the long-term option is purchased and the short-term option is
sold, a trader is long the time spread; when the short-term option is purchased and the
long-term option is sold, the trader is short the time spread. Since a long-term option
will have more time value, and therefore a higher price than a short-term option, this is
consistent with the practice of referring to any spread which is executed at a debit
(credit) as a long (short) spread position.

2. — This is not necessarily the case if the spreads consist of American options, where there is a possibility
of early exercise. A sure profit would exist only if one were certain of carrying the position to expiration.

3. Expiration months were originally listed horizontally on exchange option displays. Hence the term
horizontal spread.


Volatility Spreads 149

Although time spreads are most commonly executed one-to-one (one contract
purchased for each contract sold}, a trader may ratio a time spread to reflect a bullish,
bearish, or neutral market sentiment. For the present we will assume that all time
spreads will be ratioed delta neutral. Typical long and short time spreads are shown in
Figures 8-11 and 8-12.

A time spread has different characteristics from the other spreads we have dis-
cussed, because its value depends not only on movement in the underlying market, but
also on other traders’ expectations about future market movement as reflected in the
implied volatility. If we assume that the options making up a time spread are approxi-
mately at-the-money, time spreads have two important characteristics.

A long time spread always wants the underlying market to sit still. An important
characteristic of an at-the-money option’s theta (time decay} is its tendency to become
increasingly large as expiration approaches. As time passes, a short-term at-the-money
option, having less time to expiration, will lose its value at a greater rate than a long-term
at-the-money option. (Note the value of at-the-money options in Figures 6-13 and 6-14,
and the theta values in Figure 6-15.) This principle has an important effect on the value
of a time spread.

For example, suppose two at-the-money calls, one with three months to expiration
and one with six months to expiration, have values of 6 and 71/4, respectively. The value
of the spread is therefore 1. If one month passes and the underlying market is
unchanged, both options will lose value. But the short-term option, with its greater
theta, will lose a greater amount. If the long-term option loses !/, the short-term option
Figure 8-11: Long Time Spread (Value at Near Term Expiration)

long 20 June 100 calls (61) | “Jong 10 June 95 puts (-31)
short 20 March 100 calls (51) | short 10 March 95 puts (-21)
o |
! .
|
3 buy a long term option
Ss at one exercise price
sell a short term option
of the same type
at the same exercise price


150 Chapter 8
Figure 8-12: Short Time Spread (Value at Near Term Expiration)  —__
. at one exercise price
= sell a long term option
© of the same type
oO at the same exercise price
|
|
| .
ol |
S| Reh ione tome) | short 26 June 100 puts (-47)
|
“technically a diagonal spread, but with many of the
same characteristics as a time spread
may lose a full point. Now the options are worth 5 and 74, and the spread is worth
2%. If another month passes and the market is still unchanged, both options will
continue to decay, But, again, the short-term option, with less time remaining to
expiration, will decay at a greater rate. If the long-term option loses 4, the short term
option may lose 2 points. Now the options are worth 3 and 6%, and the spread has
increased in value to 3%. Finally, if at expiration the market is still unchanged, the
short-term option, since it is still at-the-money, will lose all of its remaining value of 3
points. The long-term option will continue to decay but will do so at a slower rate. If
the long-term option loses %, it will be worth 6 points, and the spread will be worth 6
points (Figure 8-13).

What will happen if the underlying market makes a larger move? Assume as before
that both options are at-the-money and have values of 7% and 6. As the underlying
market rises and options move more deeply into-the-money, they begin to lose their time
value. If the move is large enough, it won’t matter that the long-term option has three
more months remaining to expiration. Both options will eventually lose all their time
value (see Figures 6-15 and 6-16). If the time spread consists of calls, both of which have
exercise prices of 100, and the underlying market moves from 100 to 150, both options
might trade at parity (intrinsic value}, or 50 points. The spread will then go to zero. Even
if the long-term option retains as much as / point, the spread will still have collapsed to \4.

What about a large downward move in the underlying market? The situation is
almost identical to an upward move. As an option moves further out-of-the-money its


Volatility Spreads 151
Figure 8-13: The Effect of Time Passage on Time Spreads

Time to Expiration

Long-term option 6 months 5 months 4 months 3 months
Short-term option 3 months 2 months 1 month none
Option Value

Long-term option 7% 7% 6% 6
Short-term option 6 5 3 )

Spread Vaiue 1% 24 3% 6

time value also begins to shrink. Here, however, neither option will have any intrinsic
value, so that if the market moves down far enough both options will eventually be
worthless. If that happens, the time spread will be worthless. If, as above, the long-term
option retains even 1/4 point in value, the spread will still collapse to 1% point.

Since a short-term at-the-money option always decays more quickly than a long-
term at-the-money option, regardiess of whether the options are calls or puts, both a
long call time spread and a long put time spread want the underlying market to sit still.
Ideally, both spreads would like the short-term option to expire right at-the-money so
that the long-term option will retain as much time value as possible while the short-term
option expires worthless.

Ifa long time spread wants the market to sit still, logically a short time spread wants
the market to move. It may therefore seem that, as with backspreads and ratio vertical
spreads, the major consideration in deciding whether to initiate a long or short time
spread is the likelihood of movement in the underlying market. Certainly time spreads
are sensitive to movement in the price of the underlying, but time spreads are also
sensitive to changes in implied volatility.

A long time spread always benefits from an increase in implied volatility. Look
again at Figure 6-18, the relationship between an option’s vega (sensitivity to a change
in volatility) and the time remaining to expiration. As time to expiration increases, the
vega of an option increases. This means that a long-term option is always more sensitive
in total points to a change in volatility than a short-term option with the same exercise
Price.

For example, assume again that a 100 call time spread is worth 1!% (long- and
short-term options with values of 7! and 6, respectively}. Assume also that the value
of the spread is based on a volatility of 20%. What will happen to the value of the spread
if we raise volatility to 25%? Both options will increase in value since an increase in
volatility increases the value of all options. But the long-term option, with more time
remaining to expiration and therefore a higher vega, will gain more value as a result of
the increase in volatility. If the short-term option gains 14, the long-term option may
gain a full point. Now the options will be worth 814 and 614, and the spread will have
widened from 1!% to 2 (Figure 8-14).


152 Chapter 8
Volatility 15% 20% 25%

Option Value

Long term option 6% 7% 8%

Short term option 5Y 6 6%

Spread Vaiue 1 1% 2

Conversely, if we lower our volatility estimate to 15%, both options will lose value.
But the long-term option, with more time remaining to expiration, will be more sensitive
to the change in volatility and will lose a greater amount. The new option values might
be 6!4 and 514, causing the spread to narrow to 1 point.

The effects of volatility on a time spread become especially evident when there is
a change in implied volatility in the option market. When implied volatility rises, time
spreads tend to widen; when implied volatility falls, time spreads tend to narrow. This
effect can often be great enough to offset either a favorable or unfavorable move in the
underlying market. A trader who is long a time spread expects to lose money if the
underlying market makes a swift move in either direction. He knows that time spreads
begin to collapse as the options move into- or out-of-the-money. But if this movement
is accompanied by a sufficient increase in implied volatility, the increase in the spread’s
price due to the increase in implied volatility may actually be greater than the loss due
to market movement. In that case the trader may find that the spread has actually
widened. Conversely, if the market sits still, the trader expects the spread to widen
because of the short-term option’s greater time decay. But if, at the same time, there is
a collapse in implied volatility, the decline in the spread’s price due to the decline in
implied volatility may more than offset any gain from the passage of time. If this happens,
the trader may find that the spread has narrowed.

These two opposing forces, the decay in an option’s value due to the passage of
time and the change in an option’s value due to changes in volatility, give time spreads
their unique characteristics. When a trader buys or sells a time spread, he is not only
attempting to forecast movement in the underlying market. He is also trying to forecast
changes in implied volatility. The trader would like to forecast both inputs accurately,
but often an error in one input can be offset by an accurate forecast for the other input.

Ideally, the trader who is long a time spread wants two apparently contradictory
conditions in the marketplace. First, he wants the underlying market to sit still so that
time decay will have a beneficial effect on the spread. Second, he wants everyone to
think the market is going to move so that implied volatility will rise. This may seem an
impossible scenario, the market remaining unchanged but everyone thinking it will
move. In fact, this happens quite often because events which don’t have an immediate
effect on the underlying market could be perceived to have a future effect on the market.

Suppose an announcement is made that the finance ministers of the major indus-
trialized countries plan to meet to discuss exchange rates. If no one knows what the


Volatility Spreads 153
outcome of the meeting will be, there is unlikely to be any significant move in the
currency markets when the initial announcement is made. On the other hand, all
traders will assume that major changes in exchange rates could result from the meeting.
This possibility will result in an increase in implied volatility in the currency option
market. The lack of movement in the underlying market, together with the increase in
implied volatility, will cause time spreads to widen.

Suppose that, as a result of the meeting, the finance ministers decide to maintain
the status quo. Now expectations of a major change in exchange rates fade, implied
volatility falls, and, as a result, time spreads narrow.

Scenarios with similar consequences also occur in the interest rate options market
when a policy statement is expected from the Federal Reserve in the United States, or
when a company’s earnings are due to be reported in the stock option market. These
events are unlikely to have an effect on the underlying market before the fact, but they
could have significant repercussions after the fact.

The effect of implied volatility is what distinguishes time spreads from the other
types of spreads we have discussed. Backspreads (including long straddles, long stran-
gles, and short butterflies) and ratio vertical spreads (including short straddles, short
strangles, and long butterflies) want real volatility (price movement in the underlying
market) and implied volatility (a reflection of expectations about future price movement
in the underlying market} to either both rise or both fall. A swift move in the underlying
market or an increase in implied volatility will help a backspread. A quiet market or a
decrease in implied volatility will help a ratio vertical spread. With time spreads,
however, real and implied volatility have opposite effects. A big move in the underlying
market or a decrease in implied volatility will help a short time spread, while a quiet
market or an increase in implied volatility will help a long time spread. This opposite
effect is what gives time spreads their unique characteristics.

While the foregoing characteristics of time spreads apply to all option markets,
there may be other considerations, depending on the specific underlying market. We
previously assumed that the price of the underlying contract for both the short- and long-
term option was the same. In the stock option market this will always be true because
the underlying for every expiration is the same stock. The underlying contract for all
IBM options, regardless of the expiration month, is always IBM stock. And IBM stock
can only have a single price at any one time. In contrast, the underlying for a futures
Option is a specific futures contract. Consider this situation for Eurodollar futures and
options traded at the CME:

March Eurodollar Futures = 93.90
June Eurodollar Futures = 93.75

Suppose a trader initiates a long time spread:

long 10 June 94.00 calls
short 10 March 94.00 calls

The underlying for March Eurodollar options is a March Eurodollar futures con-

tract; the underlying for June Eurodollar options is a June Eurodollar futures contract.


154 Chapter 8
While the March and June Evrodollar futures contracts are related, they are not
identical. It is not impossible fo’ one futures contract to go up while the other goes
down. As a result, in additior to volatility considerations, a trader who buys a
June/March Eurodollar option all time spread also has to worry about the risk of the
June futures contract falling whi the March futures contract is rising. Is there any way
to offset this risk?

If, in our example, the spread between the March and June futures contracts,
which is currently .15, begins b widen, the option spread will narrow regardless of
volatility considerations. If, however, when the trader initiates the option spread, he
also executes a futures spread bypurchasing March futures and selling June futures, he
will have a position which willoffset any loss to the option spread resulting from a
widening in the futures spread.

How many futures spread: should the trader execute? He ought to trade the
number of futures spreads required to be delta neutral. If the delta of both options is 40
and the trader executes the opti¢n spread ten times, he will be long 400 deltas in June
and short 400 deltas in March. Therefore, he should buy 4 March futures contracts and
sell 4 June futures contracts. “he entire spread will look like this (deltas are in
parentheses):

long 10 June 94.00calls (40) short 4 June futures (100}
short 10 March 94,0 calls (40) long 4 March futures (100)

This type of balancing is 10t necessary, indeed not possible, in stock options
because the underlying for all manths is identical. There is no such thing as March IBM
stock or June IBM stock.

THE EFFECT OF CHANGING INTEREST
RATES AND DIVIDENDS
Thus far we have considered ony the effects of changes in the price of the underlying
market and changes in volatility9n the value of volatility spreads. What about changes
in interest rates and, in the case »f stocks, dividends?

Because there is no carryin; cost associated with the purchase or sale of a futures
contract, interest rates have onlya minor impact on futures options, and, consequently,
a negligible effect on the value o futures option volatility spreads.‘ If, however, we are
trading stock options and changethe interest rate, we change the forward price of stock
(the current stock price plus th’ carrying cost on the stock to expiration). When all
options expire at the same time as they do in backspreads and ratio vertical spreads,
the forward stock price for all optons remains the same, so that the effects of the change
are practically negligible. If, on he other hand, we are considering stock options with
different expiration dates, we mut consider two different forward prices. And these two
forward prices may not be equaly sensitive to a change in interest rates. For example,
consider the following situation:

4. Interest rates can of course affect te relative value of different futures months. As noted, we can offset
this risk by trading a futures spreal along with the futures option time spread.


Volatility Spreads 155
Stock price=100 Interestrate=12% Dividend =0

Suppose a trader initiates a long time spread:

long 10 June 100 calls

short 10 March 100 calls
If there are three months remaining to March expiration and six months remaining to
June expiration, the forward prices for March and June stock are 103 and 106,
respectively. If interest rates drop to 8 percent, the forward price for March will be 102
and the forward price for June will be 104. With more time remaining, the June forward
price is more sensitive to a change in interest rates. Assuming the deltas of both options
are approximately equal, the June option will be more affected in total points by the
decline in interest rates than the March option, and the time spread will narrow. In the
same way, ifinterest rates increase, the time spread will widen because the June forward
price will rise more quickly than the March forward price. Therefore, a long (short) call
time spread in the stock option market must have a positive (negative) rho.

Changes in interest rates have just the opposite effect on stock option puts. In our
example, if interest rates fall from 12% to 8% the March forward price will fall from 103
to 102, while the June forward price will fall from 106 to 104. Again, if we assume that
the deltas of both options are approximately equal, and recalling that puts have negative
deltas, the June put will show a greater increase in value than the March put. The put
time spread will therefore widen. In the same way, if interest rates increase, the put
time spread will narrow. Therefore, a long (short) put time spread in the stock option
market must have a negative (positive) rho.

The degree to which stock option time spreads are affected by changes in interest
rates depends primarily on the amount of time between expiration dates. If there are six
months between expiration dates (e.g., March/September) the effect will be much
greater than if there is only one month between expiration dates (e.g., March/April).

Changes in dividends can also affect the value of stock option time spreads.
Dividends, however, have the opposite effect on stock options as changes in interest
rates (see Chapter 3). An increase (decrease) in dividends lowers (raises) the forward
price of stock. If all options in a volatility spread expire at the same time (backspreads,
ratio vertical spreads), the forward stock price will be identical for all options and the
effect on the spread will be negligible. But in a time spread, if a dividend payment is
expected between expiration of the short-term and long-term option, the long-term
option will be affected by the lowered forward price of the stock. Hence, an increase in
dividends, if at least one dividend payment is expected between the expiration dates,
will cause call time spreads to narrow and put time spreads to widen. A decrease in
dividends will have the opposite effect, with call time spreads widening and put time
spreads narrowing. The effect of changing interest rates and dividends on stock option
time spreads is shown in Figure 8-15.

Even if both options are deeply in-the-money, a call time spread in the stock option
market should always have some value greater than zero. If volatility is very low, the
spread should still be worth a minimum of the cost of carry on the stock between


156 Chapter 8
Figure 8-15

The Effects of Changing Interest Rates on Stock Option Time Spreads
Stock Price = 100; Volatility = 20%: Dividend = 0
Time to March expiration = 6 weeks
Time to June expiration = 19 weeks
If interest rates are... 0% 3% 6% 9% 12%
June 100 cali 4.81 §.35 5.92 6.52 7.15
March 100 call 2.71 2.88 3.05 3.24 3.43
Call Spread Value 2.10 2.47 2.87 3.28 3.72
June 100 put 4.81 4.26 3.76 3.30 2.88
March 100 put 2.71 2.53 2.37 2.21 2.06
Put Spread Value 2.10 1.73 1.39 1.09 82

The Effect of Changing Dividends on Stock Option Time Spreads
Stock Price = 100; Volatility = 20%; Interest Rate = 6.00%

Time to March expiration = 6 weeks

Time to June expiration = 19 weeks

If the quarterly dividend Is... 0 1.00 2.00 3.00 4,00
June 100 call 5.92 4.81 3.82 2.97 2,26
March 100 call 3.05 2.53 2.07 1.66 1.31
Call Spread Value 2.87 2.28 1.75 1.31 95
June 100 put 3.76 4.62 5.62 6.75 8,01
March 100 put 2.37 2.84 3.37 3.96 4.62
Put Spread Value 1.39 1.78 2.25 2.79 3.39
expiration months. This is only true, however, if a trader can carry a short stock position
between expiration months. If a situation arises where no stock can be borrowed, the
trader who owns a time spread may be forced to exercise his long-term option, thereby
losing the time value associated with the option.

As an example, suppose in February a company’s stock is trading at 70, when a
tender offer is made to buy a portion of the outstanding stock at a price of 80. If a trader
is long a June/March 70 call time spread, he will be assigned on the March 70 call
because the holder of that call wants to tender his stock for sale at 80. The trader is now
short stock and long a June 70 call. The June call should still carry some time value
because of the interest which can be earned on the short stock to June expiration. But
in order to carry a short stock position, the trader must deliver the stock to the exerciser
of the March 70 call. To deliver the stock, he must borrow it from someone. Unfortu-
nately, no one will lend stock to the trader because everyone wants to tender the stock
for sale at the tender price of 80. Unless the trader wants to go into the market and buy
the stock at the tender price of 80, he will be forced to exercise his June 70 call. This is
the only method by which the trader can obtain stock for delivery to the exerciser of


Volatility Spreads 157
the March 70 call. Even though the June 70 call should in theory have some time value,
the trader will be forced to discard the time value in order to fulfill his delivery
obligation.

In the foregoing situation, sometimes referred to as a short squeeze, a trader is
forced to exercise calls with some time value remaining because no stock can be
borrowed to carry a short stock position. Anyone who owns the June/March 70 call
time spread will be forced to exercise the June 70 call, and the price of the time spread
will collapse to zero. Note that this situation is not the same as a buy-out, where all the
stock in a company is purchased at one price. Although a tender offer was made at 80,
it was for only a portion of the company’s outstanding stock. When the tender is
completed, the remaining stock will continue to trade, most likely at its pre-tender price
of 70.

DIAGONAL SPREADS

A diagonal spread is similar to a time spread, except that the options have different
exercise prices. While many diagonal spreads are executed one-to-one (one long-term
option for each short-term option), diagonal spreads can also be ratioed, with unequal
numbers of long and short market contracts. With the large number of variations in
diagonal spreads, it is almost impossible to generalize about their characteristics as we
can with backspreads, ratio vertical spreads, and long and short time spreads. Each
diagonal spread must be analyzed separately, often using a computer, to determine the
risks and rewards associated with the spread.

There is, however, one type of diagonal spread about which we can generalize. If
a diagonal spread is done one-to-one, and both options are of the same type and have
approximately the same delta, the diagonal spread will act very much like a conven-
tional time spread. An example of a such diagonal spread is shown in Figure 8-12.

OTHER VARIATIONS
The spreads we have thus far defined are the primary types of volatility spreads, and are
the ones most commonly executed in the marketplace. There are, however, some
variations of which the reader ought to be aware.

A Christmas tree (also referred to as a /adder) is a term which can be applied to a
variety of spreads. The spread usually consists of three different exercise prices where
all options are of the same type and expire at the same time. In a long (short) call
Christmas tree, one call is purchased (sold) at the lowest exercise price, and one call is
sold (purchased) at each of the higher exercise prices. In a long (short) put Christmas
tree, one put is purchased (sold) at the highest exercise price, and one put is sold
(purchased) at each of the lower exercise prices. Christmas trees are usually delta
neutral, but even with this restriction, there are many ways to execute the spread. Some
examples of Christmas trees are shown in Figure 8-16.

Long Christmas trees, when done delta neutral, can be thought of as particular
types of ratio vertical spreads. Such spreads therefore increase in value if the underlying
market either sits still or moves very slowly. Short Christmas trees can be thought of as


158 Chapter 8
Figure 8-16

Long Christmas Trees Short Christmas Trees

long 10 March 95 calls (78) short § June 90 calls (81)

short 10 March 100 calls (51) long 5 June 100 calls (51)

short 10 March 105 calls (24) long § June 105 calls (36)

long 25 June 110 puts (—75) short 50 March 110 puts (—91)

short 25 June 100 puts (-47) long 50 March 105 puts (-75)

short 25 June 95 puts (—31) long 50 March 95 puts (-21)
particular types of backspreads, and therefore increase in value with big moves in the
underlying market.

It is possible to construct a spread which has the same characteristics as a butterfly
by purchasing a straddle (strangle) and selling a strangle (straddle) where the straddle is
executed at an exercise price midway between the strangle’s exercise prices. All options
must expire at the same time. Because the position wants the same outcome as a
butterfly, it is known as an iron butterfly. Like a true butterfly, at expiration an iron
butterfly has a minimum value of zero and a maximum value of the amount between
exercise prices.

Note that if the straddle is purchased and the strangle is sold, the position will result
in a debit (a long iron butterfly). Such a position will show its greatest profit at expiration
if the underlying market finishes beyond the outside (strangle’s) exercise prices. A long
iron butterfly is therefore equivalent to a short butterfly. If the straddle is sold and the
strangle is purchased, the position will result in a debit (a short iron butterfly). Such a
position will show its greatest profit at expiration if the underlying market finishes right
at the inside (straddle’s) exercise price. A short iron butterfly is therefore equivalent to
a long butterfly. Examples of long and short iron butterflies are shown in Figure 8-17.

Another variation on a butterfly, known as a condor, can be constructed by splitting
the inside exercise prices. Now the position consists of four options at consecutive
exercise prices where the two outside options are purchased and the two inside options
sold (a long condor), or the two inside options are purchased and the two outside
options sold {a short condor). As with a butterfly, all options must be of the same type
(all calls or all puts) and expire at the same time.

At expiration a condor will have its maximum value, equivalent to the amount
between consecutive exercise prices, when the underlying contract is at or anywhere
between the two inside exercise prices. It will be worthless whenever the underlying
contract is outside the extreme exercise prices at expiration. Note that this is very similar
to a butterfly, except that a condor has a maximum value over a wider range of
underlying prices. A butterfly will achieve its maximum value at expiration at only one
underlying price, when the underlying contract is right at the inside exercise price. For
this reason a condor will usually have a higher value than a butterfly with approximately
the same exercise prices. Examples of long and short condors are shown in Figure 8-18.


Volatility Spreads 159
Figure 8-17

Long Iron Butterfiles Short fron Butterflies

long 10 March 100 calls (51) short 15 June 100 calls (61)

long 10 March 100 puts (—48) short 15 June 100 puts (-47)

short 10 March 105 calls (24) long 15 June 105 calls (36)

short 10 March 95 puts (-21) long 15 June 95 puts (-31)

long 50 June 100 calls (51) short 25 March 105 calls (24)

long 50 June 100 puts (-47) short 25 March 105 puts (—75)

short 50 June 110 calls (23) long 25 March 110 calls (8)

short 50 June 90 puts (-17) Jong 25 March 100 puts (—48)

SPREAD SENSITIVITIES

Just as every individual option has a unique delta, gamma, theta, vega, and rho
associated with it, every spread position has unique sensitivities. These numbers can
help a trader determine beforehand how changing market conditions are likely to affect
the spread. Before proceeding further the reader may want to review Figure 6-27, which
summarizes the significance of the signs associated with the various option sensitivities.

A trader who initiates a volatility spread is concerned primarily with the magnitude
of movement in the underlying contract and only secondarily with the direction of
movement. Therefore all volatility spreads will be approximately delta neutral (the
deltas will add up to approximately zero). It is true that some volatility spreads may
prefer movement in one direction rather than the other, but the primary consideration
is whether movement of any type will occur. If a trader has a large positive or negative
delta, such that directional considerations become more important than volatility
considerations, then the position can no longer be considered a volatility spread.

All spreads which are helped by movement in the underlying market have a positive
gamma. These include backspreads, long straddles, long strangles, short butterflies, and
short time spreads. All spreads which are hurt by movement in the underlying market
will have a negative gamma. These include ratio vertical spreads, short straddles, short
Figure 8-18

Long Condors Short Condors

long 10 March 90 calls (93) short 50 March 95 puts (-21)
short 10 March 95 calls (78) long 50 March 100 puts (—48)
short 10 March 100 calls (51) long 50 March 105 puts (~75)
long 10 March 105 calls (24) short 50 March 110 puts (-91)
long 25 June 95 puts (-31) short 5 June 90 calls (81)
short 25 June 100 puts (-47) long 5 June 95 calls (67)
short 25 June 105 puts (-62) long 5 June 100 calls (51)
long 25 June 110 puts (—75) short 5 June 105 cails (36)


160 Chapter 8
strangles, long butterflies, and long time spreads. A trader who has a positive gamma is
sometimes said to be Jong premiumand is hoping for a volatile market with large moves
in the underlying contract. A trader who has a negative gamma is sometimes said to be
short premium and is hoping for a quiet market with only small moves in the underlying
market.

Since the effect of market movement and the effect of time decay always work in
opposite directions, any spread with a positive gamma will necessarily have a negative
theta. Any spread with a negative gamma will necessarily have a positive theta. If market
movement helps, the passage of time hurts. If market movement hurts, the passage of
time helps. An option trader can’t have it both ways.

Spreads which are helped by a rise in volatility have a positive vega. These include
backspreads, long straddles, long strangles, short butterflies, and long time spreads.
Spreads which are helped by a decline in volatility have a negative vega. These include
ratio vertical spreads, short straddles, short strangles, long butterflies, and short time
spreads. In theory, the vega refers to the sensitivity of a theoretical value to a change in
the volatility of the underlying contract over the life of the option. In practice, however,
traders tend to associate the vega with the sensitivity of an option’s price to a change in
implied volatility. Spreads with a positive vega will be helped (hurt) by any increase
(decrease) in implied volatility. Spreads with a negative vega will be helped (hurt) by
any decrease (increase) in implied volatility.

The delta, gamma, theta, and vega associated with the primary types of volatility
spreads are summarized in Figure 8-19. Since the delta of a volatility spread is assumed
to be approximately zero, and since the theta is always of opposite sign to the gamma
but of similar magnitude, we can place every volatility spread into one of four categories
based on the sign of the gamma and vega associated with the spread:

Category Gamma Vega
Backspread Positive Positive
Ratio Vertical Spread Negative Negative
Long Time Spread Negative Positive
Short Time Spread Positive Negative

If a trader is approximately delta neutral—no matter how complex the position,
even if it includes options of different types, at many different exercise prices, and with
several different expiration dates—he can always place the position in one of these four
general categories based on the gamma and vega of the position. The extent to which
he is pursuing one of these strategies will depend on the magnitude of the gamma and
vega. A trader with a gamma of -100 and vega of +200 would describe his position as
a long time spread, but not nearly to the degree of a trader who has a gamma of -1500
and a vega of +3000.

Figure 8-20 is an evaluation table with the theoretical value, delta, gamma, theta,
and vega of several different options. Following this table are examples of volatility
spreads of the types discussed in this chapter, along with their total delta, gamma, theta,
and vega. (Although the examples in Figure 8-20 are based on futures options, the


Volatility Spreads 161

Spread Type Delta Gamma Theta Vega
Position Position Position Position

Backspread 0 + - +

Long Straddle 0 + - +

Long Strangle 0 + - +

Short Butterfly 0) + - +

Ratio Vertical Spread 0 - + ~

Short Straddle @) - + ~

Short Strangle 0 - + ~

Long Butterfly 0 - + -

Long Time Spread 0 - + +

Short Time Spread 0 + - ~

spread characteristics are equally valid for stock options.) The reader will see that each

spread does indeed have the positive or negative sensitivities summarized in Figure

8-19. Note also that a volatility spread need not be exactly delta neutral. (Indeed, as we

saw in Chapter 6, no trader can say with any certainty whether he is delta neutral.) A

practical guide is for the delta to be close enough to zero so that the volatility

considerations are more important than the directional considerations.

Note that no price is given for any of the option contracts in Figure 8-20, and
therefore no theoretical edge can be calculated for any of the spreads. The prices at
which a spread is executed may be good or bad, resulting in a positive or negative
theoretical edge. But once the spread has been established, the market conditions which
will help or hurt the spread are determined by its type, not by the initial prices. Like all
traders, option traders must not let their previous trading activity affect their current
judgement. A trader’s primary concern ought never be what happened yesterday, but
what he can do today to make the most of the current situation, whether that means
maximizing his potential profit or minimizing his potential loss.

CHOOSING AN APPROPRIATE STRATEGY
With so many spreads available, how do we know which type of spread is best? First
and foremost we will want to choose spreads which have a positive theoretical edge to
ensure that if we are right about market conditions we can be confident of showing a
profit. Ideally, we would like to construct a spread by purchasing options which are
underpriced and selling options which are overpriced. If we can do this the resulting
spread, whatever its type, will always have a positive theoretical edge.

More often, however, our opinion about volatility will result in all options appear-
ing either underpriced or overpriced. When this happens, it will be impossible to both


162 Chapter 8
Cooeortnwm © otc
Prono w PHSXAB
>O 777 eS > 7 NANA
CToOonrtionn.- Or rwnwrnwsn
£oo°0c 0 0° £oooo$0o
FypryyT4 eFrrpyyYy4
©

“| £ no]
-e eh Oznon e et e?vo.e
> ar FTuevrn 5) FENN ON
a. Oo a. Oo
3K 38
2 forge ry Sne-naw
° o ae ro) oT? YPM
o ra | | S oO! f
it} NW
& _ —_
~ |9 co 18
a SOR NM DANO o ZSsoaowmraoond
2 eos - DOD s @ oSsr ON OM
£ = = =
a -
ee ee @
3s 38 2
ro) ro) a
oO o o
N N
Cootnw Crm+t- AN =
> | 838858 L | S8RRNe 5
bad baad
= >eou7m nT ea £ > NANA 2
s 3 =
° o
> >
D
ooaMfOoN c
SSacsa Saroo 5
®CONOMA = eOrwrxrome:e oO
Y =#ooo0o°0 ” £ooo0o0o =
a x eFrrrvrr x Fpryryrr %
o a
ry} a aaj
9 52 s4 2
J oc oO (a)
2 T £ -~ | &€& ©
7) ctl EeRMemonm 1 er e2now ie
> of quyrTroutrna oc < gvuvoon S
= oO}; GO Zo a
= = o
foe =
es 5 e g 5
o 2 Snorer vo 5 saedbngg 2
> ~ genwn 2 Pot s
oO =- E | =
3 g F 13 g
rs)
2 So SeOnuMN eR AN ~“
Qa . |BS2RE88 S@2S5TERY @
= S gsouN 5 gsonva~ E
S ss |lz So |£ d
LW fo) _ 8 La SS)
aad @
“= §©O II aad —_— =
O Dy ———— tl
53 28 o =
_ hU7L fe)
= = =
> 6S rd eno = 8 4 om ne) =
2 3s S8anGd0- @B Sk2ondo=— -
o 2 CAs eee ss ® a _
on a SoG ad c eccesc So
uo rr} S555 5
—_ 5 Ww
wos 2ae2aans 5 a0 0 "0 x


Volatility Spreads 163
Figure 8-20: Examples of Volatility Spreads (continued)
CALL BACKSPREAD: Long more calls than short; all calls expiring at the same time.
Deita Gamma Theta Vega
Position Position Position Position
Long 30 March 105 calls +30 x 24 +30 x 4.6 +30 x-.0250 +30 x.107
Short 10 March 95 calls —10 x 78 -10 x43 -10x-.0221 -10x.100
-60 +95.0 -.9710 +2,210
Long 25 Jun 110 calls +25 x 23 +26X2.5 +26x -.0132 +25 .182
Short 10 Jun 100 calls -10 x 51 -10x3.2 -—10x-~0166 -10x.234
+65 +30.5 -.1640 +2,210
PUT BACKSPREAD: Long more puts than short; all puts expinng at the same time.
Delta Gamma Theta Vega
Position Position Position Position
Long 80 March 90 puts +80 x -6 +80 x 1.7 +80 x -.0090 +80 x .040
Short 10 March 100 puts ~10 x -48 -10 x 5.8 -10 x -0313 -10 x .134
[e] +78.0 ~.4070 +1.860
Long 45 June 95 puts +45 x -31 +45 x29 445 x ~-0151 +445 x .209
Short 30 June 100 puts ~30 x -47 ~30x3.2 -30x-.0166 -30 x .234
+15 +34.5 —.1815 +2.385
CALL RATIO VERTICAL SPREAD: Short more calls than long; all calls expiring at the same time.
Delta Gamma Theta Vega
Position Position Position Position
Long 20 March 985 calls +20 x 78 +20 x 4.3 +20 x-.0221 +20 .100
Short 30 March 100 calls -30 x 51 -30 x 5.8 -—30 x-.0313 -30x.134
+30 -88.0 +.4970 —2.020
Long 10 June 90 calls +10 x 81 +10 2.1 +10x-.0090 +10x.154
Short 20 June 105 calls —20 x 36 —20 x 3.0 —20 x-.0160  -20x.221
+90 ~39.0 +.2300 ~2,880
PUT RATIO VERTICAL SPREAD: Short more puts than long; all puts expiring at the same time.
Deita Gamma Theta Vega
Position Position Position Position
Long 20 March 95 puts +20 x -21 +20 x 4.3 +20x-.0232 +20x.100
Short 60 March 90 puts —60 x -6 —60 x 1.7 -60x-.0090 -60x.040
-60 ~16.0 +.0760 —.400
Long 15 June 105 puts +15 x-62 +15x 3.0 +15x-.0149 +15 .221
Short 20 June 100 puts —20 x —47 —20 x 3.2 —20 x-.0166  -20x.234
+10 -19.0 +.1085 —1.365


164 Chapter 8
Figure 8-20: Examples of Volatility Spreads (continued)
LONG STRADDLE: Long calls and puts with the same expiration date and exercise price.
Delta Gamma Theta Vega
Position Position Position Position
Long 10 March 100 calls +10 x +51 +10x 5.8 +10x-.0313 +10 .134
Long 10 March 100 puts +10 x 48 +10x 5.8 +10 x-.0313 410.134
+30 +116.0 ~.6260 +2.680
Long 10 June 95 calls +10 x +67 +10x 2.9 +10x-—.0140 +10 .209
Long 25 June 95 puts +25 x ~31 +25 x 2.9 +25 x -.0151 +25 x .209
~105 +101.5 -.5175 +7.315
SHORT STRADDLE: Short cails and puts with the same expiration date and exercise price.
Deita Gamma Theta Vega
Position Position Position Position
Short 30 March 105 calls ~30 x +24 -30 x 4.6 -30x-.0250 -30x.107
Short 10 March 105 puts -10 x-75 —10 x 4.6 —10x-.0240 -10~x.107
+30 —184.0 +.9900 4,280
Short 20 June 100 calis -20 x +51 -20 x 3.2 —20 x -.0166 -20 x .234
Short 20 June 100 puts -20 x -47 -20 x 3.2 -20x -—.0166 -20 x .234
80 -128.0 +.6640 +9.36
LONG STRANGLE: Long calls and puts with the same expiration date but different exercise
prices.
Deita Gamma Theta Vega
Position Position Position Position
Long 20 March 105 calls +20 x +24 +20 x 4.6 +20 x -.0250 +420x.107
Long 20 March 95 puts +20 x -21 +20 x 4.3 +20 x-.0232 +20~x.100
+60 +178.0 —.9640 +4.140
Long 30 June 110 calls +30 x +23 +30 x 2.5 +380 x -.0132 +30 x.182
Long 15 June 100 puts +15 x -47 +15 x 3.2 +15x-—0166 +15 .234
—15 +123.0 —.6450 +8.970
SHORT STRANGLE: Short calls and puts with the same expiration date but different exercise
prices.
Deita Gamma Theta Vega
Position Position Position Position
Short 30 March 110 calls -30 x +8 -30 x 2.3 -30x-.0124 -30x.055
Short 40 March 90 puts —~40 x -6 —40 x 1.7 —~40x-.0090 -40 x .040
0 —137.0 +.7320 —3.250
Short 10 June 95 calls ~10 x +67 -10x2.9 -10x~-0140 -10~x.209
Short 10 June 105 puts -10 x -62 -10 x 3.0 —10x-.0149 —10x.221
—50 -59.0 +.2890 —4.300


Volatility Spreads 165
Se ee en a ee De sten”. a 8. de. le hua.
Figure 8-20: Examples of Volatility Spreads (continued)
LONG BUTTERFLY: Short two options at the same exercise price, and long one option with
an immediately higher exercise price and one option with an immediately lower exercise price;
all options are of the same type and expire at the same time.
Deita Gamma Theta Vega
Position Position Position Position
Long 10 March 985 calls +10 x78 +10x 4.3 +10 x-—.0221 +10x.100
Short 20 March 100 calls —20 x 51 -20 x 5.8 ~20x ~.0313 -20x.134
Long 10 March 105 calls +10 x 24 +10x 4.6 +10x-0250 +10~x.107
0 ~27.0 +.1550 -.610
Long 30 June 90 puts +30 x -17 +30 X 2.4 +30 x~.0111 +30 .154
Short 60 June 95 puts -60 x-31 -60x2.9 -60x-.0151 -60x.209
Long 30 June 100 puts +30 x —47 +30 x 3.2 -—30 x-.0166  +30x .234
—60 ~15.0 +.0750 —.900
SHORT BUTTERFLY: Long two options at the same exercise price, and short one option with
an immediately higher exercise price and one option with an immediately lower exercise price;
all options are of the same type and expire at the same time.
Delta Gamma Theta Vega
Position Position Position Position
Short 20 March 100 puts -—20 x -48 -20 x 5.8 —20 x ~.0313 ~20 x .134
Long 40 March 105 puts +40 x ~75 +40 4.6 +40 x-.0240 +40 .107
Short 20 March 110 puts -20 x~91 —20 x 2,3 -20x-.0103 ~20x.055
~220* +22.0 -.1280 +.500
Short 25 June 95 cails -25 x 67 —25 x 2.9 ~25x-.0140 ~25x.209
Long 50 June 100 calls +50 x 51 +50 x 3.2 +50 x-.0166 +50 x .234
Short 25 June 105 calls —25 x 36 —25 x 3.0 —25x-.0160 ~25x.221
—25 +12.5 —.0800 +.950
* Note that because the ratio of a butterfly is always 1 x 2 x 1, the butterfly can become
unbalanced if the exercise prices are far away from the current undenying price.
LONG TIME SPREAD: Long a long-term option and short a short-term option where all op-
tions have the same exercise price and are of the same type.
Deita Gamma Theta Vega
Position Position Position Position
Long 20 June 100 calls +20 x 51 +20x 3.2 +20 x-.0166 +20 x .234
Short 20 March 100 calls —20 x 51 ~20 x 5.8 -20x-—.0313  -20~x.134
0 -§2,0 +.2940 +2.000
Long 10 June 95 puts +10 x-31 +10x 2.9 +10 x -.0151 +10 x .209
Short 10 March 95 puts -10 x -21 ~10x 43 -10 x—.0232  -10x.100
—100 —14.0 +.0810 +1.090


166 Chapter 8
Figure 8-20: Examples of Volatility Spreads (continued)
SHORT TIME SPREAD: Short a long-term option and long a short-term option where all op-
tions have the same exercise price and are of the same type.
Delta Gamma Theta Vega
Position Position Position Position
Long 25 March 100 puts +25 x -48 +25 x 5.8 +25x—.0313 +25 .134
Short 25 June 100 puts -25 x 47 -25x3.2 -25x-.0166  —-25~x.234
-25 +65.0 —.3675 -2.500
*Long 10 March 105 calls +10 x 24 +10 x 4.6 +10x-.0250 +10 .107
Short 10 June 110 calls -10 x 23 -10x2.5 -10 x-.0132 —10x.182
+10 +21.0 —.1180 -.750
* Although this is technically a diagonal spread, it will tend to act like a time spread because the
options have deltas which are approximately equal.
buy underpriced and sell overpriced options. Such a market can be easily identified by
comparing our volatility estimate to the implied volatility in the option marketplace. If
implied volatility is generally lower than our volatility estimate, all options will appear
underpriced. If implied volatility is generally higher than our estimate, all options will
appear overpriced.

If options generally appear underpriced (low implied volatility), look for spreads
with a positive vega. This includes strategies in the backspread or long time spread
category. Jf options generally appear overpriced (high implied volatility), look for
spreads with a negative vega. This includes strategies in the ratio vertical or short time
spread category.

It may seem at first glance that if one encounters a market where all options are
either underpriced or overpriced, the sensible strategies are either long straddles and
strangles, or short straddles and strangles. Such strategies will enable a trader to take a
Position with a positive theoretical edge on both sides of the spread. Straddles and
strangles are certainly possible strategies when all options are too cheap or too expen-
sive. We will see in Chapter 9 that straddles and strangles, while often having a large,
positive theoretical edge, can also be among the riskiest of all strategies. For this reason,
a trader will often want to consider other spreads in the backspread or ratio vertical
spread category, even if such spreads entail buying some overvalued options or selling
some underpriced options.

The theoretical values and deltas in Figure 8-20 have been reproduced in Figures
8-21 and 8-22, but now prices have been included which reflect implied volatilities
different from the volatility input of 20%. The prices in Figure 8-21 reflect an implied
volatility of 17%. In this case the reader will find that only those spreads with a positive
vega will have a positive theoretical value:

call and put backspreads
long straddles and strangles


Volatility Spreads 167
Figure 8-21
IMPLIED VOLATILITY = 17%
March Futures = 100.00 Time to Expiration =6 weeks Volatility= 20%  Interest=6.00%
CALLS PUTS
Exercise Theoretical Theoretical
Price Price Value Delta Price Value Delta
90 10.00 10.10 93 .07 A7 6
95 5.54 5.82 78 57 85 21
100 2.28 2.69 51 2.28 2.68 —48
105 65 95 24 5.62 5.92 ~75
110 12 .26 8 10.05 10.16 91
June Futures = 100.00 Time to Expiration=13 weeks Volatifity=20%  Interest=6.00%
CALLS PUTS
Exercise Theoretical Theoretical
Price Price Value Delta Price Value Delta
90 10.54 10.97 81 As) 1.18 -17
95 6.83 7.45 67 1 94 2.55 -31
100 4.00 4.71 51 4.00 4.71 47
105 2.14 2.77 36 7.01 7.66 —62
110 1.00 1.52 23 10.79 11.30 -75
Figure 8-22
IMPLIED VOLATILITY = 23%
March Futures = 100.00 ‘Time to Expiration =6 weeks _—- Volatiliy=20% Interest = 6.00%
CALLS PUTS
Exerclse Theoretical Theoretical
Price Price Value Delta Price Value Delta
90 10.23 10.10 93 30 7 -6
95 6.12 5.82 78 1.16 85 21
100 3.09 2.69 51 3.09 2.68 —48
105 1.28 95 24 6.25 5.92 -75§
110 44 .26 8 10.37 10.16 91
June Futures = 100.00 Time to Expiration =13 weeks Volatilily= 20% Interest = 6.00%
CALLS PUTS
Exercise Theoretical Theoretical
Price Price Value Delta Price Value Deita
90 11.46 10.97 81 1.66 1.18 -17
95 8.08 7.45 67 3.19 2.55 -31
100 §.42 4.71 51 5.42 4 71 47
105 3.44 2.77 36 8.34 7.66 -62
110 2.08 1.62 23 11.87 11.30 -75


168 . Chapter 8
short butterflies
long time spreads
The prices in Figures 8-22 reflect an implied volatility of 23%. Now the reader will
find that only those spreads with a negative vega will have a positive theoretical value:
call and put ratio vertical spreads
short straddles and strangles
long butterflies
short time spreads
An important assumption in most theoretical pricing models is that volatility is
constant over the life of an option. The volatility input into the model is assumed to be
the one volatility which best describes price fluctuations in the underlying instrument
over the life of the option. When all options expire at the same time, it is this one
volatility which will, in theory, determine the desirability of a spread. In real life,
however, a trader may believe that volatility is likely to rise or fall over some period of
time. Very often implied volatility will also rise or fall. Since time spreads are particularly
sensitive to changes in implied volatility, whether volatility is rising or falling can affect
the desirability of time spreads. Consequently, we can add this corollary to our spread
guidelines: Long time spreads are likely to be profitable when implied volatility is low
but is expected to rise; short time spreads are likely to be profitable when implied
volatility is high but is expected to fall
These are only general guidelines, and an experienced trader may decide to violate
them if he has reason to believe that the implied volatility will not correlate with the
volatility of the underlying contract. A long time spread might still be desirable in a high
implied volatility market, but the trader must make a prediction of how implied volatility
might change under certain conditions. If the market were to stagnate, with no
movement in the underlying contract, but the trader felt that implied volatility would
remain high, a long time spread would be a sensible strategy. The short-term option
would decay, while the long-term option would retain its value. In the same way, a short
time spread might still be desirable in a low implied volatility market if the trader felt
that the underlying instrument were likely to make a large move with no commensurate
increase in implied volatility.
ADJUSTMENTS
A volatility spread may initially be delta neutral, but the delta of the position is likely to
change as the price of the underlying contract rises or falls. Moreover, changes in
volatility and time to expiration can also affect the delta of spread. A spread which is
delta neutral today may not be delta neutral tomorrow, even if all other conditions
remain the same. The optimum use of a theoretical pricing model requires a trader to
continuously maintain a delta neutral position throughout the life of the spread.
Continuous adjustments are impossible in real life, so a trader ought to give some
thought to when he will adjust a position. Essentially, we can consider three possibili-
ties:


Volatility Spreads 169
1. Adjust at regular intervals—In theory, the adjustment process is assumed to
be continuous because volatility is assumed to be a continuous measure of the
speed of the market. In practice, however, volatility is measured over regular time
intervals, so a reasonable approach is to adjust a position at similar regular intervals.
If a trader’s volatility estimate is based on daily price changes, the trader might
adjust daily. If the estimate is based on weekly price changes, he might adjust
weekly. This is a trader’s best attempt to emulate the assumptions built into the
theoretical pricing model.

2. Adjust when the position becomes a predetermined number of deltas long
or short—Very few traders insist on being delta neutral all the time. Most traders
realize that this is not a realistic approach, both because a continuous adjustment
process is physically impossible, and because no one can be certain that all the
assumptions and inputs in a theoretical pricing model, from which the delta is
calculated, are correct. Even if one could be certain that all delta calculations were
accurate, a trader might still be willing to take on some directional risk. But a trader
ought to Know just how much directional risk he is willing to accept. If he wants
to pursue delta neutral strategies, but believes that he can comfortably live with a
position which is up to 500 deltas long or short, then he can adjust the position any
time his delta position reaches this limit. Unlike the trader who adjusts at regular
intervals, a trader who adjusts based on a fixed number of deltas cannot be sure
how often he will need to adjust his position. In some cases he may have to adjust
very frequently; in other cases he may go for long periods of time without adjusting.
The number of deltas long or short a trader chooses for his adjustment points
depends on the size of his positions and his capitalization. A small, independent
trader may find that he is uncomfortable with a position which is even 200 deltas
long or short, while a large trading firm may consider a position which is several
thousand deltas long or short as being approximately delta neutral.
3. Adjust by fee-—This suggestion is not made facetiously. Some traders have
good market feel. They can sense when the market is about to move in one
direction or another. If a trader has this ability, there is no reason why he shouldn’t
make use of it. For example, suppose that the underlying market is at 50.00 and a
trader is delta neutral with a gamma of ~200. If the market falls to 48.00, the trader
can estimate that he is approximately 400 deltas long. If 400 deltas is the limit of
risk he is willing to accept, he might decide to adjust at this point. If, however, he
is also aware that 48.00 represents strong support for the market, he might choose
not to adjust under the assumption that the market is likely to rebound from the
support level. If he is right, he will have avoided an unprofitable adjustment. Of
course, if he is wrong and the market continues downward through the support
level, he will regret not having adjusted. If the trader is right more often than not,
there is no reason why he shouldn’t take advantage of this skill.


170 Chapter 8

ENTERING A SPREAD ORDER
In sophisticated option markets, spreads are traded as if they are one, single contract.
This means that a spread is quoted with a single bid price and a single offer price. For
example, suppose a trader is interested in buying a certain straddle and receives a quote
from a market-maker of 3.45/3.55. If the trader wants to sell the straddle, he will have
to do so at a price of 3.45 (the bid price}; if he wants to buy the straddle, he will have
to pay 3.55 (the ask price). If the trader decides he is willing to pay 3.55, neither he nor
the market-maker care whether the trader pays 1.75 for the call and 1.80 for the put,
or 1.55 for the call and 2.00 for the put, or some other combination of call and put
prices. The only consideration is that the prices of the call and put taken together add
up to 3.55.

A market-maker will always endeavor to give one bid price and one ask price for
an entire spread. If the spread is a common type, such as a straddle, strangle, butterfly,
or time spread, a bid and ask can usually be given very quickly. Of course, marKet-mak-
ers are only human. If a spread is very complex, involving several different options in
unusual ratios, it may take a market-maker several minutes to calculate the value of the
spread. But regardless of the complexity of a spread, the market-maker will make an
effort to give his best two-sided (bid and ask) market.

Spread orders, like individual option orders, can be submitted with qualifying
instructions. The most common types are market orders (orders to be filled at the
current market price) and limit orders (orders to be filled at a specified price). Other
contingency orders may also include instructions specifying how the order is to be
executed in the marketplace. The following contingency orders, all of which are defined
in Appendix A, are often used in option markets:

All Or None

Fill Or Kill

Immediate Or Cancel
Market If Touched
Market On Close

Not Held

One Cancels The Other
Stop Limit Order

Stop Loss Order

Two typical spread orders, submitted with their contingency instructions, are
shown in Figures 8-23a and 8-23b.

A broker executing a spread order is responsible for adhering to any special
instructions which accompany the order. Unless a trader knows exactly what current
market conditions are, or has a great deal of confidence in the broker who will be
handling the order, it is always a good practice to submit specific instructions with the
order as to how it is to be filled. Additionally, when one considers all the information
that must be communicated with a spread order (the expiration months, the exercise
prices, the type of options, whether the order is a buy or sell, the ratio), it is easy to see


Volatility Spreads 171
Figure 8-23a
FUTURES ORDER
Account Number ____-_>_ ds Broker: Memo
$ABCDEFGHIJKLMNOPQRSTUVWXYZ23456789%S
BUY SELL
75 Crude O11 Jan IAC 125 Crude Oil feb. 19 ©
- ZU <—anindication of the —» Yul
, prices the broker
should look at
[x | 20 Credit A\\ or None
spread ratio spread price oo
how incorrect information might inadvertently be transmitted with the order. For this
reason, it is also a good practice to recheck all orders before submitting them for
execution. Option trading can be difficult enough without the additional problems of
miscommunication.


172 Chapter 8
Figure 8—23b
(y)st | c |(P)| (are)
= — Ll
JAN~"TAPR
\
MAR} JUN 75
\O IOEX pepe 425 | 42
AUG
VOL STOCK sep] (DEC) — EXPX PREM
By(61)
j JAN | APR
: .| FEB | MAY
20 OEX KATO | 34
JUL
AUG 0}
voL stock | sep| (pec} — expx PREM.
7 | U 7. (> spread ratio
order to be executed \ Yo BI
with OEX between spread price for
these prices each 1 by 2 ratio
FILLS FILLS
en
FB/BB
EX TIME
TAKEN BY FIRM
M/M ACCT#


go Q
e @ e
