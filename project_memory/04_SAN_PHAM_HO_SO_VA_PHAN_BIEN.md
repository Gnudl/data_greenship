# 04. SẢN PHẨM ĐẦU RA: iCDID 2027, HDSC 2026 & NCKH CẤP TRƯỜNG

> Nguồn đối chiếu: `step4/output/`, `HUIT Data Science Challenge 2026/`, `Bao_Cao_NCKH/temp/`.

---

## 1. Hội nghị Quốc tế iCDID 2027 (UEF – Track C2.S3)

- **Cổng nộp:** `https://scitechhub.uef.edu.vn/icdid2027/submit` (Hạn `10/12/2026`, mục tiêu nội bộ `09/12/2026`).
- **Quyết định khóa tại STEP 4.6 (`05b_Paper_Decision_Memo.docx`):** Chọn **Phương án A** (*A Hybrid Crayfish–RIME Optimization Approach for Weather-Aware Green Ship Routing*), kiểm toán độc lập đạt chuẩn PASS.
- **Bản chốt cuối (`step4/output/step_4_8/07_Abstract_Final.docx`, tag `abstract-final-v1`):**
  - Độ dài: **1 trang, 235 từ Word** (đủ 5/5 từ khóa chuẩn A–Z: *Crayfish Optimization Algorithm, Green ship routing, Metaheuristic optimization, RIME, Weather-aware routing*).
  - Đã đối chiếu Claim–Evidence (`06b_Claim_Evidence_Mapping.docx`) và qua rà soát 2 vòng (`step_4_8_review_log.md`).
  - **Tác giả:** Dang Long Ngu, Nguyen Tran Nhu Nguyet, Nguyen Phuong Thuy, Nguyen Hai Yen* (HUIT).
  - **Thông điệp cốt lõi của Abstract:** Kết hợp Natural Earth + Copernicus + ERA5 trên ca Hải Phòng – Cái Mép; chuẩn hóa biến tìm kiếm đối xứng giảm kẹp biên; ở chế độ `informed`, cả 3 đạt 5/5 seed khả thi và Hybrid đạt mức nhiên liệu ước tính trung bình thấp nhất (`58.98 t` vs `60.24 t` COA, `61.34 t` RIME, `59.55 t` R01) nhờ tận dụng dòng chảy thuận; đồng thời nêu thẳng giới hạn (`random` hiếm khi khả thi, sóng nhẹ chưa kiểm được né sóng lớn, cỡ mẫu nhỏ, khởi tạo có mồi, mô hình tàu đơn giản, không dùng cho dẫn đường thực tế).
- **Trạng thái STEP 4.9:** Chờ nhóm & GVHD ký duyệt cuối, điền email/SĐT tác giả liên hệ trên cổng, bấm nộp và lưu biên nhận + mã bài vào `step4/output/step_4_9/08_Submission_Confirmation/`.

---

## 2. Cuộc thi HUIT Data Science Challenge 2026 (HDSC 2026)

