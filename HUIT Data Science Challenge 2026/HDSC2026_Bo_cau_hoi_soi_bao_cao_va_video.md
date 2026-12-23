# Bộ câu hỏi soi báo cáo và video – HDSC 2026

Bảo vệ 13:30, 12/12/2026, Hội trường C. Soạn và kiểm ngày 10/12/2026.

- **Phần A – Báo cáo đã nộp:** 131 câu (B001–B131), đi tuần tự từ trang bìa đến phụ lục.
- **Phần B – Video giới thiệu:** 71 câu (V001–V071), đi tuần tự theo mốc thời gian.
- Mỗi câu có người trả lời, trả lời mẫu, hỏi bồi, điều tránh nói và nguồn. Câu ghi **[CHƯA CÓ NGUỒN]** là chỗ dự án không có tài liệu ghi lý do: trả lời thẳng đó là giả định của nhóm.
- Đã kiểm độc lập với báo cáo, mã và log: 162 câu đúng, 23 câu sai đã được thay bằng bản sửa trong file này, 16 câu thiếu nguồn, 1 câu không kiểm được.
- Ký hiệu nguồn: BC Dnn = dòng nn của bản trích báo cáo đã nộp; S3/S4 = thư mục `Bao_Cao_NCKH\step3`, `step4`.

## Bốn điểm cần nắm trước (từ bước kiểm)
1. **Ô sóng thay thế gần bờ (B049):** Evaluator lấy ô biển gần nhất trong 30 hải lý nhưng **chưa kiểm đường nối có cắt đất không**; ô của Cái Mép (25,26 hải lý) bị đất chắn. Nhận là giới hạn nếu bị hỏi.
2. **Số chưa truy vết (B006, B117):** theo VERIFY_numbers.md là 3,114 (hệ số CO₂), 79,55 và 1.000.000 (hệ số phạt). Số 64,97 giờ tính lại được = 779,60 / 12.
3. **Chuẩn hóa [−1, 1] (B030):** không nói "[0, 1] luôn đẩy nghiệm về một phía"; hệ số của RIME có dấu ngẫu nhiên.
4. **Video:** đường Hybrid trên bản đồ là **minh họa**; trục biểu đồ bắt đầu từ 57 t; "300 lần" là tổng; tàu mẫu trong dữ liệu là tàu hàng rời 40.000 DWT, video vẽ tàu container; ghi công nhạc lệch giữa thẻ cuối và file ghi công.

# PHẦN A – SOI BÁO CÁO ĐÃ NỘP

### Trang bìa và tên đề tài

**B001. Tên đề tài ghi "tối ưu lộ trình … nhằm giảm tiêu hao nhiên liệu". Kết quả chỉ chênh khoảng 1% và là tinh chỉnh quanh tuyến có sẵn. Tên đề tài có nói quá không? (Ngũ)**
Vị trí: BC D5 (trang bìa); đối chiếu D206
Trả lời mẫu: Không ạ. "Tối ưu lộ trình" là tên dạng bài toán, không phải khẳng định nhóm em đã tìm ra tuyến tối ưu. Hybrid ước tính trung bình 58,98 t, so với 59,55 t của tuyến tham chiếu R01, và báo cáo tự nhận đây là tinh chỉnh quanh R01. Chốt: nhóm em coi kết quả là thăm dò.
Hỏi bồi: "Vậy có tìm được nghiệm tối ưu toàn cục không?" → Không ạ. Thuật toán kiểu này không bảo đảm tìm ra nghiệm tốt nhất tuyệt đối, và với 300 lượt chấm các đường hội tụ vẫn còn đi xuống ở cuối.
Tránh nói: "Nhóm đã tìm ra lộ trình tối ưu."
Nguồn: BC D5, D205–206; 03 Q133

**B002. Bìa ghi "Crayfish–RIME", nội dung ghi "COA–RIME". Đây là một hay hai thuật toán? (Ngũ)**
Vị trí: BC D5 (bìa), D18, D25 (danh mục viết tắt)
Trả lời mẫu: Là một thuật toán ạ. COA là viết tắt tiếng Anh của thuật toán tôm hùm đất (Crayfish), RIME là thuật toán băng sương; abstract tiếng Anh dùng tên "Hybrid Crayfish–RIME". Chốt: "Crayfish–RIME" và "COA–RIME" là cùng một thuật toán lai.
Nguồn: BC D5, D18, D25; ext\abstract.txt dòng 1

**B003. Báo cáo nộp tháng 12/2026 mà dữ liệu thời tiết là tháng 10/2024. Vì sao không dùng dữ liệu gần hơn? (Nguyệt)**
Vị trí: BC D10 (bìa), D71 (phạm vi)
Trả lời mẫu: Nhóm em cần một kịch bản quá khứ có đủ gió, sóng ERA5 và dòng chảy Copernicus, để mọi thuật toán được chấm trên cùng dữ liệu cố định và chạy lại được. Tài liệu chỉ ghi ngày này nằm trong vùng dữ liệu đã tải; đây là giả định của nhóm, không có lý do khí tượng riêng. Chốt: nhóm chưa thử ngày khởi hành khác.
Tránh nói: "Ngày 10/10/2024 có thời tiết đặc biệt."
Nguồn: S2U\reports\scenario_decisions.md; S4\src\configs\scenario.yaml (departure_utc); 03 Q013 [CHƯA CÓ NGUỒN]

### Lời cam đoan

**B004. Lời cam đoan viết số liệu "đã qua kiểm toán độc lập trong nội bộ nhóm". Ai là người kiểm toán độc lập? (Ngũ)**
Vị trí: BC D12
Trả lời mẫu: Chữ "kiểm toán độc lập" nhóm em dùng chưa chuẩn. Thực chất là đối chiếu nội bộ: script dò 542 số liệu trong 99 tệp STEP 4, có công cụ AI hỗ trợ kiểm, rồi thành viên nhóm rà lại. Chốt: không có ai ngoài nhóm tham gia kiểm.
Hỏi bồi: "Nhóm có dùng AI không, sao báo cáo không khai?" → Có ạ, nhóm có nhật ký dùng AI cho mã, kiểm thử và script; thiết kế, chạy thực nghiệm và rà kết quả do nhóm làm. Báo cáo chưa có mục khai báo, nhóm xin bổ sung.
Tránh nói: "Có kiểm toán viên độc lập."
Nguồn: BC D12, D209; 04 mục C số 10; S4\work\step_4_8\ai_usage_log.md; audit_report_step4_4.md, audit_report_step4_5.md

**B005. Cam đoan "toàn bộ dữ liệu đầu vào có nguồn gốc rõ ràng", nhưng tài liệu tham khảo không có mục nào cho ERA5, Copernicus hay Natural Earth. Nguồn nằm ở đâu? (Nguyệt)**
Vị trí: BC D12; D221–237 (TLTK)
Trả lời mẫu: Nguồn nằm trong sổ đăng ký nguồn dữ liệu của nhóm: ERA5 (giấy phép CC-BY-4.0), Copernicus Marine (giấy phép Copernicus Marine) và Natural Earth 5.1.1 (phạm vi công cộng). Báo cáo bỏ sót ba mục này ở phần tài liệu tham khảo. Chốt: đây là lỗi trình bày, nhóm em sẽ bổ sung.
Nguồn: S2U\data\source_register.csv; 03 Q044, Q260; 04 mục C số 27

**B006. Cam đoan "mọi số liệu được trích xuất từ nhật ký chạy". Có con số nào trong báo cáo không có log đi kèm không? (Thùy)**
Vị trí: BC D12; D209
Trả lời mẫu: Có ba số ạ: hệ số CO₂ 3,114, thời gian bộ test 79,55 s và hằng số phạt 1.000.000. Hai số có trong báo cáo là 3,114 và 1.000.000, đều là tham số đặt sẵn chứ không phải kết quả đo. Số 64,97 giờ thì tính lại được bằng 779,60 NM chia 12 kn. Chốt: các số kết quả như nhiên liệu, cự ly đều có log.
Hỏi bồi: "542 số trên 99 tệp có gồm bản Word nộp không?" → Không ạ, phạm vi chỉ là các tệp kết quả của STEP 4.
Tránh nói: "Mọi con số đều có log."
Nguồn: S4\work\step_4_8\review_notes\VERIFY_numbers.md (bảng 3 số); S4\output\step_4_2\02_Evaluator_Frozen\unit_test_report.md dòng 14, 25; S4\src\adapter\route_adapter.py dòng 47 (PENALTY_BASE); ship.json; BC D110, D132; 04 mục C số 37

### Danh mục các từ viết tắt

**B007. Danh mục viết tắt thiếu WGS84, EPSG:4326, CMEMS, ECMWF, NSGA-III, USV, AIS… WGS84 – EPSG:4326 nghĩa là gì? (Nguyệt)**
Vị trí: BC D15–28 (danh mục); D97 (dùng WGS84 – EPSG:4326)
Trả lời mẫu: WGS84 là hệ tọa độ chuẩn toàn cầu, cũng là hệ GPS dùng; EPSG:4326 là mã số của hệ đó trong danh mục chuẩn. Nói đơn giản, mọi tọa độ trong đề tài là kinh độ, vĩ độ tính bằng độ, như trên Google Maps. Chốt: danh mục còn thiếu vài chữ viết tắt, nhóm em xin bổ sung.
Nguồn: BC D97; S4\src\configs\scenario.yaml (crs: WGS84, epsg 4326)

**B008. NM và kn đổi ra đơn vị quen thuộc là bao nhiêu? Tuyến R01 dài bao nhiêu km? (Nguyệt)**
Vị trí: BC D24, D28; Bảng 2.2 (D123)
Trả lời mẫu: 1 hải lý là 1,852 km, 1 knot là 1 hải lý mỗi giờ, nên 12 kn khoảng 22,2 km/h. Tuyến R01 dài 779,60 NM, tức khoảng 1.444 km. Chốt: Hybrid trung bình dài khoảng 1.449 km, gần bằng R01.
Nguồn: BC D24, D123, D186; 03 Q005

**B009. "Chiều cao sóng có nghĩa Hs" là gì? Hs = 2 m có phải mọi con sóng cao 2 m? (Nguyệt)**
Vị trí: BC D23; D73
Trả lời mẫu: Không ạ. Hs là đại lượng thống kê cho cả vùng biển, xấp xỉ trung bình của một phần ba số con sóng cao nhất, không phải độ cao từng con sóng. Định nghĩa này nhóm em lấy theo kiến thức chung, chưa có tài liệu trích dẫn. Chốt: trong dữ liệu 10–14/10/2024, Hs lớn nhất toàn vùng là 1,958 m.
Hỏi bồi: "Sóng lẻ có thể cao hơn Hs không?" → Có thể ạ, nhưng mô hình của nhóm không xét sóng lẻ.
Nguồn: BC D23; S2U\outputs\data_audit.csv (swh max 1,9583); định nghĩa Hs theo kiến thức chung [CHƯA CÓ NGUỒN]

**B010. "1 FE" có phải là một vòng lặp của thuật toán? 300 FE tương ứng bao nhiêu thế hệ? (Nguyệt)**
Vị trí: BC D21; D166
Trả lời mẫu: Không ạ, 1 FE là một lần bộ chấm chấm một tuyến. Với quần thể 20 cá thể, 300 FE gồm 20 lượt chấm khởi tạo cộng 14 thế hệ, mỗi thế hệ 20 lượt. Chốt: mọi lượt chấm, kể cả khởi tạo, đều được đếm.
Khác câu M2 (M2 hỏi vì sao chọn 300).
Nguồn: BC D138, D166; 03 Q097, Q133; S4\src\algorithms\common.py

**B011. SFOC 190 g/kWh và công suất 5000 kW nghĩa là tàu đốt bao nhiêu dầu mỗi giờ? (Nguyệt)**
Vị trí: BC D27; Bảng 2.1 (D112)
Trả lời mẫu: Khoảng 0,95 tấn mỗi giờ ạ, vì 5000 kW nhân 190 g/kWh ra 950.000 g/h. Công suất và SFOC cố định nên nhiên liệu cả chuyến bằng 0,95 nhân số giờ chạy. Chốt: R01 chạy 62,69 giờ nên tốn 59,55 t.
Nguồn: BC D112, D123; S4\src\configs\ship.json (fuel_model); 03 Q053, Q054

### Phần I – 1. Giới thiệu đề tài

**B012. Báo cáo nói "tuyến ngắn nhất về hình học chưa chắc ít nhiên liệu nhất". Trong dữ liệu của nhóm có ví dụ cụ thể không? (Thùy)**
Vị trí: BC D53
Trả lời mẫu: Có ạ. Đường tròn lớn ngắn nhất, 612,40 NM, nhưng cắt đất nên không đi được; còn Hybrid trung bình dài hơn R01 2,55 NM mà ít hơn 0,58 t nhiên liệu. Tuy vậy cự ly vẫn quyết định phần lớn, tương quan cự ly với nhiên liệu là r = 0,977. Chốt: tuyến ngắn thường ít tốn hơn, nhưng không phải luôn luôn.
Tránh nói: "Tuyến ngắn luôn tốn hơn."
Nguồn: BC D122, D180, D186; S4 driver_metrics.json (r = 0,977); 04 mục A Q157

### Phần I – 2. Lý do chọn đề tài

**B013. Báo cáo viết "COA tìm kiếm diện rộng tốt nhưng chưa đi sâu vào chi tiết". Nhưng Bảng 3.1 cho thấy COA đạt 4,10e-16 trên Sphere, tức đi rất sâu. Hai chỗ có mâu thuẫn không? (Nguyệt)**
Vị trí: BC D55; Bảng 3.1 (D148–153)
Trả lời mẫu: Có chỗ nói chưa chặt ạ. Câu ở D55 là định hướng thiết kế, không có trích dẫn hay thí nghiệm riêng. COA hội tụ rất sâu trên Sphere và Rastrigin, nhưng có thể do nó hay kéo về gốc tọa độ, đúng chỗ hai hàm này có cực tiểu. Chốt: phân vai "COA tìm rộng, RIME tinh chỉnh" chỉ là giả thuyết thiết kế.
Tránh nói: "COA chỉ giỏi tìm rộng."
Nguồn: BC D55, D145–153; 03 Q112, Q252

**B014. "RIME dễ bị ảnh hưởng bởi giới hạn vùng tìm kiếm" dựa vào đâu? (Nguyệt)**
Vị trí: BC D55
Trả lời mẫu: Dựa vào thực nghiệm của nhóm em ở Bảng 3.5. Trên tọa độ thô, RIME chỉ 4/5 seed có tuyến khả thi, nhiên liệu 66,11 t; sau chuẩn hóa về [−1, 1] thì 5/5 seed, còn 61,34 t. Chốt: bước nhảy của RIME tính theo biên, kinh độ cỡ 105 nên nhảy rất xa và hay bị kẹp vào biên.
Nguồn: BC D188–193; 03 Q086 (giải thích cơ chế từ mã rime.py)

**B015. Báo cáo nói Dijkstra, A* hạn chế khi đường đi cắt qua đất liền. Nhưng A* trên lưới vẫn tránh đất được. Nhóm có chạy thử để so sánh không? (Ngũ)**
Vị trí: BC D55
Trả lời mẫu: Chưa chạy thử ạ. Câu đó tóm ý của tổng quan [1]; nhóm em đồng ý A* trên lưới vẫn tránh được đất, cái khó là chi phí đổi theo giờ vì thời tiết thay đổi. Nhận định này chưa có số liệu đối chứng của nhóm. Chốt: nhóm không khẳng định thuật toán của mình tốt hơn A*, đây là đối chứng cần làm.
Tránh nói: "A* không làm được bài toán này."
Nguồn: BC D55, D57; 03 Q011 [CHƯA CÓ NGUỒN]

### Phần I – 3. Tổng quan tài liệu

**B016. [8] và [9] là các bản cải tiến của COA và RIME. Nhóm có dùng cải tiến nào trong hai bài đó không? (Nguyệt)**
Vị trí: BC D57; D228–229
Trả lời mẫu: Không ạ. Nhóm em cài COA và RIME theo bài gốc [6], [7], chỉ thêm chọn lọc tham lam (giữ nghiệm mới nếu tốt hơn), kẹp biên và chia quần thể trong Hybrid. Chốt: [8], [9] chỉ để cho thấy hai thuật toán đã được cải tiến cho bài toán tìm đường.
Nguồn: BC D57, D228–229; 03 Q028; S4\src\algorithms\coa.py, rime.py

**B017. "Chưa thấy nghiên cứu lai COA–RIME cho định tuyến tàu": nhóm tra ở cơ sở dữ liệu nào, từ khóa gì? (Ngũ)**
Vị trí: BC D55, D58
Trả lời mẫu: Nhóm em chỉ khẳng định trong phạm vi 17 tài liệu đã khảo sát. Nhóm chưa lưu hồ sơ tra cứu gồm cơ sở dữ liệu, từ khóa và ngày tra, nên không nói là trên thế giới chưa có. Chốt: nhóm sẽ bổ sung hồ sơ tra cứu.
Tránh nói: "Thế giới chưa ai làm."
Nguồn: BC D55, D58, D208; 03 Q029 [CHƯA CÓ NGUỒN]

**B018. Tài liệu [10] nói về luồng Hải Phòng. Nhóm có dùng số liệu hay phương pháp của [10]–[17] không? (Ngũ)**
Vị trí: BC D58; D230–237
Trả lời mẫu: Không dùng trực tiếp số liệu ạ. Các tài liệu trong nước giúp nhóm em định vị đề tài: chọn tuyến, tiêu hao nhiên liệu, ràng buộc thời gian. Chốt: trong các tài liệu đã khảo sát, chưa thấy bài nào tìm tuyến Hải Phòng – Cái Mép bằng thuật toán tìm kiếm kiểu này.
Nguồn: BC D58; 03 Q031

**B019. [3] dùng NSGA-III đa mục tiêu. Vì sao nhóm chỉ tối ưu một mục tiêu là nhiên liệu? (Nguyệt)**
Vị trí: BC D57; D116
Trả lời mẫu: Vì trong mô hình hiện tại công suất cố định, nên thời gian, nhiên liệu và CO₂ tỷ lệ thuận với nhau. Giảm một cái là giảm cả ba; an toàn thì xử lý bằng ràng buộc. Chốt: đây là lập luận của nhóm em, bài toán nhiều mục tiêu chỉ có ý nghĩa khi thêm tốc độ thay đổi hoặc rủi ro sóng.
Nguồn: BC D112, D116; S4\src\configs\ship.json; 03 Q233 (suy luận)

### Phần I – 4. Mục tiêu nghiên cứu

**B020. Báo cáo gắn nhãn RQ1, RQ2, RQ3 nhưng không viết thành câu hỏi. Ba câu hỏi nghiên cứu cụ thể là gì? (Ngũ)**
Vị trí: BC D63–66 (4.2)
Trả lời mẫu: RQ1 là xây dữ liệu, cách biểu diễn tuyến bằng các điểm đổi hướng và bộ chấm cố định cho tuyến Hải Phòng – Cái Mép. RQ2 là cài, kiểm COA, RIME trên hàm thử và thiết kế Hybrid dùng chung số lượt chấm. Chốt: RQ3 là so sánh thăm dò Hybrid, COA, RIME và R01 về khả thi, cự ly, thời gian, nhiên liệu, CO₂.
Hỏi bồi: "RQ3 có xét rủi ro sóng không?" → Không ạ, RQ3 trong báo cáo không có rủi ro sóng; sóng chỉ là ràng buộc mềm, được ghi nhận chứ không tính điểm.
Tránh nói: phát biểu RQ theo Paper_Scope (lệch đánh số với báo cáo).
Nguồn: BC D63–66; 04 mục B Q017, Q018

**B021. Mục tiêu tổng quát nói "đặc điểm vận hành cơ bản của tàu". Cụ thể là đặc điểm nào? (Nguyệt)**
Vị trí: BC D61
Trả lời mẫu: Chỉ ba thông số cố định ạ: tốc độ 12 kn, công suất 5000 kW và SFOC, tức lượng dầu đốt cho mỗi kWh, là 190 g/kWh. Trọng tải 40.000 DWT chỉ là nhãn mô tả, không vào công thức. Chốt: mô hình chưa có giảm tốc do sóng gió.
Nguồn: BC D72, D111–112; S4\src\configs\ship.json (deadweight "not used directly"); 03 Q019, Q051

### Phần I – 5. Đối tượng và phạm vi nghiên cứu

**B022. Vì sao chọn tuyến Hải Phòng – Cái Mép? (Ngũ)**
Vị trí: BC D69, D71
Trả lời mẫu: Vì đây là tuyến ven biển Bắc – Nam nối hai cụm cảng lớn, và đường thẳng nối hai đầu cắt qua đất liền, hợp để kiểm khả năng tìm tuyến khả thi có ràng buộc. Nhóm em không có số liệu lưu lượng tàu hay so sánh với tuyến khác. Chốt: đây là lựa chọn của nhóm, chưa kiểm tính đại diện.
Tránh nói: "Đây là tuyến đông tàu nhất."
Nguồn: BC D55, D69–71; 03 Q006 [CHƯA CÓ NGUỒN]

**B023. Điểm đầu, điểm cuối có phải cầu cảng thật không? (Nguyệt)**
Vị trí: BC D71 (kịch bản), Bảng 2.1 (D109)
Trả lời mẫu: Không ạ. Đó là hai điểm tiếp cận ngoài khơi do nhóm em đặt, gắn nhãn giả định mô hình và đã kiểm không nằm trên đất. Chốt: đoạn trong luồng vào cảng không được mô phỏng.
Nguồn: S4\src\configs\scenario.yaml dòng 13–22; S2U\outputs\land_port_check.json; 03 Q007

