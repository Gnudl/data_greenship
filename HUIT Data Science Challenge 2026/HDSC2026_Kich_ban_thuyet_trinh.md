# Kịch bản thuyết trình (5 phút) – 13:30, 12/12/2026, Hội trường C

Slide: `HDSC2026_DangLongNgu_Slide_ThuyetTrinh.pptx` (10 slide).
Phân công: **Ngũ** slide 1–3 và 9–10 · **Nguyệt** slide 4–6 · **Thùy** slide 7–8.
Tổng lời nói ≈ 4 phút 20 giây, chừa ~40 giây dự phòng.

Ký hiệu: **[BẤM]** = người đang nói chuyển slide · *(nghiêng)* = động tác, không đọc · **in đậm trong lời** = nhấn giọng.

---

## PHẦN 1 – NGŨ: Mở đầu và mục tiêu (~70 giây)

### Slide 1 – Bìa (~15 giây)
*(Cả ba đứng thẳng hàng. Ngũ bước lên nửa bước, nhìn hội đồng, chờ 1 nhịp rồi nói.)*

> Kính chào quý thầy cô trong hội đồng. Em là Đặng Long Ngũ, cùng hai bạn Nguyễn Trần Như Nguyệt và Nguyễn Phương Thùy, lớp 16DHTH06, dưới sự hướng dẫn của cô Nguyễn Hải Yến. Đề tài của nhóm là **thuật toán lai Crayfish–RIME** để chọn lộ trình tàu biển thích ứng thời tiết, nhằm **giảm nhiên liệu và CO₂** trên tuyến Hải Phòng – Cái Mép.

**[BẤM]**

### Slide 2 – Bối cảnh (~25 giây)
*(Tay chỉ về thẻ "612 hải lý".)*

> Từ Hải Phòng vào Cái Mép, trên bản đồ chỉ cần kẻ một đường thẳng, dài **612 hải lý**. Nhưng đường ấy **cắt qua đất liền**, nên không tàu nào đi được.
> *(Chỉ sang thẻ bên phải.)* Con đường thật phải uốn theo bờ biển, dài **779,6 hải lý**. Nhóm gọi đó là **tuyến tham chiếu R01** và dùng làm mốc so sánh.

**[BẤM]**

### Slide 3 – Mục tiêu (~30 giây)

> Từ đó nhóm đặt câu hỏi: **tuyến ngắn nhất đi được có phải là tuyến có nhiên liệu ước tính thấp nhất không?** Hay có một đường dài hơn mà tàu lại đốt ít hơn?
> Mục tiêu của nhóm có ba ý: tuyến phải **đi được**, phải **thích ứng với dòng chảy**, có kiểm ngưỡng sóng hai mét, và có nhiên liệu cùng CO₂ ước tính **thấp hơn R01**, vốn tốn 59,55 tấn nhiên liệu.
> Để trả lời câu hỏi đó, xin mời bạn Nguyệt trình bày phương pháp.

*(Ngũ lùi nửa bước. Nguyệt bước lên.)*

---

## PHẦN 2 – NGUYỆT: Phương pháp (~85 giây)

**[BẤM]** *(Nguyệt bấm.)*

### Slide 4 – Dữ liệu (~20 giây)

> Phương pháp của nhóm gồm ba bước. **Bước một là dữ liệu**, lấy từ ba nguồn mở: đường bờ biển của Natural Earth, gió và sóng của ERA5, dòng chảy của Copernicus Marine, trong cửa sổ 10 đến 14 tháng 10 năm 2024.
> Có nhiều ô sóng và dòng chảy bị trống, nhưng đó không phải lỗi: những ô đó là đất liền, không có biển để đo.

**[BẤM]**

### Slide 5 – Evaluator (~30 giây)
*(Chỉ vào số 8/8.)*

> **Bước hai là bộ chấm điểm cố định**, gọi là Evaluator. Mọi thuật toán đều được chấm bằng cùng một thước đo này, và nó đã qua **tám trên tám** bài kiểm thử.
> *(Chỉ thẻ đỏ.)* Luật chấm có hai mức. Tuyến **cắt qua đất liền thì bị loại ngay**.
> *(Chỉ thẻ vàng.)* Còn sóng cao hơn hai mét hay đường vòng hơn năm phần trăm thì **chỉ ghi nhận cảnh báo**, tuyến vẫn đi được và vẫn được tính điểm theo nhiên liệu.

**[BẤM]**

### Slide 6 – Thuật toán lai (~35 giây)

