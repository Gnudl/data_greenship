# Bộ 60 câu ôn gọn – bảo vệ HDSC 2026

13:30, 12/12/2026, Hội trường C. Soạn 10/12/2026 từ 517 câu đã kiểm, đã gộp câu trùng. Ưu tiên câu giám khảo hay xoáy vào chỗ khó hiểu hoặc cần nhóm giải thích.

## Quy tắc trả lời
- Trả lời 2–3 câu đi thẳng vào ý, rồi một câu **Chốt**. Nói lời thường, không thuật ngữ cao siêu, không tâng bốc.
- Chỉ nói một hai con số, làm tròn khi đọc. Chỗ nhóm chưa làm hoặc chưa có tài liệu thì nói thẳng.
- Người trả lời đúng phần của mình; người khác chỉ bổ sung khi được nhường lời.

- ★ là 15 câu phải thuộc trước.

**Phân người:** Ngũ: 20 câu; Nguyệt: 22 câu; Thùy: 18 câu


## Bối cảnh và mục tiêu

**1. Vì sao nhóm chọn tuyến Hải Phòng → Cái Mép mà không chọn tuyến khác? (Ngũ)**
Giám khảo muốn kiểm: Đề tài có lý do thực tiễn hay chỉ chọn cho tiện.
Trả lời: Vì đây là tuyến ven biển Bắc – Nam nối hai cụm cảng lớn, và đường thẳng nối hai đầu cắt qua đất liền, hợp để kiểm khả năng tìm tuyến khả thi có ràng buộc. Nhóm em không có số liệu lưu lượng tàu hay so sánh với tuyến khác. Chốt: đây là lựa chọn của nhóm, chưa kiểm tính đại diện.
Mã gốc: B022, Q006, V001

**2. ★ Vì sao dùng COA và RIME, không dùng GA, PSO, hay A* trên lưới vốn cũng tránh được đất liền? Nhóm có chạy thử để so sánh không? (Ngũ)**
Giám khảo muốn kiểm: Lựa chọn thuật toán có căn cứ hay chỉ theo thuật toán mới.
Trả lời: Dijkstra, A* là nền của định tuyến nhưng khó xử lý ràng buộc đất liền và môi trường biển biến đổi phức tạp. COA và RIME có cách tìm khác nhau, và nhóm chưa thấy nghiên cứu nào ghép trực tiếp hai thuật toán này cho định tuyến tàu theo thời tiết. Chốt: nhóm chưa so với GA, PSO hay phương pháp cổ điển, đó là hướng phát triển.
Mã gốc: N2, Q012, Q011, B015, Q032

**3. ★ Ngoài việc ghép hai thuật toán có sẵn, nhóm tự đóng góp gì? "Chưa có nghiên cứu lai COA–RIME" là tra ở đâu, từ khóa gì? (Ngũ)**
Giám khảo muốn kiểm: Tính mới có thật và nhóm hiểu đóng góp của mình đến đâu.
Trả lời: Có hai điểm. Một là bộ khung chấm tuyến được khóa cố định, chạy lại cho cùng kết quả, đạt 8/8 kiểm thử. Hai là thử nghiệm thuật toán lai COA–RIME trên khung đó. Chốt: nhóm coi đây là bước đầu, chưa phải kết luận.
Mã gốc: N3, Q029, Q282, B017, Q030

**4. R01 do nhóm tự vẽ hay lấy từ tuyến tàu thật? Lấy một tuyến tự dựng làm mốc so sánh thì kết quả có khách quan không? (Ngũ)**
Giám khảo muốn kiểm: Mốc so sánh có đáng tin hay tự đặt cho dễ thắng.
Trả lời: R01 là tuyến ven biển nhóm dựng thủ công, được bộ chấm kiểm là đi được. Nó chỉ ngắn nhất trong ba tuyến thủ công: R02 cắt đất, R03 dài 822,73 hải lý. Trong dữ liệu có 7 tuyến khả thi ngắn hơn R01, như một lần chạy RIME dài 766,85 hải lý. Chốt: R01 là tuyến tham chiếu, không phải tuyến ngắn nhất.
Hỏi bồi: Có ạ, như vừa nói. Nhóm không đi tìm cự ly ngắn nhất, vì mục tiêu là nhiên liệu.
Mã gốc: N1, Q009, B062

**5. Kết quả chỉ chênh khoảng 1% và là tinh chỉnh quanh tuyến có sẵn; tên đề tài "tối ưu lộ trình… giảm tiêu hao nhiên liệu" có nói quá không? (Ngũ)**
Giám khảo muốn kiểm: Nhóm có tự đánh giá đúng tầm kết quả so với tên đề tài.
Trả lời: Không ạ. "Tối ưu lộ trình" là tên dạng bài toán, không phải khẳng định nhóm em đã tìm ra tuyến tối ưu. Hybrid ước tính trung bình 58,98 t, so với 59,55 t của tuyến tham chiếu R01, và báo cáo tự nhận đây là tinh chỉnh quanh R01. Chốt: nhóm em coi kết quả là thăm dò.
Hỏi bồi: Không ạ. Thuật toán kiểu này không bảo đảm tìm ra nghiệm tốt nhất tuyệt đối, và với 300 lượt chấm các đường hội tụ vẫn còn đi xuống ở cuối.
Mã gốc: B001

**6. Đề tài không có học máy; vậy phần "khoa học dữ liệu" của nhóm nằm ở đâu? (Ngũ)**
Giám khảo muốn kiểm: Đề tài có đúng phạm vi cuộc thi khoa học dữ liệu.
Trả lời: Nằm ở chuỗi xử lý dữ liệu ạ. Nhóm thu thập 3 nguồn gió sóng, dòng chảy, bản đồ đất; kiểm toán ô thiếu và dải giá trị; chuẩn hóa rồi xây bộ chấm có kiểm thử. Sau đó thiết kế thực nghiệm nhiều lần chạy, phân tích kết quả và đối chiếu 542 số liệu. Chốt: vòng này nhóm không dùng học máy, thể lệ cũng không bắt buộc.
Mã gốc: Q016


## Dữ liệu và bộ chấm

