Bull and Bear Spreads
While delta neutral strategies are perhaps the most popular among active option traders,
many traders prefer to trade with a bullish or bearish perspective in the underlying
instrument. The trader who wishes to take a directional position in the underlying
instrument has the choice of doing so in either the instrument itself, buying or selling a
futures contract or stock, or in the option market. If he chooses the option market, the
trader has the opportunity to integrate option pricing theory into a bull or bear strategy
in order to take advantage of theoretically mispriced options.
NAKED POSITIONS

Since the purchase of calls or the sale of puts will create a positive delta position, and
the sale of calls or purchase of puts will create a negative delta position, we can always
take a directional position in a market by taking an appropriate naked position in either
calls or puts. If all options are overpriced (high implied volatility], we might sell puts to
create a bullish position, or sell calls to create a bearish position. If all options are
underpriced (low implied volatility], we might buy calls to create a bullish position, or
buy puts to create a bearish position.

The problem with this approach is that, as with all non-hedged positions, there is
very little margin for error. If we purchase options, we will lose money not only if the
market moves in the wrong direction, but also if the market fails to move enough in our
favor to offset the time premium in the option. If we sell options, we face the prospect
of unlimited risk if the market moves violently against us. An experienced trader will
always look for a way to improve the risk/reward characteristics of his position by
looking for positions with the greatest possible margin for error. This philosophy applies
no less to directional strategies than to volatility strategies. In directional strategies, as
in volatility strategies, this can often be done by finding an appropriate spread.

BULL AND BEAR RATIO SPREADS
If a trader believes that implied volatility is too high, one sensible strategy is a ratio
vertical spread. For example, with the underlying market at 100 suppose a June 100
Call has a delta of 50 and a June 110 call has a delta of 25. A delta neutral spreader can:
buy 1 June 100 call (50)
sell 2 June 110 calls (25)
199


200 Chapter 10
Since the spread is delta neutral, it has no particular preference for upward or downward
movement in the underlying market.

Now suppose the same trader believes that this ratio vertical spread is a sensible
strategy, but at the same time he is also bullish on the market. There is no law that
requires him to do this spread in a delta neutral ratio. If he wants this spread to reflect
his bullish sentiment, he might change the ratio slightly:

buy 2 June 100 calls (50)

sell 3 June 110 calls (25)
The trader has essentially the same ratio vertical spread, but with a bullish bias. This is
reflected in the total delta for the position of +25.

There is, however, an important limitation using this type of ratio strategy to create
a bullish or bearish position. In our example the trader is initially bullish, but the position
is still a ratio vertical spread. As such, it has a negative gamma. If the trader has
underestimated volatility, and the underlying market moves up too quickly, the spread
can invert from a positive to a negative delta. If the market rises far enough, to 130 or
140, eventually all options will go deeply into-the-money and the deltas of both the June
100 and June 110 calls will approach 100. Eventually, the trader will be left with a delta
position of -100. Even though the trader was correct in his bullish sentiment, the
position was primarily a volatility spread, so that the volatility characteristics of the
position eventually outweighed any considerations of market direction.

The delta can also invert with a backspread. Unlike a negative gamma position,
where the inversion is caused by swift price movement in the underlying contract, a
backspread can invert when the market is less volatile than expected. For example,
suppose that with the underlying market at 100 a trader believes that implied volatility
is too low. He might decide on a delta neutral backspread:

buy 2 June 110 calls (25)
sell 1 June 100 call (50)
If, however, he is bullish on the market, he can, as in the last example, change the
ratio to reflect this sentiment:
buy 3 June 110 calls (25)
sell 1 June 100 call (50)
His delta position of +25 reflects this bullish bias.

We know that as time passes, or as volatility declines, all deltas move away from
50. If time begins to pass with no movement in the underlying contract, the delta of the
June 100 call will remain at 50, but the delta of the June 110 call will start to decline.
If, after a period of time, the delta of the June 100 call declines to 10, the delta of the
position will no longer be +25, but will instead be —20. Since this spread is a volatility
spread, the primary consideration, as before, is the volatility of the market. Only
secondarily are we concerned with the direction of movement. If the trader overesti-
mates volatility, and the market moves more slowly than expected, the spread which
was initially delta positive can instead become delta negative.


