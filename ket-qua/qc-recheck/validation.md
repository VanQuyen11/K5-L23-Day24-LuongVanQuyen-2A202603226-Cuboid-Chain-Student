# Kiểm tra hồ sơ sau rà soát

Hồ sơ đã bổ sung đủ tên file cho checkpoint submit. Kết quả này kiểm cấu trúc, không chứng nhận chất lượng nhãn hoặc lịch sử kiểm. `present.pdf` được cập nhật thành 5 trang với số liệu đã đối chiếu.

Kiểm tra sau thay đổi: 17 test công cụ đạt, gồm đọc audit hai định dạng, nhận cặp mã lỗi/bằng chứng và ngưỡng đáy CR01. `python -m labkit --checkpoint submit` đạt; `git diff --check` không báo lỗi.

- Đã đối chiếu 24 BIN trong Downloads với số điểm metadata CVAT, lưu SHA-256 ở `data_mapping.csv`.
- So snapshot r0/r2 K2: 371 → 363 hộp, 155 ID đổi hình học và 8 ID xóa. Nhật ký đợt toàn bộ: 144 cập nhật + 8 xóa; không trộn hai mốc.
- Audit được chuẩn hóa định dạng, mã E6 cho hộp trùng và cột cờ theo lần chạy mới. Bản gốc được giữ nguyên trong `audit_original_r*.csv`.
- Người dùng xác nhận lịch sử kiểm/sửa. Snapshot r1 không đổi so r0 và r2 K1=K2 được ghi nhận trong session; không tạo thêm chênh lệch giả định.
- Đã chạy script trên BIN thật: vòng 1 khớp 11/12 audit, vòng 2 khớp 6/144 audit so được, 8 ID ngoài mẫu. Giới hạn thời điểm snapshot vòng 2 được nêu trong `script_report.md`.
- Ngưỡng đáy mới 0,15 m cho 25 cờ đáy + 12 cờ biên sau sửa. Cần kiểm các cờ mới; chưa tự kết luận lỗi thật.
- Mẫu QC mới có 71 ID đạt và 24 frame không thiếu vật theo xác nhận của nhóm qua người dùng. QC072 đã xóa và không bù theo yêu cầu; mẫu vẫn đủ ≥60 hộp và ≥10 mỗi phần. Phiếu cũ được lưu ở before_confirmation_qc5*.csv. Hold còn do chưa xác minh hạn ngạch frame bẫy của coach.

Chưa có số liệu gold, danh sách frame bẫy và mục tiêu định lượng chốt trước vòng 2 trong repo. Không tự nhận các điểm tương ứng hoặc tạo dữ liệu thay thế. Xem `member_report_v1.md` và `gold_report.md` để bổ sung khi có số thật.