**7. Dữ liệu sóng thiếu 49%, dòng chảy thiếu 50,5% số ô. Thiếu nhiều như vậy thì kết quả có còn tin được không, nhóm xử lý thế nào? (Nguyệt)**
Giám khảo muốn kiểm: Dữ liệu đầu vào có đủ chất lượng để rút kết luận.
Trả lời: Đường bờ từ Natural Earth, gió và sóng từ ERA5, dòng chảy từ Copernicus Marine. Sóng thiếu 49,00% số ô, dòng chảy thiếu 50,46%, gió không thiếu, vì ô thiếu là ô đất liền, không có biển để đo. Chốt: đó không phải lỗi dữ liệu, nhưng báo cáo chưa ghi tỷ lệ này.
Mã gốc: M4, Q035, Q036, B047, V022

**8. ★ Video nói đường thẳng cắt đất liền 76 lần, trên hình chỉ thấy vài chỗ. Con số 76 tính ra thế nào? (Nguyệt)**
Giám khảo muốn kiểm: Nhóm hiểu đúng con số mình đưa ra hay chỉ đọc lại log.
Trả lời: Đính chính: video nói chưa đúng, 76 là số vi phạm cứng, không phải 76 lần cắt đất. Trong đó có 1 lỗi cắt đất tính cho cả tuyến, còn 75 trên 124 điểm mẫu rơi vào ô đất nên thiếu dữ liệu thời tiết. Chốt: câu đúng là "đường thẳng cắt qua đất liền, bộ chấm ghi 76 vi phạm cứng".
Hỏi bồi: Bộ chấm gộp lại thành một lỗi cắt đất. Trên hình, phần nằm trên đất là một đoạn liền, từ khoảng 34% đến 99% chiều dài tuyến.
Mã gốc: V004, Q218, Q238, V025, V005

**9. 59,55 tấn nhiên liệu là đo thật hay ước tính? Công thức thế nào, và 12 kn, 5000 kW, 190 g/kWh lấy theo tàu nào? (Nguyệt)**
Giám khảo muốn kiểm: Nguồn gốc con số nhiên liệu và độ hợp lý của tham số tàu.
Trả lời: Nhiên liệu bằng công suất nhân suất tiêu hao nhân thời gian, cộng qua các đoạn mẫu; thời gian mỗi đoạn bằng độ dài chia SOG. Vì công suất và suất tiêu hao không đổi, nhiên liệu tính bằng tấn bằng 0,95 nhân số giờ. CO₂ bằng 3,114 nhân nhiên liệu. Chốt: nhiên liệu chỉ phụ thuộc thời gian hành trình.
Mã gốc: Q053, B011, V015, B025, Q060

**10. Công suất máy cố định thì nhiên liệu chỉ tỷ lệ với thời gian chạy. Vậy "tối ưu nhiên liệu" thực chất có phải chỉ là rút ngắn thời gian hành trình? (Nguyệt)**
Giám khảo muốn kiểm: Nhóm có hiểu bản chất hàm mục tiêu mình đang tối ưu.
Trả lời: Đúng ạ, trong mô hình này. Nhiên liệu bằng 0,95 t mỗi giờ nhân thời gian, nên giảm 0,58 t tương đương rút khoảng 0,61 giờ. Chốt: nói đúng là nhiên liệu ước tính thấp hơn vì đi nhanh hơn, không phải máy chạy tiết kiệm hơn.
Mã gốc: B057, Q056, Q054

**11. ★ Vượt sóng 2 m hay đi vòng quá 5% chỉ ghi cảnh báo, không trừ điểm. Vậy hai ràng buộc này thực ra có tác động gì đến tuyến được chọn? (Nguyệt)**
Giám khảo muốn kiểm: Ràng buộc an toàn có thật sự vào bài toán hay chỉ để trình bày.
Trả lời: Đính chính: video nói chưa đúng, không có trừ điểm. Với tuyến khả thi, điểm chỉ là nhiên liệu ước tính, còn vi phạm mềm được ghi thành cảnh báo đi kèm. Ví dụ R03 vượt ngưỡng đường vòng nhưng nhiên liệu vẫn là 64,63 tấn, không cộng thêm gì. Chốt: vi phạm mềm chỉ là cảnh báo.
Mã gốc: V026, Q070, Q220, B059

**12. Bộ chấm điểm được kiểm chứng thế nào? 8/8 ca kiểm thử chỉ chứng minh mã chạy đúng luật, hay chứng minh mô hình đúng với thực tế? (Nguyệt)**
Giám khảo muốn kiểm: Phân biệt kiểm mã đúng (verification) và mô hình đúng thực tế (validation).
Trả lời: 8/8 kiểm thử cho thấy bộ chấm đã khóa chạy đúng luật: cùng đầu vào cho cùng kết quả, luật cứng và mềm áp đúng. Ví dụ nó bắt đúng đường thẳng có 76 vi phạm cứng, R02 có 91. Chốt: 8/8 xác nhận bộ chấm đúng luật, không cho thấy mô hình tàu giống thực tế.
Hỏi bồi: Chưa ạ, mô hình tàu chưa hiệu chuẩn với số liệu thật, nhóm đã nêu ở phần giới hạn.
Mã gốc: M1, Q072, Q073, Q255, Q064

**13. Ô sóng gần bờ bị tính là đất thì nhóm lấy ô biển gần nhất trong 30 hải lý. Vì sao 30 hải lý, và nếu ô đó bị đất chắn thì sao? (Nguyệt)**
Giám khảo muốn kiểm: Cách xử lý dữ liệu ven bờ có làm sai lệch kết quả.
Trả lời: Ô sóng gần nhất là đất thì bộ chấm lấy ô biển gần nhất trong vòng 30 NM. Nhóm em thử 10, 20, 30 NM; ô gần Cái Mép nhất cách 25,26 NM nên chọn 30. Nhưng chưa kiểm đường nối tới ô đó có cắt đất không, mà ở Cái Mép thì có. Chốt: 30 NM là giả định của nhóm, thiếu phép kiểm này là giới hạn.
Hỏi bồi: Có sai lệch ạ, nhưng kịch bản này sóng êm, Hs lớn nhất 1,958 m, nên không tuyến nào đổi trạng thái khả thi. Nếu cài đúng phép kiểm thì Cái Mép có thể thiếu dữ liệu sóng; nhóm chưa kiểm hệ quả này.
Mã gốc: B049, Q041, V023

