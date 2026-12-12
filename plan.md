# Kế hoạch nhóm KingCrab · Day 26 Cuboid & Tracking 3D

- Lớp: L2 · Fork: https://github.com/plastma65/K5-L2-Day26-King_Crab-Sequence-Tracking-ID
- Lead: Trần Tuấn Anh (`plastma65`) · Nhóm **5 người** → mọi lệnh dùng `--so-nguoi 5` và đủ 5 tệp `1.json … 5.json`.
- Mục tiêu: chuỗi 25 frame (0–24) đủ vật, đúng lớp, khít, đúng hướng (Phase 1); mỗi vật một Track, một `gid` xuyên 25 frame, không vỡ/tráo ID ở frame gối (Phase 2).
- **Liêm chính (RULES):** mọi cuboid và Track phải **gán tay trên CVAT**. Không dùng nhãn KITTI gốc, không auto-annotation, không nhờ AI vẽ/sửa khối. AI chỉ dùng tra thao tác CVAT, cú pháp Git/Python.

## 1. Chia việc ngẫu nhiên

Lead giữ vai Trưởng nhóm (đề yêu cầu). Phần còn lại chia ngẫu nhiên, ai chạy lại cũng ra đúng kết quả:

```python
import random
mem = ['Tran Tuan Anh', 'Nguyen Duc Hanh', 'Nguyen Tien Thinh', 'Doan Tung Lam', 'Hoang Manh Hung']
r = random.Random('king_crab-d26')
stt = mem[:]; r.shuffle(stt)       # STT 1..5 -> khúc frame
oth = mem[1:]; r.shuffle(oth)      # guideline, sổ ID, QC, kiểm hướng/kích thước
```

Kết quả: `stt = [Tuấn Anh, Lâm, Hạnh, Hùng, Thịnh]`, `oth = [Lâm, Thịnh, Hùng, Hạnh]`.

| STT | Thành viên | GitHub | Khúc (frame) | Vai | File làm chủ |
| --: | --- | --- | --- | --- | --- |
| 1 | Trần Tuấn Anh | `plastma65` | 0–3 | **Trưởng nhóm** + viết báo cáo nhóm | `TEAM.md`, `plan.md`, `nop_bai/p*/nhom.json`, `report/team/group_report.md` |
| 2 | Doãn Tùng Lâm | `doantunglam` | 3–7 | **Giữ guideline** | `QUYET_DINH.md` |
| 3 | Nguyễn Đức Hạnh | `duchanhdev` | 7–11 | **Kiểm hướng và kích thước** | ghi chú lệch size/yaw → gửi Hùng (`KIEM_CHEO.md`) và lead (báo cáo) |
| 4 | Hoàng Mạnh Hùng | `hung096849` | 11–16 | **QC** | `KIEM_CHEO.md` |
| 5 | Nguyễn Tiến Thịnh | `thinhnguyen83205` | 16–24 | **Giữ sổ ID** | `SO_ID.csv` |

Mỗi người luôn làm thêm: `nop_bai/p1/<STT>.json` + `nop_bai/p1/goc/<STT>.json`, `nop_bai/p2/<STT>.json` + `nop_bai/p2/goc/<STT>.json`, `report/team/<MSSV>_<HoTen>.md`.

### Frame gối và kiểm chéo

| Frame gối | Hai người phải so khớp |
| --- | --- |
| 3 | 1 Tuấn Anh ↔ 2 Lâm |
| 7 | 2 Lâm ↔ 3 Hạnh |
| 11 | 3 Hạnh ↔ 4 Hùng |
| 16 | 4 Hùng ↔ 5 Thịnh |

Kiểm chéo vòng tròn (người `k` kiểm khúc người `k+1`): **Tuấn Anh → Lâm → Hạnh → Hùng → Thịnh → Tuấn Anh**. Người kiểm gửi lỗi cho Hùng ghi `KIEM_CHEO.md`; chủ khúc tự sửa.

## 2. Mỗi người luôn làm

