# Bài học — Khám phá một chuỗi theo tháng

## 1. Dữ liệu theo thời gian

Một quan sát gồm thời điểm và giá trị. Thứ tự quan sát mang thông tin. Trong bài này, giá trị là tổng số hành khách quốc tế của một tháng, tính bằng nghìn người.

### Thực hành

1. Mở data/air_passengers.csv.
2. Xác định ba cột rownames, time và value.
3. Đối chiếu số dòng với 12 năm nhân 12 tháng.
4. Chạy hàm load_series trong tslab.data.
5. Kiểm tra tháng đầu, tháng cuối và tần suất.
6. Vẽ giá trị theo ngày.

### Câu hỏi

- Một điểm dữ liệu đại diện cho khoảng thời gian nào?
- Vì sao xáo trộn các dòng sẽ làm mất ý nghĩa của lag?
- Nếu thiếu một tháng, vì sao không nên tự tạo giá trị thay thế ngay?

Kết quả cần có là một chuỗi 144 điểm với chỉ mục tháng liên tục.

## 2. Tương quan theo độ trễ

Lag k so sánh giá trị hiện tại với giá trị cách k kỳ. Với dữ liệu tháng, lag 12 tương ứng cùng tháng năm trước.

ACF đo tương quan giữa chuỗi và chính nó ở từng lag. Với chuỗi dừng yếu, hệ số tổng thể có thể viết là hiệp phương sai tại lag k chia cho phương sai.

PACF đo tương quan ở lag k sau khi kiểm soát các lag trung gian. Trong bài, ước lượng PACF dùng phương pháp Yule–Walker hiệu chỉnh.

### Thực hành

1. Tính ACF từ lag 0 đến 40.
2. Tính PACF với cùng số lag.
3. Vẽ hệ số và dải tham chiếu 95%.
4. Đọc các hệ số ở lag 1, 12, 24 và 36.
5. Đối chiếu kết quả với đồ thị chuỗi gốc.

### Cách đọc

- Lag 0 bằng 1 với chuỗi không hằng.
- ACF cao và giảm chậm có thể liên quan đến xu hướng.
- Cấu trúc lặp quanh các lag mùa vụ gợi ý chu kỳ.
- Trend có thể làm ACF của chuỗi gốc cao ở nhiều lag.
- Dải tham chiếu là xấp xỉ thống kê. Nhiều phép so sánh có thể tạo điểm vượt dải do ngẫu nhiên.

### Câu hỏi

- ACF lag 1 của chuỗi mạnh đến mức nào?
- Lag 12 có ý nghĩa gì theo đơn vị thời gian?
- Vì sao cần kiểm tra tính dừng trước khi dùng ACF để chọn mô hình?

## 3. White noise

White noise theo nghĩa yếu có kỳ vọng không đổi, phương sai hữu hạn không đổi và hiệp phương sai bằng 0 ở mọi lag khác 0. Chuỗi Gaussian độc lập được dùng để minh họa.

### Thực hành

1. Sinh 1.000 giá trị từ phân phối chuẩn với trung bình 0 và độ lệch chuẩn 1.
2. Cố định seed 42.
3. Tính ACF đến lag 40.
4. Vẽ ACF cạnh ACF của AirPassengers.
5. Tính kiểm định Ljung–Box tại lag 12 và 40.
6. Viết năm câu giải thích sự khác biệt.

### Cách đọc

Ljung–Box kiểm tra giả thuyết các tự tương quan đến lag đã chọn cùng bằng 0. Giá trị p lớn cho biết chưa đủ bằng chứng bác bỏ giả thuyết này. Kết quả chưa chứng minh chuỗi độc lập.

Một số lag có thể vượt dải 95% trong chuỗi ngẫu nhiên. Hãy xem toàn bộ mẫu hình và kiểm định bổ sung.

## 4. Phân rã

Trend biểu thị chiều hướng dài hạn. Seasonal biểu thị phần thay đổi lặp lại theo chu kỳ. Residual là phần còn lại sau phân rã.

Hai cách biểu diễn thường gặp.

~~~text
Cộng: Y = Trend + Seasonal + Residual
Nhân: Y = Trend × Seasonal × Residual
~~~

Khi biên độ mùa vụ tăng cùng mức chuỗi, log có thể giúp ổn định biên độ. Bài này dùng STL trên log tự nhiên.

### Thực hành

1. Kiểm tra mọi giá trị lớn hơn 0.
2. Lấy log tự nhiên.
3. Chạy STL với chu kỳ 12 và chế độ robust.
4. Lưu observed, trend, seasonal và residual.
5. Kiểm tra tổng trend, seasonal và residual khớp observed.
6. Tính ACF và Ljung–Box cho residual.

### Câu hỏi

