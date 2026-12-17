# Quy tắc thực hiện

## Dữ liệu

1. Giữ dữ liệu gốc bất biến.
2. Kiểm tra thứ tự và tần suất trước khi tính toán.
3. Báo lỗi khi dữ liệu không khớp manifest.
4. Mọi giá trị giả lập phải nằm trên bản sao.

## Phân tích

1. Ghi rõ lag, mức tin cậy và seed.
2. Đọc lag 0 riêng với các lag khác.
3. Xem đồ thị cùng kết quả kiểm định.
4. Ghi thang đo khi diễn giải STL.
5. Không xem mọi điểm vượt IQR là lỗi dữ liệu.
6. Chỉ so sánh phương pháp điền trên cùng các điểm đã che.

## Thời gian

1. Cửa sổ rolling dùng các quan sát hiện tại và quá khứ.
2. Nội suy hai phía có thể dùng giá trị tương lai.
3. Khi chuyển sang dự báo, phải thiết kế lại cách xử lý theo thời điểm thông tin có sẵn.

## Mã và kết quả

1. Đặt phép tính trong src/tslab.
2. Đặt kiểm thử trong tests.
3. Ghi mỗi lần chạy vào thư mục kết quả mới.
4. Ghi lỗi thực tế và giữ bằng chứng kiểm tra.
5. Chỉ đưa số liệu vào báo cáo sau khi chạy.
