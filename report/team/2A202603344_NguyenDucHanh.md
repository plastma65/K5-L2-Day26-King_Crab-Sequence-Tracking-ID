# Báo cáo cá nhân — NguyenDucHanh-2A202603344

## 1. Thông tin thành viên

- Họ tên: Nguyễn Đức Hạnh
- MSSV: 2A202603344
- Email: GitHub `duchanhdev`
- Nhóm / Lớp: KingCrab · L2 (theo `TEAM.md`; repo nhóm `plastma65/K5-L2-Day26-King_Crab-Sequence-Tracking-ID`)
- STT trong nhóm (khớp `<số>.json`): 3
- Khúc phụ trách (frame): 7–11 (gối frame 7 với STT 2, frame 11 với STT 4)
- Vai trò trong nhóm: Kiểm hướng và kích thước (rà lệch size/yaw ở frame gối và trong `khac_biet*.csv`)

## 2. Phần việc phụ trách

- Rà lệch kích thước và hướng của cuboid ở các frame gối (7 và 11) và trong báo cáo ghép `khac_biet_p1.csv`, `khac_biet_p2.csv`.
- Kiểm chéo khúc của STT 4 (Hoàng Mạnh Hùng, frame 11–16) theo vòng tròn 3 → 4.
- Gửi mọi lỗi phát hiện cho người giữ QC (Hùng) để ghi `KIEM_CHEO.md`; chủ khúc tự sửa.

**Ghi chú phân công lại:** Khúc 7–11 (cả Phase 1 và Phase 2) do Hoàng Mạnh Hùng gán trên CVAT theo phân công lại của trưởng nhóm (xem `TEAM.md`, commit `7d611a7` và `4aa277a`). Vì vậy bản `nop_bai/p1/3.json`, `nop_bai/p2/3.json` không phải sản phẩm gán tay của tôi; phần việc thực tế của tôi là kiểm size/yaw và kiểm chéo.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** tham gia đọc lại kết quả hiệu chỉnh của nhóm; các quy ước chốt nằm trong `QUYET_DINH.md`.
- **Phase 1 (cuboid):** không gán khối cho khúc 7–11 (đã phân công lại cho Hùng, lý do trên).
- **Kiểm chéo & sửa lỗi:** chạy `tools/soi_khuc.py` cho các khúc 2, 3, 4, 5 (có/không `--ke`) ở cả hai Phase, rồi ghi kết quả vào `KIEM_CHEO.md`:
  - Khúc 7–11 (`3.json`): Pedestrian gid 2 và 3 có chiều dài 0,95 m (tham khảo 0,6 m) ở mọi frame 7–11.
  - Frame gối 11: Van tại (31,4; 3,4) lệch kích thước > 15% giữa `3.json` và `4.json`.
  - Frame gối 7 (với Lâm): 5 vật chỉ một bên gán; Cyclist và 7 Pedestrian lệch kích thước > 15%.
  - Frame gối 16 (với Thịnh): 7 vật chỉ một bên gán; 4 vật lệch kích thước > 15%.
  - Phase 2 (`p2/3.json` ↔ `p2/2.json`, `p2/4.json`): khúc 3 có 14 Track, 0 lỗi, không Track nào đổi kích thước hay trùng `gid`; frame gối 7 lệch với Lâm 4 người + 2 Car đỗ (QĐ #12) và size của Cyclist/9 người; frame gối 11 khớp hoàn toàn với Hùng.
- **Phase 2 (tracking & `gid`):** rà size trong Track của khúc 3 (`soi_khuc.py --phase 2`): 14 Track, 0 lỗi, không có Track đổi kích thước hay trùng `gid`.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json` (sản phẩm gán của Hùng theo phân công lại)
- Bản sau sửa: `nop_bai/p1/3.json`, `nop_bai/p2/3.json`
- Ghi nhận khác: các dòng ghi `Hạnh → …` trong `KIEM_CHEO.md`, `SO_ID.csv` (gid 1–17 do nhóm cấp), `QUYET_DINH.md`

## 5. Tự đánh giá và bài học rút ra

- Kiểm size/yaw bằng công cụ chỉ là gợi ý: phải mở CVAT ở đúng frame gối và đúng hình chiếu mới chốt được, nhất là với Pedestrian vì điểm LiDAR ít và dễ bị bụi cây phía sau làm phình khối.
- Khi hai khúc gối nhau, nên so danh sách vật (lớp + vị trí) trước, rồi mới so size/yaw; lệch danh sách làm mọi so sánh size sau đó vô nghĩa.
- Cần thống nhất ngay từ đầu ai sở hữu frame gối khi có phân công lại, để không có hai bản ghi chồng nhau.
