from __future__ import annotations

import unittest

from worldmodel.entropy import normalize, retune, shannon_entropy
from worldmodel.model import Hypothesis


class EntropyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.hypotheses = [
            Hypothesis("a", "A", 0.7),
            Hypothesis("b", "B", 0.2),
            Hypothesis("c", "C", 0.1),
        ]

    def test_normalization(self) -> None:
        result = normalize(self.hypotheses)
        self.assertAlmostEqual(sum(item.probability for item in result), 1.0)

    def test_exploration_increases_entropy_for_same_prior(self) -> None:
        conservative = retune(self.hypotheses, "conservative", seed=7)
        exploratory = retune(self.hypotheses, "exploratory", seed=7)
        self.assertGreater(
            shannon_entropy(exploratory),
            shannon_entropy(conservative),
        )

    def test_retune_is_seed_deterministic(self) -> None:
        left = retune(self.hypotheses, "exploratory", seed=99)
        right = retune(self.hypotheses, "exploratory", seed=99)
        self.assertEqual(left, right)


if __name__ == "__main__":
    unittest.main()

