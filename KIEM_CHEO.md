# Biên bản kiểm chéo

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| 1 | Hùng → Tuấn Anh, Lâm | 3 | Mọi vật ở frame gối | So khúc 1 ↔ 2 bằng `soi_khuc.py --ke`: không lệch lớp, kích thước hay hướng | Không cần sửa |
| 1 | Lâm → Tuấn Anh | 1 | Van sát mốc 40 m | Đo từ gốc toạ độ ra 40,6 m nên bị bỏ; đo từ xe ghi hình chỉ 39,8 m | Đã gán lại (QĐ #10) |
| 1 | Hùng → Tuấn Anh | 0 | Car đỗ xa nhất bên trái | Cách xe ghi hình 40,8 m, ngoài vùng gán | Đã bỏ ở frame 0 (QĐ #9, commit `3eb02c6`) |
| 1 | Nhóm → Hùng | 16 | Xe buýt, nhóm người, Cyclist | Khúc 11–16 mỗi frame chỉ có 4 khối (3 Car, 1 Van), thiếu xe buýt, 8 Pedestrian, 1 Cyclist so với khúc 2 và khúc 5 | Đã gán thêm, nay 14 khối mỗi frame |
| 1 | Hùng → Thịnh | 16 | Nhóm người x ≈ 16, Car (15,4; 6,5), Cyclist, xe buýt, Car (31,1; 6,7) | `soi_khuc.py --ke`: 5.json thiếu 4 người, Car và Cyclist mà khúc 4 có; xe buýt dài 7,7 m (khúc 2, 4: 11–11,8 m); Car cao 1,14 m (khúc 2, 4: 1,5 m) | Chờ Thịnh xem lại |
