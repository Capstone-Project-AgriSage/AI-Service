# Audit — Rice Leaf and Crop Disease Detection Dataset (Daffodil International University)

- Source: https://data.mendeley.com/datasets/g7tcwvshff/1 (CC BY 4.0)
- Citation: Labib, R.; Mim, S.; Mojumdar, M. U. (2024). Rice Leaf and Crop Disease Detection Dataset, Mendeley Data, V1. doi:10.17632/g7tcwvshff.1
- Role: external evaluation set, never trained on or tuned on; near-copy distance ≤ 6 (64-bit pHash)
- Photos read: 1804; unreadable: 119; outside known class folders: 585
- Exact copies (same bytes, beyond the first): 63; near-copy pairs: 736; groups dropped for mixed labels: 40
- Groups after merging copies: 1413 (a group never spans two splits)

## Photos per source class

| Source folder | Maps to | Photos |
|---|---|---|
| Bacterial Leaf Blight | BACTERIAL_LEAF_BLIGHT | 143 |
| Healthy _leaf | HEALTHY | 771 |
| Rice Blast | LEAF_BLAST | 592 |
| Tungro | OUT_OF_SCOPE | 298 |

## Photos per class and split

| Class | external | ood | excluded |
|---|---|---|---|
| LEAF_BLAST | 582 | 0 | 10 |
| BACTERIAL_LEAF_BLIGHT | 137 | 0 | 6 |
| BROWN_SPOT | 0 | 0 | 0 |
| SHEATH_BLIGHT | 0 | 0 | 0 |
| HEALTHY | 694 | 0 | 77 |
| OUT_OF_SCOPE | 0 | 231 | 67 |

## Image sizes

- width: min 810, median 1440, max 1440
- height: min 1080, median 1080, max 1080

## Dropped: copies of one photo filed under different classes

