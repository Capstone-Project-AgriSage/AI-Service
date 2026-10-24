# Audit — Dhan-Shomadhan: A Dataset of Rice Leaf Disease Classification for Bangladeshi Local Rice

- Source: https://data.mendeley.com/datasets/znsxdctwtt/1 (CC BY 4.0)
- Citation: Hossain, M. F.; Abujar, S.; Noori, S. R. H.; Hossain, S. A. (2021). Dhan-Shomadhan, Mendeley Data, V1. doi:10.17632/znsxdctwtt.1 (arXiv:2309.07515)
- Role: external evaluation set, never trained on or tuned on; near-copy distance ≤ 6 (64-bit pHash)
- Photos read: 1106; unreadable: 0; outside known class folders: 0
- Exact copies (same bytes, beyond the first): 0; near-copy pairs: 47; groups dropped for mixed labels: 11
- Groups after merging copies: 1069 (a group never spans two splits)

## Photos per source class

| Source folder | Maps to | Photos |
|---|---|---|
| Brown Spot | BROWN_SPOT | 90 |
| Browon Spot | BROWN_SPOT | 49 |
| Leaf Scaled | OUT_OF_SCOPE | 217 |
| Rice Blast | LEAF_BLAST | 272 |
| Rice Tungro | OUT_OF_SCOPE | 119 |
| Rice Turgro | OUT_OF_SCOPE | 76 |
| Shath Blight | SHEATH_BLIGHT | 219 |
| Sheath Blight | SHEATH_BLIGHT | 64 |

## Photos per class and split

| Class | external | ood | excluded |
|---|---|---|---|
| LEAF_BLAST | 258 | 0 | 14 |
| BACTERIAL_LEAF_BLIGHT | 0 | 0 | 0 |
| BROWN_SPOT | 136 | 0 | 3 |
| SHEATH_BLIGHT | 275 | 0 | 8 |
| HEALTHY | 0 | 0 | 0 |
| OUT_OF_SCOPE | 0 | 404 | 8 |

## Image sizes

- width: min 1536, median 1952, max 4160
- height: min 1952, median 4160, max 4160

## Dropped: copies of one photo filed under different classes

| Group | Photo | Folder |
|---|---|---|
| 353 | Dhan-Shomadhan/White Background/Brown Spot/bs_wb_27.jpg | Brown Spot |
| 353 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_28.jpg | Rice Blast |
| 353 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_41.jpg | Rice Blast |
| 395 | Dhan-Shomadhan/White Background/Brown Spot/bs_wb_65.jpg | Brown Spot |
| 395 | Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_100.jpg | Leaf Scaled |
| 395 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_103.jpg | Rice Blast |
| 395 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_113.jpg | Rice Blast |
| 395 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_122.jpg | Rice Blast |
| 395 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_128.jpg | Rice Blast |
| 395 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_147.jpg | Rice Blast |
| 409 | Dhan-Shomadhan/White Background/Brown Spot/bs_wb_78.jpg | Brown Spot |
| 409 | Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_122.jpg | Leaf Scaled |
| 463 | Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_137.jpg | Leaf Scaled |
| 463 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_194.jpg | Rice Blast |
| 522 | Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_62.jpg | Leaf Scaled |
| 522 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_63.jpg | Rice Blast |
| 524 | Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_64.jpg | Leaf Scaled |
| 524 | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_44.jpg | Shath Blight |
| 524 | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_54.jpg | Shath Blight |
| 524 | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_55.jpg | Shath Blight |
| 524 | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_71.jpg | Shath Blight |
| 639 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_171.jpg | Rice Blast |
| 639 | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_196.jpg | Shath Blight |
| 658 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_189.jpg | Rice Blast |
| 658 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_197.jpg | Rice Blast |
| 658 | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_209.jpg | Shath Blight |
| 663 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_193.jpg | Rice Blast |
| 663 | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_56.jpg | Rice Tungro |
| 663 | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_82.jpg | Rice Tungro |
| 718 | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_7.jpg | Rice Blast |
| 718 | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_74.jpg | Shath Blight |
| 837 | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_78.jpg | Rice Tungro |
| 837 | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_89.jpg | Shath Blight |

