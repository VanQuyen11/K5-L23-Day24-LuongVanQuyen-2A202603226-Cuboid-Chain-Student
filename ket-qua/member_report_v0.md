# Báo cáo nhóm vòng 0 — Trước lượt sửa toàn bộ

Ngày: 11/12/2026  
Thành viên: Lương Văn Quyến (L1), Phạm Việt Hoàng (L2), Nguyễn Thảo Linh (L3), Phạm Anh Tuấn (L4).

## Tình hình ban đầu
Nhóm nhận 4 job 96–99 trên CVAT (24 frame, tổng cộng 371 cuboid do pre-label tạo sẵn). Ở vòng đầu, mỗi thành viên phụ trách 6 frame của mình và đối chiếu sơ bộ bằng camera với LiDAR.

| Phần | Thành viên | Job | Số frame | Cuboid ban đầu | Cờ tự động (`checks.py`) |
| --- | --- | ---: | ---: | ---: | ---: |
| L1 | Lương Văn Quyến | 96 | 6 | 108 | 15 (11 nền, 4 biên) |
| L2 | Phạm Việt Hoàng | 97 | 6 | 61 | 17 (13 nền, 4 biên) |
| L3 | Nguyễn Thảo Linh | 98 | 6 | 75 | 42 (41 nền, 1 biên) |
| L4 | Phạm Anh Tuấn | 99 | 6 | 127 | 22 (19 nền, 3 biên) |
| Tổng | | | 24 | 371 | 96 |

## Vấn đề gặp phải ở bản v0
Khi chạy kiểm tra tự động và mở camera kiểm lại, nhóm thấy nhiều hộp vẫn còn bị treo cao hơn mặt đường (nhất là ở job 98 và các xe buýt/xe tải ở job 96, 97), một số hộp dùng kích thước mẫu bị hụt nóc (`h = 1,26` m với Car, `2,70` m với Bus), có cặp hộp chồng lên nhau trên cùng một xe, và có xe bị quay ngược đầu 180 độ. Vì vậy nhóm chốt phương án kiểm lại toàn bộ 24 frame và sửa trực tiếp trên CVAT ở vòng sau.

Báo cáo chi tiết từng thành viên lưu trong thư mục [bao-cao-tam/](bao-cao-tam/README.md).

## Mốc số liệu

Bảng 96 cờ ở trên là lần chạy lịch sử với ngưỡng đáy 0,30 m. Lần rà soát mới dùng 0,15 m theo CR01; không so trực tiếp hai ngưỡng để tính cải thiện. Bảng đo trước/sau cùng ngưỡng nằm trong `member_report_v1.md`. Chưa có mục tiêu định lượng chốt trước vòng 2 của từng người trong repo; không bổ sung mục tiêu giả định vào bản lịch sử này.
