# Day 14 · Why I stopped counting paths

A knight starts at a1. Once a second it chooses uniformly from the moves available on its current square. How long, on average, until it first reaches h8?

I started by thinking about where the seven squares of horizontal and vertical displacement could come from. Then I pictured the knight going straight back to a1 after two moves. It could do that any number of times.

What helped was realising that on every return to a1, the expected time **still to go** is the same. I only needed 64 unknowns, one for each square.

## The first row

From a1 I have two choices, b3 and c2. Both cost one second. Writing $E_s$ for the remaining time from square $s$ gives

$$
E_{\mathrm{a1}} - \tfrac12 E_{\mathrm{b3}} - \tfrac12 E_{\mathrm{c2}} = 1.
$$

From a square with eight legal moves I subtract one eighth of each neighbour's expected time instead. I have to count legal moves before assigning the probabilities. Giving every offset probability 1/8 at a1 would lose three quarters of the probability.

The last row is different. Once I reach h8, I stop, so $E_{\mathrm{h8}}=0$.

## Solving the board

I started with a 64 by 64 identity matrix and a column of ones. For each non-terminal square I subtracted the move probabilities in the corresponding destination columns. I left the h8 row of the matrix alone and set its right-hand side to zero.

[The NumPy calculation](../analysis/day14_knight.py) gives **212.751184919 seconds** from a1. I entered **213**. The puzzle only asked for the number.

![Expected moves by starting square. The bottom left is 212.8 and the target at the top right is zero.](../figures/day14.png)

I like the apparent contradiction in that answer. Both corners are the same colour, so every path that reaches h8 takes an even number of moves. The mean of those times can still round to an odd number.

The figure uses the full solution vector. The [checks](../tests/test_analysis.py) compare the starting value to an exact fraction, check reflection across the diagonal and reconstruct each square's legal neighbours using coordinate differences.

[All rounds](../README.md)
