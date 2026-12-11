# Guideline V0 — D24 Data-VF, 6 frame/thành viên

## Phạm vi và lớp nhãn
- Áp dụng cho project 14 trên CVAT workspace `lbx`, 4 job 96–99 (tổng 24 frame, mỗi thành viên 6 frame).
- Năm lớp đầu ra: `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`.
- Các đối tượng ngoài 5 lớp (barrier, traffic cone, trailer, xe công trình) không ép vào 5 lớp trên.

## Quy tắc hình học ban đầu
- Tâm xe (Car, Truck, Bus) trong bán kính 50 m; người đi bộ và xe hai bánh (Pedestrian, Cyclist) trong bán kính 40 m.
- Căn đáy hộp sát mặt đường (mục tiêu lệch không quá 0,15 m), hướng đầu xe (`yaw`) khớp với chiều chuyển động/đầu xe trên camera.
- Lưu cuboid riêng từng frame (`shapes`), `source=manual`, không dùng track nội suy.
