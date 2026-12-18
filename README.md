# GSA Capital SPARK 2026

**8th overall · 34 points · 23 November to 13 December 2026**

I finished level on points with the winner. All ten entrants shown on the final board scored 34. The [competition rules](https://www.gsa-spark.com/competition-terms-conditions) use average submission time to break ties, then code quality if needed.

On [Day 15](notes/coins.md) I had to count the ways to make £5 in UK coins. My six nested loops got the right answer in about eight milliseconds on my laptop, but the competition editor still timed out on its wider tests. I ended up using the last line of my old approach as the starting point for the new one.

On [Day 8](notes/forecast.md) we each picked a number from 0 to 100. I was trying to get as close as possible to two-thirds of the average guess. I submitted 13. The actual target, 6.88, fell below the 10th percentile in every scenario I considered in my revised forecast.

![Day 8: the target of 6.88 fell below the central 80 percent of all five simulated scenarios](figures/day08.png)

## My solutions

The links marked **Python** are my five competition entries. The other code links show how I worked out or checked an answer outside the editor.

| Day | Problem and working | My answer | Code |
|---:|---|---|---|
| 1 | [Sum the integers through 1,234,567,890](notes/first-week.md#day-1) | 762,078,938,126,809,995 | [Python](submissions/day01.py) |
| 2 | [A die and an unreliable report](notes/first-week.md#day-2) | 1/16 | |
| 3 | [How many years until the lower tail clears zero?](notes/first-week.md#day-3) | 16 | |
| 4 | [Timed addition](notes/first-week.md#day-4) | Correct and on time | [Offline example](analysis/day04_sum.js) |
| 5 | [A message in an audio clip](notes/first-week.md#day-5) | `AD_ASTRA` | [Spectrogram](analysis/day05_audio.py) |
| 6 | [A clue in the terms](notes/first-week.md#day-6) | `m_shelley` | |
| 7 | [Correlation with a perfectly timed strategy](notes/first-week.md#day-7) | 0 | |
| 8 | [Two-thirds of the average guess](notes/forecast.md) | 13, actual 6.88 | [Simulation](analysis/day08_forecast.py) |
| 9 | [Maximise the sum of proper divisors relative to the number](notes/middle-rounds.md#day-9) | 83,160 | [Python](submissions/day09.py) |
| 10 | [Expected jumps from a finite queue](notes/queue.md) | 14.0 | [Python](submissions/day10.py) |
| 11 | [Follow a route through London](notes/middle-rounds.md#day-11) | Ada Lovelace | |
| 12 | [Santa's mailbox and the Lapland IP check](notes/middle-rounds.md#day-12) | Code from Prancer's `RE: Puzzle` | |
| 13 | [When does a small allocation improve Sharpe?](notes/middle-rounds.md#day-13) | `C*R` | |
| 14 | [A random knight from a1 to h8](notes/knight.md) | 213 seconds | [Linear system](analysis/day14_knight.py) |
| 15 | [Count UK coin combinations](notes/coins.md) | 6,295,434 | [Python](submissions/day15.py) |
| 16 | [Find the unpaired number](notes/final-week.md#day-16) | 225,047,618 | [Python](submissions/day16.py) |
| 17 | [The SPARKLY keyboard](notes/final-week.md#day-17) | `SPARK-2910` | |
| 18 | [Linux network interfaces](notes/final-week.md#day-18) | `ifconfig` | |
| 19 | [One phrase, two readings](notes/final-week.md#day-19) | `NEEDS MUST` | |
| 20 | [Ten quick questions](notes/final-week.md#day-20) | [All ten entries](notes/final-week.md#day-20) | |
| 21 | [The final override](notes/final-week.md#day-21) | `TECHNOMECHANISM` | |

## What I submitted

The competition editor ran Python 3.8.20 with the standard library. The functions in [submissions](submissions/) come from my saved answers and final editor versions. I've kept the original variable names. [Analysis](analysis/) includes earlier attempts, calculations I ran outside the editor and examples reconstructed afterwards. The [tests](tests/) and figures were prepared for this write-up.

I chose and submitted the answers. I had help with research, debugging and implementation, particularly the timed sum, the audio plot, the crowd simulations, translating my knight equations into NumPy and speeding up the coin count.

## Run locally

From the repository root, the competition functions and their checks use only the standard library:

```bash
python3 -m unittest discover -s tests -p 'test_submissions.py'
```

I reran the local analysis with Python 3.14. These commands run both test files, reproduce the forecast tables and solve the knight problem.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python -m analysis.day08_forecast
python -m analysis.day14_knight
python -m analysis.figures
```

The [audio plot](figures/day05.png) is included separately. Recreating it requires the original recording converted to 16-bit PCM WAV. The [Day 16 tests](tests/test_submissions.py) use synthetic inputs because I don't have the original list.
