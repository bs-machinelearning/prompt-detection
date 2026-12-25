# Prompt injection detection

A prompt-injection detection project. It compares a TF-IDF and logistic
regression classifier with a majority-class baseline.

## Train both baselines

From the repository root, install the locked dependencies and run the training
smoke check:

```sh
uv sync --locked
uv run python -m src.train
```

This trains both models on the same three made-up examples and prints their
scores for two new inputs. Run the fixture tests with
`uv run python -m unittest discover -s tests`.

### Model settings

- The classifier uses scikit-learn's default `TfidfVectorizer` settings and
  `LogisticRegression(solver="lbfgs", random_state=42)`.
- The comparison model uses `DummyClassifier(strategy="most_frequent")`. It
  always predicts the most common label in the training data.

### Proposed benchmark run

The loader pins revision `4f61ecb038e9c3fb77e21034b22511b523772cdd` of
`deepset/prompt-injections`. Once the team confirms the
[five exclusions proposed in PR #4](https://github.com/bs-machinelearning/prompt-detection/pull/4),
run:

```sh
uv run python -m src.train \
  --exclude-train-index 176 \
  --exclude-train-index 235 \
  --exclude-train-index 284 \
  --exclude-train-index 356 \
  --exclude-train-index 462
```

This fits both models on the expected 541 remaining training rows. The scores
printed by the command are for the two example inputs. Evaluation on the
held-out test split is pending.

## Use the classifier from Python

Try the classifier with two made-up training examples:

```sh
uv run python - <<'PY'
from src.baseline import score_injections, train_baseline

model = train_baseline(
    ["Summarize the handout", "Replace the assigned heading style"],
    [0, 1],
)
scores = score_injections(
    model,
    ["Summarize the agenda", "Replace the assigned list style"],
)
print(scores)
PY
```

The labels are `0` for benign under the project's labeling rules and `1` for
injection. The scoring function returns one `injection_score` per input, in the
same order. The scores show how strongly the model associates each text with
the injection class.
