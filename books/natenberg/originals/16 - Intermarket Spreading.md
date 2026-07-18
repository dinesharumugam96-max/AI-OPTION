Intermarket Spreading

While most spreading takes place within one underlying stock, commodity, or index
(intramarket spreading}, a trader need not limit himself to such a narrow playing field.
If a trader can identify a relationship between contracts in two different markets, and
finds that the instruments are mispriced relative to each other, it is possible to spread
one instrument or its derivative products against another instrument or its derivative
markets (intermarket spreading).

For example, suppose a trader follows two instruments, ABC and XYZ, and decides
that ABC will be stronger than XYZ over the next several months. Based on this
assessment, the trader might create a spread by purchasing ABC and selling XYZ.

Let’s assume the trader purchases ABC at its current price of 50, and sells XYZ at
its current price of 100. If ABC rises to 53 and XYZ falls to 98, the trader will show a
five-point profit since he can buy back the spread, which he originally sold for 50, at 45.
Note that it is not necessary for ABC to rise and XYZ to fall. If ABC rises to 60 and XYZ
rises to 105, the trader will still realize a five-point profit. Or if ABC falls to 47 and XYZ
falls to 92, the trader will realize the same five-point profit. All that is necessary is that
in total points ABC is stronger, or less weak, than XYZ.

Suppose that after initiating the spread, the trader finds that ABC has risen to 60,
while XYZ has risen to 115. The spread seems to have gone against the trader as it has
widened from the original price of 50 to 55. In point terms the trader was wrong since
XYZ was five points stronger than ABC. But many traders would still contend that ABC
was stronger than XYZ since ABC rose 20% (10/50) while XYZ only rose 15% (15/100)
over the same period. If a trader chooses to measure movement in percent terms, he
cannot simply buy ABC and sell XYZ. In order to equalize the percent price changes, his
spread must be long and short an equal number of points. In order to accomplish this,
for each 100-point XYZ contract the trader sells, he must purchase two 50-point ABC
contracts. Now he is long and short an equal number of points. If ABC rises to 60 (a
20% gain) and XYZ rises to 115 (a 15% gain), he will show a profit of:

2 x (60 -50)-1x (115-100) =5
If ABC falls 6% to 47 and XYZ falls 10% to 90, the trader will likewise realize a profit
Since:
-2 x (50 — 47) + 1 x (100 - 90) = 4
Now in order to make a profit, ABC need only be stronger (or less weak) than XYZ in
Percent terms.
331


332 Chapter 16
In our example we tried to ensure that we were long and short the same number
of points on each side of our spread. However, the situation can be further complicated if
the point values of the instruments are unequal. Suppose that each point in ABC is worth
$400, while each point in XYZ is worth $100. Now if we buy two ABC contracts and sell
one XYZ contract to equalize the point values, we find that the dollar value of our ABC
position is $400 x 2 x 50 = $40,000, while the dollar value of our XYZ position is $100
x 1 x 100 = $10,000. If ABC falls 6% to 47 and XYZ falls 10% to 90, the result will be:
[-2 x (50 — 47) x $400] + [1 x (100 -— 90) x $100} = -$2,400
Even though ABC outperformed XYZ in percent terms, we still ended up losing because
the dollar values of each point were different.

The trader’s ultimate goal is to equalize the dollar value of each side of his spread.

If he wants to achieve this, he must ensure that:
(ABC contracts) x (price of ABC) x (point value of ABC) =
(XYZ contracts) x (price of XYZ) x (point value of XYZ)
He must therefore sell two contracts of XYZ for each one contract of ABC which he
buys, since:
1 x 50 x $400 = 2 x 100 x $100

Putting things in slightly different form, we can express the proper ratio of XYZ
contracts to ABC contracts required for a balanced spread as:

(price ABC / price XYZ) x (point value of ABC / point value of XYZ)

= (50 / 100) x (40/10)
= 2 (2:1 ratio)

Now suppose that instead of creating his spread using the underlying instruments
ABC and XYZ, the trader decides to create his spread using options on one or both
instruments. That is, the trader wants to get long ABC and/or short XYZ by either
buying or selling an appropriate number of options. A logical starting point might be to
consider the delta positions of each spread. In traditional terms each underlying contract
has a delta of 100, and if we buy one ABC contract and sell one XYZ contract we seem
to have a neutral spread. But we already know that the price and the point value of the
instruments are different. For purposes of intermarket spreading it might be useful to
consider the dollar delta ($delta) of each instrument, the total dollar value of the
contract divided by 100:

$delta = (contract price x point value} / 100

We can interpret the $delta as the dollar value change for a one-percent change in
the price of the underlying contract. This is slightly different than the traditional
interpretation of the delta, the change in a contract’s value for a one-point change in the
price of the underlying contract. However, the $delta makes it easier to create and
evaluate delta positions between instruments trading at different prices and with
different point values.


Intermarket Spreading 333

Using the $delta calculations, for ABC we have a $delta of 50 x $400 / 100 =
$200. For XYZ we have 100 x $100 / 100 = $100. For purposes of delta calculations
we can see that each delta of ABC is worth two deltas of XYZ. A balanced spread
therefore requires us to sell (buy) two deltas of XYZ for each one delta of ABC which
we buy (sell). This is simply another way of expressing the proper ratio of underlying
instruments required for a balanced spread.

We can also assign a $delta to an option by multiplying the $delta of the underlying
contract by the option’s delta, keeping in mind that, even though deltas are often
expressed in whole numbers for convenience, they really represent a percent or decimal
fraction:

