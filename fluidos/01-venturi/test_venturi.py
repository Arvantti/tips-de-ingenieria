import math
import unittest
from venturi import measures, simulate

class VenturiTest(unittest.TestCase):
    def test_continuity_and_bernoulli(self):
        sample = measures(math.pi * .08**2 / 4)
        for observed, expected in zip(sample, (1, 4, 7.5)):
            self.assertAlmostEqual(observed, expected)
    def test_equal_diameter_zero_dp(self):
        self.assertAlmostEqual(measures(.005, .08, .08)[2], 0)
    def test_feedback_improves_recovery(self):
        p, fixed = simulate(), simulate(closed_loop=False)
        self.assertLess(abs(p[-1][1] - 8), abs(fixed[-1][1] - 8))
        self.assertAlmostEqual(p[-1][1], 7.12, places=2)
        self.assertAlmostEqual(fixed[-1][1], 4.82, places=2)
        for _, flow, valve, dp in (*p, *fixed):
            self.assertTrue(0 <= valve <= 1 and flow >= 0 and dp >= 0)
    def test_invalid_target(self):
        with self.assertRaises(ValueError):
            simulate(50)
