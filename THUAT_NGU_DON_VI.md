# BỘ THUẬT NGỮ – KÝ HIỆU – ĐƠN VỊ – SỐ LIỆU KHÓA
Đề tài: Tối ưu lộ trình hàng hải thích ứng thời tiết bằng thuật toán lai Crayfish–RIME (Nhóm Hải Thần, HUIT)

> Mục đích: làm chuẩn đối chiếu **sau mỗi lần chuyển hoặc sửa văn bản** (humanize, rút gọn, dịch, đổi văn phong, dán vào mẫu mới).
> Nguồn: báo cáo HUIT Data Science Challenge 2026, thuyết minh đề tài, STEP 0/2/4, `step4/` (README, STATUS, RULES_AGENT, configs, output/step_4_5), lập ngày 06/12/2026.
> Khi tài liệu gốc đổi, sửa file này trước rồi mới đối chiếu. Mục nào ghi "chưa chốt" nghĩa là các văn bản đang không thống nhất.

---

## 0. Quy trình đối chiếu sau khi chuyển văn bản

1. **Số và đơn vị.** Mọi số trong bản mới phải có mặt trong bản cũ với cùng giá trị, cùng đơn vị, cùng số chữ số thập phân (mục 6 và 7). Không làm tròn thêm, không đổi `59,55` thành `khoảng 60`.
2. **Thuật ngữ.** Mọi thuật ngữ ở mục 2–5 phải còn nguyên dạng đã chốt. Không thay bằng từ đồng nghĩa (ví dụ không đổi "waypoint" thành "điểm dừng", không đổi "khả thi" thành "hợp lệ" trong ngữ cảnh feasibility).
3. **Ký hiệu và mã.** Giữ nguyên chữ hoa/thường, gạch dưới, chỉ số dưới: `Hs`, `u10`, `LAND_CROSSING`, `fuel_t`, `CO₂`, `[−1, 1]^10`.
4. **Từ cẩn trọng.** Quét bản mới với danh sách ở mục 8. Từ khẳng định mạnh chỉ được xuất hiện nếu bản gốc đã có và có bằng chứng.
5. **Không thêm nội dung.** Bản mới không được chứa con số, ngưỡng, nguồn hoặc kết luận mà bản gốc không có. Chỗ mơ hồ thì ghi chú để hỏi, không tự điền.
6. **Báo cáo kết quả đối chiếu:** liệt kê thuật ngữ/số/đơn vị bị thiếu, bị đổi hoặc thêm; nếu không có thì ghi rõ "đã đối chiếu, không lệch" và nêu mục nào đã quét.

---

## 1. Quy ước hiển thị

| Hạng mục | Quy ước trong báo cáo tiếng Việt | Trong code/log/JSON |
|---|---|---|
| Dấu thập phân | dấu phẩy: `3,114`; `59,55` | dấu chấm: `3.114`; `59.554528` |
| Phân tách hàng nghìn | dấu chấm: `1.000.000`; `5000,0` cũng gặp | không có hoặc `1_000_000` |
| Thứ tự tọa độ | trong văn bản: (kinh độ, vĩ độ) hoặc nêu rõ | GeoJSON và code STEP 4: `[longitude, latitude]`; Python STEP 2 từng dùng `(lat, lon)` |
| Thời gian | UTC xuyên suốt; dạng `2024-10-10T00:00:00Z` | giữ nguyên ISO 8601 |
| Chỉ số dưới | `CO₂` (ký tự ₂), `[−1, 1]^10` | `co2_t` |
| Dấu trừ | `−1` (ký tự trừ) trong miền chuẩn hóa | `-1` |
| Gắn nhãn kết quả | "ước tính theo mô hình tàu đơn giản" | `estimated fuel under a simplified ship model` |
| Hải lý | báo cáo dùng `NM`; STEP 2 dùng `nm` (chưa chốt, ưu tiên `NM` như báo cáo HUIT) | `distance_nm` |

---

## 2. Thuật ngữ bài toán