- Trend tăng hay giảm?
- Thành phần seasonal lặp theo chu kỳ nào?
- Residual còn tự tương quan không?
- Vì sao cần ghi rõ các thành phần đang ở thang log?

## 5. Dữ liệu thiếu

Giá trị thiếu có thể xuất hiện do lỗi thu thập hoặc gián đoạn. Một điểm thiếu và một đoạn thiếu liên tiếp tạo ra mức khó khác nhau khi khôi phục.

Forward-fill dùng giá trị hợp lệ gần nhất trước điểm thiếu. Nội suy theo thời gian ước lượng từ các quan sát ở hai phía.

### Thực hành

1. Sao chép chuỗi.
2. Che các vị trí 17, 45, 66, 67, 68 và 115 theo chỉ số bắt đầu từ 0.
3. Giữ giá trị thật để đánh giá.
4. Tạo một bản forward-fill.
5. Tạo một bản nội suy theo thời gian.
6. Tính sai số tuyệt đối tại đúng sáu vị trí.
7. Tính MAE bằng trung bình của sáu sai số.
8. Vẽ chuỗi trước và sau xử lý.

### Cách đọc

MAE có cùng đơn vị với dữ liệu. MAE thấp hơn cho thấy sai số trung bình thấp hơn trong thí nghiệm này. Kết quả có thể thay đổi khi chọn vị trí che khác.

Nội suy hai phía dùng quan sát tương lai. Khi dự báo trực tuyến, cần đánh giá lại phương pháp với thông tin thực sự có tại thời điểm dự báo.

## 6. Ứng viên ngoại lai

Một điểm khác biệt có thể là sự kiện thật hoặc lỗi đo. Phát hiện thống kê chỉ đưa ra ứng viên cần xem xét.

### Thực hành

1. Lấy residual trên thang log.
2. Tính tứ phân vị thứ nhất Q1 và thứ ba Q3.
3. Tính IQR = Q3 − Q1.
4. Đánh dấu điểm thấp hơn Q1 − 1,5 × IQR.
5. Đánh dấu điểm cao hơn Q3 + 1,5 × IQR.
6. Vẽ các ứng viên trên chuỗi gốc.
7. Ghi lại thời điểm và giá trị.

### Câu hỏi

- Vì sao phát hiện trên residual có thể hữu ích khi chuỗi có trend?
- Một đỉnh đúng mùa có nhất thiết là lỗi không?
- Cần thông tin gì để xác nhận một điểm là lỗi đo?

## 7. Thống kê trượt và mùa vụ

Rolling mean làm mượt biến động ngắn hạn. Rolling standard deviation mô tả mức phân tán trong cửa sổ.

### Thực hành

1. Tính trung bình của 12 tháng gần nhất.
2. Tính độ lệch chuẩn mẫu trong cùng cửa sổ.
3. Giữ 11 giá trị thiếu đầu chuỗi vì chưa đủ 12 quan sát.
4. Vẽ hai đường rolling.
5. Tách tháng và năm từ chỉ mục.
6. Vẽ một đường theo tháng cho mỗi năm.
7. Tạo bảng 12 hàng tháng và 12 cột năm.
8. Vẽ heatmap với thang màu theo số hành khách.

### Câu hỏi

- Tháng nào thường có lượng hành khách cao?
- Mức trung bình thay đổi như thế nào qua các năm?
- Rolling std cho thấy biến động thay đổi ra sao?

## 8. Báo cáo

Viết báo cáo theo thứ tự sau.

1. Mô tả dữ liệu và đơn vị.
2. Giải thích ACF/PACF bằng các lag cụ thể.
3. So sánh chuỗi hành khách với white noise.
4. Trình bày phân rã và kiểm định residual.
5. So sánh MAE và giải thích giới hạn của thí nghiệm missing.
6. Nêu số ứng viên ngoại lai và cách kiểm tra tiếp.
7. Diễn giải hình rolling, seasonal và heatmap.
8. Đánh giá cơ sở để thử dự báo và các kiểm tra còn cần làm.

## 9. Bài tự kiểm tra

1. ACF và PACF khác nhau ở điểm nào?
2. Vì sao lag 12 quan trọng với dữ liệu tháng?
3. White noise có thể có một vài lag mẫu vượt dải 95% không?
4. Tại sao cần xem residual sau STL?
5. Nội suy hai phía có thể gây rò rỉ thông tin khi dự báo thế nào?
6. Điểm vượt IQR có chắc chắn là lỗi không?
7. Vì sao rolling 12 tạo NaN ở 11 điểm đầu?
8. Có thể kết luận độ chính xác dự báo chỉ từ ACF không?

Đối chiếu câu trả lời với kết quả đã tạo và báo cáo trong docs/REPORT.md.