**B024. Hành trình chỉ khoảng 62,7 giờ, sao cần cửa sổ dữ liệu 5 ngày 10–14/10? (Nguyệt)**
Vị trí: BC D71
Trả lời mẫu: Để tuyến dài hơn vẫn có dữ liệu ạ. Gió và sóng có đến 23:00 ngày 14/10; tàu đến sau mốc đó thì tuyến bị lỗi cứng. R01 đến nơi còn dư khoảng 56,3 giờ, nhưng trong Pilot có tuyến COA dài 1505 NM cần 125,89 giờ, vượt cửa sổ. Chốt: cửa sổ 5 ngày để chứa cả các tuyến đi vòng xa.
Hỏi bồi: "Dòng chảy có đến 14/10 23:00 không?" → Không ạ, dòng chảy là trung bình ngày, mốc cuối là 00:00 ngày 14/10. Sau mốc đó mô hình coi như không có dòng, không báo lỗi.
Nguồn: S3\outputs\step3_part_a_results.json (eta_check: buffer 56,31 h); scenario.yaml (coverage); 03 Q050, Q123

**B025. Vì sao tốc độ 12 kn, công suất 5000 kW, SFOC 190 g/kWh? Lấy theo tàu nào? (Nguyệt)**
Vị trí: BC D72; Bảng 2.1 (D111–112)
Trả lời mẫu: Không theo tàu thực nào ạ. Đây là thông số cho một tàu hàng rời cỡ 40.000 DWT, cấu hình ghi rõ công suất không phải của tàu cụ thể. Đây là giả định của nhóm, chưa hiệu chuẩn và chưa khảo sát độ nhạy. Chốt: mục đích là có một mô hình đơn giản để thử thuật toán.
Hỏi bồi: "Đổi thông số thì kết luận có đổi không?" → Nhân công suất hay SFOC lên thì mọi tuyến đổi cùng tỉ lệ nên thứ hạng giữ nguyên; đổi tốc độ thì phần đóng góp của dòng chảy sẽ khác. Nhóm chưa chạy thử độ nhạy.
Tránh nói: "Đây là thông số tàu thật."
Nguồn: S4\src\configs\ship.json (provenance "model assumption for STEP 2"); 03 Q060, Q167 [CHƯA CÓ NGUỒN]

**B026. Mô hình chưa có giảm tốc do sóng gió. Vậy tải dữ liệu gió để làm gì? (Nguyệt)**
Vị trí: BC D72
Trả lời mẫu: Hiện gió chỉ dùng để kiểm dữ liệu: điểm nào thiếu gió hoặc sóng thì tuyến bị lỗi cứng. Gió chưa vào công thức nhiên liệu, và gió ERA5 không thiếu ô nào nên thực tế ràng buộc này không loại tuyến nào. Chốt: dữ liệu gió để sẵn cho lúc thêm mô hình lực cản gió.
Nguồn: BC D72; scenario.yaml (required_variables wind); data_audit.csv; 03 Q042

**B027. Ngưỡng Hs 2,0 m lấy theo tiêu chuẩn nào? (Nguyệt)**
Vị trí: BC D73; Bảng 2.1 (D114)
Trả lời mẫu: Không theo tiêu chuẩn nào ạ. Cấu hình và hướng dẫn STEP 4 đều ghi đây là ngưỡng thử nghiệm giả định; đây là giả định của nhóm, chưa khảo sát độ nhạy. Chốt: ngưỡng thật phụ thuộc loại tàu và điều kiện khai thác.
Khác câu M3 (M3 hỏi vì sao gọi là thích ứng khi sóng không vượt 2 m).
Nguồn: scenario.yaml (threshold_status: group_assumption_for_step2_demo); HD4 STEP 4.2 bước 3; BC D73 [CHƯA CÓ NGUỒN]

### Phần I – 6. Phương pháp nghiên cứu

**B028. Báo cáo ghi "tổng hợp 17 bài báo", nhưng [13] là kỷ yếu và [14] là luận án tiến sĩ. Con số này đúng không? (Ngũ)**
Vị trí: BC D75
Trả lời mẫu: Con số 17 đúng, nhưng chữ "bài báo" chưa chính xác ạ. Đó là 17 tài liệu, gồm 9 quốc tế và 8 trong nước, có cả kỷ yếu và luận án. Chốt: nhóm em xin sửa thành "17 tài liệu".
Nguồn: BC D75, D221–237; 03 Q026

**B029. Vì sao biểu diễn tuyến bằng đúng 5 waypoint (D = 10)? R01 có 9 điểm trung gian mà. (Nguyệt)**
Vị trí: BC D76; D132
Trả lời mẫu: Hướng dẫn STEP 4 quy định 5 điểm đổi hướng, tức 10 biến cần tìm; tài liệu không ghi lý do, nhóm em hiểu là để hợp với ngân sách 300 lượt chấm. Ca thử cho thấy tuyến 5 điểm vẫn khả thi, nhưng vùng khả thi khá hẹp. Chốt: đây là giả định theo hướng dẫn, nhóm chưa khảo sát độ nhạy với số điểm khác.
Hỏi bồi: "Cấu hình kịch bản lại ghi 2 waypoint?" → Đó là cấu hình STEP 2 cho bản thử ban đầu ạ; bộ chuyển đổi ở STEP 4 dùng 5 điểm.
Nguồn: HD4 STEP 4.3 bước 1 và bước 5; test_cases_report.md (TC01, TC06); scenario.yaml (intermediate_waypoint_count: 2); 03 Q085 [CHƯA CÓ NGUỒN]

**B030. Vì sao chuẩn hóa về [−1, 1] mà không phải [0, 1]? (Nguyệt)**
Vị trí: BC D76; D132
Trả lời mẫu: Lý do chính là thang đo ạ. Trên tọa độ thô, kinh độ cỡ 105 nên bước băng mềm của RIME nhảy rất xa và cá thể hầu như bị kẹp vào biên. Khoảng [−1, 1] đối xứng quanh 0 nên rải được cá thể về cả hai phía nghiệm tốt nhất. Chốt: đây là suy luận từ mã, nhóm em chưa chạy so sánh với [0, 1].
Tránh nói: "[−1, 1] là chuẩn bắt buộc." / "Với [0, 1] nghiệm luôn bị đẩy về một phía."
Nguồn: BC D132, D188–193; S4\src\algorithms\rime.py dòng 22 (soft_rime_search), dòng 68 (R); route_adapter.py dòng 141–170; 03 Q086 (so sánh với [0, 1]: [CHƯA CÓ NGUỒN])

**B031. "Bộ đếm FE thống nhất CountedObjective" có đếm cả lượt khởi tạo không? Lỡ thuật toán gọi chấm thêm ở đâu đó thì sao? (Nguyệt)**
Vị trí: BC D76; D138
Trả lời mẫu: Có ạ. Mọi lượt chấm, kể cả 20 lượt khởi tạo, đều đi qua cùng một lớp đếm; đủ ngân sách thì lớp này ngừng chấm và trả về giá trị tốt nhất. Log Pilot có đúng 180 dòng, bằng 3 thuật toán nhân 60 lượt. Chốt: thuật toán không thể chấm thêm ngoài ngân sách.
Nguồn: BC D138, D157; S4\src\algorithms\common.py; HD4 STEP 4.4 bước 4; 03 Q102

**B032. pytest, kiểm chứng tái lập theo seed là gì? Người ngoài ngành hiểu thế nào? (Nguyệt)**
Vị trí: BC D77
Trả lời mẫu: pytest là công cụ chạy kiểm thử tự động: cho đầu vào biết trước rồi kiểm đầu ra có đúng không. Seed là con số khởi đầu của bộ sinh ngẫu nhiên, cùng seed thì chạy lại ra cùng kết quả. Chốt: dự án đạt 8/8 test cho bộ chấm, 3/3 cho Pilot và 13/13 cho bộ chuyển đổi khi chạy lại ngày 10/12/2026.
Nguồn: BC D86–88; unit_test_report.md; test_hybrid_pilot.py; thông tin mới 10/12/2026 (pytest 13/13)

### Phần I – 7. Ý nghĩa khoa học và thực tiễn

**B033. Báo cáo nói khung đánh giá có "tính tái lập cao". Đã chạy lại bao nhiêu lượt để khẳng định? (Thùy)**
Vị trí: BC D79
Trả lời mẫu: Mới chạy lại một lượt đại diện ạ. Lượt Hybrid seed 42 cho ra trùng 300/300 tuyến được chấm, nghiệm tốt nhất 60,9993 t. Về thiết kế thì có seed cố định, bộ chấm cho cùng kết quả với cùng đầu vào và có test tái lập. Chốt: 21 lượt chính chưa chạy lại vì cần khoảng 22 giờ máy.
Tránh nói: "Đã kiểm tái lập toàn bộ."
Nguồn: S4\work\step_4_5\raw_logs\repro\repro_comparison.json; 03 Q164, Q256; 04 mục C số 16

**B034. "Thuật toán tận dụng dòng chảy thuận": thuật toán có biết dòng chảy ở đâu không? (Thùy)**
Vị trí: BC D79; D180
Trả lời mẫu: Không trực tiếp ạ. Thuật toán chỉ thấy một con số là nhiên liệu; bộ chấm tính con số đó có xét dòng chảy dọc tuyến, nên tuyến được dòng thuận đi nhanh hơn, tốn ít hơn và được giữ lại. Chốt: theo phân rã ước lượng, phần chênh của Hybrid so với R01 chủ yếu gắn với dòng chảy dọc tuyến.
Tránh nói: "Thuật toán nhận diện được dòng hải lưu."
Nguồn: BC D79, D180; evaluator.py dòng 256–284; 04 mục C số 12

**B035. "Giúp người dùng so sánh các phương án tuyến": người dùng là ai, nhóm đã hỏi họ chưa? (Ngũ)**
Vị trí: BC D80
Trả lời mẫu: Nhóm em chưa hỏi người dùng nào, như hãng tàu hay điều độ cảng; báo cáo giới hạn mục đích là học tập, nghiên cứu. Hiện chỉ có mã nghiên cứu, mỗi lượt chạy 45–81 phút và cần tuyến tham chiếu để khởi tạo. Chốt: đây chưa phải công cụ vận hành.
Nguồn: BC D80; 03 Q228; summary_stats.csv (2683,7–4852,2 s)

### Phần I – 8. Kế hoạch thực hiện (Bảng 1.1)

**B036. Bảng 1.1 cho thấy mọi việc kỹ thuật làm xong trong tháng 11/2026. Một tháng làm hết được sao? (Ngũ)**
Vị trí: BC D84–90 (Bảng 1.1)
Trả lời mẫu: Không phải một tháng ạ. Dữ liệu và bộ chấm ban đầu làm từ tháng 10, chọn kịch bản ngày 24/10; phần chạy hàm thử COA, RIME xong 19/11. Bảng 1.1 chỉ ghi các bước đóng gói STEP 4, có 43 commit từ 23 đến 28/11. Chốt: nhóm có dùng trợ lý AI cho mã và kiểm thử, có nhật ký sử dụng.
Nguồn: BC D84–90; scenario.yaml (decision_date 2026-10-24); S3\README.md; git log S4; 03 Q177–Q182

**B037. Cột "Kết quả" ghi "01_Paper_Scope.docx, PASS". PASS ở đây nghĩa là gì, ai chấm? (Ngũ)**
Vị trí: BC D85–89
Trả lời mẫu: PASS là nhóm em tự đánh dấu bước đó đạt điều kiện hoàn thành trong hướng dẫn của đề tài, không phải đánh giá bên ngoài. Bước nào có kiểm thử thì PASS đi kèm số test đạt, như 8/8, 3/3. Chốt: Paper_Scope là tài liệu khóa phạm vi và ba câu hỏi nghiên cứu, còn PASS do nhóm tự chấm.
Tránh nói: "Được hội đồng duyệt PASS."
Nguồn: BC D85–89; HD4 (mục "Điều kiện hoàn thành" từng STEP) [CHƯA CÓ NGUỒN]

**B038. Bảng 1.1 không nhắc bài abstract gửi hội nghị. Nhóm đã gửi chưa? (Ngũ)**
Vị trí: BC D84–90; Phụ lục 1.1 (D240–241)
Trả lời mẫu: Đã nộp ạ, abstract tiếng Anh gửi hội nghị iCDID. Lúc nộp hồ sơ thi ngày 06/12 abstract chưa nộp nên báo cáo không ghi. Chốt: chưa có kết quả chấp nhận, nên nhóm em không tính là công bố.
Tránh nói: "Nhóm đã có bài báo."
Nguồn: thông tin mới 10/12/2026; ext\abstract.txt; BC D241

### Phần I – 9. Kết cấu báo cáo

**B039. Báo cáo dùng "STEP 3, STEP 4.4, STEP 4.5" mà không giải thích. Đó là gì? (Ngũ)**
Vị trí: BC D93
Trả lời mẫu: Đó là các bước làm việc nội bộ của nhóm em. STEP 2 là dữ liệu và bộ chấm ban đầu, STEP 3 là cài COA, RIME và chạy hàm thử, STEP 4 là đóng băng bộ chấm, làm Hybrid, chạy 21 lượt và phân tích. Chốt: khi sửa báo cáo, nhóm sẽ gọi theo tên chương mục thay vì mã bước.
Nguồn: S4\README.md; STATUS.md; 03 Q177

### Chương 1 – 1.1 Bài toán tối ưu lộ trình

**B040. Báo cáo nói khoảng cách lấy mẫu là một "ràng buộc cứng". Lấy mẫu là gì mà lại thành ràng buộc? (Nguyệt)**
Vị trí: BC D97
Trả lời mẫu: Mỗi đoạn giữa hai điểm đổi hướng được chia thành các khúc tối đa 5 NM; tại mỗi điểm chia, mô hình tra thời tiết và tính tốc độ. Nếu khoảng chia vượt mức hoặc có đoạn gần bằng 0 (dưới 0,01 NM) thì bộ chấm báo lỗi cứng. Chốt: đây là ràng buộc kỹ thuật để tính đúng, không phải luật hàng hải.
Nguồn: BC D97, D114; scenario.yaml (maximum_spacing_nm 5.0, near_zero_segment_nm 0.01); constraints.py; 03 Q047, Q066

**B041. "Trường gió (u, v), dòng chảy (u, v)": u và v là gì? (Nguyệt)**
Vị trí: BC D97
Trả lời mẫu: u là thành phần theo hướng Đông – Tây, v theo hướng Bắc – Nam, đơn vị m/s. Gió lấy ở độ cao 10 m, dòng chảy ở lớp nước mặt. Chốt: ghép hai thành phần lại sẽ ra hướng và độ lớn.
Nguồn: BC D97; S2U\data\source_register.csv; scenario.yaml (required_units); 03 Q035, Q045

### Chương 1 – 1.2 Thuật toán COA, RIME và định hướng lai

**B042. COA có "biến nhiệt độ" từ 20 đến 35 và ngưỡng 30. Nhiệt độ trong thuật toán là gì, sao lại là 30? (Nguyệt)**
Vị trí: BC D99
Trả lời mẫu: Đó không phải nhiệt độ thật mà là một số ngẫu nhiên mô phỏng môi trường sống của tôm hùm đất, dùng để chọn hành vi. Trên 30 thì cá thể "tránh nóng" hoặc "tranh hang", từ 30 trở xuống thì "kiếm ăn" quanh nghiệm tốt nhất. Chốt: khoảng 20–35 và ngưỡng 30 lấy theo bài gốc [6], nhóm em không chỉnh.
Nguồn: BC D99; S4\src\algorithms\coa.py; 03 Q095

**B043. "Băng mềm" và "băng cứng" của RIME hiểu đơn giản thế nào? (Nguyệt)**
Vị trí: BC D100
Trả lời mẫu: Băng mềm là đặt lại mỗi cá thể quanh nghiệm tốt nhất với biên độ nhỏ dần, giống tìm quanh một điểm tốt rồi thu hẹp. Băng cứng là cá thể càng kém càng dễ bị chép một số tọa độ từ nghiệm tốt nhất. Chốt: sau mỗi bước chỉ giữ vị trí mới nếu nó tốt hơn.
Nguồn: BC D100; S4\src\algorithms\rime.py; 03 Q096

**B044. Báo cáo nói COA "duy trì đa dạng quần thể". Nhóm có đo độ đa dạng không? (Nguyệt)**
Vị trí: BC D101
Trả lời mẫu: Chưa đo bằng chỉ số chuẩn ạ. Chỉ có một chỉ báo thô là số tuyến khả thi khác nhau được chấm trong một lượt: Hybrid 34,4, COA 24,8, RIME 22,8, trung bình 5 seed. Chốt: đây là quan sát, chưa đủ để khẳng định vai trò của COA.
Khác câu M5 (M5 hỏi cấu trúc Hybrid và ablation).
Nguồn: S4 summary_table.md; 03 Q135; 04 mục C số 18

**B045. Chương 1 không có công thức toán nào cho COA, RIME hay nhiên liệu. Cơ sở lý thuyết có thiếu không? (Nguyệt)**
Vị trí: BC D95–103 (Chương 1)
Trả lời mẫu: Đúng là báo cáo chỉ mô tả bằng lời ạ. Công thức nằm trong mã và cấu hình, ví dụ nhiên liệu bằng công suất nhân SFOC nhân thời gian chạy, còn CO₂ bằng 3,114 nhân nhiên liệu. Chốt: nhóm em có thể trình bày nhanh trên giấy nếu hội đồng cần.
Nguồn: S4\src\configs\ship.json (fuel_model); coa.py; rime.py; 03 Q053, Q097

**B046. Mã COA, RIME của nhóm có giống mã gốc của tác giả không? (Nguyệt)**
Vị trí: BC D99–100
Trả lời mẫu: Không giống hoàn toàn, đây là bản điều chỉnh ạ. Ví dụ COA gốc lấy trung bình của nghiệm tốt nhất và nghiệm toàn cục làm "hang", bản của nhóm dùng chính nghiệm tốt nhất; RIME gốc có hệ số chu kỳ và cách chuẩn hóa khác. Chốt: ảnh hưởng của các khác biệt chưa được kiểm, nên kết luận chỉ đúng cho cài đặt này.
Tránh nói: "Cài đặt đúng nguyên bản."
Nguồn: 04 mục B Q240; S3\data\raw\COA\COA.m dòng 44–68, 86; RIME.m dòng 62–76; coa.py; rime.py

### Chương 2 – 2.1 Dữ liệu và bộ đánh giá đóng băng

**B047. Vì sao dùng ERA5 cho gió sóng, Copernicus cho dòng chảy, Natural Earth cho đường bờ, mà không dùng nguồn khác? (Nguyệt)**
Vị trí: BC D106; D142
Trả lời mẫu: Vì cả ba đều công khai, miễn phí, giấy phép rõ và phủ được vùng biển Việt Nam. Gió có độ phân giải 0,25° theo giờ, sóng 0,5° theo giờ, dòng chảy là trung bình ngày. Chốt: nhóm em chưa so với nguồn khác như dữ liệu dự báo hay hải đồ điện tử, nên không có lý do so sánh được ghi lại.
Nguồn: S2U\data\source_register.csv; data_audit.csv; 03 Q035–Q037 (lý do so với nguồn khác: [CHƯA CÓ NGUỒN])

**B048. Ba bộ dữ liệu có độ phân giải khác nhau. Nhóm có nội suy về một lưới chung không? (Nguyệt)**
Vị trí: BC D106; đối chiếu D131 ("tra cứu và nội suy")
Trả lời mẫu: Không nội suy ạ. Tại mỗi điểm và thời điểm tàu đến, mỗi biến lấy theo ô lưới gần nhất trên lưới riêng của nó. Chốt: chữ "nội suy" ở mục 2.3 là chưa đúng, nhóm em xin sửa thành "tra ô gần nhất".
Hỏi bồi: "Tra ô gần nhất ảnh hưởng gì?" → Giá trị nhảy bậc theo ô và theo mốc giờ, nhất là dòng chảy theo ngày, nên có thể tạo sai khác nhỏ giữa các tuyến gần nhau.
Nguồn: S4\src\evaluator\weather.py dòng 120–126; BC D131, D208; 04 mục C số 13

**B049. Ô sóng gần bờ thường bị đánh dấu là đất. Nhóm xử lý thế nào, vì sao bán kính tìm là 30 NM? (Nguyệt)**
Vị trí: BC D106 (weather.py); D114
Trả lời mẫu: Ô sóng gần nhất là đất thì bộ chấm lấy ô biển gần nhất trong vòng 30 NM. Nhóm em thử 10, 20, 30 NM; ô gần Cái Mép nhất cách 25,26 NM nên chọn 30. Nhưng chưa kiểm đường nối tới ô đó có cắt đất không, mà ở Cái Mép thì có. Chốt: 30 NM là giả định của nhóm, thiếu phép kiểm này là giới hạn.
Hỏi bồi: "Lấy sóng ở ô cách 25 NM, lại bị đất chắn, có sai không?" → Có sai lệch ạ, nhưng kịch bản này sóng êm, Hs lớn nhất 1,958 m, nên không tuyến nào đổi trạng thái khả thi. Nếu cài đúng phép kiểm thì Cái Mép có thể thiếu dữ liệu sóng; nhóm chưa kiểm hệ quả này.
Tránh nói: "Mô hình đã kiểm đường nối tới ô sóng không cắt đất."
Nguồn: S4\src\evaluator\weather.py dòng 21, 135–176; scenario.yaml dòng 63–66; S3\outputs\step3_part_a_results.json (wave_radius_sensitivity: Cai Mep dist_nm 25,26, blocked = true ở 30 NM); BC3 mục C3 (dòng 145–153); HD3 dòng 53, 56; data_audit.csv (swh max 1,9583)

