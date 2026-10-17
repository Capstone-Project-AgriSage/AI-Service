# Bộ ảnh test Việt Nam (`vn-field-v1`)

Mục đích: đo model trên ảnh lúa thật ở Việt Nam. Bảy nguồn ảnh công khai đang dùng đều chụp ở Bangladesh và Ấn Độ.
Model 0.2.0 đạt 0,98 trên ảnh cùng nguồn nhưng chỉ khoảng 0,57 (thấp nhất 0,29) trên một nguồn chưa thấy
(`research/report.md` §4.2b). Model học cả cách chụp của từng nguồn (lá đặt trên giấy, ảnh ruộng, độ phân giải), không
chỉ vết bệnh. Không có tập ảnh Việt Nam thì không thể nói gì về độ chính xác ở Việt Nam.

**Chụp giống cách nông dân sẽ chụp trong app.** Ảnh test phải đi theo đúng hướng dẫn chụp trong app Farmer (một lá,
chụp gần, lá chiếm gần hết khung, đủ sáng, giữ nét, ngoài ruộng hoặc cầm trên tay) và tốt nhất là gửi qua chính app
hoặc chụp bằng điện thoại rồi để app nén về 1600 px. Lá đặt lên giấy trắng thì **không** dùng: đó là cách chụp của
một số dataset, không phải của nông dân, và model đã học sai từ nó.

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

## Ảnh để huấn luyện (sau khi đã có tập test)
Thêm nguồn nước ngoài chỉ nâng accuracy trên nguồn lạ khoảng 4 điểm; ảnh Việt Nam chụp theo cách của app là dữ liệu có
khả năng giúp nhiều nhất. Nếu nhóm thu được nhiều hơn mức tối thiểu ở trên:
- Đặt tên nguồn riêng, ví dụ `vn-field-train-v1`, cùng cấu trúc thư mục, cùng quy tắc gán nhãn.
- **Tách theo địa điểm và ngày chụp**: ruộng, đợt chụp và người chụp của tập train không được trùng với `vn-field-v1`.
  Ảnh cùng một ruộng cùng một ngày rơi vào cả train lẫn test thì điểm test vô nghĩa.
- Nên có khoảng 100–200 ảnh mỗi lớp. Sau đó: `training.prepare`, thêm vào split gộp (`training.pool`), huấn luyện lại
  và chấm trên `vn-field-v1` như trên.

## Nguồn có thể xin
Nhóm của Trinh và cộng sự (Đại học Bách khoa Hà Nội và Học viện Nông nghiệp Việt Nam) đã thu ảnh đạo ôn, đốm nâu,
sâu cuốn lá ngoài ruộng ở Việt Nam cho bài *Alpha-EIOU-YOLOv8* (AgriEngineering 6(1):302–317, 2024,
doi:10.3390/agriengineering6010018). Dữ liệu không công khai; phải xin tác giả. Ảnh có khung đánh dấu vết bệnh, nên phải
chuyển sang nhãn một lớp mỗi ảnh và chỉ giữ ảnh có đúng một bệnh trong 5 lớp. Chỉ dùng để test khi chưa thống nhất điều
kiện sử dụng với tác giả.
