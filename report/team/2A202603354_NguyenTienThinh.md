# Báo cáo cá nhân — NguyenTienThinh-2A202603354

## 1. Thông tin thành viên

- Họ tên: Nguyễn Tiến Thịnh
- MSSV: 2A202603354
- Email: GitHub `thinhnguyen83205`
- STT trong nhóm (khớp `<số>.json`): 5
- Khúc phụ trách (frame): 16–24
- Vai trò trong nhóm: Giữ sổ ID (`SO_ID.csv`)

## 2. Phần việc phụ trách

...

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** ...
- **Phase 1 (cuboid):** ...
- **Kiểm chéo & sửa lỗi:** ...
- **Phase 2 (tracking & `gid`):** Em tạo task `P2`, gộp khúc 16–24 thành Track, điền `gid` theo bảng. Em thêm người `gid` 1–5, Car 12, Cyclist 16 ở frame 17–24 vì thấy trong lidar dù ảnh không thấy (ngoài góc camera), nối Van `gid` 17 thêm frame 23–24. Sau đó điền `gid` 18 cho Car (39,7; 6,4), `gid` 20 cho người (23,7; −8,6), thêm khối frame 16 cho `gid` 20.
  - Nhầm: lúc đầu script làm tròn toạ độ khối cũ, đã sửa lại. Thêm khối frame 16 cho `gid` 20 dù ảnh frame 16 không thấy người, chỉ dựa lidar. Khối frame 16 đó không có trong bản nhóm. Hướng và kích thước Car 18 lệch với bài STT 1 mà em chưa sửa.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`
- Bản sau sửa: `nop_bai/p1/5.json`, `nop_bai/p2/5.json`
- Ghi nhận khác (nếu có): `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

Chốt trước với nhóm một bộ kích thước cho mỗi vật, khỏi lệch ở chỗ giao khúc (f7→f8, f16→f17). Dùng Shape đúng quy ước thay vì Track. Hỏi rõ trước là gán theo ảnh hay theo lidar với vật ngoài góc camera. Gán đủ vật ở frame đầu khúc.
