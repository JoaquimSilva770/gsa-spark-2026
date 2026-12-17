# Day 10 · When does the queue run out?

Forty people are waiting to jump. Every second, the person at the front jumps with probability 0.7 or stays put. How many jumps should I expect in 20 seconds?

I had **14** almost immediately. Even if someone jumped every second, there would still be 20 people left. All 20 opportunities count, so I can multiply 20 by 0.7.

The editor also needed a function for arbitrary queue sizes. Try two people, four seconds and a fair coin. The same shortcut gives two jumps, the most that can possibly happen. But there's a chance nobody jumps at all. The expectation has to be lower.

## My approach

I counted each person once, weighted by the chance they had jumped by the end. I initially tried to pass the average time left down the queue. That loses information. With a fair coin, one attempt gives a 50% chance of jumping. An equal mixture of zero and two attempts gives only 37.5%, even though the average is one attempt in both cases.

So I kept a separate term for each possible second a person could reach the front.

Take person $i$ and suppose their first attempt is in second $j$. For $i \geq 2$:

1. Person $i-1$ must have jumped in second $j-1$.
2. Exactly $i-2$ jumps must have occurred in the first $j-2$ seconds.
3. Including second $j$, the person now has $t-j+1$ chances to jump.

With $q=1-p$, the probability of arriving at the front at that time is

$$
\Pr(T_i=j) = \binom{j-2}{i-2}p^{i-1}q^{j-i}.
$$

Given that start, the chance of jumping before the deadline is $1-q^{t-j+1}$. I multiplied the two and summed over possible starts and people. The first person starts immediately, so their term is $1-q^t$.

## Where the missing 0.147 went

For two people, three seconds and $p=0.7$, my code gave 1.61. Breaking the second person's contribution out by hand made the error visible.

| Person | First attempt | Probability of reaching the front then | Chance of jumping given that start | Contribution |
|---|---:|---:|---:|---:|
| 1 | Second 1 | 1 | 0.973 | 0.973 |
| 2 | Second 2 | 0.7 | 0.91 | 0.637 |
| 2 | Second 3 | 0.21 | 0.7 | 0.147 |

The first two rows add up to 1.61 exactly. The missing path was **hesitate, jump, jump**. I'd reversed the arguments to `math.comb`. For that last row I needed `comb(1, 0)`, which is one. I had `comb(0, 1)`, which is zero. The corrected expectation is **1.757**.

## A shorter check

I can imagine flipping the coin for all $t$ seconds, even after the queue empties. If $B$ counts successes, the number of people who jumped is $\min(N,B)$, with $B$ binomial. For the two-person fair-coin example, that gives

$$
0\cdot\frac{1}{16}+1\cdot\frac{4}{16}+2\cdot\frac{11}{16}=1.625.
$$

I used this identity to check the [submitted function](../submissions/day10.py). The [tests](../tests/test_submissions.py) compare 13 queue sizes, 16 deadlines and five probabilities. My approach uses up to $t(t-1)/2$ start-time terms. The binomial check needs only $t+1$ outcomes.

[All rounds](../README.md)
