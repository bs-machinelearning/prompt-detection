# Prompt injection detection

A prompt-injection detection project. The baseline uses TF-IDF to turn text
into numeric features and logistic regression to score new inputs.

## Run the baseline

From the repository root, run `uv sync`, then try the classifier with two
made-up training examples:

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

Run the fixture test with `uv run python -m unittest discover -s tests`.
The fixture verifies that training and scoring work. Evaluation on the agreed
dataset splits is pending. The dataset loader in `src/dataset.py` pins a revision
of `deepset/prompt-injections`.