**B050. Vì sao chia tuyến thành các khúc 5 NM mà không phải 1 hay 10 NM? (Nguyệt)**
Vị trí: BC D114 (Bảng 2.1, "lấy mẫu tối đa 5,0 NM/bước")
Trả lời mẫu: Nhóm em đã thử trên R01 ạ. Từ bước 5 NM xuống 2,5 NM, nhiên liệu chỉ đổi 0,005 t mà thời gian chấm tăng từ 16,0 s lên 38,9 s. Chốt: 5 NM là mức cân bằng giữa độ chính xác và tốc độ.
Nguồn: S3\outputs\step3_part_a_results.json (sampling_sensitivity); BC3 mục C2

**B051. Khoảng cách tính bằng công thức gì? Vì sao không dùng công thức hình cầu đơn giản? (Nguyệt)**
Vị trí: BC D97 (WGS84); D114
Trả lời mẫu: Mã dùng phương pháp Vincenty trên ellipsoid WGS84, tức coi Trái Đất hơi dẹt ở hai cực, chính xác hơn công thức hình cầu haversine. Nếu Vincenty không hội tụ thì mã tự chuyển sang haversine. Chốt: nhóm em chưa đo mức chênh giữa hai cách trên tuyến này, và báo cáo chưa nêu tên phương pháp.
Nguồn: S4\src\evaluator\route_geometry.py dòng 114–200, 463 ("Vincenty inverse on WGS84 ellipsoid"); scenario.yaml (distance_method) (mức chênh: [CHƯA CÓ NGUỒN])

**B052. "Đóng băng tại tag Git evaluator-frozen-v1": người ngoài ngành hiểu thế nào, để làm gì? (Nguyệt)**
Vị trí: BC D106
Trả lời mẫu: Tag là nhãn gắn cố định vào một phiên bản mã. "Đóng băng" là khóa bộ chấm từ ngày 24/11/2026, mọi thuật toán đều được chấm bằng đúng phiên bản đó, không ai sửa giữa chừng. Chốt: nhờ vậy so sánh công bằng và người khác chạy lại được.
Nguồn: BC D106; S4\output\step_4_2\02_Evaluator_Frozen\code_tag.txt; 03 Q064, Q178

**B053. Evaluator gồm những mô-đun nào, mỗi mô-đun làm gì? (Nguyệt)**
Vị trí: BC D106
Trả lời mẫu: Có năm mô-đun lõi ạ. weather.py tra thời tiết, route_geometry.py lấy mẫu tuyến, map_domain.py kiểm cắt đất, constraints.py ghi các vi phạm, evaluator.py tính thời gian, nhiên liệu, CO₂ và điểm. Chốt: ship.json và scenario.yaml chỉ là tệp tham số, không phải mô-đun.
Nguồn: BC D106; 04 mục B Q065

**B054. Bảng 2.1 ghi chung một ô "Không cắt đất; Hs ≤ 2,0 m". Vậy sóng trên 2 m là ràng buộc cứng hay mềm? (Nguyệt)**
Vị trí: Bảng 2.1 (D114)
Trả lời mẫu: Mềm ạ. Cắt đất là ràng buộc cứng, vi phạm thì tuyến bị loại; sóng trên 2 m chỉ ghi cảnh báo, tuyến vẫn khả thi và điểm vẫn bằng nhiên liệu. Chốt: Bảng 2.1 gộp hai loại vào một ô nên dễ hiểu nhầm, nhóm em xin tách ra.
Tránh nói: "Sóng trên 2 m bị trừ điểm."
Nguồn: BC D73, D114; scenario.yaml (wave classification: soft); evaluator.py dòng 386–388; 04 mục C số 3

**B055. Bảng 2.1 ghi "SOG = STW + dòng chảy dọc tuyến". Dòng chảy ngang làm tàu trôi dạt thì sao? (Nguyệt)**
Vị trí: Bảng 2.1 (D113)
Trả lời mẫu: Mô hình chỉ lấy phần dòng chảy theo hướng đi, phần ngang bị bỏ qua và không tính góc lái để bù trôi dạt. Thực tế dòng ngang buộc tàu bù hướng, làm giảm nhẹ tốc độ hữu ích. Chốt: đây là giới hạn báo cáo chưa ghi.
Nguồn: evaluator.py dòng 161–171, 256–284; 03 Q055, Q174

**B056. "Tank-to-wake" ở Bảng 2.1 là gì? (Nguyệt)**
Vị trí: Bảng 2.1 (D110)
Trả lời mẫu: Là chỉ tính CO₂ phát ra khi đốt nhiên liệu trên tàu, từ thùng dầu đến ống khói. Chốt: không tính phát thải khi khai thác, lọc và chở nhiên liệu.
Nguồn: BC D110; ship.json ("tank-to-wake CO2 for a toy model"); 03 Q059

**B057. Bảng 2.1 nói nhiên liệu tỷ lệ với thời gian chạy. Vậy tối ưu nhiên liệu cũng là tối ưu thời gian? (Nguyệt)**
Vị trí: Bảng 2.1 (D112)
Trả lời mẫu: Đúng ạ, trong mô hình này. Nhiên liệu bằng 0,95 t mỗi giờ nhân thời gian, nên giảm 0,58 t tương đương rút khoảng 0,61 giờ. Chốt: nói đúng là nhiên liệu ước tính thấp hơn vì đi nhanh hơn, không phải máy chạy tiết kiệm hơn.
Khác câu T1 (T1 hỏi vì sao tuyến dài hơn lại đốt ít hơn).
Tránh nói: "Tiết kiệm nhiên liệu nhờ vận hành máy tốt hơn."
Nguồn: BC D112; ship.json; 03 Q056; 04 mục C số 15

**B058. Mục 2.1 nói "số lần vượt ngưỡng sóng được báo cáo riêng". Báo cáo riêng ở đâu? (Thùy)**
Vị trí: BC D116
Trả lời mẫu: Không có bảng riêng vì số lần vượt bằng 0 ạ. Trên 17 lượt khả thi, sóng lớn nhất dọc tuyến chỉ 1,42 m, đã nêu ở mục 3.5. Chốt: trong log, lượt nào cũng có trường sóng lớn nhất dọc tuyến.
Nguồn: BC D116, D199; 05_Preliminary_Results.csv (Hs max 1,4171 m ở RIME random seed 1); 03 Q153

**B059. Hướng dẫn của đề tài yêu cầu chỉ số rủi ro sóng phải tác động đến thứ tự ưu tiên nghiệm. Sao nhóm không cộng vi phạm mềm vào điểm? (Nguyệt)**
Vị trí: BC D116 ("hàm mục tiêu là lượng nhiên liệu ước tính")
Trả lời mẫu: Nhóm em chọn cách tuyến khả thi luôn xếp trên, điểm bằng nhiên liệu, còn vi phạm mềm chỉ ghi nhận. Trong kịch bản này không tuyến khả thi nào vượt 2 m, nên có cộng vào điểm thì kết quả cũng không đổi. Chốt: nhóm chưa thiết kế trọng số rủi ro sóng, việc này cần làm khi thử ngày sóng lớn.
Tránh nói: "Rủi ro sóng đã được tối ưu."
Nguồn: HD4 STEP 4.2 bước 3; evaluator.py dòng 386–388; S2U\README.md dòng 112–113; BC D199

### Chương 2 – 2.2 Great Circle và ba tuyến thủ công (Bảng 2.2, Hình 2.1)

**B060. Great Circle và R02 không khả thi, sao Bảng 2.2 vẫn có thời gian, nhiên liệu, CO₂? (Nguyệt)**
Vị trí: Bảng 2.2 (D122, D124), ghi chú D127
Trả lời mẫu: Bộ chấm vẫn tính theo hình học để báo đủ đầu ra; ở điểm trên đất thì coi như không có dòng chảy. Các số này có dấu (*), chỉ để minh họa. Chốt: khi tối ưu, tuyến không khả thi nhận điểm phạt trên 1.000.000 chứ không dùng nhiên liệu.
Nguồn: BC D127; evaluator.py dòng 386–407; 03 Q080

**B061. Lỗi MANDATORY_WEATHER_INVALID ở Bảng 2.2 nghĩa là gì? (Nguyệt)**
Vị trí: Bảng 2.2 (D122, D124)
Trả lời mẫu: Là lỗi khi một điểm mẫu không có dữ liệu gió hoặc sóng bắt buộc, thường vì điểm nằm trên đất. Great Circle có 1 lỗi cắt đất và 75 lỗi loại này; R02 có 1 lỗi cắt đất và 90 lỗi loại này. Chốt: không phải tuyến cắt đất nhiều lần, mà mỗi điểm thiếu dữ liệu tính một lỗi.
Tránh nói: "Cắt đất 76 lần."
Nguồn: BC D122, D124; S4\work\step_4_3\logs\great_circle_eval.json (geometry.sample_count 124; segments.sample_interval_count 123); S2U evaluation_results.json; 04 mục C số 1, 2

**B062. Vì sao phải dựng R02 cố ý cắt qua đất liền? (Nguyệt)**
Vị trí: BC D118; Bảng 2.2 (D124)
Trả lời mẫu: R02 là đối chứng âm ạ: bộ chấm đúng thì phải loại tuyến này. Kết quả R02 bị 91 vi phạm cứng, không khả thi, đúng như mong đợi. Chốt: nó giúp kiểm ràng buộc đất liền trước khi giao cho thuật toán.
Nguồn: BC D118, D124; S4\data\routes\manual_routes.json

**B063. R03 đi xa bờ, sao không được dòng chảy tốt hơn mà lại tốn 64,63 t? (Thùy)**
Vị trí: Bảng 2.2 (D125)
Trả lời mẫu: Vì R03 vừa dài hơn vừa ít dòng thuận hơn ạ. R03 dài 822,73 NM, hơn R01 43 NM; tốc độ so với đáy trung bình suy từ bảng khoảng 12,09 kn, thấp hơn mức 12,44 kn của R01. Chốt: kết quả là R03 tốn hơn R01 5,08 t.
Nguồn: BC D123, D125 (phép chia là suy ra từ bảng)

**B064. R03 bị "EXCESSIVE_DETOUR". Ngưỡng đường vòng là bao nhiêu, vì sao chọn mức đó? (Nguyệt)**
Vị trí: Bảng 2.2 (D125)
Trả lời mẫu: Tuyến dài hơn 1,05 lần R01, tức trên 818,58 NM, thì bị cảnh báo. R03 dài gấp 1,0553 lần nên bị cảnh báo nhưng vẫn khả thi. Chốt: mức 5% là giả định của nhóm, chưa khảo sát độ nhạy, và báo cáo chưa nêu con số này.
Hỏi bồi: "Dùng R01 làm thước đo đường vòng có vòng vo không?" → Có tính vòng ạ, nhưng ràng buộc này không vào điểm nên không ảnh hưởng kết quả tối ưu.
Nguồn: scenario.yaml (detour ratio_threshold 1.05); constraints.py dòng 160–182; 03 Q078, Q079 [CHƯA CÓ NGUỒN]

**B065. Hình 2.1 vẽ sóng ở thời điểm nào? Màu và ô xám nghĩa là gì? (Nguyệt)**
Vị trí: Hình 2.1 (D128)
Trả lời mẫu: Hình chụp trường sóng tại giờ xuất phát, 00:00 UTC ngày 10/10/2024. Màu là độ cao sóng từ 0 đến khoảng 1,4 m, ô xám là ô thiếu dữ liệu, chủ yếu sát đất. Chốt: khi chấm, mô hình lấy sóng theo giờ tàu tới từng điểm, và chú thích hình chưa ghi rõ mốc giờ.
Nguồn: S3\outputs\Ban_do_ba_tuyen_Hs.png (tiêu đề và chú thích hình); weather.py

**B066. Trên Hình 2.1, R01 đi rất sát bờ đoạn 12–15°N. Tuyến tham chiếu cách bờ bao nhiêu? (Nguyệt)**
Vị trí: Hình 2.1 (D128); BC D212
Trả lời mẫu: Theo ước tính, R01 cách bờ gần nhất khoảng 2,45 NM, tuyến Hybrid tốt nhất khoảng 2,94 NM. Đây là khoảng cách tới đỉnh đa giác bờ, chưa có vùng đệm an toàn và độ sâu. Chốt: con số này không phải khuyến nghị hàng hải.
Nguồn: scratchpad\chk\coastdist.py (đã tái lập trong 04); 03 Q173; 04 mục A Q173

### Chương 2 – 2.3 RouteAdapter và cơ chế ngắt sớm

**B067. Đo thời gian 10 lần, độ lệch chuẩn 47,76 ms nói lên gì? Vì sao là 10 lần? (Thùy)**
Vị trí: BC D131
Trả lời mẫu: Nghĩa là thời gian chấm rất ổn định ạ: mười lần chấm R01 mất từ 10,14 đến 10,31 s, trung bình 10,21 s. Số 10 lần là nhóm em chọn để đo nhanh, không có lý do ghi lại. Chốt: đây là giả định của nhóm, chưa khảo sát số lần đo khác.
Nguồn: BC D131; S4 runtime_benchmark.txt [CHƯA CÓ NGUỒN]

**B068. Kiểm tra giao cắt đất chiếm 92,2% thời gian. Nhóm đã tìm cách tăng tốc chưa? (Nguyệt)**
Vị trí: BC D131
Trả lời mẫu: Mới làm vài bước đơn giản ạ. Tuyến cắt đất thì bỏ bước tra thời tiết, đường bờ nạp vào bộ nhớ một lần, và lọc nhanh bằng khung bao của từng đa giác. Chốt: các cách mạnh hơn như chỉ mục không gian hay đơn giản hóa đường bờ chưa thử, đây là việc cần làm để tăng số lượt chấm.
Khác câu M2 (M2 dùng 92,2% để giải thích vì sao chỉ 300 FE).
Nguồn: BC D131–132; runtime_benchmark.txt mục 4; S4\src\evaluator\route_geometry.py dòng 358–396 (MatNaDatLien, cac_hop_bao); 03 Q075 (hiệu quả của các cách chưa thử: [CHƯA CÓ NGUỒN])

**B069. Hàm phạt 1.000.000 + 1000 × số vi phạm cứng + 100 × mức vi phạm: vì sao chọn đúng các con số này? (Nguyệt)**
Vị trí: BC D132
Trả lời mẫu: Ý đồ là xếp theo thứ bậc: 1.000.000 lớn hơn mọi nhiên liệu khả thi rất nhiều, nên tuyến khả thi luôn đứng trên; giữa tuyến không khả thi, ít vi phạm cứng hơn thì đứng trên. Các hệ số cụ thể là giả định của nhóm, chưa khảo sát độ nhạy. Chốt: điều cần giữ là thứ bậc, còn giá trị cụ thể chưa được kiểm.
Nguồn: route_adapter.py dòng 266–282 (PENALTY_BASE); BC D132, D161; 03 Q071, Q119 [CHƯA CÓ NGUỒN]

**B070. "Mức vi phạm chuẩn hóa" trong hàm phạt tính thế nào? (Nguyệt)**
Vị trí: BC D132
Trả lời mẫu: Là tổng mức của mọi vi phạm, mỗi cái quy về thang 0 đến 1. Mỗi vi phạm cứng cộng 1; vi phạm mềm cộng theo mức vượt, ví dụ sóng là phần vượt 2,0 m chia cho 2,0. Chốt: tuyến bị loại sớm vì cắt đất thì mức bằng số đoạn cắt cộng 0,0001 nhân cự ly.
Nguồn: S4\src\evaluator\constraints.py dòng 24–32 (chặn [0, 1]), 60–92, 110–182; route_adapter.py dòng 266–282, 324–362, 375–403; 03 Q067, Q088

**B071. Vì sao tuyến cắt đất bị phạt theo số đoạn cắt và cự ly, mà không phạt đồng đều? (Nguyệt)**
Vị trí: BC D132
Trả lời mẫu: Vì lần chạy thử đầu phạt đồng đều, mọi tuyến không khả thi bằng điểm nhau, thuật toán không biết đi hướng nào và cả ba bị kẹt. Phạt theo số đoạn cắt cho biết tuyến nào gần khả thi hơn; phần cự ly nhỏ chỉ để phân định khi hòa. Chốt: log lần chạy đầu bị ghi đè, nhóm em chỉ còn ghi chép phân tích.
Nguồn: S4 pilot_analysis.md mục 2; route_adapter.py dòng 324–362; 03 Q089, Q121

**B072. Tuyến bị loại sớm đếm lỗi theo đoạn, tuyến chạy đủ đếm theo điểm mẫu. Hai thang khác nhau có làm sai thứ hạng không? (Nguyệt)**
Vị trí: BC D132; Bảng 3.2
Trả lời mẫu: Có thể làm thứ hạng giữa các tuyến không khả thi chưa nhất quán ạ. Một tuyến không cắt đất nhưng thiếu dữ liệu vài chục điểm có thể bị phạt nặng hơn tuyến cắt đất một đoạn. Chốt: kết quả cuối chỉ so trên tuyến khả thi nên không bị ảnh hưởng.
Nguồn: test_cases_report.md nhận xét 8; route_adapter.py; 03 Q090

**B073. "Kẹp biên" là gì và vì sao gây lỗi? (Nguyệt)**
Vị trí: BC D132
Trả lời mẫu: Khi thuật toán sinh tọa độ vượt khung tìm kiếm, mã đặt tọa độ đó về đúng mép, ví dụ kinh độ 105 hoặc 111. Nếu nhiều cá thể bị kẹp, chúng dồn lên mép khung và mất đa dạng. Chốt: các tuyến này thường rơi vào đất liền hoặc ra ngoài vùng dữ liệu.
Nguồn: S4\src\algorithms\common.py (np.clip); 03 Q087

**B074. Mục 2.3 ghi 6–7 s/FE, R01 đo 10,21 s/FE, còn một lượt 300 FE chạy 45–81 phút (9–16 s/FE). Con số nào đúng? (Thùy)**
Vị trí: BC D131, D133
Trả lời mẫu: Cả ba đều đúng, mỗi số một điều kiện ạ. 10,21 s là chấm đầy đủ tuyến R01 chạy riêng; 6–7 s là trung bình Pilot, nơi mọi lượt đều bị loại sớm. Còn 45–81 phút là thời gian thực khi chạy song song nhiều lượt, chia nhau CPU. Chốt: vì không đo đối chứng, nhóm không nêu hệ số tăng tốc.
Tránh nói: "Loại sớm nhanh gấp 17 lần."
Nguồn: BC D131, D133; 04 mục B Q243, Q211; summary_stats.csv (2683,7–4852,2 s)

### Chương 2 – 2.4 Thiết kế Hybrid COA–RIME

**B075. Vì sao chia quần thể 50/50 mà không 30/70 hay 70/30? (Nguyệt)**
Vị trí: BC D136
Trả lời mẫu: 50/50 là cách chia cân bằng mặc định; hướng dẫn chỉ yêu cầu một nhóm dùng COA, nhóm còn lại dùng RIME. Đây là giả định của nhóm, chưa khảo sát độ nhạy với tỷ lệ khác. Chốt: hướng Q-learning sau này chính là để tự chọn tỷ lệ.
Nguồn: S4\src\configs\pilot_config.yaml (coa_ratio 0.5); HD4 STEP 4.4 bước 3; 03 Q101 [CHƯA CÓ NGUỒN]

**B076. Trong mỗi thế hệ, nhóm COA cập nhật trước nhóm RIME. Thứ tự này có thiên lệch không? (Nguyệt)**
Vị trí: BC D136–137
Trả lời mẫu: Có một thiên lệch nhỏ ạ. Nhóm RIME dùng ngay nghiệm tốt nhất COA vừa tìm trong cùng thế hệ, còn COA phải đợi thế hệ sau. Chốt: điều này hợp ý đồ để RIME tinh chỉnh sau COA, nhưng nhóm em chưa thử đảo thứ tự.
Nguồn: S4\src\algorithms\hybrid.py; 03 Q099, Q103

**B077. "Bước lai ghép không phát sinh lượt đánh giá ẩn": lượt đánh giá ẩn là gì? (Nguyệt)**
Vị trí: BC D138
Trả lời mẫu: Là lần chấm không được tính vào ngân sách ạ. Ví dụ mã MATLAB gốc của COA chấm thêm nghiệm toàn cục mỗi vòng mà không đếm; bản Python của nhóm em bỏ lượt này. Chốt: mọi lần chấm đều qua bộ đếm, nên Hybrid không được chấm nhiều hơn COA hay RIME.
Nguồn: BC D138; 04 mục B Q240 (COA.m dòng 86); common.py

**B078. "Giai đoạn này chưa dùng Q-learning": vì sao nhắc Q-learning, nó sẽ làm gì? (Nguyệt)**
Vị trí: BC D135; D218
Trả lời mẫu: Vì hướng dẫn yêu cầu bản lai tối thiểu, chưa thêm Q-learning. Sau này, Q-learning, tức cách cho máy tự học qua thử sai, sẽ chọn dùng COA hay RIME theo tình trạng tìm kiếm thay cho chia cứng 50/50. Chốt: hiện chưa có thử nghiệm nào.
Nguồn: HD4 STEP 4.4 (mục tiêu "không bổ sung Q-learning"); pilot_config.yaml (q_learning_enabled: false); 03 Q107

### Chương 3 – Dữ liệu, môi trường và tiêu chí đánh giá

**B079. Báo cáo tự nhận chưa ghi cấu hình phần cứng. Máy chạy là máy gì? (Thùy)**
Vị trí: BC D142
Trả lời mẫu: Nhóm em chưa ghi lại CPU và RAM, đây là thiếu sót. Log chỉ có Python 3.14, mặc định 6 luồng song song, 21 lượt tốn khoảng 22,15 giờ máy. Chốt: vì so sánh theo số lượt chấm chứ không theo thời gian, phần cứng không ảnh hưởng thứ hạng.
Nguồn: BC D142; summary_stats.csv; run_step4_5_main.py; unit_test_report.md; 03 Q132, Q169 (cấu hình máy: [CHƯA CÓ NGUỒN])

