# Dữ liệu

## Nội dung

- air_passengers.csv chứa số hành khách hàng không quốc tế theo tháng.
- manifest.json lưu địa chỉ tải, đơn vị và SHA-256.
- Dữ liệu gồm 144 dòng, từ 1949 đến 1960.

## Nguồn

- [Tài liệu AirPassengers của R](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/AirPassengers.html)
- [Bản CSV Rdatasets](https://vincentarelbundock.github.io/Rdatasets/csv/datasets/AirPassengers.csv)

## Kiểm chứng

Hàm đọc đối chiếu SHA-256 sau khi chuẩn hóa CRLF sang LF.

Các cột rownames, time và value được kiểm tra trước khi tạo chỉ mục tháng. Cột time dùng năm thập phân. Giá trị value có đơn vị nghìn hành khách.

Không chỉnh CSV để thực hiện thí nghiệm dữ liệu thiếu.
