# Báo cáo nhóm — Day 26

## 1. Thông tin nhóm

- Tên nhóm: Nhom30
- Số thành viên: 4
- Thành viên, MSSV, khúc frame và vai trò: xem [TEAM.md](../../TEAM.md)

## 2. Quy trình phối hợp và hiệu chỉnh

Cả nhóm gán độc lập frame 0 và frame 12 trong task `P1`, sau đó đặt cạnh nhau để so. Số khối còn lưu trong bản gốc `nop_bai/p1/goc/`:

| Frame | Người 1 (Tùng) | Người 4 (Huỳnh) | Người 3 (Việt) | Khác nhau chính |
|---|---:|---:|---:|---|
| 0 | 16 | 15 | — | Người 1 gán xe buýt là `Truck`, người 4 bỏ qua; xe van người 1 gán `Van` |
| 12 | — | 11 | 12 | Người 3 gán xe buýt là `Truck`, người 4 bỏ qua |

Người 2 chỉ còn giữ 2 khối ở frame 0 vì đã xoá frame hiệu chỉnh sau khi chốt (theo `HUONG_DAN.md`). Từ các chỗ khác nhau, nhóm chốt 3 quy ước trong [QUYET_DINH.md](../../QUYET_DINH.md):

1. Xe buýt cỡ lớn gán lớp `Truck`.
2. Chỉ gán vật nhìn thấy trong ảnh camera (≤ 40 m, ≥ 10 điểm LiDAR); xoá khối ở sau lưng xe hoặc ngoài góc camera.
3. Không áp kích thước cứng cho `Pedestrian`; vẽ ôm theo thực tế quanh mức `0,6 × 0,6 × 1,75 m` và giữ ổn định cho cùng một người qua các frame.

Sau Phase 1, QC (người 4) kiểm chéo cả 3 khúc còn lại và ghi 9 lỗi vào [KIEM_CHEO.md](../../KIEM_CHEO.md); nhóm ghi thêm 1 lỗi cho khúc 4. Cả 10 lỗi đã sửa. Ở Phase 2, người 1 kiểm khúc 2 (đạt, 0 lỗi) và người 4 kiểm frame gối 15 với khúc 3. `gid` được cấp nối tiếp theo [SO_ID.csv](../../SO_ID.csv): người 1 cấp `1–16`, người 2 cấp `17`, người 3 cấp `18–19`, người 4 cấp `20–22`.

## 3. Số liệu bất đồng trước và sau xử lý

Số dòng đếm bằng `tools/ghep.py`: lần đầu ghép trên bản gốc `nop_bai/p*/goc/`, lần sau ghép trên bản đã sửa `nop_bai/p*/<số>.json`.

| Phase | Số dòng bất đồng ban đầu | Số dòng sau khi xử lý | Loại lỗi gặp nhiều nhất |
|---|---:|---:|---|
| Phase 1 (`khac_biet_p1.csv`) | 47 | 26 | Kích thước lệch quá 15% (`Pedestrian` ở frame gối) |
| Phase 2 (`khac_biet_p2.csv`) | 9 | 9 | Kích thước lệch quá 15% ở frame gối 9 và 15 |

- **Phase 1:** 47 dòng ban đầu gồm 26 dòng kích thước lệch, 17 dòng "chỉ một người gán", 2 dòng khác lớp `Car`/`Van` và 2 dòng hướng lệch quá 15°. Sau khi sửa đã hết lỗi thiếu vật, khác lớp và lệch hướng:
  - Xoá các `Pedestrian` sau lưng xe (x < 0) theo quy ước 2.
  - Xoá `Pedestrian` 5 điểm ở frame 4.
  - Thống nhất xe buýt là `Truck` dài 12 m.
  - Đổi xe VW van về `Van`.
  - Thêm `Car` thiếu ở frame 9.
- **Phase 1, còn lại:** 26 dòng đều là kích thước lệch quá 15%, phần lớn là `Pedestrian`. Theo quy ước 3, mỗi người vẽ ôm người đi bộ theo số điểm mình thấy, nên tỉ lệ lệch trên khối nhỏ (0,5–0,7 m) dễ vượt 15%. Nhóm chấp nhận các dòng này vì `nop_bai/p1/` đã khoá sau mốc phút 130.
- **Phase 2:** cả 9 dòng đều là kích thước lệch ở frame gối, không có lỗi `thiếu gid`, `khác gid`, `một gid cho hai khối` hay `một gid có nhiều lớp`. Ghép `--track` ra đủ 22 Track, khớp `gid 1–22` trong `SO_ID.csv`. 5 dòng ở frame 15 (`gid 7, 9, 14, 15, 17`) đã ghi vào `KIEM_CHEO.md` và đang chờ người 3 sửa.

