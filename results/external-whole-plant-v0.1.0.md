# Model 0.1.0 on whole-plant field photos labelled Rice Blast

Mendeley z4hx2v3ywc v2: 242 phone photos from one field on one day (March 2023), each stored twice in the archive (484 files, 223 near-copy groups), all labelled Rice Blast. Looking at them, they are tufts of plants standing in water seen from above, with no lesion legible at the model's 224 px input: not the leaf close-ups the model was trained on. The model named Healthy for 76% of them and Leaf Blast for 4.5%; the deployed policy accepted 7.8%, all of them wrong.

This is not a Leaf Blast recall (the lesions are not visible in these photos), it is what happens when a farmer photographs a plant from a distance. Two consequences for the product: the capture screen has to ask for a close-up of one leaf (it does), and an answer of Healthy on a photo like this is not evidence of health, which is one more reason every case goes to a person.
## External evaluation — 20261010-173138-resnet50-final-v1.pool.s2 on mendeley-z4hx2v3ywc-v2

Rice Leaf Disease Dataset (Rice Blast, phone photos in a field) (CC BY 4.0). Temperature 1.8672 and thresholds frozen on the source data.

- 484 in-scope photos; classes present: LEAF_BLAST
- accuracy **0.0455**, macro F1 over present classes **0.0870**, ECE 0.3704, mean confidence 0.416
- counting one photo per near-copy group (223 groups): accuracy **0.0448**, macro F1 0.0858
- near-duplicates of source photos (pHash ≤ 6): 0 of 484

| Class | Precision | Recall | F1 | Photos |
|---|---|---|---|---|
| LEAF_BLAST | 1.000 | 0.045 | 0.087 | 484 |

Confusion matrix (rows = true, columns = predicted, class order of the model):

```
  22   54   28   10  370
   0    0    0    0    0
   0    0    0    0    0
   0    0    0    0    0
   0    0    0    0    0
```

## Deployed policy

confidence >= 0.6, margin >= 0.2: accepts 7.8% of the photos, 100.0% of those are wrong; accepts 0.0% of the out-of-scope photos.

## Frozen reject policies

| Policy | Target coverage | min_confidence | min_margin | Source test cov. / risk | External cov. / risk | Source out-of-scope accepted | External out-of-scope accepted |
|---|---|---|---|---|---|---|---|
| B1 | 50% | 0.9966 | 0.0 | 55.2% / 0.3% | 0.0% / 0.0% | 14% | 0% |
| B1 | 60% | 0.9957 | 0.0 | 66.5% / 0.2% | 0.0% / 0.0% | 17% | 0% |
| B1 | 70% | 0.9947 | 0.0 | 72.6% / 0.2% | 0.0% / 0.0% | 20% | 0% |
| B1 | 80% | 0.9929 | 0.0 | 81.7% / 0.2% | 0.0% / 0.0% | 24% | 0% |
| B1 | 90% | 0.9869 | 0.0 | 91.9% / 0.2% | 0.0% / 0.0% | 33% | 0% |
| B2 | 90% | 0.98 | 0.6 | 93.3% / 0.3% | 0.0% / 0.0% | 38% | 0% |
