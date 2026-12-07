# Nâng model thanh long từ 0.1.0 lên 0.2.0 (thêm lớp thán thư)

## Thay đổi
- Thêm lớp `DRAGONFRUIT_ANTHRACNOSE`. Nhãn: `HEALTHY`, `DRAGONFRUIT_STEM_CANKER`, `DRAGONFRUIT_ANTHRACNOSE`.
- `app/model.py`: softmax trên 3 logit, `top_predictions` trả `min(top_k, 3)` phần tử, `STUB` trả 1/3 mỗi lớp, `torch.load(..., weights_only=True)`.
- Hợp đồng `POST /v1/inference` giữ nguyên. `model_version` trong câu trả lời là **đúng `0.2.0`**.
- **Hội đồng 3 mô hình** (seed 0, 1, 2): kết quả là trung bình xác suất softmax của 3 mô hình. Cần cả ba file `vit_b16_dragonfruit_3class_s0.pt`, `_s1.pt`, `_s2.pt` (343.266.403 byte mỗi file) trong thư mục `weights/`. Service kiểm sha256 của từng file (ghi trong `model_config.json`) khi khởi động.
- Chi phí: mỗi ảnh khoảng 0,65 s trên máy 2 nhân (gấp 3 lần một mô hình), RAM khoảng 2 GB. Backend chờ tối đa 15 giây.

## Đã kiểm tra (người làm gói)
- `STUB=1 pytest tests`: 6/6 đạt.
- `python -m scripts.check_weights` với 3 trọng số thật: đạt (sha256, nạp, median 643 ms trên máy cloud 2 nhân).
- Gọi `/v1/inference` qua HTTP với trọng số thật: `top_k=5` trả 3 phần tử, `top_k=1` trả 1, `model_version` = `0.2.0`, không có khóa thì 401. Thử với ảnh khỏe, ảnh bệnh và ảnh xanh tổng hợp (xem `docs/MODEL_CARD.md`).
- **Chưa kiểm tra:** `docker build`, và chạy thử trong AgriSage. Hai việc này của người triển khai.

## Triển khai (thứ tự quan trọng)
1. Kiểm gói: sha256, test, độ trễ. Build `agrisage-dragonfruit-ai:0.2.0`. Giữ gói và image 0.1.0 để quay về.
2. **Đổi container sang 0.2.0 cùng lúc kích hoạt model 0.2.0.** Lệch phiên bản làm mọi ca thanh long FAILED, vì backend so `model_version`.
3. Đăng ký model `0.2.0` bằng `manifest.json` (điền `modelStorageUrl`), tạo policy theo `model_config.json` → `suggested_policy`, kích hoạt. Bản 0.1.0 tự ngừng; Gemini giữ nguyên.
4. Thử bằng ảnh thật trên app.

## Policy đề xuất (nhóm quyết định)
`minimumConfidence 0.8`, `minimumMargin` để trống, `topK 3`. Số đo là của hội đồng 3 seed. Với 3 lớp, tin cậy ≥ 0,7 đã kéo theo margin ≥ 0,4 nên margin nhỏ hơn 0,4 không đổi gì. Bảng đầy đủ: `docs/threshold_table_lodo_3class_ensemble.csv`. Ngưỡng 0,7 cũng dùng được (trả lời nhiều ảnh hơn nhưng nhiều câu sai chắc chắn hơn); xem MODEL_CARD.

## Giới hạn cần nói với người dùng và khi bảo vệ
- Thán thư lấy từ nguồn mới chỉ nhận ra được khoảng một nửa (recall 0,50 khi bộ 04 bị bỏ; 0,83 khi bộ 01 bị bỏ), và 42% ảnh thán thư của bộ 04 vẫn bị nhận là loét thân.
- Có thêm kiểu lỗi mới: ảnh khỏe hoặc loét thân bị nhận là thán thư (ở bộ 04: 6,7% và 11,2%).
- Ảnh không phải thân thanh long, ảnh chụp ngoài vườn của nông dân, và bệnh khác chưa được thử.
- Số đo đến từ mô hình bỏ-một-bộ; bản giao đã học cả ba bộ nên không có điểm kiểm thử riêng.