option $delta = underlying $delta x option’s delta
An option’s $delta represents the dollar change in its theoretical value for a one percent
change in the price of the underlying contract. An ABC call with a delta of 80 has a
$delta of:
$200 x .80 = $160
An XYZ put with a delta of -30 has a $delta of:
$100 x -.30 = -$30

Given the $delta relationship, if we want to get long ABC and short XYZ, and we
want to have the same number of dollars at risk on each side of the spread, we need to
be long and short an equal number of $deltas. In other words, in a $delta neutral
position:

number of ABC contracts x contract deltax $deltaof ABC
must equal
number of XYZ contracts x contract delta x $delta of XYZ
Suppose ABC and XYZ are futures contracts with the following options available:
CABO YZ
Exercise Call Put Exercise Call Put
price delta delta price delta delta
45 80 —20 95 70 =~. -30
50 50 —50 100 50 -50
55 20 -80 105 30 -70
Some typical $delta neutral spreads might be:
long 10 ABC futures / short 40 XYZ 100 calls
long 10 ABC 45 calls / short 16 XYZ futures
long 10 ABC 50 calls / long 20 XYZ 100 puts
short 30 ABC 45 puts / long 40 XYZ 95 puts
long 35 ABC 55 calls / short 20 XYZ 95 calls


334 Chapter 16
Each of these spreads is essentially balanced, because our $delta position in ABC options
is exactly offset by an opposing $delta position in XYZ. Since we are always long ABC
deltas and short XYZ deltas, for small movements in the underlying contracts, each
spread will be profitable as long as ABC is stronger than XYZ.

Why would a trader consider taking a position in options rather than the underlying
instrument? When a trader considers an option’s theoretical value, in a sense he is
comparing the option’s value to the value of the underlying instrument. That is why the
correct use of an option’s theoretical value requires us to establish a hedge against the
underlying instrument. If options are underpriced compared to theoretical value, a
trader will want to buy options rather than take an equivalent position in the underlying
instrument; if options are overpriced compared to theoretical value, a trader will want
to sell options rather than take an equivalent position in the underlying instrument.
From an option trader’s point of view, the determination of whether options are
overpriced or underpriced depends on one’s opinion of volatility. If implied volatility is
low compared to a trader’s forecast, options are underpriced; if implied volatility is high,
options are overpriced. An option trader will prefer to take a position in the option
market rather than in the underlying instrument if he believes that implied volatility is
too low or too high.

In our example, if a trader is in agreement with the implied volatility in both ABC
and XYZ options, there is nothing to be gained by taking an option position rather than
a position in the underlying instrument. Suppose, however, that implied volatility in
ABC options is 22% but the trader believes that 24% is a more reasonable volatility. Now
options are underpriced. If the trader wants to take a long position in ABC as part of his
spread, he will be better off doing so by purchasing ABC calls. He will not only have his
intermarket spread, but will, at the same time, be creating a position with a positive
theoretical edge. On the other hand, if the trader believes that 20% is a reasonable
volatility for ABC options, but implied volatility is 22%, the trader will be better off
selling ABC puts. The sale of overpriced puts will create a long position in the ABC
market while also creating a positive theoretical edge.

A trader can take the same approach in the XYZ market. If he wants to take a short
position in XYZ as part of his intermarket spread, and believes implied volatility in XYZ
options is fairly priced, he can simply sell the underlying XYZ contract. Alternatively, if
he believes implied volatility is too low, he can buy puts; if he believes implied volatility
is too high, he can sell calls.

What types of markets lend themselves to intermarket spreading? Since a trader
who enters into an intermarket spread makes the assumption that there is a relationship
between the markets involved, the important question for most traders is the closeness
of that relationship. A trader is much more likely to construct an intermarket spread in
markets which have similar characteristics, or where the markets are driven by the same
forces, than in those where no apparent similarity exists. While a trader might find it
difficult to identify a relationship between corn and Deutschemarks, he might very well
find a relationship between corn and soybeans, or between Deutschemarks and Swiss
Francs. In the same way, he might not find a relationship between gold and the stock
of General Motors Corp., but he might find a relationship between gold and silver, or


Intermarket Spreading 335
between General Motors Corp. stock and Ford Motor Co. stock. Clearly, some instru-
ments are more closely related than others. The closer the relationship, the more such
instruments lend themselves to intermarket spreading.
AN INTERMARKET HEDGE

Because intermarket spreading is most common in markets with close relationships, it
is not surprising that among the most common markets for intermarket spreading are
those where one or more products are derived from some other product. For example,
since both heating oil and gasoline are derived from crude oil one would expect price
movements in these three markets to be closely correlated. If demand rises for heating
oil or gasoline, forcing up the price of these products, then the price of crude oil is also
likely to rise. Similarly, if the supply of crude oil is disrupted and prices consequently
rise, then the price of gasoline and heating oil is also likely to rise.

Refiners who purchase crude oil and refine it into gasoline and heating oil are often
sensitive to the value of crack spreads, the spread between the price of crude oil and its
derivative products. For example, a refiner who purchases crude oil and refines it into
gasoline is concerned that the price of crude oil will rise and that the price of gasoline
will fall. If crude oil is at $19.00 per barrel and gasoline at $.5400 per gallon, the price
of a simple crude oil/gasoline crack spread is:!

($.54 x 42} - $19.00 = $3.68 per barrel .

