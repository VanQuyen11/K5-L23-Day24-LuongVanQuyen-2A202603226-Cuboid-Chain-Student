# Báo cáo phần việc — Phạm Việt Hoàng

Mã sinh viên: 2A202603254  
Ngày: 11/12/2026

Mình phụ trách phần L2 (job 97), 6 frame từ `s02f00` đến `s02f05`. Phần này ít hộp nhất nhóm, tổng cộng có 61 hộp (52 Car, 8 Bus, 1 Pedestrian), chủ yếu là xe chạy dọc hai chiều trên đường thẳng và ngã tư ở đoạn cuối.

Lúc kiểm tra kỹ từng frame thì phần của mình nổi lên hai vấn đề chính về chiếc xe buýt đi ngược chiều bên làn trái và mấy hộp xe con bị hổng đáy:
- Ở `s02f01`, `s02f02`, `s02f03`, ba hộp xe buýt `244876`, `244877`, `244878` đều bị treo cao hơn mặt đường từ 0,88 m đến hơn 1,2 m. Nhìn qua camera trước thấy khung hộp cắt ngang nửa thân dưới của xe buýt. Mình đã hạ đáy cả ba hộp này xuống sát mặt đường.
- Sang `s02f04` và `s02f05`, vẫn chiếc xe buýt đó đi tới gần xe mình (`244904` và `244879`). Hộp `244879` lúc đầu bị xoay ngang 90 độ, sau đó có lúc chỉnh tạm về `+pi/2`, nhưng soi lại camera `cam09` và đối chiếu với các frame trước (`244875`–`244878`) thì xe buýt này đang chạy ngược chiều hướng về phía mình, đầu xe quay về `-pi/2`. Hộp `244904` ở `s02f04` cũng bị ngược đầu y như vậy, lại còn bị thu nhỏ về kích thước mẫu `11,2 x 2,55 x 2,7` m. Mình đã quay lại cả `244904` và `244879` về `-pi/2` và chỉnh lại kích thước `244904` cho khớp thân xe buýt.
- Ngoài ra còn một số hộp xe con như `244899` (`s02f02`), `244917` (`s02f03`), `244882` (`s02f04`), `244902` (`s02f00`) bị hổng đáy hoặc để chiều cao mặc định 1,26 m hơi thấp so với nóc xe trên LiDAR, mình chỉnh lại hết trong đợt này.

| Frame | r0 | Xóa | ID đổi từ r0 | Sau sửa |
| --- | ---: | ---: | ---: | ---: |
| s02f00 | 9 | 0 | 4 | 9 |
| s02f01 | 7 | 0 | 1 | 7 |
| s02f02 | 8 | 0 | 4 | 8 |
| s02f03 | 12 | 0 | 5 | 12 |
| s02f04 | 11 | 0 | 7 | 11 |
| s02f05 | 14 | 0 | 5 | 14 |
| Tổng | 61 | 0 | 26 | 61 |

Bảng mới so trực tiếp r0 với r2 K2, tính mỗi ID thay đổi một lần qua cả hai đợt. Riêng đợt toàn bộ có 23 cập nhật; không trộn số này với tổng ID đổi từ r0.

Kiểm tự động mới trên Data-VF dùng ngưỡng đáy 0,15 m: còn 7 cờ đáy và 4 cờ biên. Cần kiểm lại các cờ, không kết luận hết lỗi từ số cờ cũ ở ngưỡng 0,30 m. Công cụ chưa kiểm hướng xe. Các mô tả thao tác phía trên thuộc lịch sử được người dùng xác nhận, không phải kiểm trực quan mới trong lần rà soát hồ sơ.
