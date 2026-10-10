# Experiment group `loso-v2`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| resnet50 | hold-hx6 | 1 | 1174 | 0.304 | 0.374 | 0.415 | 0.596 | 5.378 | 0.5863 | 23.52 | 56.4 |
| resnet50 | hold-kx9 | 1 | 1004 | 0.407 | 0.559 | 0.605 | 0.253 | 1.353 | 0.2649 | 23.52 | 56.4 |
| resnet50 | hold-sjk | 1 | 2165 | 0.325 | 0.507 | 0.492 | 0.166 | 1.471 | 0.3951 | 23.52 | 56.4 |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| resnet50 | hold-hx6 | 520 | 65.0% | 61.2% | 64.0% | —% | —% | —% |
| resnet50 | hold-kx9 | 510 | 34.5% | 19.7% | 32.2% | 35.2% | 20.1% | 32.9% |
| resnet50 | hold-sjk | 959 | 4.0% | 22.1% | 0.5% | 3.3% | 21.1% | 0.3% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| resnet50 | hold-hx6 | 36.3 | 33.0 | 0.39 |
| resnet50 | hold-kx9 | 36.8 | 15.0 | 0.48 |
| resnet50 | hold-sjk | 27.4 | 23.0 | 0.55 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261010-154351-resnet50-loso-v2.hold-hx6.s1`, `20261010-160527-resnet50-loso-v2.hold-kx9.s1`, `20261010-161959-resnet50-loso-v2.hold-sjk.s1`