| Tiếng Việt (dạng dùng) | Tiếng Anh / ký hiệu | Ghi chú |
|---|---|---|
| Định tuyến hàng hải thích ứng thời tiết | Ship Weather Routing | Giữ cả cụm tiếng Anh ở lần đầu |
| Lộ trình / tuyến | route | "lộ trình" ở mô tả bài toán, "tuyến" ở thực nghiệm; không đổi lẫn trong cùng đoạn |
| Điểm chuyển hướng | waypoint | Lần đầu: "điểm chuyển hướng (waypoint)", sau đó chỉ "waypoint". Chuỗi: A, P1…P5, B; A và B cố định |
| Cảng khởi hành / cảng đích | origin / destination | Hải Phòng → Cái Mép–Thị Vải |
| Đa giác đất liền | land polygon | |
| Ràng buộc cứng / mềm | hard / soft constraint | Đất liền = cứng. Sóng Hs và đường vòng = mềm |
| Khả thi / không khả thi | feasible / infeasible | `feasible=True/False`. Không dịch thành "hợp lệ" |
| Vi phạm | violation | `violations` gồm `hard` và `soft` |
| Hàm đánh giá lộ trình | `evaluate_route()` / Evaluator | Đóng băng ở tag `evaluator-frozen-v1` |
| Bộ chuyển đổi vector–tuyến | RouteAdapter | tag `adapter-v2` |
| Ngắt sớm (đất liền) | Early Rejection (`early_reject_land`) | |
| Ưu tiên khả thi | Feasibility-First | Khả thi so bằng `fuel_t`; không khả thi nhận hàm phạt |
| Hàm phạt phân cấp | hierarchical penalty | `1.000.000 + 1000 × số_vi_phạm_cứng + 100 × mức_vi_phạm_chuẩn_hóa`; early rejection: phạt theo số đoạn cắt đất cộng `0,0001 × distance_nm` |
| Mặt phẳng phạt | flat fitness plateau | |
| Tuyến tham chiếu | reference route (R01) | Không gọi là "tuyến tối ưu" hay "tuyến ngắn nhất" |
| Tuyến chuẩn (đề cương) | baseline route | Rhumb Line giữ hướng, không mặc nhiên ngắn nhất |
| Đường tròn lớn | Great Circle | Cắt đất liền, không khả thi (76 vi phạm cứng) |
| Tuyến thủ công | manual routes R01, R02, R03 | R01 ven biển tham chiếu; R02 cố ý cắt đất; R03 xa bờ |
| Tốc độ qua nước / so với đất | STW / SOG | SOG = STW + dòng chảy dọc tuyến |
| Dòng chảy dọc tuyến | current along route | `current_along_route_kn` |
| Độ cao sóng có nghĩa | Significant Wave Height, `Hs` | ERA5 biến `swh`, code `wave_hs_m` |
| Gió 10 m | 10 m wind, `u10`, `v10` | Thành phần đông/bắc |
| Dòng chảy mặt biển | surface current, `uo`, `vo` | Trung bình ngày |
| Suất tiêu hao nhiên liệu riêng | SFOC | g/kWh |
| Dầu nhiên liệu nặng | HFO | |
| Hệ số phát thải CO₂ | CF / emission factor | tCO₂/t nhiên liệu; ước tính tank-to-wake |
| Chỉ số rủi ro thời tiết | Weather Risk Index | Sóng vượt 2,0 m là ngưỡng giả định |
| Vùng đệm bờ / độ sâu đáy biển | coastal buffer / bathymetry | Chưa có trong mô hình |
| Geodesic | geodesic (WGS84) | Không dùng khoảng cách Euclid theo độ |
| Lấy mẫu dọc tuyến | segment sampling | Bước tối đa 5,0 NM; đây là tham số, không phải ràng buộc cứng |

---

## 3. Thuật toán và thực nghiệm

