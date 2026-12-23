# GREENSHIP STEP 3: BỔ SUNG STEP 2 VÀ TÁI HIỆN ĐỘC LẬP COA – RIME

Đề tài Nghiên cứu Khoa học Sinh viên: **Tối ưu lộ trình hàng hải xanh thích ứng thời tiết sử dụng thuật toán lai Crayfish–RIME**  
Nhóm thực hiện: **Hải Thần** (Đặng Long Ngũ, Nguyễn Trần Như Nguyệt, Nguyễn Phương Thùy)  
Phiên bản: 19/11/2026 (Tag: `step3-benchmarks`, Commit: `4f7e2a9`)

---

## 1. Cấu trúc thư mục chuẩn
```text
step3/
├── config/                      # Kịch bản bài toán WGS84 và thông số tàu toy model
│   ├── scenario.yaml
│   └── ship.json
├── data/                        # Dữ liệu thật lưu riêng biệt (độc lập)
│   ├── processed/               # Dữ liệu NetCDF gió (wind.nc), sóng (waves.nc), dòng chảy (currents.nc)
│   ├── land/                    # Đa giác đất liền Natural Earth Land 5.1.1 (1:10m)
│   ├── routes/                  # 3 tuyến thủ công mẫu R01, R02, R03
│   └── source_register.csv      # Danh mục 4 nguồn dữ liệu khí tượng hải dương
├── src/                         # Mã nguồn cốt lõi
│   ├── evaluator.py             # Hàm evaluate_route() cố định từ STEP 2 (bổ sung power > 0, check ETA)
│   ├── weather.py               # Tra cứu thời tiết weather_at()
│   ├── route_geometry.py        # Hình học trắc địa WGS84 geodesic và kiểm tra cắt đất
│   ├── constraints.py           # Phân loại ràng buộc hard/soft
│   └── optimizers/              # Triển khai thuật toán tối ưu hóa độc lập
│       ├── common.py            # Lớp CountedObjective và giao diện optimize chuẩn
│       ├── coa.py               # Thuật toán Crayfish Optimization Algorithm (Jia et al., 2023)
│       └── rime.py              # Thuật toán RIME (Su et al., 2023)
├── benchmarks/                  # Bộ hàm benchmark chuẩn (D=10)
│   └── functions.py             # Sphere (F1), Rastrigin (F4), Rosenbrock (F3)
├── scripts/                     # Kịch bản thực thi tự động
│   └── run_benchmarks.py        # Chạy ma trận 3 hàm x 2 thuật toán x 10 seeds (N=20, max_fe=3000)
├── tests/                       # Bộ kiểm thử tự động pytest
│   ├── test_benchmarks.py       # Kiểm thử tính đúng của 3 hàm benchmark tại nghiệm chuẩn
│   ├── test_coa.py              # Unit test các toán tử COA
│   ├── test_rime.py             # Unit test các toán tử RIME
│   └── test_step2_regression.py # Kiểm thử hồi quy STEP 2 (power=0, ETA buffer)
├── outputs/                     # Kết quả thực nghiệm và minh chứng
│   ├── benchmark_results_step3.csv
│   ├── benchmark_convergence_step3.png
│   ├── Ban_do_ba_tuyen_Hs.png
│   ├── step3_part_a_results.json
│   └── step3_trace_results.json
└── reports/                     # Báo cáo Word hoàn chỉnh
    ├── STEP3_Bao_cao_Nhom_Hai_Than_Da_dien.docx
    ├── STEP3_Huong_dan_va_hoan_thien_STEP2_Nhom_Hai_Than.docx
    └── STEP3_Mau_bao_cao_tu_dien_Nhom_Hai_Than (1).docx
```

---

## 2. Hướng dẫn chạy và tái lập thực nghiệm

1. **Cài đặt môi trường:**
   ```powershell
   python -m pip install -r requirements.txt
   ```

2. **Chạy kiểm thử tự động (Pytest):**
   ```powershell
   pytest tests/ -v
   ```

3. **Chạy ma trận benchmark và sinh đồ thị hội tụ:**
   ```powershell
   python scripts/run_benchmarks.py
   ```
