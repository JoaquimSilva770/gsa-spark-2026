# 23–29 November

## Day 1

I wanted the sum of the integers from 1 to 1,234,567,890 inclusive. My first thought was to multiply the midpoint by the number of terms. For 1 through 6 the pairs (1, 6), (2, 5) and (3, 4) all sum to 7, so the average is 3.5. If there's an unpaired middle term, it's already equal to the average.

The order of operations mattered in Python. At the scale of the answer, a float can't represent every consecutive integer. Multiplying two consecutive integers first guarantees an even product, so `n * (n + 1) // 2` is exact.

[My function](../submissions/day01.py) returned **762,078,938,126,809,995**.

## Day 2

Jake rolls a fair die and reports a six. He lies three quarters of the time. When lying about a non-six he always says six. When lying about a six he picks one of the other five faces uniformly.

I counted the two ways I could hear that report.

| What happened | Probability |
|---|---:|
| He rolled a six and told the truth | (1/6)(1/4) = 1/24 |
| He rolled another number and lied | (5/6)(3/4) = 15/24 |

One out of the sixteen equally weighted parts of the report probability comes from a real six. My answer was **1/16**. It makes no difference which of the five other numbers he picks when he lies about a six. None produces the report I heard.

## Day 3

Annual returns had a mean of 5% and a standard deviation of 10%. The question asked when the **sum** of yearly returns would be positive with probability at least 97.5%.

Under the normal model in the question, uncorrelated years give the sum a mean of $0.05n$ and a standard deviation of $0.10\sqrt n$. The mean grows faster. I put the lower 2.5th percentile at zero:

$$
0.05n - 1.96(0.10)\sqrt n \ge 0
\quad\Longrightarrow\quad
\sqrt n \ge 3.92.
$$

Squaring gives 15.3664 years using the rounded quantile. The first whole year is **16**. Compounding would have answered a different question.

## Day 4

I added the two numbers correctly and still timed out. A fresh round supplied a different pair. I decided to extract the two operands from the prompt, check the sum in the answer field and then try the full round.

I used a browser script for the timed attempt. The game confirmed it was correct and on time. I never established the cutoff. The time it took to populate the field was only part of the elapsed time.

The [offline example](../analysis/day04_sum.js) uses made-up numbers and checks what happens if the prompt is missing. It stops at calculating the answer.

## Day 5

My first thought was that the clue might be in the audio file's metadata. There was nothing useful there. Plotting frequency against time produced this:

![Spectrogram of the puzzle recording with AD_ASTRA visible between 1 and 6 kHz](../figures/day05.png)

I got stuck for a moment on the break in the underscore. There was a short silence there, but there were similar gaps elsewhere and no indication that a duration was required. I went with **`AD_ASTRA`**.

I regenerated the plot using one channel of the recording at 44.1 kHz. The [script](../analysis/day05_audio.py) takes a 16-bit PCM WAV file, applies a Hann window to 2,048 samples at a time and advances 128 samples between transforms. The colour shows magnitude in decibels relative to the strongest frequency component. The original recording is omitted.

## Day 6

The clue was to look somewhere people normally skip. The reference to answering in my own terms sent me back to the website terms. Just above the governing-law paragraph was the exact string **`m_shelley`**. The allusion to Mary Shelley and a creation taking on a life of its own only occurred to me afterwards.

## Day 7

A trader held one unit long before every rise and one short before every fall. With market returns symmetric about zero, what was the correlation of the strategy with the market?

I started with the covariance. If the market moves either +3% or −3%, the strategy earns +3% either way. Its return is the absolute value of the market return $M$.

$$
\operatorname{Cov}(M,|M|)=E[M|M|]-E[M]E[|M|]=0.
$$

For every positive move there's an equally likely negative one. Their contributions to the first expectation cancel and the mean market return is zero. My answer was **0**, even though knowing the market return tells me exactly what the strategy earned.

There is one qualification. Both variances must exist and be positive. If the only possible moves are +3% and −3%, the strategy earns a constant and correlation is undefined.

[All rounds](../README.md)
