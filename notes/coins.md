# Day 15 · Eight milliseconds was still too slow

How many ways can I make £5 from 1p, 2p, 5p, 10p, 20p, 50p, £1 and £2 coins? I got **6,295,434** with six nested loops in about eight milliseconds on my machine. The competition editor still flagged a timeout on its wider tests.

## Fixing the order

I first thought about keeping a record of combinations I'd already seen. But if I always choose the number of pennies first, then the twos, then the fives and so on, there's only one way to describe each combination. No need to store them all.

One of my first bugs showed up at 5p. The four combinations are five pennies, a two and three pennies, two twos and a penny, or a single five. The last one disappears if I stop the loop at `5 // 5` rather than including it. Another version still compared the final total with 500 even when the input was 5.

## Cutting down the search

If I've chosen 400 pennies and 45 twos, I have 10p left. There are only three possible counts of 5p coins. My early loops were using a remainder from too far back and spending most of the time on combinations that had already gone over budget.

| Change | What happened at 500p |
|---|---|
| Loose upper bounds | Roughly 380 billion candidate checks. I projected about 12½ hours from a sample. |
| Update the remainder at each stage | About 130 seconds locally. |
| Check whether the last denomination divides the remainder | About 53 seconds. |
| Choose large coins first, then count the ones and twos together | About 8 milliseconds. The editor still timed out on the wider tests. |

Those are observations from different attempts, not controlled benchmarks. The original £5 case gave me no information about how large the hidden inputs were.

## The part I kept

The [six-loop version](../analysis/day15_loops.py) works down from 200p to 5p. If 7p remains, I can use zero, one, two or three 2p coins. In each case the pennies are forced. So there are `7 // 2 + 1` ways to finish.

I used exactly that count to initialise the [final solution](../submissions/day15.py) for every amount up to the target.

```python
ways = [amount // 2 + 1 for amount in range(P + 1)]
for coin in (5, 10, 20, 50, 100, 200):
    for amount in range(coin, P + 1):
        ways[amount] += ways[amount - coin]
```

When I add 5p coins to the 7p example, the old four ways are still there. Any combination using a five leaves 2p to make up, and there are two ways to do that. The new count is six.

At 10p the direction of the loop starts to matter. By the time I reach 10, I've updated `ways[5]` to include a 5p coin. So adding that count includes the combination 5p + 5p. Going backwards would miss it.

The outer loop fixes the order of denominations. The inner loop lets me reuse the current denomination as often as it fits. At 500p the update runs 2,621 times and the array has 501 entries. The editor accepted this version. The [comparison test](../tests/test_submissions.py) checks that the two implementations agree on every target from 0 to 500p.

[All rounds](../README.md)
