import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from spikerace_lab import (
    crowd_lessons,
    deliberate_share_of_traffic,
    geometric_per_spike_p,
    leverage,
    median_parity_note,
    params_per_spike,
    random_change_rate,
    random_vs_deliberate_count,
    spikes_per_param,
    team_lessons,
    winner_only_lessons,
    wilson,
)


class TestSpikeRace(unittest.TestCase):
    def test_deliberate_share(self):
        self.assertEqual(deliberate_share_of_traffic(), Fraction(7, 214000))

    def test_leverage(self):
        self.assertEqual(leverage(), Fraction(214000, 7))
        self.assertAlmostEqual(float(leverage()), 30571.43, places=2)

    def test_random_count_ratio(self):
        self.assertEqual(random_vs_deliberate_count(), Fraction(20000, 7))

    def test_random_rate(self):
        self.assertEqual(random_change_rate(), Fraction(19, 60))

    def test_wilson_random(self):
        lo, hi = wilson(38, 120)
        self.assertAlmostEqual(lo, 0.2402, places=3)
        self.assertAlmostEqual(hi, 0.4045, places=3)

    def test_crowd_lessons(self):
        self.assertEqual(crowd_lessons(), 48000)

    def test_winner_only(self):
        self.assertEqual(winner_only_lessons(), 160)
        self.assertEqual(crowd_lessons() // winner_only_lessons(), 300)

    def test_team_lessons(self):
        self.assertEqual(team_lessons(), 6000)

    def test_spikes_per_param(self):
        self.assertEqual(spikes_per_param(), Fraction(107, 270000))

    def test_params_per_spike(self):
        self.assertAlmostEqual(float(params_per_spike()), 2523.36, places=2)

    def test_geometric_toy(self):
        p = geometric_per_spike_p(38 / 120, 10000)
        self.assertAlmostEqual(p, 3.81e-05, delta=1e-06)

    def test_median_parity(self):
        self.assertTrue(median_parity_note())

    def test_half_cancels(self):
        # 107.000 chẵn: một nửa là đúng 53.500 spike triệt tiêu 53.500.
        self.assertEqual(107000 // 2, 53500)

    def test_team_per_word(self):
        self.assertEqual(team_lessons() / 160, Fraction(75, 2))


if __name__ == "__main__":
    unittest.main()
