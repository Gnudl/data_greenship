# 05. LỊCH SỬ TRAO ĐỔI, NHẬT KÝ QUYẾT ĐỊNH & VIỆC CÒN MỞ

> Tổng hợp dòng thời gian từ 8 phiên trao đổi chính trong lịch sử dự án (**23/09/2026 → 12/12/2026**).

---

## 1. Dòng thời gian các phiên trao đổi chính

| Giai đoạn | Ngày | Mã phiên | Trọng tâm trao đổi & Kết quả chính |
| :--- | :---: | :---: | :--- |
| **1. Khởi tạo & Đề cương** | `23/09/2026` | `d83424f6` | Thiết lập vai trò trợ lý NCKH cho đề tài lai Crayfish–RIME tối ưu lộ trình hàng hải; xây khung theo dõi tiến độ nghiên cứu và khảo sát tài liệu nền. |
| **2. Phiếu đề xuất & Thuyết minh** | `27/09/2026` | `d4fab12e` | Hoàn thiện phiếu đề xuất & thuyết minh đề tài NCKH sinh viên cho nhóm 3 thành viên (Đặng Long Ngũ, Nguyễn Trần Như Nguyệt, Nguyễn Phương Thùy – HUIT). |
| **3. Khởi dựng STEP 2** | `02/11/2026` | `8f9b52c0` | Đọc cấu trúc và cài đặt môi trường cho dự án `GreenShip_STEP2`. |
| **4. Nghiệm thu STEP 2 & Dựng STEP 3** | `13/11/2026` | `7348b468` & `cdf62787` | Phân tích toàn bộ hàm trong `src/`, chốt quyết định **ràng buộc sóng là `soft`** cho mô hình nền; tạo cấu trúc độc lập `step3/`; đối chiếu công thức COA (Jia et al., 2023) & RIME (Su et al., 2023) với mã nguồn MATLAB gốc; hoàn thành báo cáo STEP 3, đẩy lên GitHub `GreenShip_STEP3` (`step3-benchmarks`, commit `4f7e2a9`); thiết lập nguyên tắc **không bịa dữ liệu, kiểm chứng từ nguồn**. |
| **5. Toàn bộ STEP 4 (4.1 → 4.8)** | `23–27/11/2026` | `89c35222` *(123 lượt)* | Phiên lớn nhất dự án: thiết kế cấu trúc chuẩn `Bao_Cao_NCKH/step4/`, ban hành **17 lệnh làm việc cho Agent (`RULES_AGENT.md`)**, chốt 3 RQ (4.1), đóng băng Evaluator `evaluator-frozen-v1` (4.2), xây RouteAdapter `adapter-v1` → nâng cấp chuẩn hóa `[-1, 1]^10` ở `adapter-v2` (4.3), chạy Pilot `hybrid-pilot-v1` & sửa lỗi flat fitness plateau (4.4), chạy 21 lượt thực nghiệm thăm dò bản gốc & bản chuẩn hóa `preliminary-results-v2` (4.5), chọn Phương án A `05b_Paper_Decision_Memo.docx` (4.6), viết & rà soát 2 vòng chốt `07_Abstract_Final.docx` `abstract-final-v1` (4.7–4.8). |
| **6. Phản biện hội đồng** | `10/12/2026` | `9b36c6f9` | Chuyển đổi bộ câu trả lời phản biện từ văn phong học thuật khó hiểu sang cách trả lời ngắn gọn, tự nhiên như người thật nói. |
| **7. Hồ sơ HDSC 2026** | `12/12/2026` | `d4a5dc80` *(82 lượt)* | Hoàn thiện trọn gói hồ sơ HUIT Data Science Challenge 2026: báo cáo Word/PDF (sửa căn lề bảng, phụ lục, đối chiếu dữ liệu STEP 2–4), nâng cấp Slide (cỡ chữ ≥ 13–14, câu chốt từng slide, sơ đồ minh họa tôm hùm đất & băng sương, biểu đồ so sánh), kịch bản thuyết trình, bộ 60 câu Q&A ôn gọn & tự nhiên, đóng gói skill `plain-defense-answer`, và chuẩn hóa file khóa `THUAT_NGU_DON_VI.md`. |

---

## 2. Nhật ký các quyết định kỹ thuật & học thuật quan trọng