**B080. Khung 9–22°N, 105–111°E chọn theo tiêu chí gì? (Nguyệt)**
Vị trí: BC D142
Trả lời mẫu: Khung bao trọn hai điểm đầu cuối và dải biển ven Việt Nam, đủ rộng cho tuyến xa bờ như R03, ra tới khoảng 110,5°E. Nhóm em không có tài liệu ghi lý do chọn từng biên, đây là giả định của nhóm. Chốt: khung gồm nhiều đất liền nên khoảng một nửa số ô sóng và dòng chảy bị trống.
Nguồn: BC D142; scenario.yaml (bounding_box); data_audit.csv; 03 Q043 [CHƯA CÓ NGUỒN]

**B081. Lượt chạy không có tuyến khả thi thì tính vào trung bình nhiên liệu thế nào? (Thùy)**
Vị trí: BC D143
Trả lời mẫu: Không tính ạ. Trung bình nhiên liệu chỉ lấy trên các lượt có tuyến khả thi, còn số lượt khả thi ghi riêng ở cột "Seed khả thi". Chốt: vì vậy ở khối random, 76,24 t của COA và 70,87 t của RIME chỉ là một giá trị.
Nguồn: BC D143, D173–174; 03 Q138, Q170

### Chương 3 – 3.1 Benchmark (Bảng 3.1, Hình 3.1)

**B082. Vì sao chọn đúng ba hàm Sphere, Rastrigin, Rosenbrock? (Nguyệt)**
Vị trí: BC D145
Trả lời mẫu: Hướng dẫn STEP 3 chọn ba hàm đơn giản nhưng đại diện: Sphere có một đáy, Rastrigin có rất nhiều đáy phụ, Rosenbrock có thung lũng hẹp và cong. Mục đích là kiểm cài đặt chạy đúng, không phải xếp hạng thuật toán. Chốt: bộ hàm chuẩn CEC chưa dùng, và không có tài liệu ghi lý do.
Nguồn: HD3 (đoạn "chỉ sử dụng 3 hàm đơn giản nhưng đại diện"); BC D145; 03 Q113 (lý do không dùng CEC: [CHƯA CÓ NGUỒN])

**B083. Benchmark dùng 3000 FE, bài toán tuyến chỉ 300 FE. Sao chênh 10 lần? (Nguyệt)**
Vị trí: BC D145; D166
Trả lời mẫu: Vì hàm thử tính gần như tức thì, còn mỗi lần chấm tuyến mất khoảng 10 s. Hướng dẫn đặt 3000 lượt cho hàm thử và 300 lượt cho bài toán tuyến để thử nhanh. Chốt: vì vậy kết quả hàm thử không suy thẳng sang bài toán tuyến.
Nguồn: HD3 (N = 20, max_fe 3.000); HD4 bảng cấu hình STEP 4.5; BC D131; 04 mục B Q131

**B084. Bảng 3.1 có các số như 4,10e-16. Người ngoài ngành đọc thế nào? (Thùy)**
Vị trí: Bảng 3.1 (D148)
Trả lời mẫu: 4,10e-16 nghĩa là 4,10 nhân 10 mũ trừ 16, tức gần như bằng 0. Cả ba hàm đều có giá trị nhỏ nhất bằng 0, nên càng gần 0 càng tốt. Chốt: trên Sphere, COA đạt 4,10e-16 còn RIME 5,12e-03, tức RIME dừng xa đích hơn nhiều.
Nguồn: BC D147–149; S3\outputs\benchmark_results_step3.csv

**B085. Báo cáo kết luận COA tốt hơn RIME trên cả ba hàm, nhưng trên Rosenbrock trung vị của RIME (7,646) lại thấp hơn COA (7,832). Kết luận có chặt không? (Thùy)**
Vị trí: BC D145; Bảng 3.1 (D152–153)
Trả lời mẫu: Chưa chặt ạ. Báo cáo kết luận theo giá trị trung bình; trên Rosenbrock RIME có trung vị tốt hơn nhưng trung bình kém, 12,690 so với 7,825, vì có lượt rất xấu 66,698. Chốt: trên Rosenbrock hai thuật toán chưa phân định rõ, chỉ thấy COA ổn định hơn.
Hỏi bồi: "RIME tốt hơn COA ở mấy lần chạy?" → Báo cáo ghi một lần chạy nhưng không đưa số từng lần; nhóm em cần mở lại log từng seed để xác nhận.
Nguồn: S3\outputs\benchmark_results_step3.csv; BC D145, D152–153 (số lần RIME tốt hơn: [CHƯA CÓ NGUỒN])

**B086. Trên Rosenbrock, COA dừng quanh 7,8 – gần giá trị tại gốc tọa độ (bằng 9). Có phải COA bị kéo về gốc? (Nguyệt)**
Vị trí: Bảng 3.1 (D152); Hình 3.1
Trả lời mẫu: Có dấu hiệu như vậy ạ. Đáy thật của Rosenbrock ở điểm (1, …, 1), giá trị tại gốc là 9, còn COA trung bình 7,825. Pha kiếm ăn của COA dễ co về 0, có lợi cho Sphere và Rastrigin vốn có đáy tại gốc. Chốt: đây là suy luận, nhóm em chưa thử hàm có đáy dịch khỏi gốc để kiểm.
Nguồn: S3\benchmarks\functions.py; coa.py; benchmark_results_step3.csv; 03 Q111, Q112 (suy luận)

**B087. Hình 3.1: trục tung là gì, mỗi đường là một lần chạy hay trung bình? (Thùy)**
Vị trí: Hình 3.1 (D155)
Trả lời mẫu: Trục tung là giá trị tốt nhất tìm được tới lúc đó, vẽ theo thang logarit; trục hoành là số lượt chấm từ 0 đến 3000. Mỗi đường là trung bình của 10 seed, càng thấp càng tốt. Chốt: COA xuống sâu hơn RIME nhiều trên Sphere và Rastrigin, trên Rosenbrock hai đường gần nhau hơn.
Nguồn: S3\outputs\benchmark_convergence_step3.png; S3\scripts\run_benchmarks.py dòng 64–75 (np.mean, set_yscale log)

**B088. Hybrid có chạy benchmark không? Sao không kiểm Hybrid trên hàm chuẩn trước? (Nguyệt)**
Vị trí: BC D145
Trả lời mẫu: Không ạ. Phần hàm thử ở STEP 3 chỉ có COA và RIME; Hybrid viết sau, ở STEP 4.4, và được kiểm bằng 3 test cùng Pilot. Chốt: chạy Hybrid trên hàm thử là việc nên bổ sung.
Nguồn: S3\README.md; BC D157; test_hybrid_pilot.py; 03 Q115

### Chương 3 – 3.2 Pilot (Bảng 3.2)

**B089. Pilot vì sao chọn N = 10, 60 FE và seed 42? (Thùy)**
Vị trí: BC D157
Trả lời mẫu: Pilot chỉ để chạy thử quy trình nên chọn cấu hình nhỏ: 60 lượt chấm, khoảng 6–7 phút mỗi thuật toán. Seed 42 là giá trị nhóm em chọn, không có lý do riêng. Chốt: báo cáo đã nêu cấu hình này nhỏ hơn mức hướng dẫn là N = 20 và 300 lượt.
Nguồn: BC D157, D161–163; pilot_config.yaml; 03 Q117, Q118 (lý do seed 42: [CHƯA CÓ NGUỒN])

**B090. Bảng 3.2: Hybrid có 22 lỗi cứng, COA 43 lỗi, mà điểm gần như bằng nhau. Vì sao? (Thùy)**
Vị trí: Bảng 3.2 (D161–163)
Trả lời mẫu: Vì hai cột đo theo hai thang khác nhau ạ. Điểm tính khi chạy, tuyến bị loại sớm nên chỉ đếm đoạn cắt đất; cột lỗi cứng lấy từ lần chấm lại đầy đủ, đếm cả từng điểm thiếu thời tiết. Chốt: không thể dùng cột lỗi cứng để nói Hybrid gần khả thi hơn.
Nguồn: BC D161–163; route_adapter.py dòng 324–362; pilot_exploration.csv; 03 Q090, Q119

**B091. Cột "Thời gian chạy": Hybrid 404 s, chậm hơn COA 359 s. Hybrid tốn chi phí hơn? (Thùy)**
Vị trí: Bảng 3.2 (D161–163)
Trả lời mẫu: Không hẳn ạ. Ba thuật toán cùng 60 lượt chấm; thời gian mỗi lượt, từ 5,98 đến 6,74 s, chủ yếu phụ thuộc hình dạng và độ dài tuyến, vì kiểm cắt đất chiếm phần lớn thời gian. Chốt: phần tính của bản thân thuật toán rất nhỏ.
Nguồn: BC D131, D161–163 (phép chia suy ra từ bảng); 04 mục B Q243

**B092. Pilot không tìm được tuyến khả thi, báo cáo nói "nhóm chưa kiểm chứng" nguyên nhân. Sau đó đã kiểm chưa? (Thùy)**
Vị trí: BC D157
Trả lời mẫu: Có thêm bằng chứng gián tiếp ạ. Khi tăng lên 300 lượt và khởi tạo hoàn toàn ngẫu nhiên, chỉ 2/6 lượt có tuyến khả thi, nhiên liệu 70,87–76,24 t, cao hơn R01 nhiều. Chốt: điều này hợp với giải thích vùng khả thi là hành lang hẹp, nên nhóm chuyển sang khởi tạo có thông tin và chuẩn hóa miền.
Nguồn: BC D157, D173–175, D198; pilot_analysis.md; 03 Q108, Q118

### Chương 3 – 3.3 Thực nghiệm 21 lượt (Bảng 3.3, Hình 3.2, Hình 3.3)

**B093. 21 lượt gồm những gì? (Thùy)**
Vị trí: BC D166; Bảng 1.1 (D89)
Trả lời mẫu: 21 lượt là 3 thuật toán nhân 7 seed ạ. Gồm 5 seed khởi tạo có thông tin (1, 42, 100, 2024, 9999) và 2 seed khởi tạo ngẫu nhiên (1, 42). Chốt: mỗi lượt có 20 cá thể, 300 lượt chấm, trên miền chuẩn hóa [−1, 1].
Nguồn: BC D166; 03 Q124

**B094. Vì sao chọn các seed 1, 42, 100, 2024, 9999? (Thùy)**
Vị trí: BC D166
Trả lời mẫu: Các seed được cố định trước trong đề cương, không chọn sau khi xem kết quả. Đó là các giá trị quen dùng, không có ý nghĩa đặc biệt, và nhóm em không có tài liệu ghi lý do. Chốt: điều quan trọng là ba thuật toán dùng cùng seed và cùng quần thể khởi tạo.
Nguồn: BC D166; scope.txt D74–78; run_step4_5_main.py dòng 145–163; 03 Q125 (lý do chọn giá trị: [CHƯA CÓ NGUỒN])

**B095. Quần thể N = 20 dựa trên gì? (Nguyệt)**
Vị trí: BC D157, D166
Trả lời mẫu: Hướng dẫn STEP 4 đề xuất N = 20, và phần hàm thử ở STEP 3 cũng dùng 20 nên giữ nhất quán. Với 300 lượt chấm, N = 20 cho khoảng 15 thế hệ. Chốt: nhóm em chưa thử N khác trong thực nghiệm chính.
Khác câu M2 (M2 hỏi 300 FE).
Nguồn: HD4 bảng cấu hình STEP 4.5; HD3 (N = 20); BC D145, D166

**B096. Vì sao nhiễu Gauss σ = 0,3°, và 0,3° là bao xa trên biển? (Nguyệt)**
Vị trí: BC D166
Trả lời mẫu: Nhiễu Gauss là độ lệch ngẫu nhiên quanh tuyến mẫu; 0,3° vĩ độ khoảng 18 NM, nên các cá thể rải trong vài chục hải lý quanh tuyến. Giá trị 0,3° đặt trong mã, không có tài liệu ghi lý do. Chốt: đây là giả định của nhóm, chưa khảo sát độ nhạy.
Tránh nói: "σ = 0,3° là giá trị tối ưu."
Nguồn: S4\scripts\run_step4_5_trial.py dòng 26 (SIGMA_DEG = 0.3); 03 Q128 [CHƯA CÓ NGUỒN]

**B097. Vì sao khởi tạo informed chỉ một nửa quần thể (50%), không 100% hay 20%? (Nguyệt)**
Vị trí: BC D166
Trả lời mẫu: Nửa có thông tin để có sẵn tuyến khả thi mà bám, nửa ngẫu nhiên để còn tìm vùng khác. Tỷ lệ 0,5 đặt trong mã, không có tài liệu chọn; đây là giả định của nhóm, chưa khảo sát độ nhạy. Chốt: lưu ý trong Hybrid, 10 cá thể có thông tin rơi hết vào nhóm COA.
Khác câu T7 (T7 hỏi điểm xuất phát TC01 và mức cải thiện).
Nguồn: run_step4_5_trial.py dòng 25 (INFORMED_FRACTION = 0.5); hybrid.py; 03 Q241 [CHƯA CÓ NGUỒN]

**B098. Cột "Tỷ lệ lượt khả thi TB" ở Bảng 3.3 tính thế nào? (Thùy)**
Vị trí: Bảng 3.3 (D169–172)
Trả lời mẫu: Là số lần chấm ra tuyến khả thi chia cho 300, lấy trung bình 5 seed. Ví dụ RIME có 390 trên 1500 lần, ra 0,260; Hybrid 0,235; COA 0,105. Chốt: số này khớp với Hình 3.2 bên phải.
Nguồn: summary_stats.csv; 05_Preliminary_Results.csv; S4\output\step_4_5\convergence.png; 03 Q134

**B099. Cột "Lượt < R01" nghĩa là gì? (Thùy)**
Vị trí: Bảng 3.3 (D169–175)
Trả lời mẫu: Là số seed có tuyến tốt nhất tốn ít nhiên liệu hơn R01, tức dưới 59,55 t. Với khởi tạo có thông tin, Hybrid 4/5, COA 3/5, RIME 1/5. Chốt: khi khởi tạo ngẫu nhiên, không thuật toán nào xuống dưới R01.
Nguồn: BC D169–175; 03 Q154

**B100. Hybrid có tỷ lệ lượt khả thi thấp hơn RIME (0,235 so với 0,260). Vậy Hybrid tốt hơn theo tiêu chí nào? (Thùy)**
Vị trí: Bảng 3.3 (D171–172)
Trả lời mẫu: Hybrid tốt hơn ở nhiên liệu ạ: trung bình thấp nhất 58,98 t, dao động giữa các seed nhỏ nhất, và 4/5 seed dưới R01. RIME thì đặt nhiều lượt chấm vào vùng khả thi hơn, còn khi khởi tạo ngẫu nhiên Hybrid kém nhất, 0/2. Chốt: mỗi thuật toán mạnh ở một tiêu chí.
Tránh nói: "Hybrid tốt hơn ở mọi mặt."
Nguồn: BC D171–175; summary_table.md; 03 Q144

**B101. Vì sao Hybrid lại thua cả COA và RIME khi khởi tạo ngẫu nhiên? (Thùy)**
Vị trí: Bảng 3.3 (D175); BC D198
Trả lời mẫu: Nhóm em chưa phân tích nguyên nhân. Một giả thuyết là mỗi nhóm con chỉ có 10 cá thể nên mỗi cơ chế phủ được ít hơn. Chốt: với 2 seed, 0/2 so với 1/2 chỉ khác một lượt, có thể do ngẫu nhiên, chưa đủ để kết luận.
Khác câu T5 (T5 hỏi đóng góp của thuật toán khi khởi tạo gần R01).
Nguồn: BC D198; hybrid.py; 03 Q146 (nguyên nhân: [CHƯA CÓ NGUỒN])

**B102. Hình 3.2 bên trái: sao các đường bắt đầu ở các FE khác nhau, và trục tung bị cắt ở 68 t? (Thùy)**
Vị trí: Hình 3.2 (D177)
Trả lời mẫu: Vì hình chỉ vẽ tuyến khả thi ạ, mỗi đường xuất hiện từ lúc lượt đó tìm được tuyến khả thi đầu tiên. Trục tung cắt ở 68 t cho dễ nhìn, nên vài đường có đoạn đầu nằm ngoài khung. Chốt: nhiều đường vẫn còn đi xuống gần lượt chấm thứ 300, tức chưa hội tụ.
Nguồn: S4\output\step_4_5\convergence.png (chú thích dưới hình); summary_table.md

**B103. Hình 3.3 vẽ seed tốt nhất của mỗi thuật toán. Chọn seed đẹp nhất để vẽ có phải "chọn số đẹp"? (Thùy)**
Vị trí: Hình 3.3 (D178)
Trả lời mẫu: Hình 3.3 chỉ để minh họa hình dạng tuyến, nên lấy lượt tốt nhất của mỗi thuật toán. Seed 9999 có sẵn 4 tuyến khả thi ngay từ đầu, nên RIME và Hybrid khởi đầu thuận lợi. Chốt: so sánh phải dựa vào trung bình 5 seed ở Bảng 3.3, không dựa vào hình này.
Nguồn: S4\output\step_4_5\route_map.png (chú thích dưới hình); summary_table.md; 03 Q143

**B104. Trên Hình 3.3, tuyến Hybrid tốt nhất ngắn hơn R01. Vậy câu "dài hơn mà ít nhiên liệu hơn" đúng với tuyến nào? (Thùy)**
Vị trí: Hình 3.3 (D178); BC D180
Trả lời mẫu: Câu đó chỉ đúng với trung bình 5 seed của Hybrid, dài hơn R01 2,55 NM. Lượt tốt nhất, seed 9999, lại ngắn hơn R01 khoảng 9,8 NM; mức giảm 1,27 t của nó gồm 0,78 t do ngắn hơn và 0,49 t do dòng chảy. Chốt: không nên dùng tuyến tốt nhất để minh họa câu đó.
Khác câu T1 (T1 giải thích trung bình).
Nguồn: driver_metrics.json (best_hybrid_run); driver_summary_informed.csv; 04 mục C số 6; 03 Q148, Q229

### Chương 3 – 3.4 Phân tích theo seed, phân rã (Bảng 3.4) và chuẩn hóa (Bảng 3.5)

**B105. Mục 3.4 có hai con số "4/5": Hybrid đứng đầu 4/5 seed và Hybrid dưới R01 4/5 seed. Hai cái có giống nhau không? (Thùy)**
Vị trí: BC D180; Bảng 3.3 cột "Lượt < R01"
Trả lời mẫu: Khác nhau ạ. "Đứng đầu 4/5" là so với COA và RIME cùng seed, còn "dưới R01 4/5" là so với 59,55 t. Chốt: tình cờ cả hai đều trượt ở seed 100, nơi RIME tốt hơn Hybrid và Hybrid cũng cao hơn R01.
Nguồn: BC D180; 03 Q141

**B106. Bảng 3.4 có cột "Dòng chảy dọc tuyến TB" và "SOG TB". Hai cột này đo trực tiếp hay suy ra? (Thùy)**
Vị trí: Bảng 3.4 (D182–186)
Trả lời mẫu: Suy ra ạ. Tốc độ so với đáy trung bình bằng cự ly chia thời gian, còn dòng chảy dọc tuyến bằng tốc độ đó trừ 12 kn. Chốt: đây là giá trị hiệu dụng; với R01, cách suy ra cho 0,436 kn, còn trung bình trực tiếp theo điểm mẫu là 0,475 kn.
Khác câu T1 hỏi bồi (T1 chỉ phân biệt dòng chảy với tốc độ tàu).
Nguồn: S4\work\step_4_6\analysis\decompose_drivers.py dòng 5–13; r01_eval.json; 03 Q230

**B107. Ở Bảng 3.4, COA và RIME cũng có phần dòng chảy âm. Sao tổng của chúng vẫn dương? (Thùy)**
Vị trí: Bảng 3.4 (D184–185)
Trả lời mẫu: Vì tuyến của chúng dài hơn R01 nhiều ạ. Phần cự ly làm tăng 0,94 t với COA và 2,02 t với RIME, còn dòng chảy chỉ bù 0,25 t và 0,23 t. Chốt: tổng lại COA tốn hơn R01 0,69 t, RIME tốn hơn 1,79 t.
Nguồn: BC D184–185; driver_summary_informed.csv; 03 Q159

**B108. Phần "do dòng chảy" là phần còn lại sau khi trừ phần cự ly. Vậy nó có lẫn các yếu tố khác không? (Thùy)**
Vị trí: Bảng 3.4 (D186)
Trả lời mẫu: Có ạ. Phần dòng chảy được định nghĩa là phần dư, nên mọi tương tác, ví dụ tuyến dài hơn thì chịu dòng lâu hơn, đều dồn vào đó. Chốt: trong mô hình chỉ cự ly và dòng chảy ảnh hưởng thời gian, nên phần dư không chứa gió hay sóng.
Khác câu G2 (G2 hỏi phép tính cụ thể ra +0,20 và −0,78).
Nguồn: decompose_drivers.py dòng 63–78; 03 Q160

**B109. Tương quan cự ly – nhiên liệu r = 0,977. Vậy dòng chảy có thực sự quan trọng không? (Thùy)**
Vị trí: BC D180; Bảng 3.4
Trả lời mẫu: Có, nhưng ở mức nhỏ ạ. Giữa các thuật toán, cự ly quyết định phần lớn chênh lệch; riêng trong mức chênh 0,58 t giữa Hybrid và R01, phần dòng chảy (−0,78 t) lớn hơn phần cự ly (+0,20 t). Chốt: phần dòng chảy là ước lượng từ phần dư, nên nhóm em chỉ nói "theo phân rã ước lượng".
Tránh nói: "Dòng chảy là yếu tố quyết định."
Nguồn: driver_metrics.json; driver_summary_informed.csv; 03 Q157, Q158

