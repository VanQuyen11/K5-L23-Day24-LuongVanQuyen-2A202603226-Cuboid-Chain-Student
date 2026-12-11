# Đánh giá script trên Data-VF

Đã chạy lại với `C:/Users/quyen/Downloads/Data-VF`. Cả 24 BIN được đối chiếu số điểm với metadata CVAT; tên file và SHA-256 lưu ở `qc-recheck/data_mapping.csv`. Không đưa BIN hoặc ảnh vào repo.

`checks.py` có 7 luật: phạm vi, vùng biên, kích thước, số điểm, đáy, hộp trùng và miền giá trị occluded. R_GROUND đã đổi từ 0,30 m sang **0,15 m** theo CR01. Mọi số đo dưới đây dùng code sau thay đổi này. Công cụ nhận cả mã lỗi đơn và cặp mã lỗi/bằng chứng; so theo snapshot, frame, ID và mã lỗi.

## Kết quả đối chiếu audit

| Vòng | Audit so được | Ngoài mẫu | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | 12 | 0 | 316 | 11 | 11/12 = 91,67% | 11/316 = 3,48% |
| 2 | 144 | 8 | 184 | 6 | 6/144 = 4,17% | 6/184 = 3,26% |

Nguồn đầy đủ: `script_eval_r1.json`, `script_eval_r2.json`; từng cờ: `script_flags_r1.csv`, `script_flags_r2.csv`. Mỗi vòng chạy T và K1 của cả bốn phần, kể cả phần không có audit. Một lỗi còn ở cả T và K1 được tính thành hai quan sát riêng; vì vậy 316 cờ không phải 316 hộp khác nhau. Precision là cận dưới theo audit, không phải tỷ lệ cờ đúng đã được kiểm hết.

**Giới hạn vòng 2:** 152 dòng là nhật ký tổng hợp thay đổi ghi tại K2, nhưng snapshot đầu vào K1 đã chứa bản sau sửa. Tám hộp đã xóa không còn trong K1, được ghi ngoài mẫu E6; nhiều lỗi khác đã được sửa trước snapshot này. Giữ nguyên lượt đã được người dùng xác nhận, không chuyển audit về T để tăng recall. Các số vòng 2 là kết quả đối chiếu hồ sơ hiện có, không phải ước lượng công bằng năng lực phát hiện lỗi trước sửa. Cần nhật ký phát hiện và snapshot đúng thời điểm để đánh giá lại.

Nhật ký vòng 2 còn gộp một số chỉnh chiều cao vào E2. Đổi chiều cao trong snapshot không tự chứng minh trước đó sai kích thước vật thật; vì vậy chưa tự chuyển những dòng này sang E3 chỉ dựa trên độ thay đổi. Khi có bằng chứng xác nhận từng tiêu chí, cần tách đúng mã rồi chạy lại đánh giá theo mã lỗi.

## Ca bắt được, bỏ sót và cờ chưa phân xử

- Vòng 1: R_GROUND bắt 11/11 lỗi E2 trong audit, ví dụ Bus 244876 tại s02f01. E1 của Bus 244879 tại s02f05 không có luật hướng tương ứng nên bị bỏ sót (0/1).
- R_BOUNDARY phát 24 cờ qua hai snapshot/vòng, không có audit cùng mã. Đây là yêu cầu phân xử phạm vi, chưa được coi là báo nhầm.
- Cờ không khớp audit cần xem lại camera/LiDAR trước khi gọi là false positive. Hướng, đúng lớp, vật thiếu và mức che khuất thật vẫn cần người kiểm; kiểm occluded 0/1 chỉ là kiểm dữ liệu.
- R_DUPLICATE hiện gợi ý BEV-IoU >0,60 và giao theo chiều đứng; có thể bỏ sót hai hộp trùng nhưng lệch nhiều. Nhật ký xóa hộp trùng dùng E6; E3 dành cho kích thước.

## Chạy sau sửa trên r2 K2

| Phần | Thành viên | r0 | Đợt toàn bộ: cập nhật | Cả hai đợt: ID đổi | Xóa | Sau sửa | Cờ đáy mới | Cờ biên |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | Lương Văn Quyến | 108 | 29 | 29 | 2 | 106 | 5 | 4 |
| L2 | Phạm Việt Hoàng | 61 | 23 | 26 | 0 | 61 | 7 | 4 |
| L3 | Nguyễn Thảo Linh | 75 | 47 | 55 | 4 | 71 | 3 | 1 |
| L4 | Phạm Anh Tuấn | 127 | 45 | 45 | 2 | 125 | 10 | 3 |
| Tổng | | 371 | 144 | 155 | 8 | 363 | 25 | 12 |

Tổng 37 cờ = 25 đáy + 12 biên. Không tự kết luận 25 cờ là lỗi đã xác nhận. Các file `post_flags_L*.csv` là kết quả mới; `flags_L*.csv` và `measurements.csv` là dữ liệu lịch sử trước sửa, ngưỡng đáy 0,30 m. Kết luận cũ “0 cờ đáy” chỉ áp dụng ngưỡng cũ.

## Tái lập

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --data-vf "C:/Users/quyen/Downloads/Data-VF" --round 1 --schedule ket-qua/schedule.csv --out ket-qua/script_eval_r1.json --flags-out ket-qua/script_flags_r1.csv
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --data-vf "C:/Users/quyen/Downloads/Data-VF" --round 2 --schedule ket-qua/schedule_r2.csv --out ket-qua/script_eval_r2.json --flags-out ket-qua/script_flags_r2.csv
python ket-qua/checks.py ket-qua/snapshots/r2_L1_K2.csv --data-vf "C:/Users/quyen/Downloads/Data-VF" --out ket-qua/qc-recheck/post_flags_L1.csv
```

Lặp lệnh cuối cho L2–L4. `null` trong JSON chỉ biểu thị mẫu số bằng 0 (ví dụ precision E1 không có cờ, hoặc recall UNCERTAIN_SCOPE không có audit), không biểu thị đạt 100% hay thiếu đầu vào. Cột `co_bi_script_co` đã được đối chiếu lại từ các kết quả này; `ngoai_mau` không tính như một cờ bỏ sót trong mẫu số recall.
