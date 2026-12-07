# Dịch vụ AI nhận diện bệnh thân cây thanh long (AgriSage)

Từ 07/12/2026 repo này chỉ chứa dịch vụ AI cho **thanh long**. Mô hình lúa (ResNet50, 5 lớp) đã bỏ: lúa và các cây khác do
mô hình tổng quát (Gemini/Claude) trả lời trong backend (AI_DIAGNOSIS.md D19). Mã cũ của mô hình lúa vẫn xem được ở tag
`rice-classifier-final`.

Phân loại ảnh thân thanh long thành 3 lớp: `HEALTHY`, `DRAGONFRUIT_STEM_CANKER`, `DRAGONFRUIT_ANTHRACNOSE`. Phiên bản **0.2.0**, hội đồng 3 mô hình ViT-B/16 (trung bình xác suất softmax). Mô hình từ nghiên cứu của Nguyễn Trọng Thiện (xem `docs/MODEL_CARD.md`). Dịch vụ theo đúng hợp đồng `FastApiDiagnosisClient` của backend: `POST /v1/inference`.

## Cần có
- File trọng số `vit_b16_dragonfruit_3class_s0.pt`, `_s1.pt`, `_s2.pt` (hội đồng 3 mô hình, 343 MB mỗi file, không nằm trong repo) (tải cả 3 file từ thư mục Drive ghi trong `manifest.json`; sha256 khớp `model_config.json`) đặt vào `weights/`. Dịch vụ kiểm tra sha256 khi khởi động (`model_config.json`).

### Lấy trọng số
Tải 3 file từ thư mục Drive trong `manifest.json` (`modelStorageUrl`) vào `weights/`, rồi kiểm sha256:

| File | sha256 |
|---|---|
| `vit_b16_dragonfruit_3class_s0.pt` | `621b8108e0e786e8e9c924c71885c43cfde6df948bc8b898ea76c91664dd6483` |
| `vit_b16_dragonfruit_3class_s1.pt` | `29a3ec1e507b644825a7ffee17de484e9d99d1a824f80a506ac2d40e6c24e4b2` |
| `vit_b16_dragonfruit_3class_s2.pt` | `e52d60509a36c9c04d66fedaef38ff861e802827cf7124fcebab95407c679301` |

```bash
sha256sum weights/*.pt
```

## Chạy bằng Docker
```bash
docker build -t agrisage-dragonfruit-ai:0.2.0 .
docker run --rm -p 8000:8000 -e API_KEY=doi-thanh-khoa-bi-mat -v "$(pwd)/weights:/srv/weights:ro" agrisage-dragonfruit-ai:0.2.0
curl http://localhost:8000/health
curl -X POST http://localhost:8000/v1/inference -H "X-Api-Key: doi-thanh-khoa-bi-mat" -F image=@anh_than.jpg -F top_k=5 -F case_id=test1
```

## Chạy không Docker
```bash
pip install -r requirements.txt            # CPU: pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
API_KEY=... uvicorn app.main:app --port 8000
```

## Biến môi trường
| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `API_KEY` | rỗng | Giá trị header `X-Api-Key`. Rỗng = không kiểm tra (chỉ dùng máy cá nhân). Khi triển khai PHẢI đặt. |
| `WEIGHTS_DIR` | `./weights` | Thư mục chứa file `.pt` |
| `MAX_IMAGE_BYTES` | 5242880 | Giới hạn ảnh (5 MB, như backend) |
| `TORCH_THREADS` | 2 | Số luồng CPU. Hội đồng 3 mô hình mất khoảng 0,65 s mỗi ảnh (2 nhân) và cần khoảng 2 GB RAM |
| `STUB` | 0 | `1` = không nạp mô hình, trả kết quả giả (`stub: true`, 1/3 mỗi lớp) để thử đường tích hợp |

## Kiểm thử
- `STUB=1 pytest tests` : 6 test hợp đồng (đọc số lớp và phiên bản từ `model_config.json`).
- `python -m scripts.check_weights` (khi đã có trọng số thật): kiểm tra sha256, nạp, đo độ trễ CPU.
- `API_KEY=... python -m scripts.smoke_test <url>` (khi dịch vụ đang chạy): `/health`, 401 khi thiếu khóa, một lần gọi có khóa; in `RESULT: PASS` hoặc `FAIL`.

## Hợp đồng
Request: multipart `image` (JPEG/PNG/WebP, ≤ 5 MB), `top_k` (int), `case_id` (chuỗi, tùy chọn); header `X-Api-Key`.
Response 200 (snake_case): `predicted_class_label`, `confidence`, `raw_confidence`, `top_predictions[{class_label, confidence}]`, `model_name`, `model_version`, `inference_duration_ms`, `stub`. Có 3 lớp nên `top_predictions` tối đa 3 phần tử dù backend gửi `top_k=5`; `model_version` luôn là `0.2.0` (backend so khớp với bản đã đăng ký).
Lỗi: 401 sai khóa, 413 quá 5 MB, 415 sai định dạng, 422 file không phải ảnh, 400 rỗng, 503 chưa nạp mô hình. Backend xử lý mọi lỗi thành `AiServiceUnavailableException`.
