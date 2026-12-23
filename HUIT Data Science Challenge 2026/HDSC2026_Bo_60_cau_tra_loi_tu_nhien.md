# Bộ 60 câu hỏi đáp phản biện HDSC 2026 (bản nói tự nhiên, dễ hiểu)

Thi lúc 13:30, ngày 12/12/2026, Hội trường C.
Phân công trả lời: Ngũ 20 câu, Nguyệt 22 câu, Thùy 18 câu.
Dấu ★ là 15 câu quan trọng nhất, nên học thuộc trước.

**Cách nói khi lên hội đồng:**
- Nói bình tĩnh, ngắn gọn trong 2–3 câu (khoảng 20 giây), không đọc thuộc lòng máy móc.
- Làm tròn số khi nói miệng cho dễ nghe (ví dụ nói "gần 59 tấn" thay vì "58,98 tấn", "gần 2 mét" thay vì "1,958 mét").
- Chỗ nào nhóm chưa làm hoặc video nói nhầm thì nhận thẳng, lịch sự rồi dừng, không vòng vo.
- Đúng phần ai người đó trả lời; nếu hỏi sang phần bạn khác thì chuyển lời nhẹ nhàng: *"Dạ phần này bạn Thùy/Nguyệt/Ngũ phụ trách, em xin phép mời bạn trả lời ạ."*

---

## Phần 1: Bối cảnh và mục tiêu

### 1. Vì sao nhóm chọn tuyến Hải Phòng đi Cái Mép mà không chọn tuyến khác? (Ngũ)
Dạ vì đây là tuyến vận tải biển lớn nối hai đầu Bắc – Nam của nước mình. Hơn nữa, nếu kẻ đường thẳng nối hai cảng thì sẽ đâm thẳng vào đất liền, nên rất hợp để thử xem thuật toán có biết né đất liền hay không. Thực ra nhóm em chưa có số liệu lượng tàu thực tế hay so với tuyến khác, đây là tuyến tụi em tự chọn để làm bài toán thử nghiệm thôi ạ.

### 2. ★ Vì sao dùng COA và RIME, không dùng mấy thuật toán quen thuộc như GA, PSO hay A*? Nhóm có chạy so sánh không? (Ngũ)
Dạ mấy thuật toán cổ điển như Dijkstra hay A* thường chia biển thành từng ô lưới, gặp bờ biển phức tạp và thời tiết thay đổi theo giờ thì xử lý khá cứng nhắc. Tụi em chọn ghép COA và RIME vì hai thuật toán này bổ trợ nhau khá tốt, một bên tìm rộng còn một bên dò kỹ, và khi tìm tài liệu thì chưa thấy ai ghép trực tiếp cặp này cho bài toán tìm đường tàu theo thời tiết. Còn việc so sánh với GA hay PSO thì tụi em chưa kịp làm, nhóm xin ghi nhận để làm ở bước tiếp theo ạ.

### 3. ★ Ngoài việc ghép hai thuật toán có sẵn, nhóm tự làm được gì mới? Nói "chưa có ai ghép COA–RIME" là nhóm tra ở đâu? (Ngũ)
Dạ đóng góp của tụi em có hai phần. Thứ nhất là tụi em tự dựng một bộ chấm điểm tuyến đường cố định, chạy lại nhiều lần vẫn ra đúng một kết quả và đã vượt qua hết 8 bài kiểm tra. Thứ hai là tụi em thử nghiệm ghép COA với RIME trên chính bộ chấm đó. Tụi em cũng xác định đây mới là bước thử nghiệm ban đầu thôi, chứ chưa dám khẳng định là kết luận cuối cùng ạ.

### 4. Tuyến R01 là nhóm tự vẽ hay lấy từ tàu thật? Tự vẽ ra để so sánh thì có công bằng không? (Ngũ)
Dạ R01 là tuyến ven biển tụi em tự vẽ thủ công rồi cho bộ chấm kiểm tra xác nhận là tàu đi được. Trong ba tuyến tụi em tự vẽ thì nó ngắn nhất, vì một tuyến bị đâm vào đất còn một tuyến dài tới hơn 822 hải lý. Tuy nhiên R01 không phải tuyến ngắn nhất tuyệt đối, vì trong lúc chạy thuật toán vẫn có 7 tuyến đi được mà ngắn hơn nó. Tụi em chỉ lấy R01 làm mốc để đối chiếu thôi ạ.
- *Nếu thầy/cô hỏi thêm: Vậy có tuyến đi được nào ngắn hơn R01 không?*
  Dạ có ạ, như một lần chạy RIME tìm ra tuyến chỉ dài khoảng 767 hải lý. Nhóm em không đi tìm đường ngắn nhất, mà tìm đường tốn ít nhiên liệu nhất ạ.

### 5. Tiết kiệm có khoảng 1% mà tên đề tài ghi "tối ưu lộ trình... giảm tiêu hao nhiên liệu", vậy có hơi nói quá không? (Ngũ)
Dạ "tối ưu lộ trình" là tên gọi chung của dạng bài toán này thôi ạ, chứ tụi em không dám nhận mình đã tìm ra đường đi tốt nhất tuyệt đối. Kết quả trung bình của thuật toán lai là gần 59 tấn, giảm hơn nửa tấn so với mốc 59,55 tấn của tuyến R01. Ngay trong báo cáo tụi em cũng nói rõ đây mới là mức tinh chỉnh quanh tuyến có sẵn thôi ạ.
- *Nếu thầy/cô hỏi thêm: Thuật toán có đảm bảo ra kết quả tốt nhất tuyệt đối không?*
  Dạ không ạ. Kiểu thuật toán này không đảm bảo tìm ra nghiệm tốt nhất tuyệt đối, với lại tụi em mới chạy 300 lượt chấm nên kết quả vẫn còn đang giảm tiếp ở cuối.

