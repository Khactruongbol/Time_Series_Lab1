# Nhật ký lần chạy 01

## Môi trường

- Python 3.12.
- Gói phụ thuộc được ghi trong requirements.lock.txt.
- Bộ kiểm thử đạt 8/8.

## E0 — Đạt

- Chạy python -m tslab.stage 0 --run examples/run_01.
- Kiểm tra 144 tháng và checksum.
- Kết quả nằm trong E0/.

## E1 — Đạt

- Chạy python -m tslab.stage 1 --run examples/run_01.
- Lưu ACF, PACF và hình chuỗi.
- ACF lag 1 đạt 0,948.

## E2 — Đạt

- Chạy python -m tslab.stage 2 --run examples/run_01.
- Lưu ACF và Ljung–Box của chuỗi mô phỏng.
- Giá trị p tại lag 40 là 0,560.

## E3 — Đạt

- Chạy python -m tslab.stage 3 --run examples/run_01.
- Lưu thành phần STL và kiểm định residual.
- Giá trị p tại lag 12 là 0,000037.

## E4 — Đạt

- Chạy python -m tslab.stage 4 --run examples/run_01.
- Lưu bảng sai số và cờ ngoại lai.
- MAE forward-fill bằng 21,33.
- MAE nội suy bằng 28,89.

## E5 — Đạt

- Chạy python -m tslab.stage 5 --run examples/run_01.
- Lưu rolling, seasonal plot và heatmap.
- Ma trận có 12 hàng và 12 cột.

## E6 — Hoàn tất

- Báo cáo nằm trong [REPORT.md](REPORT.md).
- Số liệu được đối chiếu với các bảng của lần chạy này.