> **Bước ba là thuật toán lai.** Thứ nhất là Crayfish, mô phỏng tôm hùm đất: trời nóng thì vào hang, mát thì đi kiếm ăn, được thiết kế để **tìm rộng**. Thứ hai là RIME, mô phỏng băng sương hình thành, được thiết kế để **tinh chỉnh** quanh một lời giải đã tốt.
> Bản lai chia quần thể làm đôi, mỗi nửa chạy một thuật toán, và hai nhóm **liên tục chia sẻ tuyến tốt nhất** cho nhau. Mỗi lần chạy chỉ được chấm **ba trăm lần**, vì mỗi lần chấm mất khoảng mười giây.
> Với phương pháp này, kết quả như thế nào, xin mời bạn Thùy.

*(Nguyệt lùi. Thùy bước lên.)*

---

## PHẦN 3 – THÙY: Kết quả (~65 giây)

**[BẤM]** *(Thùy bấm.)*

### Slide 7 – So sánh (~35 giây)
*(Chỉ lần lượt từng cột.)*

> Đây là kết quả trung bình **năm lần chạy**, so với tuyến R01 là 59,55 tấn nhiên liệu.
> RIME tốn **nhiều hơn 1,79 tấn**, COA **nhiều hơn 0,69 tấn**. Còn Hybrid **thấp hơn 0,58 tấn**, tức 58,98 tấn, và thấp hơn R01 ở **bốn trên năm** lần chạy.
> CO₂ ước tính giảm từ 185,45 xuống **183,65 tấn**.

**[BẤM]**

### Slide 8 – Dài hơn mà đốt ít hơn (~30 giây)

> Điều thú vị là, tính trung bình năm lần chạy, tuyến Hybrid lại **dài hơn** R01 một chút: 782,2 so với 779,6 hải lý.
> Nhưng tuyến này đi qua vùng **dòng chảy thuận** mạnh hơn: dòng thuận trung bình dọc tuyến là **0,6 hải lý một giờ**, so với 0,44 của R01. Tàu chạy nhanh hơn so với đáy biển, nên tốn ít giờ máy hơn, và nhiên liệu ước tính giảm khoảng **một phần trăm**.
> Còn giới hạn và hướng phát triển, xin mời bạn Ngũ.

*(Thùy lùi. Ngũ bước lên.)*

---

## PHẦN 4 – NGŨ: Giới hạn và kết (~50 giây)

**[BẤM]** *(Ngũ bấm.)*

### Slide 9 – Giới hạn và hướng phát triển (~35 giây)

> Nhóm xin nói rõ giới hạn. Năm lần chạy chính có **một nửa quần thể khởi tạo quanh một tuyến có sẵn dựng từ R01 (TC01)**, nên kết quả hiện nay là khả năng **tinh chỉnh một tuyến có sẵn**, chưa phải công cụ tự tìm tuyến từ đầu. Khi khởi tạo hoàn toàn ngẫu nhiên, Hybrid **chưa tìm được tuyến khả thi**.
> Ngoài ra mới có một ngày khởi hành, biển êm, năm lần chạy và tàu mẫu đơn giản, nên kết quả **chỉ phục vụ nghiên cứu**, không dùng để dẫn đường thực tế.
> Hướng tiếp theo: thử nhiều ngày khởi hành, thời tiết xấu hơn, và xây dựng ứng dụng web minh họa.

**[BẤM]**

### Slide 10 – Cảm ơn (~15 giây)
*(Nói chậm, nhìn hội đồng.)*

> Đường thẳng 612 hải lý trông ngắn nhất, nhưng không đi được. **Đường ngắn nhất không phải lúc nào cũng là đường tốt nhất.**
> Nhóm em xin cảm ơn quý thầy cô đã lắng nghe, và rất mong nhận được góp ý của hội đồng.

*(Cả ba cúi chào. Đứng yên chờ câu hỏi.)*

---

## Khi vào hỏi đáp
- Ngũ nghe câu hỏi, **nhắc lại ngắn** ("Dạ, thầy hỏi về ...") và chỉ định người trả lời:
  - dữ liệu, Evaluator, thuật toán, mô hình tàu, CO₂ → **Nguyệt**;
  - số liệu, 0,20 / 0,78, độ lệch chuẩn, 1% → **Thùy**;
  - tổng quan, giới hạn, khởi tạo, web demo, giọng AI → **Ngũ**.
- Câu trả lời mẫu: file `HDSC2026_Phan_cong_thuyet_trinh_va_QA.md`.

## Mẹo tập
- Đọc thành tiếng 3 lần với đồng hồ; mỗi người tập đúng phần mình đến khi **không cần nhìn giấy**.
- Không đọc slide: slide chỉ có số, lời nói để giải thích.
- Nếu bị hội đồng cắt giờ ở 4 phút: Thùy bỏ câu CO₂ ở slide 7, Ngũ nói slide 9 chỉ câu đầu và câu "chỉ phục vụ nghiên cứu".
- Số phải nói đúng: **612 · 779,6 · 59,55 · 8/8 · 300 · 58,98 · −0,58 · 4/5 · 183,65 · 782,2 · 0,6 / 0,44 · 1%**.