### 6. Đề tài không dùng học máy, vậy phần "khoa học dữ liệu" nằm ở đâu? (Ngũ)
Dạ nằm ở toàn bộ quy trình xử lý dữ liệu và thực nghiệm ạ. Tụi em gom dữ liệu từ 3 nguồn khác nhau là bản đồ đất liền, gió sóng và dòng chảy, kiểm tra kỹ các ô bị thiếu, làm sạch rồi dựng bộ chấm điểm có kiểm thử rõ ràng. Sau đó tụi em chạy nhiều lần để thống kê, phân tích nguyên nhân và đối chiếu lại hơn 500 con số. Vòng này tụi em chưa dùng học máy vì thể lệ cũng không bắt buộc ạ.

---

## Phần 2: Dữ liệu và cách chấm điểm

### 7. Dữ liệu sóng thiếu gần một nửa, dòng chảy thiếu hơn một nửa. Thiếu nhiều vậy thì có đáng tin không, nhóm xử lý sao? (Nguyệt)
Dạ không phải dữ liệu bị lỗi hay mất đâu ạ. Sóng thiếu 49%, dòng chảy thiếu hơn 50% là vì trong khung bản đồ tụi em tải về có gần một nửa diện tích là đất liền, mà trên đất liền thì làm gì có sóng hay dòng chảy biển để đo. Riêng dữ liệu gió thì phủ kín cả đất lẫn biển nên không thiếu ô nào. Chỉ có điều trong báo cáo tụi em quên ghi rõ tỷ lệ này thôi ạ.

### 8. ★ Video nói đường thẳng cắt đất liền 76 lần, mà nhìn trên bản đồ chỉ thấy đâm qua vài chỗ. Số 76 lấy ở đâu ra? (Nguyệt)
Dạ chỗ đó trong video tụi em nói chưa chuẩn, em xin đính chính lại ạ. 76 là tổng số lỗi bị loại chứ không phải 76 lần cắt đất. Cụ thể, cả đoạn đi qua đất liền chỉ tính là 1 lỗi cắt đất, cộng thêm 75 điểm chia nhỏ dọc theo đường đó bị rơi lên đất liền nên không có dữ liệu thời tiết biển. Nói đúng phải là đường thẳng cắt đất và bị bộ chấm ghi nhận 76 lỗi ạ.
- *Nếu thầy/cô hỏi thêm: Vậy trên hình nó cắt qua mấy khúc?*
  Dạ bộ chấm gộp chung lại thành 1 lỗi cắt đất thôi ạ. Nhìn trên bản đồ thì phần nằm trên đất liền kéo dài một đoạn gần như liên tục, chiếm khoảng hai phần ba chiều dài tuyến.

### 9. Con số 59,55 tấn nhiên liệu là đo từ tàu thật hay tự tính? Các thông số 12 hải lý/giờ, 5000 kW lấy theo tàu nào? (Nguyệt)
Dạ là ước tính bằng công thức đơn giản, chưa phải đo từ tàu thật ạ. Nhóm em giả sử một con tàu chạy đều công suất 5000 kW, mỗi giờ đốt cố định khoảng 0,95 tấn dầu, nên cứ lấy thời gian đi nhân lên là ra tổng nhiên liệu, còn khí thải CO₂ thì nhân tiếp với 3,114. Vì công suất giữ nguyên không đổi, nên trong mô hình này đi càng nhanh thì càng tốn ít dầu ạ.

### 10. Nếu công suất máy cố định, vậy "giảm nhiên liệu" thực ra chỉ là làm cho tàu chạy nhanh hơn thôi đúng không? (Nguyệt)
Dạ đúng rồi ạ, trong mô hình hiện tại thì đúng là như vậy. Cứ mỗi giờ chạy tàu đốt cố định gần 1 tấn dầu, nên giảm được khoảng 0,6 tấn thực chất là nhờ rút ngắn được hơn nửa tiếng chạy tàu. Nói cho chính xác thì là tàu tốn ít dầu hơn nhờ chạy nhanh hơn nhờ dòng nước đẩy, chứ chưa phải do điều chỉnh máy chạy tiết kiệm hơn ạ.

### 11. ★ Sóng cao quá 2 mét hay đi vòng quá 5% chỉ ghi cảnh báo chứ không trừ điểm. Vậy đặt hai điều kiện đó ra để làm gì? (Nguyệt)
Dạ chỗ này trong video tụi em cũng nói hơi nhầm là "trừ điểm", em xin đính chính là không trừ điểm ạ. Với các tuyến đi được, tụi em chỉ chấm điểm bằng lượng nhiên liệu, còn vượt sóng 2 mét hay đi vòng quá 5% thì hệ thống ghi lại làm cảnh báo cho người xem biết thôi. Ví dụ tuyến R03 đi vòng quá 5% vẫn giữ nguyên mức gần 65 tấn dầu chứ không bị cộng phạt thêm ạ.

### 12. Nhóm kiểm tra bộ chấm điểm thế nào? 8/8 bài kiểm tra chỉ chứng minh code chạy đúng luật, chứ đâu chứng minh nó giống ngoài đời? (Nguyệt)
Dạ đúng ạ. 8 bài kiểm tra đó chỉ xác nhận code của tụi em chạy đúng các quy tắc đã đặt ra: đưa cùng một tuyến vào thì luôn ra đúng một số, tuyến nào cắt đất thì bị loại ngay, như đường thẳng bị bắt 76 lỗi hay tuyến R02 bị 91 lỗi. Còn chuyện mô hình có khớp với tàu thật ngoài biển hay không thì tụi em chưa kiểm chứng được, nhóm có ghi rõ ở phần giới hạn rồi ạ.

### 13. Gần bờ bị dính ô đất nên nhóm lấy dữ liệu sóng ở ô biển gần nhất trong vòng 30 hải lý. Sao lại chọn 30, mà lỡ ô đó nằm bên kia đất liền thì sao? (Nguyệt)
Dạ lúc thử nghiệm, tụi em thử các mức 10, 20 rồi 30 hải lý. Do cảng Cái Mép nằm sâu nên ô biển có dữ liệu sóng gần nhất cách đó hơn 25 hải lý, thành ra tụi em mới chọn mức 30 để không bị thiếu dữ liệu. Đúng là tụi em chưa kiểm tra xem đường nối tới ô đó có bị đất liền chắn ngang không, và thực tế ở khu vực Cái Mép là có bị chắn. Đây là thiếu sót tụi em xin nhận ạ.
- *Nếu thầy/cô hỏi thêm: Vậy có làm sai kết quả không?*
  Dạ về lý thuyết là có lệch, nhưng hôm tụi em chạy thử biển rất êm, sóng cao nhất chưa tới 2 mét nên không làm tuyến nào bị loại hay đổi kết quả. Tuy nhiên nếu kiểm tra chặt hơn thì gần Cái Mép có thể bị thiếu dữ liệu sóng, chỗ này tụi em chưa thử lại ạ.