**14. Ngưỡng sóng 2 m lấy theo tiêu chuẩn nào? Nếu đổi thành 1,5 m hay 3 m thì kết quả có khác không? (Nguyệt)**
Giám khảo muốn kiểm: Ngưỡng có căn cứ và kết quả có nhạy với ngưỡng.
Trả lời: Không theo tiêu chuẩn nào ạ. Cấu hình và hướng dẫn STEP 4 đều ghi đây là ngưỡng thử nghiệm giả định; đây là giả định của nhóm, chưa khảo sát độ nhạy. Chốt: ngưỡng thật phụ thuộc loại tàu và điều kiện khai thác.
Mã gốc: B027, V028, Q253

**15. Dữ liệu là quá khứ tháng 10/2024. Với chuyến tàu sắp chạy, dùng dữ liệu dự báo thì quy trình có chạy được không? (Nguyệt)**
Giám khảo muốn kiểm: Quy trình có dùng được cho tình huống thực tế.
Trả lời: Nhóm em cần một kịch bản quá khứ có đủ gió, sóng ERA5 và dòng chảy Copernicus, để mọi thuật toán được chấm trên cùng dữ liệu cố định và chạy lại được. Tài liệu chỉ ghi ngày này nằm trong vùng dữ liệu đã tải; đây là giả định của nhóm, không có lý do khí tượng riêng. Chốt: nhóm chưa thử ngày khởi hành khác.
Mã gốc: B003, V021, Q048

**16. Ngưỡng đường vòng 5% là so với cái gì? Dùng R01 vừa làm mốc vừa làm thước đo thì có vòng lặp không? (Nguyệt)**
Giám khảo muốn kiểm: Căn cứ của ngưỡng và tính độc lập của thước đo.
Trả lời: Tuyến dài hơn 1,05 lần R01, tức trên 818,58 NM, thì bị cảnh báo. R03 dài gấp 1,0553 lần nên bị cảnh báo nhưng vẫn khả thi. Chốt: mức 5% là giả định của nhóm, chưa khảo sát độ nhạy, và báo cáo chưa nêu con số này.
Hỏi bồi: Có tính vòng ạ, nhưng ràng buộc này không vào điểm nên không ảnh hưởng kết quả tối ưu.
Mã gốc: B064, V027, Q079, Q254


## Thuật toán và tham số

**17. ★ Thuật toán lai khác COA và RIME chạy riêng ở chỗ nào? Chia quần thể và chia sẻ tuyến tốt nhất diễn ra cụ thể ra sao? (Nguyệt)**
Giám khảo muốn kiểm: Nhóm hiểu và giải thích được cơ chế lai của chính mình.
Trả lời: Hybrid chia đôi quần thể: nửa chạy COA, nửa chạy RIME, và hai nửa dùng chung tuyến tốt nhất. COA được thiết kế để tìm rộng, RIME để tinh chỉnh quanh lời giải tốt. Chốt: nhóm chưa làm thí nghiệm tách riêng để xác nhận vai trò từng nửa.
Mã gốc: M5, Q098, V012, V033, V036

**18. ★ Chỉ 300 lần chấm, khoảng 15 thế hệ với quần thể 20. Vì sao chọn mức này, và thuật toán đã hội tụ chưa? (Nguyệt)**
Giám khảo muốn kiểm: Ngân sách tính toán có đủ để kết luận về thuật toán.
Trả lời: Vì mỗi lần chấm mất khoảng 10,21 giây, phần lớn (92,2%) là kiểm tra đất liền. Cả ba thuật toán dùng cùng 300 lần để so cho công bằng. Chốt: đây là thử nghiệm thăm dò, tăng số lần chấm là hướng phát triển.
Hỏi bồi: Nhóm chưa khẳng định là đã hội tụ, chỉ so ở cùng số lần chấm.
Mã gốc: M2, Q131, Q133, B010, B083, B095

**19. Vì sao chia quần thể 50/50 mà không 30/70 hay 70/30? Nhóm đã thử tỷ lệ khác chưa? (Nguyệt)**
Giám khảo muốn kiểm: Tham số chính có căn cứ hay chọn mặc định.
Trả lời: 50/50 là cách chia cân bằng mặc định; hướng dẫn chỉ yêu cầu một nhóm dùng COA, nhóm còn lại dùng RIME. Đây là giả định của nhóm, chưa khảo sát độ nhạy với tỷ lệ khác. Chốt: hướng Q-learning sau này chính là để tự chọn tỷ lệ.
Mã gốc: B075, Q101, V032

**20. "Được chấm 300 lần" là mỗi nửa 300 hay tổng 300? Làm sao bảo đảm Hybrid không được chấm nhiều hơn COA, RIME? (Nguyệt)**
Giám khảo muốn kiểm: So sánh giữa ba thuật toán có công bằng.
Trả lời: Đính chính: video nói chưa rõ, đó là tổng 300 lần chấm cho cả quần thể Hybrid, hai nửa đếm chung, không phải mỗi nửa 300. COA và RIME chạy riêng cũng được 300 lần mỗi thuật toán. Chốt: ba thuật toán có cùng số lần chấm.
Mã gốc: V034, Q102, B031

**21. R01 có 9 điểm trung gian, sao nhóm chỉ dùng 5 waypoint? 5 điểm có đủ để bám bờ mà không cắt đất? (Nguyệt)**
Giám khảo muốn kiểm: Cách biểu diễn tuyến có giới hạn khả năng tìm nghiệm.
Trả lời: Hướng dẫn STEP 4 quy định 5 điểm đổi hướng, tức 10 biến cần tìm; tài liệu không ghi lý do, nhóm em hiểu là để hợp với ngân sách 300 lượt chấm. Ca thử cho thấy tuyến 5 điểm vẫn khả thi, nhưng vùng khả thi khá hẹp. Chốt: đây là giả định theo hướng dẫn, nhóm chưa khảo sát độ nhạy với số điểm khác.
Hỏi bồi: Đó là cấu hình STEP 2 cho bản thử ban đầu ạ; bộ chuyển đổi ở STEP 4 dùng 5 điểm.
Mã gốc: B029, Q085, Q084

