# AgriSage AI Service — chẩn đoán bệnh lá lúa

Model phân loại ảnh lá lúa (PyTorch, transfer learning) và service FastAPI mà backend AgriSage gọi qua `IAiDiagnosisClient`.

Phạm vi production: 5 lớp, mã trùng với `diseases.code` của backend.

| Mã | Bệnh |
|---|---|
| `LEAF_BLAST` | Đạo ôn |
| `BACTERIAL_LEAF_BLIGHT` | Bạc lá |
| `BROWN_SPOT` | Đốm nâu |
| `SHEATH_BLIGHT` | Khô vằn |
| `HEALTHY` | Lá khỏe |

## Nguyên tắc
- Service chỉ trả **xác suất đã calibrate** (temperature scaling) kèm top-k. Service **không** quyết định ACCEPTED hay INCONCLUSIVE.
- Backend áp ngưỡng `minimum_confidence` và `minimum_margin` lấy từ dòng `ai_policy_configs` đang ACTIVE. Vì vậy đổi ngưỡng không cần train lại, và mỗi inference ghi lại policy đã dùng.
- Kết quả AI chỉ là bằng chứng. Mọi ca đều qua Human Review (`can_review_ai`) trước khi có gợi ý thuốc hay sản phẩm.
- Không train trên tập test; không chọn ngưỡng bằng tập test.

## Cài đặt (Windows, Python 3.11)
```
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
```

Cài PyTorch đúng với máy:
- **GPU NVIDIA** (xem bản CUDA driver hỗ trợ bằng `nvidia-smi`): `pip install torch==2.14.1 torchvision==0.29.1 --index-url https://download.pytorch.org/whl/cu130`. Driver cũ hơn thì dùng `cu126` thay cho `cu130`.
- **Không có GPU** (chỉ chạy service hoặc test): `pip install torch==2.14.1 torchvision==0.29.1 --index-url https://download.pytorch.org/whl/cpu`.

Sau đó cài các thư viện còn lại:
```
pip install -r requirements-dev.txt
python -m pytest
```

## Train
```
python -m training.download --source mendeley-hx6f852hw4-v2
python -m training.prepare  --source mendeley-hx6f852hw4-v2
python -m training.train    --split splits/mendeley-hx6f852hw4-v2-v1.csv --arch mobilenet_v2
```

1. **`download`** tải ảnh gốc (1,66 GB) vào `data/raw/` rồi kiểm tra sha256. Thư mục `data/` không đưa vào git.
2. **`prepare`** kiểm tra dataset, gom ảnh trùng và gần trùng vào một nhóm, rồi chia train/val/test theo nhóm.
   - Kết quả là `splits/<source>-v1.csv` kèm báo cáo `.md`, cả hai được commit để cả nhóm train trên **cùng một cách chia**.
   - Clone mới về thì split đã có sẵn: lệnh này chỉ tạo cache ảnh thu nhỏ trong `data/cache/` và kiểm tra ảnh tải về khớp với split.
3. **`train`** chạy 2 giai đoạn: train phần đầu (head) với backbone đóng băng, rồi fine-tune toàn bộ. Epoch được giữ là epoch có macro F1 trên val tốt nhất. Kết thúc, lệnh tự chạy `training.evaluate`.
   - Kết quả nằm ở `runs/<thời gian>-<arch>/`: `report.md`, `metrics.json`, `confusion_test.png`, `risk_coverage_test.png`.
   - `--arch` nhận một trong: `mobilenet_v2`, `mobilenet_v3_small`, `mobilenet_v3_large`, `efficientnet_b0`, `resnet50`.
   - Xem các tham số khác bằng `python -m training.train -h`.
   - `--workers` mặc định 0. Trên Windows, mỗi tiến trình nạp dữ liệu tốn khoảng 1 GB RAM, trong khi ảnh trong cache đã nhỏ nên tải trong tiến trình chính là đủ nhanh.
   - GPU 4 GB chạy được `--batch-size 32`. Nếu báo hết bộ nhớ GPU thì giảm xuống 16.