## 4. Ba ca khó nhất

1. **Xe buýt cỡ lớn ở làn giữa (`gid 10`, frame 0–24).**
   - Guideline không có lớp xe buýt. Ở bước hiệu chỉnh, người 1 và người 3 gán `Truck`, người 4 bỏ qua.
   - Sau khi chốt `Truck`, mỗi khúc chỉ khớp phần đuôi nhìn thấy nên chiều dài lệch nhau: 5,28 m (khúc 1), 5,28–5,96 m (khúc 2), 7,06 m (khúc 3) và 12 m (khúc 4).
   - Nhóm chốt dài 12 m theo kích thước xe buýt thật, giữ nguyên mặt đuôi khi kéo dài và đặt `uncertain = có` vì đầu xe bị che. Lý do: nếu mỗi khúc một kích thước thì khi ghép Track, khối sẽ co giãn ở frame gối.
2. **Xe VW van bên trái (`gid 14`).**
   - Người 1 và người 2 gán `Van`, người 3 gán `Car`, gây 2 dòng "khác lớp" và 2 dòng "hướng lệch" ở frame 4 và 9.
   - Nhìn từ đám mây điểm, xe thấp và ngắn nên dễ nhầm với `Car`. Đối chiếu ảnh camera thì đây là xe van (thân hộp, mui cao).
   - Nhóm chốt `Van` và sửa khúc 3 ở frame 9–15. Bài học: lớp `Car`/`Van` phải quyết định bằng ảnh camera, không chỉ dựa vào LiDAR.
3. **Xe đỗ bị xe buýt che (`gid 17`, frame 15–24).**
   - Ở frame 17–20, xe buýt đi qua che xe đỗ bên trái nên khối gần như không còn điểm LiDAR. Đến frame 21 xe hiện lại ở đúng vị trí cũ.
   - Có hai cách xử lý: tách thành Track mới với `gid` mới, hoặc giữ một Track.
   - Nhóm chốt giữ một Track, bật `Occluded` ở frame 17–20, theo hướng dẫn "vật khuất hẳn rồi hiện lại thì gộp chung một Track". Xe không di chuyển nên vị trí nội suy vẫn đúng.
   - Cùng khúc này, người đi bộ `gid 18` ban đầu bị bật `Occluded` ở frame 18. Đếm lại thì khối vẫn có 23 điểm, nên đã tắt `Occluded` và chỉ giữ ở frame 19 (dưới 10 điểm).

## 5. Tổng hợp đóng góp

Chi tiết đóng góp của từng thành viên nằm trong [TEAM.md](../../TEAM.md) và các tệp `report/team/<MSSV>_<HoTen>.md`.

## 6. Nếu làm lại (đề xuất bổ sung guideline)

- **Chốt kích thước chuẩn cho vật lớn ngay từ bước hiệu chỉnh** (xe buýt, xe tải). Ghi luôn quy tắc "giữ mặt nhìn thấy, kéo dài về phía bị che" để các khúc không lệch 5–12 m.
- **Kích thước `Pedestrian` ở frame gối:** người khúc sau chép kích thước khối của người khúc trước tại frame gối thay vì vẽ lại. Như vậy sẽ bỏ được phần lớn 26 dòng lệch kích thước ở Phase 1.
- **Kích thước Track cố định từ keyframe đầu:** không đổi kích thước ở keyframe frame gối; nếu cần đổi thì báo người khúc kề bên để cùng sửa.
- **Dùng số điểm LiDAR để quyết định** giữ/xoá khối (ngưỡng 10 điểm) và bật/tắt `Occluded`, không chỉ nhìn bằng mắt.
- **Kiểm chéo sớm hơn:** chạy `tools/ghep.py` ngay khi có bản nháp, trước khi mỗi người gán hết khúc, để phát hiện khác lớp và lệch hướng khi còn ít khối phải sửa.
