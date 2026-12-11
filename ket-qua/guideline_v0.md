# Guideline V0 — D24 Data-VF

Bản chuẩn hóa hồ sơ khi rà soát: gắn Rule ID và tiêu chí kiểm rõ ràng từ guideline hiện có. Người dùng đã xác nhận lịch sử kiểm/sửa trong phiên làm việc; bản chuẩn hóa này không tự chứng minh thời điểm ban hành từng quy tắc trong quá khứ.

Phạm vi: project 14, jobs 96–99, 24 frame; năm lớp Car, Truck, Bus, Pedestrian, Cyclist. Không ép barrier, traffic cone, trailer hoặc xe công trình vào năm lớp.

| Rule ID | Tiêu chí kiểm | Xử lý / mã lỗi |
| --- | --- | --- |
| R-LBX-01 | Tâm Car/Truck/Bus trong 50 m; Pedestrian/Cyclist trong 40 m. Vùng đệm 2 m sát ngưỡng phải xem lại. | Ghi UNCERTAIN_SCOPE, không tự coi đạt hoặc xóa. |
| R-LBX-02 | Đáy `z-h/2` cách nền mục tiêu ≤0,15 m; chỉ đo khi đủ điểm nền hỗ trợ. | Xem lại E2; thiếu điểm thì chuyển kiểm thủ công. |
| R-LBX-03 | Chiều dài/rộng/cao lệch vật thật không quá 15%; khoảng kích thước lớp chỉ là sàng lọc. | E3; không lấy kích thước mẫu thay phép kiểm vật thật. |
| R-LBX-04 | Đầu hộp cùng hướng đầu xe qua camera; lệch >90° là ca ngược đầu. | E1; thiếu bằng chứng thì chờ phân xử. |
| R-LBX-05 | Ít nhất 5 điểm trong hộp xe, 4 điểm trong hộp Pedestrian/Cyclist để sàng lọc. | Ít điểm gắn cờ E6; phải kiểm camera trước khi kết luận hộp ma. |
| R-LBX-06 | Một vật thể chỉ có một hộp; kiểm camera để phân biệt hai vật sát nhau. | E6 cho hộp trùng; IoU chỉ tạo ứng viên. |
| R-LBX-07 | Thuộc tính occluded lưu 0/1; mỗi hộp cần đối chiếu camera để xác nhận che khuất. | E8 cho thuộc tính sai; kiểm miền giá trị không thay kiểm trực quan. |
| R-LBX-08 | Mỗi ca Car/Truck mơ hồ phải có bằng chứng cabin/thùng hàng từ camera; không phân lớp chỉ theo chiều dài. | E4 nếu xác nhận sai lớp; không đủ bằng chứng thì chờ. |

Lưu shapes riêng từng frame, source=manual; không nội suy qua khoảng thời gian gián đoạn. Kiểm cả vùng chưa có hộp để tìm E5; giữ snapshot và nhật ký sau từng lượt.
