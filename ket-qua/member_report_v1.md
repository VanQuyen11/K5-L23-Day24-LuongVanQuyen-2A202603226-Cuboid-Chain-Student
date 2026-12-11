# Báo cáo v1 — Đối chiếu sau sửa

Nhóm có 4 thành viên, mỗi người 6 frame. Lịch sử kiểm/sửa đã được người dùng xác nhận trong phiên rà soát; nguồn xác nhận và giới hạn truy vết nằm trong `session.md`.

Đợt đầu có 12 lần cập nhật. Đợt toàn bộ có 152 thao tác = 144 cập nhật + 8 xóa. So trực tiếp r0 với r2 K2: **155 ID còn tồn tại có thay đổi hình học**, 8 ID bị xóa, không thêm ID mới; 371 hộp còn 363. Một ID có thể được sửa nhiều đợt nên không cộng số thao tác để suy ra số ID duy nhất.

| Phần | Thành viên | r0 | Đợt toàn bộ: cập nhật | Cả hai đợt: ID đổi | Xóa | Sau sửa | Cờ đáy mới | Cờ biên |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | Lương Văn Quyến | 108 | 29 | 29 | 2 | 106 | 5 | 4 |
| L2 | Phạm Việt Hoàng | 61 | 23 | 26 | 0 | 61 | 7 | 4 |
| L3 | Nguyễn Thảo Linh | 75 | 47 | 55 | 4 | 71 | 3 | 1 |
| L4 | Phạm Anh Tuấn | 127 | 45 | 45 | 2 | 125 | 10 | 3 |
| Tổng | | 371 | 144 | 155 | 8 | 363 | 25 | 12 |

Nguồn: `qc-recheck/full_repair_changes.csv`, `snapshot_summary.csv`, `frame_summary.csv` và snapshot r0/r2 K2. Bảng tách số thao tác của đợt toàn bộ với số ID đổi từ r0; thay cho tổng 147 trước đây bị trộn mốc.

Lần chạy mới `checks.py` với BIN Data-VF tại Downloads dùng ngưỡng đáy 0,15 m: 25 cờ E2 và 12 cờ biên. Không có cờ kích thước/thiếu điểm/trùng hộp trong lần chạy này; chưa chứng minh không có lỗi hướng, sai lớp hay thiếu vật. Cờ E2 cần kiểm lại, không tự đổi thành lỗi đã xác nhận. Quyết định hồ sơ vẫn là Hold theo `decision.md`.

## Chỉ số cải thiện và mục tiêu cá nhân

Đo cùng luật R_GROUND ở ngưỡng 0,15 m trên r0 và r2 K2. Đơn vị: số hộp bị gắn cờ đáy trên 10 hộp, không phải tỷ lệ lỗi được xác nhận.

| Thành viên | Trước: cờ/hộp | Sau: cờ/hộp | Trước /10 hộp | Sau /10 hộp | Mục tiêu chốt trước vòng 2 | Tỷ lệ đạt mục tiêu |
| --- | --- | --- | ---: | ---: | --- | --- |
| Lương Văn Quyến | 27/108 | 5/106 | 2.500 | 0.472 | Chưa có số liệu trong hồ sơ | Chưa tính |
| Phạm Việt Hoàng | 23/61 | 7/61 | 3.770 | 1.148 | Chưa có số liệu trong hồ sơ | Chưa tính |
| Nguyễn Thảo Linh | 51/75 | 3/71 | 6.800 | 0.423 | Chưa có số liệu trong hồ sơ | Chưa tính |
| Phạm Anh Tuấn | 45/127 | 10/125 | 3.543 | 0.800 | Chưa có số liệu trong hồ sơ | Chưa tính |

Hành động tiếp theo: kiểm các cờ trong `post_flags_L*.csv`, ghi kết quả từng ca và chạy lại cùng ngưỡng. Chỉ tính mức đạt mục tiêu khi có bằng chứng mục tiêu đã chốt trước vòng 2; không đặt mục tiêu hồi tố để nhận điểm. Theo rubric, thiếu mục tiêu/số liệu so sánh hợp lệ không được tự nhận 7 điểm cải thiện.

## Mục tiêu nhóm đã chốt sau rà soát

Các số dưới đây được đề xuất trong phiên rà soát và sau đó được người dùng xác nhận là các thành viên trong nhóm đã chốt. Nguồn xác nhận: tin nhắn của người dùng trong phiên này. Áp dụng cho lượt kiểm tiếp theo; không ghi hồi tố thành mục tiêu trước vòng 2 và không dùng để tính điểm cải thiện của hai vòng đã qua.

Chỉ số chung: số hộp có cờ R_GROUND trên 10 hộp, giữ ngưỡng 0,15 m. Mốc đầu là r2 K2 hiện tại; đo lại sau lượt kiểm tiếp theo với cùng luật và cách tính. Nếu số hộp thay đổi, dùng tỷ lệ trên 10 hộp để so sánh.

| Thành viên | Mốc hiện tại /10 hộp | Mục tiêu lượt tiếp theo /10 hộp | Tương đương nếu giữ số hộp | Hành động |
| --- | ---: | ---: | --- | --- |
| Lương Văn Quyến | 0.472 | ≤0.20 | Từ 5 xuống tối đa 2 cờ/106 hộp | Kiểm 5 ca đáy, ưu tiên Bus/Truck; sửa ca được xác nhận và chạy lại. |
| Phạm Việt Hoàng | 1.148 | ≤0.50 | Từ 7 xuống tối đa 3 cờ/61 hộp | Đối chiếu nền quanh xe và chiều cao, kiểm đủ 7 cờ đáy. |
| Nguyễn Thảo Linh | 0.423 | ≤0.15 | Từ 3 xuống tối đa 1 cờ/71 hộp | Kiểm đủ 3 cờ đáy, đối chiếu riêng nền tại người đi bộ và xe. |
| Phạm Anh Tuấn | 0.800 | ≤0.32 | Từ 10 xuống tối đa 4 cờ/125 hộp | Rà 10 cờ đáy theo từng frame, kiểm lại sau khi chỉnh. |

Mỗi ca cần ghi kết quả và bằng chứng; cờ báo nhầm được giải thích riêng, không sửa hộp đúng chỉ để giảm số cờ. Kết quả lượt tiếp theo và tỷ lệ đạt mục tiêu hiện chưa có.
