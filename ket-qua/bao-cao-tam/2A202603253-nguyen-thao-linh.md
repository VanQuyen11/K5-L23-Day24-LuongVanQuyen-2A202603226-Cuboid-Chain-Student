# Báo cáo tạm — Nguyễn Thảo Linh

Mã sinh viên: 2A202603253

Ngày: 11/12/2026

## Phần việc của tôi

Phần của tôi là job 98, gồm các frame `s03f00` đến `s03f05`. Tôi đã kiểm tra đủ 6 frame được phân công.

Nhóm dùng TransFusion-L, VoxelNeXt và SAM3 để tạo nhãn trước rồi đưa lên CVAT cho các thành viên kiểm tra. Các lớp cần phân biệt gồm Car, Truck, Bus, Cyclist và Pedestrian.

## Kết quả ban đầu

Mô hình tạo ban đầu 75 cuboid cho phần việc của tôi. Điểm đáng chú ý là frame 4 và frame 5 cách nhau 13,5 giây. Vì vậy, hệ thống xử lý frame cuối thành một đoạn riêng, không nội suy chuyển động từ frame trước sang.

| Frame trong job | Mã frame | Cuboid tại mốc upload |
| --- | --- | ---: |
| 0 | s03f00 | 13 |
| 1 | s03f01 | 12 |
| 2 | s03f02 | 11 |
| 3 | s03f03 | 12 |
| 4 | s03f04 | 12 |
| 5 | s03f05 | 15 |
| Tổng | 6 frame | 75 |

Đây là số liệu trước khi kiểm tra. Tôi sẽ cập nhật số lượng sau chỉnh sửa khi bổ sung bản nhãn vào báo cáo.

## Những điểm cần lưu ý

Trong 17 cảnh báo tự động, có 15 cảnh báo về liên kết giữa các frame, 1 về phạm vi và 1 về tầm nhìn hạn chế. Tôi thấy khoảng ngắt thời gian là điểm cần lưu ý khi đọc kết quả này: không nên mặc định đối tượng ở frame cuối phải nối tiếp vị trí của nó ở frame trước.

Các cảnh báo trên là gợi ý từ mô hình, có thể có cả đối tượng không được đưa lên CVAT, nên chưa thể xem là số lỗi thực tế. Khi đối chiếu nhãn, cần xem cả điểm LiDAR và ảnh camera, nhất là những trường hợp chưa rõ lớp hoặc hướng của đối tượng.

## Phần còn lại

Tôi đã kiểm tra xong 6 frame. Phần báo cáo còn cần bổ sung bản nhãn sau kiểm tra và nhật ký chỉnh sửa để ghi rõ đối tượng nào đã thay đổi. Kết quả QC5 và so sánh với gold sẽ được cập nhật sau khi nhóm có số liệu.
