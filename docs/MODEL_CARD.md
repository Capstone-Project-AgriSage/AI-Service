# Model card: AgriSage dragon-fruit stem classifier v0.2.0 (3 classes, 3-model ensemble)

**What it does.** Looks at one photo of a dragon-fruit (thanh long) stem and answers one of `HEALTHY`, `DRAGONFRUIT_STEM_CANKER` (đốm nâu / loét thân) or `DRAGONFRUIT_ANTHRACNOSE` (thán thư), with a probability for each.
**Model.** Three ViT-B/16 networks (`vit_base_patch16_224.augreg_in21k_ft_in1k`), same recipe, seeds 0, 1, 2. The service answers with the **mean of their softmax outputs**. Recipe (same as 0.1.0, one more class): 6 epochs, lr 3e-5, AdamW, class-weighted cross-entropy, flip/rot90/random-crop, no colour jitter, direct resize to 224×224, mean = std = 0.5.
**Training data.** 2,167 images from three public datasets (Mendeley v3brsrm2f7 = "01"; Roboflow rf_resnet50 = "04"; DF-MOD Mendeley kpsywfwkrf = "10") after removing images with conflicting labels: 1,262 healthy, 672 stem canker, 233 anthracnose. **Anthracnose exists only in dataset 01 (66 images) and dataset 04 (167 images);** dataset 10 has none. Paper and code: github.com/Thien050624/dragonfruit-stem-crossdataset, doi:10.5281/zenodo.24560043.

## How it was measured
The delivered models are trained on all three datasets, so they have **no held-out score**. The numbers below come from ensembles of the same recipe trained on two datasets and tested on the third (leave-one-dataset-out; each tested image is answered by the mean of 3 seeds). Anthracnose can be measured only when 01 or 04 is held out, and then it is learned from the other one alone (167 images when 01 is held out, **66 images** when 04 is held out).

| Held-out | Images (healthy / stem canker / anthracnose) | Healthy recall / precision | Stem canker recall / precision | Anthracnose recall / precision | Macro-F1 |
|---|---|---|---|---|---|
| 01 | 126 / 26 / 66 | 1.00 / 1.00 | 1.00 / 0.70 | **0.83 / 1.00** | 0.91 |
| 04 | 209 / 528 / 167 | 0.85 / 0.84 | 0.85 / 0.84 | **0.50 / 0.53** | 0.74 |
| 10 | 927 / 118 / 0 | 0.995 / 1.00 | 0.975 / 0.96 | not present | 0.98 |

Confusion matrices (rows = truth, columns = answer: healthy / stem canker / anthracnose):

| Held-out 01 | | | | Held-out 04 | | | | Held-out 10 | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| healthy | 126 | 0 | 0 | healthy | 178 | 17 | 14 | healthy | 922 | 5 | 0 |
| stem canker | 0 | 26 | 0 | stem canker | 20 | 449 | 59 | stem canker | 1 | 115 | 2 |
| anthracnose | 0 | 11 | 55 | anthracnose | 14 | 70 | 83 | anthracnose | 0 | 0 | 0 |

### Compared with 0.1.0 (2 classes) and with a single 3-class model
| | 0.1.0 | single 3-class model (mean of 3 seeds) | **0.2.0 ensemble** |
|---|---|---|---|
| Anthracnose answered stem canker, dataset 01 | 66 of 66 | 10.7 of 66 | **11 of 66** |
| Anthracnose answered stem canker, dataset 04 | 149 of 167 | 76.3 of 167 | **70 of 167 (42%)** |
| Anthracnose recall, dataset 01 / 04 | none (no such class) | 0.84 / 0.45 | **0.83 / 0.50** |
| Healthy vs stem-canker AUROC, dataset 01 / 04 / 10 | 1.00 / 0.983 / 0.999 (mean of seeds) | 1.00 / 0.978 / 0.999 | **1.00 / 0.983 / 0.999** |
| Wrong among answered at confidence 0.8, dataset 04 | not measured the same way | 17.2% | **10.7%** (but only 67% of images answered) |

Read the first row with care. 0.1.0 was measured with its final model (which had seen healthy and stem-canker images of the same source), while 0.2.0 is measured with the whole source held out, so the 0.2.0 test is harder and the real gain is, if anything, larger than shown. The two are not the same experiment.
**The new cost.** With 3 classes, other images can now be answered "anthracnose": in dataset 04, 6.7% of healthy and 11.2% of stem-canker images; in dataset 10, 1.7% of stem-canker images (2 of 118). A farmer shown anthracnose for a stem-canker case would see the anthracnose treatments.

## Confidence threshold
`docs/threshold_table_lodo_3class_ensemble.csv` has every confidence and margin combination. With three classes, confidence ≥ 0.7 already means p1 − p2 ≥ 0.4, so a margin below 0.4 changes nothing: use `minimumMargin = null`.

| minimumConfidence | Answered (01 / 04 / 10) | Wrong among answered (01 / 04 / 10) |
|---|---|---|
| 0.7 | 96.8% / 75.9% / 98.5% | 4.3% / 13.4% / 0.2% |
| **0.8 (suggested)** | 92.2% / 67.3% / 97.6% | 2.0% / 10.7% / 0.2% |
| 0.9 | 89.0% / 58.1% / 95.1% | 1.5% / 8.6% / 0.1% |

Dataset 04 stays high because of the anthracnose/stem-canker confusion; a higher threshold removes confident errors by sending more images to "uncertain", but does not make anthracnose detection from a new source reliable. The threshold is the team's decision; re-choose it on real labelled photos.
**Calibration.** Not applied (tempering helped on dataset 01 only).

## What it cannot do (read before relying on it)
- **Anthracnose from a new source is detected only about half the time** (recall 0.50 when dataset 04 is held out), and 42% of those images are answered stem canker. The delivered models have seen all 233 anthracnose images from both sources, so they may do better on new photos, but that cannot be measured with these data. Do not assume it.
- Only these three classes. No "other disease" and no "not a dragon-fruit stem" class.
- Not tested: leaf, fruit or whole-plant photos, random objects, photos from the product's users, other dragon-fruit diseases. A plain green synthetic image was answered HEALTHY with confidence 0.78.

## Use
Advisory only. Do not show probabilities to farmers; do not let the model choose products. Follow the backend's `DiagnosisResultPolicy`.

## Provenance and cost
Weights (343,266,403 bytes each), sha256: `s0` 621b8108e0e786e8e9c924c71885c43cfde6df948bc8b898ea76c91664dd6483, `s1` 29a3ec1e507b644825a7ffee17de484e9d99d1a824f80a506ac2d40e6c24e4b2, `s2` e52d60509a36c9c04d66fedaef38ff861e802827cf7124fcebab95407c679301. Each is checked at start-up.
CPU cost, 2-core cloud container, 640×480 JPEG: median 643 ms per image (about 3× a single model, 216 ms), peak memory about 2 GB. On the team's laptop in Docker, 0.1.0 took about 420 ms, so expect roughly 1.2 s for the ensemble; the backend waits up to 15 s.