Bull and Bear Spreads 201
BULL AND BEAR BUTTERFLIES AND TIME SPREADS
Butterflies and one-to-one (non-ratioed) time spreads can also be chosen in such a way
as to reflect a trader’s bullish or bearish bias. Like ratio spreads, however, their delta

characteristics can also invert as market conditions change.

With the underlying market at 100, a delta neutral trader might buy the June
95/100/105 call butterfly (buy a 95 call, sell two 100 calls, buy a 105 call). The trader
hopes that the market will sit still at 100 so that at expiration the butterfly will widen
to its maximum value of five points. If, however, a trader wants to buy a butterfly, but
is also bullish on the market, he can choose a butterfly where the inside exercise price
is above the current price of the underlying contract. If the underlying market is
currently at 100, he might choose to buy the June 105/110/115 call butterfly. Since
this position wants the underlying market at 110 at expiration, and itis currently at 100,
the position is a bull butterfly. This will be reflected in the position having a positive
delta.

Unfortunately, if the underlying market moves too swiftly, say to 120, the butterfly
can invert from a positive to a negative delta position. Since at expiration the butterfly
always has its maximum value with the underlying contract right at the inside exercise
price, the trader will now want the market to fall back from 120 to 110. Whenever the
underlying market is below 110, the position will be bullish; whenever the underlying
market is above 110, the position will be bearish.

Conversely, if the trader is bearish, he can always choose to buy a butterfly where
the inside exercise price is below the current price of the underlying market. But again,
if the market moves down too quickly and goes through the inside exercise price, the
position will invert from a negative to a positive delta.

In a similar manner, a trader can choose time spreads that are either bullish or
bearish. A long time spread always wants the near-term contract to expire exactly
at-the-money. A long time spread will be initially bullish if the exercise price of the time
spread is above the current price of the underlying market.! With the underlying market
at 100, the June/March 110 call time spread (buy the June 110 call/sell the March 110
call) will be bullish since the trader will want the underlying market to rise to 110 by
March expiration. The June/March 90 call time spread (buy the June 90 call/sell the
March 90 call) will be bearish, since the trader will want the underlying market to fall
to 90 by March expiration. However, like a long butterfly, a long time spread has a
negative gamma, so that if the market moves through the exercise price, the delta can
invert. If the market moves from 100 to 120, the June/March 110 call time spread,
which was initially bullish, will become bearish. If the market moves from 100 to 80,
the June/March 90 call time spread, which was initially bearish, will become bullish.
1. In the futures market the situation may be complicated by the fact that different futures months may

be trading at different prices. Instead of choosing a traditional time spread where both options have the
same exercise price, the trader may have to choose a diagonal spread to ensure that the position is either
bullish (delta positive) or bearish (delta negative}.


202 Chapter 10
VERTICAL SPREADS

It is common for traders to take bull or bear market positions by choosing appropriate

ratio spreads, butterflies, or time spreads, but in each of these positions volatility is still

the primary concern. A trader can be right about market direction, but if he is wrong

about volatility, the spread may not retain the directional characteristics that the trader

intended.

If a trader focuses initially on the direction of the underlying market, he might look
for a spread where the directional characteristics of the spread are the primary concern,
and volatility is of secondary importance. He would like to be certain that if the spread
is initially bullish (delta positive) it will remain bullish under all possible market
conditions. If it is initially bearish (delta negative) it will remain bearish under all
possible market conditions.

The class of spreads which meet the above requirements are known as vertical
spreads. A vertical spread always consists of one long (purchased) option and one short
(sold) option, where both options are of the same type (either both calls or both puts)
and expire at the same time. The options are distinguished only by their different
exercise prices. Typical vertical spreads might be:

buy 1 June 100 call
sell 1 June 105 call
or
buy 1 March 105 put
sell 1 March 95 put

