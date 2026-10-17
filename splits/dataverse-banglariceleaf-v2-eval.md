# Audit — BanglaRiceLeaf: A Benchmark Dataset for Automated Rice Leaf Disease Detection and Health Classification

- Source: https://doi.org/10.7910/DVN/XAOBYW (CC0 1.0)
- Citation: Mahi, A. B. S.; Datta, A.; Chowdhury, S. U.; Mowla, T. J.; Helaly, T.; Ansari, T. H.; Begum, N. (2026). BanglaRiceLeaf, Harvard Dataverse, V2. doi:10.7910/DVN/XAOBYW
- Role: external evaluation set, never trained on or tuned on; near-copy distance ≤ 6 (64-bit pHash)
- Photos read: 4152; unreadable: 0; outside known class folders: 0
- Exact copies (same bytes, beyond the first): 106; near-copy pairs: 102; groups dropped for mixed labels: 0
- Groups after merging copies: 3952 (a group never spans two splits)

## Photos per source class

| Source folder | Maps to | Photos |
|---|---|---|
| Bacterial Leaf Blight (BLB) | BACTERIAL_LEAF_BLIGHT | 1093 |
| Bacterial Leaf Streak (BLS) | OUT_OF_SCOPE | 1055 |
| Healthy Leaf | HEALTHY | 500 |
| Leaf Blast | LEAF_BLAST | 1086 |
| Sheath Blight | SHEATH_BLIGHT | 418 |

## Photos per class and split

| Class | external | ood | excluded |
|---|---|---|---|
| LEAF_BLAST | 1086 | 0 | 0 |
| BACTERIAL_LEAF_BLIGHT | 1093 | 0 | 0 |
| BROWN_SPOT | 0 | 0 | 0 |
| SHEATH_BLIGHT | 418 | 0 | 0 |
| HEALTHY | 500 | 0 | 0 |
| OUT_OF_SCOPE | 0 | 1055 | 0 |

## Image sizes

- width: min 640, median 640, max 640
- height: min 480, median 480, max 480

## Near-copy pairs (look at a few by eye)