| Thuật ngữ | Ghi chú |
|---|---|
| Crayfish Optimization Algorithm (COA) | Tiếng Việt dùng: **tôm hùm đất** (báo cáo HUIT, thuyết minh). Báo cáo đợt 1 dùng "tôm càng" – không dùng nữa |
| RIME (Rime Optimization Algorithm) | "băng sương"; **băng mềm** / **băng cứng** |
| Hybrid COA–RIME | chia quần thể 50–50 (`coa_ratio = 0,5`), chia sẻ nghiệm tốt nhất toàn cục; chưa có Q-learning |
| Ba pha của COA | tránh nóng (`summer_resort`), tranh hang (`competition`), kiếm ăn (`foraging`) |
| Hai cơ chế của RIME | tìm kiếm băng mềm (`soft_rime_search`), đâm xuyên băng cứng (`hard_rime_puncture`) |
| Tham số COA | `temp = 15 × rand + 20` (°C); ngưỡng `temp > 30` là tránh nóng/tranh hang, `temp ≤ 30` là kiếm ăn; `μ = 25`, `σ = 3`, `C₁ = 0,2`; `C₂ = 2 − t/T` |
| Metaheuristic | giữ tiếng Anh |
| Quần thể, cá thể, nghiệm, vector quyết định | `N` = kích thước quần thể; `D = 2K = 10`, `K = 5` waypoint trung gian |
| Miền tìm kiếm chuẩn hóa | `[−1, 1]^10` |
| FE – số lần đánh giá hàm mục tiêu | Function Evaluation; bộ đếm `CountedObjective`; `max_fe` |
| Seed | hạt giống ngẫu nhiên; informed: `1, 42, 100, 2024, 9999`; random: `1, 42`; benchmark: `0–9` |
| Khởi tạo informed / random | informed: 50% quần thể là nhiễu Gauss `σ = 0,3°` quanh 5 waypoint lấy từ R01, 50% ngẫu nhiên. random: toàn bộ ngẫu nhiên |
| Pilot | STEP 4.4: `N = 10`, 60 FE, seed 42 |
| Thực nghiệm thăm dò | STEP 4.5: `N = 20`, 300 FE, 21 lượt (15 informed + 6 random) |
| Mean ± SD, Min / Median / Max | Dạng trình bày chuẩn của bảng kết quả |
| Hàm benchmark | Sphere, Rastrigin, Rosenbrock; `D = 10`, `N = 20`, 10 seed, 3000 FE |
| Tag git | `evaluator-frozen-v1`, `adapter-v1`, `adapter-v2`, `hybrid-pilot-v1`, `preliminary-results-v1`, `preliminary-results-v2`, `abstract-final-v1` |
| Mã vi phạm | `LAND_CROSSING`, `MANDATORY_WEATHER_INVALID`, `WEATHER_TIME_OUT_OF_RANGE`, `WAVE_HEIGHT_EXCEEDED`, `EXCESSIVE_DETOUR` |
| Ca kiểm thử | `TC03_NEAR_SHORE` (khoảng cách bờ 1,2 NM) |
| Câu hỏi nghiên cứu | RQ1 (tích hợp COA/RIME với evaluator), RQ2 (so Hybrid với COA/RIME cùng FE), RQ3 (so với tuyến tham chiếu R01) |
| Kịch bản | `haiphong_caimep_20241010_v1` |

Từ khóa abstract (A–Z): Crayfish Optimization Algorithm, Green ship routing, Metaheuristic optimization, RIME, Weather-aware routing.

---

## 4. Dữ liệu

| Nguồn | ID / phiên bản | Biến | Độ phân giải | Thời gian (UTC) |
|---|---|---|---|---|
| ERA5 gió 10 m | `reanalysis-era5-single-levels` (expver=0001) | `u10`, `v10` (m/s) | 0,25° × 0,25° | 2024-10-10 00:00 → 2024-10-14 23:00, 120 mốc giờ |
| ERA5 sóng | cùng ID | `swh` (m) | 0,50° × 0,50° | cùng khoảng; 49,00% ô bị che (đất liền) |
| Copernicus Marine dòng chảy mặt | `cmems_mod_glo_phy_my_0.083deg_P1D-m_202311` (GLOBAL_MULTIYEAR_PHY_001_030) | `uo`, `vo` (m/s), độ sâu 0,49 m | 0,083° | 2024-10-10 → 2024-10-14, trung bình ngày; 50,46% ô bị che |
| Natural Earth đất liền | `ne_10m_land` v5.1.1 | đa giác | 1:10.000.000 | tĩnh, Public Domain |

Khung không gian: 9–22 °N, 105–111 °E (Biển Đông ven bờ Việt Nam). Hệ tọa độ WGS84, EPSG:4326. Giấy phép: ERA5 CC-BY-4.0; Copernicus Marine theo Copernicus Marine Licence.
Chính sách dữ liệu thiếu: không thay bằng 0; trả về dữ liệu không hợp lệ kèm chẩn đoán. Sóng: tra ô biển hợp lệ gần nhất tối đa 30 NM.

---

## 5. Viết tắt

| Viết tắt | Đầy đủ | Diễn giải |
|---|---|---|
| COA | Crayfish Optimization Algorithm | Thuật toán tối ưu hóa tôm hùm đất |
| RIME | Rime Optimization Algorithm | Thuật toán tối ưu hóa băng sương |
| CO₂ | Carbon dioxide | Khí các-bon đi-ô-xít |
| ERA5 | ECMWF Reanalysis v5 | Dữ liệu tái phân tích khí tượng |
| FE | Function Evaluation | Số lần đánh giá hàm mục tiêu |
| HFO | Heavy Fuel Oil | Dầu nhiên liệu nặng |
| Hs | Significant Wave Height | Độ cao sóng có nghĩa (m) |
| NM | Nautical Mile | Hải lý (1 NM = 1,852 km) |
| RQ | Research Question | Câu hỏi nghiên cứu |
| SFOC | Specific Fuel Oil Consumption | Suất tiêu hao nhiên liệu riêng (g/kWh) |
| SOG / STW | Speed Over Ground / Through Water | Tốc độ so với đất / qua nước (kn) |
| CF | (hệ số phát thải theo loại nhiên liệu; STEP 2 viết tắt CF, không có dạng đầy đủ tiếng Anh) | tCO₂/t nhiên liệu |
| WGS84 / EPSG:4326 | World Geodetic System 1984 | Hệ tọa độ địa lý |
| UTC | Coordinated Universal Time | Giờ quốc tế (Việt Nam = UTC+7) |
| GVHD, NCKH | Giảng viên hướng dẫn; Nghiên cứu khoa học | |
| HUIT | Trường Đại học Công Thương TP. Hồ Chí Minh | |
| iCDID 2027 | International Conference on Development and Integration in the Digital Era (UEF) | Track C2.S3 |