**B110. Sai số của dữ liệu dòng chảy có thể lớn hơn chính mức chênh 0,58 t không? (Thùy)**
Vị trí: BC D180; D206
Trả lời mẫu: Có thể ạ, và nhóm em chưa định lượng. Toàn bộ tác động của dòng chảy lên R01 khoảng 2,16 t, nên dữ liệu dòng lệch khoảng 25–30% là đủ tạo mức chênh cỡ 0,58 t. Chốt: 0,58 t chỉ có nghĩa khi so tương đối trong cùng mô hình.
Nguồn: 03 Q168 (suy luận: 0,58/2,16 ≈ 27%); weather.py; source_register.csv

**B111. Bảng 3.5 cột "gốc" là gì? Trung bình gốc của RIME và Hybrid tính trên mấy seed? (Thùy)**
Vị trí: Bảng 3.5 (D190–193)
Trả lời mẫu: "Gốc" là đợt chạy trên tọa độ địa lý thô, chưa chuẩn hóa. Ở đợt đó RIME và Hybrid chỉ 4/5 seed khả thi, nên trung bình gốc tính trên 4 seed, sau chuẩn hóa tính trên 5. Chốt: so sánh trước và sau vì thế không hoàn toàn cùng mẫu, và bảng chưa ghi chú điều này.
Nguồn: BC D188–193; comparison_norm_vs_unnorm.csv; 04 mục C số 26

**B112. Sau chuẩn hóa, tỷ lệ lượt khả thi của COA giảm từ 0,205 xuống 0,105. Vì sao? (Nguyệt)**
Vị trí: BC D188; Bảng 3.5 (D191)
Trả lời mẫu: Nhóm em chưa phân tích kỹ, chỉ có giả thuyết chưa kiểm. Trên miền chuẩn hóa, các bước "tranh hang" và "kiếm ăn" của COA nhảy khá xa so với hành lang khả thi hẹp, nên hay ra khỏi vùng khả thi. Chốt: dù vậy nhiên liệu trung bình của COA vẫn giảm từ 60,77 xuống 60,24 t, và số seed dưới R01 tăng từ 1 lên 3.
Nguồn: BC D188, D191; comparison_norm_vs_unnorm.csv; 03 Q231 (giả thuyết: [CHƯA CÓ NGUỒN])

**B113. Hai đợt trước và sau chuẩn hóa chỉ khác nhau ở chuẩn hóa thôi, hay còn khác gì? (Thùy)**
Vị trí: Bảng 3.5 (D189)
Trả lời mẫu: Theo tài liệu, hai đợt cùng N, cùng số lượt chấm, cùng seed và cùng quần thể khởi tạo; khác biệt ghi nhận là bật miền chuẩn hóa. Chốt: nhóm em không có nhật ký thay đổi chi tiết hơn, nên không loại trừ hết các khác biệt nhỏ khác.
Nguồn: comparison_norm_vs_unnorm.csv; tag preliminary-results-v1, -v2; 03 Q137

### Chương 3 – 3.5 Thảo luận và hạn chế

**B114. "17 lượt khả thi" ở mục 3.5 đếm từ đâu ra? (Thùy)**
Vị trí: BC D199
Trả lời mẫu: Là 15 lượt khởi tạo có thông tin, tức 3 thuật toán nhân 5 seed, đều khả thi, cộng 2 lượt ngẫu nhiên khả thi là COA và RIME seed 1. Chốt: trên 17 lượt này, sóng lớn nhất dọc tuyến là 1,42 m.
Nguồn: BC D171–175, D198–199; 03 Q153

**B115. Ngoài các hạn chế đã ghi, còn giới hạn nào nhóm biết mà báo cáo chưa nêu? (Ngũ)**
Vị trí: BC D195–200 (mục 3.5); D210–213
Trả lời mẫu: Có ạ. Dòng chảy ngang bị bỏ qua, thời tiết lấy theo ô gần nhất chứ không nội suy, và dòng chảy hết dữ liệu từ 00:00 ngày 14/10. Với 300 lượt chấm các đường chưa hội tụ, và nhóm mới kiểm tái lập trên một lượt. Chốt: mã COA, RIME cũng là bản điều chỉnh so với mã gốc.
Nguồn: 03 Q174; 04 mục B Q240; repro_comparison.json; hybrid.py

### Phần III – Kết luận, đóng góp, hạn chế, hướng phát triển

**B116. Kết luận viết "dòng chảy thuận giúp tuyến Hybrid rút ngắn thời gian hành trình". Rút được bao nhiêu phút? (Thùy)**
Vị trí: BC D206
Trả lời mẫu: Khoảng 37 phút ạ. Trung bình R01 chạy 62,69 giờ, Hybrid 62,08 giờ, chênh khoảng 0,61 giờ; nhân 0,95 t mỗi giờ ra khoảng 0,58 t. Chốt: mức này đến từ cả cự ly và dòng chảy, theo phân rã ước lượng.
Nguồn: BC D123, D172; 03 Q150

**B117. "Đối chiếu 542 số liệu trên 99 tệp nguồn" làm thế nào? (Thùy)**
Vị trí: BC D209
Trả lời mẫu: Script dò các con số trong 99 tệp kết quả và tài liệu STEP 4, rồi đối chiếu từng số với log gốc; thành viên nhóm rà lại số không khớp. Phạm vi không gồm bản Word nộp. Chốt: còn 3 số chưa truy vết tự động là 3,114, 79,55 s và 1.000.000, chi tiết ở câu B006.
Nguồn: BC D209; S4\work\step_4_8\review_notes\VERIFY_numbers.md; 03 Q165

**B118. Hạn chế nêu tuyến có thể cách bờ khoảng 1,2 NM. Vậy cần vùng đệm bao nhiêu, dữ liệu độ sâu lấy ở đâu? (Ngũ)**
Vị trí: BC D212; D217
Trả lời mẫu: Nhóm em chưa chốt con số vùng đệm hay nguồn độ sâu. Hướng dự kiến là dùng dữ liệu độ sâu dạng lưới công khai như GEBCO, ngưỡng theo mớn nước tàu và một vùng đệm vài hải lý quanh bờ. Chốt: con số cụ thể chưa có, cần tài liệu hàng hải để chọn.
Tránh nói: "Vùng đệm 5 NM là chuẩn."
Nguồn: BC D212, D217; test_cases_report.md (TC03 1,20 NM); 03 Q173, Q175 [CHƯA CÓ NGUỒN]

**B119. Hướng phát triển "mở rộng đa thời điểm khởi hành": bao nhiêu ngày, mùa nào, khi nào làm? (Ngũ)**
Vị trí: BC D216
Trả lời mẫu: Theo thuyết minh, nội dung 3 làm trong tháng 06–08/2027, dự kiến 2 tuyến và 3 mức thời tiết. Trong đó cần ít nhất một kịch bản sóng trên 2 m, ví dụ mùa gió Đông Bắc. Chốt: nhóm em chưa chọn ngày cụ thể.
Nguồn: thuyetminh.txt D58–63; BC D216; 03 Q235, Q276 (ngày cụ thể: [CHƯA CÓ NGUỒN])

**B120. Nếu thêm mô hình giảm tốc do sóng gió như hướng phát triển, kết quả hiện tại có còn giữ không? (Nguyệt)**
Vị trí: BC D217; D211
Trả lời mẫu: Chưa biết ạ. Khi đó nhiên liệu không còn chỉ tỷ lệ với thời gian, và tuyến xa bờ hay gần bờ có thể đổi thứ hạng tùy sóng gió. Chốt: kết quả hiện tại chỉ đúng trong mô hình công suất cố định có dòng chảy, nhóm em không khẳng định cho mô hình đầy đủ.
Nguồn: BC D211, D217; ship.json (limitations) [CHƯA CÓ NGUỒN]

**B121. Q-learning trong hướng phát triển sẽ giúp tìm tuyến khả thi từ khởi tạo ngẫu nhiên bằng cách nào? (Ngũ)**
Vị trí: BC D218
Trả lời mẫu: Ý tưởng là để thuật toán tự chọn dùng COA hay RIME theo tình trạng tìm kiếm, thay vì chia cố định 50/50. Đây mới là định hướng, nhóm em chưa có bằng chứng nó giải quyết được việc khởi tạo ngẫu nhiên. Chốt: cần thử song song cả khởi tạo theo hành lang ven bờ và tăng số lượt chấm.
Tránh nói: "Q-learning sẽ giải quyết vấn đề random."
Nguồn: BC D218; pilot_config.yaml; 03 Q107, Q108 [CHƯA CÓ NGUỒN]

### Tài liệu tham khảo

**B122. Danh mục tài liệu trình bày theo chuẩn trích dẫn nào? (Ngũ)**
Vị trí: BC D220–237
Trả lời mẫu: Chưa theo một chuẩn thống nhất ạ: có mục để tên bài trước tác giả, có mục thiếu tập, trang. Chốt: nhóm em sẽ chuyển sang một chuẩn, APA hoặc IEEE, và bổ sung DOI.
Nguồn: BC D221–237; 03 Q258

**B123. Tài liệu [6] về COA thiếu tập, trang. Thông tin đầy đủ là gì? (Ngũ)**
Vị trí: BC D226
Trả lời mẫu: Bài của Jia, Rao, Wen và Mirjalili năm 2023 trên Artificial Intelligence Review, tập 56 (Suppl 2), trang 1919–1979, DOI 10.1007/s10462-023-10567-4. Báo cáo ghi thiếu tên phụ, tập và trang. Chốt: nhóm em sẽ bổ sung đầy đủ.
Nguồn: scope.txt D41; S4\src\algorithms\coa.py dòng 4–7 (docstring có tên đầy đủ và DOI); 04 mục A Q247

**B124. [10] và [12] đều ghi năm 2026, số 85. Nhóm đã kiểm hai bài này tồn tại và đúng số chưa? (Ngũ)**
Vị trí: BC D230, D232
Trả lời mẫu: Chưa ạ. Dự án chưa lưu bản PDF hay đường dẫn của hai bài này. Chốt: nhóm em sẽ kiểm lại số tạp chí, trang và lưu bản gốc; trong lúc đó không trích chi tiết nội dung hai bài.
Nguồn: BC D230, D232; 03 Q259 [CHƯA CÓ NGUỒN]

**B125. [13] ghi "kỷ yếu hội nghị quốc tế, 2013" mà không có tên hội nghị. Đó là hội nghị nào? (Ngũ)**
Vị trí: BC D233
Trả lời mẫu: Báo cáo thiếu tên hội nghị, nơi xuất bản và trang, và dự án không lưu thông tin này. Chốt: nhóm em sẽ tra lại để bổ sung, hoặc bỏ nếu không xác minh được.
Nguồn: BC D233 [CHƯA CÓ NGUỒN]

### Phụ lục (thành tích, minh chứng, Bảng PL.1, đường dẫn)

**B126. Phụ lục 1.1 ghi bài báo "Không có", nhưng hôm nay nhóm nói có abstract hội nghị. Vậy thế nào? (Ngũ)**
Vị trí: Phụ lục 1.1 (D240–241)
Trả lời mẫu: Lúc nộp hồ sơ ngày 06/12 abstract chưa nộp, nên ghi "Không có" là đúng thời điểm đó. Sau đó nhóm em đã nộp abstract tiếng Anh cho hội nghị iCDID và đang chờ kết quả. Chốt: chỉ khi được chấp nhận và in trong kỷ yếu mới tính là công bố.
Tránh nói: "Nhóm đã có bài báo hội nghị."
Nguồn: BC D241, D243; thông tin mới 10/12/2026; ext\abstract.txt

**B127. Abstract viết "by exploiting favorable currents", mạnh hơn kết luận thận trọng của báo cáo. Nhóm đứng về câu nào? (Ngũ)**
Vị trí: Phụ lục 1.1 (D240–241); đối chiếu D206
Trả lời mẫu: Nhóm em đứng về kết luận của báo cáo ạ. Trong phạm vi khởi tạo quanh tuyến tham chiếu, Hybrid tinh chỉnh được khoảng 1%, và theo phân rã ước lượng phần chênh chủ yếu gắn với dòng chảy dọc tuyến. Chốt: chính abstract cũng nêu khởi tạo ngẫu nhiên hiếm khi ra tuyến khả thi và cỡ mẫu còn nhỏ.
Nguồn: ext\abstract.txt; BC D206; 04 mục C số 12

**B128. Repo GitHub có chứa dữ liệu không? Người ngoài muốn chạy lại cần gì? (Nguyệt)**
Vị trí: Phụ lục 2 (D247–251)
Trả lời mẫu: Không có dữ liệu thô ạ, chỉ có tệp hướng dẫn dữ liệu. Người chạy lại phải tự tải ERA5, Copernicus Marine, Natural Earth theo sổ đăng ký nguồn, cài Python và thư viện, rồi chạy script. Chốt: repo còn thiếu tệp requirements.txt liệt kê thư viện, nhóm em sẽ bổ sung.
Nguồn: S4\.gitignore; S4\README.md; 03 Q169; 04 mục C số 35

**B129. Các đường dẫn Drive và GitHub đã mở công khai và cập nhật bản mới nhất chưa? (Ngũ)**
Vị trí: Phụ lục 2 (D246–251)
Trả lời mẫu: Nhóm em sẽ tự kiểm bằng trình duyệt ẩn danh trước buổi bảo vệ. Theo máy cục bộ, repo STEP 4 còn 2 commit chưa đẩy lên, còn step3 cần kiểm trực tiếp trên GitHub. Chốt: nếu hội đồng mở không được, nhóm sẽ gửi lại đường dẫn sau buổi bảo vệ.
Nguồn: git status S4; 04 mục B Q205; 04 mục C số 22 (trạng thái công khai: [CHƯA CÓ NGUỒN])

**B130. Bảng PL.1 ghi thuật toán "Hoàn thành một phần". Phần nào chưa xong? (Ngũ)**
Vị trí: Bảng PL.1 dòng 3 (D258)
Trả lời mẫu: Phần cài đặt đã xong, chạy đủ 21/21 lượt. Phần chưa đạt là tìm tuyến khả thi khi không có tuyến tham chiếu: khởi tạo ngẫu nhiên chỉ 2/6 lượt khả thi, Hybrid 0/2. Chốt: ghi "một phần" để phản ánh đúng kết quả đó.
Nguồn: BC D198, D258; 03 Q214

**B131. PL.1 ghi video "khoảng 3p". Video dài chính xác bao nhiêu, có đúng yêu cầu 3–5 phút không? (Ngũ)**
Vị trí: Bảng PL.1 dòng 5 (D260)
Trả lời mẫu: Video dài 3 phút 31 giây, nằm trong khung 3–5 phút của Ban tổ chức. Cảnh bảng điều khiển trong video là hình minh họa, chưa phải ứng dụng chạy thật. Chốt: video trình bày kết quả mô hình và đúng yêu cầu thời lượng.
Nguồn: 04 mục A Q226 (ffprobe 211,33 s); BC D245, D260; 03 Q196


## Thống kê

**Tổng số câu: 131** (B001–B131). Số câu có đánh dấu [CHƯA CÓ NGUỒN] ở dòng Nguồn (toàn bộ hoặc một phần lý do): **34**.

| Người | Số câu | Phạm vi chính |
|---|---|---|
| Ngũ | 27 | Bìa, cam đoan, lý do chọn đề tài, tài liệu, Bảng 1.1, giới hạn, hướng phát triển, TLTK, phụ lục |
| Nguyệt | 67 | Dữ liệu, Evaluator, mô hình tàu, CO₂, RouteAdapter, hàm phạt, COA/RIME/Hybrid, tham số (K, [−1, 1], N, σ, 50/50, 5 NM, 30 NM, Vincenty) |
| Thùy | 37 | Bảng 3.1–3.5, Hình 3.1–3.3, Pilot, seed, phân rã, thống kê, thời gian chạy |
| **Tổng** | **131** | |

- **Ngũ:** B001, B002, B004, B015, B017, B018, B020, B022, B028, B035, B036, B037, B038, B039, B115, B118, B119, B121, B122, B123, B124, B125, B126, B127, B129, B130, B131.
- **Nguyệt:** B003, B005, B007, B008, B009, B010, B011, B013, B014, B016, B019, B021, B023, B024, B025, B026, B027, B029, B030, B031, B032, B040–B057, B059, B060, B061, B062, B064, B065, B066, B068–B073, B075–B078, B080, B082, B083, B086, B088, B095, B096, B097, B112, B120, B128.
- **Thùy:** B006, B012, B033, B034, B058, B063, B067, B074, B079, B081, B084, B085, B087, B089–B094, B098–B111, B113, B114, B116, B117.
- **[CHƯA CÓ NGUỒN] (34):** B003, B009, B015, B017, B022, B025, B027, B029, B030, B037, B047, B051, B064, B067, B068, B069, B075, B079, B080, B082, B085, B089, B094, B096, B097, B101, B112, B118, B119, B120, B121, B124, B125, B129.

Ghi chú cân bằng: Nguyệt nhiều câu nhất vì phần lớn câu "tại sao chọn tham số" thuộc mô hình và thuật toán. Khi tập, Ngũ có thể đỡ các câu B025, B029, B075 (lý do thiết kế, nhóm trưởng chốt) nếu Nguyệt quá tải.

## 10 câu khó nhất (nên tập trả lời trước)

1. **B013** – "COA chưa đi sâu" mâu thuẫn với benchmark 4,10e-16 (Nguyệt).
2. **B059** – Hướng dẫn yêu cầu rủi ro sóng tác động thứ hạng, nhưng vi phạm mềm không vào điểm (Nguyệt).
3. **B085** – Rosenbrock: trung vị RIME tốt hơn COA, kết luận "COA tốt hơn cả ba hàm" chưa chặt (Thùy).
4. **B074** – Ba con số thời gian 6–7 s, 10,21 s, 9–16 s/FE (Thùy).
5. **B110** – Sai số dữ liệu dòng chảy có thể lớn hơn mức chênh 0,58 t (Thùy).
6. **B004** – "Kiểm toán độc lập" trong lời cam đoan và việc dùng AI (Ngũ).
7. **B103** – Hình 3.3 chọn seed tốt nhất, seed 9999 có sẵn 4 tuyến khả thi (Thùy).
8. **B029** – Vì sao 5 waypoint khi R01 có 9 và rút gọn thì cắt đất (Nguyệt).
9. **B030** – Vì sao [−1, 1] mà không [0, 1] (Nguyệt).
10. **B086** – COA có xu hướng kéo về gốc tọa độ (Nguyệt).


# PHẦN B – SOI VIDEO GIỚI THIỆU

### [Mở bài: nghịch lý đường thẳng, 00:00–00:32]

**V001. Vì sao nhóm chọn tuyến Hải Phòng → Cái Mép mà không phải tuyến khác? (Ngũ)**
Vị trí: 00:04–00:10 · "Từ Hải Phòng vào Cái Mép, nhìn trên bản đồ thì chỉ cần kẻ một đường thẳng"
Trả lời mẫu: Nhóm chọn tuyến Bắc – Nam nối hai cụm cảng lớn, mà đường thẳng giữa hai cảng lại cắt qua đất liền nên tuyến đi được phải men theo bờ. Như vậy bài toán đủ khó để thử thuật toán tìm tuyến khả thi. Chốt: đây là lựa chọn của nhóm, chưa có tài liệu, và nhóm chưa phân tích lưu lượng tàu thực tế trên tuyến này.
Hỏi bồi: "Có số liệu bao nhiêu chuyến mỗi năm không?" → Chưa có ạ, nhóm chưa thu thập số liệu này.
Tránh nói: "Đây là tuyến đông tàu nhất Việt Nam."
Nguồn: [BC D55, D69–71]; [03A dòng 45–49] (lý do thực tiễn ghi CHƯA CÓ NGUỒN) — lý do chọn tuyến [CHƯA CÓ NGUỒN] ngoài các dòng trên.

**V002. Sao video mở bằng con số 612 hải lý, không giới thiệu tên đề tài và nhóm trước? (Ngũ)**
Vị trí: 00:04–00:10 · "chỉ cần kẻ một đường thẳng: 612 hải lý."
Trả lời mẫu: Nhóm muốn người xem thấy ngay mâu thuẫn: đường ngắn nhất trên bản đồ lại không đi được, nên mới cần tìm tuyến. 612 hải lý là cự ly đường tròn lớn ghi trong Bảng 2.2 của báo cáo. Chốt: tên ba thành viên và giảng viên hướng dẫn được đặt ở thẻ cuối video.
Nguồn: [KB4 dòng 13] ("bỏ câu giới thiệu nhóm M06 ở mở bài"), [KB4 dòng 87]; [BC D122].

**V003. "Đường thẳng" ở đây là đường gì? Trên bản đồ phẳng thì đường tròn lớn đâu phải đường thẳng. (Nguyệt)**
Vị trí: 00:04–00:10 · "chỉ cần kẻ một đường thẳng: 612 hải lý."
Trả lời mẫu: Đó là đường tròn lớn nối thẳng hai đầu, dài 612,40 hải lý. Bộ chấm (Evaluator) đo cự ly này trên mô hình Trái Đất WGS84 bằng phương pháp Vincenty. Trên hình nhóm vẽ một nét thẳng cho dễ nhìn. Chốt: "đường thẳng" là cách nói phổ thông, nét vẽ chỉ minh họa, còn con số lấy từ bộ chấm.
Hỏi bồi: "Nét vẽ lệch đường tròn lớn bao nhiêu?" → Nhóm chưa đo độ lệch này, chỉ dùng con số của bộ chấm.
Nguồn: [BC D118, D122]; [SC dòng 180]; S4\src\evaluator\route_geometry.py dòng 114–179, 463 ("Vincenty inverse on WGS84 ellipsoid"); độ lệch nét vẽ [CHƯA CÓ NGUỒN].

