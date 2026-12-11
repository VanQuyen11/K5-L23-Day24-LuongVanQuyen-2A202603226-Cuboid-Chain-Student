# Phiên kiểm tra lại

Ngày 11/12/2026, nhóm yêu cầu kiểm tra lại toàn bộ 24 frame trên CVAT local. Nhóm đã xác nhận các thành viên kiểm tra và QC trước đó. Lượt kiểm tra bổ sung này do Codex thực hiện, ghi riêng để không nhầm với các lượt của thành viên.

## Phạm vi

Workspace `lbx`, project 14. L1–L4 tương ứng với các job 96–99, mỗi job 6 frame. Nhãn hiện tại được đọc trực tiếp từ CVAT trước khi kiểm tra. Đầu vào đối chiếu là BIN gốc, ảnh của 7 camera và calibration đi kèm Data-VF.

| Phần | Thành viên | Task | Job | Frame | Cuboid trước kiểm lại |
| --- | --- | ---: | ---: | --- | ---: |
| L1 | Lương Văn Quyến | 82 | 96 | s01f00–s01f05 | 108 |
| L2 | Phạm Việt Hoàng | 83 | 97 | s02f00–s02f05 | 61 |
| L3 | Nguyễn Thảo Linh | 84 | 98 | s03f00–s03f05 | 75 |
| L4 | Phạm Anh Tuấn | 85 | 99 | s04f00–s04f05 | 127 |

## Cách kiểm

Chạy luật hình học và số điểm trên toàn bộ cuboid. Quét ảnh camera và BEV của cả 24 frame. Chọn thêm 72 cuboid để kiểm chi tiết, 3 hộp mỗi frame, 18 hộp mỗi phần việc. Seed lấy mẫu là `20261211`; ưu tiên có Truck/Bus và dải trên 30–50 m khi frame có đối tượng phù hợp, sau đó chọn ngẫu nhiên các hộp còn lại.

Danh sách mẫu được khóa trước khi đọc kết quả kiểm. Chưa có danh sách frame bẫy do coach chỉ định, nên không tự gọi các frame khó do nhóm chọn là frame bẫy của coach.

## Dấu vết dữ liệu

`snapshots/r0_L*.csv` là nhãn sau lần upload mô hình, khôi phục từ bản đọc lại đã lưu. `snapshots/current_L*.csv` là nhãn đọc từ CVAT khi bắt đầu lượt kiểm lại. Mã băm và kết quả so sánh nằm trong `qc-recheck/manifest.json`.

Không tạo lại các snapshot T/K1/K2 trong quá khứ từ một bản nhãn duy nhất. Hồ sơ của lượt kiểm lại ghi người kiểm là `Codex-QC`, không gán lượt này cho một thành viên.
