# Kết quả kiểm lại và sửa nhãn trên CVAT

## Quyết định hồ sơ: Hold — chờ xác nhận hạn ngạch frame bẫy

Nhóm đã chốt **đạt** cho mẫu cuboid và xác nhận 24 frame không thiếu vật, theo tin nhắn của người dùng trong phiên. Đã cập nhật hai CSV theo kết luận này; nguồn là [xác nhận của nhóm](qc-recheck/group_confirmation.md), không phải lượt kiểm trực quan mới của Codex.

| Nội dung | Kết quả theo xác nhận nhóm |
| --- | --- |
| Cuboid đạt | 71/71 |
| Lỗi nặng / chính / nhẹ trong mẫu | 0 / 0 / 0 |
| Hộp chờ phân xử trong phiếu | 0 |
| Frame đã quét | 24/24, sáu frame mỗi phần |
| Frame có vật thiếu / ca chờ trong phiếu | 0 / 0 |
| Phân bổ mẫu L1/L2/L3/L4 | 18 / 18 / 18 / 17 |

QC072 / s04f05 / 245104 đã bị xóa; nhóm yêu cầu không bù. Mẫu mới 71 hộp vẫn đủ tổng ≥60 và ≥10 mỗi phần. Có Truck/Bus và dải trên 30–50 m. Phiếu cũ 72 hộp được lưu tại `qc-recheck/before_confirmation_qc5.csv`; không coi ID đã xóa là hộp đạt trong mẫu mới.

Tỷ lệ lỗi chính theo kết quả nhóm cung cấp là 0/71 = 0%. Việc chốt mẫu đạt không tự chứng minh toàn bộ lô không có lỗi. Bốn snapshot r2 K2 bên dưới vẫn là bộ nhãn đối chiếu, tổng 363 cuboid.

### Điều kiện còn cần để ghi Release theo Phiếu QC 5

Chưa có danh sách frame khó do coach chỉ định để xác nhận ≥6 hộp trong mẫu thuộc các frame đó. Vì chưa xác minh đủ hạn ngạch này, quyết định hồ sơ vẫn Hold; không phải vì thiếu mẫu bù hoặc hai CSV còn pending. Khi coach xác nhận danh sách, đối chiếu mẫu 71 hộp và cập nhật quyết định, không tự chọn frame khó thay coach.

37 cờ tự động trên toàn lô (25 đáy, 12 biên) giữ nguyên kết quả đo. Xác nhận đạt ở đây áp dụng cho mẫu 71 hộp và lượt quét 24 frame; không tự gán kết quả phân xử cho từng cờ ngoài mẫu.

### Bộ snapshot đối chiếu

SHA-256 nhận diện nội dung file, không chứng minh người thực hiện hoặc thời điểm kiểm T/K1/K2. Khi nhãn thay đổi, cần kiểm lại kết quả liên quan và cập nhật mốc phiên bản.

| Snapshot | Cuboid | SHA-256 |
| --- | ---: | --- |
| `r2_L1_K2.csv` | 106 | `9eb2fac0bd789a5c69cbfcf126e0d9922511541c166a1e1bc67877aac4ac1857` |
| `r2_L2_K2.csv` | 61 | `48f381f7d3dfbac9699b149da5e41cfffde16e96123438549ae4208752f86066` |
| `r2_L3_K2.csv` | 71 | `e7c2b0e3982b6f7ad2d63f9668efbde9e45e003a8f94ddec84d276e8f8e6d2c5` |
| `r2_L4_K2.csv` | 125 | `11b5248d9f1d24fc63a16e15eb45bc26fb6b6b10d5e1b082ad94e881a7882760` |


Ngày 11/12/2026, toàn bộ 4 job 96–99 (24 frame, 371 cuboid ban đầu) đã được kiểm lại toàn bộ theo LiDAR, BEV và ảnh camera, sau đó sửa trực tiếp trên CVAT và đọc lại để đối chiếu.

## Tổng hợp thay đổi trên CVAT

- **Trước sửa (mốc upload):** 371 cuboid trên 24 frame.
- **Sau lượt sửa toàn bộ:** 363 cuboid trên 24 frame (đã xóa 8 hộp trùng và cập nhật 144 hộp về cao độ đáy, chiều cao hoặc hướng yaw).
- **Chạy lại tự động sau sửa, ngưỡng đáy 0,15 m:** 25 cờ E2 và 12 cờ UNCERTAIN_SCOPE; 0 cờ kích thước/thiếu điểm/trùng hộp. Cờ chưa phải lỗi đã xác nhận. Kết luận 0 cờ E2 trước đây thuộc lần chạy ngưỡng 0,30 m. Chi tiết ở `qc-recheck/post_flags_L*.csv`.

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

## Phân biệt mốc thống kê

Đợt toàn bộ có 144 cập nhật + 8 xóa. So r0 với bản cuối có 155 ID đổi qua cả hai đợt: L1=29, L2=26, L3=55, L4=45; đây là số ID duy nhất, không phải số thao tác. Xem `qc-recheck/snapshot_summary.csv`.
