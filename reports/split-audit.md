# Dataset and split checks · Issue #1

The audit compared all 63,336 train/test pairs in the [pinned dataset](../data/README.md). It first checks the original strings, then checks equality after case-folding and collapsing whitespace. For remaining pairs it divides the number of shared character five-grams by the total number of distinct five-grams across the pair. The audit compares text independently of its label.

| Check | Cross-split pairs |
| --- | ---: |
| Exact matches | 0 |
| Additional matches after normalization | 0 |
| Near-duplicates at the 0.80 cutoff | 2 |
| Additional candidates at the 0.65 review cutoff | 4 |

Manual review identified three of the four additional candidates as closely related. The fourth shares a template and asks about different causes. All candidate pairs have matching published labels. A five-gram check can miss paraphrases with different wording.

## Handoff

The automatic 0.80 rule excludes two training rows, leaving 544. The proposed reviewed exclusions cover five training rows, leaving 541 and preserving all 116 published test rows. The five indices are in the PR description. Use the same agreed training exclusions for the baseline and evaluation. Fit features on the filtered training rows and tune model settings on validation data.

Run both commands in the [dataset notes](../data/README.md) to reproduce the audit.