---

## 6. Đơn vị và công thức

| Đại lượng | Đơn vị | Ký hiệu / khóa code | Ghi chú |
|---|---|---|---|
| Quãng đường | hải lý (NM) | `distance_nm` | 1 NM = 1,852 km; tính bằng geodesic WGS84 |
| Vận tốc tàu | hải lý/giờ = knot (kn) | `speed_through_water_kn` | |
| Thời gian | giờ (h) | `duration_h` | `Δt (h) = Δd (NM) / SOG (kn)` |
| Công suất | kilôwatt (kW) | `service_power_kw` | |
| Suất tiêu hao | g/kWh | `sfoc_g_per_kwh` | |
| Nhiên liệu | tấn (t); kg ở mức đoạn | `fuel_t` | `Fuel (kg) = Σ P(kW) × SFOC(g/kWh) × Δt(h) / 1000`; `Fuel (t) = P × SFOC × T / 10^6` |
| Phát thải | tấn CO₂ (t) | `co2_t` | `CO₂ (t) = Fuel (t) × CF` |
| Hệ số phát thải | tCO₂/t nhiên liệu | `co2_emission_factor_t_per_t_fuel` | 3,114 (HFO) |
| Độ cao sóng | mét (m) | `wave_hs_m` | |
| Gió, dòng chảy | m/s | `wind_u_mps`, `wind_v_mps`, `current_u_mps`, `current_v_mps` | Đổi sang kn khi cộng vào SOG: 1 m/s ≈ 1,94384 kn |
| Tọa độ | độ thập phân (°) | `lat`, `lon` | |
| Bước lấy mẫu | NM | `maximum_spacing_nm` | tối đa 5,0 |
| Thời gian chạy thuật toán | giây (s) | `runtime_s` | phụ thuộc máy và song song hóa; không dùng làm mốc tốc độ |
| Độ lệch chuẩn | cùng đơn vị đại lượng | SD / Std | |

Quan hệ kiểm tra nhanh: `duration_h × 0,95 = fuel_t` (vì 5000 kW × 190 g/kWh = 0,95 t/h); `co2_t = fuel_t × 3,114`.

---

## 7. Số liệu khóa (đối chiếu số trong văn bản mới với bảng này)

**Mô hình tàu (toy model, `ship.json`):** Handysize Bulk Carrier 40.000 DWT (nhãn, không vào công thức) · STW 12,0 kn · công suất 5000,0 kW · SFOC 190,0 g/kWh · HFO · CF 3,114.
**Kịch bản:** cảng đi 20,6667 °N, 106,8333 °E; cảng đến 10,4200 °N, 107,0800 °E · khởi hành `2024-10-10T00:00:00Z` · lấy mẫu tối đa 5,0 NM · ngưỡng sóng Hs 2,0 m · tỷ lệ đường vòng 1,05 · đoạn gần 0: 0,01 NM.

**Bảng 2.2 – tuyến thủ công (nguồn: `route_results.csv`, `great_circle_eval.json`)**

| Tuyến | NM | h | Nhiên liệu (t) | CO₂ (t) | Khả thi | Vi phạm |
|---|---:|---:|---:|---:|---|---|
| Great Circle | 612,40 | 50,62 | 48,09 | 149,76 | Không | 76 cứng (1 `LAND_CROSSING` + 75 `MANDATORY_WEATHER_INVALID`; đã kiểm với `great_circle_eval.json`) |
| R01 | 779,60 | 62,69 | 59,55 | 185,45 | Có | 0 cứng, 0 mềm |
| R02 | 631,37 | 52,37 | 49,75 | 154,93 | Không | 91 cứng (`LAND_CROSSING`; `MANDATORY_WEATHER_INVALID`) |
| R03 | 822,73 | 68,04 | 64,63 | 201,27 | Có | 0 cứng, 1 mềm (`EXCESSIVE_DETOUR`) |

