# Experiment group `loso-v6`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| resnet50 | hold-bangla | 1 | 3097 | 0.577 | 0.643 | 0.682 | 0.226 | 1.216 | 0.1894 | 23.52 | 56.4 |
| resnet50 | hold-daff | 1 | 1412 | 0.288 | 0.659 | 0.471 | 0.223 | 1.371 | 0.2907 | 23.52 | 56.4 |
| resnet50 | hold-dhan | 1 | 666 | 0.122 | 0.291 | 0.253 | 0.617 | 3.828 | 0.5298 | 23.52 | 56.4 |
| resnet50 | hold-sethy | 1 | 4534 | 0.413 | 0.646 | 0.640 | 0.175 | 1.178 | 0.1596 | 23.52 | 56.4 |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| resnet50 | hold-bangla | 1055 | 33.5% | 12.2% | 25.1% | 30.1% | 11.3% | 22.8% |
| resnet50 | hold-daff | 231 | 18.2% | 31.5% | 6.1% | —% | —% | —% |
| resnet50 | hold-dhan | 396 | 41.0% | 46.2% | 43.9% | —% | —% | —% |
| resnet50 | hold-sethy | 1308 | 19.9% | 6.1% | 9.6% | —% | —% | —% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| resnet50 | hold-bangla | 102.5 | 33.0 | 0.62 |
| resnet50 | hold-daff | 123.3 | 22.0 | 0.63 |
| resnet50 | hold-dhan | 127.8 | 32.0 | 0.62 |
| resnet50 | hold-sethy | 125.5 | 27.0 | 0.65 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261017-212849-resnet50-loso-v6.hold-bangla.s1`, `20261018-005830-resnet50-loso-v6.hold-daff.s1`, `20261017-222924-resnet50-loso-v6.hold-dhan.s1`, `20261017-234427-resnet50-loso-v6.hold-sethy.s1`
