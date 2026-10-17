# Experiment group `loso-v5`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| resnet50 | hold-bangla | 1 | 3097 | 0.573 | 0.637 | 0.685 | 0.240 | 1.312 | 0.1935 | 23.52 | 56.4 |
| resnet50 | hold-daff | 1 | 1412 | 0.286 | 0.649 | 0.462 | 0.271 | 1.779 | 0.2132 | 23.52 | 56.4 |
| resnet50 | hold-dhan | 1 | 666 | 0.113 | 0.285 | 0.251 | 0.628 | 3.704 | 0.6195 | 23.52 | 56.4 |
| resnet50 | hold-sethy | 1 | 4534 | 0.431 | 0.694 | 0.686 | 0.168 | 1.231 | 0.1240 | 23.52 | 56.4 |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| resnet50 | hold-bangla | 1055 | 31.7% | 11.1% | 26.9% | —% | —% | —% |
| resnet50 | hold-daff | 231 | 49.6% | 20.8% | 26.4% | —% | —% | —% |
| resnet50 | hold-dhan | 396 | 39.6% | 54.5% | 55.6% | —% | —% | —% |
| resnet50 | hold-sethy | 1308 | 42.0% | 7.9% | 33.4% | 42.6% | 8.0% | 34.0% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| resnet50 | hold-bangla | 92.2 | 35.0 | 0.57 |
| resnet50 | hold-daff | 98.9 | 30.0 | 0.55 |
| resnet50 | hold-dhan | 104.9 | 27.0 | 0.57 |
| resnet50 | hold-sethy | 92.5 | 34.0 | 0.58 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261017-153812-resnet50-loso-v5.hold-bangla.s1`, `20261017-191615-resnet50-loso-v5.hold-daff.s1`, `20261017-163301-resnet50-loso-v5.hold-dhan.s1`, `20261017-182059-resnet50-loso-v5.hold-sethy.s1`