1. **Ràng buộc sóng là `soft`, đất liền là `hard` (STEP 2):** Phù hợp mô hình nền để không chặn sớm các tuyến khi chưa có mô hình lực cản sóng/gió; đồng thời minh bạch rằng vi phạm mềm chỉ ghi cảnh báo.
2. **Đóng băng Evaluator trước khi tối ưu (STEP 4.2 – `evaluator-frozen-v1`):** Đảm bảo mọi thuật toán chấm trên cùng một thước đo tất định (8/8 test), tránh sửa mô hình giữa chừng làm lệch so sánh.
3. **Đổi phạt Early Rejection sang dạng phân cấp (STEP 4.4):** Khắc phục lỗi **mặt phẳng phạt (`flat fitness plateau`)** khi mọi tuyến cắt đất nhận cùng một hằng số `1.001.100,0`.
4. **Chuẩn hóa miền tìm kiếm sang `[-1, 1]^10` (STEP 4.3 `adapter-v2` → STEP 4.5 `v2`):** Xử lý lỗi kẹp biên và mất cân bằng tỷ lệ kinh độ/vĩ độ từng làm RIME và Hybrid mất tuyến khả thi ở seed `100`; nâng tỷ lệ seed khả thi lên `5/5` ở cả 3 thuật toán và giảm `fuel_t` TB của Hybrid từ `59,94 t` xuống `58,98 t`.
5. **Tách rõ 2 chế độ khởi tạo `informed` và `random` (STEP 4.5):** Vì `random` khó lọt qua hành lang ven biển hẹp trong 300 FE, dùng `informed` (5 seed) để kiểm tra khả năng tinh chỉnh cục bộ quanh R01 và giữ `random` (2 seed) để báo cáo trung thực giới hạn tìm kiếm toàn cục.
6. **Chọn Phương án A cho Abstract iCDID 2027 (STEP 4.6):** Tập trung vào câu chuyện *Hybrid COA–RIME* kèm giới hạn minh bạch thay vì chỉ trình bày framework chung (Phương án B).
7. **Thống nhất thuật ngữ "tôm hùm đất" & lập bảng khóa `THUAT_NGU_DON_VI.md` (12/2026):** Loại bỏ cách gọi cũ "tôm càng", khóa toàn bộ `542` số liệu và danh sách từ cấm để tránh trôi số liệu khi viết lại hoặc làm slide.

---

## 3. Các sự cố đã phát hiện & bài học rút ra

- **Ghi đè log lần chạy đầu STEP 4.4:** Lần chạy dính flat fitness plateau bị ghi đè mất log gốc → dẫn đến Luật 3 (`Không ghi đè log, luôn lưu hậu tố tên`).
- **Tốc độ 1 FE chậm (`10,21 s`):** 92,2% thời gian nằm ở phép kiểm tra đa giác đất liền Natural Earth → đã giảm bằng `early_reject_land` cho tuyến lỗi, nhưng tuyến khả thi vẫn tốn ~10 s/FE (tối ưu hóa bước kiểm tra đa giác bằng spatial index / STRtree là hướng cải thiện kỹ thuật rõ ràng).
- **Lệch phát biểu trong video demo HDSC 2026:** Video nói "cắt đất 76 lần" và "trừ điểm sóng/đường vòng" → đã lập sẵn câu đính chính thẳng thắn trong bộ 60 câu Q&A để không bị hội đồng bắt lỗi.

---

## 4. Các việc còn mở / Hướng phát triển tiếp theo

1. **Hành chính ngay (STEP 4.9 – iCDID 2027):** Nếu chưa nộp/chưa lưu biên nhận, hoàn tất nộp `step4/output/step_4_8/07_Abstract_Final.docx` lên cổng `https://scitechhub.uef.edu.vn/icdid2027/submit` và lưu biên nhận vào `step4/output/step_4_9/08_Submission_Confirmation/`.
2. **Nâng cấp cho bài Full Paper iCDID 2027 & Đề tài NCKH 2026–2027:**
   - Tăng cỡ mẫu (nhiều seed hơn, tăng ngân sách FE > 300 để kiểm tra hội tụ thực sự) và bổ sung kiểm định thống kê (ví dụ Wilcoxon / Friedman).
   - Bổ sung so sánh với baseline kinh điển (GA, PSO, hoặc A* trên lưới) và làm thí nghiệm tách thành phần (ablation) cho tỷ lệ lai COA–RIME.
   - Bổ sung kịch bản thời tiết xấu (nhiều ngày khởi hành / mùa gió có `Hs > 2,0 m`) để kiểm chứng thực sự khả năng né sóng lớn.
   - Nâng cấp mô hình tàu (thêm lực cản sóng/gió vào công suất máy, vùng đệm bờ `coastal buffer`, dữ liệu độ sâu `bathymetry`).
   - Tối ưu tốc độ kiểm tra đa giác đất liền (giảm nút thắt 92,2% CPU) để chạy được ngân sách FE lớn hơn.
   - Cải thiện khả năng tìm tuyến khả thi ở chế độ `random` (sửa/hướng dẫn khởi tạo không phụ thuộc R01).
