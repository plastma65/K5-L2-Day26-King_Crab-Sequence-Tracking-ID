# Báo cáo cá nhân — DoanTungLam-2A202603227

## 1. Thông tin thành viên

- Họ tên: Doãn Tùng Lâm
- MSSV: 2A202603227
- Email: GitHub `doantunglam`
- Nhóm / Lớp: KingCrab · L2 (theo `TEAM.md`; repo nhóm `plastma65/K5-L2-Day26-King_Crab-Sequence-Tracking-ID`)
- STT trong nhóm (khớp `<số>.json`): 2
- Khúc phụ trách (frame): 3–7 (frame gối 3 với STT 1, frame gối 7 với STT 3)
- Vai trò trong nhóm: Giữ guideline (`QUYET_DINH.md`)

## 2. Phần việc phụ trách

- Gán cuboid frame 3–7 (Phase 1), sau đó gộp Track và gán `gid` cho cùng khúc (Phase 2).
- Ghi các ca khó và cách chốt vào `QUYET_DINH.md`.
- Kiểm chéo khúc của STT 3 (frame 7–11).

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** (chưa làm, bổ sung sau buổi hiệu chỉnh của nhóm)
- **Phase 1 (cuboid):** 89 khối trên 5 frame (frame 3: 18, frame 4: 17, frame 5: 19, frame 6: 18, frame 7: 17).
  - Cách làm: lấy các khối frame 3 của STT 1 làm điểm bắt đầu. Với frame 4–7:
    - Vật đứng yên giữ nguyên khối.
    - Vật di chuyển (xe buýt, Van, Cyclist, 13 người đi bộ) được dời theo đám điểm LiDAR bằng script propagate. PointPillars (Day 14) được thử, nhưng bỏ sót nhiều xe nên chỉ dùng để tham khảo.
  - Sau đó rà lại từng vật bằng:
    - ảnh nhìn từ trên xuống và nhìn ngang (BEV/side view) của point cloud;
    - chiếu khối lên ảnh camera theo vị trí xe ghi hình ở từng frame;
    - đếm số điểm LiDAR trong từng khối.
  - Kích thước giữ nguyên theo từng vật để Phase 2 không bị đổi size giữa các frame.
  - Thêm 2 xe đỗ mà frame 3 của STT 1 chưa có (QUYET_DINH #4).
  - Bỏ khối dưới 10 điểm hoặc nằm ngoài ảnh camera (QUYET_DINH #2, #3).
  - Tự đặt `truncated` theo mép ảnh.
- **Kiểm chéo & sửa lỗi:** đã so frame gối 3 với STT 1. Kết quả ghi trong `KIEM_CHEO.md`: thiếu một xe đỗ ở frame 1 và 3, 17 vật còn lại khớp.
- **Phase 2 (tracking & `gid`):** đã dựng `nop_bai/p2/2.json` cho frame 3–7: 19 Track, mỗi vật một Track và một `gid`, kích thước lấy trung vị theo Track để không đổi giữa các frame. Cách làm trung thực: các khối Phase 1 được nối thành Track **bằng script** (ghép khối gần nhất giữa hai frame liền nhau, cùng lớp, lệch dưới 1,3 m), không gộp bằng phím `M` trong CVAT; bản `goc/2.json` là cùng tệp đó, **chưa xuất qua Backup Task của CVAT**.
  - `gid` frame 3 khớp 18/18 với `p2/1.json` của STT 1 theo vị trí; `gid` 1–17 ở frame 7 khớp với `p2/3.json`.
  - `gid` 19 là xe đỗ mới (36,1; 6,2) từ frame 5, chờ STT 5 ghi vào `SO_ID.csv`.
  - Người đi bộ `gid` 5 rời ảnh từ frame 6 nên đặt Outside; `gid` 6 bị khuyết ở frame 4 nên đặt Occluded; xe `gid` 14 ở frame 7 chỉ còn 8 điểm LiDAR nên đặt Occluded (QUYET_DINH #11–#13).

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/2.json` (bản Backup Task xuất từ CVAT, task `P1`)
- Bản sau sửa: `nop_bai/p1/2.json`
- Phase 2: `nop_bai/p2/2.json`, `nop_bai/p2/goc/2.json` (xem mục 3 về cách dựng)
- Ghi nhận khác: `QUYET_DINH.md` (#1–#13), `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

- Point cloud của bài đã ghép về một hệ toạ độ cố định, còn xe ghi hình vẫn chạy. Nếu không nhận ra điều này thì sẽ tính sai khoảng cách 40 m và chiếu khối lên ảnh bị lệch.
- Chỉ dựa vào đám điểm thì dễ đặt sai tâm vật đi bộ trong nhóm đông và vật bị che. Phải đối chiếu thêm ảnh camera và kiểm tra số điểm ở từng frame.
