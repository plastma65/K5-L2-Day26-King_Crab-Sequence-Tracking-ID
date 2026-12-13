# Team

## Thông tin nhóm

- Tên nhóm: KingCrab
- Lớp / Level: L2
- Repo nhóm: https://github.com/plastma65/K5-L2-Day26-King_Crab-Sequence-Tracking-ID
- Số thành viên: 5 (dùng `--so-nguoi 5` cho `tools/kiem_tra.py`)
- Chia khúc và vai: **ngẫu nhiên** bằng `random.Random("king_crab-d26")` (xem [plan.md](plan.md))

## Thành viên

Số thứ tự (`STT`) trong bảng này phải khớp với tên tệp cá nhân `1.json`, `2.json`... và khúc frame theo [PHOI_HOP.md](PHOI_HOP.md) (bảng nhóm 5).

| STT | Họ tên | MSSV | Email | Khúc (frame) | Vai trò |
| --: | ------ | ---- | ----- | ------------ | ------- |
|   1 | Trần Tuấn Anh | 2A202603230 | GitHub `plastma65` | 0–3 | Trưởng nhóm (kiêm viết báo cáo nhóm) |
|   2 | Doãn Tùng Lâm | 2A202603227 | GitHub `doantunglam` | 3–7 | Giữ guideline (`QUYET_DINH.md`) |
|   3 | Nguyễn Đức Hạnh | 2A202603344 | GitHub `duchanhdev` | 7–11 | Kiểm hướng và kích thước (frame gối, `khac_biet*.csv`) |
|   4 | Hoàng Mạnh Hùng | 2A202604046 | GitHub `hung096849` | 11–16 | QC (`KIEM_CHEO.md`) |
|   5 | Nguyễn Tiến Thịnh | 2A202603354 | GitHub `thinhnguyen83205` | 16–24 | Giữ sổ ID (`SO_ID.csv`) |

Kiểm chéo vòng tròn: 1 → 2, 2 → 3, 3 → 4, 4 → 5, 5 → 1 (người bên trái kiểm khúc người bên phải).

## Cá nhân

Mỗi thành viên đồng thời tạo một báo cáo riêng trong `report/team/`, đặt tên theo MSSV và họ tên viết liền không dấu.

Tên tệp của nhóm: `2A202603230_TranTuanAnh.md`, `2A202603227_DoanTungLam.md`, `2A202603344_NguyenDucHanh.md`, `2A202604046_HoangManhHung.md`, `2A202603354_NguyenTienThinh.md`.

### TranTuanAnh-2A202603230

- **STT & khúc phụ trách:** 1 · frame 0–3
- **Vai trò & phần việc cụ thể:** Trưởng nhóm: dựng `TEAM.md`, `plan.md`, bộ sổ ở gốc; ghép Phase 1/Phase 2 bằng `tools/ghep.py`; tự kiểm, commit `Phase 1`, nộp form; viết `report/team/group_report.md`.
- **Bằng chứng:** `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`, `nop_bai/p1/nhom.json`, `nop_bai/p2/nhom.json`.

### DoanTungLam-2A202603227

- **STT & khúc phụ trách:** 2 · frame 3–7
- **Vai trò & phần việc cụ thể:** Giữ guideline: ghi ca khó và cách chốt vào `QUYET_DINH.md` (từ buổi hiệu chỉnh frame 0 & 12).
- **Bằng chứng:** `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`, các dòng trong `QUYET_DINH.md`.

### NguyenDucHanh-2A202603344

- **STT & khúc phụ trách:** 3 · frame 7–11
- **Vai trò & phần việc cụ thể:** Kiểm hướng và kích thước: rà lệch kích thước/hướng ở frame gối và trong `khac_biet_p1.csv`, `khac_biet_p2.csv`.
- **Bằng chứng:** `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`.
- **Ghi chú phân công lại:** Khúc 7–11 (cả Phase 1 và Phase 2) do Hoàng Mạnh Hùng (STT 4) gán theo phân công lại của trưởng nhóm, xem commit `7d611a7` và `4aa277a`.

### HoangManhHung-2A202604046

- **STT & khúc phụ trách:** 4 · frame 11–16
- **Vai trò & phần việc cụ thể:** QC: tổng hợp biên bản kiểm chéo `KIEM_CHEO.md` (frame, vật, vấn đề, trạng thái sửa).
- **Bằng chứng:** `nop_bai/p1/goc/4.json`, `nop_bai/p2/goc/4.json`, các dòng trong `KIEM_CHEO.md`. Gán thêm khúc 7–11 thay STT 3 (`nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`).

### NguyenTienThinh-2A202603354

- **STT & khúc phụ trách:** 5 · frame 16–24
- **Vai trò & phần việc cụ thể:** Giữ sổ ID: cấp và ghi `gid` vào `SO_ID.csv` (lớp, mô tả, frame đầu/cuối, người cấp).
- **Bằng chứng:** `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`, `SO_ID.csv`.