### 14. Ngưỡng sóng 2 mét lấy theo quy chuẩn hàng hải nào? Đổi sang 1,5 mét hay 3 mét thì kết quả có khác không? (Nguyệt)
Dạ không theo quy chuẩn nào hết ạ, tụi em đặt 2 mét làm mức thử nghiệm ban đầu thôi. Tụi em cũng chưa chạy thử với mức 1,5 hay 3 mét xem kết quả đổi ra sao. Ngoài thực tế thì mức sóng chịu được còn tùy cỡ tàu và điều kiện chạy tàu nữa ạ.

### 15. Dữ liệu nhóm dùng là quá khứ tháng 10/2024. Nếu mai tàu chạy thật, dùng dữ liệu dự báo thì hệ thống có chạy được không? (Nguyệt)
Dạ quy trình thì vẫn chạy được nếu thay bằng dữ liệu dự báo cùng định dạng ạ. Ở bước này tụi em chọn một ngày trong quá khứ là 10/10/2024 để cả ba nguồn dữ liệu gió, sóng, dòng chảy đều cố định và đầy đủ, giúp so sánh các thuật toán cho công bằng. Tụi em chọn ngày này vì nó nằm gọn trong giai đoạn dữ liệu tải về, chưa có lý do thời tiết đặc biệt gì, và cũng chưa thử sang ngày khác ạ.

### 16. Mức đi vòng quá 5% là so với cái gì? Lấy R01 vừa làm mốc so sánh vừa làm thước đo thì có bị tự xoay vòng không? (Nguyệt)
Dạ là so với độ dài tuyến R01 ạ, tức là tuyến nào dài hơn R01 quá 5% (hơn khoảng 819 hải lý) thì sẽ hiện cảnh báo. Mức 5% này là do tụi em tự đặt ra để thử chứ chưa khảo sát lại, và báo cáo cũng chưa ghi rõ con số này.
- *Nếu thầy/cô hỏi thêm: Dùng R01 làm cả mốc lẫn thước đo có bị vòng lặp không?*
  Dạ đúng là hơi bị vòng, nhưng vì cảnh báo đi vòng không cộng vào điểm phạt nên nó không làm ảnh hưởng đến cách thuật toán chọn đường ạ.

---

## Phần 3: Thuật toán và tham số

### 17. ★ Thuật toán lai khác gì với chạy COA và RIME riêng lẻ? Chia đôi và chia sẻ kết quả cụ thể là làm sao? (Nguyệt)
Dạ thuật toán lai của tụi em chia 20 tuyến đường đang thử thành hai nhóm đều nhau: 10 tuyến chạy theo cách của COA, 10 tuyến chạy theo cách của RIME. Điểm khác biệt là sau mỗi vòng, hai nhóm sẽ dùng chung tuyến tốt nhất tìm được tính tới lúc đó để cùng dò tiếp. Ý đồ ban đầu là cho COA tìm rộng còn RIME dò kỹ, nhưng tụi em chưa làm thí nghiệm tách riêng để kiểm chứng xem mỗi bên có thật sự làm đúng vai đó không ạ.

### 18. ★ Sao chỉ chấm có 300 lần? Ít vậy thì thuật toán đã tìm ra kết quả ổn định chưa? (Nguyệt)
Dạ vì mỗi lần chấm một tuyến mất trung bình hơn 10 giây, mà hơn 90% thời gian là để máy kiểm tra xem tuyến có đụng đất liền hay không. Để chạy hết các thử nghiệm trong thời gian cho phép, tụi em chọn mức 300 lần và áp dụng giống nhau cho cả ba thuật toán để so cho công bằng. Tụi em cũng chưa dám khẳng định 300 lần là đã dừng ổn định, nên mới coi đây là thử nghiệm thăm dò và sẽ tăng thêm ở bước sau ạ.

### 19. Vì sao chia quần thể đúng tỷ lệ 50/50 mà không phải 30/70 hay 70/30? Nhóm có thử tỷ lệ khác chưa? (Nguyệt)
Dạ tụi em chọn chia đôi 50/50 cho cân bằng thôi, chưa chạy thử các tỷ lệ khác ạ. Cũng vì chưa biết tỷ lệ nào là tốt nhất ở từng giai đoạn, nên ở phần hướng phát triển tụi em mới đề xuất dùng học tăng cường để thuật toán tự điều chỉnh tỷ lệ này ạ.

### 20. Nói "chấm 300 lần" là mỗi nửa 300 hay tổng cả hai nửa là 300? Làm sao chắc thuật toán lai không được chấm nhiều hơn? (Nguyệt)
Dạ chỗ này trong video nói chưa rõ, em xin đính chính lại là tổng cộng chỉ có 300 lần chấm cho cả thuật toán lai thôi ạ, hai nửa COA và RIME dùng chung bộ đếm này. Khi chạy COA hay RIME riêng lẻ thì mỗi bên cũng được đúng 300 lần chấm, nên hoàn toàn công bằng ạ.

### 21. Tuyến R01 có tới 9 điểm bẻ lái, sao vào thuật toán nhóm chỉ dùng 5 điểm? 5 điểm có đủ để lách bờ biển không? (Nguyệt)
Dạ tụi em rút xuống 5 điểm bẻ lái để giảm số biến cần tìm xuống còn 10, cho vừa với giới hạn 300 lần chấm. Chạy thử thực tế thì 5 điểm vẫn tìm được đường đi ven bờ không đụng đất, nhưng khoảng trống để lách khá hẹp. Tụi em cũng chưa thử tăng lên 7 hay 9 điểm xem có dễ tìm đường hơn không ạ.