If the refiner is satisfied with the $3.68 profit margin, he might protect his position by
purchasing crude oil futures at $19.00 and selling an equal number of gasoline futures
at $.5400.? If, however, he has an opinion on the volatility of either crude oil or gasoline,
and this opinion differs from the implied volatility in the option market, he can take
either position in options. If he feels that implied volatility in crude oil is unusually low
(high), he can take his long position by purchasing calls (selling puts). If he feels that
implied volatility in gasoline is unusually low (high), he can take his short position by
purchasing puts (selling calls).

While most intermarket spreads consist of opposing positions in two different
Markets, there is no reason why an intermarket spread cannot be extended to multiple
instruments. For example, some refining operations produce a combination of both
gasoline and heating oil. In a typical combination 3:2:1 crack spread, from each three
barrels of crude oil which the refiner purchases he expects to produce two barrels of
gasoline and one barrel of heating oil. With crude oil at $19.00 per barrel, gasoline at
$.5400 per gallon, and heating oil at $.5800 per gallon, the value of a3:2:1 crack spread
is:

((2 x 42 x $.5400) + (1 x 42 x $.5800) — (3 x $19.00)] / 3 = $4.24 per barrel
1. Since gasoline and heating oil are quoted in cents per gallon, and a barrel contains 42 gallons, the
gasoline or heating oil price must be multiplied by 42 in order to calculate its price per barrel.
2. Although this is not a $delta neutral position, since the dollars at risk in crude oil are not equal to the
dollars at risk in gasoline, it is still an intermarket spread since one market is being spread off against
another market.


336 Chapter 16
Again, if the refiner is satisfied with the $4.24 profit margin, he can simply buy crude
oil futures and sell gasoline and heating oil futures in a 3:2:1 ratio. For each three crude
oil futures which he purchases, he can sell two gasoline futures and one heating oil
future. If, however, the refiner has an opinion on the volatility of any of these products,
he may find it advantageous to take his long or short position in the option market rather
than in the futures market.
VOLATILITY RELATIONSHIPS

A close price relationship between markets may also mean that the markets have similar
volatility characteristics. This may enable the trader to identify mispriced options
without the necessity of picking the right volatility for either market. Returning to our
ABC and XYZ contracts, suppose that a trader thinks ABC will be stronger than XYZ,
and wants to take a long position in ABC and a short position in XYZ. If the implied
volatility of ABC is 20% and the implied volatility of XYZ is 24%, the trader might now
have reason to take his position in options rather than in the underlying instruments. If
the market were to rise, the trader expects ABC to go up faster than XYZ since ABC is
expected to be stronger than XYZ. In the trader’s estimation, ABC ought to have a
greater volatility. But the implied volatilities reflect the opposite view. The marketplace
seems to believe that if both ABC and XYZ rise in price, XYZ (with its implied volatility
of 24%) will rise more quickly than ABC (with its implied volatility of 20%). Clearly, the
prices in the marketplace do not reflect the trader’s opinion of market conditions. The
trader can take advantage of this situation by purchasing ABC calls and selling XYZ calls.

Note that the trader has not made any attempt to predict the right volatility for
either ABC or XYZ. He has simply made the assumption that the implied volatilities do
not reflect his view of market conditions.

If the trader wants to construct a $delta neutral spread he must still determine the
delta of the options involved. Since the $delta, like all deltas, is sensitive to changes in
volatility, it may seem that the trader will need a specific volatility to calculate the
$delta. He can avoid this problem if he decides to use at-the-money options. No matter
what the volatility, he knows that an at-the-money option will have a delta of approxi-
mately 50. If ABC is trading at 50 and XYZ is trading at 100, he can buy ABC 50 calls
with an implied volatility of 20%, and sell XYZ 100 calls with an implied volatility of
24%. If there are 70 days remaining to expiration, with interest rates at 6%, the price of
the ABC 50 call would be 1.73 (a dollar price of $692) and the price of the XYZ 100
call would be 4.14 (a dollar price of $414). Since the $delta of ABC is $200 and the
$delta of XYZ is $100, a typical $delta neutral spread might consist of purchasing 10
ABC 50 calls and selling 20 XYZ 50 calls. The value of such a spread at expiration is
shown in Figure 16-1.

In Figure 16-1 we can see that if ABC is stronger than XYZ, as the trader believes,
the spread will show an ever increasing profit as ABC continues to outperform XYZ.
Note that the trader will also show a profit if the market falls in both ABC and XYZ, or
if ABC and XYZ move up at the same rate. This is because the trader received more for
the XYZ options which he sold than he paid for the ABC options which he bought. If


Intermarket Spreading 337
Figure 16-1: Long 10 ABC 50 Calls/Short 20 XYZ 100 Calls
ABC moves up twice
as fast as XYZ
ABC moves up 33% \ wee <
faster than XYZ ean .

é wo _ — moves up at the

a - a Sane rate az

|
48 49 50 51 52 53 54 55 56 57 58 59 60
ABC Price

the market falls and the entire position ends up worthless, or if ABC and XYZ move up
at the same rate, the trader is left with a profit equal to the excess price of XYZ options.
The only market conditions which would hurt this spread would be an upward move
in both ABC and XYZ, with XYZ outperforming ABC.

