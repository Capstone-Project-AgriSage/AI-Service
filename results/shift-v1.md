# Shift calibration `shift-v1`

Held-out photos pooled from 3 leave-one-source-out runs (4343 photos): hold-hx6, hold-kx9, hold-sjk.

**Temperature fitted on photos of unseen sources: 1.8672.** Pooled: accuracy 0.4831, mean confidence 0.4559, ECE 0.129.

## Calibration of each held-out source

| Held-out source | T in-domain | ECE with it | T from the other sources | ECE with it | Accuracy | Mean confidence (in-domain T) |
|---|---|---|---|---|---|---|
| hold-hx6 | 0.3889 | 0.5955 | 1.1124 | 0.4434 | 0.3739 | 0.9695 |
| hold-kx9 | 0.4837 | 0.2528 | 2.194 | 0.1491 | 0.5588 | 0.8116 |
| hold-sjk | 0.5502 | 0.1664 | 2.3616 | 0.1728 | 0.5072 | 0.6736 |

## Is confidence a usable signal on an unseen source?

Error rate among the most confident share of the answers (with the temperature above). If confidence helped, the rate would rise with the share; a rate that starts high means the confident answers are not the correct ones.

| Held-out source | most confident 1% | 5% | 10% | 20% | 50% | all |
|---|---|---|---|---|---|---|
| pooled | 47% | 56% | 58% | 56% | 47% | 52% |
| hold-hx6 | 50% | 56% | 57% | 63% | 63% | 63% |
| hold-kx9 | 10% | 14% | 16% | 18% | 26% | 44% |
| hold-sjk | 32% | 23% | 24% | 30% | 41% | 49% |

## Thresholds for a target error rate among accepted photos

Chosen on the pooled held-out answers. `LOSO` = the pair chosen on the other two sources, then applied to the third (coverage / risk there). Out-of-scope = share of photos of diseases the model never saw that this pair still accepts.

| Target risk | Confidence | Margin | Coverage | Risk | Out-of-scope accepted | LOSO coverage / risk per source |
|---|---|---|---|---|---|---|
| 5% | not reachable | | | | | |
| 10% | not reachable | | | | | |
| 20% | not reachable | | | | | |
| 30% | not reachable | | | | | |

Runs: `20261010-154351-resnet50-loso-v2.hold-hx6.s1`, `20261010-160527-resnet50-loso-v2.hold-kx9.s1`, `20261010-161959-resnet50-loso-v2.hold-sjk.s1`
