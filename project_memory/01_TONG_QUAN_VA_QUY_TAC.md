# 01. TỔNG QUAN ĐỀ TÀI, THUẬT NGỮ KHÓA & QUY TẮC LÀM VIỆC

> Nguồn đối chiếu: `THUAT_NGU_DON_VI.md`, `step4/RULES_AGENT.md`, `step4/CONVERSATION_MEMORY_CACHE.md`, `step4/README.md`.

---

## 1. Thông tin hành chính & Nhóm thực hiện

- **Tên đề tài:** Tối ưu lộ trình hàng hải xanh thích ứng thời tiết sử dụng thuật toán lai Crayfish–RIME.
- **Tên bài báo iCDID 2027 (Phương án A – chính thức):** *A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing*.
- **Tên dự phòng (Phương án B – không chọn):** *A Weather-Aware Green Ship Routing Framework with Preliminary Metaheuristic Evaluation*.
- **Đơn vị:** Trường Đại học Công Thương TP. Hồ Chí Minh (HUIT).
- **Nhóm thực hiện (Nhóm Hải Thần):**
  1. **Đặng Long Ngũ (Trưởng nhóm):** Kiến trúc hệ thống, `evaluator.py`, RouteAdapter (STEP 4.3), COA/RIME/Hybrid (STEP 4.4), kiểm soát FE và runtime.
  2. **Nguyễn Trần Như Nguyệt:** Dữ liệu NetCDF (ERA5, CMEMS), `weather.py`, COA, khóa & kiểm chứng Evaluator (STEP 4.2), kiểm toán độc lập (Independent Audit) log FE và số liệu.
  3. **Nguyễn Phương Thùy:** Hình học & ràng buộc (`constraints.py`), RIME, tổng hợp tài liệu khoa học, chạy thực nghiệm 5 seed (STEP 4.5), vẽ biểu đồ hội tụ/bản đồ, chắp bút Abstract v1 (STEP 4.7).
- **Giảng viên hướng dẫn:** Nguyễn Hải Yến (STEP 4 / iCDID 2027 / HDSC 2026; giai đoạn đầu 09/2026 có ghi nhận tên GV Trọng Nghĩa trong bản nháp đề xuất ban đầu).

### Các mốc thời gian chính
- **HDSC 2026:** Hạn nộp hồ sơ trước 23:59 ngày `06/12/2026`; chấm Vòng loại `13:30 ngày 12/12/2026` tại Hội trường C.
- **iCDID 2027 (UEF, Track C2.S3):** Hạn nộp Abstract `10/12/2026` (mục tiêu nội bộ `09/12/2026`).
- **NCKH sinh viên cấp trường:** `01/12/2026 – 30/11/2027`, dự toán `25 triệu đồng`.

---

## 2. Ba câu hỏi nghiên cứu (3 RQs – Khóa tại STEP 4.1)

1. **RQ1 (Tích hợp & Khả thi):** Có thể tích hợp COA và RIME với hàm đánh giá lộ trình có ràng buộc địa lý và thời tiết để sinh ra tuyến khả thi hay không?
2. **RQ2 (So sánh thuật toán):** Dưới cùng ngân sách số lần đánh giá hàm mục tiêu (FE) trong thí nghiệm thăm dò, hiệu năng của Hybrid COA–RIME so với COA và RIME độc lập như thế nào?
3. **RQ3 (Đối chiếu tuyến tham chiếu):** Nghiệm khả thi do các thuật toán tối ưu tìm được so với tuyến tham chiếu ven biển R01 khác biệt ra sao về thời gian, nhiên liệu ước tính và phát thải CO₂ ước tính?

---

## 3. 17 Lệnh làm việc bắt buộc cho Agent (`step4/RULES_AGENT.md`)

1. **Bằng chứng (Luật 1–3):**
   - Mọi con số phải có file nguồn; không có log gốc thì không viết.
   - Đo trước, nói sau; chưa đo thì ghi "chưa đo".
   - Không ghi đè log; lần chạy lỗi phải giữ lại bằng hậu tố tên.
2. **Trung thực (Luật 4–7):**
   - Báo lỗi / nghi ngờ / chưa kiểm trước; báo thành công sau.
   - Không tự chấm điểm mình; chỉ dùng "đạt" khi có lệnh hoặc file bằng chứng.
   - Kết quả xấu vẫn ghi nguyên (ví dụ Hybrid `0/2` ở chế độ `random`).
   - Giữ luật ngôn ngữ khoa học thận trọng.
