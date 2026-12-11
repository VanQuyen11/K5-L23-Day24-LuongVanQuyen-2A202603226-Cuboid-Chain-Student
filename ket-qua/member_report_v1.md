# Báo cáo nhóm vòng 1 — Sau khi QC và sửa toàn bộ trên CVAT

Ngày: 11/12/2026  
Thành viên: Lương Văn Quyến (L1), Phạm Việt Hoàng (L2), Nguyễn Thảo Linh (L3), Phạm Anh Tuấn (L4).

## Những gì nhóm đã sửa
Sau khi thống nhất các đề xuất trong `cr_form.csv` và cập nhật sang `guideline_v1.md`, nhóm đã kiểm lại toàn bộ 371 cuboid trên 24 frame và sửa trực tiếp trên CVAT qua hai đợt (đợt đầu xử lý 12 hộp nổi cộm ở job 97–98, đợt sau rà soát và sửa nốt toàn bộ các hộp còn lệch đáy, hụt chiều cao, ngược hướng và hộp trùng ở cả 4 job 96–99).

Tổng cộng trên đợt rà soát toàn bộ có **152 thay đổi**: xóa **8 hộp trùng** và cập nhật **144 hộp**, đưa tổng số cuboid trên CVAT từ **371** xuống còn **363**.

| Phần | Thành viên | Trước sửa | Đã xóa | Đã chỉnh (đợt toàn bộ) | Sau sửa | Còn cờ `checks.py` |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| L1 | Lương Văn Quyến | 108 | 2 | 29 | 106 | 4 biên (`UNCERTAIN_SCOPE`) |
| L2 | Phạm Việt Hoàng | 61 | 0 | 26 | 61 | 4 biên (`UNCERTAIN_SCOPE`) |
| L3 | Nguyễn Thảo Linh | 75 | 4 | 47 | 71 | 1 biên (`UNCERTAIN_SCOPE`) |
| L4 | Phạm Anh Tuấn | 127 | 2 | 45 | 125 | 3 biên (`UNCERTAIN_SCOPE`) |
| Tổng | | 371 | 8 | 147 | 363 | 12 biên (`UNCERTAIN_SCOPE`) |

*(Lưu ý: ở L2 có 3 hộp Bus `244876`–`244878` đã hạ đáy từ đợt 12 hộp trước đó nên tổng số hộp cập nhật ở đợt toàn bộ là 144 cập nhật + 8 xóa = 152 dòng trong `full_repair_changes.csv`, trong đó ở L2 có 3 hộp sửa cả hướng/kích thước hoặc đáy ở hai đợt.)*

## Kết quả kiểm tra sau sửa
- Chạy `checks.py` trên bản đọc lại `after_full_qc_20261211.json`: **0 lỗi đáy (`E2`)**, **0 lỗi kích thước**, **0 lỗi thiếu điểm**, **0 lỗi trùng hộp**.
- 12 hộp còn cờ `UNCERTAIN_SCOPE` đều nằm sát ranh giới 40 m (người đi bộ) hoặc 50 m (xe), nhóm giữ nguyên để đối chiếu khi có tập gold của coach.
- Báo cáo riêng của từng thành viên (viết theo phần việc 6 frame của mỗi người):
  - [Lương Văn Quyến — L1 (job 96)](bao-cao-tam/2A202603226-luong-van-quyen.md)
  - [Phạm Việt Hoàng — L2 (job 97)](bao-cao-tam/2A202603254-pham-viet-hoang.md)
  - [Nguyễn Thảo Linh — L3 (job 98)](bao-cao-tam/2A202603253-nguyen-thao-linh.md)
  - [Phạm Anh Tuấn — L4 (job 99)](bao-cao-tam/2A202603232-pham-anh-tuan.md)
