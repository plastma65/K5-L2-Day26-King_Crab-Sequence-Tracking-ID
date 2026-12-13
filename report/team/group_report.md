# Báo cáo nhóm — Day 26

## 1. Thông tin nhóm

- Tên nhóm: KingCrab
- Lớp: L2
- Số thành viên: 5
- Thành viên, MSSV, khúc frame và vai trò: xem [TEAM.md](../../TEAM.md)

## 2. Quy trình phối hợp và hiệu chỉnh

Nhóm chia 5 khúc (0–3, 3–7, 7–11, 11–16, 16–24), gối nhau 1 frame, kiểm chéo theo vòng 1→2→3→4→5→1. Nhóm trao đổi và chốt quyết định chủ yếu qua Zalo, GitHub dùng để nộp file và ghi sổ.

Khi hiệu chỉnh, nhóm gặp xung đột về hướng xe và về cách tính khoảng cách 40 m của box. Nhóm sửa hai đợt: đợt 1 chốt đo từ vị trí xe ghi hình chứ không đo từ gốc toạ độ (`QUYET_DINH.md` #1); đợt 2 theo đề xuất của Hùng, lấy bảng vị trí xe trong `tools/soi_khuc.py` làm mốc chung (#8–#10). Toàn bộ quy ước ghi trong `QUYET_DINH.md` #1–#10.

## 3. Số liệu bất đồng trước và sau xử lý

| Phase | Số dòng bất đồng ban đầu | Số dòng sau khi xử lý | Loại lỗi gặp nhiều nhất |
|---|---:|---:|---|
| Phase 1 (`khac_biet_p1.csv`) | 28 | 28 | Kích thước lệch quá 15% (13 dòng) |
| Phase 2 (`khac_biet_p2.csv`) | 17 | 17 | Kích thước lệch quá 15% (10 dòng) |

## 4. Ba ca khó nhất

1. **Mốc 40 m (frame 0–1, Car đỗ xa nhất gid 18, Van gid 17):** Lúc đầu có người đo từ gốc toạ độ, nên Van ở frame 1 (40,6 m) bị bỏ. Nhóm chốt đo từ vị trí xe ghi hình theo bảng của Hùng. Kết quả: Van ở frame 1 cách 39,8 m nên được gán lại; Car ở frame 0 cách 40,8 m nên bị bỏ, chỉ gán ở frame 1 và 3 (QĐ #8–#10).
2. **Xe buýt (gid 15):** Guideline không có lớp xe buýt. Van chỉ gồm minibus nhỏ, trong khi kích thước xe buýt gần với Truck hơn. Nhóm xếp vào **Truck**, dài khoảng 11 m (ước lượng, vì chỉ thấy đuôi xe), `uncertain = có` (QĐ #7).
3. **Frame gối 16 (khúc 4 và 5):** Khúc 4 ban đầu chỉ có 4 vật mỗi frame, thiếu xe buýt, nhóm người và Cyclist. Sau khi Hùng gán bổ sung, frame 16 vẫn lệch với khúc 5: thiếu 5 người, Car và Cyclist, xe buýt bên khúc 5 chỉ dài 7,7 m. Khi ghép, frame gối lấy theo người đứng trước (khúc 4, bản đầy đủ hơn), còn các chỗ lệch được ghi vào `KIEM_CHEO.md`.

## 5. Tổng hợp đóng góp

Chi tiết đóng góp của từng thành viên nằm trong [TEAM.md](../../TEAM.md) và các tệp `report/team/<MSSV>_<HoTen>.md`.

Khúc 7–11 (Phase 1 và Phase 2) do Hùng gán thay theo phân công lại của trưởng nhóm; Hạnh làm kiểm chéo frame gối 7, 11, 16 và ghi vào `KIEM_CHEO.md`.

## 6. Nếu làm lại (đề xuất bổ sung guideline)

- Ghi sẵn bảng vị trí xe ghi hình theo từng frame vào GUIDELINE, để mọi người đo 40 m giống nhau ngay từ đầu.
- Bổ sung quy định lớp cho xe buýt và xe khách lớn.
- Bắt buộc chạy `soi_khuc.py --ke` với khúc kề bên trước khi push, và đặt mốc nội bộ để chia lại việc sớm khi có người không kịp.