`report.md` gồm:
- macro F1 và precision, recall, F1 cho từng lớp;
- confusion matrix;
- NLL và ECE trước và sau calibration;
- các cặp ngưỡng (confidence, margin) gợi ý cho từng mức rủi ro mục tiêu. Ngưỡng được chọn trên val, đo lại trên test, kèm tỉ lệ ảnh **bệnh ngoài phạm vi** (Leaf Scald, Narrow Brown Leaf Spot, Rice Hispa; model chưa từng thấy) mà policy vẫn chấp nhận.

## Thí nghiệm nhiều lần chạy và đánh giá ngoài miền

**Benchmark nhiều kiến trúc và seed** (mỗi lần chạy là một tiến trình riêng, chạy lại cùng lệnh thì bỏ qua các lần đã xong):
```
python -m training.latency                    # tham số, dung lượng, ms/ảnh trên CPU và GPU -> results/latency.json
python -m training.sweep --group benchmark-v1 --split splits/mendeley-hx6f852hw4-v2-v1.csv     --archs mobilenet_v2 mobilenet_v3_small mobilenet_v3_large efficientnet_b0 resnet50 --seeds 1 2 3     --variant "base=--batch-size 16"
python -m training.compare --group benchmark-v1   # mean ± sd theo seed -> results/benchmark-v1.md
```
`--variant NAME="--flag value"` thêm biến thể (ví dụ `--input-size 288`, `--class-weights none`). Mỗi lần chạy ghi git
commit, checksum của file split và seed vào `config.json`.

**Đánh giá ngoài miền** (dataset khác nơi chụp, camera, mùa; không bao giờ train hay chọn ngưỡng trên chúng):
```
python -m training.download --source mendeley-kx9rx8p2mz-v1
python -m training.download --source mendeley-sjkptpgv79-v1
python -m training.prepare  --source mendeley-kx9rx8p2mz-v1      # kiểm tra, gom ảnh trùng, tạo cache
python -m training.prepare  --source mendeley-sjkptpgv79-v1
python -m training.external --run runs/<run> --source mendeley-kx9rx8p2mz-v1 mendeley-sjkptpgv79-v1
```
Temperature và ngưỡng lấy từ chính `metrics.json` của run (đã chọn trên val của nguồn). Báo cáo gồm accuracy, recall
từng lớp, tỉ lệ ảnh bệnh lạ vẫn bị chấp nhận, và số ảnh trùng với ảnh nguồn. Ảnh Việt Nam: xem
[docs/VN_TEST_SET.md](docs/VN_TEST_SET.md).

**Gộp nhiều nguồn và bỏ một nguồn ra làm test** (leave-one-source-out):
```
python -m training.pool --name pool-hold-hx6 --holdout mendeley-hx6f852hw4-v2     --sources mendeley-hx6f852hw4-v2 mendeley-kx9rx8p2mz-v1 mendeley-sjkptpgv79-v1
python -m training.train --split splits/pool-hold-hx6.csv --arch mobilenet_v2
```
Các bản sao của một ảnh được gom nhóm xuyên các nguồn, và mọi ảnh thuộc nhóm có ảnh test đều bị loại khỏi tập train.
Các split `pool-hold-*.csv` và `pool-all.csv` đã nằm trong repo.

> Đo thực tế: model train trên một dataset đạt accuracy 0,92 trên test cùng nguồn nhưng chỉ 0,49–0,58 trên hai dataset
> ngoài miền (xem `results/external-baseline-mobilenet_v2.md`). Đừng dùng điểm trên test cùng nguồn để nói về chất
> lượng ngoài đồng ruộng.

**Kết quả leave-one-source-out** (một seed; accuracy trên nguồn bị giữ lại). Không cách nào thử được đưa việc nhận
đúng loại bệnh trên nguồn ảnh khác lên mức dùng được:

| Cách làm | Giữ lại hx6 | Giữ lại kx9 | Giữ lại sjk | Bảng |
|---|---|---|---|---|
| mobilenet_v2, fine-tune, gộp 2 nguồn còn lại | 0,41 | 0,49 | 0,38 | `results/loso-v1.md` |
| resnet50, fine-tune, augmentation mạnh + label smoothing 0,1 | 0,37 | 0,56 | 0,51 | `results/loso-v2.md` |
| DINOv2-base, đặc trưng đóng băng + linear probe | 0,40 | 0,43 | 0,63 | `results/loso-probe.md` |
| CLIP ViT-B/16, đặc trưng đóng băng + linear probe | 0,43 | 0,43 | 0,23 | `results/loso-probe.md` |
| DINOv2-small, đặc trưng đóng băng + linear probe | 0,37 | 0,41 | 0,51 | `results/loso-probe.md` |
| ResNet50 (ImageNet), đặc trưng đóng băng + linear probe | 0,30 | 0,28 | 0,28 | `results/loso-probe.md` |