1. **Trước giờ lab:** `git clone https://github.com/plastma65/K5-L2-Day26-King_Crab-Sequence-Tracking-ID.git`, đặt `git config user.email` là email `noreply` GitHub của mình. Mở Docker Desktop, trong thư mục `cvat` chạy `git checkout v2.81.0` rồi `docker compose up -d`, vào `http://localhost:8080` → **About** phải là **2.81.0**.
2. **Tạo task `P1`:** Tasks → + → **Create from backup** → `cvat/d26_nhom_backup.zip` → đổi tên task `d26v2-nhom-25` thành `P1`. Kiểm: thấy point cloud, ảnh camera, 5 lớp, frame 0–24, chưa có khối.
3. **Chỉ gán khúc của mình, gồm cả frame gối hai đầu.** Chế độ **Shape** ở Phase 1, để trống `gid`. `Ctrl+S` thường xuyên.
4. **Xuất bài:** menu task → **Backup Task** → tải `.zip` ở **Requests** → giải nén **ra ngoài repo** → lấy `annotations.json` → chép thành `nop_bai/pX/<STT>.json` **và** `nop_bai/pX/goc/<STT>.json`. Không bao giờ sửa bản trong `goc/`.
5. **Không commit** `.zip` tự tạo, `annotations.json`, `task.json`, `data/pointcloud/`, `data/related_images/`, `.env`, mật khẩu.
6. Mô tả vật trong sổ bằng màu/vị trí/lớp (ví dụ "Car trắng làn trái, cách ~12 m"), không dùng ID CVAT tự đánh (mỗi máy một khác).

## 3. Lịch theo giờ (cập nhật 12/12) — nhóm đang TRỄ so với đề

Theo đề, Phase 1 phải push **trước phút 130** và nộp cuối ở **phút 225–240** của buổi lab. Nhóm đã trễ cả hai mốc, nên lịch dưới đây là để **làm bù gấp**:

- **Hạn chính thức: 12:00 trưa 13/12** (nộp link LMS + repo phải xong). Mọi việc phải xong **trước mốc này**.
- 23:59 ngày 13/12 chỉ là giờ BTC thực thu, **không phải kế hoạch**: chỉ dùng để sửa sự cố, không để dồn việc.
- Mỗi giờ trễ thêm đều lộ ra trong lịch sử commit (commit `Phase 1` càng muộn càng dễ bị trừ). **Ai trễ mốc phải báo lead ngay.**

Trạng thái 12/12: ✅ `TEAM.md`, `plan.md`, 3 sổ ở gốc · ✅ `nop_bai/p1/1.json` + `goc/1.json` (khúc 0–3) · ⏳ STT 2–5 **chưa push**.

| Mốc (bắt buộc) | Chặng | 1 Tuấn Anh (Lead) | 2 Lâm | 3 Hạnh | 4 Hùng | 5 Thịnh |
| --- | --- | --- | --- | --- | --- | --- |
| **Ngay bây giờ** | LMS | Kiểm repo **public** (mở cửa sổ ẩn danh) | **Cả 5 người tự nộp link repo trên LMS ngay**, không chờ làm xong | | | |
| **21:00 12/12** | Phase 1 gán khúc | ✅ đã xong; gửi bảng `gid` 1–17 | **Push** `p1/2.json` + `goc/2.json`; ghi luật 40 m + lớp xe buýt vào `QUYET_DINH.md` | Push 3 | Push 4 | Push 5 (khúc dài nhất, bắt đầu ngay) |
| **21:00–22:30 12/12** | Kiểm chéo + ghép P1 | Kiểm khúc Lâm; `ghep.py`, gửi `khac_biet_p1.csv`, ghép lại | Kiểm khúc Hạnh; sửa dòng của mình | Kiểm khúc Hùng; rà size/yaw frame gối | Kiểm khúc Thịnh; **gộp `KIEM_CHEO.md`** | Kiểm khúc Tuấn Anh |
| **≤ 23:00 12/12** | **Mốc Phase 1** | `kiem_tra.py --phase 1 --so-nguoi 5` = 0 lỗi → commit **`Phase 1`** → push → **nộp form** | Từ đây **không ai sửa `nop_bai/p1/`** | | | |
| **07:00–09:30 13/12** | Phase 2 Track + `gid` | Tạo task `P2` từ `nhom_p1.zip`; gộp Track khúc 0–3, cấp `gid` 1–17 → báo Lâm **trước 07:30** | Gộp Track trước; nhận `gid` frame 3, cấp từ 18 → báo frame 7 | Nhận frame 7 → báo frame 11 | Nhận frame 11 → báo frame 16 | Ghi sổ mọi `gid` mới; nhận frame 16 rồi cấp tiếp |
| **09:30 13/12** | | Push `p2/1.json` + `goc/1.json` | push 2 | push 3 | push 4 | push 5 + `SO_ID.csv` |
| **09:30–10:30 13/12** | Ghép P2 | `ghep.py --track`, **Color by → Instance** tua 25 frame; chép `nop_bai/p2/nhom.json` | Sửa dòng `khac_biet_p2.csv` | Rà size Track | Ghi lỗi P2 vào `KIEM_CHEO.md` | Đối chiếu `SO_ID.csv` với `gid` thật |
| **10:30–11:30 13/12** | Báo cáo | `group_report.md` | Báo cáo cá nhân | Báo cáo cá nhân | Báo cáo cá nhân | Báo cáo cá nhân |
| **≤ 11:45 13/12** | **Chốt** | `kiem_tra.py --phase 2 --so-nguoi 5` = 0 lỗi, `git status --short` sạch, push cuối | Kiểm link LMS đã nộp | | | |

