# 03. THUẬT TOÁN & TOÀN BỘ SỐ LIỆU THỰC NGHIỆM KHÓA

> Nguồn đối chiếu: `THUAT_NGU_DON_VI.md`, `step4/output/step_4_5/summary_table.md`, `step4/output/step_4_4/04_COA_RIME_Pilot/pilot_analysis.md`, `step4/STATUS.md`, `step3/README.md`.

---

## 1. Ba thuật toán tối ưu trong dự án

1. **COA – Crayfish Optimization Algorithm** *(Jia et al., Artificial Intelligence Review, 2023)*:
   - Mô phỏng hành vi tôm hùm đất theo nhiệt độ `temp = 15 × rand + 20` (°C):
     - `temp > 30 °C`: Tránh nóng (`summer_resort`) hoặc tranh hang (`competition`) → **Thăm dò (Exploration)**.
     - `temp ≤ 30 °C`: Kiếm ăn (`foraging`) → **Khai thác (Exploitation)**.
   - Tham số gốc: `μ = 25`, `σ = 3`, `C₁ = 0,2`, `C₂ = 2 − t/T`.
2. **RIME – Rime Optimization Algorithm** *(Su et al., Neurocomputing, 2023)*:
   - Mô phỏng vật lý hình thành băng sương:
     - Tìm kiếm băng mềm (`soft_rime_search`) → thăm dò toàn cục.
     - Đâm xuyên băng cứng (`hard_rime_puncture`) → khai thác cục bộ & trao đổi tọa độ.
     - Chọn lọc tham lam tích cực (`positive-greedy selection`) → tránh thoái hóa nghiệm.
3. **Hybrid COA–RIME (STEP 4):**
   - Cơ chế: **Chia đôi quần thể 50–50 (`coa_ratio = 0,5`)** — nửa đầu cập nhật theo COA, nửa sau cập nhật theo RIME; **hai nửa chia sẻ chung nghiệm tốt nhất toàn cục (`global best`)** sau mỗi thế hệ.
   - **Phạm vi khóa:** Chưa tích hợp Q-learning; chưa làm thí nghiệm tách riêng (ablation) hay khảo sát tỷ lệ khác 50/50; kiểm soát ngân sách chặt chẽ qua lớp bọc `CountedObjective`.

---

## 2. Kết quả STEP 2 – Các tuyến thủ công & Đường tròn lớn

*(Nguồn: `route_results.csv`, `great_circle_eval.json`)*

| Tuyến | Cự ly (NM) | Thời gian (h) | Nhiên liệu ước tính (t) | CO₂ ước tính (t) | Khả thi | Vi phạm |
| :--- | ---: | ---: | ---: | ---: | :---: | :--- |
| **Great Circle** | `612,40` | `50,62` | `48,09` | `149,76` | Không | **76 cứng** (1 `LAND_CROSSING` + 75 `MANDATORY_WEATHER_INVALID`) |
| **R01 (Tham chiếu)** | `779,60` | `62,69` | `59,55` | `185,45` | **Có** | 0 cứng, 0 mềm |
| **R02 (Cố ý cắt đất)** | `631,37` | `52,37` | `49,75` | `154,93` | Không | **91 cứng** (`LAND_CROSSING`; `MANDATORY_WEATHER_INVALID`) |
| **R03 (Xa bờ)** | `822,73` | `68,04` | `64,63` | `201,27` | **Có** | 0 cứng, **1 mềm** (`EXCESSIVE_DETOUR`, dài `1,0553 × R01`) |

> Số liệu của **Great Circle** và **R02** thuộc tuyến không khả thi — chỉ minh họa đầu ra bộ chấm, KHÔNG dùng để so tiết kiệm.

---

## 3. Kết quả STEP 3 – Benchmark toán học độc lập COA & RIME

*(Tag `step3-benchmarks`, commit `4f7e2a9`; `D = 10`, `N = 20`, 10 seeds `0–9`, `max_fe = 3.000`; Mean)*

