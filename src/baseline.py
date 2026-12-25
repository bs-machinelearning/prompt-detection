"""Train the baseline prompt-injection classifier."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline


def train_baseline(texts: list[str], labels: list[int]) -> Pipeline:
    """Fit the baseline on labeled training examples."""
    model = make_pipeline(TfidfVectorizer(), LogisticRegression())
    return model.fit(texts, labels)


def score_injections(model: Pipeline, texts: list[str]) -> list[float]:
    """Return one injection score per input text."""
    injection_column = list(model.classes_).index(1)
    scores = model.predict_proba(texts)
    return scores[:, injection_column].tolist()
