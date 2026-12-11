# Kiểm tra hồ sơ và công cụ

Đã kiểm độc lập IoU của hai hộp trùng nhau, hai hộp quay 90 độ và hai hộp không giao nhau; kiểm phát hiện đáy cao trên nền phẳng, mã phạm vi, mã che khuất và mã hộp trùng. Các kiểm tra đều đạt. Đã đọc được đủ bốn snapshot, mỗi snapshot sáu frame. Mẫu QC có đúng 72 hộp khác nhau, 18 hộp mỗi phần, trong đó bảy hộp lỗi đã xác nhận.

Mã nguồn mới không có comment hoặc docstring. Bốn lần chạy CLI trên BIN gốc tạo tổng cộng 96 cờ ứng viên. Cờ không được tự động chuyển thành lỗi đã xác nhận.

Lệnh `python -m labkit --checkpoint submit --out-dir ket-qua` chưa đạt checkpoint nộp bài. Các mục còn thiếu là guideline_v0/v1, member_report_v0/v1, present.pdf, audit_log_r1/r2, cr_form và schedule. Hiện có guideline_current, báo cáo tạm từng thành viên và nhật ký kiểm lại riêng. Không đổi tên những tài liệu này thành lịch sử hai vòng kiểm để làm checker đạt.

Hồ sơ này hoàn thành việc ghi nhận lượt QC bổ sung và kết luận Rework. Việc sửa nhãn, kiểm lại sau sửa, đối chiếu gold và hoàn tất bộ nộp bài vẫn chưa hoàn thành.