| Hàm benchmark | COA (Mean) | RIME (Mean) |
| :--- | ---: | ---: |
| **Sphere (F1)** | `4,10e-16` | `5,12e-03` |
| **Rastrigin (F4)** | `2,44e-09` | `13,854` |
| **Rosenbrock (F3)** | `7,825` | `12,690` |

---

## 4. Kết quả STEP 4.4 – Thử nghiệm Pilot (`hybrid-pilot-v1`)

*(Cấu hình kiểm thử pipeline: `N = 10`, `max_fe = 60`, `seed = 42`, khởi tạo ngẫu nhiên đều, `early_reject_land = True`; 3/3 test đạt)*

| Thuật toán | FE | Khả thi | `best_adapter_fitness` | Vi phạm cứng | Thời gian (s) |
| :--- | :---: | :---: | ---: | ---: | ---: |
| **COA** | `60/60` | False | `1.001.115,0518` | 43 | `358,53` |
| **RIME** | `60/60` | False | `1.002.211,4888` | 49 | `389,10` |
| **Hybrid COA–RIME** | `60/60` | False | `1.001.113,3123` | 22 | `404,10` |

- **Phát hiện quan trọng ở STEP 4.4:**
  1. Lần chạy đầu dính **mặt phẳng phạt (`flat fitness plateau`)** do `early_reject_land` trả cùng một mức phạt `1.001.100,0`; sau khi đổi sang phạt phân cấp theo số đoạn cắt đất + `0,0001 × distance_nm`, thuật toán phân biệt được mức độ vi phạm.
  2. Khởi tạo hoàn toàn ngẫu nhiên với ngân sách nhỏ (60 FE) không tìm được tuyến khả thi trên hành lang ven biển hẹp → dẫn đến thiết kế hai chế độ `informed` và `random` ở STEP 4.5.

---

## 5. Kết quả STEP 4.5 – Thực nghiệm thăm dò 21 lượt (`preliminary-results-v2`)

*(Cấu hình: `N = 20`, `300 FE`, miền chuẩn hóa `[-1, 1]^10`, cùng quần thể khởi tạo theo từng seed, `departure_utc = 2024-10-10T00:00:00Z`. Mốc R01: `59,55 t`, `62,69 h`, `185,45 t CO₂`, `779,60 NM`.)*

### 5.1. Chế độ `informed` (5 seed: `1, 42, 100, 2024, 9999`)
*(50% quần thể nhiễu Gauss `σ = 0,3°` quanh 5 waypoint lấy từ R01, 50% ngẫu nhiên)*

| Thuật toán | Seed khả thi | Tỷ lệ lượt khả thi (TB) | `fuel_t` TB ± SD (t) | Min / Median / Max (t) | `duration_h` TB (h) | `co2_t` TB (t) | Số lượt `< R01` |
| :--- | :---: | :---: | :--- | :--- | ---: | ---: | :---: |
| **COA** | `5/5` | `0,105` | `60,24 ± 1,58` | `58,91 / 59,49 / 62,60` | `63,41` | `187,59` | `3/5` |
| **RIME** | `5/5` | `0,260` | `61,34 ± 2,55` | `58,41 / 60,34 / 64,66` | `64,57` | `191,02` | `1/5` |
| **Hybrid COA–RIME** | `5/5` | `0,235` | **`58,98 ± 0,87`** | `58,29 / 58,88 / 60,43` | `62,08` | `183,65` | **`4/5`** *(dẫn đầu 4/5 seed)* |

**Chi tiết `fuel_t` (t) theo từng seed (`informed`):**
- Seed `1`: COA `58,908` · RIME `60,344` · **Hybrid `58,310`**
- Seed `42`: COA `59,492` · RIME `64,658` · **Hybrid `58,882`**
- Seed `100`: COA `61,102` · **RIME `60,050`** · Hybrid `60,428`
- Seed `2024`: COA `62,602` · RIME `63,253` · **Hybrid `58,968`**
- Seed `9999`: COA `59,099` · RIME `58,410` · **Hybrid `58,289`**

