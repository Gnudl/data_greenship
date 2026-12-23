# Hướng dẫn cho người mới vào dự án (đọc 5 phút để hiểu, 30 phút để làm được việc)

Dự án: **Thuật toán lai Crayfish–RIME (COA–RIME) tối ưu lộ trình hàng hải thích ứng thời tiết**, tuyến thử nghiệm **Hải Phòng → Cái Mép**. Nhóm 3 sinh viên, lớp 16DHTH06, ĐH Công Thương TP.HCM, GVHD ThS. Nguyễn Hải Yến. Cuộc thi: HUIT Data Science Challenge 2026.

---

## 1. Hiểu dự án trong 1 phút

**Câu hỏi của dự án:** tuyến ngắn nhất đi được có phải tuyến có nhiên liệu ước tính thấp nhất không?

Hình dung như Google Maps cho tàu biển, nhưng chọn tuyến **đốt ít dầu nhất**, không phải tuyến ngắn nhất. Ba điều cần biết:

1. **Đường thẳng trên bản đồ không đi được.** Từ Hải Phòng đến Cái Mép, đường thẳng (đường tròn lớn) dài 612,4 hải lý nhưng cắt qua đất liền (bộ chấm ghi 76 vi phạm cứng: 1 lần cắt đất + 75 điểm trên đất không có dữ liệu thời tiết). Tàu phải đi vòng theo bờ biển: tuyến tham chiếu **R01** dài 779,6 hải lý.
2. **Biển có dòng chảy.** Đi xuôi dòng thì nhanh hơn, tức tốn ít thời gian và ít dầu hơn. Có khi đi dài hơn một chút nhưng xuôi dòng lại tiết kiệm hơn.
3. **Có vô số tuyến để thử, mà mỗi lần chấm một tuyến mất ~10 giây.** Vì vậy cần thuật toán thông minh (COA, RIME và bản lai của hai thuật toán này) để chọn tuyến thử, thay vì thử bừa.

**Kết quả hiện có (thăm dò, chưa kết luận):** trung bình 5 lần chạy, Hybrid dùng 58,98 tấn nhiên liệu so với R01 là 59,55 tấn, giảm khoảng 1%. Hybrid dài hơn R01 một chút (782,15 so với 779,60 hải lý) nhưng gặp dòng thuận tốt hơn (trung bình 0,60 so với 0,44 hải lý/giờ).

---

## 2. Bảng thuật ngữ (đọc trước khi mở báo cáo)

| Từ | Nghĩa dễ hiểu |
|---|---|
| **Hải lý (NM)** | 1 NM = 1852 m. Đơn vị quãng đường trên biển. |
| **Hải lý/giờ (kn, knot)** | Đơn vị tốc độ. Tàu mẫu chạy 12 kn qua nước. |
| **STW, SOG** | STW: tốc độ so với nước (cố định 12 kn). SOG: tốc độ so với đáy biển = STW + dòng chảy dọc tuyến. Dòng thuận làm SOG lớn hơn 12. |
| **Waypoint** | Điểm chuyển hướng trên tuyến. Mỗi tuyến có 5 waypoint giữa (K = 5), mỗi điểm 2 tọa độ nên mỗi tuyến là 10 con số (D = 10). |
| **R01** | Tuyến tham chiếu ven biển do nhóm dựng thủ công, khả thi. Mốc so sánh. (R02 cố ý cắt đất để thử bộ chấm; R03 là tuyến ngoài khơi, dài hơn.) |
| **Evaluator** | "Giám khảo chấm tuyến": nhận một tuyến, trả về khả thi hay không, quãng đường, thời gian, nhiên liệu, CO₂. Đã "đóng băng" (`evaluator-frozen-v1`) để mọi thuật toán được chấm cùng một thước. |
| **Ràng buộc cứng (hard)** | Vi phạm là tuyến bị loại, không đi được. Ví dụ cắt đất liền. |
| **Ràng buộc mềm (soft)** | Cảnh báo, như sóng cao hơn 2 m hoặc tuyến vòng hơn 5% so với R01. Xem mục 8 về cách chúng ảnh hưởng điểm. |
| **Khả thi (feasible)** | Không vi phạm ràng buộc cứng nào. |
| **Hàm mục tiêu / fitness** | Con số thuật toán muốn làm nhỏ. Với tuyến khả thi, fitness = nhiên liệu ước tính (tấn). |
| **FE (Function Evaluation)** | Một lần gọi Evaluator chấm một tuyến. "300 FE" = chỉ được chấm 300 lần. |
| **Seed** | Con số quyết định dãy số ngẫu nhiên; cùng seed thì chạy lại ra cùng kết quả. |
| **Informed / random** | Hai cách khởi tạo quần thể. Informed: một nửa số tuyến ban đầu lấy từ tuyến TC01 (dựng từ R01, 775,55 hải lý, 59,34 t, đã khả thi) thêm nhiễu nhỏ. Random: toàn bộ ngẫu nhiên. |
| **Quần thể** | Tập các tuyến thuật toán đang giữ để cải thiện dần (20 cá thể). |
| **COA** | Crayfish Optimization Algorithm: mô phỏng tôm hùm đất (tránh nóng, tranh hang, kiếm ăn); mạnh ở khám phá rộng. |
| **RIME** | Mô phỏng băng sương hình thành; mạnh ở tinh chỉnh quanh lời giải đã tốt. |
| **Hybrid COA–RIME** | Bản lai: chia quần thể 50/50, nửa chạy COA, nửa chạy RIME, hai nhóm chia sẻ tuyến tốt nhất ngay khi có cải thiện. |
| **RouteAdapter** | Bộ chuyển đổi: biến vector 10 số (chuẩn hóa trong [−1, 1]) thành một tuyến thật để Evaluator chấm. |
| **Early rejection** | Loại sớm tuyến cắt đất ở bước hình học, tiết kiệm thời gian chấm. |
| **Tag** | Mốc đã đóng băng trong kho mã (ví dụ `evaluator-frozen-v1`), dùng làm bằng chứng cho từng bước. |

