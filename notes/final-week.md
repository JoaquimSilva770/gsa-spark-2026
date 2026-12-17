# 7–13 December

[Day 15: counting coin combinations](coins.md)

## Day 16

Every integer in the input appeared twice except one. I wanted to cross off pairs as I went along.

I started with a list. A membership check could scan the whole list for each number, so I considered a dictionary. Then I realised that I only cared whether the key was present. A [set](../analysis/day16_set.py) did the job and passed my local checks. If the second copy of every number arrived near the end, though, I'd have to store half the input.

I wanted one running value. Alternating addition and subtraction looked promising until I tried `[6, 2, 6]`. It gives $6-2+6=10$. Both sixes have the same sign. Multiplying and dividing had a different problem. A product can be divisible by 6 just because I've seen a 2 and a 3.

What I wanted was an operation that undoes itself, even if other numbers come in between. A hint to think about one binary digit helped. Each incoming 1 flips a bit, so a second 1 in the same column flips it back. That's XOR.

| Incoming value | Binary | Running XOR |
|---|---|---|
| Start | | `000` |
| 6 | `110` | `110` |
| 2 | `010` | `100` |
| 6 | `110` | `010` |

[My final function](../submissions/day16.py) makes one pass and keeps a single integer. The problem capped the values at 300,000,000, so the accumulator fits in 29 bits.

My saved answer was **225,047,618**. The editor supplied the original numbers. I don't have that input, so the [tests](../tests/test_submissions.py) use synthetic pairs with a known singleton.

## Day 17

I'd seen a keyboard blog earlier in the competition and made a note of an alphabet reversal, a shortcut and the name of a workstation. I finally had a use for the note when the game locked the keyboard.

Ctrl+Shift+M let me type. Pressing R produced I, consistent with swapping A and Z, B and Y, and so on. The mapping is its own inverse, so I used it to work out the keystrokes for the apology the game wanted. The separate scored question asked for the only workstation fitted with the SPARKLY layout. My answer was **`SPARK-2910`**.

## Day 18

I initially entered `ip addr show` for the Linux command that lists addresses assigned to network interfaces. The dialogue kept bringing up Windows and text substitution. I went back to the Windows spelling, `ipconfig`. Changing the p to an f gives **`ifconfig`**, so I switched my answer.

The score rose from 21 to 22 the next day. I know which version I left in the editor. I don't know whether the first one would have received the point as well.

## Day 19

The cryptic clue asked for a five-letter word followed by a four-letter word. The phrase had to describe an abstinent priest and also work as a response to that description.

I started with celibacy and tried the sounds of “chaste” and “chased”. The Halloween introduction also made “witch” and “which” tempting. Finding the same introduction attached to a different question in a previous year made me less attached to that idea.

The reading that worked was abstinence from alcohol. A priest who wants unfermented grape juice **needs must**. And the reply to someone explaining a necessity is **“Needs must!”** I entered `NEEDS MUST`.

## Day 20

The quiz took one response at a time and saved all ten together. These are my entries, including the letters where the game used multiple choice.

| # | Question in brief | Entry | Meaning |
|---:|---|---|---|
| 1 | Which species belongs outside Star Trek? | `d` | Exogorth |
| 2 | Approximate proton to electron mass ratio | `a` | 2,000 was the closest option |
| 3 | Which British banknote features Alan Turing? | `50` | £50 |
| 4 | Which song was out of place in the band's repertoire? | `b` | Toxic |
| 5 | Second OSI layer from the bottom | `a` | Data link |
| 6 | Highest critics' score among three films on 1 December 2026 | `c` | Rain Man |
| 7 | Would setting N to 1 settle P versus NP? | `false` | NP names a complexity class |
| 8 | What does VaR stand for? | `b` | Value at Risk |
| 9 | Smallest group with at least a 50% chance of a shared birthday | `23` | With 365 equally likely days |
| 10 | Identify the ASCII picture | `owl` | An owl rather than an apple |

For the birthday question I can check the threshold by counting the opposite event. With independent birthdays, the probability of at least one match among $n$ people is

$$
1-\prod_{k=0}^{n-1}\frac{365-k}{365}.
$$

That gives 47.57% for 22 people and 50.73% for 23.

One other detail finally made sense. Early on I'd noticed that **SAM PARIK** rearranges to **I AM SPARK**. The story confirmed it on Day 20.

## Day 21

On Day 20 I'd noticed an unallocated partition in the game's disk manager. The next morning, when I opened **Disks** and selected that partition, a new button had appeared: **Explore**.

Clicking it opened a 3D space full of floating codes. I could click and drag to look around. One string stood out from the rest because it was highlighted: **`TECHNOMECHANISM`**.

I entered it at the system passcode prompt in SPARKterm. The countdown stopped and the terminal confirmed: “Current operation overridden. User given elevated privileges.” The game saved `TECHNOMECHANISM` as my Day 21 answer.

I still had to run Ellen's script. There were two copies of `defeat-spark.sh`. I tried the one in the Day 20 folder first, which ran with default privileges and put me straight back into the ten-question quiz.

Ellen's final email pointed to the copy she'd put in the **Day 21 folder**. After the quiz replay, I entered the passcode again and ran that copy. This time the terminal showed the script running with elevated privileges. It picked up at the second step, stopped SPARK and brought up the thank-you screen.

The last board I'd seen before the quiz showed 23 points. The final board showed **34 points and eighth place**. I counted the quiz once. The board didn't show time gaps, so I can't tell whether replaying it affected the ranking.

[All rounds](../README.md)