Accuracy cùng nguồn của các model fine-tune là 0,92–0,99. Rút ra hai điều: (1) kết luận về loại bệnh phải do người
duyệt (Human Review) quyết, và không thể nói độ chính xác ngoài đồng ruộng Việt Nam khi chưa có ảnh Việt Nam được gán
nhãn; (2) temperature chọn trên val cùng nguồn không sửa được việc quá tự tin khi đổi nguồn (ECE ngoài miền 0,17–0,60).
Mỗi ô chỉ một seed, nên chênh lệch dưới khoảng 0,1 chưa đủ để xếp hạng các cách làm.

Với **7 nguồn** (thêm Sethy, Daffodil, BanglaRiceLeaf, Dhan-Shomadhan; `research/report.md` §4.2b), ResNet50 cùng công
thức đạt trung bình **0,57** trên nguồn bị giữ lại (0,64 / 0,29 / 0,69 / 0,65 cho BanglaRiceLeaf / Dhan-Shomadhan /
Sethy / Daffodil), so với 0,53 của model 0.1.0 trên cùng ảnh. Bỏ nền giấy và cân bằng nguồn (`--paper-background`,
`--balance`) không cải thiện thêm.

## Model 0.2.0 (đang dùng, thay 0.1.0)

ResNet50, cùng công thức 0.1.0, huấn luyện trên **cả bảy nguồn** (`splits/pool7-all.csv`: 6.790 ảnh train, 1.468 val,
2.110 test; một ảnh mỗi nhóm gần trùng), một seed (`results/final-v2.md`). Run `20261017-201448-resnet50-final-v2.pool.s1`.

| | Kết quả |
|---|---|
| Macro F1 test, cùng 7 nguồn | 0,984 (CI 95% 0,978–0,989) |
| Accuracy trên nguồn **chưa thấy** (leave-one-source-out cùng công thức, `results/loso-v5.md`) | **0,57** trung bình (0,29–0,69) |
| Độ trễ CPU | 56 ms/ảnh |

- **Temperature = 1,39**, fit trên câu trả lời của 4 nguồn bị giữ lại (`results/shift-v2.md`; ECE gộp 0,04). Temperature
  cùng nguồn là 0,49: với nó model báo tự tin trung bình 0,81 cả trên ảnh sâu hại Việt Nam.
- **Lần này độ tự tin có ích trên nguồn lạ, trừ Dhan-Shomadhan:** trong 20% câu trả lời tự tin nhất, 4–13% sai ở
  BanglaRiceLeaf / Sethy / Daffodil, nhưng 60% ở Dhan-Shomadhan.
- **`policy-2`: confidence ≥ 0,77** (margin ≥ 0,20 không thêm điều kiện nào khi confidence ≥ 0,77). Chọn cho mục tiêu
  ≤ 10% sai trên nguồn lạ gộp: chấp nhận 26% ảnh, 9,7% trong số đó sai, và vẫn chấp nhận 15% ảnh bệnh ngoài 5 lớp. Chọn
  trên hai nguồn rồi áp lên nguồn thứ ba thì sai 3–21%, riêng Dhan-Shomadhan 65%. Vì vậy mọi ca vẫn do người duyệt.
- Ảnh chụp **cả cây** (Mendeley z4hx2v3ywc) chỉ đúng 7%: model dành cho ảnh chụp gần một lá.
- Kiểm tra artifact: `training.verify_artifact`, 60 ảnh test, trùng lớp 100%, lệch xác suất trung bình 0,007.

```
python -m training.export --run runs/20261017-201448-resnet50-final-v2.pool.s1 --version 0.2.0 --shift-calibration results/shift-v2.json
```

## Model 0.1.0 (đã thay bằng 0.2.0)