---

## 3. Hệ thống chạy thế nào (một luồng, 5 khối)

```
Dữ liệu  →  Evaluator  →  RouteAdapter  →  Thuật toán (COA / RIME / Hybrid)  →  Kết quả
```

1. **Dữ liệu:** đường bờ biển (Natural Earth), gió và sóng (ERA5), dòng chảy (Copernicus Marine), cửa sổ 10–14/10/2024, khởi hành 10/10/2024. Các ô thiếu (đất liền) giữ là `NaN`, không phải lỗi.
2. **Evaluator:** với một tuyến, chia thành các đoạn ≤ 5 hải lý, lấy thời tiết tại từng điểm, kiểm tra cắt đất, tính SOG, thời gian, nhiên liệu và CO₂.
3. **RouteAdapter:** nối thuật toán với Evaluator (vector 10 chiều trong [−1, 1] thành tuyến).
4. **Thuật toán:** thử tuyến, nhận điểm, cải thiện dần trong 300 lần chấm.
5. **Kết quả:** bảng, đường cong hội tụ, bản đồ so sánh các tuyến.

### Công thức cốt lõi (rất ngắn, đáng thuộc)
```
thời gian (giờ) = quãng đường (NM) / SOG (kn)
nhiên liệu (tấn) = công suất (kW) × SFOC (g/kWh) × thời gian / 1.000.000
CO₂ (tấn)      = nhiên liệu × 3,114
```
Với tàu mẫu: 5000 kW, SFOC 190 g/kWh nên đốt khoảng **0,95 tấn mỗi giờ**. Vì vậy nhiên liệu chỉ phụ thuộc **thời gian chạy**, và thời gian phụ thuộc quãng đường cùng dòng chảy. Đó là lý do tuyến dài hơn vẫn có thể tiết kiệm.

### Cách xếp hạng một tuyến (hàm điểm)
- Tuyến **khả thi:** điểm = nhiên liệu (tấn). Càng nhỏ càng tốt.
- Tuyến **không khả thi:** điểm = hàm phạt rất lớn (1.000.000 cộng thêm theo số vi phạm cứng), để thuật toán luôn thấy tuyến khả thi tốt hơn tuyến không khả thi.
- Tuyến cắt đất bị loại sớm (early rejection).

### Các hàm chính trong mã giai đoạn STEP 2 (đã đọc trong kho)
| Hàm / file | Làm gì |
|---|---|
| `evaluate_route()` (evaluator) | Đánh giá một tuyến: khả thi, quãng đường, thời gian, nhiên liệu, CO₂. |
| `weather_at()` (`weather.py`) | Lấy gió, sóng, dòng chảy tại một điểm và thời điểm. |
| `route_distance_nm()`, `geodesic_distance_nm()` (`route_geometry.py`) | Tính quãng đường (Vincenty WGS84). |
| `sample_route()` (`route_geometry.py`) | Chia tuyến thành điểm mẫu cách nhau ≤ 5 NM. |
| `LandMask`, `check_route_land_intersection()` | Kiểm tra tuyến có cắt đất liền không (bước tốn nhất: ~92% thời gian chấm). |
| `kiem_tra_rang_buoc()` (`constraints.py`) | Phân loại vi phạm cứng và mềm của một tuyến. |

