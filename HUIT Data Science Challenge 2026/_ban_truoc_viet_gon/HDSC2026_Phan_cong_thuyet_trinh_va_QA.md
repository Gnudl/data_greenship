# Phân công thuyết trình và chuẩn bị phản biện (5 phút, 12/12/2026)

Slide: `HDSC2026_DangLongNgu_Slide_ThuyetTrinh.pptx` (10 slide, ghi chú người nói ở chế độ Presenter). Phân công dưới đây là **đề xuất**, đổi người cho hợp thế mạnh giọng nói của từng bạn miễn là giữ ranh giới theo phần.

## 1. Chia phần (tổng ≈ 4 phút 20 giây, chừa thời gian cho hỏi đáp)

| Người | Slide | Nội dung | Thời gian | Trả lời hỏi đáp về |
|---|---|---|---|---|
| **Đặng Long Ngũ** (nhóm trưởng) | 1, 2, 3 (giới thiệu) và 9, 10 | Chào, bối cảnh, mục tiêu; sau đó giới hạn, hướng phát triển, cảm ơn | ~115 giây (toàn lời kể, ít số) | Tổng quan, giới hạn, hướng phát triển, G3, C1, C3, T3, T5, T6 |
| **Nguyễn Trần Như Nguyệt** | 4, 5, 6 | Phương pháp: dữ liệu, Evaluator, thuật toán lai | ~85 giây | Dữ liệu, Evaluator, thuật toán, 300 lần chấm, mô hình tàu và hệ số CO₂ (T4) |
| **Nguyễn Phương Thùy** | 7, 8 | Kết quả so sánh, vì sao dài hơn mà đốt ít hơn | ~65 giây | Câu về số liệu: T1, T2, G1, G2 |

Ngũ giới thiệu (slide 1–3) và kết (slide 9–10); Thùy chỉ còn hai slide số liệu cho nhẹ hơn. Nếu Ngũ thấy dài, Nguyệt có thể đọc thêm slide 3 (mục tiêu) làm phần dẫn vào phương pháp.

Ghi chú người nói trong file slide đã viết sẵn lời đọc từng slide; mỗi người đọc đúng các slide của mình. Slide 9 hơi dài (~85 từ): người đọc nên tập để không vượt 40 giây.

### Câu chuyển giao (nói liền mạch, không dừng)
- Ngũ → Nguyệt (cuối slide 3): "Để trả lời câu hỏi đó, bạn Nguyệt sẽ trình bày phương pháp của nhóm."
- Nguyệt → Thùy (cuối slide 6): "Với phương pháp này, kết quả như thế nào, mời bạn Thùy."
- Thùy → Ngũ (cuối slide 8): "Còn giới hạn và hướng phát triển, xin mời bạn Ngũ."
- Quy tắc: người nói xong thì lùi nửa bước, người kế tiếp bấm chuyển slide; không ai bấm thay.

## 2. Nguyên tắc trả lời hội đồng (cả ba nhớ)
1. **Trả lời đúng phần của mình, chuyển phần khác cho bạn:** "Phần này bạn Thùy phụ trách số liệu, xin phép để bạn trả lời".
2. **Nói số trước, giải thích sau.** Dẫn nguồn: "Bảng 3.4 trong báo cáo".
3. **Không nói quá.** Không dùng "chứng minh", "vượt trội", "tối ưu toàn cục". Dùng: "thăm dò", "xu hướng", "trong phạm vi thử nghiệm".
4. **Tự nhận giới hạn trước khi bị hỏi:** một ngày khởi hành, sóng êm, 5 lần chạy, tàu mẫu đơn giản, nửa quần thể khởi tạo quanh một tuyến có sẵn dựng từ R01 (TC01).
5. **Không biết thì nói không biết,** kèm hướng làm: "Nhóm chưa kiểm chứng, đây là hướng phát triển".
6. Mỗi câu trả lời tối đa 3 câu, khoảng 20–30 giây.

