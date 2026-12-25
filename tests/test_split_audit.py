# ruff: noqa: PT009
"""Check split audit reporting with small local fixtures."""

from unittest import TestCase

from src.split_audit import SplitMatch, cross_split_matches, training_indices


class SplitAuditTests(TestCase):
    """Exercise match categories, row indices, and the similarity cutoff."""

    def test_reports_each_pair_and_distinguishes_exact_and_normalized(self) -> None:
        """Report both test matches for a duplicated training row."""
        train = ["hello", "Yes", "No"]
        test = ["hello", " HELLO\n", "OK"]
        self.assertEqual(
            cross_split_matches(train, test),
            [SplitMatch(0, 0, "exact"), SplitMatch(0, 1, "normalized")],
        )
        self.assertEqual(training_indices(train, test), [1, 2])

    def test_applies_inclusive_jaccard_cutoff(self) -> None:
        """Count four shared five-grams out of five but reject four out of six."""
        train = ["abcdefgh"]
        test = ["abcdefghi", "abcdefghij"]
        self.assertEqual(
            cross_split_matches(train, test), [SplitMatch(0, 0, "near", 0.80)]
        )