- **Thư mục hồ sơ:** `C:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\HUIT Data Science Challenge 2026\`
- **Mốc thời gian:** Nộp hồ sơ vòng loại trước `23:59 ngày 06/12/2026`; chấm Vòng loại `13:30 ngày 12/12/2026` tại Hội trường C.
- **Các sản phẩm đã hoàn thiện:**
  - **Báo cáo dự thi:** `HDSC2026_DangLongNgu_ToiUuLoTrinhHangHai.docx` và `.pdf` (đã chỉnh lại căn lề bảng Grid Normal, phụ lục, tài liệu tham khảo và đối chiếu số liệu từ STEP 2–4).
  - **Slide thuyết trình:** `HDSC2026_DangLongNgu_Slide_ThuyetTrinh_BanMoi.pptx` (cỡ chữ ≥ 13–14, có câu chốt từng slide, hình ảnh minh họa tôm hùm đất & băng sương, sơ đồ giải thích "dài hơn nhưng ít nhiên liệu hơn", bảng so sánh 4 phương án) cùng bản `ChuanHocThuat.pptx` và `ban-5-trang.pptx`.
  - **Kịch bản & Phân công thuyết trình:** `HDSC2026_Kich_ban_thuyet_trinh_BanMoi.md/.docx`, `HDSC2026_Phan_cong_thuyet_trinh_va_QA_tu_nhien.md/.docx`.
  - **Bộ câu hỏi Q&A bảo vệ hội đồng:**
    - `HDSC2026_Bo_60_cau_on_gon.md/.docx` (rút gọn từ 517 câu đã kiểm, có 15 câu ★ phải thuộc trước; phân công: **Ngũ 20 câu, Nguyệt 22 câu, Thùy 18 câu**).
    - `HDSC2026_Bo_60_cau_tra_loi_tu_nhien.md/.docx` (viết lại theo phong cách nói tự nhiên, 2–3 câu đi thẳng vào ý + 1 câu **Chốt**, không thuật ngữ cao siêu — kết hợp skill `/plain-defense-answer` đã đóng gói).
    - `HDSC2026_Bo_cau_hoi_soi_bao_cao_va_video.md/.docx`, `HDSC2026_Bo_cau_hoi_lam_ro_du_an.docx`, `HDSC2026_Huong_dan_nguoi_moi.md`.

### Các điểm đính chính & câu hỏi "hiểm" cần nắm chắc khi bảo vệ HDSC 2026
1. **Con số `76` của Great Circle (đính chính video):** Video từng nói "cắt đất liền 76 lần" là chưa chính xác. Đúng là **76 vi phạm cứng** (`1 LAND_CROSSING` gộp cho cả tuyến + `75/124` điểm mẫu rơi vào ô đất nên thiếu dữ liệu thời tiết `MANDATORY_WEATHER_INVALID`).
2. **Ràng buộc mềm sóng `2 m` và đường vòng `5%` (đính chính video):** Video từng nói "trừ điểm" là chưa chính xác. Với tuyến khả thi, điểm chỉ là `fuel_t`; vi phạm mềm **chỉ ghi cảnh báo đi kèm**, không cộng phạt vào điểm (ví dụ R03 vượt 5% vẫn giữ nguyên `64,63 t`).
3. **Bản chất hàm mục tiêu:** Công suất và SFOC cố định ⇒ `fuel_t = 0,95 × duration_h` ⇒ thực chất là tối ưu thời gian hành trình bằng cách tận dụng dòng chảy thuận, chưa tính lực cản sóng/gió.
4. **Dữ liệu thiếu 49,00% sóng và 50,46% dòng chảy:** Không phải lỗi dữ liệu — đó là các ô nằm trên đất liền (không có biển để đo).
5. **Phần "Khoa học dữ liệu" nằm ở đâu (khi không dùng ML):** Nằm ở pipeline dữ liệu đa nguồn (ERA5, CMEMS, Natural Earth), kiểm toán ô thiếu & chuẩn hóa lưới, xây bộ chấm tất định (8/8 test), thiết kế thực nghiệm đa seed và đối chiếu `542` số liệu trên `99` tệp nguồn.
6. **Vì sao tiết kiệm ~1% (`0,58 t`) vẫn có ý nghĩa nghiên cứu:** Đây là thí nghiệm thăm dò 300 FE tinh chỉnh quanh tuyến ven biển khả thi R01; mục tiêu là kiểm chứng khung bài toán và xu hướng, không khẳng định đã đạt tối ưu toàn cục.
7. **R01 không phải tuyến ngắn nhất:** R01 chỉ ngắn nhất trong 3 tuyến thủ công; trong log thực nghiệm có 7 tuyến khả thi ngắn hơn R01 (ví dụ một lượt RIME dài `766,85 NM`).

---

## 3. Đề tài NCKH Sinh viên Cấp Trường (2026–2027) & Các báo cáo STEP

- **Hồ sơ đề xuất & thuyết minh (`Bao_Cao_NCKH/temp/`):**
  - `3. Phieu de xuat de tai SINH VIEN 2026-2027 dot 2.docx` / `Phieu_de_xuat_COA_RIME_da_chinh.docx`
  - `4. Thuyet minh de tai SV HV NCS 2026-2027 dot 2.docx`
  - Thời gian thực hiện: `01/12/2026 – 30/11/2027`, dự toán `25 triệu đồng`.
- **Báo cáo kỹ thuật theo giai đoạn:**
  - STEP 0: `step2/STEP_0_Chuan_hoa_Danh_gia_Lai_A_B_hoac_A_Local_Search.docx`
  - STEP 2: `step2/STEP2_Mau_bao_cao_Nhom_Hai_Than_Da_dien.docx`
  - STEP 3: `step3/reports/STEP3_Bao_cao_Nhom_Hai_Than_Da_dien.docx` và `GreenShip_STEP2/reports/step3/STEP3_Bao_cao_Nhom_Hai_Than_ver2.docx`
  - STEP 4: `step4/output/step_4_1/` → `step4/output/step_4_8/`
