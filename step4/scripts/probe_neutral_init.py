"""Thử bộ sinh quần thể KHÔNG dùng R01: chỉ dùng mặt nạ đất để loại waypoint nằm trên đất,
sắp vĩ độ giảm dần (Bắc -> Nam). Đo tỷ lệ tuyến không cắt đất bằng bộ kiểm tra hình học của evaluator."""
import sys, time, json
from pathlib import Path
import numpy as np
ROOT = Path(r"c:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\step4")
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "src" / "evaluator"))
from adapter.route_adapter import RouteAdapter

rng = np.random.default_rng(2026)
N = 40
out = []
with RouteAdapter() as adp:
    land = adp.land
    def on_land(lon, lat):
        return bool(land.doan_cat_dat((lon, lat), (lon + 1e-5, lat)))
    t0 = time.time()
    n_ok = 0
    for i in range(N):
        pts = []
        while len(pts) < 5:
            lon, lat = rng.uniform(105, 111), rng.uniform(9, 22)
            if not on_land(lon, lat):
                pts.append((lon, lat))
        pts.sort(key=lambda p: -p[1])
        vec = [c for p in pts for c in p]
        res = adp.evaluate_vector(vec, route_id=f"neutral{i}", early_reject_land=True)
        crossed = res["early_rejected"]
        n_ok += (not crossed)
        out.append({"i": i, "crosses_land": crossed, "feasible": res["feasible"], "hard": res["violations_summary"]["hard_violation_count"]})
        print(i, "cắt đất" if crossed else "KHÔNG cắt đất", "feasible=", res["feasible"], f"({time.time()-t0:.0f}s)", flush=True)
print(f"TÓM TẮT: {n_ok}/{N} tuyến không cắt đất; khả thi đầy đủ = {sum(1 for o in out if o['feasible'])}/{N}")
