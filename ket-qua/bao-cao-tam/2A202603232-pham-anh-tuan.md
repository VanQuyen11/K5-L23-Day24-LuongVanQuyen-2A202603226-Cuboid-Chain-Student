# Báo cáo tạm — Phạm Anh Tuấn

Mã sinh viên: 2A202603232

Ngày: 11/12/2026

## Phần việc của tôi

Tôi phụ trách job 99 với 6 frame từ `s04f00` đến `s04f05`. Tôi đã kiểm tra xong phần được giao.

Nhóm dùng TransFusion-L, VoxelNeXt và SAM3 để tạo nhãn trước rồi đưa lên CVAT cho các thành viên kiểm tra. Các lớp cần phân biệt gồm Car, Truck, Bus, Cyclist và Pedestrian.

## Kết quả ban đầu

Phần của tôi có 127 cuboid ở bản nhãn ban đầu, nhiều nhất trong bốn phần của nhóm. Mỗi frame có từ 17 đến 25 cuboid, kèm ảnh từ 7 camera.

| Frame trong job | Mã frame | Cuboid tại mốc upload |
| --- | --- | ---: |
| 0 | s04f00 | 17 |
| 1 | s04f01 | 24 |
| 2 | s04f02 | 24 |
| 3 | s04f03 | 25 |
| 4 | s04f04 | 19 |
| 5 | s04f05 | 18 |
| Tổng | 6 frame | 127 |

Đây là số liệu trước khi kiểm tra. Tôi sẽ cập nhật số lượng sau chỉnh sửa khi bổ sung bản nhãn vào báo cáo.

## Những điểm cần lưu ý

Báo cáo tự động ghi 45 cảnh báo, gồm 30 về liên kết giữa các frame, 11 về tầm nhìn hạn chế và 4 về phạm vi. Với số lượng đối tượng này, tôi chú ý nguy cơ nhãn trùng và các đối tượng bị che khuất. Giữa frame 3 và 4 có khoảng cách 1,499 giây; hệ thống đã tách hai đoạn để tránh nội suy qua chỗ ngắt.

Các cảnh báo trên là gợi ý từ mô hình, có thể có cả đối tượng không được đưa lên CVAT, nên chưa thể xem là số lỗi thực tế. Khi đối chiếu nhãn, cần xem cả điểm LiDAR và ảnh camera, nhất là những trường hợp chưa rõ lớp hoặc hướng của đối tượng.

## Phần còn lại

Tôi đã kiểm tra xong 6 frame. Phần báo cáo còn cần bổ sung bản nhãn sau kiểm tra và nhật ký chỉnh sửa để ghi rõ đối tượng nào đã thay đổi. Kết quả QC5 và so sánh với gold sẽ được cập nhật sau khi nhóm có số liệu.
