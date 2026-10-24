# Experiment group `loso-v7`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| convnext_tiny | hold-bangla | 1 | 3097 | 0.618 | 0.740 | 0.746 | 0.154 | 0.932 | 0.1831 | — | — |
| convnext_tiny | hold-daff | 1 | 1412 | 0.289 | 0.656 | 0.467 | 0.278 | 1.932 | 0.3474 | — | — |
| convnext_tiny | hold-dhan | 1 | 666 | 0.110 | 0.279 | 0.246 | 0.660 | 3.870 | 0.7297 | — | — |
| convnext_tiny | hold-sethy | 1 | 4534 | 0.408 | 0.652 | 0.643 | 0.239 | 1.740 | 0.1872 | — | — |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| convnext_tiny | hold-bangla | 1055 | 40.3% | 13.6% | 26.1% | —% | —% | —% |
| convnext_tiny | hold-daff | 231 | 38.4% | 26.2% | 33.8% | —% | —% | —% |
| convnext_tiny | hold-dhan | 396 | 23.4% | 82.7% | 27.0% | —% | —% | —% |
| convnext_tiny | hold-sethy | 1308 | 48.9% | 16.9% | 40.3% | —% | —% | —% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| convnext_tiny | hold-bangla | 118.6 | 30.0 | 0.63 |
| convnext_tiny | hold-daff | 146.4 | 29.0 | 0.56 |
| convnext_tiny | hold-dhan | 159.8 | 29.0 | 0.58 |
| convnext_tiny | hold-sethy | 530.5 | 19.0 | 0.61 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261022-095829-convnext_tiny-loso-v7.hold-bangla.s1`, `20261022-110838-convnext_tiny-loso-v7.hold-daff.s1`, `20261022-082440-convnext_tiny-loso-v7.hold-dhan.s1`, `20261022-123442-convnext_tiny-loso-v7.hold-sethy.s1`