ResNet50, augmentation mạnh, label smoothing 0,1, huấn luyện trên **cả ba nguồn** (`splits/pool-all.csv`: 3.032 ảnh
train, 655 val, 656 test), hai seed (`results/final-v1.md`):

| | Macro F1 test (cùng 3 nguồn) | ECE sau temperature | Độ trễ CPU |
|---|---|---|---|
| ResNet50, hai seed | 0,979 ± 0,005 | 0,013 | 56 ms/ảnh |

- **Vì sao ResNet50:** F1 cao nhất (0,945) và AURC ngang nhóm đầu trong `results/benchmark-v1.md` (5 kiến trúc × 3
  seed); accuracy ngoài miền không kém MobileNetV2 trong leave-one-source-out (0,37/0,56/0,51 so với 0,41/0,49/0,38). 56 ms/ảnh trên CPU là đủ cho một cửa hàng. MobileNetV3-large
  (15 ms) chưa được đo ngoài miền nên chưa chọn. Seed xuất ra được chọn theo F1 trên **val** (0,9836 so với 0,9773).
- **Temperature = 1,87**, không phải 0,49 như trên val cùng nguồn. 1,87 được fit trên các câu trả lời của các nguồn bị
  giữ lại (`results/shift-v1.md`, `training.shift_calibration`): với temperature cùng nguồn, model báo tự tin 0,97 trên
  nguồn có accuracy 0,37. Hệ quả: xác suất hiển thị trên ảnh giống dữ liệu train thấp hơn thực tế (trung bình 0,63 so
  với accuracy 0,98); trên nguồn lạ nó gần đúng hơn (tự tin trung bình 0,46, accuracy 0,48, ECE 0,13 thay vì 0,17–0,60).
- **Ngưỡng policy là quy ước hiển thị, không phải cam kết độ tin cậy.** `policy-1`: confidence ≥ 0,60 và margin ≥ 0,20.
  Trên val cùng nguồn nó chấp nhận 68% ảnh với 0% sai; trên các nguồn lạ gộp lại chấp nhận 22% ảnh và 56% trong số đó sai
  (21% trên kx9, 25% trên sjk với chỉ 36 ảnh được chấp nhận, 64% trên hx6). Không cặp ngưỡng nào giữ sai ≤ 30% trên nguồn lạ. Vì vậy mọi ca vẫn do người
  duyệt, và không được trình bày "đạt ngưỡng" như một độ chính xác.
- Ảnh bệnh ngoài 4 bệnh (Leaf Scald...) vẫn bị gán nhãn một trong 5 lớp, đôi khi với confidence cao (ví dụ 0,64): đây là
  giới hạn đã biết của bộ phân loại đóng 5 lớp.
- Kiểm tra artifact trả lời giống run: `python -m training.verify_artifact --artifact artifacts/agrisage-rice-classifier-0.1.0
  --run runs/<run>` (60 ảnh test gốc: trùng lớp 100%, lệch xác suất trung bình 0,008).

```
python -m training.export --run runs/<run> --version 0.1.0 --shift-calibration results/shift-v1.json
```

## Export model
```
python -m training.export --run runs/<run> --version 0.1.0
```

Lệnh tạo `artifacts/agrisage-rice-classifier-0.1.0/`:
- `model.pt`: chỉ có weights;
- `manifest.json`: kiến trúc, nhãn, kích thước ảnh, temperature, sha256, split và commit đã dùng;
- `metrics.json` và `report.md`.

Mỗi phiên bản là một thư mục, không ghi đè. `manifest.json` chứa đủ thông tin để điền dòng `ai_models` ở backend. Chia sẻ model qua GitHub Release, không commit vào git.

## Chạy service
```
# Chưa có model: trả kết quả GIẢ nhưng lặp lại được, mọi phản hồi có "stub": true
set AI_STUB=1
uvicorn agrisage_ai.service.main:app --port 8001

# Có model
set AI_ARTIFACT_DIR=artifacts\agrisage-rice-classifier-0.2.0
uvicorn agrisage_ai.service.main:app --port 8001
```

Hoặc dùng script cho Windows (đọc `AI_API_KEY` từ biến môi trường):
```
.\scripts\serve.ps1 -Artifact artifacts\agrisage-rice-classifier-0.2.0
.\scripts\serve.ps1 -Stub
```

