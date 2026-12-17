# Điều phối bài thực hành

## Lệnh giao việc

> Đọc agent/START.md. Thực hiện các chặng E0 đến E6 theo thứ tự. Dùng một thư mục kết quả mới. Ghi lệnh, kiểm tra và kết luận cho từng chặng. Hoàn tất báo cáo dựa trên số liệu vừa chạy.

## Bắt đầu

1. Làm việc tại thư mục gốc của repo này.
2. Đọc README.md và docs/RULES.md.
3. Đọc docs/LESSON.md để nắm mục tiêu học tập.
4. Kiểm tra môi trường và cài package theo README.md.
5. Chạy pytest và ghi kết quả.
6. Chọn một thư mục mới, ví dụ outputs/training_01.

## Điều phối

Đọc từng file dưới đây ngay trước khi thực hiện.

1. [E0](E0.md) — Kiểm tra dữ liệu.
2. [E1](E1.md) — Tương quan.
3. [E2](E2.md) — Nhiễu trắng.
4. [E3](E3.md) — Phân rã.
5. [E4](E4.md) — Chất lượng dữ liệu.
6. [E5](E5.md) — Trực quan hóa.
7. [E6](E6.md) — Báo cáo.

Các lệnh mẫu dùng PowerShell và môi trường .venv.

## Ghi nhận

- Lưu lệnh, trạng thái và nhận xét trong run_log.md tại thư mục lần chạy.
- Đặt báo cáo cuối tại REPORT.md trong cùng thư mục.
- Kiểm tra complete.json của mỗi chặng trước khi chuyển bước.
- Nếu một lệnh lỗi, ghi nguyên nhân và kiểm tra lại đầu vào.
- Nếu một chặng tạo dở thư mục, giữ bằng chứng và chọn thư mục lần chạy mới khi chạy lại.
- Giữ nguyên data/ và kết quả của những lần chạy trước.

## Kết thúc

1. Kiểm tra các bảng và hình của E0 đến E5.
2. Đối chiếu số liệu trong báo cáo.
3. Chạy pytest sau mọi thay đổi mã.
4. Báo đường dẫn lần chạy và các vấn đề chưa giải quyết.