Vertical spreads are not only initially bullish or bearish, but they remain bullish or
bearish no matter how market conditions change. Two options which have different
exercise prices but which are identical in every other respect cannot have identical
deltas. In the first example, where the trader is long a June 100 call and short a June
105 call, the June 100 call will always have a delta greater than the June 105 call. If
both options go deeply into-the-money or very far out-of-the-money, the deltas may be
almost identical. Even then, the June 100 call will have a delta fractionally greater than
the June 105 call. In the second example, no matter how market conditions change,
the March 105 put will always have a delta greater than the March 95 put.

At expiration, a vertical spread will have a minimum value of zero, if both options
are out-of-the-money, and a maximum value of the amount between exercise prices, if
both options are in-the-money. If the underlying market is below 100 at expiration, the
June 100/105 call spread will be worthless because both options will be worthless. If
the market is above 105, the same spread will be worth five points because the June
100 call will be worth exactly five points more than the June 105 call. Similarly, the
March 95/105 put spread will be worthless if the underlying market is above 105 at
expiration, and it will be worth 10 points if the market is below 95. The expiration
values of typical bull and bear vertical spreads are shown in Figures 10-1 and 10-2.


Bull and Bear Spreads 203
Figure 10-1
sell a call (put)
at a higher
exercise price
=
2
oO
rm)
2)
[e)
_
buy a call (put}
at a lower
exercise price
Figure 10-2
sell a call (put)
at a lower
exercise price
©
a
3
pa |
buy a call (put)
at a higher
exercise price


204 Chapter 10
Since a vertical spread at expiration will always have a value between zero and the
amount between exercise prices, a trader can expect the price of such a spread to be
somewhere within this range. A 100/105 call vertical spread will trade for some
amount between zero and five points; a 95/105 put vertical spread will trade for some
amount between zero and 10 points. The exact value will depend on the likelihood of
the underlying market finishing below the lower exercise price, above the higher
exercise price, or somewhere in between. If the market is currently at 80 and gives little
indication of rising, the price of the 100/105 call vertical will be close to zero, while
the price of the 95/105 puts vertical will be close to 10. If the market is currently at
120 with little likelihood that it will fall, the price of the 100/105 call vertical will be
close to five points, while the price of the 95/105 put vertical will be close to zero.

If a trader wants to do a vertical spread, he has essentially four choices. If he is
bullish he can choose a bull vertical call spread or a bull vertical put spread; if he is
bearish he can choose a bear vertical call spread or a bear vertical put spread. For
example:

bull call spread: buy aJune 100 call
sell a June 105 call
bull put spread: buy a June 100 put
sell a June 105 put
bear call spread: sell a June 100 call
buy a June 105 call
bear put spread: sell a June 100 put
buy a June 105 put

Note that a trader who is bullish can buy a 100 call and sell a 105 call, or buy a
100 put and sell a 105 put. And a trader who is bearish can buy a 105 call and sell a
100 call, or buy a 105 put and sell 100 put. This may seem counter-intuitive, since one
expects spreads which consist of puts to have characteristics which are the opposite of
those which consist of calls. Regardless of whether a vertical spread consists of calls or
puts, whenever a trader buys the lower exercise price and sells the higher exercise
price, the position is bullish; whenever a trader buys the higher exercise price and sells
the lower exercise price, the position is bearish. Call and put vertical spreads which
expire at the same time and which consist of the same exercise prices have approxi-
mately the same delta, so they have approximately the same bullish or bearish charac-
teristics.2

Given the many different exercise prices and expiration months available, how can
a trader choose the vertical spread which best reflects his directional expectations and
which gives him the best chance to profit from those expectations?

Since options have a limited life with a fixed expiration date, a trader who wants
to use options to take advantage of an expected market move must first determine his
time horizon. Is the movement likely to occur in the next month, in the next three
months, in the next nine months? If it is currently May and the trader foresees upward
2. Weare assuming for the moment that all options are European, with no possibility of early exercise.


