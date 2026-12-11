# Báo cáo tạm — Phạm Việt Hoàng

Mã sinh viên: 2A202603254

Ngày: 11/12/2026

## Phần việc của tôi

Tôi nhận job 97, gồm 6 frame từ `s02f00` đến `s02f05`. Tôi đã kiểm tra xong phần việc này trên CVAT.

Nhóm dùng TransFusion-L, VoxelNeXt và SAM3 để tạo nhãn trước rồi đưa lên CVAT cho các thành viên kiểm tra. Các lớp cần phân biệt gồm Car, Truck, Bus, Cyclist và Pedestrian.

## Kết quả ban đầu

Bản nhãn ban đầu của tôi có 61 cuboid. Số lượng ở mỗi frame dao động từ 7 đến 14. Các frame cách nhau khoảng 1 giây và có ảnh từ 7 camera để hỗ trợ đối chiếu.

| Frame trong job | Mã frame | Cuboid tại mốc upload |
| --- | --- | ---: |
| 0 | s02f00 | 9 |
| 1 | s02f01 | 7 |
| 2 | s02f02 | 8 |
| 3 | s02f03 | 12 |
| 4 | s02f04 | 11 |
| 5 | s02f05 | 14 |
| Tổng | 6 frame | 61 |

Đây là số liệu trước khi kiểm tra. Tôi sẽ cập nhật số lượng sau chỉnh sửa khi bổ sung bản nhãn vào báo cáo.

## Những điểm cần lưu ý

Kết quả kiểm tra tự động có 15 cảnh báo: 6 về liên kết giữa các frame, 5 về tầm nhìn hạn chế và 4 về phạm vi. Với phần này, tôi chú ý đến các đối tượng bị che khuất hoặc có ít điểm LiDAR. Số cuboid tăng giảm giữa các frame cũng cần xem cùng cảnh thực tế, vì chỉ nhìn số lượng thì chưa thể kết luận có thiếu nhãn.

Các cảnh báo trên là gợi ý từ mô hình, có thể có cả đối tượng không được đưa lên CVAT, nên chưa thể xem là số lỗi thực tế. Khi đối chiếu nhãn, cần xem cả điểm LiDAR và ảnh camera, nhất là những trường hợp chưa rõ lớp hoặc hướng của đối tượng.

## Phần còn lại

Tôi đã kiểm tra xong 6 frame. Phần báo cáo còn cần bổ sung bản nhãn sau kiểm tra và nhật ký chỉnh sửa để ghi rõ đối tượng nào đã thay đổi. Kết quả QC5 và so sánh với gold sẽ được cập nhật sau khi nhóm có số liệu.
