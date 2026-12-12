# Báo cáo cá nhân — NguyenQuocViet-2A202603224

## 1. Thông tin thành viên

- Họ tên: Nguyễn Quốc Việt
- MSSV: 2A202603224
- Email: vietnguyen10022001@gmail.com
- STT trong nhóm (khớp `<số>.json`): 3
- Khúc phụ trách (frame): 9–15 (gối frame 9 với người 2, frame 15 với người 4)
- Vai trò trong nhóm: Giữ sổ ID

## 2. Phần việc phụ trách

- Gán nhãn 3D cuboid (Phase 1) cho khúc frame 9–15 và frame hiệu chỉnh 12 trên CVAT.
- Gộp Track và điền `gid` (Phase 2) cho khúc 9–15: nối `gid` từ khúc 2 tại frame gối 9, giữ đúng một Track cho mỗi vật và bàn giao `gid` tại frame gối 15 cho người 4.
- Giữ sổ ID: quản lý `SO_ID.csv`, cấp `gid` mới cho vật xuất hiện lần đầu trong khúc, rà `gid` trùng/thiếu tại các frame gối 9 và 15.
- Kiểm chéo khúc frame 15–24 của người 4 theo phân công trong `TEAM.md`.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 12):** Gán độc lập 12 khối, trong đó gán xe buýt cỡ lớn vào lớp `Truck` (người 4 bỏ qua). Các chỗ khác nhau góp phần chốt quy ước 1 (xe buýt = `Truck`) và quy ước 2 (chỉ gán vật thấy trong ảnh camera, ≤ 40 m, ≥ 10 điểm LiDAR) trong `QUYET_DINH.md`.
- **Phase 1 (cuboid):** Bản gốc `nop_bai/p1/goc/3.json` gồm 85 khối trên 7 frame 9–15 (47 `Pedestrian`, 19 `Car`, 7 `Van`, 7 `Truck`, 5 `Cyclist`), đối chiếu cả point cloud và ảnh camera. Tiếp nhận các lỗi QC của khúc 3 trong `KIEM_CHEO.md` và đã sửa: hạ đáy xe đỗ ở `(15,8; 6,1)` frame 10–11 xuống mặt đất (z ≈ -1,0); đặt lại hướng 0° cho xe này ở frame 12–13; đổi xe VW van sang lớp `Van`; thêm 2 `Pedestrian` ở `(50,1; -5,9)` và `(50,3; -6,8)` frame 15 (`uncertain = có`); kéo dài xe buýt lên 12 m và giữ nguyên mặt đuôi.
- **Kiểm chéo & sửa lỗi:** Đối chiếu frame gối 9 với khúc 2 để nhận đúng `gid` của 13 vật có mặt và cấp số cho phần còn lại; phần lệch kích thước tại frame gối 15 với khúc 4 được ghi nhận trong `KIEM_CHEO.md`. Kiểm chéo khúc 15–24 của người 4 (`nop_bai/p2/4.json`): 15 Track (`gid 6–22`), tâm khớp tuyệt đối tại frame 15, kích thước cố định theo Track, `Outside`/`Occluded` và `gid` đúng, 0 Shape rời — **đạt, 0 lỗi**, ghi tại `KIEM_CHEO.md`.
- **Phase 2 (tracking & `gid`):** Gộp các cuboid của khúc 9–15 thành 16 `CUBOID TRACK`, không còn Shape rời, gồm `gid 1, 2, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19`:
  - Dùng lại `gid 1–17` của khúc 2 tại frame 9.
  - Tiếp tục `gid 6` (người đi bộ áo trắng) từ frame 10 đến 15 sau khi khuất.
  - Cấp mới `gid 18` và `gid 19` cho 2 `Pedestrian` xuất hiện ở frame 15 tại `(50,1; -5,9)` và `(50,3; -6,8)`, ghi vào `SO_ID.csv` (commit `34feb12`).
  - **Còn tồn:** 5 Track còn lệch kích thước tại frame gối 15 (`gid 7, 9, 14, 15, 17`, hiện còn 3 `gid` 7, 15, 17 lệch > 15%) và một số Track lệch 0,21–0,37 m giữa các keyframe, đã ghi trong `KIEM_CHEO.md`, chưa xử lý xong.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`
- Bản sau sửa: `nop_bai/p1/3.json`, `nop_bai/p2/3.json`
- Ghi nhận khác: `SO_ID.csv` (`gid 18–19`), `KIEM_CHEO.md`, `QUYET_DINH.md`

## 5. Tự đánh giá và bài học rút ra

- **Tự đánh giá:** Hoàn thành gán nhãn Phase 1 và gộp Track/cấp `gid` Phase 2 cho khúc 9–15; nối đúng `gid` tại frame gối 9, bàn giao dải `gid` cho người 4 và kiểm chéo khúc 15–24 của người 4 đạt 0 lỗi. Điểm cần khắc phục: kích thước Track tại frame gối 15 và một số Track chưa đồng nhất, cần hoàn tất trước khi ghép `nhom.json`.
- **Bài học rút ra:**
  - Lớp `Car`/`Van` của xe nhỏ phải quyết định theo ảnh camera, không chỉ theo hình dạng point cloud (ca xe VW van).
  - Kích thước phải cố định từ keyframe đầu và khớp frame gối; đổi kích thước ở frame gối làm khúc kề bên lệch dù `gid` đúng.
  - Với vai trò giữ sổ ID, ghi toạ độ `(x, y)` tại frame gối trong `SO_ID.csv` giúp người sau nhận đúng `gid`, tránh tráo ID.
