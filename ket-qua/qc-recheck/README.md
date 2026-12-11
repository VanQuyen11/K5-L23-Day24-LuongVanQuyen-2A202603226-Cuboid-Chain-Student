# Hồ sơ kiểm lại

Đọc [kết luận](../decision.md), [mẫu 72 hộp](../qc5.csv), [quét 24 frame](../qc5-frames.csv) và [nhật ký lỗi](audit_recheck.csv).

Ảnh camera, BEV và BIN được giữ tại máy, không đưa vào Git. Các đường dẫn bằng chứng trong CSV tính từ `E:/VIN/Labs/D24/qc-recheck-20261211/`. Bản nhãn gốc dùng để kiểm nằm trong `current.json` tại thư mục này. Các ảnh mẫu là `samples_96.jpg` đến `samples_99.jpg`.

`manifest.json` lưu mã băm snapshot và đối chiếu với mốc upload. `flags_L*.csv` là cờ tự động; `audit_recheck.csv` chỉ chứa lỗi được xác nhận qua kiểm trực quan. Các dòng pending chưa phải kết quả đạt. Ngôn ngữ không dấu trong CSV giúp đọc ổn định bằng công cụ dòng lệnh Windows.