Bull and Bear Spreads 205
movement, but believes the movement is unlikely to occur within the next two months,
it does not make much sense to take a position in June options. If his expectations are
long-term, he may have to take his position in September, or even December, options.
Of course, as he moves further and further out in time, market liquidity may become
more of a problem. This is a factor that will have to taken into consideration.

Next, a trader will have to decide just how bullish or bearish he is. Is he very
confident, and therefore willing to take a very large directional position? Or is he less
certain and willing to take only a limited position? Two factors determine the total
directional characteristics of a vertical spread:

1. The delta of the specific vertical spread

2. The size in which the spread is executed

For example, a trader who wants to take a position which is 500 deltas long
(equivalent to purchasing five underlying contracts) can either choose a vertical spread
which is 50 deltas long and execute it 10 times, or choose a vertical spread which is 25
deltas long and execute it 20 times. Both positions will leave him long 500 deltas.

The delta value of a vertical spread is determined by various factors: time to
expiration, volatility, and distance between exercise prices. Since a trader will be
required to choose an expiration date which covers the period of expected directional
movement, and since a trader will always make his best estimate of volatility over a
given period, in practice the delta will be a function of the exercise prices which he
chooses. The greater the distance between exercise prices, the greater the delta value
associated with the spread. A 95/110 bull spread will be more bullish than a 100/110
bull spread, which will, in turn, be more bullish than a 100/105 bull spread. This is
shown in Figure 10-3.

Once a trader decides on an expiration month in which to take his directional
position, he must decide which specific spread is best. That is, he must decide which
exercise prices to use. A common approach is to focus on the at-the-money options. If
a trader does this, he will have the following choices:

Bull call spread: buy anin-the-money call or buy an at-the-money call
sell an at-the-money call sell an out-of-the-money
Bear call spread: buy anat-the-moneycall or buy an out-of-the-money call
sell an in-the-money call sell an at-the-money call
Bull put spread: buyanat-the-money put or buy an out-of-the-money put
sell an in-the-money put sell an at-the-money put
Bear put spread: buyanin-the-money put or buy anat-the-money put
sell an at-the-money put sell an out-of-the-money put

With four different bull spreads and four different bear spreads available, how can
the trader choose the spread which represents the best value? One way to do this is to
use a theoretical pricing model to evaluate several different vertical spreads. This has
been done in Figure 10-4 for six different options on an underlying futures contract: an
in-the-money, at-the-money, and out-of-the-money call, and an in-the-money, at-the-


206 Chapter 10
Figure 10-3
As the exercise prices become further
apart, a vertical spread takes on
greater bullish or bearish characteristics. es
—_ en
slightly bullish / / é
moderately bullish y é
very bullish , °
money, and out-of-the-money put. The assumptions include an underlying price of 100,
12 weeks to expiration, a volatility estimate of 20%, and an interest rate of 8%.
Suppose we are interested in doing a bull call spread. Two possibilities are to buy
a 95 call and sell a 100 call, or buy a 100 call and sell a 105 call. The spreads and their
theoretical values are:
Spread Theoretical Value ) Delta
95/100 call spread 2.87 +20
100/105 call spread 1.88 . +20
Figure 10-4
Futures price = 100; Time = 12 weeks; Volatility = 20%; Interest = 8.00%
Theoretical
Option Value Delta Gamma Theta Vega
95 call 6.63 71 3.4 —.017 16
100 call 3.76 51 41 —.022 19
105 call 1.88 31 3.7 —.020 17
95 put 1.72 -27 3.4 -.019 16
100 put 3.76 -47 4.1 —.022 1g
105 put - 6.79 -67 3.7 -.019 17


Bull and Bear Spreads 207
With both spreads having the same delta of +20, it may appear that the 100/105 spread
is a better value since it is likely to be less expensive. But should this be the sole
determinant in choosing a strategy? As in all spreads, the option trader’s goal is to create
a position with positive theoretical edge, by either purchasing high value at a low price,
or selling low value at a high price. In order to achieve this goal we need to know not
only the theoretical values of the spreads, but also the prices of the spreads in the
marketplace.

