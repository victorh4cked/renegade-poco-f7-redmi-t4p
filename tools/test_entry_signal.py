"""PC-only synthetic checks. No target execution."""
import random
import unittest
import entry_trace as trace


def samples(bits=trace.BITS, amplitude=40):
    rng = random.Random(127)
    rows = []
    for n in range(470):
        t = n/100
        i = int((t-.53)//trace.CHIP)
        step = amplitude if 0 <= i < len(bits) and bits[i]=='1' else 0
        rows.append((t, 400+step+rng.gauss(0,3)))
    return rows


class Signal(unittest.TestCase):
    def test_polarity_and_offset(self):
        for amp in (40,-40):
            start,r,delta = trace.detect(samples(amplitude=amp))
            self.assertLess(abs(start-.53),.06)
            self.assertGreater(r*amp,35)
            self.assertAlmostEqual(delta,amp,delta=6)

    def test_non_matches(self):
        for bits in ('','1'*26,trace.FIRST,trace.FIRST*2,'10'*13):
            with self.subTest(bits=bits):
                self.assertIsNone(trace.detect(samples(bits)))
        self.assertIsNone(trace.detect(samples(amplitude=2)))
        self.assertIsNone(trace.detect(samples()[:195]+samples()[204:]))
        self.assertIsNone(trace.detect(samples()[::4]))

    def test_invalid_times(self):
        with self.assertRaises(ValueError):
            trace.detect(samples()[::-1])
