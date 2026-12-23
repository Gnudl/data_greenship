# PROJECT MEMORY – GREENSHIP (COA–RIME)

> **Mục đích:** Bộ tài liệu nén (compact) toàn bộ dữ liệu, số liệu khóa, quyết định kỹ thuật, sản phẩm đầu ra và lịch sử trao đổi của dự án **GreenShip** (Nhóm Hải Thần, HUIT) từ **23/09/2026 đến 23/12/2026**.  
> **Ngày tổng hợp:** 2026-12-23  
> **Nguyên tắc biên soạn:** Tuân thủ tuyệt đối `THUAT_NGU_DON_VI.md` và 17 luật tại `step4/RULES_AGENT.md` — mọi số liệu đều có file nguồn, giữ nguyên giới hạn mô hình và ngôn ngữ khoa học thận trọng.

---

## 1. Cấu trúc bộ file Memory (chia theo mục đích)

| File | Mục đích sử dụng | Khi nào cần đọc |
| :--- | :--- | :--- |
| [01_TONG_QUAN_VA_QUY_TAC.md](./01_TONG_QUAN_VA_QUY_TAC.md) | Thông tin đề tài, thành viên, 3 RQ, 17 luật Agent, thuật ngữ–ký hiệu–đơn vị khóa & từ cấm | Khi bắt đầu phiên mới, viết/chỉnh văn bản, hoặc giao việc cho AI Agent |
| [02_KIEN_TRUC_DU_LIEU_VA_MO_HINH.md](./02_KIEN_TRUC_DU_LIEU_VA_MO_HINH.md) | Dữ liệu viễn thám (ERA5, CMEMS, Natural Earth), tàu `ship.json`, Evaluator đóng băng, RouteAdapter `[-1, 1]^10`, hiệu năng | Khi chỉnh code, kiểm thử, chạy lại thực nghiệm hoặc giải thích mô hình vật lý |
| [03_THUAT_TOAN_VA_THUC_NGHIEM.md](./03_THUAT_TOAN_VA_THUC_NGHIEM.md) | Cơ chế COA / RIME / Hybrid 50–50 và toàn bộ bảng số liệu khóa (STEP 2, STEP 3, STEP 4.4, STEP 4.5) + giới hạn | Khi trích dẫn số liệu vào báo cáo, slide, bài báo hoặc kiểm toán kết quả |
| [04_SAN_PHAM_HO_SO_VA_PHAN_BIEN.md](./04_SAN_PHAM_HO_SO_VA_PHAN_BIEN.md) | Hồ sơ & sản phẩm đầu ra: iCDID 2027 (Abstract Final), HDSC 2026 (báo cáo, slide, Q&A 60 câu, điểm đính chính), NCKH cấp trường | Khi nộp bài, ôn phản biện hội đồng hoặc cập nhật hồ sơ dự thi |
| [05_LICH_SU_TRAO_DOI_VA_QUYET_DINH.md](./05_LICH_SU_TRAO_DOI_VA_QUYET_DINH.md) | Dòng thời gian 8 phiên trao đổi (09/2026–12/2026), các quyết định chốt, lỗi từng gặp & cách xử lý, việc còn mở | Khi cần truy vết lý do một quyết định cũ hoặc nắm việc tiếp theo |

---

## 2. Bản đồ Workspace & Kho lưu trữ

| Khu vực | Đường dẫn / URL | Vai trò |
| :--- | :--- | :--- |
| Thư mục gốc NCKH | `C:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\` | Chứa toàn bộ hồ sơ STEP 2, STEP 3, STEP 4, HDSC 2026, `THUAT_NGU_DON_VI.md` |
| Mã nguồn STEP 2 (+ mở rộng STEP 3) | `C:\Users\Admin\OneDrive\Desktop\GreenShip_STEP2\` | Dữ liệu gốc/đã xử lý, `evaluator.py`, `weather.py`, `constraints.py`, bộ test STEP 2–3 |
| Gói độc lập STEP 3 | `C:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\step3\` | Tái hiện độc lập COA & RIME, benchmark Sphere/Rastrigin/Rosenbrock (tag `step3-benchmarks`, commit `4f7e2a9`) |
| Dự án STEP 4 (iCDID 2027) | `C:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\step4\` | Repo chính STEP 4: Evaluator đóng băng, RouteAdapter, Hybrid COA–RIME, thực nghiệm 21 lượt, Abstract Final |
| Hồ sơ HDSC 2026 | `C:\Users\Admin\OneDrive\Desktop\Bao_Cao_NCKH\HUIT Data Science Challenge 2026\` | Báo cáo dự thi, các bản slide, kịch bản thuyết trình, bộ 60 câu Q&A phản biện |
| GitHub Repos | `https://github.com/Gnudl/GreenShip_STEP4.git` · `https://github.com/Gnudl/GreenShip_STEP3.git` | Kho lưu trữ mã nguồn công khai theo từng giai đoạn |

---

## 3. Ảnh chụp nhanh trạng thái dự án

- **STEP 0 → STEP 2:** Hoàn thành. Chuẩn hóa 4 nguồn dữ liệu thật, xây dựng `evaluate_route()`, đánh giá 3 tuyến thủ công R01/R02/R03 và Great Circle.
- **STEP 3:** Hoàn thành (`step3-benchmarks`). Tái hiện nguyên bản COA (Jia et al., 2023) & RIME (Su et al., 2023), benchmark 3 hàm × 10 seed × 3.000 FE.
- **STEP 4 (iCDID 2027):** Hoàn thành **4.1 → 4.8** (`evaluator-frozen-v1` → `adapter-v2` → `hybrid-pilot-v1` → `preliminary-results-v2` → `abstract-final-v1`). Chốt Phương án A (`07_Abstract_Final.docx`, 1 trang, 235 từ Word). **STEP 4.9** (nộp cổng `https://scitechhub.uef.edu.vn/icdid2027/submit` và lưu biên nhận vào `output/step_4_9/08_Submission_Confirmation/`) là bước chốt hành chính.
- **HUIT Data Science Challenge 2026 (HDSC 2026):** Đã hoàn thiện toàn bộ hồ sơ vòng loại (báo cáo Word/PDF, slide trình bày, kịch bản thuyết trình, bộ 60 câu hỏi Q&A tự nhiên & ôn gọn, danh mục điểm đính chính video/báo cáo).
- **Đề tài NCKH sinh viên cấp trường (2026–2027):** Thời gian thực hiện `01/12/2026 – 30/11/2027`, kinh phí dự kiến `25 triệu đồng`.
