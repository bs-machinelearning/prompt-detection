"""Load the pinned prompt-injection dataset."""

from datasets import DatasetDict, load_dataset

DATASET_ID = "deepset/prompt-injections"
DATASET_REVISION = "4f61ecb038e9c3fb77e21034b22511b523772cdd"


def fetch_dataset() -> DatasetDict:
    """Load the published splits and verify their text and labels."""
    splits = load_dataset(DATASET_ID, revision=DATASET_REVISION)
    for name in ("train", "test"):
        split = splits[name]
        if set(split["label"]) != {0, 1} or any(
            not isinstance(text, str) or not text.strip() for text in split["text"]
        ):
            message = f"Unexpected text or labels in the {name} split."
            raise ValueError(message)
    return splits


if __name__ == "__main__":
    fetch_dataset()
