# Experiment group `final-v1`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| resnet50 | pool | 2 | 656 | 0.979 ± 0.005 | 0.982 ± 0.004 | 0.979 ± 0.006 | 0.013 ± 0.001 | 0.058 ± 0.016 | 0.0038 ± 0.0003 | 23.52 | 56.4 |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| resnet50 | pool | 1989 | 80.6 ± 1.6% | 0.2 ± 0.0% | 26.1 ± 2.2% | —% | —% | —% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| resnet50 | pool | 41.7 ± 0.9 | 32.0 ± 4.2 | 0.53 ± 0.06 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261010-170630-resnet50-final-v1.pool.s1`, `20261010-173138-resnet50-final-v1.pool.s2`
