# Quy trình thực hành

## 1. Chuẩn bị

1. Mở terminal ở thư mục repo.
2. Tạo môi trường và cài package theo README.
3. Chạy pytest.
4. Kiểm tra dữ liệu bằng hàm load_series.

## 2. Thực thi

1. Chọn thư mục kết quả mới.
2. Chạy python -m tslab với tham số --output.
3. Đọc overview.png trước khi xem ACF và PACF.
4. So sánh noise_comparison.png với hai hình tương quan.
5. Xem stl.png và residual_ljung_box.csv.
6. Xem missing_comparison.csv và outliers.png.
7. Xem rolling.png, seasonal.png và heatmap.png.

## 3. Kiểm tra

1. Đối chiếu số dòng với summary.json.
2. Kiểm tra phép tái dựng từ decomposition.csv.
3. Kiểm tra MAE tại sáu điểm đã che.
4. Kiểm tra 11 giá trị NaN đầu rolling.
5. Kiểm tra ma trận tháng và năm có 12 hàng, 12 cột.

## 4. Kết luận

1. Viết nhận xét cho từng hình.
2. Dẫn số liệu từ bảng tương ứng.
3. Nêu giới hạn của nội suy và kiểm định.
4. Đánh giá khả năng tiếp tục thử dự báo.

## 5. Khi có lỗi

1. Ghi lệnh và thông báo lỗi.
2. Kiểm tra môi trường và đầu vào.
3. Chạy lại kiểm thử liên quan sau khi sửa.
4. Dùng thư mục mới để chạy lại bài.
