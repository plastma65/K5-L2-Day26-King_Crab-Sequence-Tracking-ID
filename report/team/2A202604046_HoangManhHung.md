# Báo cáo cá nhân — HoangManhHung-2A202604046

## 1. Thông tin thành viên

- Họ tên: Hoàng Mạnh Hùng
- MSSV: 2A202604046
- Email: GitHub `hung096849`
- STT trong nhóm (khớp `<số>.json`): 4
- Khúc phụ trách (frame): 11–16 (gối frame 11 với STT 3, frame 16 với STT 5 Thịnh); nhận thêm khúc 7–11 của STT 3 sau khi trưởng nhóm chia lại việc
- Vai trò trong nhóm: QC, giữ biên bản kiểm chéo `KIEM_CHEO.md`

## 2. Phần việc phụ trách

- Gán cuboid (Phase 1) và gộp Track, điền `gid` (Phase 2) cho frame 11–16.
- Trong quá trình làm bài, do một số thành viên gặp khó khăn không kịp hoàn thành phần việc, trưởng nhóm đã chia lại công việc và tôi nhận thêm khúc frame 7–11 (STT 3) ở cả Phase 1 và Phase 2.
- Kiểm chéo khúc của STT 5 Thịnh (frame 16–24).
- Gộp mọi lỗi kiểm chéo của cả nhóm vào `KIEM_CHEO.md` và theo dõi trạng thái sửa.
- Soát tệp trước khi push bằng `tools/soi_khuc.py` (công cụ chỉ đọc, không sửa khối).

## 3. Đóng góp cụ thể

- **Phase 1 (cuboid):** Gán khúc 11–16, lúc đầu mỗi frame chỉ có 4 khối (3 Car, 1 Van); sau khi nhóm nhắc ở frame gối 16, gán thêm xe buýt, 8 người và 1 Cyclist, nâng lên 14 khối mỗi frame (commit `7a13038`). Ở frame 15–16, hộp được nâng theo mặt đường dốc. Nhận thêm khúc 7–11, gán 14 khối mỗi frame (commit `7d611a7`).
- **Kiểm chéo & sửa lỗi:** Viết `tools/soi_khuc.py` để soát tệp trước khi push (lớp, khúc, mốc 40 m, kích thước, `gid`, frame gối). Sửa cách đo mốc 40 m theo vị trí xe ghi hình ở từng frame thay vì gốc toạ độ, được nhóm chốt trong QĐ #8–10. So frame gối 3 giữa khúc 1 và 2 (không lệch) và phát hiện Car ở frame 0 cách xe 40,8 m, ngoài vùng gán (QĐ #9). So frame gối 16 với khúc của Thịnh và ghi các chỗ còn thiếu hoặc lệch kích thước. Ghi 5 dòng vào `KIEM_CHEO.md`.
- **Phase 2 (tracking & `gid`):** Gộp 14 Track cho khúc 11–16, mỗi Track giữ một kích thước và kết thúc bằng Outside ở frame 17 (commit `41f8c4f`). Điền `gid` bằng cách đối chiếu vị trí trong hệ toạ độ cố định với khúc 1–2 và Sổ ID; riêng nhóm 5 người thì xếp theo thứ tự trái–phải và khoảng cách ở frame 0. Sửa kích thước Van cho khớp khúc 1–2. Làm thêm 14 Track cho khúc 7–11, frame gối 11 khớp hoàn toàn (commit `4aa277a`).

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/4.json`, `nop_bai/p2/goc/4.json`
- Bản sau sửa: `nop_bai/p1/4.json`, `nop_bai/p2/4.json`
- Khúc nhận thêm (7–11): `nop_bai/p1/3.json`, `nop_bai/p2/3.json` và bản gốc trong `goc/` (commit `7d611a7`, `4aa277a`)
- Ghi nhận khác: `KIEM_CHEO.md` (toàn bộ biên bản), `tools/soi_khuc.py`

## 5. Tự đánh giá và bài học rút ra

Bản thân tôi vẫn cần cải thiện nhiều ở kỹ năng gán nhãn cuboid 3D, cũng như ở cách phối hợp làm việc nhóm sao cho trôi chảy và ổn thoả hơn.
