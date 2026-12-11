# Báo cáo tạm — Lương Văn Quyến

Mã sinh viên: 2A202603226

Ngày: 11/12/2026

## Phần việc của tôi

Tôi phụ trách 6 frame từ `s01f00` đến `s01f05` trong job 96 và đã kiểm tra xong phần được giao. Mỗi frame có ảnh từ 7 camera để đối chiếu với LiDAR.

Nhóm dùng TransFusion-L, VoxelNeXt và SAM3 để tạo nhãn trước rồi đưa lên CVAT cho các thành viên kiểm tra. Các lớp cần phân biệt gồm Car, Truck, Bus, Cyclist và Pedestrian.

## Kết quả ban đầu

Phần của tôi có 108 cuboid do mô hình tạo ban đầu. Sáu frame liên tiếp cách nhau khoảng 1 giây, nên có thể dùng các frame liền kề để đối chiếu vị trí và hướng của đối tượng.

| Frame trong job | Mã frame | Cuboid tại mốc upload |
| --- | --- | ---: |
| 0 | s01f00 | 18 |
| 1 | s01f01 | 19 |
| 2 | s01f02 | 21 |
| 3 | s01f03 | 20 |
| 4 | s01f04 | 16 |
| 5 | s01f05 | 14 |
| Tổng | 6 frame | 108 |

Đây là số liệu trước khi kiểm tra. Tôi sẽ cập nhật số lượng sau chỉnh sửa khi bổ sung bản nhãn vào báo cáo.

## Những điểm cần lưu ý

Trong 25 cảnh báo tự động, có 17 cảnh báo về liên kết giữa các frame, 4 về phạm vi và 4 về tầm nhìn hạn chế. Theo tôi, phần cần chú ý nhất là giữ vị trí và hướng của cùng một đối tượng hợp lý qua các frame.

Các cảnh báo trên là gợi ý từ mô hình, có thể có cả đối tượng không được đưa lên CVAT, nên chưa thể xem là số lỗi thực tế. Khi đối chiếu nhãn, cần xem cả điểm LiDAR và ảnh camera, nhất là những trường hợp chưa rõ lớp hoặc hướng của đối tượng.

## Phần còn lại

Tôi đã kiểm tra xong 6 frame. Phần báo cáo còn cần bổ sung bản nhãn sau kiểm tra và nhật ký chỉnh sửa để ghi rõ đối tượng nào đã thay đổi. Kết quả QC5 và so sánh với gold sẽ được cập nhật sau khi nhóm có số liệu.
