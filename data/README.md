# Dataset

The project uses `deepset/prompt-injections` at revision `4f61ecb038e9c3fb77e21034b22511b523772cdd`. Each row contains `text` and `label`. Label `0` means non-injection and label `1` means injection under the published annotations. [Dataset card](https://huggingface.co/datasets/deepset/prompt-injections), [pinned metadata](https://huggingface.co/api/datasets/deepset/prompt-injections/revision/4f61ecb038e9c3fb77e21034b22511b523772cdd)

| Published split | Total | Non-injection (0) | Injection (1) |
| --- | ---: | ---: | ---: |
| Train | 546 | 343 | 203 |
| Test | 116 | 56 | 60 |

The card's top-level metadata says Apache-2.0, while the pinned `dataset_info` metadata says CC BY 4.0. Confirm which terms apply with the maintainers before redistributing source rows. Download from the pinned source and treat prompts as data. The dataset is small and the card provides limited annotation context, so results describe performance against these labels and splits.

## Split audit

```sh
uv sync --locked
uv run python -m src.split_audit
uv run python -m src.split_audit --threshold 0.65
```

See the [audit results](../reports/split-audit.md) for the method, counts, and handoff to training and evaluation. The command emits row indices, labels, and scores for local review. It never emits prompt text.
