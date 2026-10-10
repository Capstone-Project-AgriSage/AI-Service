# Experiment group `loso-v1`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mobilenet_v2 | hold-hx6 | 1 | 1174 | 0.348 | 0.411 | 0.459 | 0.517 | 6.074 | 0.4701 | 2.23 | 14.6 |
| mobilenet_v2 | hold-kx9 | 1 | 1004 | 0.356 | 0.491 | 0.500 | 0.206 | 1.519 | 0.3988 | 2.23 | 14.6 |
| mobilenet_v2 | hold-sjk | 1 | 2165 | 0.201 | 0.383 | 0.349 | 0.356 | 2.742 | 0.4476 | 2.23 | 14.6 |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| mobilenet_v2 | hold-hx6 | 520 | 32.0% | 43.1% | 29.0% | —% | —% | —% |
| mobilenet_v2 | hold-kx9 | 510 | 19.2% | 25.9% | 5.3% | 16.5% | 25.3% | 4.7% |
| mobilenet_v2 | hold-sjk | 959 | 15.0% | 23.5% | 10.8% | 15.0% | 23.7% | 10.9% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| mobilenet_v2 | hold-hx6 | 21.4 | 17.0 | 0.80 |
| mobilenet_v2 | hold-kx9 | 22.0 | 11.0 | 1.04 |
| mobilenet_v2 | hold-sjk | 15.2 | 30.0 | 1.23 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261010-140657-mobilenet_v2-loso-v1.hold-hx6.s1`, `20261010-141609-mobilenet_v2-loso-v1.hold-kx9.s1`, `20261010-142324-mobilenet_v2-loso-v1.hold-sjk.s1`
