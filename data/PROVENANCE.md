# Dữ liệu đầu vào

Gói starter bao gồm `data/raw/hour.csv` **dữ liệu mô phỏng, được tạo bằng scripts/generate_data.py** (seed=2026, 17.544 quan sát theo giờ trong 2011-2012). Dữ liệu được thiết kế để chạy thực hành ngoại tuyến và có trường tương tự UCI Bike Sharing; không phải dữ liệu khảo sát thực tế.

Muốn thay bằng dữ liệu thật: truy cập https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset, tải file ZIP và chép `hour.csv` vào `data/raw/hour.csv`; giữ nguyên tên, không chạy generate_data.py --force sau đó. Phải ghi nguồn:
Fanaee-T, H. (2013). Bike Sharing [Dataset]. UCI Machine Learning Repository. DOI: 10.24432/C5W894. License: CC BY 4.0.

File `lake/scale_demo` là dữ liệu bản sao, chỉ để test khả năng xử lý chứ không phải 175.440 quan sát độc lập.

## Nguồn được chọn cho Lab 1

- **Nguồn:** dữ liệu mô phỏng `data/raw/hour.csv` có sẵn trong Starter; tạo bởi `scripts/generate_data.py`, seed 2026. Ngày tạo gốc không được ghi nhận; ngày kiểm tra: 18/12/2026.
- **Quy mô:** 17.544 dòng dữ liệu, 17 cột, các giờ từ 2011 đến 2012. Đường dẫn: `data/raw/hour.csv`.
- **Kiểm chứng:** dữ liệu được tạo lại trong thư mục tạm và trùng từng byte với tệp có sẵn; SHA-256 `82d75562815c6f1f1be4c8e254bcb7182317bb34bde8dbeb770aba7c452b57c8`.
- **Thay đổi:** không chỉnh sửa tệp gốc; không dùng dữ liệu UCI thực tế.
- **Giấy phép:** Starter không nêu giấy phép riêng cho bộ mô phỏng; cần xác nhận với người cung cấp trước khi phân phối công khai. Giấy phép CC BY 4.0 ở trên áp dụng cho bộ UCI được dẫn nguồn, không tự động xác lập giấy phép cho bộ mô phỏng.
