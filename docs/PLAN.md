# Kế hoạch bài thực hành

## 1. Đích đến

Tạo một quy trình có thể chạy lại từ dữ liệu tháng đến báo cáo đánh giá cấu trúc chuỗi.

## 2. Các chặng

### Chặng 0 — Kiểm tra đầu vào

1. Cài package và chạy tests.
2. Xác minh checksum, số dòng và chỉ mục.
3. Ghi đơn vị đo.

Kết quả mong đợi là chuỗi tháng hợp lệ.

### Chặng 1 — Quan hệ theo độ trễ

1. Tính ACF và PACF.
2. Vẽ các hệ số đến lag 40.
3. Giải thích các lag đáng chú ý.

Kết quả mong đợi là hai bảng và hai hình.

### Chặng 2 — Chuỗi nhiễu

1. Sinh 1.000 điểm ngẫu nhiên với seed 42.
2. Tính ACF và Ljung–Box.
3. Đối chiếu với chuỗi hành khách.

Kết quả mong đợi là bảng kiểm định và nhận xét.

### Chặng 3 — Tách thành phần

1. Lấy log tự nhiên.
2. Chạy STL chu kỳ 12.
3. Kiểm tra tái dựng và residual.

Kết quả mong đợi là bảng thành phần và hình phân rã.

### Chặng 4 — Chất lượng

1. Mô phỏng sáu điểm thiếu.
2. Tính sai số của hai cách điền.
3. Đánh dấu ứng viên trên residual bằng IQR.

Kết quả mong đợi là bảng sai số và hình trước, sau xử lý.

### Chặng 5 — Hình theo mùa

1. Tính trung bình và độ lệch chuẩn trượt.
2. Vẽ từng năm theo tháng.
3. Tạo ma trận tháng và năm.

Kết quả mong đợi là bảng rolling và heatmap.

### Chặng 6 — Tổng hợp

1. Kiểm tra các bảng và hình.
2. Viết báo cáo.
3. Ghi giới hạn của phân tích.

## 3. Tiêu chí hoàn thành

- Tests chạy được.
- Các tệp kết quả có thể tái tạo.
- Báo cáo dẫn đúng bảng và hình.
- Dữ liệu gốc còn nguyên.
