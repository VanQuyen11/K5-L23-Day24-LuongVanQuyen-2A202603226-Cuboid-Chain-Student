# Báo cáo phần việc — Lương Văn Quyến

Mã sinh viên: 2A202603226  
Ngày: 11/12/2026

Mình nhận phần L1 (job 96), gồm 6 frame từ `s01f00` đến `s01f05`. Lúc mới đẩy pre-label lên CVAT thì phần này có 108 hộp, chủ yếu là xe con, thêm mấy chiếc xe buýt, xe tải, người đi bộ và hai hộp Cyclist.

Khi mở 7 góc camera với LiDAR lên soi từng frame, mình thấy phần của mình dính mấy lỗi khá rõ:
- Ở `s01f00`, cái xe con màu trắng phía trước bị chồng hai hộp lên nhau (`244767` và `244801`). Hộp `244801` lệch ra ngoài lề mà lại quay ngược đầu, nên mình xóa hộp đó đi, giữ lại `244767`.
- Ở `s01f04`, chiếc xe buýt rẽ trái ở góc ngã tư cũng bị đẻ hai hộp cắt chéo nhau (`244815` và `244825`). Nhìn trên BEV thấy `244825` nằm đúng thân xe hơn, còn `244815` bị xoay chéo 45 độ, nên mình bỏ `244815`.
- Nhiều hộp bị hổng đáy so với mặt đường khá nặng, ví dụ hộp xe buýt `244825` ở `s01f04` hổng hơn 1 m, xe buýt `244822` ở `s01f03` hổng tầm 0,74 m, mấy chiếc xe tải `244856`, `244835`, `244854` cũng bị treo cao khoảng 0,65–0,74 m. Ngoài ra có mấy hộp xe buýt để chiều cao mặc định 2,7 m bị cụt mất nóc xe trên LiDAR nên mình kéo lại chiều cao và hạ đáy sát mặt đường.

| Frame | Trước sửa | Đã xóa | Đã chỉnh | Sau sửa |
| --- | ---: | ---: | ---: | ---: |
| s01f00 | 18 | 1 | 4 | 17 |
| s01f01 | 19 | 0 | 6 | 19 |
| s01f02 | 21 | 0 | 4 | 21 |
| s01f03 | 20 | 0 | 6 | 20 |
| s01f04 | 16 | 1 | 4 | 15 |
| s01f05 | 14 | 0 | 5 | 14 |
| Tổng | 108 | 2 | 29 | 106 |

Sau khi sửa và đọc lại từ CVAT thì phần của mình còn 106 hộp (80 Car, 15 Pedestrian, 6 Bus, 3 Truck, 2 Cyclist). Chạy lại script kiểm tra không còn báo lỗi hổng đáy hay trùng hộp nữa, chỉ còn 4 hộp xe con nằm sát mép 48–50 m (`244818`, `244824`, `244852`, `244804`) được giữ nguyên để đối chiếu thêm nếu cần. Mấy chỗ có người đi bộ đứng sát nhau như `244837`–`244840` ở `s01f04` mình soi camera thấy đúng là hai người đi cạnh nhau thật nên không gộp.
