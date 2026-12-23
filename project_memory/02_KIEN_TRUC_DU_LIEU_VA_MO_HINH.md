# 02. KIẾN TRÚC KỸ THUẬT, DỮ LIỆU & MÔ HÌNH ĐÁNH GIÁ

> Nguồn đối chiếu: `THUAT_NGU_DON_VI.md`, `step4/README.md`, `step4/CONVERSATION_MEMORY_CACHE.md`, `GreenShip_STEP2/README.md`, `step3/README.md`.

---

## 1. Dữ liệu đầu vào (4 nguồn dữ liệu thật)

- **Khung không gian:** `9–22 °N`, `105–111 °E` (Biển Đông ven bờ Việt Nam).
- **Hệ tọa độ:** `WGS84` (`EPSG:4326`).
- **Cửa sổ thời gian:** `2024-10-10 00:00 UTC` → `2024-10-14 23:00 UTC` (120 mốc giờ).

| Nguồn | Định danh / Phiên bản | Biến | Độ phân giải | Tỷ lệ ô bị che (đất liền) & Chính sách |
| :--- | :--- | :--- | :--- | :--- |
| **ERA5 gió 10 m** | `reanalysis-era5-single-levels` (`expver=0001`) | `u10`, `v10` (m/s) | `0,25° × 0,25°`, theo giờ | 0% bị che; CC-BY-4.0 |
| **ERA5 sóng** | `reanalysis-era5-single-levels` (`expver=0001`) | `swh` / `Hs` (m) | `0,50° × 0,50°`, theo giờ | **49,00%** ô bị che (đất liền); CC-BY-4.0 |
| **Copernicus Marine dòng chảy mặt** | `cmems_mod_glo_phy_my_0.083deg_P1D-m_202311` (`GLOBAL_MULTIYEAR_PHY_001_030`) | `uo`, `vo` (m/s), độ sâu `0,49 m` | `0,083°`, trung bình ngày | **50,46%** ô bị che (đất liền); Copernicus Marine Licence |
| **Natural Earth đất liền** | `ne_10m_land` v5.1.1 | Đa giác đất liền | `1:10.000.000`, tĩnh | Public Domain |

**Chính sách xử lý dữ liệu thiếu:**
- **Không thay giá trị thiếu bằng 0**; nếu thiếu dữ liệu bắt buộc thì trả về lỗi `MANDATORY_WEATHER_INVALID` kèm chẩn đoán.
- **Sóng ven bờ:** Nếu ô sóng gần nhất rơi vào đất liền, tra ô biển hợp lệ gần nhất trong bán kính tối đa **30 NM** (chọn 30 NM sau khi thử 10/20/30 NM vì ô biển gần Cái Mép nhất cách `25,26 NM`). **Giới hạn đã nhận diện:** chưa kiểm tra đoạn nối tới ô biển thay thế có bị đất liền chắn hay không.

---

## 2. Kịch bản & Mô hình tàu đơn giản (`ship.json`, `scenario.yaml`)

- **Mã kịch bản:** `haiphong_caimep_20241010_v1`.
- **Cảng đi (A – Hải Phòng):** `20,6667 °N, 106,8333 °E`.
- **Cảng đến (B – Cái Mép–Thị Vải):** `10,4200 °N, 107,0800 °E`.
- **Thời điểm khởi hành cố định:** `departure_utc = 2024-10-10T00:00:00Z`.
- **Thông số tàu (`ship.json` – toy model):**
  - Nhãn tham chiếu: `Handysize Bulk Carrier 40.000 DWT` (chỉ là nhãn, không vào công thức).
  - Tốc độ qua nước (`STW`): `12,0 kn`.
  - Công suất máy phục vụ (`service_power_kw`): `5000,0 kW` (cố định).
  - Suất tiêu hao nhiên liệu riêng (`SFOC`): `190,0 g/kWh` (cố định).
  - Loại nhiên liệu: `HFO`, hệ số phát thải `CF = 3,114 tCO₂/t nhiên liệu` (tank-to-wake).
- **Tham số lấy mẫu & ngưỡng:**
  - Bước lấy mẫu dọc tuyến tối đa (`maximum_spacing_nm`): `5,0 NM` (tham số tính toán, không phải ràng buộc cứng).
  - Đoạn gần 0: `0,01 NM`.
  - Ngưỡng độ cao sóng giả định: `Hs = 2,0 m`.
  - Tỷ lệ đường vòng giả định: `1,05` lần R01 (`> 818,58 NM`).

