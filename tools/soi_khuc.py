"""Soát một tệp bài nộp cá nhân (QC) trước khi push. Chỉ đọc, không sửa khối nào.

macOS / Linux:
    python3 tools/soi_khuc.py nop_bai/p1/4.json --stt 4 --so-nguoi 5
    python3 tools/soi_khuc.py nop_bai/p1/4.json --stt 4 --so-nguoi 5 --ke nop_bai/p1/3.json nop_bai/p1/5.json
    python3 tools/soi_khuc.py nop_bai/p2/4.json --stt 4 --so-nguoi 5 --phase 2

Kiểm theo GUIDELINE.md:
- khối nằm ngoài khúc frame của mình, lớp lạ;
- tâm khối xa quá 40 m tính từ vị trí xe ghi hình ở chính frame đó (QUYET_DINH #1: point cloud
  dùng hệ toạ độ cố định, xe ghi hình tiến dần, nên không đo từ gốc toạ độ);
- kích thước khác hẳn kích thước tham khảo (chỉ báo khối vẽ sai rõ ràng, ngưỡng mặc định 40%);
- Phase 1: đã điền gid (Phase 1 phải để trống);
- Phase 2: thiếu gid, gid sai dạng, một Track đổi kích thước, gid trùng ở hai khối cùng frame;
- --ke: so frame gối với tệp của người kề trước/kề sau (lớp, kích thước 15%, hướng 15°, gid).
Kết quả chỉ là gợi ý để chủ khúc tự mở CVAT xem lại và tự sửa.
"""
import argparse
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ghep import CHIA, doc, ghep_cap, khoi  # noqa: E402

LOP = {"Car": (4, 1.8, 1.5), "Van": (4.8, 1.9, 2), "Truck": (6, 2.3, 2.8),
       "Pedestrian": (0.6, 0.6, 1.75), "Cyclist": (1.8, 0.7, 1.7)}
GID_RE = re.compile(r"^[1-9][0-9]*$")

# Vị trí xe ghi hình (x, y) theo frame, ước lượng từ lỗ trống quanh cảm biến trên mặt đường của
# từng point cloud trong cvat/d26_nhom_backup.zip (bước lưới 0,25 m). Khớp QUYET_DINH #1:
# x ≈ 2,0 ở frame 3 và ≈ 5,2 ở frame 7, xe tiến khoảng 0,8 m/frame.
XE_GHI_HINH = {
    0: (-0.25, 0.25), 1: (0.75, 0.5), 2: (1.25, 0.25), 3: (2.0, 0.25), 4: (3.0, 0.25),
    5: (4.0, 0.25), 6: (4.5, 0.25), 7: (5.25, 0.25), 8: (6.25, 0.25), 9: (7.0, 0.5),
    10: (7.75, 0.25), 11: (9.0, 0.5), 12: (9.25, 0.5), 13: (10.25, 0.25), 14: (11.5, 0.5),
    15: (12.5, 0.25), 16: (13.25, 0.75), 17: (13.5, 1.0), 18: (14.5, 1.0), 19: (15.5, 1.25),
    20: (16.0, 1.5), 21: (16.5, 1.25), 22: (17.5, 1.5), 23: (18.25, 1.25), 24: (20.25, 1.25),
}


def cach_xe(r):
    """Khoảng cách (m, mặt phẳng x-y) từ tâm khối tới xe ghi hình ở frame của khối."""
    x, y = XE_GHI_HINH.get(r["frame"], (0.0, 0.0))
    return math.hypot(r["p"][0] - x, r["p"][1] - y)


def lech_size(label, p, nguong):
    ref = LOP[label]
    out = []
    for ten, v, r in zip(("dài", "rộng", "cao"), p[6:9], ref):
        if label == "Truck" and ten == "dài" and v >= r:
            continue  # Truck: "từ 6 m" trở lên
        if abs(v - r) > nguong * r:
            out.append(f"{ten} {v:.2f} m (tham khảo {r})")
    return out


def mo_ta(r):
    p = r["p"]
    return f"{r['label']} gid={r['gid'] or '-'} tại ({p[0]:.1f}, {p[1]:.1f}), cách xe {cach_xe(r):.1f} m"