Ai kẹt CVAT / quyền push / xuất file thì dán nguyên thông báo lỗi lên nhóm **ngay**, không ngồi chờ.

**Mẹo chạy song song Phase 2:** cấp `gid` là chuỗi nối tiếp 1 → 5. Đừng ngồi chờ: ai cũng **gộp Track (`M`) cả khúc trước**, chỉ điền `gid` khi người trước báo `gid` ở frame gối. Vật mới hoàn toàn trong khúc mình thì xin số tiếp theo từ Thịnh (sổ ID là nguồn duy nhất cấp số, tránh hai người cấp trùng).

## 4. Quy ước chung (chốt thêm ở `QUYET_DINH.md` sau hiệu chỉnh)

- Gán vật thấy trong ảnh camera, ≤ 40 m, ≥ 10 điểm LiDAR; không gán bóng phản chiếu.
- Size tham khảo (D×R×C, m): Car 4×1,8×1,5 · Van 4,8×1,9×2 · Truck ≥ 6×2,3×2,8 · Pedestrian 0,6×0,6×1,75 · Cyclist 1,8×0,7×1,7.
- Ôm sát thân (bỏ gương, ăng-ten), đáy chạm đường, mũi khối chỉ đầu xe / mặt người; vật thấy một phần vẫn vẽ đủ kích thước thật (lấy từ frame thấy rõ nhất).
- Frame gối: lệch size > 15% hoặc yaw > 15° là phải sửa.
- Phase 2: một vật = một Track = một `gid`; size không đổi trong Track; không đổi lớp; bị che hẳn → **Occluded (`Q`)**, ra khỏi vùng → **Outside (`O`)**; vật 1 frame trong khúc vẫn điền `gid` ở `DETAILS`.

## 5. Ai sửa file nào (tránh xung đột git)

| File | Chủ | Người khác |
| --- | --- | --- |
| `TEAM.md`, `plan.md`, `nop_bai/p*/nhom.json`, `group_report.md` | Tuấn Anh | gửi đề xuất cho lead |
| `QUYET_DINH.md` | Lâm | báo ca khó cho Lâm |
| `KIEM_CHEO.md` | Hùng | gửi lỗi kiểm chéo cho Hùng |
| `SO_ID.csv` | Thịnh | xin số / báo `gid` cho Thịnh |
| `nop_bai/p*/<STT>.json`, `goc/<STT>.json` | chủ STT | không sửa của người khác |
| `report/team/<MSSV>_<HoTen>.md` | từng người | không sửa của người khác |

Cách đẩy: mỗi người commit **chỉ file mình làm chủ**, `git pull --rebase` rồi mới `git push`. Commit `Phase 1` chỉ lead tạo.

## 6. Lệnh của lead (nhóm 5)

```powershell
python tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json nop_bai/p1/4.json nop_bai/p1/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
```

```powershell
python tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json nop_bai/p2/4.json nop_bai/p2/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
```

Ghi lại số dòng `khac_biet_p1.csv` / `khac_biet_p2.csv` **ở lần ghép đầu và lần cuối** để điền bảng mục 3 của `group_report.md`.
