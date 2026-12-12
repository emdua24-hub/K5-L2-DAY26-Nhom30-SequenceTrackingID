# Sổ quyết định

| # | Frame, vật | Câu hỏi | Đã chốt | Người ghi |
|---|---|---|---|---|
| 1 | Xe buýt cỡ lớn (xuất hiện qua các khúc frame) | Guideline chỉ có 5 lớp (`Car`, `Van`, `Truck`, `Pedestrian`, `Cyclist`), chưa có lớp riêng cho xe buýt cỡ lớn — nên gán vào lớp nào hay bỏ qua? | Chốt gán lớp `Truck` (vì kích thước tương đương xe tải/xe cỡ lớn, không bỏ qua) để cả nhóm thống nhất. | Đỗ Quang Tùng |
| 2 | Các vật ở sau lưng xe hoặc ngoài góc quay camera (frame 0–24) | Một số thành viên gán cả các vật có điểm LiDAR nhưng không xuất hiện trong ảnh camera — có giữ lại không? | Chốt **chỉ gán các vật nhìn thấy trong khung hình ảnh camera** (đồng thời thỏa ≤ 40 m và ≥ 10 điểm LiDAR), xóa toàn bộ các khối nằm sau lưng xe / ngoài tầm camera. | Đỗ Quang Tùng |
| 3 | Người đi bộ (`Pedestrian`) qua các frame | Có nên áp dụng một kích thước cố định chung cho mọi khối `Pedestrian` không? | Chốt **không áp một kích thước cứng chung**; vẽ ôm sát thân (gồm balô/túi) theo thực tế từng người dựa trên kích thước tham khảo `0,6 × 0,6 × 1,75 m`, giữ kích thước của cùng một người ổn định giữa các frame (lệch ≤ 0,2 m) và khớp nhau tại frame gối. | Đỗ Quang Tùng |