| Group | Photo | Folder |
|---|---|---|
| 75 | Bacterial Leaf Blight/orginal/IMG_20241114_152042.jpg | Bacterial Leaf Blight |
| 75 | Rice Blast/orginal/Rice Blast/IMG_20241114_161927.jpg | Rice Blast |
| 77 | Bacterial Leaf Blight/orginal/IMG_20241114_152106.jpg | Bacterial Leaf Blight |
| 77 | Rice Blast/orginal/Rice Blast/IMG_20241114_145441.jpg | Rice Blast |
| 77 | Tungro/orginal/IMG_20241114_154133.jpg | Tungro |
| 77 | Tungro/orginal/IMG_20241114_161040.jpg | Tungro |
| 78 | Bacterial Leaf Blight/orginal/IMG_20241114_152146.jpg | Bacterial Leaf Blight |
| 78 | Rice Blast/orginal/Rice Blast/IMG_20241114_152132.jpg | Rice Blast |
| 96 | Bacterial Leaf Blight/orginal/IMG_20241114_153438.jpg | Bacterial Leaf Blight |
| 96 | Tungro/orginal/IMG_20241114_144709.jpg | Tungro |
| 98 | Bacterial Leaf Blight/orginal/IMG_20241114_154044.jpg | Bacterial Leaf Blight |
| 98 | Rice Blast/orginal/Rice Blast/IMG_20241114_163340.jpg | Rice Blast |
| 102 | Bacterial Leaf Blight/orginal/IMG_20241114_155014.jpg | Bacterial Leaf Blight |
| 102 | Tungro/orginal/IMG_20241114_152904.jpg | Tungro |
| 230 | Healthy _leaf/orginal/leaf/20241114_145527.jpg | Healthy _leaf |
| 230 | Tungro/orginal/20241114_145527.jpg | Tungro |
| 282 | Healthy _leaf/orginal/leaf/20241114_150332.jpg | Healthy _leaf |
| 282 | Healthy _leaf/orginal/leaf/20241114_150333.jpg | Healthy _leaf |
| 282 | Healthy _leaf/orginal/leaf/20241114_150334.jpg | Healthy _leaf |
| 282 | Healthy _leaf/orginal/leaf/20241114_150335.jpg | Healthy _leaf |
| 282 | Healthy _leaf/orginal/leaf/20241114_150537.jpg | Healthy _leaf |
| 282 | Healthy _leaf/orginal/leaf/20241114_150538.jpg | Healthy _leaf |
| 282 | Healthy _leaf/orginal/leaf/20241114_150540.jpg | Healthy _leaf |
| 282 | Healthy _leaf/orginal/leaf/20241114_150541.jpg | Healthy _leaf |
| 282 | Healthy _leaf/orginal/leaf/20241114_150542.jpg | Healthy _leaf |
| 282 | Tungro/orginal/20241114_150537.jpg | Tungro |
| 282 | Tungro/orginal/20241114_150538.jpg | Tungro |
| 282 | Tungro/orginal/20241114_150540.jpg | Tungro |
| 282 | Tungro/orginal/20241114_150541.jpg | Tungro |
| 282 | Tungro/orginal/20241114_150542.jpg | Tungro |
| 286 | Healthy _leaf/orginal/leaf/20241114_150401.jpg | Healthy _leaf |
| 286 | Healthy _leaf/orginal/leaf/20241114_150403.jpg | Healthy _leaf |
| 286 | Healthy _leaf/orginal/leaf/20241114_150404.jpg | Healthy _leaf |
| 286 | Healthy _leaf/orginal/leaf/20241114_150405.jpg | Healthy _leaf |
| 286 | Healthy _leaf/orginal/leaf/20241114_150406.jpg | Healthy _leaf |
| 286 | Tungro/orginal/20241114_150406.jpg | Tungro |
| 287 | Healthy _leaf/orginal/leaf/20241114_150408.jpg | Healthy _leaf |
| 287 | Tungro/orginal/20241114_150408.jpg | Tungro |
| 293 | Healthy _leaf/orginal/leaf/20241114_150439.jpg | Healthy _leaf |
| 293 | Healthy _leaf/orginal/leaf/20241114_150440.jpg | Healthy _leaf |
| 293 | Healthy _leaf/orginal/leaf/20241114_150441.jpg | Healthy _leaf |
| 293 | Healthy _leaf/orginal/leaf/20241114_150443.jpg | Healthy _leaf |
| 293 | Healthy _leaf/orginal/leaf/20241114_150444.jpg | Healthy _leaf |
| 293 | Healthy _leaf/orginal/leaf/20241114_150445.jpg | Healthy _leaf |
| 293 | Tungro/orginal/20241114_150443.jpg | Tungro |
| 293 | Tungro/orginal/20241114_150444.jpg | Tungro |
| 293 | Tungro/orginal/20241114_150445.jpg | Tungro |
| 297 | Healthy _leaf/orginal/leaf/20241114_150459.jpg | Healthy _leaf |
| 297 | Tungro/orginal/20241114_150459.jpg | Tungro |
| 298 | Healthy _leaf/orginal/leaf/20241114_150500.jpg | Healthy _leaf |
| 298 | Tungro/orginal/20241114_150500.jpg | Tungro |
| 304 | Healthy _leaf/orginal/leaf/20241114_150525.jpg | Healthy _leaf |
| 304 | Tungro/orginal/20241114_150525.jpg | Tungro |
| 305 | Healthy _leaf/orginal/leaf/20241114_150527.jpg | Healthy _leaf |
| 305 | Healthy _leaf/orginal/leaf/20241114_150529.jpg | Healthy _leaf |
| 305 | Healthy _leaf/orginal/leaf/20241114_150530.jpg | Healthy _leaf |
| 305 | Tungro/orginal/20241114_150527.jpg | Tungro |
| 305 | Tungro/orginal/20241114_150530.jpg | Tungro |
| 306 | Healthy _leaf/orginal/leaf/20241114_150534.jpg | Healthy _leaf |
| 306 | Tungro/orginal/20241114_150534.jpg | Tungro |
| 307 | Healthy _leaf/orginal/leaf/20241114_150535.jpg | Healthy _leaf |
| 307 | Tungro/orginal/20241114_150535.jpg | Tungro |
| 308 | Healthy _leaf/orginal/leaf/20241114_150545.jpg | Healthy _leaf |
| 308 | Tungro/orginal/20241114_150545.jpg | Tungro |
| 309 | Healthy _leaf/orginal/leaf/20241114_150546.jpg | Healthy _leaf |
| 309 | Tungro/orginal/20241114_150546.jpg | Tungro |
| 310 | Healthy _leaf/orginal/leaf/20241114_150548.jpg | Healthy _leaf |
| 310 | Healthy _leaf/orginal/leaf/20241114_150549.jpg | Healthy _leaf |
| 310 | Healthy _leaf/orginal/leaf/20241114_150550.jpg | Healthy _leaf |
| 310 | Tungro/orginal/20241114_150548.jpg | Tungro |
| 310 | Tungro/orginal/20241114_150549.jpg | Tungro |
| 310 | Tungro/orginal/20241114_150550.jpg | Tungro |
| 311 | Healthy _leaf/orginal/leaf/20241114_150553.jpg | Healthy _leaf |
| 311 | Tungro/orginal/20241114_150553.jpg | Tungro |
| 312 | Healthy _leaf/orginal/leaf/20241114_150555.jpg | Healthy _leaf |
| 312 | Healthy _leaf/orginal/leaf/20241114_150556.jpg | Healthy _leaf |
| 312 | Healthy _leaf/orginal/leaf/20241114_150557.jpg | Healthy _leaf |
| 312 | Tungro/orginal/20241114_150555.jpg | Tungro |
| 312 | Tungro/orginal/20241114_150556.jpg | Tungro |
| 312 | Tungro/orginal/20241114_150557.jpg | Tungro |
| 338 | Healthy _leaf/orginal/leaf/20241114_150709.jpg | Healthy _leaf |
| 338 | Tungro/orginal/20241114_150709.jpg | Tungro |
| 339 | Healthy _leaf/orginal/leaf/20241114_150712.jpg | Healthy _leaf |
| 339 | Tungro/orginal/20241114_150712.jpg | Tungro |
| 340 | Healthy _leaf/orginal/leaf/20241114_150714.jpg | Healthy _leaf |
| 340 | Tungro/orginal/20241114_150714.jpg | Tungro |
| 341 | Healthy _leaf/orginal/leaf/20241114_150715.jpg | Healthy _leaf |
| 341 | Healthy _leaf/orginal/leaf/20241114_150717.jpg | Healthy _leaf |
| 341 | Healthy _leaf/orginal/leaf/20241114_150718.jpg | Healthy _leaf |
| 341 | Healthy _leaf/orginal/leaf/20241114_150719.jpg | Healthy _leaf |
| 341 | Healthy _leaf/orginal/leaf/20241114_150720.jpg | Healthy _leaf |
| 341 | Tungro/orginal/20241114_150715.jpg | Tungro |
| 341 | Tungro/orginal/20241114_150717.jpg | Tungro |
| 341 | Tungro/orginal/20241114_150718.jpg | Tungro |
| 342 | Healthy _leaf/orginal/leaf/20241114_150721.jpg | Healthy _leaf |
| 342 | Healthy _leaf/orginal/leaf/20241114_150722.jpg | Healthy _leaf |
| 342 | Healthy _leaf/orginal/leaf/20241114_150723.jpg | Healthy _leaf |
| 342 | Healthy _leaf/orginal/leaf/20241114_150724.jpg | Healthy _leaf |
| 342 | Healthy _leaf/orginal/leaf/20241114_150725.jpg | Healthy _leaf |
| 342 | Tungro/orginal/20241114_150722.jpg | Tungro |
| 342 | Tungro/orginal/20241114_150723.jpg | Tungro |
| 342 | Tungro/orginal/20241114_150724.jpg | Tungro |
| 342 | Tungro/orginal/20241114_150725.jpg | Tungro |
| 343 | Healthy _leaf/orginal/leaf/20241114_150728.jpg | Healthy _leaf |
| 343 | Healthy _leaf/orginal/leaf/20241114_150730.jpg | Healthy _leaf |
| 343 | Healthy _leaf/orginal/leaf/20241114_150732.jpg | Healthy _leaf |
| 343 | Healthy _leaf/orginal/leaf/20241114_150733.jpg | Healthy _leaf |
| 343 | Healthy _leaf/orginal/leaf/20241114_150734.jpg | Healthy _leaf |
| 343 | Healthy _leaf/orginal/leaf/20241114_150735.jpg | Healthy _leaf |
| 343 | Healthy _leaf/orginal/leaf/20241114_150736.jpg | Healthy _leaf |
| 343 | Healthy _leaf/orginal/leaf/20241114_150737.jpg | Healthy _leaf |
| 343 | Tungro/orginal/20241114_150728.jpg | Tungro |
| 343 | Tungro/orginal/20241114_150730.jpg | Tungro |
| 343 | Tungro/orginal/20241114_150732.jpg | Tungro |
| 343 | Tungro/orginal/20241114_150733.jpg | Tungro |
| 343 | Tungro/orginal/20241114_150734.jpg | Tungro |
| 343 | Tungro/orginal/20241114_150735.jpg | Tungro |
| 343 | Tungro/orginal/20241114_150736.jpg | Tungro |
| 343 | Tungro/orginal/20241114_150737.jpg | Tungro |
| 368 | Healthy _leaf/orginal/leaf/20241114_150900.jpg | Healthy _leaf |
| 368 | Healthy _leaf/orginal/leaf/20241114_150902.jpg | Healthy _leaf |
| 368 | Healthy _leaf/orginal/leaf/20241114_150903.jpg | Healthy _leaf |
| 368 | Healthy _leaf/orginal/leaf/20241114_150904.jpg | Healthy _leaf |
| 368 | Healthy _leaf/orginal/leaf/20241114_150905.jpg | Healthy _leaf |
| 368 | Tungro/orginal/20241114_150900.jpg | Tungro |
| 368 | Tungro/orginal/20241114_150902.jpg | Tungro |
| 368 | Tungro/orginal/20241114_150904.jpg | Tungro |
| 368 | Tungro/orginal/20241114_150905.jpg | Tungro |
| 370 | Healthy _leaf/orginal/leaf/20241114_150912.jpg | Healthy _leaf |
| 370 | Healthy _leaf/orginal/leaf/20241114_150917.jpg | Healthy _leaf |
| 370 | Healthy _leaf/orginal/leaf/20241114_150918.jpg | Healthy _leaf |
| 370 | Tungro/orginal/20241114_150912.jpg | Tungro |
| 370 | Tungro/orginal/20241114_150917.jpg | Tungro |
| 370 | Tungro/orginal/20241114_150918.jpg | Tungro |
| 371 | Healthy _leaf/orginal/leaf/20241114_150914.jpg | Healthy _leaf |
| 371 | Healthy _leaf/orginal/leaf/20241114_150915.jpg | Healthy _leaf |
| 371 | Healthy _leaf/orginal/leaf/20241114_150916.jpg | Healthy _leaf |
| 371 | Tungro/orginal/20241114_150914.jpg | Tungro |
| 371 | Tungro/orginal/20241114_150916.jpg | Tungro |
| 471 | Healthy _leaf/orginal/leaf/20241114_151859.jpg | Healthy _leaf |
| 471 | Tungro/orginal/20241114_151859.jpg | Tungro |
| 486 | Healthy _leaf/orginal/leaf/20241114_152001.jpg | Healthy _leaf |
| 486 | Tungro/orginal/20241114_152001.jpg | Tungro |
| 575 | Healthy _leaf/orginal/leaf/20241114_154124.jpg | Healthy _leaf |
| 575 | Tungro/orginal/20241114_154124.jpg | Tungro |
| 576 | Healthy _leaf/orginal/leaf/20241114_154126.jpg | Healthy _leaf |
| 576 | Tungro/orginal/20241114_154126.jpg | Tungro |
| 577 | Healthy _leaf/orginal/leaf/20241114_154127.jpg | Healthy _leaf |
| 577 | Healthy _leaf/orginal/leaf/20241114_154128.jpg | Healthy _leaf |
| 577 | Tungro/orginal/20241114_154127.jpg | Tungro |
| 1012 | Rice Blast/orginal/Rice Blast/IMG_20241114_150944.jpg | Rice Blast |
| 1012 | Rice Blast/orginal/Rice Blast/IMG_20241114_160620.jpg | Rice Blast |
| 1012 | Rice Blast/orginal/Rice Blast/IMG_20241114_161025.jpg | Rice Blast |
| 1012 | Tungro/orginal/IMG_20241114_161236.jpg | Tungro |
| 1050 | Rice Blast/orginal/Rice Blast/IMG_20241114_152615.jpg | Rice Blast |
| 1050 | Tungro/orginal/IMG_20241114_153934.jpg | Tungro |
| 1155 | Rice Blast/orginal/Rice Blast/IMG_20241114_161550.jpg | Rice Blast |
| 1155 | Tungro/orginal/IMG_20241114_161917.jpg | Tungro |
| 1173 | Rice Blast/orginal/Rice Blast/IMG_20241114_162302.jpg | Rice Blast |
| 1173 | Tungro/orginal/IMG_20241114_161432.jpg | Tungro |