**22. Vì sao chuẩn hóa về [−1, 1] mà không phải [0, 1]? "Kẹp biên" gây lỗi gì mà phải chuẩn hóa? (Nguyệt)**
Giám khảo muốn kiểm: Nhóm giải thích được thay đổi kỹ thuật và tác dụng của nó.
Trả lời: Lý do chính là thang đo ạ. Trên tọa độ thô, kinh độ cỡ 105 nên bước băng mềm của RIME nhảy rất xa và cá thể hầu như bị kẹp vào biên. Khoảng [−1, 1] đối xứng quanh 0 nên rải được cá thể về cả hai phía nghiệm tốt nhất. Chốt: đây là suy luận từ mã, nhóm em chưa chạy so sánh với [0, 1].
Mã gốc: B030, Q086, Q087, B073

**23. Vì sao nhiễu σ = 0,3° và chỉ khởi tạo một nửa quần thể quanh tuyến mẫu? 0,3° là bao xa trên biển? (Nguyệt)**
Giám khảo muốn kiểm: Tham số khởi tạo có căn cứ và ảnh hưởng thế nào đến kết quả.
Trả lời: Nhiễu Gauss là độ lệch ngẫu nhiên quanh tuyến mẫu; 0,3° vĩ độ khoảng 18 NM, nên các cá thể rải trong vài chục hải lý quanh tuyến. Giá trị 0,3° đặt trong mã, không có tài liệu ghi lý do. Chốt: đây là giả định của nhóm, chưa khảo sát độ nhạy.
Mã gốc: B096, Q128, B097, Q126

**24. Hàm phạt 1.000.000 + 1000 × số vi phạm + 100 × mức vi phạm: vì sao chọn đúng các con số này? (Nguyệt)**
Giám khảo muốn kiểm: Hệ số phạt có căn cứ hay tùy ý.
Trả lời: Ý đồ là xếp theo thứ bậc: 1.000.000 lớn hơn mọi nhiên liệu khả thi rất nhiều, nên tuyến khả thi luôn đứng trên; giữa tuyến không khả thi, ít vi phạm cứng hơn thì đứng trên. Các hệ số cụ thể là giả định của nhóm, chưa khảo sát độ nhạy. Chốt: điều cần giữ là thứ bậc, còn giá trị cụ thể chưa được kiểm.
Mã gốc: B069, Q071, B070

**25. Lai như vậy khác gì chạy COA và RIME song song, mỗi bên nửa ngân sách rồi lấy kết quả tốt hơn? Có thí nghiệm tách riêng không? (Nguyệt)**
Giám khảo muốn kiểm: Cái lợi của việc lai có được chứng minh.
Trả lời: Khác ở chỗ dùng chung nghiệm tốt nhất trong lúc chạy: nhóm này tìm ra tuyến tốt thì nhóm kia khai thác quanh đó ngay. Log cho thấy lần cải thiện cuối đến từ nhóm RIME ở 4/5 lần chạy, từ nhóm COA ở lần còn lại. Nhưng nhóm chưa chạy đối chứng song song độc lập. Chốt: lợi ích của chia sẻ chưa định lượng được.
Mã gốc: Q100, Q291

**26. "COA tìm rộng, RIME giỏi tinh chỉnh" là nhóm đo được, hay lấy từ bài báo gốc? Benchmark lại cho COA đi rất sâu (4,10e-16). (Nguyệt)**
Giám khảo muốn kiểm: Nhận định về thuật toán có bằng chứng từ chính thí nghiệm.
Trả lời: Có chỗ nói chưa chặt ạ. Câu ở D55 là định hướng thiết kế, không có trích dẫn hay thí nghiệm riêng. COA hội tụ rất sâu trên Sphere và Rastrigin, nhưng có thể do nó hay kéo về gốc tọa độ, đúng chỗ hai hàm này có cực tiểu. Chốt: phân vai "COA tìm rộng, RIME tinh chỉnh" chỉ là giả thuyết thiết kế.
Mã gốc: B013, Q114, V030, Q252

**27. Mã COA, RIME do nhóm tự viết, chuyển từ mã gốc hay AI sinh? Có khác bản gốc không, đã kiểm tương đương chưa? (Nguyệt)**
Giám khảo muốn kiểm: Cài đặt thuật toán có đúng và nhóm có làm chủ mã.
Trả lời: Không giống hoàn toàn, đây là bản điều chỉnh ạ. Ví dụ COA gốc lấy trung bình của nghiệm tốt nhất và nghiệm toàn cục làm "hang", bản của nhóm dùng chính nghiệm tốt nhất; RIME gốc có hệ số chu kỳ và cách chuẩn hóa khác. Chốt: ảnh hưởng của các khác biệt chưa được kiểm, nên kết luận chỉ đúng cho cài đặt này.
Mã gốc: B046, Q106, Q240


## Kết quả và thống kê

**28. Tóm tắt kết quả chính: Hybrid, COA, RIME tốn bao nhiêu nhiên liệu so với R01 59,55 t, và thấp nhất là theo trung bình hay mọi lần chạy? (Thùy)**
Giám khảo muốn kiểm: Nhóm nắm chắc và nói đúng con số chính.
Trả lời: Với khởi tạo quanh R01, Hybrid trung bình 58,98 t, thấp hơn R01 khoảng 0,58 t, tức khoảng 1%. COA đạt 60,24 t, RIME 61,34 t, và Hybrid thấp hơn R01 ở 4/5 seed. Với khởi tạo ngẫu nhiên, Hybrid không có lượt khả thi nào. Chốt: báo cáo kết luận đây là tinh chỉnh cục bộ quanh R01.
Mã gốc: Q140, V041, Q139

**29. ★ Tiết kiệm khoảng 1%: có đủ lớn để tin không? (Thùy)**
Giám khảo muốn kiểm: Độ tin của kết quả so với nhiễu, sai số mô hình và dữ liệu.
Trả lời: Chưa đủ để khẳng định ạ. Độ lệch chuẩn 0,87 tấn lớn hơn mức giảm 0,58 tấn, và có 1 trên 5 lần Hybrid cao hơn R01. Điều giúp tin hơn là cơ chế: phần giảm gắn với dòng thuận dọc tuyến, đo và giải thích được. Chốt: đây là xu hướng, cần thêm lần chạy và ngày khởi hành để khẳng định.
Mã gốc: G1, T6, Q279, V048, V049, Q251

