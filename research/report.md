# Báo cáo kỹ thuật: nhận diện bệnh lúa từ ảnh lá, độ tin cậy khi đổi nguồn ảnh

> **Bản nháp.** Mọi con số lấy từ `results/*.md` (có tên file bên cạnh), các lệnh tái lập ở mục 8. Mục 4.9 sẽ được điền
> khi leave-one-source-out 5 nguồn (`loso-v4`) chạy xong.
> Không có phép đo nào trên ruộng Việt Nam được gán nhãn bởi chuyên gia; xem mục 5.

## 1. Câu hỏi nghiên cứu

| # | Câu hỏi | Trả lời ngắn (số ở mục 4) |
|---|---|---|
| RQ1 | Backbone nhẹ nào cân bằng tốt nhất giữa F1, calibration và độ trễ? | ResNet50 cao nhất (F1 0,945 ± 0,010, 56 ms/ảnh CPU); MobileNetV3-large gần nhất (0,924, 15 ms) |
| RQ2 | Temperature scaling có giúp calibration, trong miền và ngoài miền? | Trong miền: ECE 0,10 → 0,013. Ngoài miền: **temperature chọn trong miền làm ECE 0,17–0,60**; temperature fit trên nguồn lạ đưa ECE gộp về 0,13 |
| RQ3 | Policy từ chối (confidence, margin) hoạt động ra sao so với không từ chối, trong và ngoài miền? | Trong miền chấp nhận 68% ảnh với 0% sai; trên nguồn lạ gộp: chấp nhận 22% và **56% trong số đó sai**; không cặp ngưỡng nào giữ sai ≤ 30% |
| RQ4 | Policy từ chối được bao nhiêu ảnh bệnh lạ (ngoài 5 lớp)? | Ở 80% coverage trên nguồn huấn luyện, policy vẫn chấp nhận 26–48% ảnh bệnh lạ (ResNet50: 30%); với policy triển khai, chỉ 7% ảnh sâu hại Việt Nam lọt qua |
| RQ5 | Model huấn luyện trên một số nguồn đạt bao nhiêu trên nguồn chưa thấy? | **0,37–0,65** tùy nguồn (trung bình khoảng 0,5), trong khi trên test cùng nguồn là 0,92–0,99 |

## 2. Dữ liệu

Tất cả đều CC BY 4.0, ảnh chụp ở Bangladesh, trừ khi ghi khác. Tập huấn luyện chỉ gồm 3 nguồn đầu.

| Nguồn | Vai trò | Ảnh dùng | Ghi chú |
|---|---|---|---|
| Mendeley hx6f852hw4 v2 | train/val/test | 1.701 (1.181 trong 5 lớp) | 8 lớp gốc; chỉ dùng ảnh gốc, không dùng bản augment của dataset |
| RiceLeafBD Sylhet, kx9rx8p2mz | train / kiểm tra ngoài | 1.560 | ảnh điện thoại, không có Leaf Blast, không có Sheath Blight |
| RiceLeafBD Dhaka, sjkptpgv79 | train / kiểm tra ngoài | 3.150 | nhiều ảnh gần trùng; không có Bacterial Leaf Blight, Brown Spot |
| Sethy, Mendeley fwcj7stb8r (Ấn Độ) | kiểm tra ngoài | 5.842 file, 1.591 nhóm | 300×300 cắt từ một số ít ảnh gốc; không có Healthy, Sheath Blight |
| Daffodil, Mendeley g7tcwvshff | kiểm tra ngoài | 1.413 sau lọc | ảnh điện thoại; 40 nhóm ảnh bị lưu ở nhiều lớp khác nhau bị loại |
| BanglaRiceLeaf, Harvard Dataverse XAOBYW (CC0) | kiểm tra ngoài | 3.097 trong 5 lớp, 1.055 bệnh lạ | 640×480; không có Brown Spot; Bacterial Leaf Streak dùng làm bệnh lạ |
| Dhan-Shomadhan, Mendeley znsxdctwtt | kiểm tra ngoài | 669 trong 5 lớp, 404 bệnh lạ | nền trắng và nền ruộng; 11 nhóm ảnh lưu ở nhiều lớp bị loại; Tungro, Leaf Scald dùng làm bệnh lạ |
| Mendeley z4hx2v3ywc | kiểm tra ngoài | 223 nhóm | ảnh **toàn cây** trong ruộng, nhãn Rice Blast, không phải cận cảnh lá |
| Zenodo 8418217 (FPT Cần Thơ, Việt Nam) | kiểm tra ngoài (ngoài 5 lớp) | 3.154 | 10 loại **sâu hại**, nhãn do Viện Lúa ĐBSCL kiểm; không có bệnh |