def soat(path, stt, so_nguoi, phase, nguong, ke):
    chia = CHIA[so_nguoi]
    dau, cuoi = chia[stt - 1]
    d = doc(path)
    rows = khoi(d, chia[-1][1])
    loi, canh_bao = [], []

    for r in rows:
        f, lb, p = r["frame"], r["label"], r["p"]
        if lb not in LOP:
            loi.append((f, f"lớp lạ '{lb}': {mo_ta(r)}"))
            continue
        if not dau <= f <= cuoi:
            canh_bao.append((f, f"ngoài khúc {dau}–{cuoi} (ghép sẽ bỏ): {mo_ta(r)}"))
        if cach_xe(r) > 40:
            canh_bao.append((f, f"xa hơn 40 m tính từ xe ghi hình: {mo_ta(r)}"))
        sz = lech_size(lb, p, nguong)
        if sz:
            canh_bao.append((f, f"kích thước lạ ({', '.join(sz)}): {mo_ta(r)}"))
        if phase == 1 and r["gid"]:
            canh_bao.append((f, f"Phase 1 nên để trống gid: {mo_ta(r)}"))
        if phase == 2:
            if not r["gid"]:
                loi.append((f, f"thiếu gid: {mo_ta(r)}"))
            elif not GID_RE.match(r["gid"]):
                loi.append((f, f"gid sai dạng '{r['gid']}' (số nguyên dương, không số 0 đầu): {mo_ta(r)}"))

    if phase == 2:
        theo_gid = defaultdict(list)
        for r in rows:
            if r["gid"]:
                theo_gid[r["gid"]].append(r)
        for gid, rs in theo_gid.items():
            dem = Counter(r["frame"] for r in rs)
            for f, n in dem.items():
                if n > 1:
                    loi.append((f, f"gid {gid} gắn cho {n} khối cùng frame"))
            if len({r["label"] for r in rs}) > 1:
                loi.append((min(dem), f"gid {gid} có nhiều lớp: {sorted({r['label'] for r in rs})}"))
            cho_phep = 0.2 if rs[0]["label"] == "Pedestrian" else 0.05
            for i, ten in zip((6, 7, 8), ("dài", "rộng", "cao")):
                vals = [r["p"][i] for r in rs]
                tol = 0.05 if ten == "cao" else cho_phep
                if max(vals) - min(vals) > tol:
                    canh_bao.append((min(dem), f"gid {gid}: {ten} đổi {min(vals):.2f}–{max(vals):.2f} m trong Track"))

    for ke_path in ke or []:
        kd = khoi(doc(ke_path), chia[-1][1])
        for f in sorted({dau, cuoi}):
            a = [r for r in rows if r["frame"] == f]
            b = [r for r in kd if r["frame"] == f]
            if not b:
                continue
            cap, chi_a, chi_b = ghep_cap(a, b)
            for o in chi_a:
                canh_bao.append((f, f"gối với {Path(ke_path).name}: chỉ mình gán {mo_ta(o)}"))
            for o in chi_b:
                canh_bao.append((f, f"gối với {Path(ke_path).name}: chỉ người kia gán {mo_ta(o)}"))
            for x, y in cap:
                if x["label"] != y["label"]:
                    canh_bao.append((f, f"gối: khác lớp {x['label']} / {y['label']} tại {mo_ta(x)}"))
                if any(abs(x["p"][i] - y["p"][i]) > 0.15 * max(min(abs(x["p"][i]), abs(y["p"][i])), 0.1) for i in (6, 7, 8)):
                    canh_bao.append((f, f"gối: kích thước lệch > 15% tại {mo_ta(x)}"))
                if abs(math.remainder(x["p"][5] - y["p"][5], 2 * math.pi)) > math.radians(15):
                    canh_bao.append((f, f"gối: hướng lệch > 15° tại {mo_ta(x)}"))
                if phase == 2 and x["gid"] != y["gid"]:
                    canh_bao.append((f, f"gối: khác gid {x['gid'] or '?'} / {y['gid'] or '?'} tại {mo_ta(x)}"))

    trong_khuc = Counter(r["frame"] for r in rows if dau <= r["frame"] <= cuoi)
    print(f"{path}: STT {stt}, khúc {dau}–{cuoi}, {len(d.get('shapes', []))} shape, {len(d.get('tracks', []))} Track")
    print("Số khối mỗi frame: " + ", ".join(f"{f}:{trong_khuc.get(f, 0)}" for f in range(dau, cuoi + 1)))
    for f in range(dau, cuoi + 1):
        if not trong_khuc.get(f):
            loi.append((f, "frame trong khúc chưa có khối nào"))
    for muc, ds in (("LỖI", loi), ("XEM", canh_bao)):
        for f, msg in sorted(ds, key=lambda t: t[0]):
            print(f"[{muc}] frame {f}: {msg}")
    print(f"{len(loi)} lỗi, {len(canh_bao)} chỗ cần xem lại trên CVAT.")
    return len(loi)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tep")
    ap.add_argument("--stt", type=int, required=True)
    ap.add_argument("--so-nguoi", type=int, required=True, choices=sorted(CHIA))
    ap.add_argument("--phase", type=int, default=1, choices=(1, 2))
    ap.add_argument("--nguong-size", type=float, default=0.4, help="ngưỡng lệch so với kích thước tham khảo (0.4 = 40%%)")
    ap.add_argument("--ke", nargs="*", help="tệp của người kề trước/sau để so frame gối")
    a = ap.parse_args()
    if not 1 <= a.stt <= a.so_nguoi:
        ap.error("--stt phải nằm trong 1..so-nguoi")
    sys.exit(1 if soat(a.tep, a.stt, a.so_nguoi, a.phase, a.nguong_size, a.ke) else 0)


if __name__ == "__main__":
    main()