From an option trader’s point of view, the relative prices of options in the
marketplace is usually represented by the implied volatility. We know the value of the
spreads based on our volatility input of 20%. What might be the prices of the spreads if
implied volatility in the option market is something other than 20%? We can answer
the question by using a theoretical pricing model with the same underlying price, time
to expiration, and interest rate, but with volatilities lower and higher than 20%. This
has been done in Figure 10-5 using volatilities of 16% and 24%, along with our estimated
volatility of 20%.

Going back to our bull call spread, suppose implied volatility is lower than our
estimate of 20%, say 16%. We can see that the price of the 95/100 spread will be
approximately 3.01, while the price of the 100/105 spread will be approximately 1.78.
We have two choices: we can pay 3.01 for a spread that is worth 2.87 (the 95/100
spread}, or we can pay 1.78 for a spread that is worth 1.88 (the 100/105 spread).
Clearly, we will prefer the 100/105 spread since it will result in a positive theoretical
edge of .10. If we were to buy the 95/100 spread we would end up with a negative
theoretical edge of .14.

Now suppose implied volatility is higher than our estimate of 20%, say 24%. We
can see that the price of the 95/100 spread will be approximately 2.77, while the price
of the 100/105 spread will be approximately 1.94. Again, we have two choices: we can
pay 2.77 for a spread that is worth 2.87 (the 95/100 spread), or we can pay 1.94 fora
spread that is worth 1.88 (the 100/105 spread). Now we will prefer the 95/100 spread
since it will result in a positive theoretical edge of .10. The 100/105 spread would result
in a negative theoretical edge of .06.

Figure 10-5
95 95/100 100 100/105 105
Volatility Call Spread Call Spread Call
16% 6.02 3.01 3.01 1.78 1.23
20% 6.63 (71) 2.87 (20) 3.76 (51) 1.88 (20) 2.57 (31)
24% 7.28 2.77 4.51 1.94 2.57
95 95/100 100 100/105 105
Volatility Put Spread Put Spread Put
16% 1.11 1.90 3.01 3.13 6.14
20% 1.72 (-27) 2.04 (20) 3.76 (-47) 3.03 (20) 6.79 (-67)
24% 2.37 2.14 4.51 2.97 7.48


208 Chapter 10
What’s happening here? Even though both spreads have the same delta values,

under one set of circumstances we seem to prefer the 95/100 spread, while under
different circumstances we seem to prefer the 100/105 spread. The reason becomes
clear if we recall one of the characteristics of option evaluation introduced in Chapter 6:

If we consider three options, an in-the-money, at-the-money, and out-of-

the-money option which are identical except for their exercise prices, the

at-the-money option is always the most sensitive in total points to a change

in volatility.
This means that when all options appear overpriced because we believe implied
volatility is too high, in total points the at-the-money option will be the most overpriced.
When all options appear underpriced because we believe implied volatility is too low,
in total points the at-the-money option will be the most underpriced. This characteristic
leads to a very simple rule for choosing bull and bear vertical spreads:

Lf implied volatility is too low, vertical spreads should focus on purchasing

the at-the-money option. If implied volatility is too high, vertical spreads

should focus on selling the at-the-money options.

Now we can see why the 100/105 call spread is a better value if implied volatility
is 16%, while the 95/100 spread is a better value if implied volatility is 24%. If implied
volatility is too low (16%), we want to buy the at-the-money (100) call. Having done
this, we have only one choice in order to create a bull spread—sell the out-of-the-money
(105) call. If implied volatility is too high (24%), we want to sell the at-the- money (100)
call. Having done this, we again have only one choice in order to create a bull
spread—buy the in-the-money (95) call.

The same principle is equally true for put vertical spreads. We always want to focus
On the at-the-money option, buying it when implied volatility is too low, and selling it
when implied volatility is too high. For example, suppose we want to do a bear put
spread with implied volatility too low. In this case we want to buy the at-the-money
(100) put. Having done this, we are forced to sell the out-of-the-money (95) put to create
our bear spread. We can see from Figure 10-5 that we will pay approximately 1.90 for
this spread, but the spread is worth 2.04. We will end up with a delta position of —20,
and a positive theoretical edge of .14.

