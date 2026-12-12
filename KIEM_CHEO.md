# Biên bản kiểm chéo

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| 1 | Phạm Huỳnh → Đỗ Quang Tùng | 4 | Pedestrian ở (20,7; -9,2) | Khối chỉ có 5 điểm LiDAR (< 10 theo guideline), chị Hương không gán vật này | Có: đã xoá khối (CVAT job 63) |
| 1 | Phạm Huỳnh → Nguyễn Quốc Việt | 10–11 | Car đỗ ở (15,8; 6,1) | Đáy khối lơ lửng, có 92–234 điểm nằm dưới khối | Có: hạ đáy xuống mặt đất (z ≈ -1,0) |
| 1 | Phạm Huỳnh → Nguyễn Quốc Việt | 12–13 | Car đỗ ở (15,8; 6,1) | Hướng khối bị lật 179° so với frame 9–11 (xe quay đuôi về phía xe ghi hình) | Có: đặt lại hướng 0° |
| 1 | Phạm Huỳnh → Nguyễn Quốc Việt | 9–15 | VW van ở (27–33; 3,6) | Gán `Car`, nhưng trong ảnh là van; chị Hương gán `Van` | Có: đổi lớp sang `Van` |
| 1 | Phạm Huỳnh → Nguyễn Quốc Việt | 15 | 2 Pedestrian ở (50,1; -5,9) và (50,3; -6,8) | Thiếu khối; hai người cách xe khoảng 38 m, vẫn trong phạm vi 40 m | Có: thêm 2 khối (`uncertain = có`) |
| 1 | Phạm Huỳnh → Nguyễn Quốc Việt | 9–15 | Xe buýt (Truck) | Dài 7,06 m (chỉ khớp phần đuôi), xe buýt thật khoảng 12 m; khúc 15–24 vẽ 12 m | Có: đổi dài thành 12 m, giữ nguyên mặt đuôi |
| 1 | Phạm Huỳnh → Đỗ Quang Tùng | 0–4 | Xe buýt (Truck) | Dài 5,28 m, nhóm chốt 12 m | Có: đổi dài thành 12 m, giữ nguyên mặt đuôi |
| 1 | Phạm Huỳnh → Đặng Thu Hương | 4–9 | Xe buýt (Truck) | Dài 5,28–5,96 m, nhóm chốt 12 m | Có: đổi dài thành 12 m, giữ nguyên mặt đuôi |
| 1 | Phạm Huỳnh → Đặng Thu Hương | 9 | Car (SLK) ở (31,9; 6,4) | Thiếu khối; anh Việt và Huỳnh đều gán xe này (52 điểm trong khối) | Có: thêm khối |
| 1 | Nhóm → Phạm Huỳnh | 17 | Car ở (39,7; 6,4) | Khối chỉ có 6 điểm LiDAR (< 10) | Có: đã xoá khối |
| 2 | Đỗ Quang Tùng → Đặng Thu Hương | 4–9 | Toàn bộ 17 Track (`gid 1–17`) | Kiểm tra đối chiếu khúc `4–9` và frame gối `4`: 0 lỗi thiếu/trùng `gid`, 0 vỡ Track, 0 đổi lớp; khớp 100% 15 vật tại frame 4, nối đúng `gid 6` (f5–8) và cấp đúng `gid 17` (f8–9) | Đạt (không cần sửa) |
| 2 | Phạm Huỳnh → Nguyễn Quốc Việt | 15 | `gid` 7, 9, 15 (Pedestrian), 17 (Car), 14 (Van) | Ghép thử `--track` cả 4 tệp: 22 Track, không thiếu/trùng/tráo `gid`; nhưng 5 vật lệch kích thước > 15% tại frame gối 15 do khúc 3 đổi kích thước ở keyframe 15 (vd. `gid 17` dài 3,6 m ở f9–14 → 3,36 m ở f15; `gid 7` dài 0,68 → 0,48 m) trong khi khúc 4 giữ cố định. Sau khi `3.json` cập nhật, còn 3 `gid` (7, 15, 17) lệch > 15% | Chưa: chờ anh Việt chỉnh keyframe f15 theo kích thước Track của khúc 4 rồi xuất lại `3.json` |
| 2 | Nguyễn Quốc Việt → Phạm Huỳnh | 15–24 | 15 Track (`gid 6–22`) | Đối chiếu Track, kích thước, `Outside`/`Occluded`, `gid` với khúc 3 tại frame gối 15 và `SO_ID.csv` | Đạt: tâm khớp tuyệt đối tại f15, kích thước cố định (spread 0), nối đúng `gid`, 0 Shape rời trong khúc |
