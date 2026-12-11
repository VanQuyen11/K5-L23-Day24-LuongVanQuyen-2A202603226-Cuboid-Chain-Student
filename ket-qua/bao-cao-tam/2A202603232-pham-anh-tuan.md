# Báo cáo phần việc — Phạm Anh Tuấn

Mã sinh viên: 2A202603232  
Ngày: 11/12/2026

Mình làm phần L4 (job 99), gồm 6 frame từ `s04f00` đến `s04f05`. Phần này đông đối tượng nhất trong 4 job, lúc đầu có 127 hộp gồm cả xe con và rất nhiều người đi bộ đứng thành nhóm bên lề trái.

Lúc đầu xem qua ảnh thì tưởng ổn nhưng đến lúc kiểm tra kỹ từng hộp theo LiDAR và BEV thì phần của mình cũng phải sửa khá nhiều:
- Có 2 cặp hộp xe con bị trùng nhau trên cùng một xe: ở `s04f03` là `245072` và `245116` (lệch nhau 1,5 m), ở `s04f05` là `245097` và `245104` (lệch nhau 1,45 m, trong đó `245104` bị xoay xéo góc). Mình xóa `245116` và `245104`.
- Ở `s04f04`, xe con `245111` chạy cùng làn với `245086` ở `s04f03` nhưng hướng bị lật ngược 180 độ (`-1,61` thay vì `+1,53`), nên mình đảo lại cho đúng chiều chạy.
- Khoảng hơn bốn chục hộp bị hổng đáy hoặc hụt chiều cao, nặng nhất là `245022` ở `s04f05` (hổng ~0,87 m dù xe nằm ngay gần ego), `245027` ở `s04f00` (~0,75 m), `245110` ở `s04f02` (~0,64 m), `245098` ở `s04f03` (~0,60 m), `245114` ở `s04f05` (~0,56 m). Ngoài ra mấy hộp người đi bộ như `245084` (`s04f02`) hay `245109` (`s04f05`) bị để chiều cao có 0,85–0,88 m, thấp hơn người thật nên mình chỉnh lại chiều cao và hạ đáy xuống mặt vỉa hè.

| Frame | r0 | Xóa | ID đổi từ r0 | Sau sửa |
| --- | ---: | ---: | ---: | ---: |
| s04f00 | 17 | 0 | 7 | 17 |
| s04f01 | 24 | 0 | 10 | 24 |
| s04f02 | 24 | 0 | 8 | 24 |
| s04f03 | 25 | 1 | 9 | 24 |
| s04f04 | 19 | 0 | 6 | 19 |
| s04f05 | 18 | 1 | 5 | 17 |
| Tổng | 127 | 2 | 45 | 125 |

Bảng mới so trực tiếp r0 với r2 K2, tính mỗi ID thay đổi một lần qua cả hai đợt. Riêng đợt toàn bộ có 45 cập nhật; không trộn số này với tổng ID đổi từ r0.

Kiểm tự động mới trên Data-VF dùng ngưỡng đáy 0,15 m: còn 10 cờ đáy và 3 cờ biên. Cần kiểm lại các cờ, không kết luận hết lỗi từ số cờ cũ ở ngưỡng 0,30 m. Công cụ chưa kiểm hướng xe. Các mô tả thao tác phía trên thuộc lịch sử được người dùng xác nhận, không phải kiểm trực quan mới trong lần rà soát hồ sơ.