### 22. Vì sao nhóm phải đưa tọa độ về khoảng [-1, 1] thay vì [0, 1]? Không đưa về thì bị lỗi gì? (Nguyệt)
Dạ vì nếu để nguyên tọa độ kinh độ khoảng 105 độ, công thức di chuyển của RIME sẽ bị nhảy bước quá lớn, đẩy tuột các điểm đi ra sát rìa bản đồ luôn. Tụi em đưa về khoảng [-1, 1] vì nó đối xứng qua số 0, giúp các điểm rải đều được về cả hai phía quanh tuyến tốt nhất. Tuy nhiên tụi em chưa chạy so sánh trực tiếp với khoảng [0, 1] ạ.

### 23. Vì sao lại rải điểm ban đầu lệch khoảng 0,3 độ quanh tuyến mẫu? 0,3 độ ngoài biển là bao xa? (Nguyệt)
Dạ 0,3 độ vĩ độ ngoài biển tương đương khoảng 18 hải lý, nên các tuyến ban đầu sẽ được rải ra cách tuyến mẫu vài chục hải lý để thuật toán có không gian thử nghiệm. Mức 0,3 độ này là tụi em tự chọn đặt vào trong code để thử nghiệm, chứ chưa có khảo sát xem chọn nhỏ hơn hay lớn hơn thì tốt hơn ạ.

### 24. Công thức phạt tuyến lỗi là 1 triệu + 1000 × số lỗi + 100 × mức lỗi. Sao lại chọn đúng mấy con số này? (Nguyệt)
Dạ tụi em chọn chủ yếu để phân thứ bậc cho rõ ràng thôi ạ. Con số 1 triệu lớn hơn rất nhiều so với lượng dầu khoảng 60 tấn, nên bất kỳ tuyến nào đi được cũng luôn xếp trên tuyến bị lỗi. Còn giữa các tuyến bị lỗi với nhau, tuyến nào ít lỗi hơn thì xếp trên. Mấy hệ số cụ thể này tụi em đặt theo kinh nghiệm chứ chưa thử thay đổi để so sánh ạ.

### 25. Ghép kiểu này khác gì chạy riêng COA và RIME mỗi bên 150 lần rồi chọn kết quả tốt hơn? Nhóm có thử so chưa? (Nguyệt)
Dạ điểm khác là hai bên chia sẻ tuyến tốt nhất cho nhau ngay trong lúc đang chạy, bên này tìm ra đường ngon thì bên kia bám theo dò tiếp luôn. Xem lại lịch sử chạy thì 4 trên 5 lần, bước cải thiện cuối cùng là do nửa RIME làm ra, còn 1 lần do nửa COA. Tuy nhiên tụi em chưa chạy thử kiểu tách đôi độc lập để đo xem việc chia sẻ này lợi hơn bao nhiêu ạ.

### 26. Nói "COA tìm rộng, RIME dò kỹ" là nhóm đo được hay đọc ở đâu? Trên bài toán thử nghiệm chuẩn thấy COA lại dò rất sâu. (Nguyệt)
Dạ chỗ này tụi em viết hơi chưa chặt. Câu "COA tìm rộng, RIME dò kỹ" chỉ là ý tưởng thiết kế ban đầu thôi, chứ không có thí nghiệm riêng chứng minh. Đúng là trên hàm thử nghiệm chuẩn thì COA lại xuống rất sâu, nhưng có thể là do bản chất COA hay kéo điểm về gốc tọa độ 0, mà hai hàm đó lại có điểm thấp nhất nằm đúng ngay gốc 0. Nên tụi em chỉ coi đây là giả thuyết thiết kế thôi ạ.

### 27. Code COA và RIME là nhóm tự viết, lấy từ bài gốc hay nhờ AI viết? Có khác gì bản gốc không? (Nguyệt)
Dạ là bản tụi em có chỉnh sửa lại, không giống hệt 100% bài báo gốc ạ. Ví dụ COA bản gốc lấy điểm trung bình làm vị trí hang, còn bản của tụi em dùng thẳng tuyến tốt nhất; RIME cũng có vài chỗ chuẩn hóa khác một chút. Tụi em chưa kiểm tra xem sửa như vậy ảnh hưởng nhiều không, nên mọi kết quả hôm nay chỉ tính đúng trên bản code hiện tại của nhóm thôi ạ.

---

## Phần 4: Kết quả và con số

### 28. Tóm tắt lại kết quả chính: Hybrid, COA, RIME tốn bao nhiêu dầu so với R01? Có phải lần nào Hybrid cũng tốt nhất không? (Thùy)
Dạ khi bắt đầu tìm từ quanh tuyến mẫu R01 (59,55 tấn), thuật toán lai Hybrid tốn trung bình gần 59 tấn, giảm được khoảng 0,58 tấn tức gần 1%. Trong khi đó COA tốn trung bình hơn 60,2 tấn, còn RIME tốn hơn 61,3 tấn. Hybrid không thắng mọi lần, nó chỉ thấp hơn R01 ở 4 trên 5 lần chạy thôi. Còn khi thả chạy ngẫu nhiên hoàn toàn thì Hybrid chưa tìm được tuyến nào đi được cả, nên tụi em chỉ kết luận nó làm tốt việc tinh chỉnh quanh tuyến có sẵn thôi ạ.

### 29. ★ Tiết kiệm được có 1% thì có đủ lớn để tin không? (Thùy)
Dạ nói thẳng là chưa đủ để khẳng định chắc chắn ạ. Độ chênh lệch giữa các lần chạy là gần 0,9 tấn, lớn hơn cả mức giảm trung bình 0,58 tấn, và có 1 lần Hybrid còn tốn dầu hơn cả R01. Điểm làm tụi em thấy đáng tin hơn là cơ chế phía sau rất rõ ràng: giảm được dầu là nhờ đón được dòng chảy thuận mạnh hơn. Tụi em coi đây mới là xu hướng ban đầu, cần chạy thêm nhiều lần và nhiều ngày khác nữa mới khẳng định được ạ.