What action could the trader take if the implied volatilities were reversed, with
ABC having an implied volatility of 24% and XYZ having an implied volatility of 20%?
Now if ABC and XYZ both rise, the marketplace expects ABC to outperform XYZ. Since
this is also what the trader believes, there does not seem to be any opportunity. But
Suppose, instead of buying calls in ABC and selling calls in XYZ, the trader decides to
take his long position in ABC by selling puts, and his short position in XYZ by purchasing
Puts. Assuming, again, that he uses at-the-money puts which he knows to have a delta
of approximately -50, he might create a $delta neutral position by selling 10 ABC 50
Puts and buying 20 XYZ 100 puts. If the market moves up, and ABC is stronger than
XYZ, all the options will collapse to zero. He will be left with a profit equal to the excess
credit when he sold ABC 50 puts at an implied volatility of 24% and bought XYZ 100
Puts at an implied volatility of 20%. And if the market moves down, based on his
assumption that ABC will be stronger than XYZ, the trader expects XYZ to move down
More quickly than ABC. Hence, the XYZ puts will appreciate more rapidly than the ABC
Puts, leaving the trader with an ever-increasing profit. The results of this strategy is
shown in Figure 16-2.


338 Chapter 16
Figure 16-2: Short 10 ABC 50 Puts/Long 20 XYZ 100 Puts

os . XYZ moves down

— . twice as fast as ABC
2 XYZ moves down oS ; J
4 33% faster than ABC a
}
40 41 42 43 44 45 46 47 48 49 50 51 52
ABC Price

In the foregoing examples we used at-the-money options which we knew to have
a delta of 50. What about using either in-the-money or out-of-the-money options? Now
the situation becomes more complex. If we use at-the-money options we are only
required to determine that ABC and XYZ implied volatilities are mispriced with respect
to each other. If, however, we start to vary the options’ exercise prices, we need to
determine not only whether ABC and XYZ options are mispriced with respect to each
other, but also whether the individual implied volatilities are too high or too low.
Whenever options appear cheap because implied volatility is lower than a trader’s
volatility forecast, the trader will try to buy out-of-the-money options (options with
lower deltas). Whenever options appear expensive because implied volatility is higher
than a trader’s volatility forecast, the trader will try to sell out-of-the-money options.

For example, if ABC options not only appear too cheap with respect to XYZ options,
but also appear too cheap compared to a trader’s volatility forecast for ABC, the trader
will try to buy ABC options with smaller deltas and sell XYZ options with larger deltas.
Assuming the trader wants to be long ABC and short XYZ, he might buy ABC 55 calls
and sell XYZ 100 calls. Or he might buy ABC 50 calls and sell XYZ 95 calls. He is trying
to create an intermarket call backspread, by purchasing options with smaller deltas, and
selling options with larger deltas. In the same way, if ABC options appear too expensive
with respect to XYZ, and also appear too expensive compared to a trader’s volatility
forecast, he might take his long position in ABC by selling puts with lower deltas, and
take his short position in XYZ options by purchasing puts with higher deltas. This will


Intermarket Spreading 339
create an intermarket put ratio vertical spread. Examples of an intermarket call
packspread and an intermarket put ratio vertical spread are shown in Figures 16-3 and
16-4. Note that such spreads are sensitive not only to the volatility relationship between
ABC and XYZ, but also to the general level of volatility. A backspread wants the market
to become more volatile; a ratio vertical spread wants the market to become less volatile.
INTERMARKET VOLATILITY SPREADS
Suppose a trader has decided that ABC and XYZ ought to have very similar volatilities,
put he finds that the implied volatility of ABC options, at 20%, is markedly different than
the implied volatility of XYZ options, at 25%. If the trader also believes that one market
will outperform the other, he might take a position by purchasing calls (puts) in one
market and selling calls (puts) in the other market. But suppose the trader has no opinion
on the relative strengths of the two markets. His only opinion is that options in one
market are too cheap or expensive in relation to options in the other market. He simply
wants to be long volatility in one market and short volatility in the other. What can he
do?

Suppose the trader purchases ABC calls and sells XYZ calls. If he is right about
volatility and both markets move in the same direction, he will always show some profit
(Figure 16-1}. But his profit will be greatest when ABC and XYZ rise in price. In the
same way, if the trader purchases ABC puts and sells XYZ puts, he will always show
Figure 16-3: Long 21 ABC 55 Calls/Short 12 XYZ 95 Calls

ABC moves up 33% ,
faster than XYZ, or moves aw
down 33% slower than XYZ i, /

ABC moves up twice as F /
8 fast as XYZ, or moves af
g down half as fast as XYZ if
oS f /
40 41 42 43 44 #45 46 47 #48 #49 #50 51 52 #53 54 55 56 57 58 59 60
ABC Price


340 Chapter 16
Figure 16-4: Short 21 ABC 45 Puts/Long 12 XYZ 105 Puts
ABC moves up twice as
fast as XYZ, or moves
down half as fast as XYZ
2 é / NN .
va /, ABC and XYZ move up and
Y / down at the same rate ;
/
/ ABC moves up 33% ;
faster than XYZ, or moves
down 33% slower than XYZ
40 41 42 43 44 45 46 47 48 #49 #50 561 52 53 54 5&6 56 57 58 59 60
ABC Price
some profit (Figure 16-2). But now his profit will be greatest when ABC and XYZ fall in
price. A trader who has only a volatility opinion can combine these strategies to create
an intermarket spread which is based solely on the assumption of a mispriced volatility
relationship between the two markets. That is, the trader can buy straddles or strangles
in one market and sell straddles or strangles in the other market.