Quy tắc chia: ảnh trùng hoặc gần trùng (pHash ≤ 6 bit) được gom nhóm, một nhóm không bao giờ nằm ở hai tập; khi giữ một nguồn
làm test, mọi ảnh thuộc nhóm chạm tới nguồn đó bị loại khỏi train. Các nguồn gồm nhiều bản cắt của cùng một ảnh chỉ giữ
một ảnh mỗi nhóm trong train và val (`--max-per-group 1`).

Không dùng: Mendeley dwtn3c6w6p (cùng ảnh với fwcj7stb8r: 4.680/4.684 ảnh có bản gần trùng), Mendeley zfwkkdj6dk (8,7 GB,
nguồn gốc không rõ), Hugging Face Project-AgML (suy ra từ Kaggle anshulm257, chưa kiểm).

## 3. Phương pháp

- **Mô hình:** transfer learning (ImageNet), hai giai đoạn (chỉ train head, rồi mở khóa toàn bộ với learning rate nhỏ);
  chọn epoch theo macro F1 trên val.
- **Calibration:** temperature scaling fit trên val (NLL).
- **Policy từ chối:** B0 không từ chối; B1 theo confidence; B2 theo confidence và margin (top-1 trừ top-2). Ngưỡng chọn trên val,
  đo lại trên test và trên ảnh bệnh lạ.
- **Đo khi đổi nguồn:** leave-one-source-out (huấn luyện trên các nguồn còn lại, test trên nguồn bị giữ); đánh giá ngoài
  miền trên nguồn chưa từng huấn luyện. Chỉ số: accuracy, macro F1 trên các lớp có mặt, ECE, NLL, AURC, bootstrap 95%.
- **Calibration cho nguồn lạ:** temperature fit trên câu trả lời của các nguồn bị giữ lại (`training.shift_calibration`).

## 4. Kết quả

### 4.1 Backbone (RQ1) — `results/benchmark-v1.md`, test cùng nguồn, 176 ảnh, 3 seed
| Model | Macro F1 | ECE | AURC | CPU ms/ảnh |
|---|---|---|---|---|
| ResNet50 | 0,945 ± 0,010 | 0,055 | 0,0120 | 56,4 |
| MobileNetV3-large | 0,924 ± 0,010 | 0,059 | 0,0126 | 14,9 |
| EfficientNet-B0 | 0,923 ± 0,019 | 0,092 | 0,0123 | 19,4 |
| MobileNetV2 | 0,897 ± 0,011 | 0,071 | 0,0230 | 14,6 |
| MobileNetV3-small | 0,861 ± 0,021 | 0,068 | 0,0325 | 7,6 |

Test chỉ 176 ảnh nên khoảng cách dưới ~0,02 không đủ để xếp hạng.

### 4.2 Đổi nguồn ảnh (RQ5) — `results/loso-v1.md`, `loso-v2.md`, `loso-probe.md`
Accuracy trên nguồn bị giữ lại (một seed): xem bảng trong `README.md`. Tóm tắt: sáu cách làm (fine-tune MobileNetV2, ResNet50
với augmentation mạnh, bốn linear probe trên đặc trưng đóng băng DINOv2/CLIP/ResNet50) đều chỉ đạt 0,23–0,63; không cách nào
khá hơn rõ rệt (chênh dưới 0,1 trên một seed).

### 4.2b Bảy nguồn, bỏ nền giấy, cân bằng nguồn — `results/loso-v5.md`, `loso-v6.md`, `loso-v6b.md`
Leave-one-source-out trên 7 nguồn (thêm BanglaRiceLeaf, Dhan-Shomadhan), ResNet50, công thức của 0.1.0, một seed mỗi lượt.
v5 = công thức đó; v6 = v5 + bỏ nền giấy (`--paper-background replace`) + cân bằng nguồn trong từng lớp (`--balance
source-class`); v6b = v5 + chỉ cân bằng. Cột 0.1.0 là model 0.1.0 (train trên hx6, kx9, sjk) chấm trên cùng nguồn.