**V004. Video nói đường thẳng "xuyên qua đất liền tới 76 lần", trên hình chỉ thấy vài dấu X. 76 lần ở đâu ra? (Nguyệt)**
Vị trí: 00:11–00:17 · "Nó xuyên qua đất liền tới 76 lần." (chữ trên hình: "76 · lần cắt qua đất liền")
Trả lời mẫu: Đính chính: video nói chưa đúng, 76 là số vi phạm cứng, không phải 76 lần cắt đất. Trong đó có 1 lỗi cắt đất tính cho cả tuyến, còn 75 trên 124 điểm mẫu rơi vào ô đất nên thiếu dữ liệu thời tiết. Chốt: câu đúng là "đường thẳng cắt qua đất liền, bộ chấm ghi 76 vi phạm cứng".
Hỏi bồi: "Vậy nó cắt đất mấy đoạn?" → Bộ chấm gộp lại thành một lỗi cắt đất. Trên hình, phần nằm trên đất là một đoạn liền, từ khoảng 34% đến 99% chiều dài tuyến.
Tránh nói: "Cắt đất 76 lần."
Nguồn: [BC D122]; [04C mục 1]; S4\work\step_4_3\logs\great_circle_eval.json (geometry.sample_count 124); [SC dòng 185]; [GEO dòng 4] (CROSS = [0,342; 0,994]).

**V005. Sao điểm thiếu dữ liệu thời tiết lại bị tính là vi phạm cứng, sao không bỏ qua điểm đó? (Nguyệt)**
Vị trí: 00:11–00:17 · "Tiếc là không con tàu nào đi được đường ấy."
Trả lời mẫu: Vì sóng là dữ liệu bắt buộc: thiếu sóng thì không kiểm được ngưỡng an toàn, và tuyến có thể "lách" qua vùng không có số liệu. Thiếu dòng chảy thì nhẹ hơn, bộ chấm coi tốc độ so với đáy bằng tốc độ qua nước. Chốt: tuyến chỉ khả thi khi không còn vi phạm cứng nào về đất liền hay dữ liệu thời tiết.
Nguồn: [BC D112–114, D143]; [03A câu C.2-1].

**V006. Đường thẳng 612, R01 779,6: tàu phải đi xa hơn khoảng 27%. Có hợp lý không, và có tuyến khả thi nào ngắn hơn nhiều không? (Thùy)**
Vị trí: 00:18–00:23 · "uốn theo bờ biển, dài 779,6 hải lý."
Trả lời mẫu: Hợp lý ạ. Đường thẳng xuyên qua đất liền, còn tuyến đi được phải vòng ra biển nên dài thêm 167,2 hải lý, khoảng 27%. R02 ngắn hơn, 631,37 hải lý, nhưng cắt đất nên bị loại. Chốt: tuyến khả thi ngắn nhất nhóm ghi nhận dài 766,85 hải lý, chỉ ngắn hơn R01 khoảng 13 hải lý.
Nguồn: [BC D122–125]; [04C mục 5].

**V007. Lần chạy tốt nhất 58,29 tấn ở phút 2:16 có tuyến dài bao nhiêu? Nếu ngắn hơn 779,6 thì câu "R01 là tuyến đi được ngắn nhất" ở 0:18 có sai không? (Ngũ)**
Vị trí: 00:18–00:23 · "Tuyến đi được ngắn nhất là R01" (chữ trên hình: "R01, ngắn nhất đi được")
Trả lời mẫu: Đính chính: câu đó trong video chưa đúng. Lần tốt nhất dài 769,79 hải lý, ngắn hơn R01 khoảng 9,8 hải lý, và trong dữ liệu có 7 tuyến khả thi ngắn hơn R01. Chốt: nói đúng là "R01 là tuyến ven bờ khả thi nhóm dựng thủ công để làm mốc".
Hỏi bồi: "Vậy sao video vẫn nói thế?" → Kịch bản duyệt chỉ viết tàu phải uốn theo bờ biển; khi chỉnh lời đọc cuối, câu bị đổi thành "ngắn nhất" và nhóm không phát hiện. Đó là lỗi của nhóm.
Tránh nói: "Video chỉ nói cho dễ hiểu."
Nguồn: [SRT 3, 18]; [KB4 dòng 30]; [SJ mục M03]; [SC dòng 186]; [04C mục 5, 6]; [03A dòng 979].

**V008. Vì sao so với R01 do nhóm tự dựng, mà không so với tuyến tàu chạy thực tế (dữ liệu AIS, tuyến khuyến nghị)? (Ngũ)**
Vị trí: 00:18–00:23 · "Tuyến đi được ngắn nhất là R01: uốn theo bờ biển"
Trả lời mẫu: Vì nhóm chưa có dữ liệu tuyến tàu chạy thực tế. Nhóm dựng R01 thủ công dọc bờ, bộ chấm kiểm không có vi phạm nào. Do R01 là mốc nhóm tự đặt, mức giảm chỉ có nghĩa trong mô hình, không phải so với cách tàu đang chạy. Chốt: so với tuyến thực tế là hướng mở rộng.
Hỏi bồi: "Video gọi R01 là 'tuyến chuẩn' ở 2:00, chuẩn theo ai?" → Đính chính: R01 chỉ là tuyến tham chiếu của nhóm, không phải tuyến chuẩn của ngành.
Nguồn: [BC D118, D123]; [SRT 16]; dữ liệu AIS [CHƯA CÓ NGUỒN] (dự án không có tài liệu nào nhắc).

**V009. Giả thuyết "tuyến xa hơn mà đốt ít hơn" nhóm lấy từ đâu? (Ngũ)**
Vị trí: 00:24–00:32 · "Hay có tuyến xa hơn, nhưng gặp dòng chảy và thời tiết thuận hơn, nên tàu lại đốt ít hơn?"
Trả lời mẫu: Đây là ý tưởng nền của định tuyến theo thời tiết trong các tổng quan nhóm tham khảo: tuyến tốt là tuyến tính cả môi trường biển, không nhất thiết ngắn nhất. Nhóm đặt nó thành câu hỏi để kiểm. Chốt: đây là giả thuyết để thử, không phải điều đã biết.
Hỏi bồi: "Trong mô hình của nhóm, 'thời tiết thuận' là yếu tố nào?" → Đính chính: chỉ có dòng chảy dọc tuyến làm đổi tốc độ và nhiên liệu; gió chưa vào công thức, sóng chỉ để kiểm ngưỡng. Nói đúng là "dòng chảy thuận".
Nguồn: [BC D53, D57]; [BC D112–113]; [03A dòng 134].

**V010. Sao chọn nhiên liệu làm thước đo, mà không chọn thời gian hay cự ly? (Nguyệt)**
Vị trí: 00:24–00:32 · "liệu tuyến ngắn nhất đi được đã là tuyến tiết kiệm nhiên liệu nhất?"
Trả lời mẫu: Vì mục tiêu đề tài là nhiên liệu và CO₂. Nhưng công suất và suất tiêu hao nhiên liệu đều cố định, tàu đốt khoảng 0,95 tấn mỗi giờ, nên nhiên liệu tỷ lệ thẳng với thời gian chạy. Chốt: trong mô hình hiện tại, giảm nhiên liệu cũng là giảm thời gian hành trình, mô hình chưa tính lực cản.
Tránh nói: "Tuyến tiết kiệm nhiên liệu nhất." Nói "nhiên liệu ước tính thấp nhất".
Nguồn: [BC D112, D116]; [PC mục 3]; [04C mục 15].


### [Sản phẩm và người dùng, 00:33–01:01]

**V011. Video nói "Crayfish và RIME", sau đó lại nói "COA". Người xem dễ tưởng có ba thuật toán. Crayfish và COA là một? (Ngũ)**
Vị trí: 00:33–00:43 · "ghép hai thuật toán lấy cảm hứng từ thiên nhiên: Crayfish và RIME."
Trả lời mẫu: Là một ạ. COA là viết tắt của Crayfish Optimization Algorithm, thuật toán tôm hùm đất của Jia và cộng sự năm 2023. Video gọi tên tiếng Anh ở mở bài, sang phần thuật toán mới dùng chữ viết tắt. Chốt: lẽ ra nên nói "Crayfish, tức COA" ngay từ đầu.
Nguồn: [SRT 5, 12]; [BC D18, D99, D226].

**V012. Nói cho người không chuyên: "ghép hai thuật toán" nghĩa là gì? (Ngũ)**
Vị trí: 00:33–00:43 · "nhóm chúng tôi làm một công cụ chọn lộ trình, ghép hai thuật toán"
Trả lời mẫu: Cả hai thuật toán đều thử cùng lúc nhiều tuyến, chấm điểm từng tuyến rồi dịch dần về phía tuyến tốt. "Ghép" nghĩa là trong 20 tuyến thử, nửa này đi theo luật của COA, nửa kia theo luật của RIME. Chốt: hai nửa dùng chung tuyến tốt nhất đang có.
Nguồn: [BC D99–100, D134–138, D166].

**V013. "Công cụ chọn lộ trình" cụ thể gồm những phần nào, người dùng chạy nó thế nào? (Nguyệt)**
Vị trí: 00:33–00:43 · "làm một công cụ chọn lộ trình"
Trả lời mẫu: Hiện là bộ mã Python gồm dữ liệu đã chuẩn hóa, phần đổi 10 con số thành tuyến có 5 điểm trung gian, bộ chấm, và ba thuật toán COA, RIME, Hybrid. Người dùng chạy bằng script, chưa có giao diện, và cần một tuyến mẫu để khởi đầu. Chốt: gọi là nguyên mẫu nghiên cứu thì đúng hơn "công cụ".
Nguồn: [BC D69, D132, D140]; [04C mục 14].

**V014. Video nói công cụ "biết thích ứng với thời tiết". Nếu đổi ngày khởi hành thì tuyến có tự thay đổi không? Đã thử chưa? (Ngũ)**
Vị trí: 00:33–00:43 · "Công cụ này biết thích ứng với thời tiết."
Trả lời mẫu: Đính chính: nói "biết thích ứng" là quá. Bộ chấm đọc dữ liệu theo thời điểm nên về nguyên tắc đổi ngày thì tuyến tốt nhất sẽ khác, nhưng nhóm mới chạy một ngày khởi hành là 10/10/2024. Chốt: nói đúng là "công cụ tính dòng chảy theo dữ liệu thời tiết của ngày khởi hành".
Tránh nói: "Công cụ tự né thời tiết xấu."
Nguồn: [BC D71, D213]; [04C mục 14].

**V015. 59,55 tấn là số đo thật hay ước tính? Ước tính bằng cách nào? (Nguyệt)**
Vị trí: 00:44–00:53 · "ước tính tốn 59,55 tấn nhiên liệu, và thải 185,45 tấn CO₂."
Trả lời mẫu: Là ước tính từ mô hình tàu, không phải số đo. R01 dài 779,60 hải lý, tàu chạy mất khoảng 62,69 giờ. Mỗi giờ đốt 0,95 tấn, suy từ công suất 5000 kW và suất tiêu hao 190 g/kWh. Chốt: 62,69 giờ nhân 0,95 tấn ra khoảng 59,55 tấn.
Hỏi bồi: "Đã so với nhiên liệu tàu thật chưa?" → Chưa ạ, mô hình chưa hiệu chuẩn với số liệu vận hành.
Nguồn: [BC D112, D123, D143, D183].

**V016. CO₂ 185,45 tấn mà nhiên liệu chỉ 59,55 tấn. Sao khí thải lại nặng gấp ba nhiên liệu? (Thùy)**
Vị trí: 00:44–00:53 · "và thải 185,45 tấn CO₂."
Trả lời mẫu: Vì khi đốt, carbon trong nhiên liệu kết hợp với oxy của không khí thành CO₂, nên khối lượng CO₂ lớn hơn nhiên liệu. Mô hình dùng hệ số 3,114 tấn CO₂ cho mỗi tấn dầu HFO. Chốt: 59,55 nhân 3,114 ra khoảng 185,4 tấn.
Nguồn: [BC D110, D116]; phần giải thích hóa học là kiến thức chung [CHƯA CÓ NGUỒN trong dự án].

**V017. Video nói công cụ dành cho hãng tàu và điều độ cảng. Nhóm đã hỏi ai trong số đó chưa? (Ngũ)**
Vị trí: 00:53–01:01 · "Công cụ dành cho người lập kế hoạch hành trình, như hãng tàu hay điều độ cảng"
Trả lời mẫu: Đính chính: đây là người dùng nhóm hình dung, nhóm chưa khảo sát ai. Nhóm chưa có ý kiến của hãng tàu hay cảng về nhu cầu và cách dùng. Chốt: nói đúng là "người dùng nhóm hướng tới là người lập kế hoạch hành trình, nhóm chưa khảo sát".
Hỏi bồi: "Điều độ cảng có lập tuyến biển không?" → Nhóm chưa tìm hiểu kỹ quy trình này, sẽ xác minh khi khảo sát người dùng.
Nguồn: [KB4 dòng 39] (ghi chú "chưa khảo sát ai"), [KB4 dòng 91].

**V018. Hãng tàu lớn đã có phần mềm định tuyến thời tiết thương mại. Công cụ của nhóm hơn gì? (Ngũ)**
Vị trí: 00:53–01:01 · "cần một tuyến vẫn đi được, mà nhiên liệu và CO₂ ước tính đều thấp hơn."
Trả lời mẫu: Nhóm không so với phần mềm thương mại và không nói là hơn. Phần nhóm làm được là một bộ khung chấm tuyến mở, chạy lại cho cùng kết quả, cho một tuyến nội địa. Trên khung đó nhóm thử ghép COA với RIME. Chốt: nhóm chỉ nói về phần mình đã làm.
Nguồn: [BC D79, D208]; thông tin về phần mềm thương mại [CHƯA CÓ NGUỒN].


### [Dữ liệu và bộ chấm điểm, 01:02–01:33]

**V019. Ba nguồn dữ liệu có độ phân giải khác nhau. Ghép lại bằng cách nào? (Nguyệt)**
Vị trí: 01:02–01:10 · "đường bờ biển của Natural Earth, gió và sóng của ERA5, dòng chảy của Copernicus Marine."
Trả lời mẫu: Nhóm không nội suy. Tuyến được chia thành các điểm mẫu cách nhau tối đa 5 hải lý; tại mỗi điểm, bộ chấm lấy ô dữ liệu gần nhất theo vị trí và thời điểm. Lưới gió 0,25°, sóng 0,5°, dòng chảy 1/12° và là trung bình ngày. Chốt: mỗi nguồn được tra riêng tại cùng một điểm mẫu.
Hỏi bồi: "Dòng chảy trung bình ngày có bỏ mất dòng triều không?" → Có ạ, biến thiên trong ngày bị làm trơn, nên phần đóng góp của dòng chảy chỉ nên xem là xu hướng.
Nguồn: [03A dòng 245, 257, 262–265]; [04C mục 13]; [BC D113].

**V020. Ba nguồn dữ liệu này có được phép dùng tự do không? (Nguyệt)**
Vị trí: 01:02–01:10 · "Chúng tôi dùng ba nguồn dữ liệu"
Trả lời mẫu: Có ạ, theo sổ đăng ký nguồn của nhóm. ERA5 dùng giấy phép CC-BY 4.0, Copernicus Marine theo giấy phép dịch vụ của họ, Natural Earth là public domain; thẻ cuối video có ghi ba nguồn. Chốt: báo cáo chưa có mục tài liệu riêng cho ba bộ dữ liệu, nhóm sẽ bổ sung.
Nguồn: [04C mục 27] (source_register); [SC dòng 641].

**V021. Sao dùng dữ liệu tháng 10/2024 mà không dùng dự báo cho một chuyến sắp chạy? (Nguyệt)**
Vị trí: 01:02–01:10 · "gió và sóng của ERA5"
Trả lời mẫu: ERA5 là dữ liệu tái phân tích, tức thời tiết đã xảy ra, nên hợp để thử nghiệm và chạy lại ra cùng kết quả. Ngày 10/10/2024 được chọn vì nằm trong khoảng dữ liệu đã tải, không vì lý do khí tượng. Chốt: dùng dữ liệu dự báo là bước cần làm nếu ứng dụng thật.
Nguồn: [BC D71]; [03A Q013, dòng 88–94].

**V022. Trên hình: gió thiếu 0%, sóng 49,0%, dòng chảy 50,5%. Sao gió không thiếu mà sóng lại thiếu? (Thùy)**
Vị trí: 01:10–01:17 · "Sóng và dòng chảy thiếu khoảng một nửa số ô."
Trả lời mẫu: Vì gió ở độ cao 10 m có giá trị ở mọi nơi, kể cả trên đất liền, còn sóng và dòng chảy chỉ có trên mặt biển. Khung dữ liệu có gần một nửa là đất liền nên hai lớp này thiếu khoảng một nửa. Chốt: sóng thiếu 49,00%, dòng chảy 50,46%, theo bảng kiểm dữ liệu; báo cáo chưa ghi tỷ lệ này.
Nguồn: [SC dòng 322]; [04C mục 33]; [BC D142].

**V023. Lưới sóng 0,5° khá thô. Tàu đi sát bờ có thể rơi vào ô "đất" và bị loại oan không? (Nguyệt)**
Vị trí: 01:10–01:17 · "đó là đất liền, không có biển để đo." (hình lưới ô tô xám)
Trả lời mẫu: Thường không bị loại oan, nhưng có sai lệch. Ô sóng rộng khoảng 30 hải lý, nên nếu ô gần nhất là đất, bộ chấm lấy ô biển gần nhất trong vòng 30 hải lý; không có ô nào mới tính lỗi cứng. Cái giá là sóng sát bờ có thể lấy từ ô khá xa, ở Cái Mép cách khoảng 25 hải lý. Chốt: nhóm chưa đo riêng ảnh hưởng này.
Nguồn: S4\src\evaluator\weather.py dòng 21, 135–176; scenario.yaml dòng 63–66; S3\outputs\step3_part_a_results.json (wave_radius_sensitivity); [BC D113]; mức ảnh hưởng [CHƯA CÓ NGUỒN].

**V024. "Bộ chấm điểm cố định" nghĩa là gì, sao phải cố định? (Nguyệt)**
Vị trí: 01:17–01:24 · "Rồi nhóm dựng một bộ chấm điểm cố định, gọi là Evaluator."
Trả lời mẫu: Cố định nghĩa là mã và cấu hình của bộ chấm được khóa bằng một tag Git trước khi chạy thuật toán. Nhờ vậy ba thuật toán được chấm bằng cùng một thước đo. Chốt: nhóm không chỉnh luật chấm sau khi thấy kết quả.
Nguồn: [BC D79, D86, D106].

**V025. Video nói chỉ có cắt đất mới bị loại. Vậy 75 điểm thiếu thời tiết của đường thẳng thuộc loại cửa nào? (Nguyệt)**
Vị trí: 01:25–01:33 · "Cắt qua đất liền là bị loại ngay."
Trả lời mẫu: Đính chính: video nói thiếu, cửa cứng có hai luật. Một là cắt qua đất liền, hai là điểm mẫu thiếu dữ liệu thời tiết bắt buộc; 75 điểm của đường thẳng thuộc luật thứ hai. Chốt: video chỉ kể luật đầu cho gọn, nên người xem khó nối với con số 76 ở mở bài.
Nguồn: [BC D122, D143]; [04C mục 1].

**V026. Video nói vượt ngưỡng sóng hay đường vòng thì "chỉ bị trừ điểm". Trừ bao nhiêu điểm? (Nguyệt)**
Vị trí: 01:25–01:33 · "sóng cao quá 2 mét, hay đường vòng quá 5%, thì chỉ bị trừ điểm."
Trả lời mẫu: Đính chính: video nói chưa đúng, không có trừ điểm. Với tuyến khả thi, điểm chỉ là nhiên liệu ước tính, còn vi phạm mềm được ghi thành cảnh báo đi kèm. Ví dụ R03 vượt ngưỡng đường vòng nhưng nhiên liệu vẫn là 64,63 tấn, không cộng thêm gì. Chốt: vi phạm mềm chỉ là cảnh báo.
Tránh nói: "Trừ ít điểm thôi."
Nguồn: [BC D116, D125]; [04C mục 3] (evaluator.py dòng 386–388).

**V027. "Đường vòng quá 5%" là 5% so với cái gì? (Nguyệt)**
Vị trí: 01:25–01:33 · "hay đường vòng quá 5%"
Trả lời mẫu: So với cự ly R01. Tuyến dài hơn 1,05 lần R01, tức trên 818,58 hải lý, thì bị cảnh báo đường vòng. Ví dụ R03 dài 822,73 hải lý nên có một cảnh báo. Chốt: mốc 5% tính theo R01.
Hỏi bồi: "R01 vừa là mốc, vừa là thước đo đường vòng, vừa là nguồn khởi tạo, có bị vòng vo không?" → Có tính vòng ạ. Nhưng vi phạm mềm không vào điểm, nên nó chỉ đổi nhãn cảnh báo, không đổi kết quả tối ưu.
Nguồn: [03A dòng 455, 525–534]; [BC D125].

**V028. Ngưỡng sóng 2 mét lấy theo tiêu chuẩn nào? (Nguyệt)**
Vị trí: 01:25–01:33 · "Còn sóng cao quá 2 mét"
Trả lời mẫu: Không theo tiêu chuẩn nào ạ. Đây là giả định của nhóm để minh họa ràng buộc sóng, chưa khảo sát độ nhạy; báo cáo cũng ghi là "ngưỡng giả định". Chốt: ngưỡng thực tế phụ thuộc loại tàu và điều kiện khai thác.
Tránh nói: "Theo quy định IMO."
Nguồn: [03A dòng 1714–1718] (scenario.yaml ghi "group_assumption"); căn cứ tiêu chuẩn [CHƯA CÓ NGUỒN].


