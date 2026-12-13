# Biên bản kiểm chéo

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| 1 | Hùng → Tuấn Anh, Lâm | 3 | Mọi vật ở frame gối | So khúc 1 ↔ 2 bằng `soi_khuc.py --ke`: không lệch lớp, kích thước hay hướng | Không cần sửa |
| 1 | Lâm → Tuấn Anh | 1 | Van sát mốc 40 m | Đo từ gốc toạ độ ra 40,6 m nên bị bỏ; đo từ xe ghi hình chỉ 39,8 m | Đã gán lại (QĐ #10) |
| 1 | Hùng → Tuấn Anh | 0 | Car đỗ xa nhất bên trái | Cách xe ghi hình 40,8 m, ngoài vùng gán | Đã bỏ ở frame 0 (QĐ #9, commit `3eb02c6`) |
| 1 | Nhóm → Hùng | 16 | Xe buýt, nhóm người, Cyclist | Khúc 11–16 mỗi frame chỉ có 4 khối (3 Car, 1 Van), thiếu xe buýt, 8 Pedestrian, 1 Cyclist so với khúc 2 và khúc 5 | Đã gán thêm, nay 14 khối mỗi frame |
| 1 | Hùng → Thịnh | 16 | Nhóm người x ≈ 16, Car (15,4; 6,5), Cyclist, xe buýt, Car (31,1; 6,7) | `soi_khuc.py --ke`: 5.json thiếu 4 người, Car và Cyclist mà khúc 4 có; xe buýt dài 7,7 m (khúc 2, 4: 11–11,8 m); Car cao 1,14 m (khúc 2, 4: 1,5 m) | Chờ Thịnh xem lại |
| 1 | Hạnh → Hùng | 7–11 | Pedestrian gid 2, 3 (x ≈ 14–15,5) | `soi_khuc.py --ke`: khối người dài 0,95 m (tham khảo 0,6 m), lặp mọi frame 7–11 | Chờ Hùng (đang gán khúc này) sửa |
| 1 | Hạnh → Hùng | 11 | Van tại (31,4; 3,4) | Frame gối 11: kích thước Van lệch > 15% giữa `3.json` và `4.json` | Chờ Hùng so lại ở frame 11 |
| 1 | Hạnh → Lâm | 7 | 5 vật ở frame gối 7 | `soi_khuc.py --ke`: `2.json` chỉ có Car (36,1; 6,2), 2 người (21,5; −9,2), (22,7; 8,6), (22,7; 8,0), Car (40,1; 6,0); `3.json` chỉ có Car (31,8; 6,4), người (13,6; −8,3) → 5 vật chưa khớp | Chờ Lâm đồng bộ frame 7 |
| 1 | Hạnh → Lâm | 7 | Cyclist, 7 Pedestrian | Frame gối 7: kích thước lệch > 15% giữa `2.json` và `3.json` | Chờ Lâm so lại ở frame 7 |
| 1 | Hạnh → Thịnh | 16 | 7 vật ở frame gối 16 | `soi_khuc.py --ke`: `5.json` chỉ có người (23,6; −8,6); `4.json` chỉ có 5 người x ≈ 16–17, Cyclist (13,0; 4,1), Car (15,4; 6,5) → 7 vật chưa khớp | Chờ Thịnh đồng bộ frame 16 (cùng dòng ở trên) |
| 1 | Hạnh → Thịnh | 16 | 2 Pedestrian (30,6; −4,x), Car (31,x), Truck (40,1) | Frame gối 16: kích thước lệch > 15% giữa `4.json` và `5.json` | Chờ Thịnh so lại ở frame 16 |
| 2 | Hạnh → Hùng | 11–16 | Pedestrian gid 2, 3 | `soi_khuc.py --phase 2`: khối người dài 0,95 m (tham khảo 0,6 m) suốt Track | Chờ Hùng sửa ở Phase 2 (không sửa `nop_bai/p1/` nữa) |
| 2 | Hạnh → Lâm | 7 | 4 người và 2 Car đỗ | `soi_khuc.py --ke` (`2.json` ↔ `3.json`): `2.json` chỉ có người gid 6 (21,5; −9,2), gid 7 (22,7; 8,0), gid 8 (22,7; 8,6), Car gid 18 (40,1; 6,0), Car gid 19 (36,1; 6,2); `3.json` chỉ có người gid 5 (13,6; −8,3) | Chờ Lâm thống nhất (QĐ #12) |
| 2 | Hạnh → Lâm | 7 | Cyclist gid 16, 9 Pedestrian (gid 1–4, 9–11) | Frame gối 7: kích thước lệch > 15% giữa `p2/2.json` và `p2/3.json` | Chờ Lâm so lại ở frame 7 |
| 2 | Thịnh → Tuấn Anh | 0 | gid 17, Van | Thiếu khối ở frame 0: track bắt đầu từ frame 1, nhưng lidar frame 0 có 55–77 điểm tại khoảng (41,4; 3,5) | Chờ Tuấn Anh sửa |
| 2 | Thịnh → Tuấn Anh | 0 | gid 18, Car | Thiếu khối ở frame 0: xe đỗ tại (40,1; 5,95), lidar frame 0 có 12 điểm, bằng frame 1 đã gán (13 điểm) | Chờ Tuấn Anh sửa |
| 2 | Thịnh → Tuấn Anh | 0–3 | gid 15, Truck; gid 16, Cyclist | Trong 0–3 kích thước không đổi (Truck dài 11,00; Cyclist dài 1,90), nhưng khác khúc sau: đổi ở f7→f8 (11,76; 2,21). Cần thống nhất một kích thước cho cả track | Chờ lead chốt kích thước |
| 2 | Thịnh → Tuấn Anh | 0–3 | gid 12, 13, 14, Car; gid 1, 3, 5, Pedestrian | Trong 0–3 kích thước không đổi; lệch khoảng 0,1 m (Car) hoặc lệch chiều cao/rộng (Pedestrian) so với khúc sau ở f7→f8 | Chờ lead chốt kích thước |