| Nguồn bị giữ | 0.1.0 | v5 | v6 | v6b |
|---|---|---|---|---|
| BanglaRiceLeaf | 0,589 | 0,637 | 0,643 | 0,591 |
| Dhan-Shomadhan | 0,256 | 0,285 | 0,291 | 0,281 |
| Sethy | 0,634 | 0,694 | 0,646 | 0,622 |
| Daffodil | 0,624 | 0,649 | 0,659 | 0,678 |
| **trung bình** | **0,526** | **0,566** | **0,560** | **0,543** |

- Thêm nguồn giúp khoảng +4 điểm, chủ yếu ở Leaf Blast (recall 0,06 → 0,35 trên BanglaRiceLeaf, 0,05 → 0,39 trên Sethy).
- Bỏ nền giấy và cân bằng **không giúp**: v6 ngang v5, chỉ cân bằng (v6b) còn kém hơn. Chênh lệch vài điểm trên một seed
  chưa đủ để kết luận theo hướng nào, nhưng không có dấu hiệu cải thiện.
- Ba nguồn (Daffodil, RiceLeafBD Dhaka, Dhan-Shomadhan) chụp lá trên giấy, mà trên giấy gần như chỉ có Leaf Blast, Sheath
  Blight, Healthy. Ảnh nền trắng của Dhan-Shomadhan bị gọi là Leaf Blast gần hết (Brown Spot 0/87, Sheath Blight 4/210)
  **kể cả khi đã bỏ giấy** (v6): đường tắt không nằm ở điểm ảnh nền mà ở cách trình bày (một lá đơn lẻ, mảnh, cắt rời;
  ảnh 4160 px thu nhỏ còn vết bệnh vài điểm ảnh). Ảnh ruộng của nguồn này chỉ đúng 3–5% ở cả ba bản.
- Model gộp 7 nguồn (`final-v2`) không còn bộ lá nào chưa thấy để chấm; ước lượng trung thực là trung bình v5. Trên ảnh
  sâu hại Việt Nam nó vẫn tự tin trung bình 0,81 với temperature cùng nguồn (0,49), nên phải hiệu chỉnh trên nguồn lạ như
  0.1.0 trước khi dùng.

### 4.3 Calibration khi đổi nguồn (RQ2) — `results/shift-v1.md`
Trên 4.343 ảnh của ba nguồn bị giữ lại: accuracy 0,48; với temperature cùng nguồn (0,39–0,55) độ tự tin trung bình trên
nguồn hx6 là 0,97 trong khi accuracy 0,37 (ECE 0,60). Temperature fit trên nguồn lạ = **1,87**; ECE gộp 0,13.

### 4.4 Độ tin cậy có xếp đúng thứ tự không? (RQ3) — `results/shift-v1.md`
Tỉ lệ sai trong số câu trả lời tự tin nhất (với T = 1,87):

| Nguồn bị giữ | 1% tự tin nhất | 5% | 20% | tất cả |
|---|---|---|---|---|
| gộp | 47% | 56% | 56% | 52% |
| hx6 | 50% | 56% | 63% | 63% |
| kx9 | 10% | 14% | 18% | 44% |
| sjk | 32% | 23% | 30% | 49% |

Trên kx9 và sjk, confidence phân biệt được đúng/sai; trên hx6 thì không. Vì tác dụng phụ thuộc nguồn, **không có ngưỡng nào cam kết
được tỉ lệ sai trên nguồn mới** (không cặp nào đạt ≤ 30% sai với ≥ 20 ảnh được chấp nhận).

### 4.5 Model cuối 0.1.0 (ResNet50, ba nguồn) — `results/final-v1.md`, `README.md`
Macro F1 0,979 ± 0,005 trên test gộp 656 ảnh (2 seed), ECE 0,013 với temperature cùng nguồn (0,49); artifact dùng temperature
1,87. Seed xuất ra chọn theo F1 trên val.

### 4.6 Model 0.1.0 trên nguồn chưa từng thấy — `results/external-v0.1.0.md`
| Nguồn | Accuracy | Một ảnh mỗi nhóm | Điểm yếu |
|---|---|---|---|
| Sethy (Ấn Độ, 300×300) | 0,634 | 0,651 | recall Leaf Blast 0,045 (582 ảnh gọi là Bacterial Leaf Blight) |
| Daffodil (Bangladesh, điện thoại) | 0,624 | 0,567 | recall Bacterial Leaf Blight 0,00; Leaf Blast 0,32 (300 ảnh gọi là Healthy) |