### [Thuật toán, 01:34–01:59]

**V029. Ẩn dụ tôm hùm "trời nóng thì chui vào hang": trong bài toán tuyến tàu, "nhiệt độ", "hang", "thức ăn" là gì? (Nguyệt)**
Vị trí: 01:34–01:42 · "Trời nóng thì nó chui vào hang, còn vừa phải thì nó đi kiếm ăn"
Trả lời mẫu: Các khái niệm này không có nghĩa vật lý. "Nhiệt độ" là số ngẫu nhiên từ 20 đến 35: trên 30 thì tránh nóng hoặc tranh hang, từ 30 trở xuống thì đi kiếm ăn. Trong cài đặt của nhóm, "hang" và "thức ăn" đều là tuyến tốt nhất hiện có. Chốt: mỗi con tôm là một tuyến, tức 10 con số.
Nguồn: [BC D99, D132]; S4\src\algorithms\hybrid.py dòng 63–66; [04C mục 20]; 04 mục B Q240.

**V030. Video nói RIME "giỏi nhất ở việc tinh chỉnh". Nhóm đo được điều đó, hay lấy từ bài báo gốc? (Nguyệt)**
Vị trí: 01:42–01:49 · "Nó giỏi nhất ở việc tinh chỉnh quanh một lời giải đã tốt."
Trả lời mẫu: Đính chính: đó là thiết kế theo bài báo gốc, nhóm chưa làm thí nghiệm tách riêng. Có một dấu hiệu gián tiếp: trong Hybrid, lần cải thiện cuối thuộc nửa RIME ở 4/5 lần chạy, nhưng các tuyến khởi tạo quanh tuyến mẫu lại nằm hết ở nửa COA. Chốt: nói đúng là "RIME được thiết kế để tinh chỉnh".
Nguồn: [BC D100]; [04C mục 18].

**V031. RIME "giỏi tinh chỉnh" mà trung bình lại tốn nhiều nhất, 61,34 tấn. Có mâu thuẫn không? (Thùy)**
Vị trí: 01:42–01:49 · "Thứ hai là RIME, mô phỏng cách băng sương hình thành." (đối chiếu 02:00)
Trả lời mẫu: Không mâu thuẫn ạ. Trung bình của RIME bị một lần chạy 64,66 tấn kéo lên, còn lần tốt nhất của RIME là 58,41 tấn và RIME đứng đầu ở seed 100. Tỷ lệ lượt chấm khả thi của RIME cũng cao nhất, 0,260. Chốt: với 5 lần chạy, chưa đủ để xếp hạng chắc chắn.
Nguồn: [BC D171, D180, D185].

**V032. Quần thể chia đôi cố định hay ngẫu nhiên? Sao là 50/50 mà không 70/30? (Nguyệt)**
Vị trí: 01:49–01:54 · "quần thể chia đôi, một nửa đi theo COA, một nửa đi theo RIME."
Trả lời mẫu: Chia cố định: nửa đầu quần thể dùng luật COA, nửa sau dùng luật RIME. Tỷ lệ 50/50 là cấu hình mặc định, đây là giả định của nhóm, chưa khảo sát độ nhạy. Chốt: thử tỷ lệ khác như 70/30 là việc nên làm tiếp.
Nguồn: [BC D136]; S4\src\configs\pilot_config.yaml (coa_ratio 0.5); lý do chọn 50/50 [CHƯA CÓ NGUỒN].

**V033. "Chia sẻ tuyến tốt nhất" để làm gì? Người xem không chuyên sẽ không hiểu. (Ngũ)**
Vị trí: 01:55–01:59 · "Hai nhóm liên tục chia sẻ tuyến tốt nhất cho nhau"
Trả lời mẫu: Hai nhóm cùng nhìn vào một tuyến tốt nhất từ trước đến giờ. Nhóm nào tìm ra tuyến tốt hơn thì tuyến đó được cập nhật ngay, và nhóm kia dùng nó làm hướng đi ở bước sau. Chốt: giống hai đội tìm đường dùng chung một bảng ghi kỷ lục.
Nguồn: [BC D137]; S4\src\algorithms\hybrid.py.

**V034. "Cả hai chỉ được chấm 300 lần": mỗi nhóm 300 hay tổng 300? Hybrid có được nhiều lượt hơn COA, RIME không? (Nguyệt)**
Vị trí: 01:55–01:59 · "và cả hai chỉ được chấm 300 lần."
Trả lời mẫu: Đính chính: video nói chưa rõ, đó là tổng 300 lần chấm cho cả quần thể Hybrid, hai nửa đếm chung, không phải mỗi nửa 300. COA và RIME chạy riêng cũng được 300 lần mỗi thuật toán. Chốt: ba thuật toán có cùng số lần chấm.
Nguồn: [BC D143, D163].

**V035. Sao video dùng hình tôm hùm, bông tuyết thay vì sơ đồ thuật toán? (Ngũ)**
Vị trí: 01:34–01:49 · "Thứ nhất là COA, mô phỏng tôm hùm đất." (hình tôm hùm, mặt trời, hang, bông tuyết)
Trả lời mẫu: Video dành cho người xem phổ thông trong khoảng 3,5 phút, nên nhóm dùng hình gắn với tên thuật toán cho dễ nhớ. Mô tả các bước nằm ở mục 1.2 và 2.4 của báo cáo, công thức chi tiết nằm trong mã nguồn. Chốt: hình để nhớ tên, chi tiết kỹ thuật nằm trong báo cáo.
Nguồn: [KB4 dòng 54–55]; [BC D99–100, D134–138]; lý do chọn hình [CHƯA CÓ NGUỒN] ngoài kịch bản.

### [Kết quả, 02:00–02:50]

**V036. Sao so Hybrid với COA và RIME chạy riêng? (Nguyệt)**
Vị trí: 02:00–02:09 · "RIME dùng 61,34 tấn. COA dùng 60,24 tấn."
Trả lời mẫu: Để xem việc ghép có lợi hơn từng thành phần chạy riêng không. Cả ba được so trong cùng điều kiện: cùng bộ chấm, cùng 300 lần chấm, cùng bộ tuyến khởi đầu ở mỗi lần chạy. Chốt: nhóm chưa so với thuật toán nào khác ngoài hai thành phần.
Nguồn: [BC D166, D205].

**V037. Biểu đồ cột ghi "trục bắt đầu từ 57 t". Cắt trục làm chênh lệch trông lớn hơn thực tế, sao lại vẽ vậy? (Thùy)**
Vị trí: 02:00–02:09 · "Còn tuyến chuẩn R01 là 59,55." (biểu đồ 4 cột)
Trả lời mẫu: Đúng ạ, nếu trục bắt đầu từ 0 thì bốn cột gần như bằng nhau, cao nhất và thấp nhất chỉ chênh 2,36 tấn, khoảng 4%. Nhóm cắt trục để thấy rõ thứ tự và có ghi chú ở góc biểu đồ. Chốt: nên đọc theo số, Hybrid thấp hơn R01 0,58 tấn, gần 1%.
Nguồn: [SC dòng 464]; [BC D170–172].

**V038. Tiêu đề biểu đồ ghi "trung bình (5 lần chạy)". R01 cũng chạy 5 lần à? (Thùy)**
Vị trí: 02:00–02:09 · "Còn tuyến chuẩn R01 là 59,55." (chữ trên hình: "tấn nhiên liệu trung bình (5 lần chạy)")
Trả lời mẫu: Đính chính: không ạ. R01 là tuyến cố định, chấm một lần được 59,55 tấn; chỉ ba thuật toán mới là trung bình 5 lần chạy. Chốt: tiêu đề lẽ ra nên ghi thêm "R01: giá trị cố định".
Nguồn: [SC dòng 463, 465]; [BC D123, D170–172].

**V039. Video chỉ đưa số trung bình. Độ lệch giữa các lần chạy của từng thuật toán là bao nhiêu? (Thùy)**
Vị trí: 02:00–02:16 · "Hybrid thấp nhất: 58,98 tấn"
Trả lời mẫu: Độ lệch chuẩn của COA là 1,58 tấn, RIME 2,55, Hybrid 0,87. Hybrid có dải kết quả hẹp nhất, từ 58,29 đến 60,43 tấn, còn RIME từ 58,41 đến 64,66. Chốt: video bỏ độ lệch cho gọn, nhưng thiếu nó thì người xem dễ tin mức chênh hơn thực tế.
Nguồn: [BC D170–172].

**V040. "Thấp hơn R01 ở 4/5 lần chạy": còn COA và RIME thì thấp hơn R01 mấy lần? (Thùy)**
Vị trí: 02:09–02:16 · "và thấp hơn R01 ở 4/5 lần chạy."
Trả lời mẫu: COA thấp hơn R01 ở 3/5 lần, RIME 1/5 lần, Hybrid 4/5 lần. Con số này khác với số lần Hybrid đứng đầu trong ba thuật toán, cũng là 4/5, vì ở seed 100 RIME đứng đầu. Chốt: Hybrid là thuật toán thấp hơn R01 nhiều lần nhất.
Nguồn: [BC D170–172] (cột "Lượt < R01"), [BC D180].

**V041. "Hybrid thấp nhất" là thấp nhất về trung bình hay ở mọi lần chạy? (Thùy)**
Vị trí: 02:09–02:16 · "Hybrid thấp nhất: 58,98 tấn"
Trả lời mẫu: Thấp nhất về trung bình ạ. Lần tốt nhất của ba thuật toán rất sát nhau: Hybrid 58,29, RIME 58,41, COA 58,91 tấn. Xét từng lần chạy, Hybrid đứng đầu 4/5, còn ở seed 100 thì RIME tốt hơn. Chốt: "thấp nhất" là theo trung bình, không phải mọi lần.
Nguồn: [BC D170–172, D180].

**V042. Câu này vừa nói "lần chạy tốt nhất" vừa nói "trung bình". Nếu tính CO₂ theo lần tốt nhất thì bao nhiêu? (Thùy)**
Vị trí: 02:16–02:27 · "Lần chạy tốt nhất chỉ còn 58,29 tấn nhiên liệu. Còn trung bình, CO₂ ước tính giảm"
Trả lời mẫu: 58,29 tấn là lần tốt nhất, còn 183,65 tấn CO₂ là trung bình 5 lần chạy. Nếu tính theo lần tốt nhất thì CO₂ khoảng 181,5 tấn. Chốt: thẻ trên hình có ghi "tốt nhất" và "trung bình", nhưng lời đọc đi nhanh nên dễ lẫn.
Hỏi bồi: "Giảm CO₂ bao nhiêu phần trăm?" → Giảm 1,80 tấn, khoảng 0,97%, đúng bằng tỷ lệ giảm nhiên liệu.
Nguồn: [SC dòng 511–513]; [BC D172, D180]; 181,5 t là phép tính lại từ [BC D180].

**V043. Tuyến Hybrid "782 hải lý" là tuyến nào? Tuyến tốt nhất 58,29 tấn có dài hơn R01 không? (Thùy)**
Vị trí: 02:27–02:37 · "tuyến Hybrid lại dài hơn một chút, 782 hải lý so với 779,6."
Trả lời mẫu: Đính chính: 782 hải lý là cự ly trung bình của 5 lần chạy, không phải một tuyến cụ thể. Tuyến tốt nhất 58,29 tấn dài 769,79 hải lý, ngắn hơn R01; phần giảm của nó khoảng 0,78 tấn do ngắn hơn và 0,49 tấn do dòng chảy. Chốt: "dài hơn mà đốt ít hơn" chỉ đúng với trung bình 5 lần chạy.
Tránh nói: "Tuyến tốt nhất dài hơn R01."
Nguồn: [BC D186]; [04C mục 6]; [03A dòng 947, 979].

**V044. Đường Hybrid trên bản đồ nằm ngoài khơi R01. Đó là tuyến thật thuật toán tìm ra? (Thùy)**
Vị trí: 02:27–02:50 · "Nhưng nó biết tận dụng dòng thuận tốt hơn." (bản đồ: R01 và đường thứ hai lệch ra biển)
Trả lời mẫu: Đính chính: không ạ, đó là đường minh họa, vẽ lệch ra khơi để người xem phân biệt với R01; góc màn hình có nhãn "minh họa kết quả". Tuyến thật của từng thuật toán nằm ở Hình 3.3 trong báo cáo. Chốt: lẽ ra nên ghi "đường minh họa" ngay cạnh nét vẽ.
Nguồn: [SC dòng 13] (chú thích trong mã: "illustrative… not the real optimiser output"), [SC dòng 509, 517]; [BC D178].

**V045. Mũi tên dòng chảy trên hình chỉ sang ngang, còn tàu đi về phía nam. Vậy dòng "thuận" theo hướng nào? (Nguyệt)**
Vị trí: 02:37–02:50 · "Dòng chảy thuận dọc tuyến Hybrid trung bình 0,6 hải lý một giờ" (mũi tên trên bản đồ)
Trả lời mẫu: Mũi tên chỉ là ký hiệu, không vẽ theo hướng dòng thật. Trong mô hình, "thuận" là phần dòng chảy cùng hướng đi của tàu, cộng vào 12 hải lý/giờ: trung bình +0,600 trên tuyến Hybrid và +0,436 trên R01. Chốt: thuận là theo hướng tàu đi, không theo mũi tên trên hình.
Nguồn: [SC dòng 518, 529]; [BC D112, D183, D186].

**V046. "Nó biết tận dụng dòng thuận": thuật toán có nhìn thấy dòng chảy ở đâu không, hay chỉ trúng ngẫu nhiên? (Nguyệt)**
Vị trí: 02:27–02:37 · "Nhưng nó biết tận dụng dòng thuận tốt hơn."
Trả lời mẫu: Thuật toán không nhìn bản đồ dòng chảy. Nó chỉ nhận con số nhiên liệu từ bộ chấm rồi giữ lại tuyến tốn ít hơn, nên dòng chảy tác động gián tiếp qua con số đó. Chốt: chữ "biết" trong video là cách nói hình tượng.
Nguồn: [BC D116, D132, D137]; [04C mục 12].

**V047. Chênh nhau 0,16 hải lý mỗi giờ nghe rất nhỏ. Sao lại ra được 0,78 tấn? (Thùy)**
Vị trí: 02:37–02:50 · "so với 0,44 của R01."
Trả lời mẫu: Vì hành trình kéo dài khoảng 62 giờ. Tàu nhanh hơn khoảng 1,3% so với đáy, nên trên 782,15 hải lý thì đến sớm khoảng 0,82 giờ. Chốt: 0,82 giờ nhân 0,95 tấn mỗi giờ ra khoảng 0,78 tấn.
Nguồn: [BC D186]; phép tính: 782,15/12,436 − 782,15/12,600 ≈ 0,82 h.

**V048. "Nhờ vậy nhiên liệu giảm khoảng 1%": 1% so với cái gì, và có phải chỉ nhờ dòng chảy? (Thùy)**
Vị trí: 02:37–02:50 · "Nhờ vậy nhiên liệu giảm khoảng 1%."
Trả lời mẫu: Đính chính: 1% là so với R01, tức 0,58 trên 59,55 tấn, tính trên trung bình 5 lần chạy. Theo phân rã ước lượng, dòng chảy góp −0,78 tấn, còn cự ly dài hơn cộng thêm 0,20 tấn. Phần dòng chảy là phần dư và dữ liệu dòng là trung bình ngày. Chốt: nói "chủ yếu gắn với dòng chảy" thì đúng hơn "nhờ dòng chảy".
Nguồn: [BC D183, D186]; [04C mục 12].

**V049. Con dấu "−1% mỗi chuyến": nhóm mới thử một ngày khởi hành, sao lại nói "mỗi chuyến", rồi "cộng dồn"? (Ngũ)**
Vị trí: 02:37–02:50 · "Mỗi chuyến nghe thì ít, nhưng tuyến chạy thường xuyên thì khoản đó cộng dồn."
Trả lời mẫu: Đính chính: 1% là kết quả của một ngày khởi hành, 10/10/2024, trung bình 5 lần chạy. Ngày khác dòng chảy khác, mức giảm có thể khác hoặc không có; nhóm không có số chuyến hay giá nhiên liệu để tính cộng dồn. Chốt: nói đúng là "trong kịch bản đã thử, nhiên liệu ước tính giảm khoảng 1%".
Tránh nói: "Mỗi năm tiết kiệm được … tấn."
Nguồn: [SC dòng 531, 534]; [BC D71, D213]; [04C mục 17].

**V050. Video chỉ nói nhiên liệu. Tỷ lệ tìm được tuyến khả thi và thời gian chạy máy thì sao? (Thùy)**
Vị trí: 02:00–02:50 (toàn cảnh kết quả) · "Hybrid thấp nhất: 58,98 tấn"
Trả lời mẫu: Hybrid không dẫn đầu về tỷ lệ lượt chấm ra tuyến khả thi: RIME 0,260, Hybrid 0,235, COA 0,105. Thời gian hành trình trung bình của Hybrid là 62,08 giờ, R01 là 62,69 giờ. Chốt: mỗi lượt chạy 300 lần chấm mất khoảng 45 đến 81 phút máy.
Nguồn: [BC D123, D170–172]; [04C mục 21]; [04_check, Q004] (runtime 2683,7–4852,2 s).


### [Giới hạn, 02:51–03:09]

**V051. Video nói "các lần chạy đều khởi tạo gần R01", nhưng báo cáo có 2 lần khởi tạo ngẫu nhiên. Sao video không nhắc? (Ngũ)**
Vị trí: 02:51–02:58 · "Các lần chạy đều khởi tạo gần tuyến R01"
Trả lời mẫu: Đính chính: video nói chưa đầy đủ. Năm lần chạy chính chỉ khởi tạo một nửa quần thể quanh tuyến dựng từ R01, nửa còn lại ngẫu nhiên. Có thêm 2 lần khởi tạo ngẫu nhiên hoàn toàn: Hybrid 0/2 tìm được tuyến khả thi, COA và RIME mỗi thuật toán 1/2. Chốt: câu 0/2 bị cắt khi rút gọn video, đó là câu lẽ ra phải giữ.
Tránh nói: "Khởi tạo ngẫu nhiên không quan trọng."
Nguồn: [BC D166, D198]; [KB4 dòng 11, 93]; [04C mục 4].

**V052. "Khởi tạo gần R01" nghĩa là gì? Người xem không chuyên sẽ không hiểu chữ "khởi tạo". (Ngũ)**
Vị trí: 02:51–02:58 · "Các lần chạy đều khởi tạo gần tuyến R01"
Trả lời mẫu: Khởi tạo là bộ tuyến thử ban đầu, trước khi thuật toán bắt đầu sửa. "Gần R01" nghĩa là một nửa số tuyến ban đầu được tạo bằng cách xê dịch ngẫu nhiên 5 điểm trung gian của tuyến ven bờ, lệch khoảng 0,3°. Chốt: giống như đưa trước cho người tìm đường một bản đồ phác.
Nguồn: [BC D166].

**V053. "Hành lang biển" là gì? (Ngũ)**
Vị trí: 02:51–02:58 · "chưa phải bằng chứng thuật toán tự tìm ra hành lang biển."
Trả lời mẫu: Hành lang biển là dải biển tàu đi được mà không cắt đất. Ở đây là dải ven bờ từ vịnh Bắc Bộ xuống vùng biển Cái Mép. Chốt: nhóm nói thuật toán "chưa tự tìm ra" vì khi không có tuyến mẫu, Hybrid chưa tìm được tuyến khả thi nào, 0/2 lần.
Nguồn: [BC D197–198].

**V054. Tự nêu giới hạn ngay trong video có làm giảm giá trị sản phẩm không? Sao nhóm làm vậy? (Ngũ)**
Vị trí: 02:51–03:09 · "Phạm vi thử nghiệm cũng còn hẹp"
Trả lời mẫu: Nhóm muốn người xem hiểu đúng mức của kết quả: đây là thử nghiệm thăm dò, không phải công cụ dẫn đường. Khi kết quả đi kèm giới hạn, hội đồng đánh giá được đúng phần nhóm đã làm. Chốt: video vẫn còn vài chỗ nói quá, nhóm đã liệt kê để đính chính.
Nguồn: [KB4 dòng 89] ("vì đó là sự thật cần nói với ban giám khảo"); [BC D195–197].

**V055. "Năm lần chạy": sao chỉ năm? (Ngũ)**
Vị trí: 02:59–03:05 · "một ngày khởi hành, sóng êm, năm lần chạy"
Trả lời mẫu: Vì chi phí tính toán. Mỗi lượt 300 lần chấm mất 45 đến 81 phút, 21 lượt cộng lại khoảng 22 giờ máy; nhóm chạy song song 6 tiến trình. Hướng dẫn của đề tài đặt tối thiểu 5 seed cho thăm dò. Chốt: tăng số lần chạy là việc đầu tiên trong hướng phát triển.
Nguồn: [BC D131, D216]; S4\output\step_4_5\05_Preliminary_Results.csv (tổng runtime_s 79.737,6 s = 22,15 h); run_step4_5_main.py dòng 151 (--workers 6); HD4 bảng tham số ("tối thiểu 5 seed thăm dò", 04 Q131).

**V056. "Tàu mẫu" là tàu gì, bao nhiêu TEU? Trên hình vẽ tàu container. (Nguyệt)**
Vị trí: 02:59–03:05 · "và một con tàu mẫu đơn giản." (chữ trên hình: "1 tàu mẫu đơn giản")
Trả lời mẫu: Tệp cấu hình gắn nhãn tàu hàng rời Handysize 40.000 DWT, không phải tàu container, nên không có số TEU. Nhãn này không vào công thức; mô hình chỉ dùng tốc độ 12 hải lý/giờ, công suất 5000 kW, suất tiêu hao 190 g/kWh. Chốt: hình tàu container chỉ là minh họa, không khớp nhãn cấu hình, nhóm nhận chỗ này chưa nhất quán.
Tránh nói: "Đây là tàu container cỡ … TEU."
Nguồn: S4\src\configs\ship.json (name "Handysize Bulk Carrier 40,000 DWT"; deadweight "not used directly in the fuel equation"); [BC D72, D109–112]; [SC dòng 187, 554].