Docker (chỉ chạy service, CPU, không có code train hay dataset):
```
docker build -t agrisage-ai .
docker run --rm -p 8001:8001 -e AI_API_KEY=change-me     -v "%cd%\artifacts\agrisage-rice-classifier-0.2.0:/models/current:ro" agrisage-ai
```
`Dockerfile` chưa được build thử trên máy phát triển (Docker Desktop không chạy, ổ C còn ít chỗ): build lần đầu trên
máy demo rồi kiểm `curl localhost:8001/health`.

Tải một model đã phát hành lên máy chủ không có repo train: `python scripts/fetch_model.py --url <asset .zip> --sha256 <hex>`. Repo này private nên cần `GITHUB_TOKEN` (quyền đọc repo); script tự đổi URL release của github.com sang URL API và kiểm sha256 trước khi giải nén. Model 0.2.0: https://github.com/Capstone-Project-AgriSage/AI-Service/releases/tag/v0.2.0 (0.1.0: tag v0.1.0).

Tài liệu API tự sinh có ở http://localhost:8001/docs.

| Biến môi trường | Mặc định | Ý nghĩa |
|---|---|---|
| `AI_ARTIFACT_DIR` | — | Thư mục model đã export |
| `AI_STUB` | tắt | `1` để chạy không cần model (chỉ dùng khi phát triển) |
| `AI_API_KEY` | — | Có giá trị thì `/v1/*` bắt buộc header `X-Api-Key`. Backend giữ key này như một secret. |
| `AI_MAX_UPLOAD_BYTES` | 10485760 | Dung lượng ảnh tối đa |
| `AI_MAX_TOP_K` | 5 | Giới hạn `top_k` |
| `AI_DEVICE` | `cpu` | `cuda` hoặc `auto` nếu máy chủ có GPU |

Không có `AI_ARTIFACT_DIR` và cũng không có `AI_STUB` thì service từ chối khởi động. Như vậy server cấu hình sai không thể âm thầm trả chẩn đoán giả.

## Hợp đồng với backend
`POST /v1/inference` gửi dạng `multipart/form-data` với các trường:
- `image` (bắt buộc): JPEG, PNG hoặc WEBP;
- `top_k` (mặc định 3);
- `case_id` (tùy chọn, chỉ để ghi log).

```json
{
  "predicted_class_label": "LEAF_BLAST",
  "confidence": 0.842113,
  "raw_confidence": 0.913020,
  "top_predictions": [
    {"class_label": "LEAF_BLAST", "confidence": 0.842113},
    {"class_label": "BROWN_SPOT", "confidence": 0.101554},
    {"class_label": "HEALTHY", "confidence": 0.031090}
  ],
  "model_name": "agrisage-rice-classifier",
  "model_version": "0.1.0",
  "inference_duration_ms": 83,
  "stub": false
}
```
Các số trên chỉ minh họa.

- Ánh xạ sang `AiPredictionResult`:
  - `predicted_class_label` vào `PredictedClassLabel`;
  - `confidence` vào `Confidence`;
  - `top_predictions` vào `TopPredictions`;
  - `model_version` vào `ModelVersion`;
  - `inference_duration_ms` vào `InferenceDurationMs`.
- `raw_confidence` và `stub` có thể lưu vào `ai_inferences.raw_output`.
- `margin` bằng xác suất top-1 trừ top-2, backend tự tính từ `top_predictions`, nên cần `top_k ≥ 2`.
- Các mã lỗi: `415` sai định dạng, `413` ảnh quá lớn, `422` không phải ảnh đọc được hoặc tham số sai, `401` sai `X-Api-Key`. Backend coi mọi phản hồi không phải 2xx là inference FAILED.
- `GET /v1/model-info` trả thông tin model đang chạy (name, version, architecture, class_labels, temperature, metrics). `GET /health` dùng cho health check.

## Dữ liệu và ghi công
Dataset chính: Hasan, M.; Khatun, S.; Raihan, M. A.; et al. (2023). *Rice Leaf Bacterial and Fungal Disease Dataset*, Mendeley Data, V2. doi:10.17632/hx6f852hw4.2, giấy phép CC BY 4.0. Ảnh chụp tại Bangladesh. Đây là giới hạn đã biết: độ chính xác trên ảnh ruộng Việt Nam phải đo riêng.

