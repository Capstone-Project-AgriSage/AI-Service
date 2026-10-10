# Experiment group `benchmark-v1`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| efficientnet_b0 | base | 3 | 176 | 0.923 ± 0.019 | 0.920 ± 0.020 | 0.926 ± 0.017 | 0.092 ± 0.015 | 0.268 ± 0.034 | 0.0123 ± 0.0061 | 4.01 | 19.4 |
| mobilenet_v2 | base | 3 | 176 | 0.897 ± 0.011 | 0.894 ± 0.012 | 0.901 ± 0.012 | 0.071 ± 0.020 | 0.357 ± 0.020 | 0.0230 ± 0.0059 | 2.23 | 14.6 |
| mobilenet_v3_large | base | 3 | 176 | 0.924 ± 0.010 | 0.919 ± 0.009 | 0.924 ± 0.006 | 0.059 ± 0.015 | 0.279 ± 0.022 | 0.0126 ± 0.0033 | 4.21 | 14.9 |
| mobilenet_v3_small | base | 3 | 176 | 0.861 ± 0.021 | 0.852 ± 0.017 | 0.862 ± 0.018 | 0.068 ± 0.008 | 0.412 ± 0.038 | 0.0325 ± 0.0060 | 1.52 | 7.6 |
| resnet50 | base | 3 | 176 | 0.945 ± 0.010 | 0.943 ± 0.011 | 0.950 ± 0.010 | 0.055 ± 0.019 | 0.233 ± 0.026 | 0.0120 ± 0.0056 | 23.52 | 56.4 |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| efficientnet_b0 | base | 520 | 75.0 ± 10.0% | 1.5 ± 1.3% | 26.0 ± 3.2% | 76.5 ± 10.0% | 1.5 ± 1.3% | 29.9 ± 7.8% |
| mobilenet_v2 | base | 520 | 81.1 ± 1.4% | 4.4 ± 1.1% | 46.5 ± 4.7% | 82.8 ± 3.3% | 4.5 ± 1.6% | 51.9 ± 7.3% |
| mobilenet_v3_large | base | 520 | 79.4 ± 5.2% | 2.6 ± 1.3% | 30.1 ± 7.9% | 79.9 ± 3.1% | 2.6 ± 1.4% | 31.2 ± 5.1% |
| mobilenet_v3_small | base | 520 | 79.0 ± 2.5% | 6.7 ± 1.3% | 47.8 ± 1.6% | 76.3 ± 1.7% | 6.7 ± 1.5% | 46.2 ± 2.3% |
| resnet50 | base | 520 | 83.1 ± 0.3% | 2.1 ± 0.7% | 30.1 ± 2.6% | 83.5 ± 1.1% | 2.0 ± 0.7% | 29.4 ± 2.3% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| efficientnet_b0 | base | 8.5 ± 0.7 | 15.7 ± 4.0 | 1.79 ± 0.26 |
| mobilenet_v2 | base | 9.5 ± 1.1 | 15.0 ± 3.5 | 1.18 ± 0.23 |
| mobilenet_v3_large | base | 8.3 ± 0.9 | 26.3 ± 6.0 | 2.59 ± 0.33 |
| mobilenet_v3_small | base | 7.5 ± 1.6 | 17.3 ± 7.0 | 1.77 ± 0.25 |
| resnet50 | base | 9.4 ± 0.5 | 18.0 ± 4.0 | 1.84 ± 0.15 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261010-133513-efficientnet_b0-benchmark-v1.base.s1`, `20261010-133841-efficientnet_b0-benchmark-v1.base.s2`, `20261010-134256-efficientnet_b0-benchmark-v1.base.s3`, `20261010-130531-mobilenet_v2-benchmark-v1.base.s1`, `20261010-130941-mobilenet_v2-benchmark-v1.base.s2`, `20261010-131336-mobilenet_v2-benchmark-v1.base.s3`, `20261010-132053-mobilenet_v3_large-benchmark-v1.base.s1`, `20261010-132520-mobilenet_v3_large-benchmark-v1.base.s2`, `20261010-133047-mobilenet_v3_large-benchmark-v1.base.s3`, `20261010-131749-mobilenet_v3_small-benchmark-v1.base.s3`, `20261010-135641-mobilenet_v3_small-benchmark-v1.base.s1`, `20261010-135947-mobilenet_v3_small-benchmark-v1.base.s2`, `20261010-134649-resnet50-benchmark-v1.base.s2`, `20261010-135126-resnet50-benchmark-v1.base.s3`, `20261010-140326-resnet50-benchmark-v1.base.s1`
