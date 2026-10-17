# Shift calibration `shift-v2`

Held-out photos pooled from 4 leave-one-source-out runs (9709 photos): pool7-hold-bangla, pool7-hold-dhan, pool7-hold-sethy, pool7-hold-daff.

**Temperature fitted on photos of unseen sources: 1.3925.** Pooled: accuracy 0.6412, mean confidence 0.6367, ECE 0.0401.

## Calibration of each held-out source

| Held-out source | T in-domain | ECE with it | T from the other sources | ECE with it | Accuracy | Mean confidence (in-domain T) |
|---|---|---|---|---|---|---|
| pool7-hold-bangla | 0.5658 | 0.2396 | 1.4682 | 0.061 | 0.6371 | 0.8756 |
| pool7-hold-dhan | 0.5694 | 0.6278 | 1.2874 | 0.3911 | 0.2853 | 0.9131 |
| pool7-hold-sethy | 0.5787 | 0.1678 | 1.5377 | 0.1023 | 0.6936 | 0.8611 |
| pool7-hold-daff | 0.5511 | 0.2705 | 1.3583 | 0.0471 | 0.6494 | 0.9191 |

## Is confidence a usable signal on an unseen source?

Error rate among the most confident share of the answers (with the temperature above). If confidence helped, the rate would rise with the share; a rate that starts high means the confident answers are not the correct ones.

| Held-out source | most confident 1% | 5% | 10% | 20% | 50% | all |
|---|---|---|---|---|---|---|
| pooled | 1% | 3% | 6% | 9% | 19% | 36% |
| pool7-hold-bangla | 0% | 3% | 5% | 7% | 19% | 36% |
| pool7-hold-dhan | 86% | 88% | 72% | 60% | 56% | 71% |
| pool7-hold-sethy | 0% | 0% | 2% | 4% | 12% | 31% |
| pool7-hold-daff | 14% | 10% | 10% | 13% | 22% | 35% |

## Thresholds for a target error rate among accepted photos

Chosen on the pooled held-out answers. `LOSO` = the pair chosen on the other two sources, then applied to the third (coverage / risk there). Out-of-scope = share of photos of diseases the model never saw that this pair still accepts.

| Target risk | Confidence | Margin | Coverage | Risk | Out-of-scope accepted | LOSO coverage / risk per source |
|---|---|---|---|---|---|---|
| 5% | 0.86 | 0.0 | 7.2% | 4.7% | 1.9% | pool7-hold-bangla: 4% / 4%; pool7-hold-dhan: 1% / 86%; pool7-hold-sethy: 2% / 0%; pool7-hold-daff: 18% / 13% |
| 10% | 0.77 | 0.0 | 26.4% | 9.7% | 14.6% | pool7-hold-bangla: 18% / 8%; pool7-hold-dhan: 16% / 65%; pool7-hold-sethy: 11% / 3%; pool7-hold-daff: 48% / 21% |
| 20% | 0.63 | 0.45 | 53.2% | 19.9% | 48.8% | pool7-hold-bangla: 46% / 18%; pool7-hold-dhan: 72% / 63%; pool7-hold-sethy: 35% / 6%; pool7-hold-daff: 68% / 26% |
| 30% | 0.44 | 0.15 | 82.3% | 29.9% | 78.0% | pool7-hold-bangla: 85% / 32%; pool7-hold-dhan: 94% / 70%; pool7-hold-sethy: 58% / 15%; pool7-hold-daff: 89% / 32% |

Runs: `20261017-153812-resnet50-loso-v5.hold-bangla.s1`, `20261017-163301-resnet50-loso-v5.hold-dhan.s1`, `20261017-182059-resnet50-loso-v5.hold-sethy.s1`, `20261017-191615-resnet50-loso-v5.hold-daff.s1`