### 30. ★ Tuyến dài hơn làm tốn thêm 0,20 tấn, còn dòng chảy thuận giúp giảm 0,78 tấn. Hai con số này tính sao ra? (Thùy)
Dạ vì mỗi giờ tàu đốt cố định 0,95 tấn dầu, mà thời gian thì bằng quãng đường chia tốc độ. Tuyến của Hybrid dài hơn R01 khoảng 2,55 hải lý; lấy đoạn dài thêm đó chia cho tốc độ cũ khoảng 12,4 hải lý/giờ rồi nhân 0,95 thì ra tốn thêm khoảng 0,20 tấn. Sau đó giữ nguyên quãng đường nhưng đổi sang tốc độ mới cao hơn là 12,6 hải lý/giờ nhờ dòng thuận, thì thấy bớt được khoảng 0,78 tấn. Bù trừ hai khoản này là ra giảm 0,58 tấn ạ.
- *Nếu thầy/cô hỏi thêm: Đổi thứ tự tính có ra số khác không?*
  Dạ đổi thứ tự chỉ lệch khoảng 0,01 tấn thôi ạ, kết luận vẫn y nguyên.

### 31. ★ Vì sao đi đường dài hơn lại tốn ít dầu hơn? Mà lần chạy tốt nhất (58,29 tấn) lại ngắn hơn R01, vậy câu đó nói tuyến nào? (Thùy)
Dạ câu đó nói về kết quả trung bình của 5 lần chạy ạ. Trung bình tuyến Hybrid dài hơn R01 khoảng 2,5 hải lý nên tốn thêm 0,20 tấn dầu, nhưng bù lại nó bắt được dòng nước chảy xuôi mạnh hơn (0,6 so với 0,44 hải lý/giờ), giúp tàu chạy nhanh hơn nên giảm được 0,78 tấn. Trừ qua trừ lại vẫn lời được gần 0,6 tấn, tức khoảng 1% ạ.
- *Nếu thầy/cô hỏi thêm: 0,6 và 0,44 là tốc độ tàu à?*
  Dạ không ạ, đó là tốc độ dòng nước đẩy xuôi theo tàu. Còn tốc độ thực tế của tàu là 12,6 với 12,4 hải lý một giờ ạ.

### 32. ★ Chạy có 5 lần mà độ lệch giữa các lần tới 0,87 tấn, lớn hơn cả mức giảm 0,58 tấn. Nhóm kiểm định thống kê chưa, có ý nghĩa không? (Thùy)
Dạ tụi em có kiểm định rồi và kết quả là chưa đủ ý nghĩa thống kê ạ. Tuy có 4 trên 5 lần Hybrid thấp hơn R01, nhưng chạy ít lần quá và độ dao động giữa các lần còn lớn hơn mức tiết kiệm được. Nên tụi em chỉ dám báo cáo đây là một xu hướng tích cực, muốn khẳng định chắc chắn thì phải chạy thêm nhiều lần và nhiều ngày khởi hành khác ạ.

### 33. Tỷ lệ tìm ra tuyến đi được của Hybrid (23,5%) còn thấp hơn RIME (26%). Vậy Hybrid hơn ở chỗ nào? (Thùy)
Dạ mỗi thuật toán mạnh một kiểu ạ. RIME thì rải được nhiều điểm vào vùng biển đi được hơn, còn lúc thả chạy ngẫu nhiên thì Hybrid lại kém nhất (không tìm được tuyến nào). Nhưng khi đã có tuyến mẫu để tinh chỉnh, Hybrid lại thắng ở chỗ tốn ít dầu nhất (trung bình gần 59 tấn), ít dao động nhất và có 4 trên 5 lần tốt hơn tuyến gốc R01 ạ.

### 34. Ở lần chạy seed 100, Hybrid tốn tới 60,43 tấn, cao hơn cả R01. Vậy thuật toán có ổn định không? (Thùy)
Dạ đúng là có 1 trên 5 lần chạy bị xấu hơn R01 ạ. Chính vì vậy nhóm em chỉ nói là "4 trên 5 lần thấp hơn" chứ không bao giờ dám nói "luôn tốt hơn". Với ngân sách mới chỉ 300 lần chấm thì việc kết quả lúc cao lúc thấp giữa các lần chạy là chuyện khó tránh khỏi ạ.

### 35. Quãng đường với nhiên liệu tương quan tới 0,977, tức là gần như đi ngắn là tốn ít dầu. Vậy dòng chảy có thật sự quan trọng không? (Thùy)
Dạ có nhưng tác động ở mức nhỏ thôi ạ. Nếu so tổng thể giữa các thuật toán thì đường dài hay ngắn vẫn quyết định phần lớn lượng dầu. Nhưng riêng khi so Hybrid với tuyến mẫu R01, hai tuyến dài gần bằng nhau nên phần chênh lệch lại chủ yếu đến từ dòng chảy thuận. Tụi em cũng chỉ coi đây là ước lượng tách phần chứ chưa dám thổi phồng vai trò của dòng chảy ạ.

### 36. Sai số của dữ liệu dòng chảy với mô hình tàu có khi nào lớn hơn cả con số tiết kiệm 0,58 tấn không? (Thùy)
Dạ hoàn toàn có thể ạ, và tụi em chưa đo được sai số này. Tính ra tổng tác động của dòng chảy lên tuyến R01 là hơn 2 tấn dầu, nên chỉ cần dữ liệu dòng chảy ngoài đời lệch khoảng 25–30% là đã đủ làm biến mất mức tiết kiệm 0,58 tấn này rồi. Vì vậy con số này chỉ có ý nghĩa khi so sánh các thuật toán với nhau trong cùng một mô hình thôi ạ.

### 37. Cột "tỷ lệ lượt khả thi trung bình" tính thế nào? Lần chạy nào không tìm được đường đi thì tính vào trung bình nhiên liệu ra sao? (Thùy)
Dạ mỗi lần chạy chấm 300 tuyến, tụi em đếm xem có bao nhiêu tuyến đi được không đụng đất rồi chia cho 300, sau đó lấy trung bình 5 lần chạy. Ví dụ RIME tìm được 390 tuyến đi được trên tổng 1500 lượt chấm nên ra tỷ lệ 26%, Hybrid là 23,5%, còn COA là 10,5%. Trong 5 lần chạy chính quanh R01 thì cả 5 lần đều tìm được tuyến đi được nên đều tính vào trung bình bình thường ạ.