Of course, a trader is not required to execute any vertical spread by first buying or
selling the at-the-money option. Such spreads always involve two options, and a trader
can choose to either execute the complete spread in one transaction, or leg into the
spread by trading one option at a time. In the latter case, he may decide to first trade
the in-the-money or out-of-the-money option, and trade the at-the-money option at a
later time. This is a practical trading decision he will have to make based on market
conditions and the amount of risk he is willing to accept. Regardless of how the spread
is executed, the trader should focus on the at-the-money option, either buying it when
implied volatility is too low, or selling it when implied volatility is too high.

In practice it is unlikely that one option will be exactly at-the-money, so that it may
be difficult to decide which option to buy and which to sell. In sucha case, it is usually


Bull and Bear Spreads 209
best to focus on the option which is closest to at-the-money. [f the underlying market is
at 103, with 95, 100, 105, and 110 calls available, it is logical to focus on the 105 call
since it is closest to at-the-money. If implied volatility is too low, a trader will want to
buy the 105 call; if implied volatility is too high, a trader will want to sell the 105 call.
He can then trade a different option in order to create a bull or bear vertical spread.

Nor does a trader have to include the option which is closest-to-the-money as part
of his spread. A trader who has a strong directional opinion can choose a vertical spread
where both options are very far out-of-the-money or very deeply in-the-money. The delta
values of such spreads will be very low, but a trader can create a highly leveraged
position by executing each spread many times. For example, with the underlying market
at 100, a trader who is strongly bullish might buy the 115/120 call spread (assuming
such exercise prices are available). The cost of this spread will be very low since there
is a high probability that the spread will expire worthless. Hence, the trader will be able
to execute the spread many times at a relatively low cost. If he is right and the market
does rise above 120, the spread will widen to its maximum value of five points, resulting
in very large profits. But regardless of the exercise prices chosen, if implied volatility is
low, the trader will attempt to buy the closer-to-the-money option, and if implied
volatility is high, the trader will attempt to sell the closer-to-the-money option.

The choice of the at-the-money option is slightly different when we move to stock
options. If we define the at-the- money option as the one whose delta is closest to 50,
then we may find that the at-the-money option is not always the one whose exercise
price is closest to the current price of the underlying contract. This is because the option
with a delta closest to 50 will be the one whose exercise price is closest to the forward
price of the underlying contract. In stock options, the forward price is the current price
of the stock, plus carrying costs on the stock, less expected dividends. Assuming an
underlying stock price of 99, six months to expiration, a volatility of 28%, interest rates
of 10%, and no dividend, we can see from Figure 10-6 that the 105 call has a delta of
50 and therefore acts like the at-the-money option, even though its exercise price is six
points higher than the current underlying price. Therefore, any vertical spread should
focus on the 105 call or 105 put.

The approximate prices of vertical spreads with these stock options at implied
volatilities of 23% and 33% are shown in Figure 10-7.

Figure 10-6
Stock price = 99; Time = 6 months; Volatility = 28%; Interest = 8.00%
Theoretical
Option Value Delta Gamma Theta Vega
95 call 11.97 69 1.8 -.031 .24
105 call 6.96 50 2.0 —.030 27
115 call 3.74 32 1.8 ~.025 125
95 put 4.25 -31 1.8 ~.013 22
105 put 9.20 ~50 2.0 —.011 26
115 put 15.68 68 1.8 —.004 124


210 Chapter 10
Figure 10-7
95 95/105 105 105/115 115
Volatility Call Spread Call Spread Call

23% 10.77 5.20 5.57 3.05 2.52

28% 11.97 (69) 5.01 (19) 6.96 (50) 3.22 (18) 3.74 (32)

33% 13.21 4.85 8.36 3.34 5.02

95 95/105 105 105/115 115
Volatility Call Spread Call Spread Call

23% 3.05 4.41 7.46 6.56 14.02

28% 4,25 (-31) 4,60 (19) 8.85 (-50) 6.39 (19) 15.24 (-68)

33% 5.49 4.76 10.25 6.27 16.52

As always, we can never be certain of the delta values of a spread because we can
never be certain that we have the correct inputs into the model, in particular, volatility.
If volatility turns out to be lower than our estimate, the deltas will move away from 50.
If volatility turns out to be higher than our estimate, the deltas will move towards 50.
This will change the delta values of the spreads. However, if we work around the
at-the-money option, spreads with approximately the same amount between exercise
prices will have approximately the same delta values. Our primary problem will be
deciding whether implied volatility is too high or too low.

Notice that in every case, whether with futures options or with stock options,
whether using a low volatility or a high volatility, if one leg of our spread always involves
an at-the-money option, the vertical spread which includes the in-the-money option
always has a higher price than the spread which includes the out-of-the-money option.
A new trader might take the view that since both spreads have approximately the same
delta values, it must make sense to always purchase the cheaper spread or sell the more
expensive. This ignores the purpose of option evaluation: to consider not only the initial
cost of a strategy, but to compare that to the strategy’s expected return. In our futures
option example, a trader will always have to pay more for the 95/100 call spread than
the 100/105 call spread. But if implied volatility is too high, the 95/100 spread will
also return more to the trader. To see why, suppose a trader is choosing between the
95/100 bull call spread and the 100/105 bull call spread. Consider three possible cases.
In case one, the trader is right and the market moves from 100 to 110. If that happens
both spreads will be winners since they will both widen to their maximum value of five
points. In case two, the trader is wrong and the market drops to 90. In that case both

. spreads will be losers since they will both collapse to zero. Now consider case three,
where the trader is wrong because he expected the underlying market to rise and it
didn’t. But he wasn’t terribly wrong, because it also didn’t fall. It simply remained at
100. If that happens the 100/105 spread will collapse to zero, while the 95/100 spread
will still widen to its maximum value of five points. The 95/100 spread is always more
valuable than the 100/105 spread because it has time on its side. The 100/105 spread
needs the market to rise to show a profit. The 95/100 spread doesn’t really need the


Bull and Bear Spreads 211
market to rise; it just needs for the market not to fall. The reader can confirm this by
calculating the gamma and theta positions of the spreads in Figure 10-5. The 100/105
spread has a positive gamma and a negative theta, whereas the 95/100 spread has
negative gamma and a positive theta.

If a trader is considering a bull vertical spread, how likely is it that the market will
tise? That depends on his ability to predict market direction. At the same time, he must
ask himself how likely it is that the market will move. That depends on his ability to
predict volatility. If a trader believes there is a good chance the market will move (high
volatility), and at the same time believes the movement will be to the upside (bullish on
direction), it makes sense to buy the 100/105 spread. On the other hand, if the trader
believes the market is unlikely to move significantly (low volatility), but at the same time
believes that whatever movement does occur is likely to come on the upside (also
bullish}, it makes sense to buy the 95/100 spread. In both cases the trader is trying to
maximize the return on his investment when he is right and minimize the loss when
he is wrong.

Why might a trader with a directional opinion prefer a vertical spread to an outright
long or short position in the underlying instrument? For one thing, a vertical spread is
much less risky than an outright position. A trader who wants to take a position which
is 500 deltas long can either buy five underlying contracts or buy 25 vertical call spreads
with a delta of 20 each. The 25 vertical spreads may sound riskier than five underlying
contracts, until we remember that a vertical spread has limited risk while the position
in the underlying has open-ended risk. Of course, greater risk also means greater reward.
A trader with a long or short position in the underlying market can reap huge rewards
if the market makes a large move in his favor. By contrast, the vertical spreader’s profits
are limited, but he will also be much less bloodied if the market makes an unexpected
move in the wrong direction.

Experienced traders accept the fact that they are human, and that their directional
forecasts will occasionally be wrong. When that happens the vertical spreader has a
distinct advantage over the trader with an outright position in the underlying market.
By intelligently estimating volatility, an option trader can decide whether he wants time
working for or against him. When he chooses to have time on his side (positive theta),
he can sometimes show a profit when the outright trader either breaks even or shows
a loss. When he chooses to have time working against him (positive gamma), the option
trader’s losses when he is wrong about market direction will often be less than the losses
from an outright underlying position.


go 11
e e
_ Option Arbitrage
One important characteristic of options is that they can be combined with other options
or underlying contracts to create positions with characteristics which are almost
identical to some other contract or combination of contracts. This type of replication
leads to a new category of trading strategies which are unique to the option market.
SYNTHETIC POSITIONS
Suppose a trader has the following position where all options are European (no early
exercise permitted):
long a June 100 call
short a June 100 put
What will happen to this position at expiration? It may seem that one cannot answer
the question without knowing where the underlying contract will be at expiration.
Surprisingly, the price of the underlying contract does not affect the outcome. If the
underlying contract is above 100, the put will expire worthless, but the trader will
exercise the 100 call. This results in his buying the underlying contract at 100.
Conversely, if the underlying contract is below 100, the call will expire worthless, but
the trader will be assigned on the 100 put. This also results in his buying the underlying
contract at 100.

Ignoring for the moment the unique case when the underlying contract is right at
100, at June expiration the above position will always result in the trader going long the
underlying instrument at the exercise price of 100. He will go long, either by choice
(the underlying contract is above 100 and he exercises the 100 call} or by force (the
underlying contract is below 100 and he is assigned on the 100 put). We refer to this
position as a synthetic long underlying. The position has the same characteristics as the
underlying contract, but won’t actually become an underlying contract until expiration.

If the trader takes the opposite position, selling a June 100 call and purchasing a
June 100 put, he has a synthetic short underlying. This position will always result in his
selling the underlying contract at the exercise price of 100, either by choice (the
underlying contract is below 100 and he exercises the 100 put) or by force (the
underlying contract is above 100 and he is assigned on the 100 call).

213
|


214 Chapter I 1

We can express the foregoing relationships as follows:

synthetic long underlying = long call + short put
synthetic short underlying = short call + long put
where all options expire at the same time and have the same exercise price.

A synthetic position acts very much like its real equivalent. For each point the
underlying instrument rises, a synthetic long position will gain approximately one point
in value and a synthetic short position will lose approximately one point in value. This
leads us to conclude, correctly, that the delta of a synthetic underlying position is
approximately 100. If the delta of the June 100 call is 75, the delta of the June 100 put
will be approximately —25. If the delta of the June 100 put is -60, the delta of the June
100 call will be approximately 40. Ignoring the positive sign associated with a call and
the negative sign associated with a put, the deltas of calls and puts with the same
underlying contract, expiration date, and exercise price will always add up to approxi-
mately 100. As we will see, interest rates, as well as the possibility of early exercise, can
cause the delta of a synthetic underlying position to be slightly more or less than 100.
But for most practical calculations, traders tend to look at a synthetic underlying position
and mentally assign it a delta of 100.

Rearranging the components of a synthetic underling position, we can create four
other synthetic relationships:

synthetic long call = long an underlying contract + long put
synthetic short call = short an underlying contract + short put

. synthetic long put = short an underlying contract + long call
synthetic short put = long an underlying contract + short call

Again, all options must expire at the same time and have the same exercise price.
Each synthetic position has a delta approximately equal to its real equivalent and will
therefore gain or lose value at approximately the same rate as its real equivalent.

If the underlying instrument in our examples is a June futures contract, we can
create six synthetic positions:

synthetic long June future = long June 100 call + short June 100 put |
synthetic short June future = short June 100 call + Jong June 100 put
synthetic long June 100 call = long June future + long June 100 put
synthetic short June 100 call = short June future + short June 100 put
synthetic long June 100 put = short June future + long June 100 call
synthetic short June 100 put = long June future + short June 100 call

We need not create a synthetic position using the 100 exercise price. We can
choose any available exercise price. A long June 110 call together with a short June 110
put is still a synthetic long June futures contract; however, at June expiration the June
futures contract will be purchased at 110. A short June 95 call together with a long June
95 put is a synthetic short June futures contract. But at expiration the June futures
contract will be sold at 95.