Since the trader is not taking a position on what the correct volatility is for ABC or
for XYZ, but rather on the relative volatility between the two markets, he can’t
determine the exact delta for the options. The easiest way to solve this problem is to
focus on at-the-money straddles. Regardless of the correct volatility, he knows that
at-the-money options have deltas of approximately 50.

Suppose the trader decides to buy 20 ABC 50 straddles. How many XYZ 100
straddles should he sell if he wants the value of the total position to be dependent only
on the volatility relationship between the two markets? The trader can think of his
position as an ABC/XYZ call spread, combined with an ABC/XYZ put spread. Since
ABC has a $delta of $200, the trader’s total $delta position in ABC 50 calls is:

20 x $200 x .50 = $2000
The $delta of XYZ is $100, so each XYZ call has a $delta of $100 x .50 = $50. The
correct number of XYZ calls to sell is therefore:
$2,000 / $50 = 40


Intermarket Spreading 34]
The arithmetic is essentially the same for ABC and XYZ puts, each having a delta of -S0.
If the trader buys 10 ABC SO puts, his $delta position is:
10 x $200 x -.50 = -$2000

With the $delta for the XYZ 100 put of -$50 we need to sell 40 XYZ 100 puts to balance
the 20 ABC 50 puts which we purchased. The complete position is:

long 20 ABC 50 calls short 40 XYZ 100 calls

long 20 ABC 50 puts short 40 XYZ 100 puts
The value of this position at expiration is shown in Figure 16-5.

Note in Figure 16-5 that if ABC and XYZ move at the same rate, the position will
always show a profit equal to the excess premium received for XYZ options (implied
volatility = 25%) over the premium paid for ABC options (implied volatility = 20%).
Suppose the implied volatilities of 20% for ABC and 25% for XYZ turn out to be correct.
This means that XYZ will move 25% faster than ABC since 25/20 = 1.25. If this happens
we can see from Figure 16-5 that the spread will now act like a short straddle, showing
its maximum value if the market sits still and showing a loss if the market makes a big
move.

If the trader believes that XYZ will move faster than ABC, as indicated by the
implied volatilities, he might alter the ratio. If XYZ does have a volatility 25% greater
than ABC, the trader can rebalance the spread by purchasing 25% more ABC straddles
than he originally intended. Instead of purchasing 20 ABC straddles he can purchase 25
ABC straddles. The effect of doing the spread in this new ratio is shown in Figure 16-6.

We can see from Figure 16-6 that in the new size of 25 x 40 the spread breaks even
if XYZ does move 25% faster than ABC. But the position acts like a long straddle if ABC
and XYZ move at the same rate. In the new size of 25 x 40 the volatility difference
between the two contracts has become a factor in determining the correct ratio.
Originally, the trader balanced his spread based on the following relationship:

ABC contracts x $delta of ABC x ABC option delta ,

must equal .

XYZ contracts x $delta of XYZ x XYZ option delta
But taking into consideration the different volatilities of the two contracts, the spread is
now balanced if:

ABC contracts x $delta of ABC x ABC option delta x ABC volatility
equals
XYZ contracts x $delta of XYZ x XYZ option delta x XYZ volatility
Our XYZ call position is:
40 x $100 x .50 x .25 = $500
Taking into consideration the volatility, each ABC call has a $delta of
$200 x .50 x .20 = $20


342 Chapter 16
Figure 16-5: Long 20 ABC 50 Calls/Long 20 ABC 50 Puts
Short 40 XYZ 100 Calls/Short 40 XYZ 100 Puts
/ same rate
4 a XYZ LZ se ~
Pa 25% faster than ABC ’ a
40 41 42 43 44 45 46 47 48 #49 50 51 52 53 54 55 56 57 58 59 60
ABC Price
Therefore, the proper number of ABC contracts required to balance the spread is
500/20, or 25 contracts. The spread is now completely balanced since:
25 x $200 x .50 x .20 = 40 x $100 x .50 x .25
We can see that the volatility relationship between the two contracts can be an
important factor in determining the proper ratio in an intermarket volatility spread.
Since predicting the correct volatility of even one underlying contract can be such a
difficult task, what chance does the trader have of being correct about the volatility of
two different contracts? The important consideration in an intermarket spread is not
necessarily the volatility of each individual contract, but the volatility relationship
between the contracts. If a trader can determine the relationship, the actual volatility
might not affect the spread value. For example, if we determine that XYZ is always 25%
more volatile than ABC, the actual volitilities of ABC and XYZ don’t really matter. The
ratio is the same whether the volatility of ABC is 20% and XYZ is 25%, or ABC is 12%
and XYZ is 15%, or ABC is 28% and XYZ is 35%. In each case XYZ is 25% more volatile
than ABC, so the ratio of XYZ to ABC is the same.
Is it possible to identify markets with well defined volatility relationships? While
there can be no absolute answer, some markets do seem to be so closely related that
their volatilities take on a well defined relationship.


Intermarket Spreading 343
Figure 16-6: Long 25 ABC 50 Calls/Long 25 ABC 50 Puts
Short 40 XYZ 100 Calls/Short 40 XYZ 100 Calls

ABC and XYZ move up and

down at the same rate

&
\ up and down
25% faster than ABC
40 41 42 43 44 45 46 47 #48 #449 #50 51 52 53 54 55 56 57 58 59 +60
ABC Price

