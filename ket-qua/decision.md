# Kết quả kiểm lại và sửa nhãn trên CVAT

Ngày 11/12/2026, toàn bộ 4 job 96–99 (24 frame, 371 cuboid ban đầu) đã được kiểm lại toàn bộ theo LiDAR, BEV và ảnh camera, sau đó sửa trực tiếp trên CVAT và đọc lại để đối chiếu.

## Tổng hợp thay đổi trên CVAT

- **Trước sửa (mốc upload):** 371 cuboid trên 24 frame.
- **Sau lượt sửa toàn bộ:** 363 cuboid trên 24 frame (đã xóa 8 hộp trùng và cập nhật 144 hộp về cao độ đáy, chiều cao hoặc hướng yaw).
- **Kiểm tra tự động sau sửa (`checks.py`):** 0 cờ `E2` (lệch đáy), 0 cờ kích thước, 0 cờ thiếu điểm, 0 cờ trùng hộp; còn 12 cờ `UNCERTAIN_SCOPE` cho các đối tượng nằm sát ranh giới 40 m (VRU) hoặc 50 m (Vehicle).

| Phần | Thành viên | Job | Trước sửa | Đã xóa | Đã cập nhật | Sau sửa | Ghi chú chính |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| L1 | Lương Văn Quyến | 96 | 108 | 2 | 29 | 106 | Xóa hộp trùng Car `244801` (`s01f00`), Bus `244815` (`s01f04`); hạ đáy và chỉnh chiều cao Bus/Truck/Car |
| L2 | Phạm Việt Hoàng | 97 | 61 | 0 | 23 | 61 | Đảo hướng Bus `244879` (`s02f05`) và `244904` (`s02f04`) về `-pi/2`; sửa kích thước `244904`; hạ đáy các xe lệch nền |
| L3 | Nguyễn Thảo Linh | 98 | 75 | 4 | 47 | 71 | Xóa 4 hộp Car trùng `244958`–`244961`; đảo hướng Car `244966`–`244968`; hạ đáy hàng loạt xe ở làn phải và sau ego |
| L4 | Phạm Anh Tuấn | 99 | 127 | 2 | 45 | 125 | Xóa 2 hộp Car trùng `245116` (`s04f03`), `245104` (`s04f05`); đảo hướng Car `245111`; hạ đáy các xe và người đi bộ |

## Bằng chứng và snapshot

- Snapshot trước sửa: `ket-qua/snapshots/before_repair_20261211.json`
- Snapshot sau lượt sửa đầu (12 hộp): `ket-qua/snapshots/after_repair_20261211.json`
- Snapshot sau lượt sửa toàn bộ (363 hộp): `ket-qua/snapshots/after_full_qc_20261211.json`
- Nhật ký thay đổi toàn bộ: [full_repair_changes.csv](qc-recheck/full_repair_changes.csv)

## Lưu ý còn lại

- 12 hộp nằm trong vùng đệm 2 m sát ngưỡng 40 m / 50 m (`UNCERTAIN_SCOPE`) giữ nguyên để đối chiếu khi có tập gold.
- Chưa có dữ liệu gold và danh sách frame bẫy của coach để tính chỉ số đối chiếu độc lập.