**V057. Phút 0:53 nói công cụ dành cho hãng tàu, phút 3:05 lại nói không dùng để dẫn đường thực tế. Hai câu này có mâu thuẫn không? (Ngũ)**
Vị trí: 03:05–03:09 · "Kết quả này chỉ phục vụ nghiên cứu, không dùng để dẫn đường thực tế."
Trả lời mẫu: Không mâu thuẫn nếu tách hai giai đoạn: người lập kế hoạch hành trình là người dùng nhóm hướng tới lâu dài, còn hiện tại đây là nguyên mẫu nghiên cứu. Mô hình còn thiếu độ sâu đáy biển, vùng đệm an toàn ven bờ và lực cản sóng gió. Chốt: câu ở 0:53 lẽ ra nên nói rõ chữ "hướng tới".
Nguồn: [SRT 7, 23]; [BC D211–215].


### [Hướng phát triển và kết, 03:09–03:31]

**V058. Video nêu ba hướng phát triển; báo cáo còn Q-learning, độ sâu đáy biển, vùng đệm ven bờ. Sao video bỏ, và nhóm ưu tiên việc nào trước? (Ngũ)**
Vị trí: 03:09–03:14 · "Hướng phát triển: thử thêm nhiều ngày, thời tiết xấu hơn, và làm ứng dụng web."
Trả lời mẫu: Video gộp cho ngắn. Báo cáo có bốn hướng: thêm ngày, thời tiết xấu và thêm lần chạy; bổ sung vùng đệm ven bờ, độ sâu và hiệu chỉnh tốc độ theo sóng gió; thử Q-learning để tìm tuyến từ khởi tạo ngẫu nhiên; và ứng dụng web. Chốt: thứ tự ưu tiên theo đúng thứ tự trong báo cáo.
Nguồn: [BC D216–219]; [KB4 dòng 81] ("bỏ Q-learning"); thứ tự ưu tiên [CHƯA CÓ NGUỒN] ngoài thứ tự liệt kê.

**V059. Thử "thời tiết xấu hơn": nếu sóng trên 2 m chỉ là cảnh báo và tốc độ không giảm theo sóng, thì thuật toán có lý do gì để né sóng? (Ngũ)**
Vị trí: 03:09–03:14 · "thử thêm nhiều ngày, thời tiết xấu hơn"
Trả lời mẫu: Với cấu hình hiện tại thì không có: vi phạm sóng không vào điểm và tốc độ không giảm khi gặp sóng. Muốn thử thời tiết xấu có ý nghĩa, phải đưa sóng vào điểm hoặc thêm mô hình giảm tốc theo sóng gió, việc sau đã nêu trong hướng phát triển. Chốt: chỉ đổi sang ngày bão mà giữ luật chấm cũ thì chưa đủ.
Tránh nói: "Gặp bão thì công cụ tự né."
Nguồn: [BC D116, D211, D217]; [04C mục 3].

**V060. Câu kết "đường ngắn nhất không phải lúc nào cũng là đường tốt nhất": kết quả của nhóm có đủ để nói câu đó không, khi lần chạy tốt nhất lại ngắn hơn R01? (Ngũ)**
Vị trí: 03:14–03:24 · "Đường ngắn nhất, không phải lúc nào cũng là đường tốt nhất."
Trả lời mẫu: Chỉ ủng hộ một phần. Trung bình 5 lần chạy, Hybrid dài hơn R01 2,55 hải lý mà tốn ít hơn 0,58 tấn, nhưng lần tốt nhất lại ngắn hơn R01. Tương quan giữa cự ly và nhiên liệu là 0,977, tức cự ly vẫn là yếu tố chính. Chốt: câu kết nên hiểu là câu hỏi đặt ra, chưa phải kết luận.
Tránh nói: "Nhóm đã chứng minh tuyến dài hơn tốt hơn."
Nguồn: [BC D186]; [04C mục 6, 12]; [03A dòng 979, 1037].

**V061. Câu kết lại nhắc "tuyến ngắn nhất đi được", trên hình ghi "R01 · ngắn nhất đi được". Nhóm đính chính thế nào? (Ngũ)**
Vị trí: 03:14–03:24 · "Ngay cả tuyến ngắn nhất đi được cũng chưa chắc tiết kiệm nhất."
Trả lời mẫu: Đính chính: thay bằng "Ngay cả tuyến ven bờ khả thi nhóm dùng làm mốc cũng chưa chắc có nhiên liệu ước tính thấp nhất." Đây là cùng lỗi với câu ở 0:18. Chốt: dùng "nhiên liệu ước tính thấp nhất" thay cho "tiết kiệm nhất", vì nhiên liệu trong mô hình chỉ phản ánh thời gian chạy.
Nguồn: [SRT 25]; [SC dòng 612]; [04C mục 5, 15].

**V062. Video không đọc tên nhóm, tên chỉ hiện ở vài giây cuối. Vì sao? (Ngũ)**
Vị trí: 03:24–03:31 · "Chúng tôi xin cảm ơn thầy cô đã lắng nghe." (thẻ cuối: tên ba thành viên, giảng viên hướng dẫn, nguồn nhạc, nguồn dữ liệu)
Trả lời mẫu: Nhóm chọn vào thẳng vấn đề để dành thời lượng cho nội dung. Tên ba thành viên, giảng viên hướng dẫn ThS. Nguyễn Hải Yến, nguồn nhạc và nguồn dữ liệu được đặt ở thẻ cuối. Chốt: nếu hội đồng thấy cần, nhóm sẽ thêm câu giới thiệu ở đầu trong bản sau.
Nguồn: [KB4 dòng 13, 83, 87]; [SC dòng 622–641].


### [Về chính video: bản đồ, giọng đọc, nhạc, cách dựng]

**V063. Bản đồ trong video có đảo Hải Nam nhưng không thể hiện Hoàng Sa, Trường Sa. Nhóm có lưu ý không? (Ngũ)**
Vị trí: 00:04–00:32 và các cảnh bản đồ về sau (khung bản đồ vẽ tay)
Trả lời mẫu: Nhóm nhận đây là thiếu sót trình bày. Bản đồ là khung dữ liệu nghiên cứu 105–111°E, 9–22°N, nên Hoàng Sa, Trường Sa ở phía đông kinh tuyến 111°E nằm ngoài khung, và hình không ghi chú điều này. Chốt: lẽ ra phải ghi "khung dữ liệu" trên hình; mọi bản đồ dùng ngoài nghiên cứu sẽ thể hiện đầy đủ chủ quyền.
Tránh nói: "Bản đồ chỉ minh họa nên không quan trọng."
Nguồn: [BC D142] (khung 9–22°N, 105–111°E); [GEO dòng 1, 5] (bản đồ 501×1000 đơn vị, khớp khung 6° × 13°); vị trí hai quần đảo là kiến thức địa lý chung [CHƯA CÓ NGUỒN trong dự án].

**V064. Giọng đọc là công cụ nào? Có được phép dùng cho bài dự thi không? (Ngũ)**
Vị trí: toàn video, ví dụ 00:04 · "Từ Hải Phòng vào Cái Mép"
Trả lời mẫu: Là giọng nam tiếng Việt NamMinhNeural, tạo bằng công cụ edge-tts; lời đọc do nhóm viết và duyệt. Thông báo số 3 không có quy định về giọng đọc. Chốt: nhóm chưa có văn bản xác nhận điều khoản sử dụng của giọng này, sẽ kiểm lại.
Tránh nói: "Giọng này hoàn toàn miễn phí bản quyền" (chưa kiểm).
Nguồn: D:\vibe coding\VIDEO\input\kich-ban\cai-thien-kich-ban.md dòng 37, 43; [KB4 dòng 5, 8]; [03A dòng 1337–1339]; điều khoản giọng đọc [CHƯA CÓ NGUỒN].

**V065. Giọng máy đọc số thập phân và tên tiếng Anh như "Copernicus", "Evaluator" có đọc sai chỗ nào không? Nhóm kiểm thế nào? (Ngũ)**
Vị trí: 01:02–01:24 · "dòng chảy của Copernicus Marine" / "gọi là Evaluator"
Trả lời mẫu: Bản lời đọc ghi số ra chữ, ví dụ "năm mươi chín phẩy năm mươi lăm", để máy đọc đúng; phụ đề vẫn giữ chữ số. Nhóm nghe lại và so với phụ đề. Chốt: nếu hội đồng nghe thấy chỗ nào đọc sai, nhóm xin ghi nhận và sửa.
Nguồn: [KB4 dòng 9]; D:\vibe coding\VIDEO\input\kich-ban\loi-doc-v4.json; biên bản nghe lại [CHƯA CÓ NGUỒN] (nhóm cần xác nhận đã nghe toàn bộ bản xuất).

**V066. Nhạc nền là bài gì, có bản quyền không? (Ngũ)**
Vị trí: toàn video; ghi công ở thẻ cuối 03:24–03:31
Trả lời mẫu: Nhạc nền của Kevin MacLeod (incompetech.com), giấy phép CC BY 4.0, được dùng nếu ghi công; thẻ cuối ghi "Brain Dance" và "Cloud Dancer". Chốt: nhóm dùng theo giấy phép có ghi công. (Trước khi thi: tệp ghi-cong-nhac.txt lại ghi "Mesmerizing Galaxy Loop", phải nghe lại bản xuất, chốt tên bài và sửa ghi công cho khớp.)
Tránh nói: tên bài khi chưa chốt.
Nguồn: [SC dòng 640]; D:\vibe coding\VIDEO\input\kich-ban\ghi-cong-nhac.txt dòng 1; D:\vibe coding\VIDEO\pieces\video-chinh\beats.json ("source": "Brain-Dance.mp3").

**V067. Sao chọn phong cách vẽ tay, con tàu có mắt có miệng, cho một đề tài kỹ thuật? (Ngũ)**
Vị trí: toàn video (nhân vật tàu ở góc trái, nền trang sổ tay)
Trả lời mẫu: Nhóm muốn người xem không chuyên theo được trong khoảng 3,5 phút, nên chọn hình vẽ tay đơn giản và một nhân vật dẫn chuyện. Bản nháp đầu dùng bản đồ 3D, sau đổi sang vẽ tay cho dễ đọc chữ và số. Chốt: hình vẽ là cách kể, số liệu vẫn lấy từ kết quả chạy.
Nguồn: D:\vibe coding\VIDEO\pieces\video-chinh\piece.json ("style": "sketchbook"); D:\vibe coding\VIDEO\input\kich-ban\storyboard.md dòng 1–20 (bản nháp 3D); lý do đổi phong cách [CHƯA CÓ NGUỒN].

**V068. Video dựng bằng phần mềm gì? Có dùng AI để tạo hình hay nội dung không? (Ngũ)**
Vị trí: toàn video
Trả lời mẫu: Hoạt hình được dựng bằng mã, bản đồ vẽ từ đường bờ Natural Earth, số liệu lấy từ kết quả chạy, giọng đọc là giọng tổng hợp. Nhóm có dùng trợ lý AI hỗ trợ viết mã dựng hình và soạn nháp kịch bản. Chốt: nội dung, số liệu và bản cuối do nhóm duyệt; vài câu chưa chính xác nhóm đã liệt kê để đính chính.
Tránh nói: "Nhóm tự vẽ tay toàn bộ" hoặc "Không dùng AI".
Nguồn: [GEO dòng 1]; D:\vibe coding\VIDEO\pieces\video-chinh\piece.json; D:\vibe coding\VIDEO\tools\animate\README.md; mức độ dùng AI [CHƯA CÓ NGUỒN] (nhóm phải tự xác nhận trước khi nói).

**V069. Thể lệ yêu cầu video có demo mô hình hoặc ứng dụng. Video của nhóm có demo không? (Ngũ)**
Vị trí: 02:16–02:50 · thẻ "minh họa kết quả" ở góc màn hình cảnh kết quả
Trả lời mẫu: Không có ứng dụng chạy trực tiếp. Cảnh kết quả là bản phác dựng từ số liệu thật, có ghi "minh họa kết quả", và nhóm coi đó là phần trình bày kết quả mô hình. Chốt: ứng dụng web chạy được là việc của giai đoạn sau.
Nguồn: D:\vibe coding\VIDEO\input\kich-ban\yeu_cau_video.md; [SC dòng 509]; [03A Q196].

**V070. Video dài 3 phút 31 giây, thể lệ cho tới 5 phút. Sao không dùng thêm thời gian để nói rõ những chỗ dễ hiểu sai? (Ngũ)**
Vị trí: toàn video (211,33 giây)
Trả lời mẫu: Nhóm đặt mục tiêu 3–4 phút nên cắt các chi tiết như công thức, thời gian chấm và kết quả khởi tạo ngẫu nhiên 0/2. Nhìn lại, câu 0/2 và câu giải thích 76 vi phạm lẽ ra nên giữ, vì đó là chỗ dễ hiểu sai nhất. Chốt: báo cáo ghi "khoảng 3 phút", số chính xác là 3 phút 31 giây.
Nguồn: [KB4 dòng 4, 11, 93]; [04C mục 24]; [BC D260].

**V071. Tóm lại, trong video có những câu nào nhóm muốn đính chính? (Ngũ)**
Vị trí: toàn video
Trả lời mẫu: Có sáu chỗ: "cắt đất 76 lần" là 76 vi phạm cứng; R01 chỉ là tuyến tham chiếu; vi phạm mềm chỉ cảnh báo, không trừ điểm; chỉ một nửa quần thể khởi tạo gần R01; "dài hơn mà đốt ít hơn" chỉ đúng trung bình 5 lần chạy; "cộng dồn mỗi chuyến" không có số liệu. Chốt: số nhiên liệu và CO₂ trong video khớp báo cáo.
Nguồn: [04C mục 1, 3, 4, 5, 6, 17]; bảng đính chính cuối tệp.


## Các câu trong video cần đính chính

| # | Mốc thời gian | Câu / chữ sai trong video | Câu nói đúng | Câu hỏi liên quan |
|---|---|---|---|---|
| 1 | 00:11–00:17 | "Nó xuyên qua đất liền tới 76 lần." + chữ "76 lần cắt qua đất liền" | "Đường thẳng cắt qua đất liền; bộ chấm ghi 76 vi phạm cứng: 1 lần cắt đất và 75 điểm thiếu dữ liệu thời tiết." | V004 |
| 2 | 00:18–00:23 | "Tuyến đi được ngắn nhất là R01" + chữ "R01, ngắn nhất đi được" | "R01 là tuyến ven bờ khả thi nhóm dựng làm mốc" (có 7 tuyến khả thi ngắn hơn) | V007 |
| 3 | 00:24–00:32 | "gặp dòng chảy và thời tiết thuận hơn" | "gặp dòng chảy thuận hơn" (gió không vào mô hình, sóng chỉ kiểm ngưỡng) | V009 |
| 4 | 00:33–00:43 | "Công cụ này biết thích ứng với thời tiết." | "Công cụ tính dòng chảy theo dữ liệu thời tiết của ngày khởi hành" (một ngày, sóng chưa vượt ngưỡng) | V014 |
| 5 | 00:53–01:01 | "Công cụ dành cho … hãng tàu hay điều độ cảng" | "Người dùng nhóm hướng tới là người lập kế hoạch hành trình; nhóm chưa khảo sát." | V017, V057 |
| 6 | 01:25–01:33 | "Cắt qua đất liền là bị loại ngay." (thiếu luật thứ hai) | "Cắt đất hoặc thiếu dữ liệu thời tiết bắt buộc là bị loại." | V025 |
| 7 | 01:25–01:33 | "… thì chỉ bị trừ điểm." | "… thì chỉ ghi cảnh báo, không trừ điểm." | V026 |
| 8 | 01:42–01:49 | "Nó giỏi nhất ở việc tinh chỉnh" | "RIME được thiết kế để tinh chỉnh" (chưa có thí nghiệm tách riêng) | V030 |
| 9 | 01:55–01:59 | "cả hai chỉ được chấm 300 lần" | "tổng cộng chỉ được chấm 300 lần, đếm chung cho cả hai nửa" | V034 |
| 10 | 02:00–02:09 | "tuyến chuẩn R01" + tiêu đề "trung bình (5 lần chạy)" gộp cả R01 | "tuyến tham chiếu R01, một giá trị cố định"; chỉ ba thuật toán là trung bình 5 seed | V008, V038 |
| 11 | 02:27–02:37 | "tuyến Hybrid lại dài hơn … nó biết tận dụng dòng thuận" (ngay sau số lần tốt nhất 58,29 t) | "Trung bình 5 lần, tuyến Hybrid dài hơn R01 2,55 hải lý; riêng lần tốt nhất lại ngắn hơn R01 9,8 hải lý." | V043, V046 |
| 12 | 02:27–02:50 | Đường Hybrid vẽ ngoài khơi trên bản đồ (không ghi là minh họa) | "Đường minh họa; tuyến thật ở Hình 3.3 báo cáo." | V044 |
| 13 | 02:37–02:50 | "Nhờ vậy nhiên liệu giảm khoảng 1%." | "Theo phân rã ước lượng, phần giảm khoảng 1% so với R01 chủ yếu gắn với dòng chảy dọc tuyến." | V048 |
| 14 | 02:37–02:50 | "tuyến chạy thường xuyên thì khoản đó cộng dồn" + con dấu "−1% mỗi chuyến" | "Trong kịch bản một ngày khởi hành đã thử, nhiên liệu ước tính giảm khoảng 1%." | V049 |
| 15 | 02:51–02:58 | "Các lần chạy đều khởi tạo gần tuyến R01" | "Năm lần chạy chính khởi tạo một nửa quần thể quanh tuyến dựng từ R01; hai lần khởi tạo ngẫu nhiên thì Hybrid chưa tìm được tuyến khả thi (0/2)." | V051 |
| 16 | 03:14–03:24 | "Ngay cả tuyến ngắn nhất đi được cũng chưa chắc tiết kiệm nhất." + chữ "R01 · ngắn nhất đi được" | "Ngay cả tuyến ven bờ nhóm dùng làm mốc cũng chưa chắc có nhiên liệu ước tính thấp nhất." | V061 |
| 17 | 03:14–03:24 | "Đường ngắn nhất, không phải lúc nào cũng là đường tốt nhất." (như kết luận) | Nói như câu hỏi mở: kết quả chỉ ủng hộ một phần (trung bình 5 seed; lần tốt nhất lại ngắn hơn R01) | V060 |
| 18 | 03:24–03:31 | Thẻ cuối ghi nhạc "Brain Dance" và "Cloud Dancer"; tệp ghi-cong-nhac.txt ghi "Mesmerizing Galaxy Loop" | Nghe lại bản xuất, chốt một tên bài, sửa ghi công cho khớp (chưa xác định bên nào sai) | V066 |
| 19 | 00:04–00:32 và các cảnh bản đồ | Bản đồ có đảo Hải Nam, không có Hoàng Sa, Trường Sa, không ghi là khung dữ liệu | Nói rõ "khung dữ liệu 105–111°E, 9–22°N"; bản đồ dùng ngoài nghiên cứu phải thể hiện đầy đủ chủ quyền | V063 |

Các số liệu nhiên liệu, CO₂, cự ly, 4/5, 8/8, 300 trong video đều khớp báo cáo; lỗi nằm ở cách diễn giải.

## Thống kê theo người

| Người | Số câu | Câu |
|---|---|---|
| Ngũ | 33 | V001, V002, V007, V008, V009, V011, V012, V014, V017, V018, V033, V035, V049, V051–V055, V057–V071 |
| Nguyệt | 23 | V003, V004, V005, V010, V013, V015, V019, V020, V021, V023–V030, V032, V034, V036, V045, V046, V056 |
| Thùy | 15 | V006, V016, V022, V031, V037–V044, V047, V048, V050 |
| **Tổng** | **71** | |

Số câu có phần "Đính chính:" trong câu trả lời: 20 (V004, V007, V014, V017, V025, V026, V030, V034, V038, V043, V044, V048, V049, V051, V061; cộng phần đính chính trong hỏi bồi của V008, V009; và V060, V063, V066 có hướng dẫn nói lại cho đúng). Bảng đính chính có 19 dòng.

## 5 câu khó nhất (nên tập trước)

1. **V060** (Ngũ): câu kết "đường ngắn nhất không phải lúc nào cũng là đường tốt nhất" trong khi lần chạy tốt nhất lại ngắn hơn R01 và tương quan cự ly – nhiên liệu là 0,977. Dễ bị dồn vào thế thông điệp chính của video không đứng vững.
2. **V059** (Ngũ): thử thời tiết xấu khi sóng chỉ là cảnh báo và tốc độ không giảm theo sóng, nên thuật toán không có lý do né sóng. Câu này chạm vào chữ "thích ứng thời tiết" trong tên đề tài.
3. **V007** (Ngũ): video nói R01 là tuyến đi được ngắn nhất, nhưng chính lần chạy tốt nhất của nhóm đã ngắn hơn. Phải nhận lỗi gọn, không giải thích vòng.
4. **V051** (Ngũ): video nói "đều khởi tạo gần R01" và cắt kết quả Hybrid 0/2 khi khởi tạo ngẫu nhiên. Hội đồng có thể hỏi tiếp là nhóm có cố giấu kết quả xấu không.
5. **V063** (Ngũ): bản đồ có đảo Hải Nam mà không có Hoàng Sa, Trường Sa. Không phải câu kỹ thuật nhưng nhạy cảm; trả lời phải nhận thiếu sót, không bào chữa.
