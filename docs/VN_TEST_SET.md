# Bộ ảnh test Việt Nam (`vn-field-v1`)

Mục đích: đo model trên ảnh lúa thật ở Việt Nam. Hai dataset ngoài miền hiện có đều chụp ở Bangladesh, và model train
trên một dataset đã tụt từ 0,92 xuống 0,49–0,58 khi sang dataset khác. Không có tập ảnh Việt Nam thì không thể nói
gì về độ chính xác ở Việt Nam.

**Chỉ dùng để test.** Không train, không chọn ngưỡng trên tập này. Khi đủ lớn, nhóm có thể làm một bản `vn-field-v2`
riêng để fine-tune, nhưng `vn-field-v1` phải giữ nguyên làm tập đánh giá.

## Cần bao nhiêu ảnh
| Lớp | Thư mục | Tối thiểu | Nên có |
|---|---|---|---|
| Đạo ôn | `LEAF_BLAST` | 25 | 50 |
| Bạc lá | `BACTERIAL_LEAF_BLIGHT` | 25 | 50 |
| Đốm nâu | `BROWN_SPOT` | 25 | 50 |
| Khô vằn | `SHEATH_BLIGHT` | 25 | 50 |
| Lá khỏe | `HEALTHY` | 25 | 50 |
| Bệnh/hại khác (rầy, vàng lá sinh lý, tungro, thiếu dinh dưỡng...) | `OUT_OF_SCOPE` | 25 | 50 |

Với 25 ảnh mỗi lớp, khoảng tin cậy của recall còn rộng (khoảng ±15–20%). Số liệu vẫn có giá trị để thấy hướng
và độ lệch miền, nhưng báo cáo phải ghi rõ cỡ mẫu.

## Cách chụp
- **Mỗi ảnh là một lá hoặc một khóm khác nhau.** Không chụp liên tiếp cùng một lá (các dataset hiện có đầy ảnh
  chụp liên tiếp, nên điểm bị thổi phồng).
- Đa dạng: ít nhất 2 điện thoại khác nhau; sáng, nắng gắt, râm; khoảng cách 15–40 cm; nền ruộng thật (không phải
  nền trắng); nhiều giống lúa và nhiều giai đoạn nếu có.
- Chụp mặt trên lá, lá chiếm phần lớn khung hình, giữ nét. Không dùng filter, không chỉnh sửa, không phóng to số.
- Không chụp người, khuôn mặt, biển số hay nhà cửa. Hỏi phép chủ ruộng trước khi chụp.
- Ghi lại cho từng đợt chụp: ngày, địa điểm (xã/huyện, không cần tọa độ), điện thoại, người chụp.

## Ai gán nhãn
- Nhãn do **người có chuyên môn** xác nhận (cán bộ khuyến nông, kỹ sư nông nghiệp, giảng viên, chủ cửa hàng
  vật tư có kinh nghiệm), không phải người chụp tự đoán.
- Ảnh mà người gán nhãn không chắc thì **bỏ**, không ép vào một lớp. Tungro, sâu hại, thiếu dinh dưỡng... cho vào
  `OUT_OF_SCOPE`.
- Nếu có hai người cùng xem, ghi lại số ảnh hai người bất đồng. Đó là số liệu đáng đưa vào báo cáo.
- Ghi tên và chức danh người gán nhãn vào `data/raw/vn-field-v1/ANNOTATORS.txt`.

## Cấu trúc thư mục
```
data/raw/vn-field-v1/extracted/
  LEAF_BLAST/            20261105-A-0001.jpg
  BACTERIAL_LEAF_BLIGHT/ ...
  BROWN_SPOT/
  SHEATH_BLIGHT/
  HEALTHY/
  OUT_OF_SCOPE/
```
Tên file: `<yyyymmdd>-<mã người chụp>-<số thứ tự>.jpg`. Thư mục `data/` nằm trong `.gitignore`, ảnh **không** được đưa
lên git và không gửi ra ngoài nhóm.

## Chạy đánh giá
```
python -m training.download --source vn-field-v1      # chỉ tạo thư mục, in hướng dẫn
python -m training.prepare  --source vn-field-v1      # kiểm tra, tìm ảnh trùng, tạo cache và splits/vn-field-v1-eval.csv
python -m training.external --run runs/<run> --source vn-field-v1
```
`prepare` báo ảnh trùng hoặc gần trùng và ảnh nằm ở hai thư mục lớp khác nhau: sửa trước khi đánh giá.

Kết quả gồm accuracy, recall từng lớp, ma trận nhầm lẫn và tỉ lệ ảnh `OUT_OF_SCOPE` mà policy vẫn chấp nhận.
Báo cáo phải nêu: số ảnh mỗi lớp, số điện thoại, số người gán nhãn, địa điểm, và rằng đây là tập nhỏ.
