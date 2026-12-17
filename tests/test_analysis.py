"""Checks for the two local numerical studies."""

import unittest

import numpy as np

from analysis.day08_forecast import first_run, nearest_share, revised_run
from analysis.day14_knight import expected_times, move_probabilities


class ForecastTests(unittest.TestCase):
    def test_halfway_target(self):
        samples = np.array([12, 12.5, 13, 14])
        self.assertEqual(nearest_share(samples, 12), .375)
        self.assertEqual(nearest_share(samples, 13), .375)

    def test_original_medians(self):
        estimates = first_run()
        for name, median in {"Low": 9.84, "Mixed": 12.58, "Near 33": 15.38}.items():
            self.assertAlmostEqual(np.median(estimates[name]), median, places=2)

    def test_revised_medians(self):
        estimates = revised_run()
        for share, median in {0: 14.30, .25: 12.90, .50: 11.52, .75: 10.17, 1: 8.81}.items():
            self.assertAlmostEqual(np.median(estimates[share]), median, places=2)


class KnightTests(unittest.TestCase):
    def test_first_move(self):
        self.assertEqual(move_probabilities(1, 1), {(2, 3): .5, (3, 2): .5})

    def test_boundary_and_start(self):
        times = expected_times()
        self.assertEqual(times[8, 8], 0)
        self.assertAlmostEqual(times[1, 1], 4464173644 / 20983073)
        self.assertEqual(round(times[1, 1]), 213)

    def test_neighbours_and_reflection(self):
        times = expected_times()
        for (x, y), seconds in times.items():
            self.assertAlmostEqual(seconds, times[y, x])
            if (x, y) == (8, 8):
                continue
            neighbours = [v for (u, w), v in times.items() if sorted([abs(x-u), abs(y-w)]) == [1, 2]]
            self.assertAlmostEqual(seconds, 1 + sum(neighbours) / len(neighbours))
