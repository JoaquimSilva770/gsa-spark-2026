# Day 8 · I guessed 13. The target was 6.88.

Each of us had to enter an integer between 0 and 100. The closest guess to two-thirds of the average would win, with speed breaking a tie.

My starting point was that a lot of people would ask the same question of a small number of AI models. That could put a lot of guesses on the same few numbers. What I couldn't tell was which numbers.

## Why 13?

If everyone started from 50, one step of reasoning would give 33. A second would give 22, then 15, then 10. I looked at [earlier newspaper contests](https://www.chicagobooth.edu/review/keyness-beauty-contest) for an idea of where people had actually stopped. The FT results made 12 and 13 plausible, although the people entering a quant competition had rather different incentives.

I asked for a simulation that varied both the number taking advice and the answers they might get. In the first run the assisted guesses followed one of three distributions.

| Advice profile | Mean guess in that group | Median target across the field |
|---|---:|---:|
| Concentrated on low numbers | 7.86 | 9.84 |
| Mixed | 16.03 | 12.58 |
| Concentrated near 33 | 24.29 | 15.38 |

In the mixed case 13 was closest in 32.9% of trials, just ahead of 12 at 32.2%. Giving the three cases equal weight put 12 ahead, 13.8% to 13.0%. Neither calculation tells me how likely I was to win. A hundred people might enter the same number before me.

## What I changed before submitting

I wasn't convinced the older results on model behaviour would hold up. I was also asking a slightly different question. A model playing against other models might choose a very low number. Someone asking it how to beat a group of students could get a very different answer.

I kept the mean for unaided guesses at 21.83 and split the assisted group in two. The low guesses averaged 4.80. Advice framed around playing against people averaged 21.15. I varied the proportion following the lower advice **within the assisted group**.

| Low share | 10th percentile | Median target | 90th percentile |
|---:|---:|---:|---:|
| 0% | 13.26 | 14.30 | 15.44 |
| **25%** | **11.83** | **12.90** | **14.20** |
| 50% | 10.27 | 11.52 | 13.03 |
| 75% | 8.66 | 10.17 | 11.93 |
| 100% | 6.99 | 8.81 | 10.86 |

I went with the second row and submitted **13**. Choosing a quarter was a judgement call. I had no sample of the other entries.

![Median targets from 14.30 to 8.81, with the actual result to the left of all five intervals](../figures/day08.png)

## What I missed

The next morning the organisers announced 6.88. That implies an average guess of about 10.32. My entry was 6.12 too high.

I had allowed for people using AI. I had left the *other* group's behaviour centred on the same number in every scenario. Even if half the entrants had chosen zero, the other half averaging 21.83 would still have given a target of 7.28.

Let $a$ be the share taking advice and $u$ the mean among those choosing for themselves. If the assisted group averaged 4.8, the field mean would satisfy

$$
10.32 \approx (1-a)u + 4.8a.
$$

Fixing $u=21.83$ gives $a \approx 68\%$. Fixing $a=50\%$ instead gives $u=15.84$. Both fit. Someone who never opened a chatbot could still have guessed lower because they expected everyone else to use one. The final average alone can't distinguish those explanations.

## Reproducing the two runs

[Forecast code](../analysis/day08_forecast.py) · [Figure](../analysis/figures.py) · [Checks](../tests/test_analysis.py)

I used 500 simulated entrants, a modelling assumption. For each of 100,000 trials per scenario, the assisted share was drawn from a triangular distribution with limits 25% and 75% and mode 50%. A Dirichlet draw varied the weights on the guesses, then a multinomial draw counted how many people picked each number. Both runs start at seed `20261130`. The chart adds the result after the fact. The simulation does not use it as an input.

[All rounds](../README.md)
