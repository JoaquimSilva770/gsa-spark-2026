# 30 November – 6 December

[Day 8: the forecast](forecast.md) · [Day 10: the queue](queue.md) · [Day 14: the knight](knight.md)

## Day 9

I had to find the integer between 60,000 and 100,000 with the largest sum of proper divisors relative to its value. For example, 12 scores $(1+2+3+4+6)/12=16/12$.

I first cut the search off at half the number. Then it struck me that finding 2 as a divisor of 12 had already given me 6. Every pair has a member at or below the square root.

Two small examples exposed separate bugs:

- **6**: `range(1, isqrt(6))` only tests 1. I needed to include 2 to find the pair (2, 3).
- **4**: including 2 gave me (2, 2). Counting it twice made the sum 5 instead of 3.

My first version divided the sums by the candidates. The [competition version](../submissions/day09.py) compared integer products. For current candidate $i$ and incumbent $r$, I replaced the incumbent only when

$$
s(i)r > s(r)i,
$$

where $s$ is the proper-divisor sum. Both denominators are positive, so this preserves the ordering without rounding. Scanning upwards and using a strict inequality keeps the smaller number on a tie. On the interval 4,320 to 4,680 both endpoints score 5/2, so the function returns 4,320.

I skipped zero and raised `ValueError` for [0, 0]. The problem gave no rule for an interval with no positive candidate or for ties.

The answer was **83,160**, with a divisor sum of **262,440** and a ratio of **243/77**. The [test](../tests/test_submissions.py) works in the opposite direction. It takes each divisor and adds it to all its larger multiples, then ranks the resulting fractions.

## Day 11

My first guess was Alan Turing. Checking the route ruled him out.

Facing Green Park from Stratton Street, I followed Piccadilly and then St James's Street, named for the neighbouring park. King Street led to St James's Square. The [plaque at number 12](https://www.english-heritage.org.uk/visit/blue-plaques/ada-byron/) identifies **Ada Lovelace**. The Turing plaque I'd been thinking of was in Maida Vale.

## Day 12

I was supposed to help Santa sort genuine letters from spam. When I opened the link, all I got was **“Ho, Ho... No.”** The mailbox only accepted visitors from Lapland.

In the system log, SPARK talked about saying hello to an old friend, the GSA Proxy. I took that literally and typed `hello GSA Proxy` into the game terminal. Nothing happened.

The useful part of the clue was the proxy's job. It sat between me and the mailbox site, passing requests from one to the other. What mattered was where my request appeared to come from. The AI tools I asked refused to help me get past the location check, so I had to work that part out myself.

I spoofed my IP location so the request appeared to come from Lapland. The proxy accepted it, forwarded it to the site and the inbox opened. I never had to sort any mail. The first of eleven messages, **`RE: Puzzle`** from Prancer, gave me the code I submitted.

That point took me from **179th to 133rd**. I suspect quite a few entrants dropped the point because they ran into the same refusals I did, though the leaderboard couldn't tell me why anyone missed it.

## Day 13

After scoring 25 in the Snake game, I got the portfolio question. If my portfolio has Sharpe ratio $R>0$ and a new strategy has positive correlation $C$ with it, what Sharpe ratio does the new strategy need to improve the portfolio?

I started with a 50/50 split. Then I went back to the word **small**. I needed to know which way the Sharpe ratio moved as I put the first bit of capital into the new strategy.

Let $w$ be the new weight, $S$ the new strategy's Sharpe ratio, and $a,b$ the respective volatilities of the existing portfolio and new strategy. With the remaining $1-w$ invested in the original portfolio, expected excess return and variance are

$$
M(w)=(1-w)Ra+wSb,
$$

$$
V(w)=(1-w)^2a^2+w^2b^2+2w(1-w)Cab.
$$

I originally put a minus sign on the last term. Splitting a holding equally between two identical copies should leave its variance unchanged. With a minus sign it goes to zero.

Write $F(w)=M(w)/\sqrt{V(w)}$. At zero weight, $M(0)=Ra$, $M'(0)=Sb-Ra$ and the derivative of the portfolio volatility is $Cb-a$. Hence

$$
F'(0)=\frac{(Sb-Ra)a-Ra(Cb-a)}{a^2}
=\frac{b}{a}(S-CR).
$$

The volatility ratio is positive. The new strategy needs **$S>CR$**. I entered `C*R` for the boundary. For example, if the existing portfolio has a Sharpe of 2 and the correlation is 0.3, the new strategy only needs to clear 0.6 to help at the margin.

[All rounds](../README.md)