3. **Quy trình (Luật 8–12):**
   - Đọc hướng dẫn trước, lập checklist từng yêu cầu, chỉ tick khi có đường dẫn bằng chứng.
   - Không đường tắt (không sửa test/nới ngưỡng cho khớp kết quả).
   - Mọi thay đổi kỹ thuật phải nêu rõ: sửa gì, vì sao, ảnh hưởng kết quả nào.
   - Không làm ngoài phạm vi (không tự ý thêm Q-learning hay tuyến khác).
   - Việc làm đổi hướng nghiên cứu phải hỏi người dùng.
4. **Kiểm tra độc lập (Luật 13–15):**
   - Agent kiểm tra không dùng báo cáo của agent làm việc làm nguồn; phải tự chạy lại và đối chiếu log gốc.
   - Mục tiêu kiểm tra là tìm lỗi, không phải xác nhận; bắt buộc có mục "những điểm có thể sai".
   - Người viết phần nào không là người duy nhất kiểm phần đó.
5. **Hướng nghiên cứu (Luật 16–17):**
   - Trước mỗi bước phải gắn rõ việc đang làm với RQ1/RQ2/RQ3.
   - Mọi kết luận phải nêu kèm giới hạn (số seed, số FE, mô hình tàu đơn giản, dữ liệu một ngày).

---

## 4. Thuật ngữ, Ký hiệu, Đơn vị & Quy tắc ngôn ngữ khóa

### Quy ước hiển thị
- **Văn bản tiếng Việt:** Dấu thập phân dùng dấu phẩy (`59,55`; `3,114`); phân tách hàng nghìn dùng dấu chấm (`1.000.000`); chỉ số dưới `CO₂`, `[−1, 1]^10`.
- **Code/JSON/Log:** Dấu thập phân dùng dấu chấm (`59.554528`); tọa độ GeoJSON & STEP 4 dùng `[longitude, latitude]` (STEP 2 cũ từng dùng `(lat, lon)`); thời gian UTC ISO 8601 (`2024-10-10T00:00:00Z`).
- **Đơn vị hải lý:** Ưu tiên `NM` (`1 NM = 1,852 km`); vận tốc `kn` (`1 m/s ≈ 1,94384 kn`).

### Thuật ngữ bắt buộc giữ nguyên
- **COA:** *Crayfish Optimization Algorithm* — tiếng Việt dùng **"tôm hùm đất"** (KHÔNG dùng "tôm càng" như bản đợt 1). Ba pha: tránh nóng (`summer_resort`), tranh hang (`competition`), kiếm ăn (`foraging`).
- **RIME:** *Rime Optimization Algorithm* — tiếng Việt dùng **"băng sương"** (**băng mềm** `soft_rime_search` / **băng cứng** `hard_rime_puncture`).
- **Điểm chuyển hướng (`waypoint`):** Chuỗi `A, P1…P5, B` (`A`, `B` cố định; `K = 5` waypoint trung gian → `D = 2K = 10` chiều). Không đổi thành "điểm dừng".
- **Khả thi / không khả thi (`feasible` / `infeasible`):** Không đổi thành "hợp lệ".
- **Tuyến tham chiếu (`reference route`, R01):** Không gọi là "tuyến tối ưu" hay "tuyến ngắn nhất".
- **Tuyến chuẩn (đề cương):** Rhumb Line (giữ hướng cố định, không mặc nhiên ngắn nhất).
- **Nhãn bắt buộc cho kết quả:** *"ước tính theo mô hình tàu đơn giản"* (`estimated fuel under a simplified ship model`).

### Danh sách từ CẤM & điều KHÔNG ĐƯỢC NÓI
- **Cấm dùng khi chưa đủ bằng chứng:** *chứng minh được, vượt trội, ưu việt hơn, chắc chắn, tuyệt đối, luôn luôn, chưa từng, sẽ giảm còn, tiết kiệm X% (khi chưa đo)*.
- **Thay bằng:** *trong phạm vi ca thử, dự kiến, cần đo kiểm thực tế, ước tính theo mô hình, mang tính thăm dò*.
- **5 tuyên bố TUYỆT ĐỐI KHÔNG ĐƯỢC VIẾT:**
  1. Không nói tiết kiệm nhiên liệu do giảm lực cản sóng/gió (vì công suất máy và SFOC cố định).
  2. Không gọi tránh đa giác đất liền là "tránh cạn" (chưa có dữ liệu độ sâu đáy biển `bathymetry`).
  3. Không gọi ngưỡng `Hs = 2,0 m` là ngưỡng vận hành thực tế (đây chỉ là ngưỡng rủi ro giả định).
  4. Không nói kết quả dùng để dẫn đường thực tế (chỉ phục vụ mô phỏng nghiên cứu).
  5. Không coi nhiên liệu và CO₂ là hai mục tiêu độc lập (tỷ lệ tuyến tính cố định `CO₂ = 3,114 × Fuel`).
