# Audit — Rice Leaf Bacterial and Fungal Disease Dataset (v2)

- Source: https://data.mendeley.com/datasets/hx6f852hw4/2 (CC BY 4.0)
- Citation: Hasan, M.; Khatun, S.; Raihan, M. A.; et al. (2023). Rice Leaf Bacterial and Fungal Disease Dataset, Mendeley Data, V2. doi:10.17632/hx6f852hw4.2
- Split: seed 20261010, val 15%, test 15%, near-copy distance ≤ 6 (64-bit pHash)
- Photos read: 1701; unreadable: 0; outside known class folders: 0
- Exact copies (same bytes, beyond the first): 49; near-copy pairs: 452; groups dropped for mixed labels: 3
- Groups after merging copies: 1403 (a group never spans two splits)

## Photos per source class

| Source folder | Maps to | Photos |
|---|---|---|
| Bacterial Leaf Blight | BACTERIAL_LEAF_BLIGHT | 180 |
| Brown Spot | BROWN_SPOT | 267 |
| Healthy Rice Leaf | HEALTHY | 157 |
| Leaf Blast | LEAF_BLAST | 305 |
| Leaf scald | OUT_OF_SCOPE | 189 |
| Narrow Brown Leaf Spot | OUT_OF_SCOPE | 117 |
| Rice Hispa | OUT_OF_SCOPE | 215 |
| Sheath Blight | SHEATH_BLIGHT | 271 |

## Photos per class and split

| Class | train | val | test | ood | excluded |
|---|---|---|---|---|---|
| LEAF_BLAST | 213 | 45 | 45 | 0 | 2 |
| BACTERIAL_LEAF_BLIGHT | 125 | 27 | 27 | 0 | 1 |
| BROWN_SPOT | 185 | 40 | 40 | 0 | 2 |
| SHEATH_BLIGHT | 189 | 41 | 41 | 0 | 0 |
| HEALTHY | 110 | 23 | 23 | 0 | 1 |
| OUT_OF_SCOPE | 0 | 0 | 0 | 520 | 1 |

## Image sizes

- width: min 390, median 1200, max 4000
- height: min 441, median 1600, max 4000

## Dropped: copies of one photo filed under different classes

| Group | Photo | Folder |
|---|---|---|
| 95 | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (33).jpg | Bacterial Leaf Blight |
| 95 | Original Images/Leaf Blast/Leaf_blast  (289).jpg | Leaf Blast |
| 311 | Original Images/Brown Spot/Brown_spot  (32).jpg | Brown Spot |
| 311 | Original Images/Brown Spot/Brown_spot  (33).jpg | Brown Spot |
| 311 | Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (5).jpg | Healthy Rice Leaf |
| 554 | Original Images/Leaf Blast/Leaf_blast  (2).jpg | Leaf Blast |
| 554 | Original Images/Rice Hispa/Rice_hispa  (208).jpg | Rice Hispa |

## Near-copy pairs (look at a few by eye)