### Công thức vật lý trong Evaluator
1. **Khoảng cách đoạn:** Geodesic trên ellipsoid `WGS84` ($\Delta d$, đơn vị `NM`).
2. **Tốc độ so với đất (SOG):** $\text{SOG} = \text{STW} + v_{\text{current\_along\_route}}$ (đổi dòng chảy `m/s` sang `kn` bằng nhân `1,94384`).
3. **Thời gian đoạn:** $\Delta t = \Delta d / \text{SOG}$ (giờ).
4. **Nhiên liệu:** $\text{Fuel (kg)} = \sum P \times \text{SFOC} \times \Delta t / 1000 \Rightarrow \text{Fuel (t)} = 0,95 \times T\text{ (h)}$ (vì $5000 \times 190 / 10^6 = 0,95\text{ t/h}$).
5. **Phát thải CO₂:** $\text{CO}_2\text{ (t)} = 3,114 \times \text{Fuel (t)}$.

> **Hệ quả bản chất:** Vì `P` và `SFOC` cố định, nhiên liệu chỉ tỷ lệ thuận với thời gian hành trình `T`. Thuật toán giảm nhiên liệu ước tính bằng cách rút ngắn thời gian chạy thông qua chọn hành lang ngắn hợp lý và **tận dụng dòng chảy thuận dọc tuyến** (tăng SOG), KHÔNG phải do giảm lực cản sóng/gió.

---

## 3. Hàm đánh giá đóng băng (`evaluator-frozen-v1` – STEP 4.2)

- **Mã nguồn đóng băng:** `step4/src/evaluator/` (`evaluator.py`, `route_geometry.py`, `weather.py`, `constraints.py`, `map_domain.py`, `result_table.py`).
- **Kiểm thử bất biến (`test_frozen_evaluator.py`):** **8/8 PASSED** (chạy trong `79,55 s`). Khẳng định tính đúng luật (verification) và tính tất định (reproducibility), không phải hiệu chuẩn tàu thực (validation).
- **Ràng buộc cứng (`hard` — vi phạm ⇒ `feasible = False`):**
  - `LAND_CROSSING`: tuyến cắt đa giác đất liền (gộp 1 lỗi cho cả tuyến).
  - `MANDATORY_WEATHER_INVALID`: điểm mẫu thiếu dữ liệu thời tiết bắt buộc.
  - `WEATHER_TIME_OUT_OF_RANGE`: thời gian vượt ngoài cửa sổ `10–14/10/2024`.
- **Ràng buộc mềm (`soft` — chỉ ghi cảnh báo, KHÔNG cộng vào điểm `fuel_t`):**
  - `WAVE_HEIGHT_EXCEEDED` (`Hs > 2,0 m`).
  - `EXCESSIVE_DETOUR` (`distance > 1,05 × R01`).
- **Hiệu năng đo thực tế (1 FE trên R01, lặp 10 lần, 162 điểm mẫu):**
  - **Trung bình: `10,21 s / FE`** (Min `10,14 s`, Max `10,31 s`, SD `47,76 ms`).
  - **Phân rã thời gian:** Kiểm tra đa giác đất liền chiếm **92,2%** (`9,52 s`); nội suy thời tiết **7,8%** (`0,80 s`); tính cơ học **< 0,1%** (`1,1 ms`).

---

## 4. RouteAdapter (`adapter-v2` – STEP 4.3) & Cơ chế phạt

- **Biểu diễn quyết định:** Vector $x \in \mathbb{R}^{10}$ ($K = 5$ waypoint trung gian `P1…P5`, mỗi điểm có kinh độ & vĩ độ).
- **Nâng cấp quan trọng ở `adapter-v2`:** Hỗ trợ **miền tìm kiếm chuẩn hóa đối xứng `[-1, 1]^10`** (giải mã tuyến tính về khung địa lý `[105..111°E, 9..22°N]` bên trong `RouteAdapter`) để loại bỏ lỗi kẹp biên và mất cân bằng tỷ lệ giữa trục kinh độ/vĩ độ từng gây lệch ở đợt gốc `preliminary-results-v1`.
- **Ngắt sớm đất liền (`early_reject_land = True`):** Kiểm tra cắt đất ở bước hình học (~50 ms) để loại sớm tuyến cắt đất mà không cần gọi nội suy thời tiết, tiết kiệm CPU.
- **Chiến lược Feasibility-First & Hàm phạt phân cấp:**
  - Tuyến **khả thi (`feasible = True`)**: `fitness = fuel_t`.
  - Tuyến **không khả thi (`feasible = False`)**: nhận phạt phân cấp `1.000.000 + 1000 × số_vi_phạm_cứng + 100 × mức_vi_phạm_chuẩn_hóa`; với `early_reject_land`, phạt theo số đoạn cắt đất cộng `0,0001 × distance_nm` nhằm phá bỏ **mặt phẳng phạt (`flat fitness plateau`)** từng phát hiện ở STEP 4.4.
- **Kiểm thử Adapter:** **5/5 PASSED** (bao gồm `TC01` trùng 5 đỉnh R01, `TC03_NEAR_SHORE` cách bờ `1,2 NM`, v.v.).
- **Giới hạn chưa có:** Chưa có vùng đệm quanh bờ (`coastal buffer` — tuyến khả thi có thể đi sát bờ ~1 NM) và chưa có bản đồ độ sâu đáy biển (`bathymetry`).
