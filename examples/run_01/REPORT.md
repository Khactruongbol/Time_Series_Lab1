# Báo cáo khám phá AirPassengers

## 1. Dữ liệu và phương pháp

Lần chạy minh họa nằm trong [examples/run_01](./).

- Có 144 tháng từ tháng 1/1949 đến tháng 12/1960.
- Giá trị tính bằng nghìn hành khách hàng không quốc tế.
- Dữ liệu được kiểm tra thứ tự, tần suất, giá trị dương và checksum.
- Phân tích dùng ACF/PACF đến lag 40.
- STL được thực hiện trên log tự nhiên với chu kỳ 12.

![Chuỗi theo thời gian](E1/overview.png)

Đường thời gian cho thấy mức hành khách tăng trong giai đoạn quan sát. Các đỉnh xuất hiện lặp lại theo năm và có biên độ lớn hơn ở giai đoạn sau.

## 2. Tương quan

![ACF](E1/acf.png)

![PACF](E1/pacf.png)

- ACF lag 1 bằng 0,948.
- ACF lag 12 bằng 0,760.
- ACF lag 24 bằng 0,532.
- ACF lag 36 bằng 0,337.
- PACF lag 2 bằng −0,229.

ACF giảm chậm từ mức cao. Mẫu hình cần được đọc cùng xu hướng và mùa vụ của chuỗi gốc. Các hệ số này chưa đủ để xác định bậc mô hình.

Số liệu chi tiết nằm trong [acf.csv](E1/acf.csv) và [pacf.csv](E1/pacf.csv).

## 3. So sánh với nhiễu trắng

![So sánh ACF](E2/noise_comparison.png)

1. Chuỗi mô phỏng gồm 1.000 điểm Gaussian với seed 42.
2. ACF ở các lag khác 0 dao động quanh 0.
3. Một số hệ số mẫu có thể vượt dải 95% do ngẫu nhiên.
4. Ljung–Box tại lag 40 cho p = 0,560, chưa đủ bằng chứng bác bỏ giả thuyết không có tự tương quan đến lag đó.
5. Chuỗi hành khách có tương quan kéo dài rõ hơn chuỗi mô phỏng.

Xem [kết quả kiểm định](E2/ljung_box.csv). Giá trị p lớn chưa chứng minh các quan sát độc lập.

## 4. Phân rã

![STL trên log](E3/stl.png)

Trend trên thang log tăng từ khoảng 4,80 lên 6,19. Thành phần seasonal thể hiện chu kỳ 12 tháng.

Tổng trend, seasonal và residual tái dựng observed trên thang log. Kiểm định Ljung–Box của residual tại lag 12 cho thống kê khoảng 41,71 và p khoảng 0,000037. Residual còn dấu hiệu tự tương quan.

Xem [thành phần](E3/decomposition.csv) và [kiểm định residual](E3/ljung_box.csv).

## 5. Chất lượng dữ liệu

### Dữ liệu thiếu

![Trước khi điền](E4/missing_before.png)

![Sau khi điền](E4/missing_after.png)

Sáu điểm được che trên bản sao. Sai số được tính tại đúng sáu vị trí này.

- MAE forward-fill bằng 21,33 nghìn hành khách.
- MAE nội suy theo thời gian bằng 28,89 nghìn hành khách.

Forward-fill có MAE thấp hơn trong lần mô phỏng này. Kết quả phụ thuộc vào vị trí bị che. Nội suy hai phía dùng thông tin tương lai nên cần đánh giá lại nếu áp dụng cho dự báo.

Xem [bảng sai số](E4/missing_comparison.csv).

### Ngoại lai

![Ứng viên ngoại lai](E4/outliers.png)

IQR trên residual log đánh dấu 14 ứng viên. Cần đối chiếu bối cảnh từng tháng trước khi kết luận đó là lỗi đo.

Xem [cờ đánh dấu](E4/outlier_flags.csv).

## 6. Trực quan hóa mùa vụ

![Thống kê trượt](E5/rolling.png)

Trung bình trượt 12 tháng cho thấy mức chuỗi tăng. Độ lệch chuẩn trượt phản ánh mức phân tán trong từng cửa sổ.

![Đường theo tháng](E5/seasonal.png)

![Heatmap](E5/heatmap.png)

Trung bình theo tháng cao nhất ở tháng 7 và tháng 8 trong bộ dữ liệu này. Heatmap giúp đối chiếu mức hành khách giữa các năm.

## 7. Đánh giá khả năng dự báo

Xu hướng và mùa vụ tạo cơ sở để thử mô hình có thành phần theo năm. Chưa có kết quả đánh giá ngoài mẫu trong bài này. Cần thiết kế phép kiểm tra theo thứ tự thời gian và so sánh với một baseline trước khi kết luận về độ chính xác.

## 8. Giới hạn

- Thí nghiệm missing chỉ dùng sáu điểm.
- IQR đưa ra ứng viên cần xem xét.
- Residual còn cấu trúc sau STL.
- Kết quả khám phá chưa đo được sai số dự báo tương lai.
