# Báo cáo cá nhân — DoQuangTung-2A202603108

## 1. Thông tin thành viên

- Họ tên: Đỗ Quang Tùng
- MSSV: 2A202603108
- Email: doquangtung19@gmail.com
- STT trong nhóm (khớp `<số>.json`): 1
- Khúc phụ trách (frame): 0–4 (gối frame 4 với người 2)
- Vai trò trong nhóm: Giữ guideline

## 2. Phần việc phụ trách

- Giữ guideline cho cả nhóm: chủ trì thống nhất các ca khó phát sinh ngoài `GUIDELINE.md` và cập nhật vào `QUYET_DINH.md`.
- Gán nhãn 3D cuboid (Phase 1) và gộp Track, cấp `gid` đầu tiên (Phase 2) cho khúc frame `0–4` trên CVAT.
- Ghi nhận danh sách `gid` đầu tiên kèm tọa độ `(x, y)` tại frame gối 4 vào `SO_ID.csv` để người kế tiếp (người 2) nhận lại `gid` và cấp số tiếp theo.
- Kiểm chéo khúc frame `4–9` của người 2 (Đặng Thu Hương) và phối hợp xử lý bất đồng tại frame gối 4.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh & thống nhất quy ước (`QUYET_DINH.md`):** Chủ trì tổng hợp và ghi nhận 3 quy ước chung của nhóm:
  1. Gán xe buýt cỡ lớn vào lớp `Truck` thay vì bỏ qua hoặc xếp vào `Van`.
  2. Chỉ gán các vật nhìn thấy trong khung hình ảnh camera (đồng thời thỏa ≤ 40 m và ≥ 10 điểm LiDAR), xóa toàn bộ các khối nằm sau lưng xe / ngoài tầm camera.
  3. Không áp đặt một kích thước cứng cố định cho `Pedestrian`; vẽ ôm sát thân và balô/túi theo thực tế từng người dựa trên kích thước tham khảo `0,6 × 0,6 × 1,75 m`, giữ kích thước ổn định giữa các frame.
- **Phase 1 (cuboid):** Hoàn thành gán nhãn chế độ `Shape` cho khúc `0–4` với đủ 5 lớp (`Car`, `Van`, `Truck`, `Pedestrian`, `Cyclist`). Bản gốc cá nhân `nop_bai/p1/goc/1.json` gồm 80 khối (`16` khối/frame: 55 `Pedestrian`, 10 `Car`, 5 `Truck`, 5 `Van`, 5 `Cyclist`).
- **Kiểm chéo & sửa lỗi:** Tiếp nhận kết quả kiểm chéo từ QC (`KIEM_CHEO.md`) và xử lý trên bản `nop_bai/p1/1.json` (còn 79 khối, frame 4 còn 15 khối) trong khi giữ nguyên bản gốc trong `goc/`:
  - Xóa các khối nằm ngoài tầm nhìn ảnh camera.
  - Xóa khối `Pedestrian` tại `(20,7; -9,2)` ở frame 4 do chỉ có 5 điểm LiDAR (< 10 điểm theo guideline).
  - Điều chỉnh chiều dài xe buýt (`Truck`) ở cả 5 frame `0–4` từ `5,28 m` lên `12,0 m` (giữ nguyên mặt đuôi) theo đúng thống nhất toàn nhóm.
  - Đối chiếu frame gối 4 với người 2 đạt 0 lỗi thiếu/thừa vật, 0 lỗi khác lớp và 0 lỗi lệch hướng.
- **Phase 2 (tracking & `gid`):** Gộp toàn bộ 79 khối của khúc `0–4` thành 16 `CUBOID TRACK` (0 Shape sót, 0 thiếu/trùng `gid`), kiểm tra nhất quán bằng chế độ `Color by → Instance`. Cấp `gid` đầu tiên từ `1` đến `16` vào `SO_ID.csv` kèm tọa độ `(x, y)` tại frame 4 (bao gồm `gid = 6` cho người đi bộ áo trắng ở frame `0–3` để người 2 nối tiếp từ frame 5), xuất nộp `nop_bai/p2/goc/1.json` và `nop_bai/p2/1.json`. Hoàn thành kiểm chéo Phase 2 khúc `4–9` của người 2 (`nop_bai/p2/2.json`, ghi nhận trong `KIEM_CHEO.md`): khớp 100% 15 vật ở frame gối 4, đủ 17 Track (`gid 1–17`), 0 lỗi tracking và `gid`.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`
- Bản sau sửa: `nop_bai/p1/1.json`, `nop_bai/p2/1.json`
- Ghi nhận khác: `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

- **Tự đánh giá:** Hoàn thành đúng tiến độ và đầy đủ hiện vật cho cả Phase 1 và Phase 2, giữ nguyên bản gốc `goc/` theo đúng quy định, phối hợp kịp thời với nhóm để chốt quy ước và cấp `gid` đầu tiên không làm nghẽn tiến độ các thành viên sau.
- **Bài học rút ra:**
  - Khi gán nhãn 3D LiDAR cần luôn đối chiếu song song với ảnh camera và kiểm tra ngưỡng 40 m / ≥ 10 điểm ngay từ đầu để tránh tốn thời gian vẽ rồi xóa các vật ngoài vùng quy định.
  - Với các vật lớn bị che khuất một phần như xe buýt, cả nhóm cần thống nhất kích thước chuẩn sớm ở bước hiệu chỉnh để không bị lệch kích thước giữa các khúc.
  - Ghi rõ tọa độ `(x, y)` tại frame gối trong `SO_ID.csv` giúp việc bàn giao `gid` giữa các thành viên ở Phase 2 nhanh và tránh tráo ID.
