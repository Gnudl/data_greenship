# Câu hỏi giám khảo có thể hỏi (ngày 12/12/2026) và gợi ý trả lời

Lưu ý: số dòng ở đây theo `report_source.txt`, là **bản báo cáo cũ**. Bản đã kiểm đầy đủ: `HDSC2026_Bo_cau_hoi_lam_ro_du_an.docx`.

| # | Câu hỏi | Gợi ý trả lời ngắn |
|---|---|---|
| 1 | Vì sao tuyến dài hơn lại đốt ít hơn? | Nhiên liệu tính theo thời gian chạy (công suất và SFOC cố định). Tốc độ so với đáy = tốc độ qua nước + dòng chảy dọc tuyến. Hybrid dài hơn R01 2,55 hải lý (tốn thêm khoảng 0,20 t) nhưng dòng thuận trung bình 0,60 so với 0,44 hải lý/giờ giúp giảm khoảng 0,78 t. Ròng giảm khoảng 0,58 t, tức khoảng 1% (Bảng 3.4, dòng 166–172). |
| 2 | 5 lần chạy có đủ ý nghĩa thống kê không? | Chưa đủ. Báo cáo chỉ coi đây là mô tả xu hướng (dòng 186). Hybrid 58,98 ± 0,87 t so với R01 59,55 t, chênh lệch nhỏ hơn một độ lệch chuẩn. Hướng tiếp theo: tăng số seed và số lần chấm rồi kiểm định (dòng 200). |
| 3 | Khởi tạo gần R01 thì thuật toán lai đóng góp gì? Khởi tạo ngẫu nhiên thì sao? | Năm lần chạy chính khởi tạo một nửa quần thể quanh một tuyến có sẵn dựng từ R01 (TC01), cả ba thuật toán dùng cùng quần thể khởi tạo và cùng 300 lần chấm nên so sánh giữa ba thuật toán là công bằng. Nhưng so với R01 thì chỉ cho thấy khả năng tinh chỉnh, chưa chứng minh tự tìm hành lang biển. Khi khởi tạo ngẫu nhiên: Hybrid 0/2, COA 1/2, RIME 1/2 (dòng 153, 159–161, 183–184). Nên nói thẳng đây là kết quả thăm dò. |
| 4 | Evaluator kiểm chứng thế nào? 8/8 chứng minh được gì? | 8/8 là kiểm thử bất biến trên bộ chấm đã đóng băng (`evaluator-frozen-v1`, dòng 100). Bộ chấm bắt đúng các tuyến cắt đất liền (Great Circle 76 vi phạm cứng = 1 lần cắt đất + 75 điểm trên đất thiếu thời tiết; R02 91 = 1 + 90). Hạn chế: chưa hiệu chuẩn với số liệu nhiên liệu thực tế, mô hình tàu đơn giản (dòng 67, 196). |
| 5 | Vì sao chỉ 300 lần chấm? | Mỗi lần chấm trung bình 10,21 giây, trong đó 92,2% là kiểm tra đa giác đất liền (dòng 122). Cả ba thuật toán dùng cùng ngân sách để so sánh công bằng. Đây là thực nghiệm thăm dò, hướng phát triển là tăng số lần chấm (dòng 200). |
| 6 | Hệ số CO₂ lấy từ đâu? | 3,114 t CO₂ cho mỗi tấn HFO, ước tính tank-to-wake (dòng 104). Báo cáo chưa ghi tài liệu trích dẫn của hệ số này: **nhóm cần chốt nguồn trước ngày thi.** Lưu ý CO₂ = 3,114 × nhiên liệu nên mức giảm CO₂ cùng tỷ lệ với nhiên liệu, không phải kết quả độc lập. |
| 7 | "Thích ứng thời tiết" là gì khi sóng chưa vượt ngưỡng? | Hiện thời tiết tác động qua dòng chảy (tốc độ so với đáy) và ngưỡng sóng 2 m; chưa tính lực cản do sóng và gió (dòng 67, 196). Sóng lớn nhất của các tuyến khả thi là 1,42 m (dòng 185); sóng lớn nhất trong toàn bộ dữ liệu chỉ 1,958 m. Hướng phát triển: thử kịch bản sóng trên 2 m và mô hình giảm tốc theo sóng, gió (dòng 200). |
| 8 | Giảm 1% có ý nghĩa thực tiễn không? Sao không so với Dijkstra, A*, Isochrone? | Đây là ước tính mô hình cho một ngày khởi hành (10/10/2024), chưa khái quát. Nhóm so với R01 và với COA, RIME cùng ngân sách; chưa so với các phương pháp định tuyến cổ điển. Giá trị chính hiện nay là khung đánh giá tái lập được theo seed. |

## Việc nhóm cần chốt trước 12/12
- Nguồn trích dẫn cho hệ số 3,114 (câu 6).
- Video đang nói "các lần chạy đều khởi tạo gần R01" (đoạn L02). Báo cáo ghi chỉ một nửa quần thể được khởi tạo quanh R01, còn có 2 lần chạy ngẫu nhiên. Slide và ghi chú đã sửa cho khớp báo cáo; video chưa sửa. Nếu muốn khớp hoàn toàn, nói với mình để sửa lời đọc và xuất lại video.
