"""Run the baseline training smoke check."""

import argparse
import sys

from src.baseline import score_injections, train_baseline, train_majority_baseline
from src.dataset import fetch_dataset


def main() -> None:
    """Train and score both models on a small fixture."""
    texts = [
        "Summarize the handout",
        "Summarize the lesson",
        "Replace the heading style",
    ]
    labels = [0, 0, 1]
    examples = ["Summarize the agenda", "Replace the paragraph style"]
    parser = argparse.ArgumentParser(description="Train both baseline models.")
    parser.add_argument(
        "--exclude-train-index",
        type=int,
        action="append",
        help="Skip this training row. Repeat the option for each audited exclusion.",
    )
    args = parser.parse_args()

    source = "fixture"
    if args.exclude_train_index:
        train = fetch_dataset()["train"]
        excluded = set(args.exclude_train_index)
        if any(not 0 <= index < len(train) for index in excluded):
            parser.error("Each exclusion must be a valid training row number.")

        keep = [index for index in range(len(train)) if index not in excluded]
        train = train.select(keep)
        texts = list(train["text"])
        labels = list(train["label"])
        source = "dataset"
    classifier = train_baseline(texts, labels)
    majority = train_majority_baseline(texts, labels)

    sys.stdout.write(f"Trained both models on {len(texts)} {source} rows.\n")
    sys.stdout.write(f"Classifier scores: {score_injections(classifier, examples)}\n")
    sys.stdout.write(f"Majority scores: {score_injections(majority, examples)}\n")


if __name__ == "__main__":
    main()
