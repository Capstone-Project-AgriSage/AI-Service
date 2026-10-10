<!-- Baseline MobileNetV2 (one seed, trained on the Mendeley hx6f852hw4 split v1 only) on two external datasets. -->
# External evaluation — 20261010-110347-mobilenet_v2-baseline on mendeley-kx9rx8p2mz-v1

RiceLeafBD: A Real-Field Image Dataset for Rice Leaf Disease Detection and Classification in Bangladesh (CC BY 4.0). Temperature 1.3962 and thresholds frozen on the source data.

- 1004 in-scope photos; classes present: BACTERIAL_LEAF_BLIGHT, BROWN_SPOT, HEALTHY
- accuracy **0.4851**, macro F1 over present classes **0.5701**, ECE 0.1979, mean confidence 0.682
- near-duplicates of source photos (pHash ≤ 6): 0 of 1514

| Class | Precision | Recall | F1 | Photos |
|---|---|---|---|---|
| BACTERIAL_LEAF_BLIGHT | 0.667 | 0.035 | 0.067 | 400 |
| BROWN_SPOT | 0.909 | 0.685 | 0.781 | 352 |
| HEALTHY | 0.811 | 0.921 | 0.863 | 252 |

Confusion matrix (rows = true, columns = predicted, class order of the model):

```
   0    0    0    0    0
  31   14   20  289   46
  36    6  241   61    8
   0    0    0    0    0
   0    1    4   15  232
```

## Frozen reject policies

| Policy | Target coverage | min_confidence | min_margin | Source test cov. / risk | External cov. / risk | Source out-of-scope accepted | External out-of-scope accepted |
|---|---|---|---|---|---|---|---|
| B1 | 50% | 0.9546 | 0.0 | 47.2% / 2.4% | 10.1% / 13.9% | 11% | 1% |
| B2 | 50% | 0.95 | 0.6 | 47.7% / 2.4% | 10.5% / 13.3% | 11% | 1% |
| B1 | 60% | 0.9216 | 0.0 | 56.8% / 3.0% | 17.1% / 18.0% | 15% | 2% |
| B2 | 60% | 0.91 | 0.6 | 60.8% / 2.8% | 20.5% / 20.9% | 17% | 2% |
| B1 | 70% | 0.8468 | 0.0 | 73.9% / 3.9% | 29.9% / 24.3% | 26% | 6% |
| B2 | 70% | 0.82 | 0.6 | 75.6% / 3.8% | 35.1% / 26.4% | 29% | 7% |
| B1 | 80% | 0.706 | 0.0 | 83.5% / 4.1% | 49.2% / 33.0% | 44% | 20% |
| B2 | 80% | 0.71 | 0.45 | 83.5% / 4.1% | 48.9% / 32.8% | 44% | 19% |
| B1 | 90% | 0.5615 | 0.0 | 91.5% / 5.0% | 65.3% / 38.1% | 64% | 44% |
| B2 | 90% | 0.0 | 0.3 | 88.6% / 4.5% | 66.4% / 39.6% | 67% | 48% |

# External evaluation — 20261010-110347-mobilenet_v2-baseline on mendeley-sjkptpgv79-v1

RiceLeafBD: A Field-Collected Rice Leaf Disease Dataset from Bangladesh (Dhaka) (CC BY 4.0). Temperature 1.3962 and thresholds frozen on the source data.

- 2168 in-scope photos; classes present: LEAF_BLAST, SHEATH_BLIGHT, HEALTHY
- accuracy **0.5803**, macro F1 over present classes **0.4867**, ECE 0.0413, mean confidence 0.587
- near-duplicates of source photos (pHash ≤ 6): 0 of 3128

| Class | Precision | Recall | F1 | Photos |
|---|---|---|---|---|
| LEAF_BLAST | 0.494 | 0.056 | 0.100 | 718 |
| SHEATH_BLIGHT | 0.573 | 0.703 | 0.631 | 626 |
| HEALTHY | 0.593 | 0.944 | 0.729 | 824 |

Confusion matrix (rows = true, columns = predicted, class order of the model):

```
  40    0    0  292  386
   0    0    0    0    0
   0    0    0    0    0
  31    0    8  440  147
  10    0    0   36  778
```

## Frozen reject policies

| Policy | Target coverage | min_confidence | min_margin | Source test cov. / risk | External cov. / risk | Source out-of-scope accepted | External out-of-scope accepted |
|---|---|---|---|---|---|---|---|
| B1 | 50% | 0.9546 | 0.0 | 47.2% / 2.4% | 0.5% / 0.0% | 11% | 0% |
| B2 | 50% | 0.95 | 0.6 | 47.7% / 2.4% | 0.7% / 0.0% | 11% | 0% |
| B1 | 60% | 0.9216 | 0.0 | 56.8% / 3.0% | 1.5% / 0.0% | 15% | 0% |
| B2 | 60% | 0.91 | 0.6 | 60.8% / 2.8% | 2.0% / 0.0% | 17% | 0% |
| B1 | 70% | 0.8468 | 0.0 | 73.9% / 3.9% | 6.7% / 0.7% | 26% | 2% |
| B2 | 70% | 0.82 | 0.6 | 75.6% / 3.8% | 9.6% / 1.9% | 29% | 4% |
| B1 | 80% | 0.706 | 0.0 | 83.5% / 4.1% | 23.3% / 13.1% | 44% | 12% |
| B2 | 80% | 0.71 | 0.45 | 83.5% / 4.1% | 23.0% / 12.8% | 44% | 12% |
| B1 | 90% | 0.5615 | 0.0 | 91.5% / 5.0% | 52.7% / 25.7% | 64% | 32% |
| B2 | 90% | 0.0 | 0.3 | 88.6% / 4.5% | 59.0% / 27.5% | 67% | 40% |
