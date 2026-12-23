# Kịch bản thuyết trình nhanh (5 phút) – Bản gọn 11 slide

- **Thời gian & địa điểm:** 13:30, Thứ Bảy 12/12/2026, Hội trường C – HUIT
- **Slide đi kèm:** `HDSC2026_DangLongNgu_Slide_ThuyetTrinh_BanMoi.pptx` (11 slide, khớp 100% Speaker Notes)
- **Phân công:** **Ngũ** (Slide 1–3 & 10–11) · **Nguyệt** (Slide 4–6) · **Thùy** (Slide 7–9)
- **Tổng độ dài:** 545 tiếng ≈ **3 phút 15 giây** (nói tự nhiên, không đọc lại slide), chừa hẳn **~1 phút 45 giây** dự phòng cho nhịp chuyển người và bấm slide.
- **Nguyên tắc nói:** Chỉ nói **đúng ý chốt của slide** (2–3 câu ngắn/slide), không đọc lại từng dòng trên màn hình.

| Phần | Người nói | Slide | Ý chốt cần truyền đạt | Thời lượng |
| :--- | :--- | :---: | :--- | :---: |
| 1 | **Đặng Long Ngũ** | 1 – 3 | Giới thiệu, Bối cảnh R01 (~800 NM), Mục tiêu vượt R01 | ~39 giây |
| 2 | **Nguyễn Trần Như Nguyệt** | 4 – 6 | Dữ liệu (ô trống = đất), Evaluator (8/8), COA–RIME (300 FE) | ~49 giây |
| 3 | **Nguyễn Phương Thùy** | 7 – 9 | Hybrid thắng 4/5 (−0,58 t), Cơ chế dòng xuôi, Hội tụ & giới hạn random | ~49 giây |
| 4 | **Đặng Long Ngũ** | 10 – 11 | 3 giới hạn + hướng mở rộng, Chốt thông điệp & Cảm ơn | ~28 giây |
| **Tổng** | **3 thành viên** | **11 slide** | **545 tiếng — nói nhanh, gọn, đúng trọng tâm** | **~3 phút 15 giây** |

---

## PHẦN 1 – NGŨ: Mở đầu, Bối cảnh & Mục tiêu (~39 giây)

### Slide 1 – Bìa (~12 giây)
> Em chào quý thầy cô. Em là Đặng Long Ngũ, đại diện nhóm cùng bạn Nguyệt và bạn Thùy, lớp 16DHTH06. Hôm nay nhóm xin trình bày đề tài dùng **thuật toán lai COA–RIME** tối ưu lộ trình tàu biển **giảm nhiên liệu và CO₂** tuyến Hải Phòng – Cái Mép.  
**[BẤM]**

### Slide 2 – Bối cảnh (~15 giây)
> Tuyến này dài gần **800 hải lý** dọc biển miền Trung, nơi dòng chảy và sóng gió đổi liên tục. Thông thường tàu đi gọn theo hành lang ven biển như **mốc R01**, tốn **59,55 tấn** nhiên liệu. Câu hỏi là: nếu đi lệch khỏi R01 để đón dòng chảy thuận thì có đốt ít nhiên liệu hơn không?  
**[BẤM]**

### Slide 3 – Mục tiêu (~12 giây)
> Mục tiêu của nhóm chỉ có một: dùng **thuật toán lai COA–RIME** tìm tuyến đi được, thích ứng dòng chảy và đốt ít nhiên liệu hơn R01, đồng thời tốt hơn chạy COA hay RIME riêng. Mời bạn Nguyệt nói phần phương pháp.  
*(Ngũ lùi · Nguyệt bước lên)* **[BẤM]**

---

## PHẦN 2 – NGUYỆT: Phương pháp (~49 giây)

### Slide 4 – Dữ liệu đầu vào (~15 giây)
> Bước một là dữ liệu biển 5 ngày tháng 10/2024 từ **Natural Earth, ERA5 và Copernicus Marine**. Nhìn biểu đồ bên phải, gần nửa ô trống thực chất là **đất liền màu be** chứ không phải lỗi; còn thiếu dữ liệu ngoài biển thì bị loại ngay.  
**[BẤM]**

