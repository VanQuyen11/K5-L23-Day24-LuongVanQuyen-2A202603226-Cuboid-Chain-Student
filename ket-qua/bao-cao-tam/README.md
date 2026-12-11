# Báo cáo tạm của nhóm — 11/12/2026

Bốn báo cáo được viết ở ngôi “tôi” theo từng thành viên. Đại diện nhóm đã xác nhận các thành viên đã kiểm tra phần việc được giao. Hồ sơ hiện ghi nhận xác nhận đó; chưa có audit để xác định từng lượt T/K1/K2, số lỗi đã sửa hoặc quyết định nghiệm thu QC5.

| Thành viên | Mã sinh viên | Task / job | Frame | Cuboid tại mốc upload | Báo cáo |
| --- | --- | --- | ---: | ---: | --- |
| Lương Văn Quyến | 2A202603226 | 82 / 96 | 6 | 108 | [Đọc báo cáo](2A202603226-luong-van-quyen.md) |
| Phạm Việt Hoàng | 2A202603254 | 83 / 97 | 6 | 61 | [Đọc báo cáo](2A202603254-pham-viet-hoang.md) |
| Nguyễn Thảo Linh | 2A202603253 | 84 / 98 | 6 | 75 | [Đọc báo cáo](2A202603253-nguyen-thao-linh.md) |
| Phạm Anh Tuấn | 2A202603232 | 85 / 99 | 6 | 127 | [Đọc báo cáo](2A202603232-pham-anh-tuan.md) |
| Tổng | | | 24 | 371 | |

## Phạm vi số liệu

Các số lượng cuboid là mốc đọc lại sau upload mô hình, không phải số liệu đã xuất lại sau kiểm tra của thành viên. Tất cả nhãn khởi tạo là cuboid shapes, lưu với `source=manual`, không có CVAT track. Thuộc tính này không thay thế bằng chứng kiểm tra thủ công.

Pipeline gồm TransFusion-L, VoxelNeXt với 4-way TTA và SAM3. Tổng 102 cờ tự động là cờ ứng viên, có thể bao gồm đối tượng không được upload; không dùng để tính tỷ lệ lỗi trên 371 cuboid.

Nguồn đối chiếu nội bộ: `detection-run-20261210/cvat-readback/verification.json` và các `job_96_intensity/summary.json` đến `job_99_intensity/summary.json`. Bộ báo cáo chỉ đưa văn bản và số liệu tổng hợp lên Git.

## Hồ sơ tiếp theo

Bổ sung snapshot sau kiểm tra, audit thực tế và kết quả QC5/gold khi có. Các báo cáo tạm này không thay cho `member_report_v0.md` hoặc `member_report_v1.md` gắn với các snapshot K2 theo [quy định nộp bài](../../SUBMISSION.md).