### 38. Báo cáo ghi hai con số 4/5: Hybrid đứng đầu 4/5 lần và thấp hơn R01 4/5 lần. Hai câu này giống nhau không? (Thùy)
Dạ khác nhau ạ. "Đứng đầu 4/5 lần" là so Hybrid với hai thuật toán COA và RIME trong cùng lần chạy, còn "thấp hơn R01 4/5 lần" là so với mốc 59,55 tấn của tuyến mẫu. Tình cờ cả hai đều bị trượt ở đúng một lần là seed 100, khi đó RIME chạy tốt hơn Hybrid và Hybrid cũng tốn dầu hơn R01 ạ.

### 39. Đốt gần 60 tấn dầu mà sao thải ra tới 185 tấn CO₂, nặng gấp ba lần nhiên liệu? (Thùy)
Dạ vì khi đốt dầu, nguyên tử carbon trong dầu kết hợp thêm với oxy trong không khí mới tạo thành khí CO₂, nên tổng khối lượng khí thải nặng hơn nhiều so với khối lượng dầu ban đầu. Theo hệ số quy đổi cho dầu hàng hải HFO, đốt 1 tấn dầu sinh ra 3,114 tấn CO₂, nên nhân với gần 60 tấn dầu sẽ ra khoảng 185 tấn CO₂ ạ.

### 40. Vì sao nhóm chọn đúng 5 mã ngẫu nhiên (seed) là 1, 42, 100, 2024, 9999 và chỉ chạy 5 lần? (Thùy)
Dạ đó là mấy con số quen thuộc tụi em chốt sẵn trước khi chạy để tránh việc chọn số đẹp sau khi thấy kết quả, chứ bản thân mấy con số này không có ý nghĩa đặc biệt gì. Quan trọng là cả ba thuật toán đều dùng chung đúng 5 mã này và xuất phát từ cùng một tập tuyến ban đầu để so sánh cho công bằng ạ.

### 41. Hình 3.3 vẽ lần chạy tốt nhất của từng thuật toán, mà lần seed 9999 vốn đã dễ. Như vậy có phải cố tình chọn số đẹp không? (Thùy)
Dạ Hình 3.3 tụi em chỉ vẽ để thầy cô dễ hình dung đường đi thực tế trên bản đồ trông ra sao thôi ạ. Đúng là lần seed 9999 có sẵn 4 tuyến đi được ngay từ lúc khởi tạo nên khá thuận lợi. Nhưng khi đánh giá và kết luận, tụi em dựa hoàn toàn vào bảng trung bình cả 5 lần chạy chứ không dựa vào riêng hình này ạ.

### 42. Trong báo cáo lúc thì ghi 6–7 giây, lúc 10,21 giây, lúc 9–16 giây cho một lần chấm. Rốt cuộc số nào đúng? (Thùy)
Dạ cả ba con số đều đúng nhưng đo trong ba tình huống khác nhau ạ. 10,21 giây là lúc chấm trọn vẹn một tuyến R01 chạy đơn lẻ; 6–7 giây là lúc chạy thử ban đầu, nhiều tuyến bị lỗi nên loại sớm thành ra nhanh hơn; còn 9–16 giây là lúc tụi em mở chạy song song nhiều lượt cùng lúc, máy phải chia nhau xử lý nên thời gian thực kéo dài hơn ạ.

### 43. Trên hàm thử nghiệm Rosenbrock, giá trị trung vị của RIME lại tốt hơn COA. Vậy kết luận "COA tốt hơn trên cả ba hàm" có chặt không? (Thùy)
Dạ chỗ đó tụi em viết chưa chặt thật ạ. Báo cáo chỉ nhìn vào giá trị trung bình để kết luận: trên hàm Rosenbrock thì trung bình của RIME bị kéo xấu đi (gần 12,7 so với 7,8 của COA) chỉ vì vướng một lần chạy rất tệ lên tới hơn 66. Nói cho công bằng thì trên hàm này hai bên chưa phân thắng bại rõ, chỉ thấy COA chạy ổn định hơn thôi ạ.

### 44. Báo cáo nói hệ thống có tính tái lập cao, nhóm đã chạy lại bao nhiêu lần để kiểm chứng? (Thùy)
Dạ tụi em mới chạy lại đúng 1 lần đại diện là Hybrid seed 42, kết quả khớp tuyệt đối cả 300 lượt chấm và ra y hệt con số nhiên liệu ban đầu. Do chạy lại toàn bộ 21 lượt chính mất gần 22 tiếng đồng hồ máy chạy liên tục nên tụi em chưa chạy lại hết, nhưng về mặt thiết kế thì bộ chấm và mã ngẫu nhiên đều đã được khóa cứng ạ.

---

## Phần 5: Giới hạn và tính trung thực

### 45. ★ Điểm xuất phát TC01 dựng từ R01 đã tốn có 59,34 tấn rồi. Vậy tính từ điểm xuất phát thì Hybrid chỉ giảm thêm được bao nhiêu? (Ngũ)
Dạ đúng ạ, tuyến mẫu TC01 dùng để rải điểm ban đầu đã tự nó tốn 59,34 tấn, thấp hơn R01 sẵn rồi. Nếu tính từ mốc 59,34 tấn này thì trung bình Hybrid chỉ giảm thêm được khoảng 0,36 tấn, còn lần chạy tốt nhất giảm được khoảng 1 tấn. Chính vì vậy tụi em mới nói rất thận trọng rằng thuật toán mới dừng ở mức tinh chỉnh quanh tuyến có sẵn thôi ạ.
- *Nếu thầy/cô hỏi thêm: 10 tuyến tạo quanh mẫu đó chia vào nửa nào?*
  Dạ trong code hiện tại cả 10 tuyến đó đều rơi vào nửa COA, còn nửa RIME nhận 10 tuyến ngẫu nhiên. Điểm này có thể làm lệch so sánh giữa hai nửa, lần tới tụi em sẽ sửa lại để chia đều 5–5 ạ.