**30. ★ Tuyến dài hơn tốn thêm khoảng 0,20 t, dòng thuận giảm khoảng 0,78 t: hai số này tách bằng phép tính nào? (Thùy)**
Giám khảo muốn kiểm: Con số ra từ đâu và nhóm tự tính lại được không.
Trả lời: Tàu đốt khoảng 0,95 tấn mỗi giờ, thời gian bằng cự ly chia tốc độ so với đáy. Phần do cự ly: quãng dài thêm so với R01 chia 12,436, nhân 0,95, ra +0,20 tấn. Phần do dòng chảy: giữ cự ly 782,15, đổi tốc độ từ 12,436 lên 12,600, ra −0,78 tấn. Chốt: cộng lại giảm 0,58 tấn, khớp Bảng 3.4.
Hỏi bồi: Đổi thứ tự chỉ lệch khoảng 0,01 tấn, hai số vẫn cho cùng kết luận.
Mã gốc: G2, Q156, Q160, B107, V047, Q250, B106, Q230

**31. ★ Vì sao tuyến dài hơn lại đốt ít hơn? Mà lần chạy tốt nhất 58,29 t lại ngắn hơn R01, vậy câu đó đúng với tuyến nào? (Thùy)**
Giám khảo muốn kiểm: Thông điệp chính có khớp với chính số liệu của nhóm.
Trả lời: Vì nhiên liệu tỷ lệ với thời gian chạy. Hybrid dài hơn R01 2,55 hải lý, tốn thêm khoảng 0,20 tấn, nhưng gặp dòng thuận mạnh hơn (0,60 so với 0,44 hải lý/giờ) nên chạy nhanh hơn, bớt khoảng 0,78 tấn. Chốt: ròng giảm khoảng 0,58 tấn, tức gần 1%.
Hỏi bồi: Không ạ, đó là dòng chảy thuận dọc tuyến. Tốc độ tàu so với đáy là 12,6 và 12,4 hải lý/giờ.
Mã gốc: T1, Q010, V009, B012, B104, Q229, V043

**32. ★ Chỉ 5 lần chạy, độ lệch chuẩn 0,87 t lớn hơn mức giảm 0,58 t. Đã kiểm định thống kê chưa, chênh lệch có ý nghĩa không? (Thùy)**
Giám khảo muốn kiểm: Kết quả có ý nghĩa thống kê hay có thể do ngẫu nhiên.
Trả lời: Chưa đủ ạ. Hybrid thấp hơn R01 ở 4 trên 5 lần chạy, nhưng mức chênh khoảng 0,58 tấn còn nhỏ hơn độ dao động giữa các lần chạy. Chốt: đây mới là xu hướng, muốn khẳng định cần chạy thêm nhiều lần và nhiều ngày khởi hành.
Mã gốc: T2, T8, Q162, Q163, V039

**33. Tỷ lệ tìm được tuyến khả thi của Hybrid (0,235) thấp hơn RIME (0,260). Vậy Hybrid tốt hơn theo tiêu chí nào? (Thùy)**
Giám khảo muốn kiểm: Kết luận "Hybrid tốt hơn" có bị chọn tiêu chí có lợi.
Trả lời: Hybrid tốt hơn ở nhiên liệu ạ: trung bình thấp nhất 58,98 t, dao động giữa các seed nhỏ nhất, và 4/5 seed dưới R01. RIME thì đặt nhiều lượt chấm vào vùng khả thi hơn, còn khi khởi tạo ngẫu nhiên Hybrid kém nhất, 0/2. Chốt: mỗi thuật toán mạnh ở một tiêu chí.
Mã gốc: B100, Q144, Q288, V050

**34. Seed 100 Hybrid tốn 60,43 t, cao hơn cả R01. Vậy thuật toán có ổn định không, nguyên nhân là gì? (Thùy)**
Giám khảo muốn kiểm: Độ ổn định và cách nhóm giải thích trường hợp xấu.
Trả lời: Đúng là có 1 trên 5 lần chạy cao hơn R01. Vì vậy nhóm chỉ nói "4/5 lần thấp hơn", không nói "luôn thấp hơn". Chốt: với 300 lần chấm, kết quả dao động giữa các lần chạy là có thật.
Mã gốc: T3, Q142, Q141

**35. Tương quan cự ly – nhiên liệu là 0,977. Vậy nhiên liệu gần như chỉ phụ thuộc quãng đường; dòng chảy có thực sự quan trọng? (Thùy)**
Giám khảo muốn kiểm: Vai trò của dòng chảy có bị thổi phồng.
Trả lời: Có, nhưng ở mức nhỏ ạ. Giữa các thuật toán, cự ly quyết định phần lớn chênh lệch; riêng trong mức chênh 0,58 t giữa Hybrid và R01, phần dòng chảy (−0,78 t) lớn hơn phần cự ly (+0,20 t). Chốt: phần dòng chảy là ước lượng từ phần dư, nên nhóm em chỉ nói "theo phân rã ước lượng".
Mã gốc: B109, Q157, Q158, Q286

**36. Sai số của dữ liệu dòng chảy và mô hình tàu có thể lớn hơn chính mức chênh 0,58 t không? (Thùy)**
Giám khảo muốn kiểm: Mức chênh có nằm trong sai số mô hình.
Trả lời: Có thể ạ, và nhóm em chưa định lượng. Toàn bộ tác động của dòng chảy lên R01 khoảng 2,16 t, nên dữ liệu dòng lệch khoảng 25–30% là đủ tạo mức chênh cỡ 0,58 t. Chốt: 0,58 t chỉ có nghĩa khi so tương đối trong cùng mô hình.
Mã gốc: B110, Q168

**37. Cột "tỷ lệ lượt khả thi trung bình" tính thế nào? Lần chạy không tìm được tuyến khả thi thì tính vào trung bình nhiên liệu ra sao? (Thùy)**
Giám khảo muốn kiểm: Cách tính chỉ số trong bảng kết quả có minh bạch.
Trả lời: Là số lần chấm ra tuyến khả thi chia cho 300, lấy trung bình 5 seed. Ví dụ RIME có 390 trên 1500 lần, ra 0,260; Hybrid 0,235; COA 0,105. Chốt: số này khớp với Hình 3.2 bên phải.
Mã gốc: B098, Q134, Q138, B081

