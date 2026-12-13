# Báo cáo cá nhân — TranTuanAnh-2A202603230

## 1. Thông tin thành viên

- Họ tên: Trần Tuấn Anh
- MSSV: 2A202603230
- Email: GitHub `plastma65`
- STT trong nhóm (khớp `<số>.json`): 1
- Khúc phụ trách (frame): 0–3 (frame gối với STT 2 tại frame 3)
- Vai trò trong nhóm: Trưởng nhóm, kiêm viết báo cáo nhóm

## 2. Phần việc phụ trách

- **Trưởng nhóm:** chia khúc và vai ngẫu nhiên bằng seed `king_crab-d26`, điền `TEAM.md`, viết `plan.md`, chép 3 sổ (`QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`) ra gốc repo; ghép Phase 1/Phase 2 bằng `tools/ghep.py`, tự kiểm, commit `Phase 1` và nộp form; viết báo cáo nhóm.
- **Gán khúc 0–3:** tự gán tay toàn bộ cuboid trên CVAT, rà lại vị trí, khoảng cách 40 m, màu sắc và `truncated` trước khi xuất.
- **Kiểm chéo:** kiểm khúc 3–7 của STT 2 (Doãn Tùng Lâm).
- **Chuẩn bị Phase 2:** lập bảng `gid` 1–17 cho khúc 0–3 kèm mô tả màu/vị trí, gửi người giữ sổ ID.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Mình không tham gia buổi hiệu chỉnh và không gán frame 12, chỉ mở frame này để tham khảo. Các quy ước chung mình theo bản đã chốt trong `QUYET_DINH.md`.
- **Phase 1 (cuboid):** Bản gốc 67 khối (frame 0: 16; frame 1–3: 17): 3 Car, 1 Truck, 11 Pedestrian, 1 Cyclist, thêm 1 Van từ frame 1. Bản sau sửa có 69 khối (frame 0: 16; frame 1: 18; frame 2: 17; frame 3: 18). Hai ca khó:
  - *Xe buýt (lớp Truck, dài 11 m):* xe buýt không rõ thuộc lớp nào, vì Van chỉ gồm minibus nhỏ còn Truck là xe tải, đầu kéo. Mình tạm chọn Truck vì kích thước gần mức tham khảo của lớp này và để `uncertain = có` cho nhóm biểu quyết. Chiều dài 11 m là ước lượng theo cỡ xe buýt thường gặp, vì camera và LiDAR chỉ thấy đuôi xe.
  - *Van sát mốc 40 m:* lúc đầu mình đo từ gốc toạ độ, thấy Van ở frame 1 cách 40,6 m nên xóa. Sau khi nhóm chốt (`QUYET_DINH.md` #1) point cloud nằm trong hệ toạ độ cố định còn xe ghi hình tiến dần, nhóm lấy bảng vị trí xe trong `tools/soi_khuc.py` của Hùng làm mốc đo (x ≈ 0,75 ở frame 1). Khoảng cách tính từ xe chỉ còn ≈ 39,8 m nên mình đã gán lại Van ở frame 1 (63 điểm LiDAR, cùng kích thước 4,60 × 1,88 × 1,95 như frame 2–3). Cũng vì đo từ xe, mình gán thêm chiếc Car đỗ xa nhất bên trái tại (40,1; 5,95) ở frame 1 và 3 (cách xe 39,7 m và 38,5 m; 13 và 14 điểm; kích thước 3,90 × 1,75 × 1,50, `occlusion = 2`, `uncertain = có` theo `QUYET_DINH.md` #4). Frame 0 lúc đầu mình cũng gán, nhưng theo bảng chốt thì xe này cách 40,8 m nên đã xóa. Frame 2 không gán vì chỉ còn 9 điểm do bị người đạp xe che; sang Phase 2 sẽ nối qua frame này bằng **Occluded**.
- **Kiểm chéo & sửa lỗi:** Kiểm khúc 3–7 của Lâm: không có lỗi; so frame gối 3 thấy mình thiếu chiếc Car đỗ xa nhất mà Lâm đã gán. Sửa theo `QUYET_DINH.md` #1: gán lại Van frame 1 và gán Car đỗ xa nhất ở frame 1, 3 (frame 0 vượt 40 m theo bảng vị trí xe nhóm chốt). Sau khi sửa, frame 3 của mình và Lâm khớp hoàn toàn. Mọi chỉnh sửa chỉ ghi vào `nop_bai/p1/1.json`, giữ nguyên `goc/1.json`.
- **Phase 2 (tracking & `gid`):** Lập bảng `gid` 1–17 cho khúc 0–3 kèm màu sắc để người sau nhận đúng vật ở frame gối 3.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`
- Bản sau sửa: `nop_bai/p1/1.json`, `nop_bai/p2/1.json`
- Ghi nhận khác: `TEAM.md`, `plan.md`, `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`, `nop_bai/p1/nhom.json`, `nop_bai/p2/nhom.json`

## 5. Tự đánh giá và bài học rút ra

- Quy tắc khoảng cách cần nói rõ đo từ đâu đến đâu, ví dụ từ gốc toạ độ đến tâm khối.
- Cần kiểm tra hệ toạ độ của point cloud trước khi áp dụng quy tắc đó.
- Kích thước nào phải đoán thì đánh dấu `uncertain` và ghi rõ căn cứ.
- Mô tả vật kèm màu sắc giúp đỡ nhầm `gid`, nhất là khi có hai người cùng mặc áo trắng.