### 46. ★ Video nói R01 là tuyến đi được ngắn nhất, nhưng thực tế vẫn có tuyến ngắn hơn. Vậy video nói sai đúng không? (Ngũ)
Dạ đúng là câu đó trong video nói sai, tụi em xin đính chính ạ. Trong dữ liệu của nhóm vẫn có 7 tuyến đi được mà ngắn hơn R01, kể cả lần chạy tốt nhất của Hybrid cũng ngắn hơn gần 10 hải lý. Nói chính xác phải là "R01 là tuyến ven bờ đi được do nhóm tự vẽ để làm mốc so sánh". Lúc sửa lời đọc cuối cùng tụi em sơ suất đổi chữ sang "ngắn nhất" mà không kiểm tra lại, đó là lỗi của nhóm ạ.

### 47. ★ Sóng cao nhất chưa tới 2 mét, tốc độ tàu cũng không bị giảm khi gặp sóng gió. Vậy chữ "thích ứng thời tiết" thể hiện ở chỗ nào? (Ngũ)
Dạ hiện tại thời tiết mới tác động chính qua dòng chảy đẩy tàu thôi ạ. Vì ngày tụi em chọn biển êm, sóng cao nhất chỉ 1,96 mét nên chưa lần nào chạm ngưỡng cảnh báo 2 mét, mà mô hình cũng chưa trừ tốc độ khi gặp sóng to gió ngược. Nếu chỉ đổi sang ngày có bão mà giữ nguyên bộ chấm cũ thì cũng chưa đủ, tụi em phải bổ sung thêm phần giảm tốc do sóng gió vào ở bước phát triển tiếp theo ạ.

### 48. Hệ số 3,114 tấn CO₂ lấy từ đâu? Giảm CO₂ có phải một kết quả riêng không? (Thùy)
Dạ 3,114 là hệ số quy đổi cho dầu hàng hải HFO (chỉ tính phần đốt trên tàu), tức cứ đốt 1 tấn dầu là nhân lên ra CO₂. Vì nhân thẳng một hằng số như vậy nên CO₂ giảm đúng cùng tỷ lệ gần 1% như nhiên liệu, chứ không phải một kết quả độc lập mới đâu ạ.
*(Lưu ý trước khi thi: nhớ xem lại nguồn trích dẫn chính xác của số 3,114, thường là IMO Fourth GHG Study 2020, để lỡ bị hỏi nguồn thì đọc đúng.)*

### 49. ★ Trong lời cam đoan ghi "kiểm toán độc lập trong nội bộ nhóm", vậy là ai kiểm? Nhóm có dùng AI không, dùng ở khâu nào? (Ngũ)
Dạ tụi em dùng chữ "kiểm toán độc lập" hơi chưa chuẩn ạ. Thực ra không có ai bên ngoài kiểm cả, mà là tụi em tự viết công cụ kiểm tra lại toàn bộ hơn 500 con số giữa các file, có dùng AI hỗ trợ rà soát rồi thành viên trong nhóm tự kiểm chứng lại từng số một. Tụi em có dùng AI hỗ trợ viết code, viết bài kiểm thử và công cụ dò lỗi, còn thiết kế bài toán, chạy thực nghiệm và chịu trách nhiệm kết quả là do nhóm làm. Báo cáo chưa ghi rõ mục khai báo dùng AI, nhóm em xin phép bổ sung ạ.

### 50. Có tuyến đi cách bờ chỉ khoảng 1,2 hải lý, lại chưa tính độ sâu hay luồng lạch. Đưa ra như vậy có nguy hiểm không? (Ngũ)
Dạ có rủi ro nếu dùng ngoài thực tế ạ. Tụi em có đo lại thì tuyến tốt nhất của Hybrid cách đường bờ khoảng 3 hải lý, còn vài lần chạy khác chỉ cách từ 1,2 đến 2,5 hải lý. Vì mô hình hiện tại chưa có dữ liệu độ sâu đáy biển, luồng tàu hay vùng đệm an toàn, nên tụi em hoàn toàn không xem đây là tuyến đường khuyến nghị để tàu chạy thật ngoài biển ạ.

### 51. Phần tóm tắt viết rất mạnh là "nhờ khai thác dòng chảy thuận", trong khi báo cáo viết dè dặt hơn. Thuật toán có biết dòng chảy ở đâu đâu, nhóm chọn câu nào? (Ngũ)
Dạ tụi em đứng về cách viết thận trọng trong báo cáo ạ. Thuật toán không tự "nhìn" thấy bản đồ dòng chảy, nó chỉ thử các tuyến rồi giữ lại tuyến nào tốn ít dầu hơn; sau khi phân tích lại thì tụi em thấy phần giảm khoảng 1% đó chủ yếu nhờ rơi vào vùng có dòng chảy thuận. Ngay trong phần tóm tắt tụi em cũng có ghi rõ là số lần chạy còn ít và khởi tạo ngẫu nhiên khó tìm ra tuyến ạ.

### 52. Trong tất cả các giới hạn của đề tài, cái nào ảnh hưởng mạnh nhất? Có điểm yếu nào báo cáo chưa ghi không? (Ngũ)
Dạ ảnh hưởng lớn nhất là mô hình tàu còn đơn giản, chưa tính sức cản của sóng gió và dòng chảy ngang, mới chạy thử một ngày biển êm và mới chấm 300 lượt nên thuật toán chưa thật sự dừng ổn định. Ngoài ra có vài điểm báo cáo chưa nói rõ là tụi em lấy thời tiết theo ô gần nhất chứ không tính chuyển tiếp mượt, dữ liệu dòng chảy bị ngắt từ đầu ngày 14/10, và code thuật toán có chỉnh nhẹ so với bản gốc ạ.

---

## Phần 6: Video và trình bày

