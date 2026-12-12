# Báo cáo cá nhân — Đặng Thu Hương - 2A202603047

## 1. Thông tin thành viên

- Họ tên: Đặng Thu Hương
- MSSV: 2A202603047
- Email: emdua24@gmail.com
- STT trong nhóm (khớp `<số>.json`): 2
- Khúc phụ trách (frame): 4–9
- Vai trò trong nhóm: Trưởng nhóm

## 2. Phần việc phụ trách

- Trưởng nhóm: điền `TEAM.md`, quản lý repo, chạy `tools/ghep.py` và `tools/kiem_tra.py`, push mốc `Phase 1`.
- Gán nhãn frame 4–9.
- Kiểm chéo khúc của người 3.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Tôi không chỉnh gì ở hai frame này.
- **Phase 1 (cuboid):** Tôi gán tay, dùng Propagate để sao chép box về các frame sau rồi chỉnh tay lại từng object. Vật khó nhất là 2 người ở bên trái xe thu dữ liệu, vì không có điểm ở chân, phải căn chỉnh theo nội suy để khối không bị lơ lửng.
- **Kiểm chéo & sửa lỗi:** Tôi sửa lại xe van và chiều của xe van, xóa những người đi bộ không có trong ảnh camera 2D.
- **Phase 2 (tracking & `gid`):** Với người áo trắng (`gid` 6), tôi không cấp số mới vì đó vẫn là một người. Cấp số mới dễ bị hiểu nhầm thành 2 người, trong khi khoảng cách frame không lớn.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`
- Bản sau sửa: `nop_bai/p1/2.json`, `nop_bai/p2/2.json`
- Bản ghép nhóm: `nop_bai/p1/nhom.json`, `nop_bai/p2/nhom.json`
- Ghi nhận khác: `SO_ID.csv` (`gid` 17), `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

- **Làm tốt:** phân vai và quản lý nhóm.
- **Chưa tốt:** phần gán nhãn.
- **Nếu làm lại:** tôi sẽ dùng Propagate sớm hơn, không cần vẽ lẻ từng box.
- **Sử dụng AI:** tôi dùng AI để chia việc, tóm tắt và làm rõ đề bài, hỗ trợ rà soát dữ liệu.