## 3. Kiến thức nền cần thuộc (đều có trong báo cáo)
- Đường tròn lớn: 612,40 hải lý, 76 vi phạm cứng (1 lần cắt đất + 75 điểm mẫu nằm trên đất không có dữ liệu thời tiết). Không nói "cắt đất 76 lần". R01: 779,60 hải lý, 59,55 t nhiên liệu, 185,45 t CO₂.
- Mô hình tàu: tốc độ qua nước 12 hải lý/giờ, công suất 5000 kW, SFOC 190 g/kWh, hệ số 3,114 t CO₂/t nhiên liệu. Nhiên liệu tỷ lệ với **thời gian chạy**.
- Phép tính kiểm: R01 779,6 / 12,436 ≈ 62,7 giờ → 62,7 × 0,95 t/giờ ≈ 59,55 t. Hybrid 782,15 / 12,600 ≈ 62,1 giờ → ≈ 58,98 t. Chênh khoảng 0,6 giờ (≈ 36 phút) cho 0,58 t.
- Hybrid theo từng seed: 58,310; 58,882; 58,968; 58,289; 60,428 (seed 100 cao hơn R01). Trung bình 58,98 ± 0,87.
- Quần thể 20 cá thể, 300 lần chấm. Một lần chấm trung bình 10,21 giây, 92,2% là kiểm tra đa giác đất liền.
- Một ngày khởi hành (10/10/2024), cửa sổ thời tiết 10–14/10/2024.

## 4. Câu hỏi và trả lời mẫu theo từng người

### 4.1. Đặng Long Ngũ: tổng quan, bối cảnh, ý nghĩa

**N1. R01 chọn thế nào? Sao biết nó là tuyến "ngắn nhất đi được"?**
Trả lời mẫu: R01 là tuyến tham chiếu ven biển do nhóm dựng thủ công và được Evaluator kiểm là khả thi. Trong ba tuyến thủ công của nhóm, R01 là tuyến khả thi ngắn nhất (779,6 hải lý); R03 dài 822,73 và bị gắn vi phạm mềm, R02 có 91 vi phạm cứng (1 lần cắt đất + 90 điểm thiếu thời tiết). Trong dữ liệu dự án có 7 tuyến khả thi ngắn hơn R01 (ví dụ RIME seed 9999: 766,85 hải lý), nên R01 chỉ là tuyến tham chiếu, không phải tuyến ngắn nhất.
Hỏi bồi: "Vậy có tuyến khả thi ngắn hơn không?" → Có thể có; nhóm chưa tìm kiếm cự ly ngắn nhất, mục tiêu là nhiên liệu.
Tránh nói: "R01 là tuyến ngắn nhất."

**N2. Vì sao dùng COA và RIME, không dùng thuật toán khác (GA, PSO, Dijkstra, A*)?**
Trả lời mẫu: Dijkstra, A*, Isochrone tạo nền cho định tuyến nhưng gặp khó khi ràng buộc đất liền và môi trường phi tuyến. COA và RIME có cơ chế khám phá và khai thác khác nhau; nhóm khảo sát tài liệu và chưa thấy nghiên cứu kết hợp trực tiếp hai thuật toán này cho bài toán định tuyến tàu thích ứng thời tiết. Nhóm chưa so sánh với GA, PSO hay phương pháp cổ điển; đó là hướng phát triển.
Tránh nói: "Hybrid tốt hơn mọi thuật toán khác."

**N3. Đóng góp mới của đề tài là gì?**
Trả lời mẫu: Hai điểm. Một là bộ khung đánh giá lộ trình đóng băng, tái lập theo seed (Evaluator 8/8 kiểm thử). Hai là thực nghiệm thăm dò thuật toán lai COA–RIME trên khung đó. Nhóm coi đây là bước đầu, chưa phải kết luận.

**N4. Kết quả này dùng được ngoài thực tế không?**
Trả lời mẫu: Chưa. Mô hình tàu đơn giản, một ngày khởi hành, chưa tính lực cản sóng và gió, nên kết quả chỉ phục vụ nghiên cứu, không dùng để dẫn đường thực tế. Giá trị hiện tại là khung đánh giá tái lập được.

