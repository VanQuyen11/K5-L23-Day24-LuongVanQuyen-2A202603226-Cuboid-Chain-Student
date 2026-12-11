# Báo cáo tạm của nhóm

Ngày 11/12/2026

Nhóm có bốn thành viên, mỗi người phụ trách 6 frame trên CVAT trong workspace `lbx`. Các thành viên đã kiểm tra xong phần được giao.

| Thành viên | Mã sinh viên | Task / job | Frame | Cuboid tại mốc upload | Báo cáo |
| --- | --- | --- | ---: | ---: | --- |
| Lương Văn Quyến | 2A202603226 | 82 / 96 | 6 | 108 | [Đọc báo cáo](2A202603226-luong-van-quyen.md) |
| Phạm Việt Hoàng | 2A202603254 | 83 / 97 | 6 | 61 | [Đọc báo cáo](2A202603254-pham-viet-hoang.md) |
| Nguyễn Thảo Linh | 2A202603253 | 84 / 98 | 6 | 75 | [Đọc báo cáo](2A202603253-nguyen-thao-linh.md) |
| Phạm Anh Tuấn | 2A202603232 | 85 / 99 | 6 | 127 | [Đọc báo cáo](2A202603232-pham-anh-tuan.md) |
| Tổng | | | 24 | 371 | |

Các báo cáo ghi lại phần việc và những điểm cần lưu ý của từng người. Số cuboid trong bảng là số nhãn ban đầu do TransFusion-L, VoxelNeXt và SAM3 tạo, trước khi thành viên kiểm tra. Nhãn được lưu trên CVAT dưới dạng shapes với `source=manual`.

Đã bổ sung bản nhãn đọc lại từ CVAT, mẫu QC 72 hộp và nhật ký kiểm lại ngày 11/12/2026. Kết luận của lượt kiểm bổ sung là [Rework](../decision.md): có lỗi đáy và hướng cần sửa. Báo cáo cá nhân ở đây ghi phần việc trước lượt kiểm bổ sung; không dùng làm xác nhận Release. Chưa có số liệu đối chiếu gold hoặc snapshot lịch sử đầy đủ của các lượt T/K1/K2.

Số liệu được tổng hợp từ `cvat-readback/verification.json` và các `job_96_intensity/summary.json` đến `job_99_intensity/summary.json` của đợt chạy `detection-run-20261210`.
