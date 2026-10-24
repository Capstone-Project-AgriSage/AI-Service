# Experiment group `loso-v6b`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| resnet50 | hold-bangla | 1 | 3097 | 0.538 | 0.591 | 0.630 | 0.256 | 1.455 | 0.3153 | 23.52 | 56.4 |
| resnet50 | hold-daff | 1 | 1412 | 0.299 | 0.678 | 0.486 | 0.227 | 1.400 | 0.2025 | 23.52 | 56.4 |
| resnet50 | hold-dhan | 1 | 666 | 0.112 | 0.281 | 0.246 | 0.642 | 4.296 | 0.6255 | 23.52 | 56.4 |
| resnet50 | hold-sethy | 1 | 4534 | 0.371 | 0.622 | 0.613 | 0.187 | 1.435 | 0.1816 | 23.52 | 56.4 |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| resnet50 | hold-bangla | 1055 | 26.4% | 24.0% | 16.2% | —% | —% | —% |
| resnet50 | hold-daff | 231 | 19.8% | 16.5% | 4.8% | —% | —% | —% |
| resnet50 | hold-dhan | 396 | 34.5% | 56.1% | 51.8% | —% | —% | —% |
| resnet50 | hold-sethy | 1308 | 24.6% | 8.9% | 18.6% | 22.8% | 9.1% | 17.7% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| resnet50 | hold-bangla | 82.0 | 23.0 | 0.65 |
| resnet50 | hold-daff | 103.9 | 29.0 | 0.59 |
| resnet50 | hold-dhan | 109.3 | 25.0 | 0.60 |
| resnet50 | hold-sethy | 97.8 | 17.0 | 0.65 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261018-020051-resnet50-loso-v6b.hold-bangla.s1`, `20261018-042555-resnet50-loso-v6b.hold-daff.s1`, `20261018-024353-resnet50-loso-v6b.hold-dhan.s1`, `20261018-034425-resnet50-loso-v6b.hold-sethy.s1`