**38. Báo cáo có hai con số 4/5: Hybrid đứng đầu 4/5 seed và thấp hơn R01 4/5 seed. Hai cái có giống nhau không, COA và RIME thì sao? (Thùy)**
Giám khảo muốn kiểm: Nhóm đọc đúng ý nghĩa từng con số.
Trả lời: Khác nhau ạ. "Đứng đầu 4/5" là so với COA và RIME cùng seed, còn "dưới R01 4/5" là so với 59,55 t. Chốt: tình cờ cả hai đều trượt ở seed 100, nơi RIME tốt hơn Hybrid và Hybrid cũng cao hơn R01.
Mã gốc: B105, Q154, V040

**39. Nhiên liệu 59,55 t mà CO₂ tới 185,45 t, sao khí thải nặng gấp ba nhiên liệu? CO₂ giảm bao nhiêu? (Thùy)**
Giám khảo muốn kiểm: Hiểu cách quy đổi CO₂, giải thích được cho người ngoài ngành.
Trả lời: Vì khi đốt, carbon trong nhiên liệu kết hợp với oxy của không khí thành CO₂, nên khối lượng CO₂ lớn hơn nhiên liệu. Mô hình dùng hệ số 3,114 tấn CO₂ cho mỗi tấn dầu HFO. Chốt: 59,55 nhân 3,114 ra khoảng 185,4 tấn.
Mã gốc: V016, Q151, Q058

**40. Vì sao chọn 5 seed 1, 42, 100, 2024, 9999 và chỉ chạy 5 lần? (Thùy)**
Giám khảo muốn kiểm: Thiết kế thực nghiệm có căn cứ.
Trả lời: Các seed được cố định trước trong đề cương, không chọn sau khi xem kết quả. Đó là các giá trị quen dùng, không có ý nghĩa đặc biệt, và nhóm em không có tài liệu ghi lý do. Chốt: điều quan trọng là ba thuật toán dùng cùng seed và cùng quần thể khởi tạo.
Mã gốc: B094, Q125, V055

**41. Hình 3.3 vẽ seed tốt nhất của mỗi thuật toán, mà seed 9999 vốn đã dễ. Có phải "chọn số đẹp" không? (Thùy)**
Giám khảo muốn kiểm: Cách trình bày kết quả có thiên lệch.
Trả lời: Hình 3.3 chỉ để minh họa hình dạng tuyến, nên lấy lượt tốt nhất của mỗi thuật toán. Seed 9999 có sẵn 4 tuyến khả thi ngay từ đầu, nên RIME và Hybrid khởi đầu thuận lợi. Chốt: so sánh phải dựa vào trung bình 5 seed ở Bảng 3.3, không dựa vào hình này.
Mã gốc: B103, Q143

**42. Báo cáo có ba con số 6–7 s, 10,21 s và 9–16 s cho một lần chấm. Con số nào đúng, chạy trên máy gì? (Thùy)**
Giám khảo muốn kiểm: Số liệu thời gian có nhất quán và truy vết được.
Trả lời: Cả ba đều đúng, mỗi số một điều kiện ạ. 10,21 s là chấm đầy đủ tuyến R01 chạy riêng; 6–7 s là trung bình Pilot, nơi mọi lượt đều bị loại sớm. Còn 45–81 phút là thời gian thực khi chạy song song nhiều lượt, chia nhau CPU. Chốt: vì không đo đối chứng, nhóm không nêu hệ số tăng tốc.
Mã gốc: B074, Q074, Q132, B079

**43. Trên Rosenbrock trung vị của RIME (7,646) thấp hơn COA (7,832). Kết luận "COA tốt hơn trên cả ba hàm" có chặt không? (Thùy)**
Giám khảo muốn kiểm: Nhóm đọc bảng benchmark có cẩn thận.
Trả lời: Chưa chặt ạ. Báo cáo kết luận theo giá trị trung bình; trên Rosenbrock RIME có trung vị tốt hơn nhưng trung bình kém, 12,690 so với 7,825, vì có lượt rất xấu 66,698. Chốt: trên Rosenbrock hai thuật toán chưa phân định rõ, chỉ thấy COA ổn định hơn.
Hỏi bồi: Báo cáo ghi một lần chạy nhưng không đưa số từng lần; nhóm em cần mở lại log từng seed để xác nhận.
Mã gốc: B085, Q111

**44. Báo cáo nói "tái lập cao". Nhóm đã chạy lại bao nhiêu lượt để khẳng định? (Thùy)**
Giám khảo muốn kiểm: Khẳng định tái lập có đủ bằng chứng.
Trả lời: Mới chạy lại một lượt đại diện ạ. Lượt Hybrid seed 42 cho ra trùng 300/300 tuyến được chấm, nghiệm tốt nhất 60,9993 t. Về thiết kế thì có seed cố định, bộ chấm cho cùng kết quả với cùng đầu vào và có test tái lập. Chốt: 21 lượt chính chưa chạy lại vì cần khoảng 22 giờ máy.
Mã gốc: B033, Q164, Q256


## Giới hạn và tính trung thực

**45. ★ Khởi tạo quanh tuyến TC01 dựng từ R01, mà TC01 đã chỉ 59,34 t. So với chính điểm xuất phát thì Hybrid cải thiện được bao nhiêu? (Ngũ)**
Giám khảo muốn kiểm: Phần cải thiện thật do thuật toán, tách khỏi phần có sẵn từ tuyến mẫu.
Trả lời: Một nửa quần thể, 10 trên 20 tuyến, được tạo quanh tuyến TC01 dựng từ R01; TC01 đã khả thi và tốn 59,34 tấn, thấp hơn R01 sẵn. So với chính điểm xuất phát này, Hybrid trung bình chỉ giảm thêm khoảng 0,36 tấn, lần tốt nhất giảm khoảng 1,05 tấn. Chốt: vì vậy nhóm nói đây mới là khả năng tinh chỉnh.
Hỏi bồi: Cả 10 tuyến đó rơi vào nửa COA, nửa RIME nhận tuyến ngẫu nhiên. Điều này có thể làm lệch so sánh, lần sau nhóm cần chia đều.
Mã gốc: T7, T5, Q221, Q223, Q277, Q278