Chỉ dùng **ảnh gốc** của dataset, không dùng ảnh augment có sẵn: augment sau khi chia tập là cách duy nhất để các bản sao của một ảnh không rơi vào hai tập khác nhau.

Các nguồn khác (CC BY 4.0 trừ khi ghi khác, khai báo trong `training/sources.py`, ảnh thô nằm ngoài git):

| Nguồn | Dùng để | Ghi chú |
|---|---|---|
| RiceLeafBD Sylhet, Mendeley kx9rx8p2mz; RiceLeafBD Dhaka, Mendeley sjkptpgv79 | huấn luyện model cuối và kiểm tra ngoài | Bangladesh, ảnh điện thoại ngoài ruộng |
| Sethy, Mendeley fwcj7stb8r (Ấn Độ) | kiểm tra ngoài | 300×300, chỉ khoảng 1.600 nhóm ảnh độc lập trong 5.900 file |
| Daffodil, Mendeley g7tcwvshff (Bangladesh) | kiểm tra ngoài | chỉ ảnh gốc; ảnh lưu ở nhiều lớp bị loại |
| BanglaRiceLeaf, Harvard Dataverse doi:10.7910/DVN/XAOBYW (Bangladesh, CC0) | kiểm tra ngoài, thử gộp 7 nguồn | 4.152 ảnh 640×480; không có Brown Spot; Bacterial Leaf Streak làm bộ bệnh lạ |
| Dhan-Shomadhan, Mendeley znsxdctwtt (Bangladesh) | kiểm tra ngoài, thử gộp 7 nguồn | 1.106 ảnh nền trắng và nền ruộng; Tungro, Leaf Scald làm bộ bệnh lạ |
| Mendeley z4hx2v3ywc | kiểm tra khoảng cách chụp | ảnh toàn cây, không phải cận cảnh lá |
| Zenodo 8418217, Quach et al. (FPT Cần Thơ, Việt Nam) | kiểm tra ngoài 5 lớp | 3.154 ảnh **sâu hại** ĐBSCL, Viện Lúa ĐBSCL kiểm nhãn |
| Paddy Doctor (Kaggle, Ấn Độ) | chưa tải | cần token Kaggle và chấp nhận điều khoản cuộc thi; giấy phép chưa xác nhận |

Đã loại: Mendeley dwtn3c6w6p (cùng ảnh với fwcj7stb8r), zfwkkdj6dk (8,7 GB, nguồn gốc không rõ). Báo cáo kỹ thuật: `research/report.md`.

## Cấu trúc
```
agrisage_ai/            dùng chung cho train và service
  labels.py             5 lớp, thứ tự output
  images.py             đọc ảnh an toàn, tiền xử lý dùng chung
  calibration.py        softmax/temperature, ECE, margin (numpy)
  models.py             backbone + head, đóng/mở băng
  artifact.py           lưu/nạp model theo phiên bản, kiểm sha256
  service/              FastAPI: config, schemas, predictor, main
training/
  sources.py            dataset đã biết, giấy phép, ánh xạ thư mục → lớp, vai trò (internal / external)
  download.py           tải + kiểm sha256 + giải nén (zip, rar)
  prepare.py            kiểm tra, gom trùng, chia tập, cache
  pool.py               gộp nhiều nguồn, bỏ một nguồn ra làm test
  data.py               Dataset PyTorch, augmentation
  train.py              train 2 giai đoạn
  evaluate.py           calibration, metrics, B0/B1/B2 ở cùng coverage, quét ngưỡng
  external.py           đánh giá ngoài miền với policy đã đóng băng
  sweep.py, compare.py  chạy lô kiến trúc × seed × biến thể, tổng hợp mean ± sd
  latency.py            tham số, dung lượng, độ trễ
  export.py             tạo artifact
scripts/                serve.ps1, fetch_model.py
results/                kết quả thí nghiệm đã chốt (commit)
splits/                 cách chia dùng chung (commit)
docs/                   VN_TEST_SET.md
tests/
```
