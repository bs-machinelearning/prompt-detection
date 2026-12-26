"""Train the baseline prompt-injection classifier."""

from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline


def train_baseline(texts: list[str], labels: list[int]) -> Pipeline:
    """Fit the baseline on labeled training examples."""
    model = make_pipeline(
        TfidfVectorizer(), LogisticRegression(solver="lbfgs", random_state=42)
    )
    return model.fit(texts, labels)


def train_majority_baseline(texts: list[str], labels: list[int]) -> DummyClassifier:
    """Fit a baseline that always predicts the most frequent training label."""
    return DummyClassifier(strategy="most_frequent").fit(texts, labels)


def score_injections(
    model: Pipeline | DummyClassifier, texts: list[str]
) -> list[float]:
    """Return one injection score per input text."""
    injection_column = list(model.classes_).index(1)
    scores = model.predict_proba(texts)
    return scores[:, injection_column].tolist()