### 4.2. Nguyễn Trần Như Nguyệt: phương pháp

**M1. Evaluator kiểm chứng thế nào? 8/8 test chứng minh được gì?**
Trả lời mẫu: 8/8 là kiểm thử bất biến trên bộ chấm đã đóng băng (`evaluator-frozen-v1`): cùng đầu vào cho cùng kết quả, luật hard/soft được áp đúng. Bộ chấm bắt đúng tuyến cắt đất (đường tròn lớn 76 vi phạm cứng, R02 91; mỗi tuyến có 1 lần cắt đất, còn lại là điểm trên đất thiếu dữ liệu thời tiết). 8/8 xác nhận bộ chấm đúng luật trên các trường hợp đại diện; nó không cho thấy mô hình tàu giống thực tế.
Hỏi bồi: "Đã so với số liệu nhiên liệu thật chưa?" → Chưa hiệu chuẩn; mô hình tàu đơn giản, nêu ở phần giới hạn.

**M2. Vì sao chỉ 300 lần chấm?**
Trả lời mẫu: Một lần chấm mất trung bình 10,21 giây, 92,2% là kiểm tra đất liền, nên ngân sách bị giới hạn. Cả ba thuật toán dùng cùng ngân sách để so sánh công bằng. Đây là thực nghiệm thăm dò; tăng số lần chấm là hướng phát triển.
Hỏi bồi: "300 lần có đủ hội tụ không?" → Chưa khẳng định hội tụ; nhóm chỉ so sánh ở ngân sách bằng nhau.

**M3. "Thích ứng thời tiết" cụ thể là gì? Sóng chưa vượt 2 m thì thích ứng cái gì?**
Trả lời mẫu: Hiện thời tiết tác động qua dòng chảy (tốc độ so với đáy = tốc độ qua nước + dòng dọc tuyến) và ngưỡng sóng 2 m. Sóng lớn nhất của các tuyến khả thi là 1,42 m, và sóng lớn nhất trong toàn bộ dữ liệu cũng chỉ 1,958 m, nên ngưỡng 2 m chưa thể kích hoạt trong kịch bản này. Gió và sóng chưa tác động lực cản trong mô hình. Nhóm ghi rõ đây là giới hạn và đề xuất thử kịch bản sóng xấu hơn.
Tránh nói: "Công cụ né được bão."

**M4. Dữ liệu từ đâu, thiếu một nửa số ô thì có sao không?**
Trả lời mẫu: Đường bờ lấy từ Natural Earth, gió và sóng từ ERA5, dòng chảy từ Copernicus Marine. Theo bảng kiểm dữ liệu (data_audit, STEP 2), sóng thiếu 49,00% số ô, dòng chảy thiếu 50,46%, gió không thiếu. Các ô thiếu là ô đất liền, không có biển để đo, nên không phải lỗi dữ liệu; báo cáo chưa ghi tỷ lệ này.

**M5. Hybrid khác COA và RIME ở chỗ nào?**
Trả lời mẫu: Quần thể chia đôi: một nửa chạy COA, một nửa chạy RIME, hai nhóm liên tục chia sẻ tuyến tốt nhất. COA mô phỏng tôm hùm đất (tránh nóng, kiếm ăn), được thiết kế để tìm rộng; RIME mô phỏng băng sương, được thiết kế để tinh chỉnh quanh lời giải tốt. Nhóm chưa làm thí nghiệm tách riêng (ablation) để chứng tỏ vai trò từng nửa.

### 4.3. Kết quả và giới hạn
Phân công: T1, T2 do **Thùy** (số liệu); T3, T5, T6 do **Ngũ** (giới hạn); T4 do **Nguyệt** (mô hình tàu).

