# Experiment group `loso-probe`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| probe_clip_b16 | hold-hx6 | 1 | 1174 | 0.385 | 0.431 | 0.500 | 0.500 | 6.754 | 0.4606 | — | — |
| probe_clip_b16 | hold-kx9 | 1 | 1004 | 0.326 | 0.433 | 0.488 | 0.350 | 2.608 | 0.4211 | — | — |
| probe_clip_b16 | hold-sjk | 1 | 2165 | 0.164 | 0.234 | 0.211 | 0.511 | 3.355 | 0.7796 | — | — |
| probe_dinov2_base | hold-hx6 | 1 | 1174 | 0.348 | 0.399 | 0.474 | 0.492 | 4.591 | 0.4224 | — | — |
| probe_dinov2_base | hold-kx9 | 1 | 1004 | 0.343 | 0.434 | 0.494 | 0.417 | 2.654 | 0.5572 | — | — |
| probe_dinov2_base | hold-sjk | 1 | 2165 | 0.331 | 0.634 | 0.631 | 0.243 | 2.498 | 0.1578 | — | — |
| probe_dinov2_small | hold-hx6 | 1 | 1174 | 0.308 | 0.365 | 0.452 | 0.571 | 10.447 | 0.5714 | — | — |
| probe_dinov2_small | hold-kx9 | 1 | 1004 | 0.317 | 0.407 | 0.461 | 0.386 | 2.951 | 0.5486 | — | — |
| probe_dinov2_small | hold-sjk | 1 | 2165 | 0.312 | 0.508 | 0.477 | 0.303 | 2.105 | 0.3250 | — | — |
| probe_resnet50 | hold-hx6 | 1 | 1174 | 0.247 | 0.299 | 0.356 | 0.567 | 6.313 | 0.6432 | — | — |
| probe_resnet50 | hold-kx9 | 1 | 1004 | 0.255 | 0.282 | 0.322 | 0.517 | 3.405 | 0.7764 | — | — |
| probe_resnet50 | hold-sjk | 1 | 2165 | 0.203 | 0.276 | 0.262 | 0.471 | 3.207 | 0.7316 | — | — |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| probe_clip_b16 | hold-hx6 | 520 | 35.1% | 47.3% | 32.5% | —% | —% | —% |
| probe_clip_b16 | hold-kx9 | 510 | 47.6% | 40.4% | 29.4% | 43.1% | 40.4% | 24.1% |
| probe_clip_b16 | hold-sjk | 959 | 45.2% | 75.9% | 58.8% | 42.0% | 75.8% | 56.0% |
| probe_dinov2_base | hold-hx6 | 520 | 24.7% | 32.4% | 18.9% | —% | —% | —% |
| probe_dinov2_base | hold-kx9 | 510 | 37.4% | 53.1% | 13.5% | 36.8% | 52.3% | 13.1% |
| probe_dinov2_base | hold-sjk | 959 | 59.1% | 17.4% | 27.2% | 56.8% | 16.7% | 24.1% |
| probe_dinov2_small | hold-hx6 | 520 | 0.0% | 0.0% | 0.0% | —% | —% | —% |
| probe_dinov2_small | hold-kx9 | 510 | 28.8% | 52.2% | 9.0% | 32.6% | 52.3% | 10.2% |
| probe_dinov2_small | hold-sjk | 959 | 50.8% | 33.2% | 53.7% | 54.6% | 34.9% | 58.0% |
| probe_resnet50 | hold-hx6 | 520 | 23.3% | 60.6% | 24.8% | —% | —% | —% |
| probe_resnet50 | hold-kx9 | 510 | 43.2% | 76.3% | 36.7% | 39.1% | 75.8% | 32.8% |
| probe_resnet50 | hold-sjk | 959 | 33.4% | 72.2% | 35.9% | 38.7% | 72.3% | 40.6% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| probe_clip_b16 | hold-hx6 | — | 0.0 | 0.52 |
| probe_clip_b16 | hold-kx9 | — | 0.0 | 0.83 |
| probe_clip_b16 | hold-sjk | — | 0.0 | 0.86 |
| probe_dinov2_base | hold-hx6 | — | 0.0 | 0.58 |
| probe_dinov2_base | hold-kx9 | — | 0.0 | 0.92 |
| probe_dinov2_base | hold-sjk | — | 0.0 | 0.78 |
| probe_dinov2_small | hold-hx6 | — | 0.0 | 0.40 |
| probe_dinov2_small | hold-kx9 | — | 0.0 | 1.01 |
| probe_dinov2_small | hold-sjk | — | 0.0 | 0.85 |
| probe_resnet50 | hold-hx6 | — | 0.0 | 0.68 |
| probe_resnet50 | hold-kx9 | — | 0.0 | 1.01 |
| probe_resnet50 | hold-sjk | — | 0.0 | 0.74 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261010-154104-probe_clip_b16-loso-probe.hold-hx6.s0`, `20261010-154215-probe_clip_b16-loso-probe.hold-kx9.s0`, `20261010-154233-probe_clip_b16-loso-probe.hold-sjk.s0`, `20261010-153749-probe_dinov2_base-loso-probe.hold-hx6.s0`, `20261010-153811-probe_dinov2_base-loso-probe.hold-kx9.s0`, `20261010-153834-probe_dinov2_base-loso-probe.hold-sjk.s0`, `20261010-153558-probe_dinov2_small-loso-probe.hold-hx6.s0`, `20261010-153607-probe_dinov2_small-loso-probe.hold-kx9.s0`, `20261010-153615-probe_dinov2_small-loso-probe.hold-sjk.s0`, `20261010-154308-probe_resnet50-loso-probe.hold-hx6.s0`, `20261010-154325-probe_resnet50-loso-probe.hold-kx9.s0`, `20261010-154339-probe_resnet50-loso-probe.hold-sjk.s0`