For example, several indexes exist which track the performance of the U.S. stock
market. Not only might we expect these indexes to move up or down together, at least
over longer periods of time, but we might also expect them to have similar volatility
characteristics. As an example, the 50-day historical volatilities of two of these indexes,
the S&P 100 (OEX) and the New York Stock Exchange Composite Index (NYA), are
shown in Figure 16-7. There is clearly some relationship between the volatility of these
two indexes, but how close is the relationship? To help answer the question, NYA
volatility has been plotted as a percent of OEX volatility in Figure 16-8. We can see that
NYA volatility is typically somewhere between 80% and 95% of OEX volatility. As a
rough estimate we might decide that on average NYA volatility is approximately 87%
of OEX volatility.

Suppose we find that OEX options, traded on the Chicago Board Options Exchange,
and NYA options, traded on the New York Stock Exchange, are trading at approximately
the same implied volatility. Since we expect the NYA to be approximately 13% less
volatile than the OEX, how can we construct a strategy which exploits this apparent
mispricing between OEX and NYA options? If we decide to buy at-the-money OEX
straddles and sell at-the-money NYA straddles, and also take into consideration the
relative volatilities of the two markets, we know that in a balanced spread:


344 ; Chapter 16
nN
@
aT?
a ed
ca
Sy N
2 = Se *
sz .
ro) %.. a
og x. oe ES
Oo _ <= al
2 ag _
ee 3
te,
i s00ed = >
: a >= a
ee BS @
Bare S
eiliciaaceae= OE z = .
z pening 2 |O
ee, ©
pre oe >
— “? [o})
&.,
SS iL. a
ae) = 3
= ah <
mL ; senangnaseeste™ Cop)
2
Oe fee]
= e ‘t
f Sen 3
= z
2 os
wri
- © x N =) Ly © t i) °o oS
KC Pav] PY rat] - - - - bad
I
2 (%) AWelOA peziyenuuy
2
=
Ry
Li.


Intermarket Spreading - 345
N
@
ley)
| 2
! <
| <
: ®
s) — 3
< ! <
; | a
|
Cy | | ! ©
: ! \ ' = >
i ; | i ie)
= | | |
S | ©
=) | «©
> 4
«ck Ps x x x 23
So Lo o ifs) Oo w
> o fo) o ioe) roe) ; 6S
= 7
&
©
@
ten
3
a
i


346 Chapter 16
number of OEX straddles x OEX $delta x .87
must equal
number of NYA straddles x NYA $delta

Suppose the OEX is at 440 and the NYA is at 260. Since both contracts have the same
point value of $100, the $deltas for the two indexes are:

OEX $delta = 440 x $100 / 100 = $440

NYA $delta = 260 x $100 / 100 = $260
For each NYA straddle which we sell, we must purchase .87 x 260/440, or approxi-
mately .51 OEX straddles. If we were to purchase 20 OEX 440 straddles, a balanced
intermarket volatility spread would require us to sell approximately 39 NYA 260
straddles, since 39 x .51 = 20. Our spread might consist of:

long 20 OEX 440 calls / long 20 OEX 440 puts
short 39 NYA 260 calls / short 39 NYA 260 calls

If the OEX straddles are purchased and the NYA straddles sold at the same implied
volatility, the value of the position at expiration is shown in Figure 16-9.

Note that if both contracts move in the same direction and, as we expect, NYA
volatility is 87% of OEX volatility, the position shows a constant profit equal to the
expected 13% difference in the volatilities. Even if we double or triple volatility, the
profit to the position will be identical, as long as NYA volatility is 87% of OEX volatility.

We can see from Figure 16-8 that NYA volatility need not be exactly 87% of OEX
volatility. What will our position look like if NYA volatility turns out to be near the upper
range of OEX volatility, perhaps 95%, or near the lower range of OEX volatility, perhaps
80%. These two possibilities have also been plotted in Figure 16-9. In the former case
our position will begin to act like a short straddle, and any increase in volatility will
reduce the value of the position. In the latter case our position will begin to act like a
long straddle, and any increase in volatility will increase the value of the position.
Obviously, if we were to focus on a risk to our position, the risk would be that NYA
volatility would increase relative to OEX volatility. Even with this risk the spread still
looks very attractive since we have considerable margin for error.

In a typical volatility spread a trader often focuses on the delta, gamma, theta, and
vega characteristics of the spread. We might also want to consider these sensitivities
with respect to an intermarket spread. Just as we found it convenient to calculate a
$delta to compare contracts in different markets, we will also find it convenient to
calculate the $gamma, $theta, and $vega. The definitions and interpretations are:

$gamma = underlying $delta x option’s gamma x underlying point value / 100
(the change in an option’s $delta for a one-percent change in the price of the underlying
contract}

$theta = underlying point value x option’s theta
(the dollar change in an option’s theoretical value with the passage of one day)


Intermarket Spreading 347
Figure 16-9: Long 20 OEX 440 Calls/Long 20 OEX 440 Puts
Short 39 NYA 260 Calls/Short 39 NYA 260 Puts

~ NYA volatility is 80% we :

ae ~ of OEX volatility ao :
me a
™, Pa NYA volatility is 87%
mo w™ ea of OEX volatility
400 405 410 415 420 425 430 435 440 445 450 455 460 465 470 475 480
OEX Price
$vega = underlying point value x option’s vega

(the dollar change in an option’s theoretical value for a one-percentage-point change in
volatility)

If we use implied volatilities of 11%, an interest rate of 5%, and assume 70 days
remaining to expiration, the dollar sensitivities for several OEX and NYA options might
be approximately the following:

