"""Post-competition checks against small cases and alternative calculations."""

from fractions import Fraction
from math import comb
from random import Random
import unittest

from analysis import day15_loops, day16_set
from submissions import day01, day09, day10, day15, day16


class SumTests(unittest.TestCase):
    def test_short_intervals(self):
        for n in range(101):
            self.assertEqual(day01.solution(n), sum(range(1, n + 1)))

    def test_large_sum_is_exact(self):
        answer = day01.solution(1_234_567_890)
        self.assertIsInstance(answer, int)
        self.assertEqual(answer, 762078938126809995)


class DivisorTests(unittest.TestCase):
    def test_small_ranges(self):
        # Direct enumeration counts a square root once and never includes n.
        def strength(n):
            return Fraction(sum(i for i in range(1, n) if n % i == 0), n)

        for a in range(20):
            for b in range(max(a, 1), 30):
                expected = max(range(max(a, 1), b + 1), key=strength)
                self.assertEqual(day09.solution(a, b), expected, (a, b))

    def test_no_positive_integer(self):
        with self.assertRaises(ValueError):
            day09.solution(0, 0)

    def test_tied_interval(self):
        self.assertEqual(day09.solution(4320, 4680), 4320)

    def test_competition_interval_with_sieve(self):
        sums = [0] * 100001
        for divisor in range(1, 50001):
            for multiple in range(2 * divisor, 100001, divisor):
                sums[multiple] += divisor
        winner = max(range(60000, 100001), key=lambda n: Fraction(sums[n], n))
        self.assertEqual((winner, sums[winner]), (83160, 262440))
        self.assertEqual(day09.solution(60000, 100000), winner)


class QueueTests(unittest.TestCase):
    def test_competition_case(self):
        self.assertEqual(day10.solution(40, 20, .7), 14.0)

    def test_queue_can_empty(self):
        self.assertEqual(day10.solution(2, 4, .5), 1.625)
        self.assertEqual(day10.solution(2, 3, .7), 1.757)

    def test_against_capped_binomial(self):
        # Count successes in all t trials, then cap the outcome at n.
        for n in range(13):
            for t in range(16):
                for p in (0, .25, .5, .7, 1):
                    expected = sum(
                        min(n, k) * comb(t, k) * p**k * (1 - p)**(t - k)
                        for k in range(t + 1)
                    )
                    self.assertLessEqual(
                        abs(day10.solution(n, t, p) - expected), 0.000000501, (n, t, p)
                    )


class CoinTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(day15.solution(0), 1)
        self.assertEqual(day15.solution(5), 4)
        self.assertEqual(day15.solution(500), 6295434)

    def test_every_target_up_to_five_pounds(self):
        for pence in range(501):
            self.assertEqual(day15.solution(pence), day15_loops.solution(pence), pence)


class UnpairedTests(unittest.TestCase):
    # Synthetic examples only. GSA supplied the input to the editor.
    def test_separated_duplicates(self):
        self.assertEqual(day16.solution([6, 2, 6]), 2)
        self.assertEqual(day16.solution([300_000_000]), 300_000_000)

    def test_shuffled_pairs(self):
        rng = Random(16)
        for count in range(100):
            single, *pairs = rng.sample(range(1, 300_000_001), count + 1)
            numbers = pairs + [single] + pairs
            rng.shuffle(numbers)
            self.assertEqual(day16.solution(iter(numbers)), single)
            self.assertEqual(day16_set.solution_16(numbers), single)