**46. ★ Video nói R01 là tuyến đi được ngắn nhất, nhưng có tuyến khả thi ngắn hơn, kể cả lần chạy tốt nhất. Vậy câu đó sai không? (Ngũ)**
Giám khảo muốn kiểm: Nhóm có nhận sai gọn và hiểu vì sao sai.
Trả lời: Đính chính: câu đó trong video chưa đúng. Lần tốt nhất dài 769,79 hải lý, ngắn hơn R01 khoảng 9,8 hải lý, và trong dữ liệu có 7 tuyến khả thi ngắn hơn R01. Chốt: nói đúng là "R01 là tuyến ven bờ khả thi nhóm dựng thủ công để làm mốc".
Hỏi bồi: Kịch bản duyệt chỉ viết tàu phải uốn theo bờ biển; khi chỉnh lời đọc cuối, câu bị đổi thành "ngắn nhất" và nhóm không phát hiện. Đó là lỗi của nhóm.
Mã gốc: V007, Q222, V061

**47. ★ Sóng lớn nhất chỉ 1,958 m, chưa chạm ngưỡng 2 m, tốc độ không giảm theo sóng gió. Vậy "thích ứng thời tiết" thể hiện ở đâu? (Ngũ)**
Giám khảo muốn kiểm: Khẳng định trong tên đề tài có được kết quả hỗ trợ.
Trả lời: Với cấu hình hiện tại thì không có: vi phạm sóng không vào điểm và tốc độ không giảm khi gặp sóng. Muốn thử thời tiết xấu có ý nghĩa, phải đưa sóng vào điểm hoặc thêm mô hình giảm tốc theo sóng gió, việc sau đã nêu trong hướng phát triển. Chốt: chỉ đổi sang ngày bão mà giữ luật chấm cũ thì chưa đủ.
Mã gốc: V059, M3, Q057, Q242, B026, Q234

**48. Hệ số CO₂ 3,114 lấy từ văn bản nào? CO₂ giảm có phải kết quả riêng, hay chỉ là nhiên liệu nhân hệ số? (Thùy)**
Giám khảo muốn kiểm: Nguồn hệ số và tránh đếm một kết quả thành hai.
Trả lời: Hệ số là 3,114 tấn CO₂ cho mỗi tấn dầu HFO, tính phần đốt trên tàu (tank-to-wake), ghi trong báo cáo. CO₂ bằng 3,114 nhân nhiên liệu, nên mức giảm CO₂ cùng tỷ lệ với nhiên liệu, khoảng 1%. Chốt: CO₂ không phải kết quả độc lập. (Cần chốt tài liệu trích dẫn của hệ số trước khi thi.)
Mã gốc: T4, Q224, Q262

**49. ★ Lời cam đoan ghi "kiểm toán độc lập trong nội bộ nhóm": ai kiểm toán? Nhóm dùng AI ở những phần nào, ai kiểm lại? (Ngũ)**
Giám khảo muốn kiểm: Tính trung thực và mức làm chủ công việc của nhóm.
Trả lời: Chữ "kiểm toán độc lập" nhóm em dùng chưa chuẩn. Thực chất là đối chiếu nội bộ: script dò 542 số liệu trong 99 tệp STEP 4, có công cụ AI hỗ trợ kiểm, rồi thành viên nhóm rà lại. Chốt: không có ai ngoài nhóm tham gia kiểm.
Hỏi bồi: Có ạ, nhóm có nhật ký dùng AI cho mã, kiểm thử và script; thiết kế, chạy thực nghiệm và rà kết quả do nhóm làm. Báo cáo chưa có mục khai báo, nhóm xin bổ sung.
Mã gốc: B004, Q215, Q267, Q287, Q182

**50. Tuyến có đoạn cách bờ khoảng 1,2 hải lý, không xét độ sâu, luồng, vùng cấm. Đưa ra như tuyến tốt có rủi ro không? (Ngũ)**
Giám khảo muốn kiểm: Nhóm có ý thức về an toàn hàng hải khi trình bày kết quả.
Trả lời: Nhóm tự tính xấp xỉ: tuyến Hybrid tốt nhất cách đường bờ mô hình khoảng 2,94 hải lý, các lần chạy khác từ 1,18 đến 2,46 hải lý. Mô hình không có vùng đệm và độ sâu. Chốt: nhóm không xem đây là khuyến nghị an toàn hàng hải.
Mã gốc: Q173, B118, Q289, Q175, Q081, B066

**51. Abstract viết "nhờ khai thác dòng chảy thuận", báo cáo lại thận trọng hơn. Thuật toán có biết dòng chảy ở đâu không, nhóm đứng về câu nào? (Ngũ)**
Giám khảo muốn kiểm: Kết luận nhân quả có được chứng minh hay chỉ là diễn giải.
Trả lời: Nhóm em đứng về kết luận của báo cáo ạ. Trong phạm vi khởi tạo quanh tuyến tham chiếu, Hybrid tinh chỉnh được khoảng 1%, và theo phân rã ước lượng phần chênh chủ yếu gắn với dòng chảy dọc tuyến. Chốt: chính abstract cũng nêu khởi tạo ngẫu nhiên hiếm khi ra tuyến khả thi và cỡ mẫu còn nhỏ.
Mã gốc: B127, Q217, B034, V046

**52. Trong các giới hạn, cái nào ảnh hưởng mạnh nhất đến kết luận chính, và có giới hạn nào báo cáo chưa nêu? (Ngũ)**
Giám khảo muốn kiểm: Nhóm có tự nhìn ra điểm yếu quan trọng nhất.
Trả lời: Có ạ. Dòng chảy ngang bị bỏ qua, thời tiết lấy theo ô gần nhất chứ không nội suy, và dòng chảy hết dữ liệu từ 00:00 ngày 14/10. Với 300 lượt chấm các đường chưa hội tụ, và nhóm mới kiểm tái lập trên một lượt. Chốt: mã COA, RIME cũng là bản điều chỉnh so với mã gốc.
Mã gốc: B115, Q171, Q172, Q174


## Video và trình bày

