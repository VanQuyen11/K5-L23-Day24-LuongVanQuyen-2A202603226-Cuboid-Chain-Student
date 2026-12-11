# Kết quả kiểm lại: Rework

Ngày 11/12/2026, tôi kiểm lại nhãn của bốn job 96–99 trên CVAT. Tôi quét camera và BEV của 24 frame, chạy kiểm tra trên 371 cuboid và xem chi tiết 72 hộp, mỗi phần 18 hộp.

Trong mẫu có 7 hộp xác nhận lỗi chính, tương đương ít nhất 9,72% số hộp đã chọn. Mức này vượt ngưỡng 5%, đủ để kết luận **Rework**. 65 hộp còn lại chưa được chốt đầy đủ mọi tiêu chí; không tính chúng là hộp đạt. Đây là tỷ lệ trên mẫu được chọn có ưu tiên lớp và khoảng cách, không phải ước lượng accuracy của toàn bộ dữ liệu.

Tổng cộng ghi nhận 12 hộp lỗi: 11 lỗi đáy E2 và một lỗi hướng E1. Nhật ký nằm trong [audit_recheck.csv](qc-recheck/audit_recheck.csv). Đã sửa 12 hộp này trên CVAT (job 97, 98) bằng PATCH chỉ các hộp lỗi; đọc lại xác nhận các hộp khác không đổi. Chi tiết trước/sau trong [repair_changes.csv](qc-recheck/repair_changes.csv), snapshot trong `snapshots/before_repair_20261211.json` và `snapshots/after_repair_20261211.json`. Hướng bus 244879 đặt tạm +π/2, cần xác minh lại tâm và chiều cao.

| Phần | Lỗi đã xác nhận | Việc cần làm |
| --- | --- | --- |
| L1 — Quyến | Chưa chốt lỗi | Xác minh hộp bus chồng nhau, che khuất và người đi xe hai bánh có thể bị bỏ sót |
| L2 — Hoàng | 3 E2, 1 E1 | Căn đáy bus 244876–244878; sửa hướng bus 244879 |
| L3 — Linh | 8 E2 | Căn đáy nhóm xe gần, gồm 244923–244927, 244969, 244943, 244945 |
| L4 — Tuấn | Chưa chốt lỗi | Xác minh che khuất sau lan can và nhóm người đứng gần nhau |

Ba hộp bus 244876–244878 có chênh đáy so với nền ước lượng lần lượt 0,881 m, 1,216 m và 0,970 m; camera cho thấy hộp cắt phần thân phía dưới. Hộp 244926 nằm cao trên xe Audi, chênh nền khoảng 0,861 m. Hộp bus 244879 nằm ngang thân xe trong camera 09 và BEV.

Các cờ tự động là ứng viên kiểm, không phải số lỗi đã xác nhận. Ước lượng nền có thể bị ảnh hưởng bởi lề đường và địa hình; cần kiểm mặt cắt trước khi chỉnh z. Không tự dịch tất cả hộp theo một độ lệch chung.

Để xét Release, cần chốt các hộp còn pending, quét lại vật bị bỏ sót và lưu snapshot sau sửa. Chưa có gold và danh sách frame bẫy của coach nên chưa có điểm đối chiếu gold. Các snapshot T/K1/K2 của những lượt trước cũng chưa được cung cấp; lượt kiểm này không thay thế lịch sử đó.

Người thực hiện lượt kiểm lại: Codex-QC, theo yêu cầu của nhóm.
