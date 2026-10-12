# Model 0.1.0 on two sources it never saw

The released model (`final-v1.pool.s2`, trained on hx6f852hw4, kx9rx8p2mz and sjkptpgv79) with the temperature of the exported artifact (1.8672) and the deployed `policy-1` (confidence >= 0.60, margin >= 0.20). Neither source was used for training or tuning. Produced by `python -m training.external --run <run> --source <key> --temperature 1.8672 --policy 0.60 0.20 --tag _shift`.

Read with care: the Sambalpur set is 300x300 crops of a few hundred photographs (1,591 independent groups out of 4,534 photos, one photo per group is reported too), and the Daffodil set has 40 groups of copies filed under different classes (dropped) and 119 unreadable files, so its labels are the least certain of the five sources.

## External evaluation — 20261010-173138-resnet50-final-v1.pool.s2 on mendeley-fwcj7stb8r-v2

Rice Leaf Disease Image Samples (Sambalpur University, India) (CC BY 4.0). Temperature 1.8672 and thresholds frozen on the source data.

- 4534 in-scope photos; classes present: LEAF_BLAST, BACTERIAL_LEAF_BLIGHT, BROWN_SPOT
- accuracy **0.6339**, macro F1 over present classes **0.5687**, ECE 0.1812, mean confidence 0.538
- counting one photo per near-copy group (1591 groups): accuracy **0.6512**, macro F1 0.5757
- near-duplicates of source photos (pHash ≤ 6): 0 of 5842

| Class | Precision | Recall | F1 | Photos |
|---|---|---|---|---|
| LEAF_BLAST | 0.722 | 0.045 | 0.085 | 1440 |
| BACTERIAL_LEAF_BLIGHT | 0.678 | 0.928 | 0.784 | 1494 |
| BROWN_SPOT | 0.791 | 0.889 | 0.837 | 1600 |

Confusion matrix (rows = true, columns = predicted, class order of the model):

```
  65  582  318  475    0
  10 1386   58   24   16
  15   75 1423    3   84
   0    0    0    0    0
   0    0    0    0    0
```

## Deployed policy

confidence >= 0.6, margin >= 0.2: accepts 41.8% of the photos, 6.3% of those are wrong; accepts 18.0% of the out-of-scope photos.

## Frozen reject policies

| Policy | Target coverage | min_confidence | min_margin | Source test cov. / risk | External cov. / risk | Source out-of-scope accepted | External out-of-scope accepted |
|---|---|---|---|---|---|---|---|
| B1 | 50% | 0.9966 | 0.0 | 55.2% / 0.3% | 0.0% / 0.0% | 14% | 0% |
| B1 | 60% | 0.9957 | 0.0 | 66.5% / 0.2% | 0.0% / 0.0% | 17% | 0% |
| B1 | 70% | 0.9947 | 0.0 | 72.6% / 0.2% | 0.0% / 0.0% | 20% | 0% |
| B1 | 80% | 0.9929 | 0.0 | 81.7% / 0.2% | 0.0% / 0.0% | 24% | 0% |
| B1 | 90% | 0.9869 | 0.0 | 91.9% / 0.2% | 0.0% / 0.0% | 33% | 0% |
| B2 | 90% | 0.98 | 0.6 | 93.3% / 0.3% | 0.0% / 0.0% | 38% | 0% |

## External evaluation — 20261010-173138-resnet50-final-v1.pool.s2 on mendeley-g7tcwvshff-v1

Rice Leaf and Crop Disease Detection Dataset (Daffodil International University) (CC BY 4.0). Temperature 1.8672 and thresholds frozen on the source data.

- 1413 in-scope photos; classes present: LEAF_BLAST, BACTERIAL_LEAF_BLIGHT, HEALTHY
- accuracy **0.6242**, macro F1 over present classes **0.4129**, ECE 0.0834, mean confidence 0.543
- counting one photo per near-copy group (1155 groups): accuracy **0.5671**, macro F1 0.3957
- near-duplicates of source photos (pHash ≤ 6): 0 of 1644

| Class | Precision | Recall | F1 | Photos |
|---|---|---|---|---|
| LEAF_BLAST | 0.689 | 0.323 | 0.440 | 582 |
| BACTERIAL_LEAF_BLIGHT | 0.000 | 0.000 | 0.000 | 137 |
| HEALTHY | 0.665 | 1.000 | 0.799 | 694 |

Confusion matrix (rows = true, columns = predicted, class order of the model):

```
 188    0   39   55  300
  85    0    0    3   49
   0    0    0    0    0
   0    0    0    0    0
   0    0    0    0  694
```

## Deployed policy

confidence >= 0.6, margin >= 0.2: accepts 33.7% of the photos, 20.8% of those are wrong; accepts 16.0% of the out-of-scope photos.

## Frozen reject policies

| Policy | Target coverage | min_confidence | min_margin | Source test cov. / risk | External cov. / risk | Source out-of-scope accepted | External out-of-scope accepted |
|---|---|---|---|---|---|---|---|
| B1 | 50% | 0.9966 | 0.0 | 55.2% / 0.3% | 0.0% / 0.0% | 14% | 0% |
| B1 | 60% | 0.9957 | 0.0 | 66.5% / 0.2% | 0.0% / 0.0% | 17% | 0% |
| B1 | 70% | 0.9947 | 0.0 | 72.6% / 0.2% | 0.0% / 0.0% | 20% | 0% |
| B1 | 80% | 0.9929 | 0.0 | 81.7% / 0.2% | 0.0% / 0.0% | 24% | 0% |
| B1 | 90% | 0.9869 | 0.0 | 91.9% / 0.2% | 0.0% / 0.0% | 33% | 0% |
| B2 | 90% | 0.98 | 0.6 | 93.3% / 0.3% | 0.0% / 0.0% | 38% | 0% |

