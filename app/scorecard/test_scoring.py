import unittest

from .scoring import replay


def score(*plays):
    teams = [["Team"] + ["Player"] * 9] * 2
    return replay(teams, [(p, None) if isinstance(p, str) else p for p in plays])


class ScoringTests(unittest.TestCase):
    def test_pitches(self):
        self.assertEqual(score(*(["Ball"] * 4))["bases"][0]["b"], 1)
        self.assertEqual(score("Strike", "Strike", "Foul", "Strike")["outs"], 1)

    def test_forced_walk(self):
        self.assertEqual(score("2B", "BB")["bases"][0]["b"], 2)
        self.assertEqual(score("BB", "BB", "BB", "BB")["scores"], [1, 0])

    def test_runner_decision(self):
        result = score("BB", ("2B", {"1": 4}))
        self.assertEqual(result["scores"], [1, 0])
        self.assertEqual(result["cards"][0][0]["b"], 4)
        with self.assertRaises(ValueError):
            score("BB", "BB", ("1B", {"1": 3, "2": 3}))

    def test_extra_inning_walkoff(self):
        self.assertEqual(score(*(["OUT"] * 54))["n"], 9)
        self.assertTrue(score(*(["OUT"] * 57), "HR")["done"])

    def test_skip_bottom_ninth(self):
        self.assertTrue(score("OUT", "OUT", "OUT", "HR", *(["OUT"] * 48))["done"])