Mã STEP 3 nằm ở `Bao_Cao_NCKH\step3\`, mã STEP 4 ở `Bao_Cao_NCKH\step4\` (kho git GreenShip_STEP4, có các tag `evaluator-frozen-v1` đến `abstract-final-v1`), gồm `src/algorithms/hybrid.py`, `src/adapter/route_adapter.py`, evaluator, log 21 lượt và `VERIFY_numbers.md`. Bảng hàm chi tiết của phần này xem file Word `HDSC2026_Bo_cau_hoi_lam_ro_du_an.docx`.

---

## 4. Tiến độ: bản đồ các mốc (STEP và tag)

| Mốc | Việc | Bằng chứng | Trạng thái |
|---|---|---|---|
| STEP 2 | Nền tảng đánh giá tuyến: dữ liệu, bản đồ, `evaluate_route()`, 3 tuyến thủ công | Kho `GreenShip_STEP2`, kiểm thử pytest | Xong |
| STEP 3 | Cài COA, RIME độc lập, kiểm chứng trên 3 hàm chuẩn (Sphere, Rastrigin, Rosenbrock), D = 10, N = 20, 3000 FE | `benchmark_results_step3.csv`, Bảng 3.1 | Xong |
| STEP 4.1 | Khóa phạm vi, rà soát tài liệu, 3 câu hỏi nghiên cứu (RQ1–RQ3) | `01_Paper_Scope.docx` | Xong |
| STEP 4.2 | Đóng băng Evaluator | `evaluator-frozen-v1`, 8/8 test | Xong |
| STEP 4.3 | RouteAdapter, early rejection, miền [−1, 1]¹⁰ | `adapter-v2`, 5/5 test | Xong |
| STEP 4.4 | Hybrid COA–RIME và Pilot (N = 10, 60 FE, seed 42) | `hybrid-pilot-v1`, 3/3 test | Xong |
| STEP 4.5–4.6 | Thực nghiệm thăm dò 21 lượt (5 seed informed + 2 seed random), đối chiếu log | `preliminary-results-v2` | Xong |
| Hồ sơ dự thi | Báo cáo Word/PDF, video 3–5 phút, nộp hạn 06/12/2026 | File báo cáo, video | Đã nộp |
| Chấm vòng loại | Thuyết trình 5 phút và hỏi đáp, 13:30 ngày 12/12/2026, Hội trường C | Slide 10 trang | Sắp diễn ra |
| Web demo (Streamlit) | Sản phẩm đã đăng ký trong thuyết minh | Dự kiến 09–11/2027 | **Chưa làm** |
| Abstract iCDID 2027 | Công bố | | Đang hoàn thiện |

**Ba câu hỏi nghiên cứu (RQ):**
- RQ1: thu thập, chuẩn hóa dữ liệu thời tiết; biểu diễn tuyến bằng waypoint; xây dựng Evaluator đóng băng (thời gian, nhiên liệu, CO₂, ràng buộc).
- RQ2: cài đặt và kiểm chứng COA, RIME trên hàm benchmark; thiết kế Hybrid COA–RIME dùng chung ngân sách FE.
- RQ3: so sánh thăm dò Hybrid, COA, RIME và tuyến tham chiếu R01 về khả thi, cự ly, thời gian, nhiên liệu, CO₂.
(Theo báo cáo đã nộp, mục Mục tiêu cụ thể.)

---

## 5. Thí nghiệm chính: đọc cho đúng

- **21 lượt = 3 thuật toán × 7 seed.** 7 seed gồm 5 seed informed (1, 42, 100, 2024, 9999) và 2 seed random (1, 42).
- Mỗi lượt: 20 cá thể, **300 FE**. Một FE mất trung bình **10,21 giây** (92,2% là kiểm tra đất liền), nên một lượt khoảng 51 phút. Đây là lý do ngân sách chỉ 300 FE.
- Ở mỗi seed, cả ba thuật toán bắt đầu từ cùng quần thể và cùng ngân sách, nên so sánh công bằng.

| Chế độ | COA | RIME | Hybrid |
|---|---|---|---|
| Informed (5 seed): nhiên liệu trung bình (t) | 60,24 ± 1,58 | 61,34 ± 2,55 | **58,98 ± 0,87** |
| Thấp hơn R01 (59,55 t) ở bao nhiêu seed | 3/5 | 1/5 | 4/5 |
| Random (2 seed): tìm được tuyến khả thi | 1/2 | 1/2 | **0/2** |

**Cách đọc đúng:** với 5 seed gần R01, Hybrid có xu hướng tốt nhất. Chênh lệch trung bình so với R01 (−0,57 đến −0,58 t) còn nhỏ hơn một độ lệch chuẩn (0,87), nên **chỉ là xu hướng, chưa phải kết luận thống kê**. Với random, Hybrid chưa tìm được tuyến khả thi, nên mới chứng minh được khả năng **tinh chỉnh quanh tuyến có sẵn**, chưa phải **tự tìm tuyến từ đầu**.

---

## 6. Lộ trình đọc và làm quen

| Thời gian | Việc |
|---|---|
| 5 phút | Đọc mục 1 và 2 của file này. |
| 15 phút | Xem video giới thiệu (3 phút 31 giây) và lướt 10 slide, đọc ghi chú người nói. |
| 30 phút | Đọc báo cáo: Phần I (mục 1, 4, 6), Chương 3 (Bảng 3.3, 3.4). |
| 1–2 giờ | Cài môi trường theo README của kho STEP 2, chạy `python src\evaluator.py` và `python -m pytest -q`, xem bảng 3 tuyến R01/R02/R03. |
| 1 ngày | Đọc `constraints.py`, `route_geometry.py`, rồi mã Evaluator và Adapter ở kho đầy đủ. |

Lệnh chạy lại STEP 2 (PowerShell, tại thư mục gốc kho):
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
python src\evaluator.py
python src\result_table.py
python -m pytest -q
```