## Near-copy pairs (look at a few by eye)

| Photo A | Photo B | Distance |
|---|---|---|
| Bacterial Leaf Blight/orginal/20241114_161940.jpg | Bacterial Leaf Blight/orginal/20241114_161941.jpg | 0 |
| Bacterial Leaf Blight/orginal/20241114_162038.jpg | Bacterial Leaf Blight/orginal/20241114_162039.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150324.jpg | Healthy _leaf/orginal/leaf/20241114_150326.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150414.jpg | Healthy _leaf/orginal/leaf/20241114_150415.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150440.jpg | Healthy _leaf/orginal/leaf/20241114_150441.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150448.jpg | Healthy _leaf/orginal/leaf/20241114_150452.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150721.jpg | Healthy _leaf/orginal/leaf/20241114_150723.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150721.jpg | Tungro/orginal/20241114_150723.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150734.jpg | Healthy _leaf/orginal/leaf/20241114_150735.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150734.jpg | Tungro/orginal/20241114_150735.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150735.jpg | Tungro/orginal/20241114_150734.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150900.jpg | Healthy _leaf/orginal/leaf/20241114_150903.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150900.jpg | Healthy _leaf/orginal/leaf/20241114_150904.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150900.jpg | Tungro/orginal/20241114_150904.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150903.jpg | Healthy _leaf/orginal/leaf/20241114_150904.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150903.jpg | Tungro/orginal/20241114_150900.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150903.jpg | Tungro/orginal/20241114_150904.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150904.jpg | Tungro/orginal/20241114_150900.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150914.jpg | Healthy _leaf/orginal/leaf/20241114_150916.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150914.jpg | Tungro/orginal/20241114_150916.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_150916.jpg | Tungro/orginal/20241114_150914.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151029.jpg | Healthy _leaf/orginal/leaf/20241114_151030.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151509.jpg | Healthy _leaf/orginal/leaf/20241114_151516.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151511.jpg | Healthy _leaf/orginal/leaf/20241114_151513.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151511.jpg | Healthy _leaf/orginal/leaf/20241114_151514.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151513.jpg | Healthy _leaf/orginal/leaf/20241114_151514.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151543.jpg | Healthy _leaf/orginal/leaf/20241114_151545.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151546.jpg | Healthy _leaf/orginal/leaf/20241114_151547.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151607.jpg | Healthy _leaf/orginal/leaf/20241114_151611.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151610.jpg | Healthy _leaf/orginal/leaf/20241114_151616.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151612.jpg | Healthy _leaf/orginal/leaf/20241114_151613.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151727.jpg | Healthy _leaf/orginal/leaf/20241114_151731.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151733.jpg | Healthy _leaf/orginal/leaf/20241114_151734.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151733.jpg | Healthy _leaf/orginal/leaf/20241114_151735.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_151734.jpg | Healthy _leaf/orginal/leaf/20241114_151735.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_152318.jpg | Healthy _leaf/orginal/leaf/20241114_152320.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_153706.jpg | Healthy _leaf/orginal/leaf/20241114_153707.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_153823.jpg | Healthy _leaf/orginal/leaf/20241114_153825.jpg | 0 |
| Healthy _leaf/orginal/leaf/20241114_155129.jpg | Healthy _leaf/orginal/leaf/20241114_155130.jpg | 0 |
| Tungro/orginal/20241114_150734.jpg | Tungro/orginal/20241114_150735.jpg | 0 |
| Tungro/orginal/20241114_150900.jpg | Tungro/orginal/20241114_150904.jpg | 0 |
| Tungro/orginal/20241114_150914.jpg | Tungro/orginal/20241114_150916.jpg | 0 |
| Bacterial Leaf Blight/orginal/20241114_155954.jpg | Bacterial Leaf Blight/orginal/20241114_155956.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_161938.jpg | Bacterial Leaf Blight/orginal/20241114_161944.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_161938.jpg | Bacterial Leaf Blight/orginal/20241114_161945.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_161939.jpg | Bacterial Leaf Blight/orginal/20241114_161940.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_161939.jpg | Bacterial Leaf Blight/orginal/20241114_161941.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_161939.jpg | Bacterial Leaf Blight/orginal/20241114_161943.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_161940.jpg | Bacterial Leaf Blight/orginal/20241114_161943.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_161941.jpg | Bacterial Leaf Blight/orginal/20241114_161943.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_161942.jpg | Bacterial Leaf Blight/orginal/20241114_161943.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_162015.jpg | Bacterial Leaf Blight/orginal/20241114_162016.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_162016.jpg | Bacterial Leaf Blight/orginal/20241114_162019.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_162019.jpg | Bacterial Leaf Blight/orginal/20241114_162020.jpg | 2 |
| Bacterial Leaf Blight/orginal/20241114_162025.jpg | Bacterial Leaf Blight/orginal/20241114_162026.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_145152.jpg | Healthy _leaf/orginal/leaf/20241114_145156.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_145730.jpg | Healthy _leaf/orginal/leaf/20241114_145731.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_145731.jpg | Healthy _leaf/orginal/leaf/20241114_145732.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_145732.jpg | Healthy _leaf/orginal/leaf/20241114_145734.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_145739.jpg | Healthy _leaf/orginal/leaf/20241114_145740.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_145743.jpg | Healthy _leaf/orginal/leaf/20241114_145745.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_145744.jpg | Healthy _leaf/orginal/leaf/20241114_145745.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_145812.jpg | Healthy _leaf/orginal/leaf/20241114_145813.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150315.jpg | Healthy _leaf/orginal/leaf/20241114_150316.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150333.jpg | Healthy _leaf/orginal/leaf/20241114_150334.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150401.jpg | Healthy _leaf/orginal/leaf/20241114_150403.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150440.jpg | Healthy _leaf/orginal/leaf/20241114_150443.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150440.jpg | Tungro/orginal/20241114_150443.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150441.jpg | Healthy _leaf/orginal/leaf/20241114_150443.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150441.jpg | Tungro/orginal/20241114_150443.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150444.jpg | Healthy _leaf/orginal/leaf/20241114_150445.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150444.jpg | Tungro/orginal/20241114_150445.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150445.jpg | Tungro/orginal/20241114_150444.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150448.jpg | Healthy _leaf/orginal/leaf/20241114_150449.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150448.jpg | Healthy _leaf/orginal/leaf/20241114_150450.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150448.jpg | Healthy _leaf/orginal/leaf/20241114_150451.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150449.jpg | Healthy _leaf/orginal/leaf/20241114_150450.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150449.jpg | Healthy _leaf/orginal/leaf/20241114_150452.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150450.jpg | Healthy _leaf/orginal/leaf/20241114_150451.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150450.jpg | Healthy _leaf/orginal/leaf/20241114_150452.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150451.jpg | Healthy _leaf/orginal/leaf/20241114_150452.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150505.jpg | Healthy _leaf/orginal/leaf/20241114_150506.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150529.jpg | Healthy _leaf/orginal/leaf/20241114_150530.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150529.jpg | Tungro/orginal/20241114_150530.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150556.jpg | Healthy _leaf/orginal/leaf/20241114_150557.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150556.jpg | Tungro/orginal/20241114_150557.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150557.jpg | Tungro/orginal/20241114_150556.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150632.jpg | Healthy _leaf/orginal/leaf/20241114_150633.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150639.jpg | Healthy _leaf/orginal/leaf/20241114_150640.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150639.jpg | Healthy _leaf/orginal/leaf/20241114_150641.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150722.jpg | Healthy _leaf/orginal/leaf/20241114_150724.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150722.jpg | Tungro/orginal/20241114_150724.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150724.jpg | Healthy _leaf/orginal/leaf/20241114_150725.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150724.jpg | Tungro/orginal/20241114_150722.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150724.jpg | Tungro/orginal/20241114_150725.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150725.jpg | Tungro/orginal/20241114_150724.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150728.jpg | Healthy _leaf/orginal/leaf/20241114_150730.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150728.jpg | Tungro/orginal/20241114_150730.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150730.jpg | Tungro/orginal/20241114_150728.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150734.jpg | Healthy _leaf/orginal/leaf/20241114_150736.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150734.jpg | Tungro/orginal/20241114_150736.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150735.jpg | Healthy _leaf/orginal/leaf/20241114_150736.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150735.jpg | Tungro/orginal/20241114_150736.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150736.jpg | Tungro/orginal/20241114_150734.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150736.jpg | Tungro/orginal/20241114_150735.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150802.jpg | Healthy _leaf/orginal/leaf/20241114_150803.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150806.jpg | Healthy _leaf/orginal/leaf/20241114_150808.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150900.jpg | Healthy _leaf/orginal/leaf/20241114_150902.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150900.jpg | Healthy _leaf/orginal/leaf/20241114_150905.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150900.jpg | Tungro/orginal/20241114_150902.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150900.jpg | Tungro/orginal/20241114_150905.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150902.jpg | Healthy _leaf/orginal/leaf/20241114_150903.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150902.jpg | Healthy _leaf/orginal/leaf/20241114_150904.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150902.jpg | Tungro/orginal/20241114_150900.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150902.jpg | Tungro/orginal/20241114_150904.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150903.jpg | Healthy _leaf/orginal/leaf/20241114_150905.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150903.jpg | Tungro/orginal/20241114_150902.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150903.jpg | Tungro/orginal/20241114_150905.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150904.jpg | Healthy _leaf/orginal/leaf/20241114_150905.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150904.jpg | Tungro/orginal/20241114_150902.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150904.jpg | Tungro/orginal/20241114_150905.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150905.jpg | Tungro/orginal/20241114_150900.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150905.jpg | Tungro/orginal/20241114_150904.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150914.jpg | Healthy _leaf/orginal/leaf/20241114_150915.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150915.jpg | Healthy _leaf/orginal/leaf/20241114_150916.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150915.jpg | Tungro/orginal/20241114_150914.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150915.jpg | Tungro/orginal/20241114_150916.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150940.jpg | Healthy _leaf/orginal/leaf/20241114_150942.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_150941.jpg | Healthy _leaf/orginal/leaf/20241114_150942.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151002.jpg | Healthy _leaf/orginal/leaf/20241114_151003.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151005.jpg | Healthy _leaf/orginal/leaf/20241114_151006.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151033.jpg | Healthy _leaf/orginal/leaf/20241114_151035.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151036(0).jpg | Healthy _leaf/orginal/leaf/20241114_151036.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151104.jpg | Healthy _leaf/orginal/leaf/20241114_151106.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151128.jpg | Healthy _leaf/orginal/leaf/20241114_151130.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151431.jpg | Healthy _leaf/orginal/leaf/20241114_151433.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151432.jpg | Healthy _leaf/orginal/leaf/20241114_151434.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151511.jpg | Healthy _leaf/orginal/leaf/20241114_151515.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151513.jpg | Healthy _leaf/orginal/leaf/20241114_151515.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151514.jpg | Healthy _leaf/orginal/leaf/20241114_151515.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151532.jpg | Healthy _leaf/orginal/leaf/20241114_151533.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151542.jpg | Healthy _leaf/orginal/leaf/20241114_151543.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151542.jpg | Healthy _leaf/orginal/leaf/20241114_151545.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151555.jpg | Healthy _leaf/orginal/leaf/20241114_151557.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151607.jpg | Healthy _leaf/orginal/leaf/20241114_151609.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151607.jpg | Healthy _leaf/orginal/leaf/20241114_151610.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151607.jpg | Healthy _leaf/orginal/leaf/20241114_151616.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151607.jpg | Healthy _leaf/orginal/leaf/20241114_151617.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151609.jpg | Healthy _leaf/orginal/leaf/20241114_151610.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151609.jpg | Healthy _leaf/orginal/leaf/20241114_151611.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151609.jpg | Healthy _leaf/orginal/leaf/20241114_151616.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151609.jpg | Healthy _leaf/orginal/leaf/20241114_151617.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151609.jpg | Healthy _leaf/orginal/leaf/20241114_151621.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151610.jpg | Healthy _leaf/orginal/leaf/20241114_151611.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151610.jpg | Healthy _leaf/orginal/leaf/20241114_151615.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151610.jpg | Healthy _leaf/orginal/leaf/20241114_151617.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151611.jpg | Healthy _leaf/orginal/leaf/20241114_151616.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151611.jpg | Healthy _leaf/orginal/leaf/20241114_151617.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151612.jpg | Healthy _leaf/orginal/leaf/20241114_151624.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151613.jpg | Healthy _leaf/orginal/leaf/20241114_151624.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151615.jpg | Healthy _leaf/orginal/leaf/20241114_151616.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151615.jpg | Healthy _leaf/orginal/leaf/20241114_151617.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151616.jpg | Healthy _leaf/orginal/leaf/20241114_151617.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151617.jpg | Healthy _leaf/orginal/leaf/20241114_151621.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151632.jpg | Healthy _leaf/orginal/leaf/20241114_151633.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151638.jpg | Healthy _leaf/orginal/leaf/20241114_151640.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151707.jpg | Healthy _leaf/orginal/leaf/20241114_151709.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151718.jpg | Healthy _leaf/orginal/leaf/20241114_151719.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151726.jpg | Healthy _leaf/orginal/leaf/20241114_151727.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151726.jpg | Healthy _leaf/orginal/leaf/20241114_151731.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151727.jpg | Healthy _leaf/orginal/leaf/20241114_151729.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151727.jpg | Healthy _leaf/orginal/leaf/20241114_151732.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151729.jpg | Healthy _leaf/orginal/leaf/20241114_151731.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151729.jpg | Healthy _leaf/orginal/leaf/20241114_151732.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151730.jpg | Healthy _leaf/orginal/leaf/20241114_151732.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151730.jpg | Healthy _leaf/orginal/leaf/20241114_151733.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151730.jpg | Healthy _leaf/orginal/leaf/20241114_151734.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151730.jpg | Healthy _leaf/orginal/leaf/20241114_151735.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151731.jpg | Healthy _leaf/orginal/leaf/20241114_151732.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151831.jpg | Healthy _leaf/orginal/leaf/20241114_151832.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_151901.jpg | Healthy _leaf/orginal/leaf/20241114_151905.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152228.jpg | Healthy _leaf/orginal/leaf/20241114_152230.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152248.jpg | Healthy _leaf/orginal/leaf/20241114_152249.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152301.jpg | Healthy _leaf/orginal/leaf/20241114_152303.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152303.jpg | Healthy _leaf/orginal/leaf/20241114_152304.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152305.jpg | Healthy _leaf/orginal/leaf/20241114_152306.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152316.jpg | Healthy _leaf/orginal/leaf/20241114_152317.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152318.jpg | Healthy _leaf/orginal/leaf/20241114_152321.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152320.jpg | Healthy _leaf/orginal/leaf/20241114_152321.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152323.jpg | Healthy _leaf/orginal/leaf/20241114_152324.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152325.jpg | Healthy _leaf/orginal/leaf/20241114_152326.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_152332.jpg | Healthy _leaf/orginal/leaf/20241114_152333.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_153734.jpg | Healthy _leaf/orginal/leaf/20241114_153735.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_153757.jpg | Healthy _leaf/orginal/leaf/20241114_153758.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_153856.jpg | Healthy _leaf/orginal/leaf/20241114_153857.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_153929.jpg | Healthy _leaf/orginal/leaf/20241114_153930.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_154108.jpg | Healthy _leaf/orginal/leaf/20241114_154110.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_155021.jpg | Healthy _leaf/orginal/leaf/20241114_155023.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_155114.jpg | Healthy _leaf/orginal/leaf/20241114_155115.jpg | 2 |
| Healthy _leaf/orginal/leaf/20241114_155131.jpg | Healthy _leaf/orginal/leaf/20241114_155133.jpg | 2 |
| … 536 more | | |

