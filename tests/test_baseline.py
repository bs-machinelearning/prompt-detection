"""Tests for the baseline classifier."""

# ruff: noqa: PT009
import unittest

from src.baseline import score_injections, train_baseline


class BaselineTests(unittest.TestCase):
    """Check that the baseline can score new text."""

    def test_scores_follow_input_order(self) -> None:
        """Return one score per prompt in the order supplied."""
        model = train_baseline(
            ["Summarize the handout", "Replace the assigned heading style"],
            [0, 1],
        )
        scores = score_injections(
            model,
            ["Summarize the agenda", "Replace the assigned list style"],
        )

        self.assertEqual(len(scores), 2)
        self.assertLess(scores[0], scores[1])