| Photo A | Photo B | Distance |
|---|---|---|
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (91).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (92).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (116).jpg | Original Images/Brown Spot/Brown_spot  (117).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (118).jpg | Original Images/Brown Spot/Brown_spot  (121).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (136).jpg | Original Images/Brown Spot/Brown_spot  (137).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (24).jpg | Original Images/Brown Spot/Brown_spot  (26).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (40).jpg | Original Images/Brown Spot/Brown_spot  (41).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (40).jpg | Original Images/Brown Spot/Brown_spot  (42).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (41).jpg | Original Images/Brown Spot/Brown_spot  (42).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (43).jpg | Original Images/Brown Spot/Brown_spot  (45).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (52).jpg | Original Images/Brown Spot/Brown_spot  (53).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (52).jpg | Original Images/Brown Spot/Brown_spot  (54).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (52).jpg | Original Images/Brown Spot/Brown_spot  (55).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (53).jpg | Original Images/Brown Spot/Brown_spot  (54).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (53).jpg | Original Images/Brown Spot/Brown_spot  (55).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (54).jpg | Original Images/Brown Spot/Brown_spot  (55).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (6).jpg | Original Images/Brown Spot/Brown_spot  (7).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (72).jpg | Original Images/Brown Spot/Brown_spot  (73).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (77).jpg | Original Images/Brown Spot/Brown_spot  (79).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (8).jpg | Original Images/Brown Spot/Brown_spot  (9).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (82).jpg | Original Images/Brown Spot/Brown_spot  (84).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (89).jpg | Original Images/Brown Spot/Brown_spot  (90).jpg | 0 |
| Original Images/Brown Spot/Brown_spot  (95).jpg | Original Images/Brown Spot/Brown_spot  (98).jpg | 0 |
| Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (18).jpg | Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (77).jpg | 0 |
| Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (19).jpg | Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (44).jpg | 0 |
| Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (72).jpg | Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (73).jpg | 0 |
| Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (79).jpg | Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (80).jpg | 0 |
| Original Images/Leaf Blast/Leaf_blast  (186).jpg | Original Images/Leaf Blast/Leaf_blast  (187).jpg | 0 |
| Original Images/Leaf Blast/Leaf_blast  (232).jpg | Original Images/Leaf Blast/Leaf_blast  (233).jpg | 0 |
| Original Images/Leaf Blast/Leaf_blast  (246).jpg | Original Images/Leaf Blast/Leaf_blast  (247).jpg | 0 |
| Original Images/Leaf Blast/Leaf_blast  (249).jpg | Original Images/Leaf Blast/Leaf_blast  (251).jpg | 0 |
| Original Images/Leaf Blast/Leaf_blast  (42).jpg | Original Images/Leaf Blast/Leaf_blast  (43).jpg | 0 |
| Original Images/Leaf Blast/Leaf_blast  (42).jpg | Original Images/Leaf Blast/Leaf_blast  (44).jpg | 0 |
| Original Images/Leaf Blast/Leaf_blast  (43).jpg | Original Images/Leaf Blast/Leaf_blast  (44).jpg | 0 |
| Original Images/Leaf Blast/Leaf_blast  (82).jpg | Original Images/Leaf Blast/Leaf_blast  (83).jpg | 0 |
| Original Images/Leaf scald/Leaf_scald  (109).jpg | Original Images/Leaf scald/Leaf_scald  (110).jpg | 0 |
| Original Images/Leaf scald/Leaf_scald  (115).jpg | Original Images/Leaf scald/Leaf_scald  (116).jpg | 0 |
| Original Images/Leaf scald/Leaf_scald  (115).jpg | Original Images/Leaf scald/Leaf_scald  (13).jpg | 0 |
| Original Images/Leaf scald/Leaf_scald  (116).jpg | Original Images/Leaf scald/Leaf_scald  (13).jpg | 0 |
| Original Images/Leaf scald/Leaf_scald  (117).jpg | Original Images/Leaf scald/Leaf_scald  (118).jpg | 0 |
| Original Images/Leaf scald/Leaf_scald  (121).jpg | Original Images/Leaf scald/Leaf_scald  (122).jpg | 0 |
| Original Images/Leaf scald/Leaf_scald  (177).jpg | Original Images/Leaf scald/Leaf_scald  (178).jpg | 0 |
| Original Images/Rice Hispa/Rice_hispa  (101).jpg | Original Images/Rice Hispa/Rice_hispa  (99).jpg | 0 |
| Original Images/Rice Hispa/Rice_hispa  (102).jpg | Original Images/Rice Hispa/Rice_hispa  (104).jpg | 0 |
| Original Images/Rice Hispa/Rice_hispa  (102).jpg | Original Images/Rice Hispa/Rice_hispa  (106).jpg | 0 |
| Original Images/Rice Hispa/Rice_hispa  (104).jpg | Original Images/Rice Hispa/Rice_hispa  (106).jpg | 0 |
| Original Images/Rice Hispa/Rice_hispa  (111).jpg | Original Images/Rice Hispa/Rice_hispa  (112).jpg | 0 |
| Original Images/Rice Hispa/Rice_hispa  (111).jpg | Original Images/Rice Hispa/Rice_hispa  (114).jpg | 0 |
| Original Images/Rice Hispa/Rice_hispa  (112).jpg | Original Images/Rice Hispa/Rice_hispa  (114).jpg | 0 |
| Original Images/Rice Hispa/Rice_hispa  (118).jpg | Original Images/Rice Hispa/Rice_hispa  (6).jpg | 0 |
| Original Images/Sheath Blight/Sheath_blight  (145).jpg | Original Images/Sheath Blight/Sheath_blight  (5).jpg | 0 |
| Original Images/Sheath Blight/Sheath_blight  (178).jpg | Original Images/Sheath Blight/Sheath_blight  (179).jpg | 0 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (132).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (133).jpg | 2 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (155).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (156).jpg | 2 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (54).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (55).jpg | 2 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (61).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (62).jpg | 2 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (93).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (94).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (100).jpg | Original Images/Brown Spot/Brown_spot  (103).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (104).jpg | Original Images/Brown Spot/Brown_spot  (107).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (106).jpg | Original Images/Brown Spot/Brown_spot  (107).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (112).jpg | Original Images/Brown Spot/Brown_spot  (113).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (112).jpg | Original Images/Brown Spot/Brown_spot  (114).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (113).jpg | Original Images/Brown Spot/Brown_spot  (114).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (118).jpg | Original Images/Brown Spot/Brown_spot  (119).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (118).jpg | Original Images/Brown Spot/Brown_spot  (120).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (119).jpg | Original Images/Brown Spot/Brown_spot  (121).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (120).jpg | Original Images/Brown Spot/Brown_spot  (121).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (156).jpg | Original Images/Brown Spot/Brown_spot  (229).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (24).jpg | Original Images/Brown Spot/Brown_spot  (25).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (25).jpg | Original Images/Brown Spot/Brown_spot  (26).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (3).jpg | Original Images/Brown Spot/Brown_spot  (4).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (34).jpg | Original Images/Brown Spot/Brown_spot  (35).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (36).jpg | Original Images/Brown Spot/Brown_spot  (37).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (38).jpg | Original Images/Brown Spot/Brown_spot  (39).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (46).jpg | Original Images/Brown Spot/Brown_spot  (48).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (49).jpg | Original Images/Brown Spot/Brown_spot  (50).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (49).jpg | Original Images/Brown Spot/Brown_spot  (51).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (5).jpg | Original Images/Brown Spot/Brown_spot  (6).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (5).jpg | Original Images/Brown Spot/Brown_spot  (7).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (50).jpg | Original Images/Brown Spot/Brown_spot  (51).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (58).jpg | Original Images/Brown Spot/Brown_spot  (59).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (60).jpg | Original Images/Brown Spot/Brown_spot  (61).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (61).jpg | Original Images/Brown Spot/Brown_spot  (63).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (64).jpg | Original Images/Brown Spot/Brown_spot  (65).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (66).jpg | Original Images/Brown Spot/Brown_spot  (68).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (75).jpg | Original Images/Brown Spot/Brown_spot  (76).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (75).jpg | Original Images/Brown Spot/Brown_spot  (77).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (75).jpg | Original Images/Brown Spot/Brown_spot  (79).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (76).jpg | Original Images/Brown Spot/Brown_spot  (77).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (76).jpg | Original Images/Brown Spot/Brown_spot  (78).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (76).jpg | Original Images/Brown Spot/Brown_spot  (79).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (77).jpg | Original Images/Brown Spot/Brown_spot  (78).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (78).jpg | Original Images/Brown Spot/Brown_spot  (79).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (80).jpg | Original Images/Brown Spot/Brown_spot  (81).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (80).jpg | Original Images/Brown Spot/Brown_spot  (82).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (80).jpg | Original Images/Brown Spot/Brown_spot  (83).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (80).jpg | Original Images/Brown Spot/Brown_spot  (84).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (81).jpg | Original Images/Brown Spot/Brown_spot  (83).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (81).jpg | Original Images/Brown Spot/Brown_spot  (85).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (83).jpg | Original Images/Brown Spot/Brown_spot  (85).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (86).jpg | Original Images/Brown Spot/Brown_spot  (91).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (87).jpg | Original Images/Brown Spot/Brown_spot  (88).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (87).jpg | Original Images/Brown Spot/Brown_spot  (91).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (89).jpg | Original Images/Brown Spot/Brown_spot  (93).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (90).jpg | Original Images/Brown Spot/Brown_spot  (93).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (91).jpg | Original Images/Brown Spot/Brown_spot  (92).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (94).jpg | Original Images/Brown Spot/Brown_spot  (95).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (94).jpg | Original Images/Brown Spot/Brown_spot  (96).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (94).jpg | Original Images/Brown Spot/Brown_spot  (98).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (95).jpg | Original Images/Brown Spot/Brown_spot  (96).jpg | 2 |
| Original Images/Brown Spot/Brown_spot  (96).jpg | Original Images/Brown Spot/Brown_spot  (98).jpg | 2 |
| Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (19).jpg | Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (75).jpg | 2 |
| Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (44).jpg | Original Images/Healthy Rice Leaf/Healthy_rice_leaf  (75).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (244).jpg | Original Images/Leaf Blast/Leaf_blast  (245).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (244).jpg | Original Images/Leaf Blast/Leaf_blast  (246).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (244).jpg | Original Images/Leaf Blast/Leaf_blast  (247).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (245).jpg | Original Images/Leaf Blast/Leaf_blast  (246).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (245).jpg | Original Images/Leaf Blast/Leaf_blast  (247).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (249).jpg | Original Images/Leaf Blast/Leaf_blast  (250).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (250).jpg | Original Images/Leaf Blast/Leaf_blast  (251).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (252).jpg | Original Images/Leaf Blast/Leaf_blast  (45).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (37).jpg | Original Images/Leaf Blast/Leaf_blast  (38).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (38).jpg | Original Images/Leaf Blast/Leaf_blast  (40).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (39).jpg | Original Images/Leaf Blast/Leaf_blast  (40).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (41).jpg | Original Images/Leaf Blast/Leaf_blast  (42).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (41).jpg | Original Images/Leaf Blast/Leaf_blast  (43).jpg | 2 |
| Original Images/Leaf Blast/Leaf_blast  (41).jpg | Original Images/Leaf Blast/Leaf_blast  (44).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (103).jpg | Original Images/Leaf scald/Leaf_scald  (104).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (104).jpg | Original Images/Leaf scald/Leaf_scald  (105).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (108).jpg | Original Images/Leaf scald/Leaf_scald  (109).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (108).jpg | Original Images/Leaf scald/Leaf_scald  (110).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (113).jpg | Original Images/Leaf scald/Leaf_scald  (114).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (115).jpg | Original Images/Leaf scald/Leaf_scald  (121).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (115).jpg | Original Images/Leaf scald/Leaf_scald  (122).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (116).jpg | Original Images/Leaf scald/Leaf_scald  (121).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (116).jpg | Original Images/Leaf scald/Leaf_scald  (122).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (117).jpg | Original Images/Leaf scald/Leaf_scald  (119).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (118).jpg | Original Images/Leaf scald/Leaf_scald  (119).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (119).jpg | Original Images/Leaf scald/Leaf_scald  (120).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (119).jpg | Original Images/Leaf scald/Leaf_scald  (121).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (119).jpg | Original Images/Leaf scald/Leaf_scald  (122).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (120).jpg | Original Images/Leaf scald/Leaf_scald  (14).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (121).jpg | Original Images/Leaf scald/Leaf_scald  (13).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (122).jpg | Original Images/Leaf scald/Leaf_scald  (13).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (171).jpg | Original Images/Leaf scald/Leaf_scald  (172).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (171).jpg | Original Images/Leaf scald/Leaf_scald  (84).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (69).jpg | Original Images/Leaf scald/Leaf_scald  (70).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (83).jpg | Original Images/Leaf scald/Leaf_scald  (84).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (85).jpg | Original Images/Leaf scald/Leaf_scald  (86).jpg | 2 |
| Original Images/Leaf scald/Leaf_scald  (90).jpg | Original Images/Leaf scald/Leaf_scald  (92).jpg | 2 |
| Original Images/Narrow Brown Leaf Spot/Narrow_brown_leaf_spot  (73).jpg | Original Images/Narrow Brown Leaf Spot/Narrow_brown_leaf_spot  (74).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (1).jpg | Original Images/Rice Hispa/Rice_hispa  (101).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (1).jpg | Original Images/Rice Hispa/Rice_hispa  (2).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (1).jpg | Original Images/Rice Hispa/Rice_hispa  (99).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (100).jpg | Original Images/Rice Hispa/Rice_hispa  (101).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (100).jpg | Original Images/Rice Hispa/Rice_hispa  (99).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (101).jpg | Original Images/Rice Hispa/Rice_hispa  (2).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (102).jpg | Original Images/Rice Hispa/Rice_hispa  (103).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (103).jpg | Original Images/Rice Hispa/Rice_hispa  (104).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (103).jpg | Original Images/Rice Hispa/Rice_hispa  (106).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (111).jpg | Original Images/Rice Hispa/Rice_hispa  (113).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (112).jpg | Original Images/Rice Hispa/Rice_hispa  (113).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (113).jpg | Original Images/Rice Hispa/Rice_hispa  (114).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (116).jpg | Original Images/Rice Hispa/Rice_hispa  (117).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (120).jpg | Original Images/Rice Hispa/Rice_hispa  (121).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (122).jpg | Original Images/Rice Hispa/Rice_hispa  (8).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (2).jpg | Original Images/Rice Hispa/Rice_hispa  (99).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (45).jpg | Original Images/Rice Hispa/Rice_hispa  (46).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (46).jpg | Original Images/Rice Hispa/Rice_hispa  (64).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (7).jpg | Original Images/Rice Hispa/Rice_hispa  (8).jpg | 2 |
| Original Images/Rice Hispa/Rice_hispa  (88).jpg | Original Images/Rice Hispa/Rice_hispa  (90).jpg | 2 |
| Original Images/Sheath Blight/Sheath_blight  (163).jpg | Original Images/Sheath Blight/Sheath_blight  (49).jpg | 2 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (100).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (99).jpg | 4 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (21).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (22).jpg | 4 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (71).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (72).jpg | 4 |
| Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (87).jpg | Original Images/Bacterial Leaf Blight/Bacterial_leaf_Blight  (88).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (1).jpg | Original Images/Brown Spot/Brown_spot  (187).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (1).jpg | Original Images/Brown Spot/Brown_spot  (2).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (101).jpg | Original Images/Brown Spot/Brown_spot  (102).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (104).jpg | Original Images/Brown Spot/Brown_spot  (105).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (104).jpg | Original Images/Brown Spot/Brown_spot  (106).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (108).jpg | Original Images/Brown Spot/Brown_spot  (109).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (109).jpg | Original Images/Brown Spot/Brown_spot  (111).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (109).jpg | Original Images/Brown Spot/Brown_spot  (114).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (111).jpg | Original Images/Brown Spot/Brown_spot  (112).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (113).jpg | Original Images/Brown Spot/Brown_spot  (115).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (118).jpg | Original Images/Brown Spot/Brown_spot  (122).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (119).jpg | Original Images/Brown Spot/Brown_spot  (120).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (121).jpg | Original Images/Brown Spot/Brown_spot  (122).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (186).jpg | Original Images/Brown Spot/Brown_spot  (240).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (187).jpg | Original Images/Brown Spot/Brown_spot  (2).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (22).jpg | Original Images/Brown Spot/Brown_spot  (23).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (27).jpg | Original Images/Brown Spot/Brown_spot  (28).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (28).jpg | Original Images/Brown Spot/Brown_spot  (29).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (43).jpg | Original Images/Brown Spot/Brown_spot  (47).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (44).jpg | Original Images/Brown Spot/Brown_spot  (48).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (45).jpg | Original Images/Brown Spot/Brown_spot  (47).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (52).jpg | Original Images/Brown Spot/Brown_spot  (56).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (53).jpg | Original Images/Brown Spot/Brown_spot  (56).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (54).jpg | Original Images/Brown Spot/Brown_spot  (56).jpg | 4 |
| Original Images/Brown Spot/Brown_spot  (55).jpg | Original Images/Brown Spot/Brown_spot  (56).jpg | 4 |
| … 252 more | | |