**T1. Vì sao tuyến dài hơn lại đốt ít hơn?**
Trả lời mẫu: Nhiên liệu tỷ lệ với thời gian chạy. Hybrid dài hơn R01 2,55 hải lý (tốn thêm khoảng 0,20 t) nhưng dòng thuận trung bình dọc tuyến 0,60 so với 0,44 hải lý/giờ nên chạy nhanh hơn so với đáy, giảm khoảng 0,78 t. Ròng giảm khoảng 0,58 t, tức ≈ 1% (thời gian chạy khoảng 62,1 giờ so với 62,7 giờ).
Hỏi bồi: "0,6 và 0,44 là tốc độ tàu?" → Không, là dòng chảy thuận trung bình dọc tuyến; tốc độ tàu so với đáy là 12,6 và 12,4 hải lý/giờ.

**T2. 5 lần chạy có đủ ý nghĩa thống kê không? Độ lệch chuẩn 0,87 lớn hơn mức giảm 0,58?**
Trả lời mẫu: Không đủ để kết luận về thống kê, nhóm chỉ mô tả xu hướng: Hybrid thấp hơn R01 ở 4/5 lần, nhưng chênh lệch trung bình nhỏ hơn một độ lệch chuẩn. Muốn khẳng định cần thêm seed, thêm ngày khởi hành và kiểm định. Đó là hướng phát triển.
Tránh nói: "Kết quả có ý nghĩa thống kê."

**T3. Có một lần chạy Hybrid (seed 100: 60,43 t) cao hơn R01. Vậy thuật toán không ổn định?**
Trả lời mẫu: Đúng, 1/5 lần chạy cao hơn R01. Đó là lý do nhóm nói "4/5 lần thấp hơn", không nói "luôn thấp hơn". Với ngân sách 300 lần chấm, mức dao động giữa các seed là có thật.

**T4. Hệ số CO₂ 3,114 lấy từ đâu? CO₂ giảm có phải kết quả độc lập?**
Trả lời mẫu: 3,114 t CO₂ cho mỗi tấn HFO, ước tính tank-to-wake (xem báo cáo). CO₂ = 3,114 × nhiên liệu nên mức giảm CO₂ cùng tỷ lệ với nhiên liệu (≈ 1%), không phải kết quả độc lập. (Chốt tài liệu trích dẫn của hệ số trước khi thi, xem mục 6.)

**T5. Khởi tạo gần R01 thì thuật toán lai đóng góp gì? Khởi tạo ngẫu nhiên thì sao?**
Trả lời mẫu: Năm lần chạy chính khởi tạo một nửa quần thể quanh một tuyến có sẵn dựng từ R01 (TC01), nên kết quả cho thấy khả năng tinh chỉnh, chưa phải bằng chứng thuật toán tự tìm hành lang biển. Khi khởi tạo ngẫu nhiên hoàn toàn: Hybrid 0/2, COA 1/2, RIME 1/2 lần tìm được tuyến khả thi. Nhóm nêu rõ điểm này ở phần giới hạn.
Tránh nói: "Thuật toán tự tìm ra tuyến tốt."

**T6. Mức giảm 1% có ý nghĩa gì?**
Trả lời mẫu: Đây là ước tính mô hình cho một chuyến, một ngày khởi hành. Nhóm chưa có dữ liệu số chuyến hay giá nhiên liệu nên không quy đổi ra tiền. Nhóm không khẳng định con số này đúng ngoài mô hình.

### 4.4. Câu hỏi chung (ai cũng phải trả lời được)

**C1. Thuyết minh đăng ký ứng dụng web demo, sản phẩm đâu? (Ngũ trả lời)**
Trả lời mẫu: Kế hoạch đề tài chạy đến cuối năm 2027. Hiện nhóm ở giai đoạn thăm dò: khung đánh giá, thuật toán lai và thực nghiệm. Web demo bằng Streamlit là nội dung 4 của kế hoạch, dự kiến 09–11/2027, nên chưa làm và nhóm không ghi vào sản phẩm đã đạt.
Lưu ý: báo cáo Bảng PL.1 không có dòng web app; không nói "đã có web app". Chỉ nói đúng tiến độ.