**53. Đường Hybrid trên bản đồ video là tuyến thật thuật toán tìm ra hay hình minh họa? Biểu đồ cắt trục từ 57 t có làm chênh lệch trông lớn hơn? (Ngũ)**
Giám khảo muốn kiểm: Cách trình bày có làm người xem hiểu sai kết quả.
Trả lời: Đính chính: không ạ, đó là đường minh họa, vẽ lệch ra khơi để người xem phân biệt với R01; góc màn hình có nhãn "minh họa kết quả". Tuyến thật của từng thuật toán nằm ở Hình 3.3 trong báo cáo. Chốt: lẽ ra nên ghi "đường minh họa" ngay cạnh nét vẽ.
Mã gốc: V044, Q196, V037

**54. Bản đồ trong video có đảo Hải Nam nhưng không thể hiện Hoàng Sa, Trường Sa. Nhóm có lưu ý không? (Ngũ)**
Giám khảo muốn kiểm: Ý thức về chủ quyền khi dùng bản đồ.
Trả lời: Nhóm nhận đây là thiếu sót trình bày. Bản đồ là khung dữ liệu nghiên cứu 105–111°E, 9–22°N, nên Hoàng Sa, Trường Sa ở phía đông kinh tuyến 111°E nằm ngoài khung, và hình không ghi chú điều này. Chốt: lẽ ra phải ghi "khung dữ liệu" trên hình; mọi bản đồ dùng ngoài nghiên cứu sẽ thể hiện đầy đủ chủ quyền.
Mã gốc: V063


## Ứng dụng và hướng phát triển

**55. ★ Khởi tạo ngẫu nhiên Hybrid 0/2, COA và RIME 1/2. Với hai cảng mới không có tuyến tham chiếu, công cụ trả tuyến, báo chưa tìm được hay đòi tuyến mẫu? Đang trình diễn công cụ tìm tuyến hay tinh chỉnh? (Ngũ)**
Giám khảo muốn kiểm: Thực chất sản phẩm làm được gì khi không có tuyến mẫu.
Trả lời: Hôm nay nhóm trình bày thử nghiệm tinh chỉnh một tuyến có sẵn, chưa phải công cụ tìm tuyến tự động. Khi khởi tạo ngẫu nhiên, Hybrid chưa tìm được tuyến khả thi (0/2); bộ chấm loại tuyến cắt đất nên kết quả đúng là "chưa tìm được", nhóm không trả tuyến vi phạm. Chốt: với cảng mới hiện phải có tuyến mẫu, đây là giới hạn và là hướng phát triển.
Mã gốc: G3, B101, Q146, Q272

**56. Video nói công cụ dành cho hãng tàu, điều độ cảng. Hiện tại dùng được ngoài thực tế chưa, nhóm đã hỏi người dùng nào? (Ngũ)**
Giám khảo muốn kiểm: Khoảng cách giữa nguyên mẫu nghiên cứu và sản phẩm dùng thật.
Trả lời: Chưa ạ. Mô hình tàu còn đơn giản, mới thử một ngày khởi hành và chưa tính lực cản của sóng, gió. Vì vậy kết quả chỉ phục vụ nghiên cứu, không dùng để dẫn đường. Chốt: giá trị hiện tại là khung đánh giá chạy lại được.
Mã gốc: N4, Q014, V057, V017, Q228

**57. Nếu khởi hành vào gió mùa Đông Bắc hay có bão, kết quả sẽ khác thế nào? Hướng phát triển nào nhóm làm trước? (Ngũ)**
Giám khảo muốn kiểm: Kết quả có tổng quát được và kế hoạch tiếp theo có cụ thể.
Trả lời: Báo cáo nêu: chạy nhiều thời điểm khởi hành và điều kiện thời tiết; mô hình giảm tốc do sóng gió; thêm vùng đệm và độ sâu; tăng số lần chạy và kiểm định thống kê; cơ chế lai tự điều chỉnh bằng Q-learning, một kiểu học tăng cường; ứng dụng web Streamlit. Chốt: hướng chính là mở rộng kịch bản và làm mô hình sát thực tế hơn.
Mã gốc: Q270, V058, B119, Q176

**58. Thuyết minh đăng ký web demo là sản phẩm, vậy sản phẩm đâu? Hiện làm được đến đâu, khi nào xong? (Ngũ)**
Giám khảo muốn kiểm: Cam kết sản phẩm đã thực hiện đến đâu.
Trả lời: Web demo chưa làm ạ. Kế hoạch đề tài chạy đến cuối năm 2027; hiện nhóm ở giai đoạn thăm dò gồm khung đánh giá, thuật toán lai và thực nghiệm. Web demo bằng Streamlit là nội dung 4, dự kiến 09–11/2027. Chốt: nhóm không ghi web demo vào sản phẩm đã đạt.
Mã gốc: C1, Q225, Q194, Q275

**59. Q-learning trong hướng phát triển sẽ giúp tìm tuyến khả thi từ khởi tạo ngẫu nhiên bằng cách nào: trạng thái, hành động, phần thưởng là gì? (Ngũ)**
Giám khảo muốn kiểm: Hướng phát triển có được nghĩ kỹ hay chỉ là từ khóa.
Trả lời: Ý tưởng là để thuật toán tự chọn dùng COA hay RIME theo tình trạng tìm kiếm, thay vì chia cố định 50/50. Đây mới là định hướng, nhóm em chưa có bằng chứng nó giải quyết được việc khởi tạo ngẫu nhiên. Chốt: cần thử song song cả khởi tạo theo hành lang ven bờ và tăng số lượt chấm.
Mã gốc: B121, Q271, Q107, B078

**60. Nếu thêm giảm tốc do sóng gió và ràng buộc giờ đến, kết quả hiện tại có còn giữ không? (Nguyệt)**
Giám khảo muốn kiểm: Kết luận có bền khi mô hình sát thực tế hơn.
Trả lời: Chưa biết ạ. Khi đó nhiên liệu không còn chỉ tỷ lệ với thời gian, và tuyến xa bờ hay gần bờ có thể đổi thứ hạng tùy sóng gió. Chốt: kết quả hiện tại chỉ đúng trong mô hình công suất cố định có dòng chảy, nhóm em không khẳng định cho mô hình đầy đủ.
Mã gốc: B120, Q273, Q290, Q274
