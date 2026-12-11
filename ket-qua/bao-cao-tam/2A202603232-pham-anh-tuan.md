# Báo cáo tạm — Phạm Anh Tuấn

- Mã sinh viên: 2A202603232
- Ngày lập báo cáo: 11/12/2026 (UTC+7)
- Phần việc: workspace `lbx`, project 14, task 85, job 99
- Trạng thái: đã kiểm tra theo xác nhận của đại diện nhóm; đang tổng hợp hồ sơ minh chứng.

## Phần việc của tôi

Tôi được phân công 6 frame, từ `s04f00` đến `s04f05`, kèm 42 ảnh từ 7 camera. Tôi đã kiểm tra phần việc được giao; nội dung này được ghi theo xác nhận của đại diện nhóm khi lập báo cáo. Báo cáo hiện chưa có nhật ký chi tiết để phân tách từng lượt T, K1 và K2 hoặc thống kê số đối tượng tôi đã chỉnh sửa.

## Dữ liệu và nhãn khởi tạo

Tôi ghi nhận hệ thống đã tạo nhãn khởi tạo bằng TransFusion-L và VoxelNeXt với ensemble 4-way TTA, kết hợp SAM3 để đối chiếu camera và hỗ trợ hợp nhất 2D–3D. Đầu vào suy luận sử dụng intensity từ BIN gốc; tọa độ XYZ đã được đối chiếu với PCD hiển thị trong CVAT.

Nhãn đã được đưa lên job dưới dạng cuboid shapes với `source=manual`. Đây là thuộc tính lưu trữ theo yêu cầu của nhóm; các cuboid khởi tạo vẫn do mô hình tạo ra. Năm lớp của project là Car, Truck, Bus, Cyclist và Pedestrian.

Tôi sử dụng bảng dưới đây để mô tả mốc đọc lại sau khi upload, trước khi đối chiếu với kết quả kiểm tra của thành viên. Các con số không đại diện cho snapshot cuối sau chỉnh sửa.

| Frame trong job | Mã frame | Cuboid tại mốc upload |
| --- | --- | ---: |
| 0 | s04f00 | 17 |
| 1 | s04f01 | 24 |
| 2 | s04f02 | 24 |
| 3 | s04f03 | 25 |
| 4 | s04f04 | 19 |
| 5 | s04f05 | 18 |
| Tổng | 6 frame | 127 |

Mốc đọc lại xác nhận 127 cuboid, không có CVAT track, và tọa độ khớp payload đã upload. Trạng thái job tại mốc đó là `new`; tôi không dùng trạng thái cũ này để phủ nhận xác nhận kiểm tra sau đó của nhóm.

## Đối chiếu chất lượng

Báo cáo tự động của pipeline ghi 45 cờ ứng viên trong phần việc của tôi:

| Nhóm cờ | Số lượng |
| --- | ---: |
| UNCERTAIN_SCOPE | 4 |
| UNCERTAIN_TRACK | 30 |
| LOW_VISIBILITY | 11 |

Các cờ này thuộc đầu ra ứng viên và liên kết nội bộ của pipeline, có thể bao gồm đối tượng không được upload. Tôi không coi chúng là số lỗi đã xác nhận hoặc tính tỷ lệ lỗi bằng cách chia cho số cuboid trên CVAT. Kiểm tra tự động tại mốc khởi tạo có `overall_pass=false`; kết quả này chưa phải kết luận chất lượng sau khi nhóm kiểm tra.

Tôi ưu tiên các trường hợp liên kết theo thời gian và tầm nhìn hạn chế vì đây là hai nhóm cờ chiếm nhiều nhất trong phần việc của tôi. Tôi chú ý nguy cơ cuboid trùng và việc suy diễn chuyển động qua đoạn ngắt.

Giữa frame 3 và 4 có khoảng cách 1,499 giây. Pipeline tách đoạn [0–3] và [4–5] theo ngưỡng 1,25 giây.

## Nguyên tắc tôi dùng để tổng hợp kết quả

Tôi lấy guideline V2 gắn với project làm tài liệu tham chiếu: phạm vi xe 50 m, người và xe hai bánh 40 m; chú ý vùng sát ranh giới 2 m; đối chiếu hình học bằng các góc nhìn LiDAR và camera đã hiệu chuẩn. Với trường hợp mơ hồ về lớp, hướng hoặc độ che khuất, báo cáo cần ghi bằng chứng quan sát trước khi kết luận.

Tôi không công bố precision, recall hoặc IoU vì chưa có kết quả đối chiếu gold. Tôi cũng không tự điền số cuboid đã sửa, thời lượng kiểm tra hoặc kết luận QC5 khi chưa có hồ sơ tương ứng.

## Phần hoàn thiện hồ sơ

Tôi đã hoàn thành bước kiểm tra theo xác nhận của nhóm. Để báo cáo cuối có thể truy vết, phần hồ sơ của tôi còn cần:

- Gắn snapshot sau kiểm tra với đúng phiên bản nhãn và frame.
- Bổ sung audit về những chỉnh sửa thực tế, gồm ID đối tượng, vấn đề, xử lý và người kiểm theo vai.
- Xác định các lượt T/K1/K2 đã thực hiện từ nhật ký thực tế.
- Đối chiếu lại cờ tự động với nhãn sau kiểm tra và ghi các ca còn cần phân xử.
- Tổng hợp kết quả QC5 và số liệu gold khi có kết quả được cung cấp.

## Kết luận tạm

Tôi đã kiểm tra 6 frame thuộc job 99. Báo cáo này ghi nhận phần việc của tôi và mốc nhãn khởi tạo 127 cuboid; kết quả chỉnh sửa chi tiết sẽ được bổ sung từ snapshot và audit sau kiểm tra. Tôi chưa coi báo cáo tạm này là quyết định nghiệm thu cuối cùng.

---

Báo cáo được soạn với hỗ trợ AI ở ngôi thứ nhất theo yêu cầu của nhóm. Xác nhận “đã kiểm tra” do đại diện nhóm cung cấp ngày 11/12/2026. Số liệu kỹ thuật lấy từ `cvat-readback/verification.json` và `job_99_intensity/summary.json` trong đợt chạy `detection-run-20261210`; dữ liệu gốc và thông tin đăng nhập không đưa vào Git.
