# Báo cáo phần việc — Lương Văn Quyến

Mã sinh viên: 2A202603226  
Ngày: 11/12/2026

Mình nhận phần L1 (job 96), gồm 6 frame từ `s01f00` đến `s01f05`. Lúc mới đẩy pre-label lên CVAT thì phần này có 108 hộp, chủ yếu là xe con, thêm mấy chiếc xe buýt, xe tải, người đi bộ và hai hộp Cyclist.

Khi mở 7 góc camera với LiDAR lên soi từng frame, mình thấy phần của mình dính mấy lỗi khá rõ:
- Ở `s01f00`, cái xe con màu trắng phía trước bị chồng hai hộp lên nhau (`244767` và `244801`). Hộp `244801` lệch ra ngoài lề mà lại quay ngược đầu, nên mình xóa hộp đó đi, giữ lại `244767`.
- Ở `s01f04`, chiếc xe buýt rẽ trái ở góc ngã tư cũng bị đẻ hai hộp cắt chéo nhau (`244815` và `244825`). Nhìn trên BEV thấy `244825` nằm đúng thân xe hơn, còn `244815` bị xoay chéo 45 độ, nên mình bỏ `244815`.
- Nhiều hộp bị hổng đáy so với mặt đường khá nặng, ví dụ hộp xe buýt `244825` ở `s01f04` hổng hơn 1 m, xe buýt `244822` ở `s01f03` hổng tầm 0,74 m, mấy chiếc xe tải `244856`, `244835`, `244854` cũng bị treo cao khoảng 0,65–0,74 m. Ngoài ra có mấy hộp xe buýt để chiều cao mặc định 2,7 m bị cụt mất nóc xe trên LiDAR nên mình kéo lại chiều cao và hạ đáy sát mặt đường.

| Frame | r0 | Xóa | ID đổi từ r0 | Sau sửa |
| --- | ---: | ---: | ---: | ---: |
| s01f00 | 18 | 1 | 4 | 17 |
| s01f01 | 19 | 0 | 6 | 19 |
| s01f02 | 21 | 0 | 4 | 21 |
| s01f03 | 20 | 0 | 6 | 20 |
| s01f04 | 16 | 1 | 4 | 15 |
| s01f05 | 14 | 0 | 5 | 14 |
| Tổng | 108 | 2 | 29 | 106 |

Bảng mới so trực tiếp r0 với r2 K2, tính mỗi ID thay đổi một lần qua cả hai đợt. Riêng đợt toàn bộ có 29 cập nhật; không trộn số này với tổng ID đổi từ r0.

Kiểm tự động mới trên Data-VF dùng ngưỡng đáy 0,15 m: còn 5 cờ đáy và 4 cờ biên. Cần kiểm lại các cờ, không kết luận hết lỗi từ số cờ cũ ở ngưỡng 0,30 m. Công cụ chưa kiểm hướng xe. Các mô tả thao tác phía trên thuộc lịch sử được người dùng xác nhận, không phải kiểm trực quan mới trong lần rà soát hồ sơ.