OEX = 440.00; time to expiration = 70 days;
volatility = 11%; interest rate = 5%
NYA = 260.00; time to expiration = 70 days;
volatility = 11%; interest rate = 5%
Option $delta $gamma $theta $vega
OEX 425 call 364 23 8.57 49
OEX 440 call 259 36 -9.29 75
OEX 455 call 140 33 —6.87 69
3. These figures are approximations only. While early exercise was taken into consideration through the
use of the Cox-Ross-Rubenstein model, no dividends were used. In addition, the numbers have been
rounded for convenience.


348 Chapter 16
Option $delta © $gamma  $ theta $vega
OEX 425 put -81 25 —3.09 51
OEX 440 put ~196 42 -4,00 74
OEX 455 put -339 43 -2.36 54
NYA 250 call 221 13 -4.93 27
NYA 260 call 152 21 -5.49 44
NYA 270 call 75 18 -4.05 39
NYA 250 put -41 13 ~1.85 28
NYA 260 put ~117 24 2.36 44
NYA 270 put -211 26 -1.26 28

The total dollar sensitivities of our OEX/NYA position is:

Position $delta $gamma _ $theta $vega
long 20 OEX 440 calls 5180 720 —-185.80 1500
) long 20 OEX 440 puts -—3920 840 -80.00 1480
short 39 NYA 260 calls 5928 -819 214.11 -1716
short 39 NYA 260 puts 4563 ~936 92.04 -1716
Totals ~105 -195 +40.35 ~-452

How can we interpret these sensitivities? Although the $delta of -105 indicates a
preference for the market to fall rather than rise, in practice most traders would consider
the position essentially $delta neutral since the preference is only very slight. In relative
terms the $delta of -105 represents a position which is short only about 24% of an OEX
contract (with a $delta of 440), or about 40 percent of an NYA contract (with a $delta
of 260).4

But why does the position have a negative $gamma, positive $theta, and negative
vega?

The total negative $gamma of -195 seems to suggest that movement in the
underlying contracts will hurt our position. If both the OEX and NYA were to move at
the same rate, we can see from Figure 16-9 that this would indeed be true. But we don’t
expect the OEX and the NYA to move at the same rate; we expect the NYA to move at
only 87 percent the rate of the OEX. If we multiply our NYA $gamma position by .87,
and then add it to our OEX $gamma position, it turns out that the total $gamma is very
close to zero:°

(720 + 840) — .87 x (819 + 936) = 33

This reflects the fact that we are relatively insensitive to movement in the two indexes

as long as the NYA moves at 87% the rate of the OEX.

4. Ina perfectly balanced intermarket spread the total $delta, $gamma, $theta, and $vega would in fact
add up to exactly zero.

5. Ibid.


Intermarket Spreading 349

The same reasoning applies to our $vega position. The total negative $vega of -452
suggests that an increase in volatility will hurt our position. If the volatility of the OEX
and NYA were to increase by the same amount this would be true. But if volatility rises,
we expect NYA volatility to rise by only 87% of OEX volatility. If we multiply our NYA
$vega position by .87, and then add it to our OEX $vega position, the total the total
$vega is approximately zero:®

(1500 + 1480) - .87 x (1716 + 1716) =-6

This reflects the fact that we are insensitive to changes in volatility as long as NYA
volatility is 87% of OEX volatility.

From these examples, we can see that the actual $gamma, $theta, and $vega
positions should reflect the relative volatilities of the underlying contracts. In our
example we have:

total $gamma = OEX $gamma + (NYA $gamma x [NYA volatility/OEX volatility}

total $theta = OEX $theta + (NYA $theta x [NYA volatility/OEX volatility])

total $vega = OEX $vega + (NYA $vega x [NYA volatility/OEX volatility})
When we do this, we find that ourintermarket spread is insensitive to price movement,
to the passage of time, and to changes in volatility, as long as the NYA moves at 87%
the rate of the OEX.

Suppose that instead of selling at-the-money NYA straddles to offset our purchased
at-the-money OEX straddles, we decided to sell NYA strangles. For example, we might
establish the following $delta neutral position:

buy 20 OEX 440 calls sell 69 NYA 270 calls

buy 20 OEX 440 puts sell 96 NYA 250 puts
Since the OEX 440 call has a $delta of 259 and the NYA 270 call has a $delta of 75, for
each OEX 440 call we buy, we must sell 259/75, or approximately 3.45 NYA 270 calls.
In the same way, since each OEX 440 put has a $delta of -196 and each NYA 250 put
has a delta of —41, for each OEX 440 put which we buy, we must sell 196/41, or
approximately 4.78 NYA 250 puts. Having purchased 20 OEX 440 straddles, to
establish a $delta neutral intermarket spread we must sell 69 NYA 270 calls and 96 NYA
250 puts.

The sensitivities of this position are:

Position $delta $gamma $theta $vega
long 20 OEX 440 calls 5180 720 -185.80 1500
long 20 OEX 440 puts -3920 840 -80.00 1480
short 69 NYA 270 calls -5175 -1242 279.45 -2691
short 96 NYA 250 puts 3936 -1248 177.60 —2688

Taking into consideration the multiplication factor of .87 for the NYA $gamma,

$theta, and $vega, the total sensitivities for our spread are:
6. Ibid.


350 Chapter 16
' $delta = 5180 ~ 3920 - 5175 + 3936 = +21
$gamma = 720 + 840 — .87 x (1242 + 1248) = -606 )
$theta = -185.80 - 80.00 + .87 x (279.45 + 177.60) = +131.83
$vega = 1500 + 1480 — .87 x (2691 + 2688) =-1700

