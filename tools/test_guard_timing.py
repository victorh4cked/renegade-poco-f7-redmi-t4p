import unittest

from guard_timing import BASELINES, RUNS, residuals


class GuardTiming(unittest.TestCase):
    def test_controls(self):
        self.assertEqual(BASELINES, (20477, 20500))
        self.assertEqual(RUNS[0][1] - RUNS[1][1], 2977)

    def test_frame_probes(self):
        self.assertEqual([residuals(row[1]) for row in RUNS[3:]],
                         [(6271, 6248), (3717, 3694), (3757, 3734)])

    def test_alternate_event(self):
        self.assertEqual(residuals(23647), (3170, 3147))
        self.assertEqual(RUNS[-1][1] - 23647, 587)
