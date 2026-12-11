# Guideline V1 — D24 Data-VF (Sau kiểm tra tự động và đổi yêu cầu)

Áp dụng các cập nhật từ `guideline_v0.md` và `cr_form.csv`:
- **Đáy hộp (`E2`):** kiểm tra toàn bộ hộp có `|bottom - ground| > 0,15 m` theo điểm LiDAR quanh footprint; hạ đáy và kéo lại chiều cao nếu hộp dùng kích thước mẫu bị hụt nóc (ví dụ Car `1,26 m`, Bus `2,70 m`).
- **Hướng đầu xe (`E1`):** đối chiếu trực tiếp camera (đặc biệt `cam09`) và chuỗi frame liên tiếp để phát hiện hộp xoay ngang hoặc ngược 180 độ (như Bus `244879`, `244904`, Car `244966`–`244968`, `245111`).
- **Hộp trùng:** xóa hộp chồng trên cùng một vật thể khi tâm gần nhau và không có hai vật thật trên camera.
- **Vùng biên (`UNCERTAIN_SCOPE`):** các hộp nằm trong vùng đệm 2 m sát ranh giới 40 m / 50 m giữ nguyên và ghi nhận để đối chiếu gold.
- **Kiểm chéo vòng 2:** giữ nguyên tác giả `T` và 6 frame của từng phần, đổi chéo vai `K1` và `K2`.
