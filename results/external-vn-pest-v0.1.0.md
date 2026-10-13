# Model 0.1.0 on Vietnamese rice-pest photos

3,154 field photos from the Mekong Delta (FPT University Can Tho; labels checked by the Cuu Long Delta Rice Research Institute), ten insect-pest classes, no disease and no healthy leaf. They are out of scope for the five-class model, so this is a measurement of what it does with a Vietnamese photo that is not a diseased leaf, not of accuracy. Released model with the artifact's temperature (1.8672) and the deployed `policy-1`; command: `python -m training.external --run <run> --source zenodo-8418217-v1 --temperature 1.8672 --policy 0.60 0.20 --tag _shift`.

Reading: the policy lets 7% of them through, so a farmer who photographs a pest almost always gets a case that does not pass it (and every case is reviewed by a person anyway). The class the model names is a leaf disease or, less often, Healthy; mean confidence 0.42.
## External evaluation — 20261010-173138-resnet50-final-v1.pool.s2 on zenodo-8418217-v1

Rice Pest Dataset (FPT University Can Tho, Vietnam) (CC BY 4.0). Temperature 1.8672 and thresholds frozen on the source data.

This source has no photo of the five classes; only the out-of-scope section applies.
- near-duplicates of source photos (pHash ≤ 6): 0 of 3154

## Deployed policy

confidence >= 0.6, margin >= 0.2: accepts 7.1% of the out-of-scope photos.

## Photos of things the model has no class for

3154 photos (2572 counting one per near-copy group). Every answer is wrong by construction: the question is which wrong answer, and whether the policy lets it through.

| Folder | Photos | Called | Mean confidence | Accepted by the deployed policy |
|---|---|---|---|---|
| asiatic rice borer | 496 | BACTERIAL_LEAF_BLIGHT 44%, BROWN_SPOT 19% | 0.43 | 10% |
| brown plant hopper | 346 | LEAF_BLAST 29%, BROWN_SPOT 29% | 0.41 | 7% |
| paddy stem maggot | 89 | BROWN_SPOT 43%, LEAF_BLAST 25% | 0.40 | 6% |
| rice gall midge | 217 | BROWN_SPOT 41%, LEAF_BLAST 30% | 0.45 | 8% |
| rice leaf caterpillar | 153 | BACTERIAL_LEAF_BLIGHT 31%, BROWN_SPOT 24% | 0.42 | 8% |
| rice leaf roller | 716 | BACTERIAL_LEAF_BLIGHT 47%, LEAF_BLAST 18% | 0.41 | 5% |
| rice leafhopper | 244 | BROWN_SPOT 36%, LEAF_BLAST 23% | 0.41 | 7% |
| rice water weevil | 414 | LEAF_BLAST 47%, BROWN_SPOT 26% | 0.41 | 6% |
| small brown plant hopper | 243 | BROWN_SPOT 33%, BACTERIAL_LEAF_BLIGHT 30% | 0.41 | 5% |
| yellow rice borer | 236 | BACTERIAL_LEAF_BLIGHT 44%, SHEATH_BLIGHT 27% | 0.43 | 9% |
| **all** | 3154 | BACTERIAL_LEAF_BLIGHT 33%, BROWN_SPOT 24% | 0.42 | 7% |