## Near-copy pairs (look at a few by eye)

| Photo A | Photo B | Distance |
|---|---|---|
| Dhan-Shomadhan/Field Background/Rice Turgro/rtf_17.jpg | Dhan-Shomadhan/Field Background/Rice Turgro/rtf_18.jpg | 2 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_103.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_122.jpg | 2 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_113.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_122.jpg | 2 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_122.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_128.jpg | 2 |
| Dhan-Shomadhan/Field Background/Rice Blast/rbf_21.jpg | Dhan-Shomadhan/Field Background/Rice Blast/rbf_22.jpg | 4 |
| Dhan-Shomadhan/White Background/Brown Spot/bs_wb_65.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_122.jpg | 4 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_60.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_71.jpg | 4 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_103.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_113.jpg | 4 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_103.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_128.jpg | 4 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_113.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_128.jpg | 4 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_113.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_147.jpg | 4 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_122.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_147.jpg | 4 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_128.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_147.jpg | 4 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_7.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_74.jpg | 4 |
| Dhan-Shomadhan/Field Background/Rice Turgro/rtf_32.jpg | Dhan-Shomadhan/Field Background/Rice Turgro/rtf_33.jpg | 6 |
| Dhan-Shomadhan/Field Background/Rice Turgro/rtf_5.jpg | Dhan-Shomadhan/Field Background/Rice Turgro/rtf_6.jpg | 6 |
| Dhan-Shomadhan/White Background/Brown Spot/bs_wb_27.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_28.jpg | 6 |
| Dhan-Shomadhan/White Background/Brown Spot/bs_wb_27.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_41.jpg | 6 |
| Dhan-Shomadhan/White Background/Brown Spot/bs_wb_65.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_103.jpg | 6 |
| Dhan-Shomadhan/White Background/Brown Spot/bs_wb_65.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_113.jpg | 6 |
| Dhan-Shomadhan/White Background/Brown Spot/bs_wb_65.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_128.jpg | 6 |
| Dhan-Shomadhan/White Background/Brown Spot/bs_wb_78.jpg | Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_122.jpg | 6 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_100.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_113.jpg | 6 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_118.jpg | Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_120.jpg | 6 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_137.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_194.jpg | 6 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_44.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_64.jpg | 6 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_59.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_69.jpg | 6 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_60.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_42.jpg | 6 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_62.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_63.jpg | 6 |
| Dhan-Shomadhan/White Background/Leaf Scaled/ls_wb_64.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_71.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_103.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_147.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_171.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_196.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_189.jpg | Dhan-Shomadhan/White Background/Rice Blast/rb_wb_197.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_189.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_209.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Blast/rb_wb_193.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_82.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_40.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_41.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_46.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_55.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_46.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_71.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_51.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_58.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_56.jpg | Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_82.jpg | 6 |
| Dhan-Shomadhan/White Background/Rice Tungro/rt_wb_78.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_89.jpg | 6 |
| Dhan-Shomadhan/White Background/Shath Blight/sb_wb_116.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_121.jpg | 6 |
| Dhan-Shomadhan/White Background/Shath Blight/sb_wb_44.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_55.jpg | 6 |
| Dhan-Shomadhan/White Background/Shath Blight/sb_wb_44.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_71.jpg | 6 |
| Dhan-Shomadhan/White Background/Shath Blight/sb_wb_49.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_59.jpg | 6 |
| Dhan-Shomadhan/White Background/Shath Blight/sb_wb_54.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_55.jpg | 6 |
| Dhan-Shomadhan/White Background/Shath Blight/sb_wb_55.jpg | Dhan-Shomadhan/White Background/Shath Blight/sb_wb_71.jpg | 6 |