**C2. Mỗi bạn làm phần nào trong đề tài? (cả ba tự trả lời một câu)**
Trả lời mẫu: mỗi người nói đúng một câu về phần mình đã làm thật, ví dụ "Em phụ trách ... (dữ liệu, Evaluator, thuật toán hay thực nghiệm)", rồi chuyển tiếp: "còn phần ... do bạn ... phụ trách". Đừng nói "làm chung hết".
Cần làm trước: ba bạn thống nhất bảng phân vai thật, đối chiếu với thuyết minh (nội dung 1–4) và các tag trong báo cáo.

**C3. Vì sao video dùng giọng đọc AI? (Ngũ trả lời)**
Trả lời mẫu: Nhóm dùng giọng tổng hợp để đọc đúng, đều và tiết kiệm thời gian dựng; nội dung, số liệu và kịch bản do nhóm viết và tự kiểm. Nếu Ban tổ chức yêu cầu giọng thật, nhóm có thể thu lại. (Nên hỏi BTC trước 12/12 xem có quy định không.)

### 4.5. Câu hỏi do thầy Trọng Nghĩa gửi (giám khảo có thể hỏi khác)

**G1. Tiết kiệm khoảng 1%: có đủ lớn để tin không? (Thùy)**
Trả lời mẫu: Chưa đủ để khẳng định về thống kê: độ lệch chuẩn 0,87 t lớn hơn mức giảm 0,58 t, và có 1/5 lần Hybrid cao hơn R01. Nhóm chỉ nói đây là xu hướng. Điểm giúp tin hơn là cơ chế: mức giảm đến từ dòng thuận dọc tuyến, đo được và giải thích được, chứ không chỉ là con số ngẫu nhiên. Muốn khẳng định cần thêm seed và thêm ngày khởi hành.

**G2. Hai con số +0,20 t và −0,78 t được tách bằng phép tính nào? (Thùy)**
Trả lời mẫu: Mô hình có công suất 5000 kW, SFOC 190 g/kWh nên đốt khoảng 0,95 t mỗi giờ; nhiên liệu = 0,95 × thời gian chạy, thời gian = cự ly / tốc độ so với đáy (SOG).
- Do cự ly: (782,15 − 779,60) / 12,436 × 0,95 ≈ +0,20 t.
- Do dòng chảy: 782,15 × (1/12,600 − 1/12,436) × 0,95 ≈ −0,78 t (SOG Hybrid 12,600 = 12 + 0,600; R01 12,436 = 12 + 0,436 hải lý/giờ).
- Tổng: +0,20 − 0,78 = −0,58 t (Bảng 3.4).
Hỏi bồi: "Thứ tự tách có ảnh hưởng không?" → Đổi thứ tự chỉ lệch vài phần trăm tấn (±0,01 t); hai số vẫn cho cùng kết luận.

**G3. Hai cảng mới, không có tuyến tham chiếu: trả tuyến, báo chưa tìm được hay đòi tuyến mẫu? Hôm nay trình diễn công cụ tìm tuyến hay tinh chỉnh? (Ngũ, Nguyệt hỗ trợ)**
Trả lời mẫu, nói thẳng: "Hôm nay nhóm trình bày thực nghiệm thăm dò về tinh chỉnh một tuyến có sẵn, chưa phải công cụ tìm tuyến tự động. Với khởi tạo ngẫu nhiên, Hybrid chưa tìm được tuyến khả thi (0/2). Bộ Evaluator loại tuyến cắt đất liền, nên nếu không tìm được thì kết quả đúng là 'chưa tìm được tuyến khả thi', chứ nhóm không trả một tuyến vi phạm. Hiện chưa có giao diện người dùng; nếu cần cảng mới thì phải cung cấp tuyến mẫu, đây là giới hạn và là hướng phát triển (khởi tạo thông minh hơn, thêm ngân sách chấm)."
Tránh nói: "Công cụ tự tìm được tuyến cho cảng bất kỳ." / "Hybrid tìm tuyến tốt hơn khi không có tuyến tham chiếu."
Lưu ý: nên chỉnh lời đọc slide 9 và ghi chú để nói luôn "tinh chỉnh quanh tuyến có sẵn" trước khi hội đồng hỏi.

