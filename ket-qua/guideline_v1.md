# Guideline V1 — Changelog và cách kiểm

Kế thừa Rule ID của `guideline_v0.md`. Người dùng xác nhận các lượt kiểm và sửa đã thực hiện; `cr_form.csv` lưu các đề xuất được ghi là đã duyệt. Changelog dưới đây chuẩn hóa liên kết CR, không bổ sung ngày duyệt giả định.

| CR | Rule ID | Thay đổi | Thực hiện / giới hạn |
| --- | --- | --- | --- |
| CR01 | R-LBX-02 / R_GROUND | Gắn cờ khi độ lệch đáy tuyệt đối >0,15 m. | Code đã đồng bộ 0,15 m; số cờ mới phải phân biệt với lần chạy cũ 0,30 m. Cần ít nhất 12 điểm nền hỗ trợ theo code. |
| CR02 | R-LBX-03 / R_SIZE_HEIGHT | Kiểm và chỉnh chiều cao theo vật thật, tránh giữ h mặc định 1,26 m hoặc 2,70 m nếu hụt nóc. | Kiểm thủ công LiDAR/camera; R_SIZE trong code chỉ kiểm khoảng kích thước tham chiếu. |
| CR03 | R-LBX-06 / R_DUPLICATE | Xóa hộp trùng sau khi xác nhận chỉ có một vật. | Mã E6; code gợi ý khi BEV-IoU >0,60 và có giao theo chiều đứng. Ngưỡng này có thể bỏ sót hộp trùng lệch nhau. |
| CR04 | R-LBX-04 / R_YAW | Đối chiếu đầu xe bằng camera và các frame liên tiếp hợp lệ. | Kiểm thủ công; checks.py chưa phát hiện lỗi hướng E1. Không suy ra hướng chỉ từ vận tốc. |

R-LBX-01, 05, 07, 08 giữ tiêu chí v0. Vùng ranh giới cần phân xử, không tự cho đạt khi chưa có gold. Vòng 2 giữ T và frame, đảo vai K1/K2 theo `schedule_r2.csv`. Các ca cờ được kiểm rồi sửa hoặc ghi lý do giữ; không dùng số cờ 0 làm điều kiện duy nhất để bàn giao.
