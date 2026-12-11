# Kết quả chạy kiểm tra

`checks.py` đọc snapshot CSV và BIN gốc, chạy bảy luật: phạm vi, sát ranh giới, kích thước, số điểm, đáy, hộp trùng và giá trị thuộc tính che khuất. Script không kiểm được hướng đầu xe hoặc đúng/sai lớp chỉ bằng hình học.

| Phần | Cuboid | Frame | Cờ nền | Cờ ranh giới | Tổng cờ |
| --- | ---: | ---: | ---: | ---: | ---: |
| L1 | 108 | 6 | 11 | 4 | 15 |
| L2 | 61 | 6 | 13 | 4 | 17 |
| L3 | 75 | 6 | 41 | 1 | 42 |
| L4 | 127 | 6 | 19 | 3 | 22 |
| Tổng | 371 | 24 | 84 | 12 | 96 |

Cờ là yêu cầu xem lại, chưa phải lỗi. R_GROUND dùng percentile 5 của điểm quanh footprint và chỉ xuất khi đủ điểm hỗ trợ. Ngưỡng lỗi đáy là 0,30 m; mục tiêu khi chỉnh vẫn là 0,15 m theo guideline. Luật kích thước dùng biên tham chiếu với dung sai 15%, không đo sai lệch 15% so với vật thật. R_OCCLUDED chỉ kiểm giá trị 0/1, không đánh giá che khuất qua ảnh.

Chạy lại một phần:

```powershell
python ket-qua/checks.py ket-qua/snapshots/current_L1.csv --data-vf E:/VIN/Labs/D24/data-vf-download/extracted/Data-VF --out ket-qua/qc-recheck/flags_L1.csv
```

Số đo của 371 hộp được lưu trong `qc-recheck/measurements.csv`. Bản current và bản đọc lại sau upload giống nhau về các trường snapshot; điều này không cho biết thành viên đã mở xem nhãn hay chưa.
