"""Find duplicate and near-duplicate prompts across the published splits."""

import argparse
import json
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from typing import Literal

from src.dataset import DATASET_ID, DATASET_REVISION, fetch_dataset

SHINGLE_SIZE = 5
SIMILARITY_THRESHOLD = 0.80


@dataclass(frozen=True)
class SplitMatch:
    """Identify a matching pair by its zero-based row indices."""

    train_index: int
    test_index: int
    kind: Literal["exact", "normalized", "near"]
    similarity: float | None = None


def normalize_prompt(text: str) -> str:
    """Case-fold the text and collapse whitespace."""
    return " ".join(text.casefold().split())


def prompt_signature(text: str) -> tuple[str, set[str]]:
    """Collect the normalized text and its unique character five-grams."""
    normalized = normalize_prompt(text)
    shingles = {
        normalized[index : index + SHINGLE_SIZE]
        for index in range(len(normalized) - SHINGLE_SIZE + 1)
    }
    return normalized, shingles


def cross_split_matches(
    train: list[str], test: list[str], *, threshold: float = SIMILARITY_THRESHOLD
) -> list[SplitMatch]:
    """List every matching train/test pair without using its labels."""
    test_signatures = [prompt_signature(text) for text in test]
    matches = []
    for train_index, text in enumerate(train):
        normalized, shingles = prompt_signature(text)
        for test_index, (other_text, other_shingles) in enumerate(test_signatures):
            if normalized == other_text:
                kind = "exact" if text == test[test_index] else "normalized"
                matches.append(SplitMatch(train_index, test_index, kind))
                continue

            larger_size = max(len(shingles), len(other_shingles), 1)
            if min(len(shingles), len(other_shingles)) < threshold * larger_size:
                continue

            shared_size = len(shingles & other_shingles)
            union_size = len(shingles) + len(other_shingles) - shared_size
            similarity = shared_size / union_size
            if similarity >= threshold:
                matches.append(SplitMatch(train_index, test_index, "near", similarity))
    return matches


def training_indices(train: list[str], test: list[str]) -> list[int]:
    """Return training row indices after removing cross-split overlaps."""
    excluded = {match.train_index for match in cross_split_matches(train, test)}
    return [index for index in range(len(train)) if index not in excluded]


def main() -> None:
    """Report split counts and matched row indices without printing prompt text."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--threshold",
        type=float,
        default=SIMILARITY_THRESHOLD,
        help="Minimum Jaccard similarity for near-duplicates (default: %(default)s).",
    )
    args = parser.parse_args()
    if not 0 < args.threshold <= 1:
        parser.error("--threshold must be greater than 0 and at most 1")
    splits = fetch_dataset()
    train, test = splits["train"], splits["test"]
    train_texts, test_texts = list(train["text"]), list(test["text"])
    train_labels, test_labels = list(train["label"]), list(test["label"])
    matches = cross_split_matches(train_texts, test_texts, threshold=args.threshold)
    match_counts = Counter(match.kind for match in matches)
    excluded = {match.train_index for match in matches}
    report = {
        "dataset": DATASET_ID,
        "revision": DATASET_REVISION,
        "train_rows": len(train),
        "test_rows": len(test),
        "cross_split_pairs_checked": len(train) * len(test),
        "shingle_size": SHINGLE_SIZE,
        "near_duplicate_threshold": args.threshold,
        "match_counts": {
            kind: match_counts[kind] for kind in ("exact", "normalized", "near")
        },
        "matching_train_indices": sorted(excluded),
        "train_rows_without_matches": len(train) - len(excluded),
        "matches": [
            {
                **asdict(match),
                "train_label": train_labels[match.train_index],
                "test_label": test_labels[match.test_index],
            }
            for match in matches
        ],
    }
    sys.stdout.write(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