### 53. Đường vẽ Hybrid trong video là tuyến thật thuật toán tìm ra hay chỉ vẽ minh họa? Biểu đồ cắt trục từ 57 tấn có làm chênh lệch nhìn to hơn không? (Ngũ)
Dạ đường đó trong video là hình vẽ minh họa tụi em đẩy lệch ra khơi một chút để người xem dễ phân biệt với tuyến R01, chứ tuyến thật sát nhau lắm, nằm trong Hình 3.3 của báo cáo ạ. Góc màn hình có ghi chữ minh họa nhưng lẽ ra tụi em nên ghi ngay cạnh nét vẽ cho rõ hơn. Còn biểu đồ cắt trục từ 57 tấn là để dễ nhìn độ chênh giữa các cột vì số liệu đều quanh mức 58–61 tấn, tụi em cũng không có ý làm quá lên ạ.

### 54. Bản đồ trong video thấy có đảo Hải Nam mà không thấy Hoàng Sa, Trường Sa. Nhóm có để ý chuyện này không? (Ngũ)
Dạ tụi em xin nhận đây là thiếu sót trong khâu trình bày ạ. Bản đồ đó được cắt đúng theo khung dữ liệu thời tiết tụi em tải về (từ kinh độ 105 đến 111 độ Đông), nên hai quần đảo Hoàng Sa và Trường Sa nằm lệch về phía đông ngoài khung hình, nhưng tụi em lại quên ghi chú rõ "khung dữ liệu nghiên cứu" lên ảnh. Tụi em sẽ rút kinh nghiệm sâu sắc, mọi bản đồ trình bày công khai sau này sẽ thể hiện đầy đủ chủ quyền ạ.

---

## Phần 7: Ứng dụng và hướng phát triển

### 55. ★ Lúc thả chạy ngẫu nhiên, Hybrid không tìm được tuyến nào (0/2). Vậy gặp hai cảng mới tinh chưa có tuyến mẫu thì phần mềm làm sao? Đây là công cụ tìm đường hay chỉ sửa đường? (Ngũ)
Dạ tụi em xin nói thẳng hôm nay nhóm trình bày bài toán tinh chỉnh một tuyến đường đã có sẵn, chưa phải công cụ tự tìm đường hoàn toàn cho mọi cặp cảng ạ. Nếu thả ngẫu nhiên không có tuyến mẫu, Hybrid hiện chưa tìm ra tuyến đi được, và hệ thống sẽ báo "chưa tìm được tuyến hợp lệ" chứ tuyệt đối không trả về tuyến đâm vào đất liền. Muốn chạy cho cảng mới thì hiện tại vẫn cần có một tuyến mẫu ban đầu, và khắc phục điều này chính là hướng phát triển tiếp theo của nhóm ạ.

### 56. Video nói công cụ dành cho hãng tàu, điều độ cảng. Giờ đã dùng ngoài đời được chưa, nhóm có hỏi ý kiến ai làm nghề biển chưa? (Ngũ)
Dạ chưa dùng ngoài thực tế được đâu ạ, và tụi em cũng chưa kịp đi khảo sát người làm trong ngành hàng hải. Mô hình tàu hiện còn đơn giản, chưa tính sóng gió và mới thử đúng một ngày, nên kết quả chỉ dừng ở mức nghiên cứu thử nghiệm, hoàn toàn chưa thể dùng để dẫn đường cho tàu thật. Giá trị lớn nhất hiện tại của nhóm là dựng được bộ khung đánh giá rõ ràng, chạy lại được để làm nền phát triển tiếp ạ.

### 57. Nếu gặp gió mùa Đông Bắc hay bão thì kết quả sẽ khác sao? Nhóm định làm hướng phát triển nào trước? (Ngũ)
Dạ khi gặp sóng to gió lớn thì chắc chắn thứ hạng các tuyến sẽ thay đổi, vì tàu phải né vùng sóng dữ chứ không chỉ bám dòng chảy thuận nữa. Trong các hướng phát triển, nhóm em ưu tiên làm trước hai việc: một là chạy thử trên nhiều ngày thời tiết xấu khác nhau với mô hình có tính giảm tốc do sóng gió, và hai là thêm vùng đệm cách bờ, độ sâu để tuyến đường sát thực tế hơn ạ.

### 58. Trong thuyết minh có đăng ký làm web demo, giờ sản phẩm web đâu? Khi nào xong? (Ngũ)
Dạ web demo tụi em chưa làm ạ. Theo kế hoạch đăng ký, đề tài kéo dài tới cuối năm 2027; hiện tại tụi em đang ở giai đoạn đầu là dựng bộ chấm điểm, thử nghiệm thuật toán lai và phân tích kết quả. Phần web demo bằng Streamlit nằm ở giai đoạn 4, dự kiến làm vào cuối năm 2027, nên trong danh mục sản phẩm đã hoàn thành tụi em cũng không ghi web vào ạ.

### 59. Hướng phát triển ghi dùng Q-learning để giúp tìm tuyến khi khởi tạo ngẫu nhiên. Nhóm định thiết kế nó ra sao? (Ngũ)
Dạ ý tưởng của tụi em là dùng Q-learning để thuật toán tự quyết định lúc nào nên dùng COA, lúc nào nên dùng RIME dựa trên tiến độ tìm kiếm, thay vì cứ chia cứng 50/50 như hiện nay. Tuy nhiên nói thật đây mới là ý tưởng định hướng, tụi em chưa có bằng chứng là riêng nó sẽ giải quyết được chuyện chạy ngẫu nhiên không ra tuyến. Để giải quyết triệt để, chắc tụi em phải kết hợp thêm cách rải điểm theo hành lang ven biển và tăng số lần chấm lên nữa ạ.

### 60. Nếu sau này thêm chuyện giảm tốc do sóng gió và quy định giờ phải cập cảng, kết quả hiện tại có còn đúng không? (Nguyệt)
Dạ chưa chắc chắn được ạ. Khi thêm sức cản sóng gió và giới hạn giờ đến, lượng dầu sẽ không còn chỉ phụ thuộc vào thời gian chạy nữa, và tuyến đi gần bờ hay ra khơi có thể đổi vị trí tốt xấu cho nhau tùy thời tiết. Tụi em xác định kết quả hôm nay chỉ đúng trong mô hình đơn giản hiện tại, chứ không dám khẳng định sẽ giữ nguyên khi đưa vào mô hình đầy đủ ạ.