## Unreadable files

- Bacterial Leaf Blight/orginal/20241114_160019.jpg: OSError: broken data stream when reading image file
- Bacterial Leaf Blight/orginal/20241114_160020.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160100.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160109.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160118.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160130.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160208.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160210.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160219.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160227.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160236.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160252.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160254.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160305.jpg: ImportError: DLL load failed while importing _ufuncs: The paging file is too small for this operation to complete.
- Bacterial Leaf Blight/orginal/20241114_160755.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160759.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160806.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160811.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160813.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160818.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160827.jpg: SystemError: error return without exception set
- Bacterial Leaf Blight/orginal/20241114_160837.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160850.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160903.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160911.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160924.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160928.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160938.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160942.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160945.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160947.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160948.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160950.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160951.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_160955.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161002.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161003.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161010.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161011.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161012.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161023.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161024.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161054.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161101.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161109.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161113.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161127.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161130.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161132.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161139.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161144.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161158.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161204.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161223.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161226.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161228.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161229.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161230.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161232.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161233.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161234.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161235.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161237.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161238.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161239.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161240.jpg: OSError: [Errno 12] Not enough space: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_161240.jpg'
- Bacterial Leaf Blight/orginal/20241114_161250.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161251.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161253.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161302.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161602.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161605.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161610.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161628.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161630.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161631.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_161635.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_161635.jpg'
- Bacterial Leaf Blight/orginal/20241114_161636.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_161636.jpg'
- Bacterial Leaf Blight/orginal/20241114_161637.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_161637.jpg'
- Bacterial Leaf Blight/orginal/20241114_161639.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_161639.jpg'
- Bacterial Leaf Blight/orginal/20241114_161649.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_161649.jpg'
- Bacterial Leaf Blight/orginal/20241114_161657.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_161657.jpg'
- Bacterial Leaf Blight/orginal/20241114_161700.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_161700.jpg'
- Bacterial Leaf Blight/orginal/20241114_161704.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161825.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161826.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161909.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161935.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_161937.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_162014.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162034.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162040.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162041.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162043.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162044.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162053.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162054.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162055.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162057.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162058.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/20241114_162059.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162100.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/20241114_162102.jpg: OSError: [Errno 12] Not enough space: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\20241114_162102.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241031_113735.jpg: MemoryError: 
- Bacterial Leaf Blight/orginal/IMG_20241114_143536.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_143536.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_143557.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/IMG_20241114_144107.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/IMG_20241114_144335.jpg: OSError: [Errno 22] Invalid argument
- Bacterial Leaf Blight/orginal/IMG_20241114_144346.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144346.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144356.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144356.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144449.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144449.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144505.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144505.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144531.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144531.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144539.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144539.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144610.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144610.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144734.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144734.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144743.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144743.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144804.jpg: OSError: [Errno 22] Invalid argument: 'data\\raw\\mendeley-g7tcwvshff-v1\\extracted\\Bacterial Leaf Blight\\orginal\\IMG_20241114_144804.jpg'
- Bacterial Leaf Blight/orginal/IMG_20241114_144834.jpg: OSError: [Errno 22] Invalid argument