**Phân rã cơ chế (vì sao dài hơn R01 nhưng ít nhiên liệu hơn):**
- Cự ly TB: R01 `779,60 NM` · COA `791,42 NM` · RIME `805,14 NM` · Hybrid `782,15 NM`.
- Dòng chảy thuận dọc tuyến TB (`current_along_route_kn`): R01 `0,436 kn` · COA `0,481 kn` · RIME `0,469 kn` · **Hybrid `0,600 kn`**.
- Chênh lệch nhiên liệu TB so với R01: COA `+0,69 t` · RIME `+1,79 t` · **Hybrid `−0,58 t`** (tương đương rút ~`0,61 h` nhờ tận dụng dòng chảy thuận).
- Độ cao sóng `Hs` tối đa dọc 17 lượt khả thi: **`1,42 m`** (chưa vượt ngưỡng `2,0 m` → chỉ tiêu rủi ro sóng chưa phân biệt được thuật toán).

### 5.2. Chế độ `random` (2 seed: `1, 42` – toàn bộ ngẫu nhiên)
- Tổng cộng chỉ **2/6 lượt** tìm được tuyến khả thi:
  - **COA:** `1/2` khả thi (seed 1: `76,24 t`, `80,25 h`, `237,40 t CO₂`).
  - **RIME:** `1/2` khả thi (seed 1: `70,87 t`, `74,60 h`, `220,70 t CO₂`).
  - **Hybrid COA–RIME:** **`0/2`** khả thi.

### 5.3. Tác động của chuẩn hóa miền tìm kiếm `[-1, 1]^10` (`preliminary-results-v1` → `v2`)
*(Lưu ý mẫu số: ở bản gốc `v1`, RIME và Hybrid chỉ có 4/5 seed khả thi do hỏng ở seed 100; bản chuẩn hóa `v2` đạt 5/5 ở cả 3 thuật toán)*

| Thuật toán | Seed khả thi | Tỷ lệ lượt khả thi TB | `fuel_t` TB (t) | Số lượt `< R01` |
| :--- | :---: | :---: | :---: | :---: |
| **COA** | `5/5 → 5/5` | `0,205 → 0,105` | `60,77 → 60,24` | `1 → 3` |
| **RIME** | `4/5 → 5/5` | `0,070 → 0,260` | `66,11 → 61,34` | `0 → 1` |
| **Hybrid COA–RIME** | `4/5 → 5/5` | `0,119 → 0,235` | `59,94 → 58,98` | `1 → 4` |

---

## 6. Kiểm toán số liệu & Giới hạn bắt buộc phải nêu kèm

- **Kiểm chứng số liệu (`verify_numbers.py`):** Đã quét `542` số liệu trên `99` tệp nguồn (3 số chưa truy vết tự động đã được giải trình rõ).
- **6 giới hạn bắt buộc đi kèm mọi kết luận:**
  1. Khởi tạo `informed` lấy 5 đỉnh nguyên văn từ R01 + nhiễu `σ = 0,3°` cho 50% quần thể ⇒ so sánh với R01 **không độc lập**, chỉ phản ánh khả năng **tinh chỉnh cục bộ quanh hành lang R01**.
  2. Cỡ mẫu nhỏ (**5 seed `informed` + 2 seed `random`**, `N = 20`, `300 FE`) ⇒ chỉ mang tính **thăm dò**, chưa đủ khẳng định ưu thế thống kê; đường hội tụ vẫn còn xu hướng giảm ở FE 300.
  3. Ở chế độ `random`, Hybrid chưa tìm được tuyến khả thi (`0/2`), thấp hơn COA (`1/2`) và RIME (`1/2`).
  4. Mô hình tàu đơn giản (công suất `5000 kW` và `SFOC = 190 g/kWh` cố định), một thời điểm khởi hành cố định (`2024-10-10T00:00:00Z`), biển êm (`Hs max = 1,42 m < 2,0 m`) nên chưa kiểm được khả năng né bão/sóng lớn.
  5. Chưa có vùng đệm bờ (`coastal buffer`) và chưa có độ sâu đáy biển (`bathymetry`) ⇒ không dùng để dẫn đường thực tế.
  6. `runtime_s` bị ảnh hưởng bởi chạy song song 3–6 luồng và tỷ lệ tuyến khả thi khác nhau ⇒ không dùng làm mốc tốc độ tính toán độc lập.