### Slide 5 – Bộ chấm điểm Evaluator (~16 giây)
> Bước hai là khóa cố định **bộ chấm điểm Evaluator** để ba thuật toán chấm công bằng. Cắt đất hoặc thiếu dữ liệu thì **loại ngay**; còn sóng trên **2 mét** chỉ ghi cảnh báo. Bộ chấm này đã vượt **8 trên 8** bài kiểm thử tự động.  
**[BẤM]**

### Slide 6 – Thuật toán lai COA–RIME (~18 giây)
> Bước ba là ghép hai thuật toán trên **20 tuyến thử**: **COA** chuyên tìm rộng, **RIME** chuyên chỉnh tinh, bên nào tìm được tuyến tốt hơn thì **chia sẻ ngay** cho bên kia. Vì mỗi lần chấm tốn khoảng **10 giây** nên cả ba đều dừng đúng sau **300 lần**. Mời bạn Thùy.  
*(Nguyệt lùi · Thùy bước lên)* **[BẤM]**

---

## PHẦN 3 – THÙY: Kết quả (~49 giây)

### Slide 7 – Kết quả (1/3): So sánh 4 phương án (~16 giây)
> Kết quả trung bình **5 lần chạy** cho thấy chạy COA hay RIME riêng đều tốn nhiên liệu hơn R01. Chỉ riêng **bản lai Hybrid** giảm được **0,58 tấn** còn **58,98 tấn**, thắng **4 trên 5 lần** và ổn định nhất, kéo CO₂ xuống **183,65 tấn**.  
**[BẤM]**

### Slide 8 – Kết quả (2/3): Dài hơn mà đốt ít hơn (~18 giây)
> Vì sao lại giảm? Nhìn sơ đồ 3 bước: tuyến Hybrid đi dài hơn R01 một chút nên tốn thêm **0,20 tấn**. Bù lại nó đón được **dòng chảy xuôi mạnh hơn**, đẩy tàu nhanh hơn nên giảm tới **0,78 tấn**. Cộng trừ lại vẫn tiết kiệm ròng **0,58 tấn**, khoảng **1%**.  
**[BẤM]**

### Slide 9 – Kết quả (3/3): Hội tụ (~15 giây)
> Qua 300 lần chấm, chỉ đường đỏ của **Hybrid** hạ sâu dưới mốc R01, tái lập khớp **300/300 lần** và tìm tuyến hợp lệ gấp hơn hai lần COA. Tuy nhiên khi thả **ngẫu nhiên hoàn toàn** thì Hybrid chưa tìm được tuyến đi được. Mời bạn Ngũ kết lại.  
*(Thùy lùi · Ngũ bước lên)* **[BẤM]**

---

## PHẦN 4 – NGŨ: Giới hạn & Kết (~28 giây)

### Slide 10 – Giới hạn & Hướng phát triển (~16 giây)
> Nhóm xin nêu thẳng **3 giới hạn**: mới tinh chỉnh quanh R01, dữ liệu còn hẹp ở biển êm dưới **1,42 mét**, và tàu mẫu chưa có độ sâu đáy biển nên **chỉ phục vụ nghiên cứu**. Hướng tới nhóm sẽ thử ngày sóng lớn, thêm độ sâu và làm web demo.  
**[BẤM]**

### Slide 11 – Kết luận & Cảm ơn (~12 giây)
> Tóm lại, **đường ngắn nhất chưa chắc là đường tốt nhất** — đón đúng dòng chảy giúp bản lai COA–RIME giảm trung bình **0,58 tấn nhiên liệu** và **1,8 tấn CO₂**. Nhóm em cảm ơn quý thầy cô và mong nhận góp ý ạ.  
*(Cả ba cúi chào, chờ Q&A)*

---

## Điều phối Hỏi–Đáp (Q&A)
- **Ngũ** nhận câu hỏi và phân vai: **Nguyệt** (dữ liệu, Evaluator 8/8, COA–RIME, CO₂) · **Thùy** (bảng 5 lần chạy, +0,20/−0,78/−0,58 t, SD 0,87 t, hội tụ) · **Ngũ** (tổng quan, mốc R01, giới hạn khởi tạo, hướng phát triển).
