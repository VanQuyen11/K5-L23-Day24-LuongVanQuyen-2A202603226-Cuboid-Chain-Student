# Báo cáo phần việc — Nguyễn Thảo Linh

Mã sinh viên: 2A202603253  
Ngày: 11/12/2026

Phần việc của mình là L3 (job 98), gồm 6 frame từ `s03f00` đến `s03f05`. Lúc đầu tổng số nhãn là 75 hộp, chủ yếu là xe con nối đuôi nhau khá sát và vài người đi bộ trên vỉa hè bên trái.

Trong bốn phần thì job 98 bị lỗi hổng đáy nhiều nhất, gần như cả dãy xe ở làn bên phải và phía sau đều bị nâng cao lên khoảng 0,5–0,9 m so với mặt đường:
- Chiếc xe con màu xám và bạc ở làn phải (`244923`–`244927`, `244943`–`244947`, `244969`, `244918`–`244922`, `244970`) bị treo lơ lửng rất rõ khi bật camera lên xem. Mình phải hạ đáy lại cả chuỗi các frame chứ không chỉ một hai frame lẻ.
- Chiếc xe con ngay phía sau xe mình ở các frame `s03f00`, `s03f01`, `s03f02`, `s03f04` bị model tạo thành hai hộp chồng lên nhau (`244938` trùng với `244958`, `244939` với `244959`, `244940` với `244960`, `244942` với `244961`), tâm chỉ cách nhau tầm 1,2 m. Mình kiểm tra điểm LiDAR thì bộ `244938`–`244942` ôm đúng xe hơn nên xóa 4 hộp dư `244958`–`244961`.
- Xe con ở cụm `244966`, `244967`, `244968` (frame `s03f00`, `s03f01`, `s03f03`) đi cùng chiều với làn ngược chiều bên đó nhưng lại bị quay ngược đầu (`yaw` khoảng `+1,48`), nên mình xoay lại về `-1,56` cho khớp với `244977` ở frame sau.
- Ngoài ra ở `s03f05` có hộp xe con `244975` và người đi bộ `244989` bị hổng khá nhiều (lần lượt ~0,96 m và ~0,66 m) cùng mấy hộp dùng kích thước mẫu `h = 1,26` m bị hụt nóc, mình đều hạ đáy và kéo lại chiều cao cho vừa cụm điểm LiDAR.

| Frame | r0 | Xóa | ID đổi từ r0 | Sau sửa |
| --- | ---: | ---: | ---: | ---: |
| s03f00 | 13 | 1 | 9 | 12 |
| s03f01 | 12 | 1 | 9 | 11 |
| s03f02 | 11 | 1 | 7 | 10 |
| s03f03 | 12 | 0 | 10 | 12 |
| s03f04 | 12 | 1 | 10 | 11 |
| s03f05 | 15 | 0 | 10 | 15 |
| Tổng | 75 | 4 | 55 | 71 |

Bảng mới so trực tiếp r0 với r2 K2, tính mỗi ID thay đổi một lần qua cả hai đợt. Riêng đợt toàn bộ có 47 cập nhật; không trộn số này với tổng ID đổi từ r0.

Kiểm tự động mới trên Data-VF dùng ngưỡng đáy 0,15 m: còn 3 cờ đáy và 1 cờ biên. Cần kiểm lại các cờ, không kết luận hết lỗi từ số cờ cũ ở ngưỡng 0,30 m. Công cụ chưa kiểm hướng xe. Các mô tả thao tác phía trên thuộc lịch sử được người dùng xác nhận, không phải kiểm trực quan mới trong lần rà soát hồ sơ.
