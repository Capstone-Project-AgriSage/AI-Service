# Audit — RiceLeafBD: A Field-Collected Rice Leaf Disease Dataset from Bangladesh (Dhaka)

- Source: https://data.mendeley.com/datasets/sjkptpgv79/1 (CC BY 4.0)
- Citation: Daffodil International University (2025). RiceLeafBD (Savar, Dhaka), Mendeley Data, V1. doi:10.17632/sjkptpgv79.1
- Role: external evaluation set, never trained on or tuned on; near-copy distance ≤ 6 (64-bit pHash)
- Photos read: 3150; unreadable: 0; outside known class folders: 0
- Exact copies (same bytes, beyond the first): 3; near-copy pairs: 1073; groups dropped for mixed labels: 7
- Groups after merging copies: 2292 (a group never spans two splits)

## Photos per source class

| Source folder | Maps to | Photos |
|---|---|---|
| Blast | LEAF_BLAST | 720 |
| Narrow_Brown_Spot | OUT_OF_SCOPE | 476 |
| Normal_Leaf | HEALTHY | 834 |
| Sheath_Blight | SHEATH_BLIGHT | 626 |
| Tungro | OUT_OF_SCOPE | 494 |

## Photos per class and split

| Class | external | ood | excluded |
|---|---|---|---|
| LEAF_BLAST | 718 | 0 | 2 |
| BACTERIAL_LEAF_BLIGHT | 0 | 0 | 0 |
| BROWN_SPOT | 0 | 0 | 0 |
| SHEATH_BLIGHT | 626 | 0 | 0 |
| HEALTHY | 824 | 0 | 10 |
| OUT_OF_SCOPE | 0 | 960 | 10 |

## Image sizes

- width: min 300, median 300, max 300
- height: min 300, median 300, max 300

## Dropped: copies of one photo filed under different classes

| Group | Photo | Folder |
|---|---|---|
| 113 | RiceLeafBD/Blast/IMG20241103122933.jpg | Blast |
| 113 | RiceLeafBD/Blast/IMG20241103122933_01.jpg | Blast |
| 113 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130143.jpg | Narrow_Brown_Spot |
| 113 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130145_1.jpg | Narrow_Brown_Spot |
| 759 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_132755.jpg | Narrow_Brown_Spot |
| 759 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_132756.jpg | Narrow_Brown_Spot |
| 759 | RiceLeafBD/Normal_Leaf/IMG_20241031_133050.jpg | Normal_Leaf |
| 759 | RiceLeafBD/Normal_Leaf/IMG_20241031_133051.jpg | Normal_Leaf |
| 786 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_133911.jpg | Narrow_Brown_Spot |
| 786 | RiceLeafBD/Normal_Leaf/IMG_20241031_133910.jpg | Normal_Leaf |
| 823 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_135705.jpg | Narrow_Brown_Spot |
| 823 | RiceLeafBD/Normal_Leaf/IMG_20241031_135837.jpg | Normal_Leaf |
| 823 | RiceLeafBD/Normal_Leaf/IMG_20241031_135838.jpg | Normal_Leaf |
| 823 | RiceLeafBD/Normal_Leaf/IMG_20241031_140223.jpg | Normal_Leaf |
| 825 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_135802.jpg | Narrow_Brown_Spot |
| 825 | RiceLeafBD/Normal_Leaf/IMG_20241031_135803.jpg | Normal_Leaf |
| 825 | RiceLeafBD/Normal_Leaf/IMG_20241031_135804.jpg | Normal_Leaf |
| 833 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_140744.jpg | Narrow_Brown_Spot |
| 833 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_140745.jpg | Narrow_Brown_Spot |
| 833 | RiceLeafBD/Normal_Leaf/IMG_20241031_140742.jpg | Normal_Leaf |
| 837 | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_141307.jpg | Narrow_Brown_Spot |
| 837 | RiceLeafBD/Normal_Leaf/IMG_20241031_141309.jpg | Normal_Leaf |

## Near-copy pairs (look at a few by eye)