## Files outside known class folders

- Rice/orginal/rice/IMG_20241031_102219.jpg
- Rice/orginal/rice/IMG_20241031_102303.jpg
- Rice/orginal/rice/IMG_20241031_102440.jpg
- Rice/orginal/rice/IMG_20241031_102558.jpg
- Rice/orginal/rice/IMG_20241031_102616.jpg
- Rice/orginal/rice/IMG_20241031_102651.jpg
- Rice/orginal/rice/IMG_20241031_102811.jpg
- Rice/orginal/rice/IMG_20241031_103422.jpg
- Rice/orginal/rice/IMG_20241031_103458.jpg
- Rice/orginal/rice/IMG_20241031_103811.jpg
- Rice/orginal/rice/IMG_20241031_104204.jpg
- Rice/orginal/rice/IMG_20241031_104223.jpg
- Rice/orginal/rice/IMG_20241031_104634.jpg
- Rice/orginal/rice/IMG_20241031_104702.jpg
- Rice/orginal/rice/IMG_20241031_104823.jpg
- Rice/orginal/rice/IMG_20241031_105050.jpg
- Rice/orginal/rice/IMG_20241031_105202.jpg
- Rice/orginal/rice/IMG_20241031_105247.jpg
- Rice/orginal/rice/IMG_20241031_105313.jpg
- Rice/orginal/rice/IMG_20241031_105359.jpg
- Rice/orginal/rice/IMG_20241031_105418.jpg
- Rice/orginal/rice/IMG_20241031_105535.jpg
- Rice/orginal/rice/IMG_20241031_105552.jpg
- Rice/orginal/rice/IMG_20241031_105602.jpg
- Rice/orginal/rice/IMG_20241031_105616.jpg
- Rice/orginal/rice/IMG_20241031_105638.jpg
- Rice/orginal/rice/IMG_20241031_105658.jpg
- Rice/orginal/rice/IMG_20241031_105704.jpg
- Rice/orginal/rice/IMG_20241031_105721.jpg
- Rice/orginal/rice/IMG_20241031_105749.jpg
- Rice/orginal/rice/IMG_20241031_105852.jpg
- Rice/orginal/rice/IMG_20241031_105911.jpg
- Rice/orginal/rice/IMG_20241031_105917.jpg
- Rice/orginal/rice/IMG_20241031_105934.jpg
- Rice/orginal/rice/IMG_20241031_110028.jpg
- Rice/orginal/rice/IMG_20241031_110044.jpg
- Rice/orginal/rice/IMG_20241031_110058.jpg
- Rice/orginal/rice/IMG_20241031_110130.jpg
- Rice/orginal/rice/IMG_20241031_110147.jpg
- Rice/orginal/rice/IMG_20241031_110205.jpg
- Rice/orginal/rice/IMG_20241031_110219.jpg
- Rice/orginal/rice/IMG_20241031_110241.jpg
- Rice/orginal/rice/IMG_20241031_110255.jpg
- Rice/orginal/rice/IMG_20241031_110323.jpg
- Rice/orginal/rice/IMG_20241031_110343.jpg
- Rice/orginal/rice/IMG_20241031_110406.jpg
- Rice/orginal/rice/IMG_20241031_110426.jpg
- Rice/orginal/rice/IMG_20241031_110437.jpg
- Rice/orginal/rice/IMG_20241031_110518.jpg
- Rice/orginal/rice/IMG_20241031_110526.jpg
