# Xác nhận kết quả QC của nhóm

Trong phiên làm việc, người dùng cho biết tất cả thành viên đã xem và chốt hai phiếu QC. Khi được hỏi cụ thể có phải các hộp đều đạt, 24 frame không thiếu vật và cần chọn ID bù cho hộp đã xóa hay không, người dùng trả lời: **“đạt và k cần bù”**.

Ghi nhận theo xác nhận này:

- 71 hộp còn tồn tại trong mẫu được chốt đạt; không có lỗi hoặc ca chờ được nhóm báo trong mẫu.
- 24/24 frame được nhóm xác nhận đã quét, không thiếu vật.
- QC072 / L4 / s04f05 / 245104 đã xóa, loại khỏi mẫu và không chọn bù theo yêu cầu. Giữ nguyên mã QC001–QC071.
- Nguồn là xác nhận của nhóm qua người dùng; đây không phải lượt kiểm trực quan mới của Codex. Không tạo chữ ký hoặc thời điểm kiểm của từng thành viên.

`qc5.csv` và `qc5-frames.csv` liên kết tới bốn snapshot r2 K2. Bản phiếu cũ được giữ nguyên ở `before_confirmation_qc5.csv` và `before_confirmation_qc5-frames.csv`, gồm cả số đo và đường dẫn ảnh của lượt trước.

Mẫu điều chỉnh còn 18/18/18/17 hộp theo L1/L2/L3/L4, tổng 71 ≥60 và mỗi phần ≥10. Không chọn bù không làm thiếu hai hạn ngạch này. Kế hoạch cũ 3 hộp/frame không còn áp dụng tại s04f05 (còn 2 hộp). Chưa có danh sách frame bẫy của coach để xác nhận hạn ngạch ≥6 hộp ở các frame đó.

Xác nhận đạt của mẫu không tự xóa 37 cờ tự động trên toàn bộ 363 hộp. Các file post_flags giữ nguyên kết quả đo, không được đổi thành không có cờ. Cờ ngoài mẫu cần kết luận riêng khi dùng để đóng cổng kiểm tự động cho toàn lô.
