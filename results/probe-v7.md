# Experiment group `probe-v7`

Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation and the batch order, not the split.

| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | Params (M) | CPU ms/photo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| probe_clip_b16 | hold-bangla | 1 | 3097 | 0.519 | 0.632 | 0.654 | 0.138 | 1.041 | 0.2085 | — | — |
| probe_clip_b16 | hold-daff | 1 | 1412 | 0.309 | 0.642 | 0.476 | 0.111 | 1.335 | 0.2622 | — | — |
| probe_clip_b16 | hold-dhan | 1 | 666 | 0.118 | 0.288 | 0.252 | 0.542 | 4.508 | 0.5260 | — | — |
| probe_clip_b16 | hold-sethy | 1 | 4534 | 0.313 | 0.523 | 0.516 | 0.285 | 1.959 | 0.3083 | — | — |
| probe_convnext_tiny | hold-bangla | 1 | 3097 | 0.508 | 0.646 | 0.641 | 0.085 | 0.974 | 0.2236 | — | — |
| probe_convnext_tiny | hold-daff | 1 | 1412 | 0.269 | 0.591 | 0.422 | 0.187 | 1.880 | 0.2780 | — | — |
| probe_convnext_tiny | hold-dhan | 1 | 666 | 0.117 | 0.276 | 0.247 | 0.599 | 4.922 | 0.5042 | — | — |
| probe_convnext_tiny | hold-sethy | 1 | 4534 | 0.316 | 0.528 | 0.520 | 0.283 | 2.196 | 0.2758 | — | — |
| probe_dinov2_base | hold-bangla | 1 | 3097 | 0.539 | 0.709 | 0.645 | 0.096 | 1.036 | 0.1953 | — | — |
| probe_dinov2_base | hold-daff | 1 | 1412 | 0.279 | 0.656 | 0.469 | 0.203 | 1.920 | 0.2083 | — | — |
| probe_dinov2_base | hold-dhan | 1 | 666 | 0.155 | 0.333 | 0.292 | 0.496 | 4.728 | 0.5054 | — | — |
| probe_dinov2_base | hold-sethy | 1 | 4534 | 0.273 | 0.404 | 0.402 | 0.371 | 2.662 | 0.4571 | — | — |

## Reject policies at 80% target coverage

Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never saw (`Out-of-scope photos`) that the policy still accepts (lower is better).

| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk | B2 out-of-scope |
|---|---|---|---|---|---|---|---|---|
| probe_clip_b16 | hold-bangla | 1055 | 56.7% | 25.0% | 44.5% | 52.2% | 23.2% | 39.4% |
| probe_clip_b16 | hold-daff | 231 | 44.5% | 24.3% | 30.7% | 40.4% | 23.7% | 25.5% |
| probe_clip_b16 | hold-dhan | 396 | 45.6% | 54.6% | 42.9% | 42.5% | 52.3% | 39.1% |
| probe_clip_b16 | hold-sethy | 1308 | 59.6% | 36.3% | 71.9% | 55.8% | 34.7% | 69.0% |
| probe_convnext_tiny | hold-bangla | 1055 | 42.3% | 20.1% | 43.6% | 38.0% | 19.1% | 39.3% |
| probe_convnext_tiny | hold-daff | 231 | 39.4% | 23.9% | 18.6% | 33.7% | 21.2% | 17.8% |
| probe_convnext_tiny | hold-dhan | 396 | 55.7% | 58.8% | 50.5% | 53.8% | 57.8% | 48.0% |
| probe_convnext_tiny | hold-sethy | 1308 | 49.5% | 27.6% | 45.0% | 46.9% | 25.9% | 40.1% |
| probe_dinov2_base | hold-bangla | 1055 | 45.3% | 16.9% | 35.3% | 41.9% | 16.1% | 31.9% |
| probe_dinov2_base | hold-daff | 231 | 50.1% | 20.5% | 30.7% | 46.7% | 19.9% | 26.0% |
| probe_dinov2_base | hold-dhan | 396 | 32.9% | 45.2% | 29.0% | 32.0% | 43.7% | 28.0% |
| probe_dinov2_base | hold-sethy | 1308 | 32.9% | 45.1% | 21.2% | 30.4% | 44.5% | 17.8% |

## Training cost

| Model | Variant | s/epoch | Best epoch | Temperature |
|---|---|---|---|---|
| probe_clip_b16 | hold-bangla | — | 0.0 | 0.87 |
| probe_clip_b16 | hold-daff | — | 0.0 | 0.94 |
| probe_clip_b16 | hold-dhan | — | 0.0 | 0.87 |
| probe_clip_b16 | hold-sethy | — | 0.0 | 0.97 |
| probe_convnext_tiny | hold-bangla | — | 0.0 | 1.19 |
| probe_convnext_tiny | hold-daff | — | 0.0 | 1.14 |
| probe_convnext_tiny | hold-dhan | — | 0.0 | 1.10 |
| probe_convnext_tiny | hold-sethy | — | 0.0 | 1.11 |
| probe_dinov2_base | hold-bangla | — | 0.0 | 0.95 |
| probe_dinov2_base | hold-daff | — | 0.0 | 0.96 |
| probe_dinov2_base | hold-dhan | — | 0.0 | 0.91 |
| probe_dinov2_base | hold-sethy | — | 0.0 | 1.05 |

Latency measured with torch 2.14.1+cu130 on 8 CPU threads, one photo at a time.

Runs: `20261022-082253-probe_clip_b16-probe-v7.hold-bangla.s1`, `20261022-082325-probe_clip_b16-probe-v7.hold-daff.s1`, `20261022-082218-probe_clip_b16-probe-v7.hold-dhan.s1`, `20261022-082421-probe_clip_b16-probe-v7.hold-sethy.s1`, `20261022-081924-probe_convnext_tiny-probe-v7.hold-bangla.s1`, `20261022-081952-probe_convnext_tiny-probe-v7.hold-daff.s1`, `20261022-081855-probe_convnext_tiny-probe-v7.hold-dhan.s1`, `20261022-082039-probe_convnext_tiny-probe-v7.hold-sethy.s1`, `20261022-081512-probe_dinov2_base-probe-v7.hold-bangla.s1`, `20261022-081549-probe_dinov2_base-probe-v7.hold-daff.s1`, `20261022-081430-probe_dinov2_base-probe-v7.hold-dhan.s1`, `20261022-081719-probe_dinov2_base-probe-v7.hold-sethy.s1`