| Photo A | Photo B | Distance |
|---|---|---|
| RiceLeafBD/Blast/IMG20241103121623.jpg | RiceLeafBD/Blast/IMG20241103121624.jpg | 0 |
| RiceLeafBD/Blast/IMG20241103121827_01.jpg | RiceLeafBD/Blast/IMG20241103121828.jpg | 0 |
| RiceLeafBD/Blast/IMG20241103121842.jpg | RiceLeafBD/Blast/IMG20241103121843.jpg | 0 |
| RiceLeafBD/Blast/IMG20241103122933.jpg | RiceLeafBD/Blast/IMG20241103122933_01.jpg | 0 |
| RiceLeafBD/Blast/IMG20241103122957.jpg | RiceLeafBD/Blast/IMG20241103122958.jpg | 0 |
| RiceLeafBD/Blast/IMG20241103123502.jpg | RiceLeafBD/Blast/IMG20241103123503.jpg | 0 |
| RiceLeafBD/Blast/IMG20241103123502.jpg | RiceLeafBD/Blast/IMG20241103123504.jpg | 0 |
| RiceLeafBD/Blast/IMG20241103123503.jpg | RiceLeafBD/Blast/IMG20241103123504.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_120607.jpg | RiceLeafBD/Blast/IMG_20241103_120609.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_120942.jpg | RiceLeafBD/Blast/IMG_20241103_120943.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_121125.jpg | RiceLeafBD/Blast/IMG_20241103_121126.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_121218_1_1.jpg | RiceLeafBD/Blast/IMG_20241103_121219_1.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_121347.jpg | RiceLeafBD/Blast/IMG_20241103_121348.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_121742.jpg | RiceLeafBD/Blast/IMG_20241103_121743_1.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_121818.jpg | RiceLeafBD/Blast/IMG_20241103_121819.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_121926.jpg | RiceLeafBD/Blast/IMG_20241103_121927.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_122150.jpg | RiceLeafBD/Blast/IMG_20241103_122151.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_122838.jpg | RiceLeafBD/Blast/IMG_20241103_122839.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_123011.jpg | RiceLeafBD/Blast/IMG_20241103_123012.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_123135.jpg | RiceLeafBD/Blast/IMG_20241103_123136.jpg | 0 |
| RiceLeafBD/Blast/IMG_20241103_123204.jpg | RiceLeafBD/Blast/IMG_20241103_123205.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_124641.jpg | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_124642.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_125520.jpg | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_125521_1.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130008.jpg | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130009_1.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130013.jpg | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130014.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130134.jpg | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130135.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130143.jpg | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_130145_1.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_140728.jpg | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_140729.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_140745.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_140742.jpg | 0 |
| RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_141031.jpg | RiceLeafBD/Narrow_Brown_Spot/IMG_20241031_141032.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG20241103125228.jpg | RiceLeafBD/Normal_Leaf/IMG20241103125229.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG20241103125402.jpg | RiceLeafBD/Normal_Leaf/IMG20241103125403.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG20241103125418_01.jpg | RiceLeafBD/Normal_Leaf/IMG20241103125419.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG20241103130328.jpg | RiceLeafBD/Normal_Leaf/IMG20241103130329.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG20241103130404.jpg | RiceLeafBD/Normal_Leaf/IMG20241103130405.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG20241103131307.jpg | RiceLeafBD/Normal_Leaf/IMG20241103131307_01.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG20241103131332.jpg | RiceLeafBD/Normal_Leaf/IMG20241103131332_01.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG20241103131547.jpg | RiceLeafBD/Normal_Leaf/IMG20241103131547_01.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_132802.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_132803.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_133839.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_133839_1.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_134146.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_134147.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_135108.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_135109.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_135145.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_135146.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_135155_1.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_135157.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_135749_1.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_135750.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_135749_1.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_135752.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_135750.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_135752.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_140209.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_140209_1.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_140338.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_140339.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_140430.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_140430_1.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_140440.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_140441.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_140921.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_140922.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_140937.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_140937_1.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_140949.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_140950.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_141143.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_141144.jpg | 0 |
| RiceLeafBD/Normal_Leaf/IMG_20241031_141229.jpg | RiceLeafBD/Normal_Leaf/IMG_20241031_141230.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_114202.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_114209.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_114313.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_114318.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_115130.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_115133.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_120633.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_120635.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_120633.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_120641.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_120635.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_120641.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_120735.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_120736.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_124722.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_124723.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_124812.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_124813.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_124855.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_124856.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_124922.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_124927.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_124924.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_124928.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125011.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125013.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125011.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125015.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125013.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125015.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125032.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125033.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125032.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125034.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125032.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125037.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125033.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125034.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125033.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125037.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125034.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125037.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125120.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125122.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125433.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125436.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_125509.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_125510.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_130406.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_130410.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_131807.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_131808.jpg | 0 |
| RiceLeafBD/Sheath_Blight/IMG_20241029_141734.jpg | RiceLeafBD/Sheath_Blight/IMG_20241029_141735.jpg | 0 |
| RiceLeafBD/Tungro/IMG20241103113752.jpg | RiceLeafBD/Tungro/IMG20241103113753.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_103838.jpg | RiceLeafBD/Tungro/IMG_20241103_103839.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_105118.jpg | RiceLeafBD/Tungro/IMG_20241103_105120.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_105318.jpg | RiceLeafBD/Tungro/IMG_20241103_105319.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_105505.jpg | RiceLeafBD/Tungro/IMG_20241103_105506.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_105505.jpg | RiceLeafBD/Tungro/IMG_20241103_105507.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_105506.jpg | RiceLeafBD/Tungro/IMG_20241103_105507.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_110018.jpg | RiceLeafBD/Tungro/IMG_20241103_110019.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_110239.jpg | RiceLeafBD/Tungro/IMG_20241103_110240.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_110355.jpg | RiceLeafBD/Tungro/IMG_20241103_110357.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_110546.jpg | RiceLeafBD/Tungro/IMG_20241103_110547.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_110605.jpg | RiceLeafBD/Tungro/IMG_20241103_110606.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_110847.jpg | RiceLeafBD/Tungro/IMG_20241103_110849.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_111411.jpg | RiceLeafBD/Tungro/IMG_20241103_111412.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_111457.jpg | RiceLeafBD/Tungro/IMG_20241103_111458.jpg | 0 |
| RiceLeafBD/Tungro/IMG_20241103_113811.jpg | RiceLeafBD/Tungro/IMG_20241103_113812.jpg | 0 |
| RiceLeafBD/Blast/IMG20241103120555.jpg | RiceLeafBD/Blast/IMG20241103120556.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103120555_01.jpg | RiceLeafBD/Blast/IMG20241103120556.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103120607.jpg | RiceLeafBD/Blast/IMG20241103120608.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103120631.jpg | RiceLeafBD/Blast/IMG20241103120632.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103120758.jpg | RiceLeafBD/Blast/IMG20241103120758_01.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103120812.jpg | RiceLeafBD/Blast/IMG20241103120813.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103120904.jpg | RiceLeafBD/Blast/IMG20241103120905.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103120939.jpg | RiceLeafBD/Blast/IMG20241103120939_01.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121010.jpg | RiceLeafBD/Blast/IMG20241103121011.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121011.jpg | RiceLeafBD/Blast/IMG20241103121012.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121102.jpg | RiceLeafBD/Blast/IMG20241103121103.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121120.jpg | RiceLeafBD/Blast/IMG20241103121121.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121120.jpg | RiceLeafBD/Blast/IMG20241103121122.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121121.jpg | RiceLeafBD/Blast/IMG20241103121122.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121333.jpg | RiceLeafBD/Blast/IMG20241103121334.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121450.jpg | RiceLeafBD/Blast/IMG20241103121450_01.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121549.jpg | RiceLeafBD/Blast/IMG20241103121550.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121610.jpg | RiceLeafBD/Blast/IMG20241103121610_01.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121719.jpg | RiceLeafBD/Blast/IMG20241103121720.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121827.jpg | RiceLeafBD/Blast/IMG20241103121827_01.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103121827.jpg | RiceLeafBD/Blast/IMG20241103121828.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103122013_01.jpg | RiceLeafBD/Blast/IMG20241103122014.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103122135.jpg | RiceLeafBD/Blast/IMG20241103122136.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103122220.jpg | RiceLeafBD/Blast/IMG20241103122222.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103122319.jpg | RiceLeafBD/Blast/IMG20241103122322.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103122434.jpg | RiceLeafBD/Blast/IMG20241103122435.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103122956.jpg | RiceLeafBD/Blast/IMG20241103122957.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103122956.jpg | RiceLeafBD/Blast/IMG20241103122958.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103123048.jpg | RiceLeafBD/Blast/IMG20241103123048_01.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103123231.jpg | RiceLeafBD/Blast/IMG20241103123231_01.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103123251.jpg | RiceLeafBD/Blast/IMG20241103123252.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103123448.jpg | RiceLeafBD/Blast/IMG20241103123449.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103123654.jpg | RiceLeafBD/Blast/IMG20241103123655.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103123802.jpg | RiceLeafBD/Blast/IMG20241103123802_01.jpg | 2 |
| RiceLeafBD/Blast/IMG20241103123945.jpg | RiceLeafBD/Blast/IMG20241103123947.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120606.jpg | RiceLeafBD/Blast/IMG_20241103_120607.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120606.jpg | RiceLeafBD/Blast/IMG_20241103_120609.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120710.jpg | RiceLeafBD/Blast/IMG_20241103_120711.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120724_1.jpg | RiceLeafBD/Blast/IMG_20241103_120725.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120755.jpg | RiceLeafBD/Blast/IMG_20241103_120756.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120912.jpg | RiceLeafBD/Blast/IMG_20241103_120913.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120934.jpg | RiceLeafBD/Blast/IMG_20241103_120935.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120934_1.jpg | RiceLeafBD/Blast/IMG_20241103_120935_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_120935.jpg | RiceLeafBD/Blast/IMG_20241103_120936.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121014.jpg | RiceLeafBD/Blast/IMG_20241103_121015.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121039.jpg | RiceLeafBD/Blast/IMG_20241103_121045.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121128.jpg | RiceLeafBD/Blast/IMG_20241103_121129.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121152_1.jpg | RiceLeafBD/Blast/IMG_20241103_121153_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121207.jpg | RiceLeafBD/Blast/IMG_20241103_121208.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121341.jpg | RiceLeafBD/Blast/IMG_20241103_121342.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121345.jpg | RiceLeafBD/Blast/IMG_20241103_121346.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121354.jpg | RiceLeafBD/Blast/IMG_20241103_121354_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121355.jpg | RiceLeafBD/Blast/IMG_20241103_121356.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121445_1.jpg | RiceLeafBD/Blast/IMG_20241103_121446.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121532.jpg | RiceLeafBD/Blast/IMG_20241103_121534.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121546.jpg | RiceLeafBD/Blast/IMG_20241103_121546_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121546_1.jpg | RiceLeafBD/Blast/IMG_20241103_121547.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121546_1.jpg | RiceLeafBD/Blast/IMG_20241103_121548.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121547.jpg | RiceLeafBD/Blast/IMG_20241103_121548.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121635_1.jpg | RiceLeafBD/Blast/IMG_20241103_121636.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121643.jpg | RiceLeafBD/Blast/IMG_20241103_121644.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121711.jpg | RiceLeafBD/Blast/IMG_20241103_121713.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121713_1.jpg | RiceLeafBD/Blast/IMG_20241103_121714.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121714.jpg | RiceLeafBD/Blast/IMG_20241103_121715.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121734.jpg | RiceLeafBD/Blast/IMG_20241103_121735.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121742.jpg | RiceLeafBD/Blast/IMG_20241103_121744_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121743_1.jpg | RiceLeafBD/Blast/IMG_20241103_121744_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121812_1.jpg | RiceLeafBD/Blast/IMG_20241103_121813.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121812_1.jpg | RiceLeafBD/Blast/IMG_20241103_121814.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121813.jpg | RiceLeafBD/Blast/IMG_20241103_121814.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121821.jpg | RiceLeafBD/Blast/IMG_20241103_121821_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_121919_1.jpg | RiceLeafBD/Blast/IMG_20241103_121923.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122101.jpg | RiceLeafBD/Blast/IMG_20241103_122102.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122127.jpg | RiceLeafBD/Blast/IMG_20241103_122128.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122156.jpg | RiceLeafBD/Blast/IMG_20241103_122157.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122222.jpg | RiceLeafBD/Blast/IMG_20241103_122223.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122518.jpg | RiceLeafBD/Blast/IMG_20241103_122519.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122526.jpg | RiceLeafBD/Blast/IMG_20241103_122527.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122744.jpg | RiceLeafBD/Blast/IMG_20241103_122745.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122952.jpg | RiceLeafBD/Blast/IMG_20241103_122953.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_122957.jpg | RiceLeafBD/Blast/IMG_20241103_122959.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123017.jpg | RiceLeafBD/Blast/IMG_20241103_123019.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123056.jpg | RiceLeafBD/Blast/IMG_20241103_123057.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123110.jpg | RiceLeafBD/Blast/IMG_20241103_123111.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123110_1.jpg | RiceLeafBD/Blast/IMG_20241103_123111_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123224.jpg | RiceLeafBD/Blast/IMG_20241103_123225.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123235.jpg | RiceLeafBD/Blast/IMG_20241103_123236.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123323.jpg | RiceLeafBD/Blast/IMG_20241103_123324.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123332.jpg | RiceLeafBD/Blast/IMG_20241103_123333.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123342.jpg | RiceLeafBD/Blast/IMG_20241103_123343.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123405.jpg | RiceLeafBD/Blast/IMG_20241103_123406.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123447.jpg | RiceLeafBD/Blast/IMG_20241103_123448.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123500_1.jpg | RiceLeafBD/Blast/IMG_20241103_123501.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123507.jpg | RiceLeafBD/Blast/IMG_20241103_123508.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123514.jpg | RiceLeafBD/Blast/IMG_20241103_123515.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123525.jpg | RiceLeafBD/Blast/IMG_20241103_123526_1.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123546.jpg | RiceLeafBD/Blast/IMG_20241103_123547.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123548.jpg | RiceLeafBD/Blast/IMG_20241103_123549.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123742.jpg | RiceLeafBD/Blast/IMG_20241103_123743.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123753.jpg | RiceLeafBD/Blast/IMG_20241103_123754.jpg | 2 |
| RiceLeafBD/Blast/IMG_20241103_123825.jpg | RiceLeafBD/Blast/IMG_20241103_123825_1.jpg | 2 |
| … 873 more | | |
