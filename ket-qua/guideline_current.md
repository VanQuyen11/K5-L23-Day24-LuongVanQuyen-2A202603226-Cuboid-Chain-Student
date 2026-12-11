# Guideline V2 — D24 Data-VF, 6 frame/thành viên

## Phạm vi và trạng thái nhãn
Áp dụng cho project 14 trong workspace lbx, jobs 96–99, tổng 24 frame. Mỗi frame có một point cloud và bảy ảnh camera. Kết quả model là pre-label để tác giả, K1 và K2 kiểm lại; không tự chuyển job sang completed. Trường CVAT source=manual là yêu cầu định dạng lưu, không chứng minh hộp đã được người kiểm.

## Năm lớp đầu ra
- Car: xe con, SUV, minivan; phân biệt xe tải bằng thân xe, cabin và thùng hàng.
- Truck: xe tải/pickup; không tự đổi mọi xe dài thành Bus.
- Bus: xe buýt/xe khách có hình dáng khoang chở khách rõ.
- Pedestrian: người đi bộ/đứng; không tạo thêm hộp người cho người lái đã gộp vào Cyclist.
- Cyclist: xe hai bánh cùng người điều khiển trong một hộp. Pipeline dùng tên nội bộ Two_wheels; khi không rõ người lái hoặc là xe dựng, tác giả phải kiểm camera và quyết định giữ/sửa, không mặc định là người đang đạp xe.
Trailer, construction vehicle, barrier và traffic cone nằm ngoài năm lớp của bài này; không ép chúng sang lớp gần giống.

## Phạm vi không gian và bằng chứng
Xe: tâm hộp trong 50 m. Pedestrian/Cyclist: trong 40 m. Hai mét sát ranh giới phải kiểm lại. Kiểm toàn frame để tìm đối tượng bị model bỏ sót, kể cả nơi chưa có hộp. Không suy ra đối tượng chỉ từ bóng, lan can, cây, nền đường hoặc một vài điểm nhiễu.
Ngưỡng tạo ứng viên LiDAR là 0,20, SAM3 camera là 0,30 theo pipeline hiện có. Đây là ngưỡng sàng lọc, không phải xác suất nhãn đúng. Sau lọc cần điểm hỗ trợ phía trên mặt đất: mặc định ít nhất 5; Pedestrian/Two_wheels ít nhất 4. Các trường hợp ít điểm, che khuất hoặc ranh giới lớp cần kiểm thủ công.

## Hình học cuboid
Kiểm Top, Side, Front và camera đã hiệu chuẩn. Khớp tâm, chiều dài/rộng/cao với vật thể; không phình hộp để ôm điểm nền. Mục tiêu đáy hộp lệch mặt đường không quá 0,15 m. Ưu tiên kích thước vật thể qua nhiều góc nhìn; bảng kích thước trong config chỉ là tham chiếu và có thể làm lệch xe đặc biệt. Yaw theo đầu xe; khi camera không đủ bằng chứng, ghi cần kiểm thay vì tự coi hướng model là đúng. Loại hộp trùng trên cùng vật; gộp xe hai bánh và người lái, không gộp hai vật đứng sát nhau.

## Thời gian và cách lưu
Lưu cuboid riêng từng frame (shapes), source=manual, không tạo track CVAT. Dùng timestamp thực thay cho giả định 0,5 giây/frame. Ngắt liên kết model tại bước lớn hơn 1,25 giây: job 98 giữa frame 4–5 (13,5 giây), job 99 giữa frame 3–4 (1,499 giây). Không nội suy qua các khoảng này. Frame trong CVAT đánh số 0–5.

## Kiểm chéo
Tác giả kiểm đủ sáu frame, sửa sai lớp/tâm/đáy/kích thước/yaw, thêm vật bị bỏ sót. K1 kiểm camera và hình học; K2 quét lại cả vùng có hộp và không có hộp. Trường hợp chưa đủ bằng chứng ghi một trong: UNCERTAIN_CLASS, UNCERTAIN_SCOPE, ATTRIBUTE_CHECK, UNCERTAIN_TRACK, LOW_VISIBILITY. Không công bố accuracy/recall/IoU khi chưa có ground truth độc lập.

| Phần | Tác giả | K1 | K2 |
| --- | --- | --- | --- |
| Job 96 | Quyến | Hoàng | Linh |
| Job 97 | Hoàng | Linh | Tuấn |
| Job 98 | Linh | Tuấn | Quyến |
| Job 99 | Tuấn | Quyến | Hoàng |

Bốn tài khoản đều có admin CVAT; quyền truy cập không thay thế việc ghi nhận người sửa và người kiểm. Giữ snapshot trước/sau từng lượt để đối chiếu.