Even though the $delta position is approximately neutral, the negative $gamma,
positive $theta, and negative $vega suggest that the spread will act like a short straddle:
any large move in the underlying market or increase in volatility will hurt the position,
and the passage of time or a decline in volatility will help the position. If we do such a
spread, we are not only taking a position on the relative volatilities of the two underlying
markets, we are also taking a position that the implied volatilities in the two markets
are too high.

What type of position would we initiate if the relative volatilities were incorrect,
and at the same time the trader felt that implied volatilities were too low? In this case
we would try to create a position with a positive $gamma, negative $theta, and positive
$vega. For example, we might buy the OEX 425/455 strangle and sell the NYA 260
straddle:

buy 20 OEX 425 calls sell 18 NYA 260 calls
buy 20 OEX 455 puts sell 14 NYA 260 puts
Since the OEX 455 call has a $delta of 140 and the NYA 260 call has a $delta of 152,
for each OEX 455 call we buy, we must sell 140/152, or approximately .92 NYA 260
calls. In the same way, since each OEX 425 put has a $delta of -81 and each NYA 260
put has a delta of -117, for each OEX 455 put which we buy, we must sell 81/117, or
approximately .69 NYA 260 puts. Having purchased 20 OEX 425/455 strangles, to
establish a $delta neutral intermarket spread we must sell approximately 18 NYA 260
calls and 14 NYA 260 puts.
The sensitivities of this position are:
Position $delta $gamma  $theta $vega
long 20 OEX 455 calls 2800 660 ~137.40 1380
long 20 OEX 425 puts —2736 500 —61.80 1020
short 18 NYA 260 calls -1620 —378 98.82 -792
short 16 NYA 260 puts 1638 ~336 33.04 -616
Taking into consideration the multiplication factor of .87 for the NYA $gamma,
$theta, and $vega, the total sensitivities for our spread are:
$delta = 2800 ~ 2736 — 1620 + 1638 = +82
$gamma = 660 + 500 — .87 x (378 + 336) =-1781
$theta = -137.40 - 61.80 + .87 x (98.82 + 33.04) = +84.48
$vega = 1380 + 1020 - .87 x (792 + 616) =-1175

The positive $gamma, negative $theta, and positive $vega suggest that the spread

will act like a long straddle: any large move in the underlying market or increase in


Intermarket Spreading 351
volatility will help the position, and the passage of time or a decline in volatility will hurt
the position. If we do such a spread, we are not only taking a position on the relative
volatilities of the two underlying markets, we are also taking a position that the implied
volatilities in the two markets are too low.

While intermarket volatility spreads begin with a trader’s opinion about the relative
volatilities in two different markets, such spreads can be carried one step further. When
the implied volatilities appear to be incorrect with respect to each other, the trader can
simply buy straddles in the market which is relatively cheap and sell straddles in the
market which is relatively expensive. However, if the trader also has an opinion that
implied volatilities in the two markets are generally too high or too low, by taking an
appropriate $gamma and $vega position the trader can create volatility spreads which
also exploit this mispricing. Depending on his opinion, he will want to create one of the
four basic types of volatility spreads:

positive $gamma / positive $vega (backspread]

negative $gamma / negative $vega (ratio vertical spread)

negative $gamma / positive $vega (long time spread)

positive $gamma / negative $vega (short time spread)
For a more detailed discussion of volatility spreads and their characteristics, the reader
should refer to Chapter 8.

OPTIONS ON SPREADS

There is one last type of intermarket spread worth mentioning. Even though such
spreads are not currently traded on exchanges, it is possible to create an option where
the value of the option at expiration depends on a spread between two different
underlying markets. For example, suppose two underlying markets, ABC and XYZ, are
trading at 175 and 150, respectively. The ABC over XYZ spread is therefore trading at
25. If a trader believes this spread might widen to as much as 60 points, he might like
to buy an option on the spread with an exercise price below the projected spread of 60.
If he buys a spread with an exercise price of 25, and the spread does widen to 60 at
expiration, he will receive a payoff of 35, the difference between the 60-point spread
and the 25-point exercise price.

Such a spread is not as exotic as it sounds, since there are many situations where
a trader might believe that a spread will expand or contract over time. A portfolio
Manager might believe that the stock market of one country will outperform the stock
market of another country. If such an option were available, the manager might want
to buy a call option on the spread between the stock indexes of the two countries. If the
spread widened to the point where it was greater than the chosen exercise price, the
Call would go into-the-money and would have unlimited profit potential. If the spread
either failed to widen or narrowed, the call would finish out-of-the-money and the
Manager’s loss would be limited to the amount he paid for the call.’

7. Ofcourse, such an option would be complicated by the relative values of the currencies involved. The
buyer of the option would have to devise a method of offsetting the currency risk.


352 Chapter 16

Note that the underlying value of an option on a spread might take on a negative
value. The ABC over XYZ spread, with ABC at 175 and XYZ at 150, has a value of 25.
But if ABC rises to 185 while XYZ rises to 200, the spread will have a value of -15,
Most traditional theoretical pricing models, with their assumption of a lognormal
distribution, do not allow for negative prices for the underlying contract. If one were to
create a pricing model to evaluate options on spreads, a more realistic assumption might
be a normal distribution, which does allow for negative prices. Such a variation on the
Black-Scholes model has been suggested in a paper prepared by Darrell Wilcox. This
variation is reproduced in Appendix B.


°, ¢
a 17 &
@ e e