---

## 7. Những hiểu nhầm hay gặp

1. **"0,6 và 0,44 là tốc độ tàu."** Không. Đó là dòng chảy thuận trung bình dọc tuyến (hải lý/giờ). Tốc độ tàu so với đáy là 12,6 và 12,44.
2. **"Hybrid tự tìm ra tuyến tốt."** Chưa. Năm lần chạy chính khởi tạo một nửa quần thể quanh TC01 (dựng từ R01, đã tốt hơn R01 sẵn); so với TC01 Hybrid chỉ giảm thêm khoảng 0,36 t; khi random, Hybrid 0/2.
3. **"Giảm 1% là kết quả khẳng định."** Chỉ là xu hướng thăm dò: 5 seed, 300 FE, một ngày khởi hành, tàu mẫu đơn giản.
4. **"CO₂ giảm là kết quả riêng."** CO₂ = 3,114 × nhiên liệu nên mức giảm CO₂ cùng tỷ lệ với nhiên liệu.
5. **"Có tính gió và sóng."** Hiện gió và sóng chưa hiệu chỉnh tốc độ hay công suất. Sóng chỉ là ngưỡng 2 m (tuyến khả thi có sóng lớn nhất 1,42 m, và cả bộ dữ liệu chỉ tới 1,958 m, chưa chạm ngưỡng). Thời tiết tác động chủ yếu qua **dòng chảy**.
6. **"Dùng được để dẫn đường thật."** Không. Chưa có độ sâu, mớn nước, vùng cấm, luồng cảng.

---

## 8. Điểm cần đính chính (đã phát hiện khi viết hướng dẫn này)

Slide 5 và video (đoạn D08) nói sóng cao hơn 2 m hoặc đường vòng hơn 5% "chỉ bị trừ điểm". Theo README STEP 2 và báo cáo (dòng 123), **tuyến khả thi có điểm bằng nhiên liệu**, và **vi phạm mềm được ghi riêng, chưa cộng vào điểm**. Ví dụ R03 có vi phạm mềm nhưng vẫn "khả thi: Có". Cách nói đúng: "vi phạm mềm được **ghi nhận cảnh báo**, không loại tuyến". **Slide 5 đã sửa** thành "CHỈ CẢNH BÁO, VẪN ĐI ĐƯỢC". Còn lại: nhóm xác nhận bằng mã của bản đóng băng `evaluator-frozen-v1` và sửa lời video (đoạn D08).

## 9. Việc còn mở
- Nguồn trích dẫn của hệ số CO₂ 3,114.
- Nguồn của "khoảng một nửa số ô thời tiết thiếu".
- Video: đoạn L02 ("đều khởi tạo gần R01") lệch báo cáo; đoạn D08 cần đính chính như mục 8.
- Bổ sung bảng hàm cho mã STEP 3 trở đi.