| Photo A | Photo B | Distance |
|---|---|---|
| Healthy Leaf/Healthy_0233.jpg | Healthy Leaf/Healthy_0237.jpg | 0 |
| Healthy Leaf/Healthy_0260.jpg | Healthy Leaf/Healthy_0325.jpg | 0 |
| Healthy Leaf/Healthy_0369.jpg | Healthy Leaf/Healthy_0374.jpg | 0 |
| Healthy Leaf/Healthy_0399.jpg | Healthy Leaf/Healthy_0403.jpg | 0 |
| Bacterial Leaf Blight (BLB)/BLB_0316.jpg | Bacterial Leaf Blight (BLB)/BLB_0317.jpg | 2 |
| Healthy Leaf/Healthy_0203.jpg | Healthy Leaf/Healthy_0208.jpg | 2 |
| Healthy Leaf/Healthy_0225.jpg | Healthy Leaf/Healthy_0226.jpg | 2 |
| Healthy Leaf/Healthy_0234.jpg | Healthy Leaf/Healthy_0462.jpg | 2 |
| Healthy Leaf/Healthy_0260.jpg | Healthy Leaf/Healthy_0323.jpg | 2 |
| Healthy Leaf/Healthy_0284.jpg | Healthy Leaf/Healthy_0327.jpg | 2 |
| Healthy Leaf/Healthy_0286.jpg | Healthy Leaf/Healthy_0288.jpg | 2 |
| Healthy Leaf/Healthy_0323.jpg | Healthy Leaf/Healthy_0325.jpg | 2 |
| Healthy Leaf/Healthy_0334.jpg | Healthy Leaf/Healthy_0339.jpg | 2 |
| Healthy Leaf/Healthy_0355.jpg | Healthy Leaf/Healthy_0359.jpg | 2 |
| Healthy Leaf/Healthy_0357.jpg | Healthy Leaf/Healthy_0460.jpg | 2 |
| Healthy Leaf/Healthy_0375.jpg | Healthy Leaf/Healthy_0381.jpg | 2 |
| Healthy Leaf/Healthy_0379.jpg | Healthy Leaf/Healthy_0401.jpg | 2 |
| Healthy Leaf/Healthy_0391.jpg | Healthy Leaf/Healthy_0392.jpg | 2 |
| Healthy Leaf/Healthy_0470.jpg | Healthy Leaf/Healthy_0475.jpg | 2 |
| Healthy Leaf/Healthy_0488.jpg | Healthy Leaf/Healthy_0492.jpg | 2 |
| Leaf Blast/LB_0170.jpg | Leaf Blast/LB_0171.jpg | 2 |
| Leaf Blast/LB_0278.jpg | Leaf Blast/LB_0279.jpg | 2 |
| Bacterial Leaf Blight (BLB)/BLB_0096.jpg | Bacterial Leaf Blight (BLB)/BLB_0097.jpg | 4 |
| Bacterial Leaf Blight (BLB)/BLB_0153.jpg | Bacterial Leaf Blight (BLB)/BLB_0154.jpg | 4 |
| Bacterial Leaf Blight (BLB)/BLB_0189.jpg | Bacterial Leaf Blight (BLB)/BLB_0190.jpg | 4 |
| Bacterial Leaf Blight (BLB)/BLB_0746.jpg | Bacterial Leaf Blight (BLB)/BLB_0747.jpg | 4 |
| Bacterial Leaf Streak (BLS)/BLS_0042.jpg | Bacterial Leaf Streak (BLS)/BLS_0043.jpg | 4 |
| Bacterial Leaf Streak (BLS)/BLS_0100.jpg | Bacterial Leaf Streak (BLS)/BLS_0101.jpg | 4 |
| Bacterial Leaf Streak (BLS)/BLS_0345.jpg | Bacterial Leaf Streak (BLS)/BLS_0346.jpg | 4 |
| Healthy Leaf/Healthy_0209.jpg | Healthy Leaf/Healthy_0214.jpg | 4 |
| Healthy Leaf/Healthy_0214.jpg | Healthy Leaf/Healthy_0215.jpg | 4 |
| Healthy Leaf/Healthy_0222.jpg | Healthy Leaf/Healthy_0357.jpg | 4 |
| Healthy Leaf/Healthy_0234.jpg | Healthy Leaf/Healthy_0430.jpg | 4 |
| Healthy Leaf/Healthy_0256.jpg | Healthy Leaf/Healthy_0258.jpg | 4 |
| Healthy Leaf/Healthy_0262.jpg | Healthy Leaf/Healthy_0422.jpg | 4 |
| Healthy Leaf/Healthy_0276.jpg | Healthy Leaf/Healthy_0277.jpg | 4 |
| Healthy Leaf/Healthy_0296.jpg | Healthy Leaf/Healthy_0400.jpg | 4 |
| Healthy Leaf/Healthy_0312.jpg | Healthy Leaf/Healthy_0458.jpg | 4 |
| Healthy Leaf/Healthy_0326.jpg | Healthy Leaf/Healthy_0364.jpg | 4 |
| Healthy Leaf/Healthy_0336.jpg | Healthy Leaf/Healthy_0341.jpg | 4 |
| Healthy Leaf/Healthy_0337.jpg | Healthy Leaf/Healthy_0342.jpg | 4 |
| Healthy Leaf/Healthy_0338.jpg | Healthy Leaf/Healthy_0342.jpg | 4 |
| Healthy Leaf/Healthy_0375.jpg | Healthy Leaf/Healthy_0380.jpg | 4 |
| Healthy Leaf/Healthy_0420.jpg | Healthy Leaf/Healthy_0421.jpg | 4 |
| Healthy Leaf/Healthy_0430.jpg | Healthy Leaf/Healthy_0462.jpg | 4 |
| Healthy Leaf/Healthy_0446.jpg | Healthy Leaf/Healthy_0457.jpg | 4 |
| Healthy Leaf/Healthy_0459.jpg | Healthy Leaf/Healthy_0497.jpg | 4 |
| Healthy Leaf/Healthy_0467.jpg | Healthy Leaf/Healthy_0472.jpg | 4 |
| Healthy Leaf/Healthy_0471.jpg | Healthy Leaf/Healthy_0475.jpg | 4 |
| Leaf Blast/LB_0036.jpg | Leaf Blast/LB_0037.jpg | 4 |
| Leaf Blast/LB_0091.jpg | Leaf Blast/LB_0092.jpg | 4 |
| Leaf Blast/LB_0497.jpg | Leaf Blast/LB_0498.jpg | 4 |
| Leaf Blast/LB_0687.jpg | Leaf Blast/LB_0688.jpg | 4 |
| Leaf Blast/LB_0968.jpg | Leaf Blast/LB_0969.jpg | 4 |
| Leaf Blast/LB_0987.jpg | Leaf Blast/LB_0988.jpg | 4 |
| Leaf Blast/LB_1003.jpg | Leaf Blast/LB_1004.jpg | 4 |
| Leaf Blast/LB_1072.jpg | Leaf Blast/LB_1073.jpg | 4 |
| Bacterial Leaf Blight (BLB)/BLB_0234.jpg | Bacterial Leaf Blight (BLB)/BLB_0235.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0240.jpg | Bacterial Leaf Blight (BLB)/BLB_0243.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0245.jpg | Bacterial Leaf Blight (BLB)/BLB_0248.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0293.jpg | Bacterial Leaf Blight (BLB)/BLB_0294.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0314.jpg | Bacterial Leaf Blight (BLB)/BLB_0315.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0476.jpg | Bacterial Leaf Blight (BLB)/BLB_0477.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0529.jpg | Bacterial Leaf Blight (BLB)/BLB_0530.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0543.jpg | Bacterial Leaf Blight (BLB)/BLB_0545.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0545.jpg | Bacterial Leaf Blight (BLB)/BLB_0547.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0621.jpg | Bacterial Leaf Blight (BLB)/BLB_0622.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0649.jpg | Bacterial Leaf Blight (BLB)/BLB_0650.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0733.jpg | Bacterial Leaf Blight (BLB)/BLB_0734.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0801.jpg | Bacterial Leaf Blight (BLB)/BLB_0802.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0878.jpg | Bacterial Leaf Blight (BLB)/BLB_0879.jpg | 6 |
| Bacterial Leaf Blight (BLB)/BLB_0920.jpg | Bacterial Leaf Blight (BLB)/BLB_0921.jpg | 6 |
| Bacterial Leaf Streak (BLS)/BLS_0078.jpg | Bacterial Leaf Streak (BLS)/BLS_0079.jpg | 6 |
| Bacterial Leaf Streak (BLS)/BLS_0208.jpg | Bacterial Leaf Streak (BLS)/BLS_0209.jpg | 6 |
| Bacterial Leaf Streak (BLS)/BLS_0336.jpg | Bacterial Leaf Streak (BLS)/BLS_0337.jpg | 6 |
| Bacterial Leaf Streak (BLS)/BLS_0372.jpg | Bacterial Leaf Streak (BLS)/BLS_0374.jpg | 6 |
| Bacterial Leaf Streak (BLS)/BLS_0637.jpg | Bacterial Leaf Streak (BLS)/BLS_0638.jpg | 6 |
| Healthy Leaf/Healthy_0209.jpg | Healthy Leaf/Healthy_0215.jpg | 6 |
| Healthy Leaf/Healthy_0209.jpg | Healthy Leaf/Healthy_0216.jpg | 6 |
| Healthy Leaf/Healthy_0211.jpg | Healthy Leaf/Healthy_0216.jpg | 6 |
| Healthy Leaf/Healthy_0214.jpg | Healthy Leaf/Healthy_0216.jpg | 6 |
| Healthy Leaf/Healthy_0222.jpg | Healthy Leaf/Healthy_0460.jpg | 6 |
| Healthy Leaf/Healthy_0279.jpg | Healthy Leaf/Healthy_0290.jpg | 6 |
| Healthy Leaf/Healthy_0284.jpg | Healthy Leaf/Healthy_0388.jpg | 6 |
| Healthy Leaf/Healthy_0296.jpg | Healthy Leaf/Healthy_0329.jpg | 6 |
| Healthy Leaf/Healthy_0329.jpg | Healthy Leaf/Healthy_0400.jpg | 6 |
| Healthy Leaf/Healthy_0372.jpg | Healthy Leaf/Healthy_0373.jpg | 6 |
| Healthy Leaf/Healthy_0380.jpg | Healthy Leaf/Healthy_0381.jpg | 6 |
| Healthy Leaf/Healthy_0380.jpg | Healthy Leaf/Healthy_0382.jpg | 6 |
| Healthy Leaf/Healthy_0408.jpg | Healthy Leaf/Healthy_0409.jpg | 6 |
| Healthy Leaf/Healthy_0422.jpg | Healthy Leaf/Healthy_0425.jpg | 6 |
| Healthy Leaf/Healthy_0456.jpg | Healthy Leaf/Healthy_0458.jpg | 6 |
| Healthy Leaf/Healthy_0469.jpg | Healthy Leaf/Healthy_0474.jpg | 6 |
| Healthy Leaf/Healthy_0470.jpg | Healthy Leaf/Healthy_0471.jpg | 6 |
| Healthy Leaf/Healthy_0470.jpg | Healthy Leaf/Healthy_0476.jpg | 6 |
| Leaf Blast/LB_0070.jpg | Leaf Blast/LB_0071.jpg | 6 |
| Leaf Blast/LB_0143.jpg | Leaf Blast/LB_0144.jpg | 6 |
| Leaf Blast/LB_0215.jpg | Leaf Blast/LB_0216.jpg | 6 |
| Leaf Blast/LB_0847.jpg | Leaf Blast/LB_0848.jpg | 6 |
| Leaf Blast/LB_1037.jpg | Leaf Blast/LB_1038.jpg | 6 |
| Sheath Blight/SB_0070.jpg | Sheath Blight/SB_0071.jpg | 6 |
| Sheath Blight/SB_0082.jpg | Sheath Blight/SB_0083.jpg | 6 |