Policy triển khai (confidence ≥ 0,60, margin ≥ 0,20) trên hai nguồn này chấp nhận 42% và 34% ảnh với 6% và 21% sai. Trên nguồn Sethy
confidence xếp đúng thứ tự khá tốt, khác với hx6.

### 4.7 Ảnh Việt Nam không phải bệnh lá — `results/external-vn-pest-v0.1.0.md`
3.154 ảnh sâu hại ở ĐBSCL: policy chấp nhận 7% (độ tự tin trung bình 0,42); model gọi chủ yếu là Bacterial Leaf Blight (33%) và
Brown Spot (24%). Nghĩa là ảnh sâu hại hầu như không "đạt ngưỡng", nhưng vẫn bị gán nhãn một bệnh lá.

### 4.8 Ảnh toàn cây, không phải cận cảnh lá — `results/external-whole-plant-v0.1.0.md`
223 ảnh (nhãn Rice Blast) chụp cả bụi lúa trong nước: 76% bị gọi là Healthy, 4,5% là Leaf Blast. Không phải recall bệnh
(lesion không đọc được ở 224 px) mà là hành vi khi người dùng chụp từ xa.

### 4.9 Thêm nguồn dữ liệu có cải thiện không? — *chờ `results/loso-v4.md`, `results/shift-v2.md`*
Leave-one-source-out với 5 nguồn (hx6, kx9, sjk, Sethy, Daffodil), cùng công thức loso-v2, một ảnh mỗi nhóm trong train/val.
Bảng so sánh với 3 nguồn sẽ điền ở đây; bản 6 nguồn (thêm Paddy Doctor) chờ token Kaggle.

## 5. Hạn chế và mối đe dọa tính hợp lệ

1. **Không có ảnh bệnh lúa Việt Nam được gán nhãn.** Mọi ảnh bệnh đều từ Bangladesh và Ấn Độ; các số liệu không chuyển trực tiếp sang ruộng Việt Nam.
2. **Mỗi ô một seed** trong đo khi đổi nguồn; chênh dưới ~0,1 không đủ để xếp hạng các cách làm.
3. **Nhãn nguồn kém chắc:** Daffodil có ảnh cùng nội dung bị lưu ở nhiều lớp; Sethy là cắt từ ít ảnh gốc nên số mẫu độc lập nhỏ hơn số file.
4. **Các nguồn không độc lập hoàn toàn:** nhiều dataset do cùng một nhóm tác giả; đã kiểm trùng bằng pHash nhưng không loại được giống lúa,
   mùa vụ hay thiết bị chung.
5. **Bộ phân loại đóng 5 lớp:** bệnh ngoài 5 lớp và sâu hại luôn bị gán một nhãn bệnh.
6. **Test cùng nguồn nhỏ (176 ảnh)** trong benchmark backbone.

## 6. Hệ quả cho hệ thống

- Người duyệt (Human Review) là bắt buộc; kết quả AI chỉ là bằng chứng. `passedPolicy` là quy ước hiển thị, không phải xác suất đúng.
- Màn chụp cần hướng dẫn "một lá, cận cảnh"; ảnh toàn cây cho kết quả không đáng tin (mục 4.8).
- Temperature trong artifact là 1,87 để xác suất hiển thị khớp độ chính xác khi gặp nguồn lạ; trên ảnh giống dữ liệu train xác suất sẽ thấp hơn thực tế.

## 7. Việc còn lại để kết luận được về Việt Nam

Ảnh lá lúa chụp ở ruộng Việt Nam, cận cảnh, nhiều điện thoại, nhãn do người có chuyên môn gán (xem `docs/VN_TEST_SET.md`). Với tối thiểu 25 ảnh
mỗi lớp thì sai số recall khoảng ±15–20%.

## 8. Tái lập

```
python -m training.sweep --group benchmark-v1 ...        # mục 4.1 (README)
python -m training.pool --name pool-hold-hx6 --holdout mendeley-hx6f852hw4-v2 --sources ...
python -m training.shift_calibration --runs runs/<hold-hx6> runs/<hold-kx9> runs/<hold-sjk> --name shift-v1
python -m training.external --run runs/<run> --source <key> --temperature 1.8672 --policy 0.60 0.20 --tag _shift
```
Các split (`splits/*.csv`) nằm trong repo; ảnh thô trong `data/raw/` (gitignored). Model: GitHub Release `v0.1.0`.