**T7. Khởi tạo informed thực chất bắt đầu từ đâu? So với điểm xuất phát thì Hybrid cải thiện bao nhiêu? (Ngũ)**
Trả lời mẫu: Một nửa quần thể (10/20 cá thể) được tạo quanh tuyến TC01, dựng từ R01, dài 775,55 hải lý; tuyến này đã khả thi và tốn 59,34 t, tức thấp hơn R01 sẵn. So với chính điểm xuất phát, Hybrid trung bình chỉ giảm thêm khoảng 0,36 t (lần tốt nhất 58,29 t, giảm khoảng 1,05 t). Vì vậy nhóm nói kết quả mới là khả năng tinh chỉnh.
Hỏi bồi: "10 cá thể informed nằm ở nhóm nào?" → Cả 10 rơi vào nửa COA của Hybrid; nửa RIME nhận cá thể ngẫu nhiên. Nhóm ghi nhận đây là điểm có thể làm lệch so sánh và là việc cần cân bằng nếu làm thực nghiệm tiếp.
Tránh nói: "Hybrid giảm 1% so với điểm xuất phát."

**T8. Đã kiểm định thống kê chưa? (Thùy)**
Trả lời mẫu: Nhóm tính kiểm định t ghép cặp trên 5 seed: Hybrid so với R01 t = −1,49, Hybrid so với COA t = 2,13, so với RIME t = 2,00, đều chưa vượt ngưỡng 2,776 ở mức 5%. Với 5 seed, Wilcoxon cũng không thể cho p dưới 0,05 (nhỏ nhất 0,0625). Vì vậy nhóm chỉ nói xu hướng; cần thêm seed và thêm ngày khởi hành.

**T9. Báo cáo ghi kiểm thử adapter 5/5, sao mã có nhiều hàm test hơn? (Nguyệt)**
Trả lời mẫu: 5 là năm ca kiểm thử bắt buộc ban đầu (tuyến ven bờ hợp lệ, cắt đất, sát bờ, ngoài vùng dữ liệu, thiếu thời tiết). Sau đó nhóm bổ sung thêm ca phụ và kiểm thử chuẩn hóa, tổng cộng 13 hàm test. Chạy lại ngày 10/12/2026: **13/13 đạt** (11 hàm RouteAdapter + 2 hàm chuẩn hóa, 1 phút 56 giây).

## 5. Chế độ phản biện (luyện với trợ lý)
Cách chơi, một trong hai cách:
- **Bạn hỏi mình:** gõ "Câu hỏi: ... / Trả lời của em: ...". Mình đóng vai hội đồng, chỉ ra chỗ yếu, đặt câu hỏi bồi và đưa bản trả lời tốt hơn.
- **Mình hỏi bạn:** gõ "hỏi Nguyệt" (hoặc Ngũ, Thùy); mình hỏi một câu hóc búa, bạn trả lời, mình phản biện, rồi đặt câu hỏi bồi.
Mỗi lượt mình chấm: đúng số liệu không, có nói quá không, có trả lời đúng câu hỏi không, dài hay ngắn.

## 6. Việc phải chốt trước 12/12
0. Xem file `HDSC2026_Bo_cau_hoi_lam_ro_du_an.docx` (291 câu đã kiểm) và mục "Việc cần sửa" trong đó.
1. Nguồn trích dẫn của hệ số CO₂ 3,114 (báo cáo chưa ghi tài liệu).
2. Nguồn "một nửa số ô thiếu": đã chốt (data_audit STEP 2: sóng 49,00%, dòng chảy 50,46%).
3. Video còn nói "các lần chạy đều khởi tạo gần R01" (L02), "bị trừ điểm" (D08), "cắt đất 76 lần" (M02), "R01 là tuyến đi được ngắn nhất" (M03). Báo cáo và video đã nộp không sửa được: chuẩn bị đính chính miệng nếu bị hỏi.
4. Tập bấm giờ cả ba người liền mạch, mục tiêu không quá 4 phút 45 giây.
