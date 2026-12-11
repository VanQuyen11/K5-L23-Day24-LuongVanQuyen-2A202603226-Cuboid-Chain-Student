# Đối chiếu gold

Chưa có bảng số liệu gold của coach trong repo. Xác nhận của người dùng về lịch sử kiểm/sửa không cung cấp các số TP/FP/FN hoặc sai số hình học; không dùng tự kiểm LiDAR thay kết quả gold độc lập.

| Lớp | Số hộp Gold | TP | FP | FN | Precision | Recall | F1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Car | Chưa có | — | — | — | — | — | — |
| Truck | Chưa có | — | — | — | — | — | — |
| Bus | Chưa có | — | — | — | — | — | — |
| Pedestrian | Chưa có | — | — | — | — | — | — |
| Cyclist | Chưa có | — | — | — | — | — | — |

Cần coach cung cấp: số hộp Gold và TP/FP/FN từng lớp, số cặp ghép, số ca lệch hướng >90°, sai số đáy trung bình, sai số kích thước trung bình và danh sách frame bẫy. Ghép đúng lớp với BEV-IoU ≥0,50 theo rubric; F1 có trọng số theo số hộp Gold mỗi lớp. Sai số kích thước mỗi cặp lấy sai số tương đối lớn nhất của ba chiều rồi mới tính trung bình.

Dùng chính bốn `r2_L<n>_K2.csv` đã khóa SHA-256 trong `decision.md` để so gold và QC. Nếu nhãn thay đổi, cập nhật mốc và các kết quả liên quan. Chỉ ghi bảng số liệu được coach cung cấp vào báo cáo; không đưa dữ liệu gold gốc lên fork. Chưa tính điểm gold khi bảng còn trống.