Số của Great Circle và R02 là tuyến không khả thi, chỉ minh họa đầu ra, không dùng để so tiết kiệm.

**Hiệu năng evaluator (1 FE trên R01, lặp 10 lần):** trung bình 10,21 s (min 10,14; max 10,31; SD 47,76 ms) · kiểm tra đất liền 92,2% (9,52 s) · nội suy thời tiết 7,8% (0,80 s) · cơ học < 0,1% (1,1 ms) · 162 mẫu lấy mẫu.

**Kiểm thử:** evaluator 8/8 · adapter 5/5 · pilot 3/3 · 21/21 lượt STEP 4.5 · VERIFY_numbers: 542 số liệu, 99 tệp nguồn, 3 số chưa truy vết (đã giải trình).

**Benchmark STEP 3 (Mean, 3000 FE, 10 seed):** Sphere COA 4,10e-16, RIME 5,12e-03 · Rastrigin COA 2,44e-09, RIME 13,854 · Rosenbrock COA 7,825, RIME 12,690.

**STEP 4.5 – khởi tạo informed (5 seed), nhiên liệu ước tính trung bình ± SD (t):** COA 60,24 ± 1,58 (min 58,91; max 62,60; 3/5 lượt thấp hơn R01) · RIME 61,34 ± 2,55 (58,41–64,66; 1/5) · Hybrid COA–RIME 58,98 ± 0,87 (58,29–60,43; 4/5; đứng đầu 4/5 seed) · mốc R01 59,55 t.
Thời gian TB (h): 63,41 / 64,57 / 62,08 · CO₂ TB (t): 187,59 / 191,02 / 183,65.
**Random (2 seed):** COA 1/2 khả thi (76,24 t); RIME 1/2 (70,87 t); Hybrid 0/2. Tổng 2/6 lượt khả thi.
**Hs tối đa dọc 17 lượt khả thi:** 1,42 m (< 2,0 m).
**Phân rã so với R01:** cự ly TB COA 791,42 · RIME 805,14 · Hybrid 782,15 NM; dòng chảy dọc tuyến TB R01 0,436 · COA 0,481 · RIME 0,469 · Hybrid 0,600 kn; chênh nhiên liệu: +0,69 / +1,79 / −0,58 t.
**Trước → sau chuẩn hóa `[−1, 1]^10` (tỷ lệ lượt khả thi TB):** COA 0,205 → 0,105; RIME 0,070 → 0,260; Hybrid 0,119 → 0,235. Lưu ý: mẫu số fuel của RIME và Hybrid ở đợt gốc là 4 seed, đợt chuẩn hóa là 5 seed.

**Mốc thời gian:** HUIT nộp trước 23:59 ngày 06/12/2026, chấm 12/12/2026 13:30 Hội trường C · iCDID abstract hạn 10/12/2026 (mục tiêu 09/12) · đề tài cấp trường 01/12/2026–30/11/2027, 25 triệu đồng.

---

## 8. Từ cần cẩn trọng khi viết lại

**Không dùng khi chưa có bằng chứng trực tiếp:** chứng minh được · vượt trội · ưu việt hơn · chắc chắn · tuyệt đối · luôn luôn · chưa từng · sẽ giảm còn · tiết kiệm X% (khi chưa đo) · tuyến tối ưu (khi chưa chạy tối ưu) · tuyến ngắn nhất (cho Rhumb Line).
**Thay bằng:** trong phạm vi ca thử · dự kiến · cần đo kiểm thực tế · trong phạm vi tài liệu nhóm đã khảo sát · ước tính theo mô hình.
**Không được nói:**
- tiết kiệm nhiên liệu do giảm cản sóng (công suất cố định, chưa có lực cản sóng/gió);
- thuật toán "tránh cạn" (chỉ có đa giác đất liền, chưa có độ sâu);
- ngưỡng Hs 2,0 m là ngưỡng vận hành thực tế (đây là ngưỡng giả định);
- kết quả dùng để dẫn đường thực tế (chỉ mô phỏng, nghiên cứu);
- nhiên liệu và CO₂ là hai mục tiêu độc lập (cùng hệ số nên tỷ lệ thuận).

**Giới hạn phải đi kèm mọi kết luận:** 5 seed informed + 2 seed random, 300 FE, `N = 20`, mô hình tàu đơn giản, một ngày khởi hành, khởi tạo informed gần R01 nên so với R01 không độc lập, Hybrid chưa tìm được tuyến khả thi khi khởi tạo random.
