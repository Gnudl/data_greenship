"""Điền bản sao mẫu báo cáo bằng bằng chứng cục bộ đã kiểm tra."""
import json
from copy import deepcopy
from pathlib import Path
from datetime import datetime, timezone
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.shared import Pt, Cm
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

goc = Path(__file__).resolve().parents[1]
du_an = Path(r'C:\Users\Admin\OneDrive\Desktop\GreenShip_STEP2')
tep_ra = goc / 'STEP2_Mau_bao_cao_Nhom_Hai_Than_Da_dien.docx'
tai_lieu = Document(goc / 'STEP2_Mau_bao_cao_Nhom_Hai_Than.docx')
cac_nut = list(tai_lieu.element.body)
bao_cao = json.loads((du_an/'outputs/evaluation_results.json').read_text(encoding='utf-8'))
tuyen = bao_cao['routes']
duong_di = json.loads((du_an/'data/routes/manual_routes.json').read_text(encoding='utf-8'))['routes']
chuan_hoa = json.loads((du_an/'outputs/normalization_report.json').read_text(encoding='utf-8'))
kiem_chung = json.loads((goc/'temp/kiem_chung_bao_cao.json').read_text(encoding='utf-8'))

def doan(chi_so, noi_dung):
    p = Paragraph(cac_nut[chi_so],tai_lieu._body)
    p.text = noi_dung
    return p

def bang(chi_so, cac_hang, tieu_de=None):
    b = Table(cac_nut[chi_so],tai_lieu._body)
    mau = deepcopy(b.rows[1]._tr if len(b.rows)>1 else b.rows[0]._tr)
    for hang in list(b.rows)[1:]:
        b._tbl.remove(hang._tr)
    if tieu_de:
        for o, chu in zip(b.rows[0].cells,tieu_de):
            o.text=chu
    for gia_tri in cac_hang:
        b._tbl.append(deepcopy(mau))
        for o, chu in zip(b.rows[-1].cells,gia_tri):
            o.text=str(chu)
    return b

def anh_sau(chi_so, tep, rong=15.5, chu_thich=''):
    if not tep.exists():
        return
    p=tai_lieu.add_paragraph()
    p.alignment=1
    p.add_run().add_picture(str(tep),width=Cm(rong))
    cac_nut[chi_so].addnext(p._p)
    if chu_thich:
        c=tai_lieu.add_paragraph(chu_thich)
        c.alignment=1
        p._p.addnext(c._p)
        for r in c.runs:r.font.size=Pt(9)

doan(1,'BÁO CÁO KẾT QUẢ THỰC HIỆN')
doan(3,'Bản điền từ dữ liệu, mã nguồn và kết quả chạy cục bộ của nhóm; cập nhật ngày 04/11/2026. Các mục cần xác nhận được ghi rõ.')
bang(7,[['PHẠM VI BẢN BÁO CÁO','Dữ liệu và chỉ số lấy từ dự án GreenShip_STEP2. Thông số tàu là giả định mô hình; chưa triển khai tối ưu COA/RIME. Người phụ trách và kiểm tra chéo là phân công, chưa thay thế xác nhận của từng thành viên.']],['LƯU Ý ĐỌC BÁO CÁO','TRẠNG THÁI BẰNG CHỨNG']) if len(Table(cac_nut[7],tai_lieu._body).columns)>1 else None
# Ô lưu ý của mẫu là bảng một cột.
b=Table(cac_nut[7],tai_lieu._body)
for i,h in enumerate(b.rows):
    for o in h.cells:o.text='LƯU Ý ĐỌC BÁO CÁO' if i==0 else 'Số liệu lấy từ dự án cục bộ; thông số tàu là giả định. Chưa có kết quả tối ưu COA/RIME. Các mục chưa nghiệm thu được ghi rõ, không suy từ số test pass thành đủ điều kiện chuyển STEP 3.'
if len(b.rows)==1:
    b.cell(0,0).text='LƯU Ý ĐỌC BÁO CÁO: Số liệu lấy từ dự án cục bộ; thông số tàu là giả định. Chưa có kết quả tối ưu COA/RIME. Các mục chưa nghiệm thu được ghi rõ; số test pass không thay thế đủ điều kiện chuyển STEP 3.'
bang(10,[
('Tên nhóm / phiên bản','Hải Thần | STEP 2 – v1.0; bản điền 04/11/2026'),
('Thành viên','Đặng Long Ngũ (2001250371): kịch bản, hình học tuyến, tích hợp evaluator.\nNguyễn Trần Như Nguyệt (2001250383): dữ liệu, chuẩn hóa, weather_at().\nNguyễn Phương Thùy (2001250557): đất/biển, ràng buộc, kiểm thử, trực quan.'),
('Ngày bắt đầu / ngày nộp','22/10/2026 / 04/11/2026 theo mẫu nhóm; chưa xác nhận đã nộp.'),
('Repository / dữ liệu','Repo nhóm cung cấp: https://github.com/Gnudl/GreenShip_STEP2\nDrive nhóm cung cấp: https://drive.google.com/drive/u/0/folders/15lDHFmXIf4aKELmCTZJwF-65Y7UNsHV3\nBáo cáo dựa trên bản cục bộ, không xác nhận các tệp đã đồng bộ lên repo/Drive.'),
('Rà soát chéo','Ngũ: tích hợp và đầu vào evaluator; Nguyệt: dữ liệu, đơn vị, UTC; Thùy: hình học, constraints và tests. Cần từng thành viên xác nhận buổi chạy chéo.')])
bang(13,[
('Chưa tải thử được dữ liệu','Đã tải, mở và chuẩn hóa gió/sóng ERA5, dòng chảy Copernicus Marine và Natural Earth Land 5.1.1. Lưu metadata, kiểm tra coverage, đơn vị, missing.','data/source_register.csv; outputs/data_audit.json; outputs/normalization_report.json; ảnh C1.'),
('Nhầm Rhumb Line = shortest','Đã bỏ nhận định Rhumb Line là ngắn nhất. Chọn R01 là tuyến tham chiếu thủ công khả thi theo ràng buộc mô hình; mọi tuyến dùng cùng evaluate_route().','Mục G báo cáo; outputs/evaluation_results.json: baseline.definition; src/evaluator.py.'),
('Kế hoạch code hybrid quá sớm','Hoãn COA, RIME và hybrid sang STEP 3. STEP 2 tập trung dữ liệu → hình học → thời tiết → constraints → evaluator → kiểm thử. Chỉ chuyển bước sau khi đủ 16 tiêu chí.','Mục K báo cáo; README.md phần mục tiêu/trình tự; src/evaluator.py; outputs/test_results.txt. README vẫn cần cập nhật trạng thái.')])
bang(16,[
('Điểm đi / điểm đến','Hải Phòng (106.8333°E, 20.6667°N) → Cái Mép (107.0800°E, 10.4200°N)','Điểm tiếp cận giả định, WGS84; không phải tọa độ luồng tàu chính thức. scenario.yaml và manual_routes.json.'),
('Khởi hành UTC','2024-10-10T00:00:00Z','Tương đương 07:00 ngày 10/10/2024 tại Việt Nam.'),
('Coverage UTC','Gió/sóng: 10/10 00:00 → 14/10 23:00/2024. Dòng chảy: 10/10 00:00 → 14/10 00:00/2024.','ETA R03: 12/10 20:02 UTC, trong coverage; đệm gió/sóng khoảng 50,96 giờ.'),
('Bounding box','[105, 111, 9, 22] theo [minLon, maxLon, minLat, maxLat]','Dòng chảy thực tế: 105.000015–110.916679°E; 9–22°N. Giữ các lưới riêng.'),
('Tàu / nhiên liệu','Handysize 40.000 DWT giả định; STW=12 kn; P=5.000 kW; SFOC=190 g/kWh; HFO; CF=3,114 tCO₂/t-fuel.','config/ship.json; CF tạm giả định, chưa đối chiếu bảng nguồn để xác nhận.'),
('Waypoint giữa','R01: 9; R02: 3; R03: 9. Tổng điểm: 11/5/11.','Tăng số điểm để đi vòng bờ và tiếp cận cảng; khác lựa chọn 2–4 ban đầu. Cần thống nhất với giảng viên; intermediate_waypoint_count trong YAML vẫn là 2 và cần đồng bộ.'),
('Lấy mẫu','Tối đa 5 NM giữa hai mẫu.','Kiểm tra lại khoảng cách WGS84 từng cặp; nội suy cung lớn trên cầu để rải điểm.')])
doan(19,'Mini-case dùng đoạn ngoài khơi từ (110.2°E, 15.0°N) đến (110.2°E, 13.5°N), thuận tiện kiểm tra quãng đường và chiều dòng chảy. Giữ một departure UTC và tốc độ qua nước cố định để giảm số yếu tố thay đổi. Gió u10/v10 và sóng swh là dữ liệu bắt buộc. Dòng chảy uo/vo là tùy chọn, có bước thời gian ngày. Khi dòng chảy thiếu, evaluator giữ SOG=STW và ghi current_applied=False. Khi gió/sóng thiếu sau quy tắc tra cứu, tuyến không khả thi. Ba tuyến chính dùng chung điểm đầu/cuối, dữ liệu và evaluator.')
bang(21,[
('Sóng','ERA5; reanalysis-era5-single-levels; expver=0001. swh (m). https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels','120×27×13; 42.120 ô; lưới 0,5°; 10–14/10/2024; bbox mục B.','data/processed/waves.nc; source_register.csv; ảnh C1.'),
('Gió','Cùng dataset ERA5; u10/v10 (m s-1); expver=0001.','120×53×25; 159.000 ô/biến; lưới 0,25°; 10–14/10/2024.','data/processed/wind.nc; normalization_report.json.'),
('Dòng chảy','GLOBAL_MULTIYEAR_PHY_001_030; ID trong register: cmems_mod_glo_phy_my_0.083deg_P1D-m_202311; version 202311. uo/vo (m s-1). https://data.marine.copernicus.eu/product/GLOBAL_MULTIYEAR_PHY_001_030/services','5×157×72; 56.520 ô/biến; khoảng 1/12°; trung bình ngày; lớp 0,494025 m.','data/processed/currents.nc; source_register.csv.'),
('Đất/biển','Natural Earth ne_10m_land 5.1.1; tỷ lệ 1:10 triệu. https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-land/','Dữ liệu toàn cầu: [-180,180]°E, [-90,83.634101]°N; dùng vùng thử nghiệm ở mục B.','data/land/ne_10m_land/ne_10m_land.shp; outputs/maps/map_domain.png.'),
('Tàu/CF','Thông số mục B là giả định mô hình; HFO và CF=3,114 chưa xác minh độc lập.','Tài liệu nhóm dự kiến đối chiếu: BioShip (2023), bảng CF; CHƯA xác nhận trang/bảng.','config/ship.json, trường provenance. Không coi CF là thông số đã được xác nhận bằng tài liệu.')])
thong_ke='\n'.join(f"{ten}: {gia['minimum']:.6f} → {gia['maximum']:.6f} {gia['unit']}; thiếu {gia['missing_percent']:.4f}%." for tap in chuan_hoa for ten,gia in tap['variables'].items())
bang(24,[
('Tệp và lệnh đọc','wind.nc, waves.nc, currents.nc trong data/processed. Lệnh: python src/read_processed.py. In bảng: python tests/print_processed_data.py --file all --all.'),
('Dimensions / variables','Gió: time=120, latitude=53, longitude=25; u10/v10. Sóng: 120×27×13; swh. Dòng chảy: 5×157×72; uo/vo. Depth mặt đã chọn, ghi trong metadata. Toàn bộ coverage được giữ, không chỉ 10 dòng mẫu.'),
('UTC / missing','Coverage mục B. Gió thiếu 0%; sóng 49,002849%; dòng chảy 50,460014% trên toàn bbox, có nhiều ô đất. Đây không phải tỷ lệ thiếu riêng dọc tuyến.'),
('Min/max','Thành phần có dấu theo đông/bắc; không phải độ lớn vận tốc.\n'+thong_ke),
('Lỗi / xử lý','Chuẩn hóa valid_time→time, sắp xếp tọa độ và đơn vị. Giữ NaN trong NetCDF. Truy vấn sóng ven bờ: nếu ô gần nhất thiếu, chọn ô có swh hữu hạn trong 30 NM tại cùng thời điểm được chọn; lưu phương pháp và khoảng cách. Giới hạn 30 NM là giả định, chưa hiệu chuẩn và chưa kiểm tra vật cản giữa ô nguồn với điểm truy vấn.')])
doan(26,'Hình C1. Minh chứng đọc dữ liệu thật, nguồn: screenshots/2_1_data_audit.png. Ngày tải và giấy phép chi tiết lưu trong data/source_register.csv (23/10/2026; ERA5: CC-BY-4.0, Marine: licence của dịch vụ, Natural Earth: public domain theo register).')
anh_sau(26,du_an/'screenshots/2_1_data_audit.png',15)
doan(29,'Tuyến lưu trong JSON, tọa độ [longitude, latitude], WGS84. Điểm đầu và cuối cố định cho cả ba tuyến; các điểm giữa mô tả tuyến thủ công. Ví dụ: {"route_id":"R01","waypoints":[[106.8333,20.6667],[107.5,20.2],…,[107.08,10.42]]}. Khoảng cách tính bằng Vincenty inverse trên ellipsoid WGS84, đổi mét sang NM bằng 1 NM=1.852 m. Các mẫu trung gian nội suy cung đường tròn lớn trên cầu; khoảng cách mỗi cặp được kiểm tra lại bằng WGS84. Có sai khác rất nhỏ giữa tổng đoạn gốc và tổng các khoảng mẫu, cần hiểu rõ khi đối chiếu số làm tròn.')
bang(30,[(r['route_id']+' – '+('cắt đất' if r['route_id']=='R02' else 'tuyến thử'),'; '.join(f'({a:g},{b:g})' for a,b in d['waypoints']),f"{r['distance_nm']:.6f}",'outputs/maps/manual_routes.png') for r,d in zip(tuyen,duong_di)])
doan(33,'Mỗi đoạn waypoint được chia thành khoảng tối đa 5 NM. Mặt nạ Natural Earth kiểm tra điểm đầu/giữa/cuối, sau đó kiểm giao cắt đoạn nhỏ với các cạnh polygon; vì vậy không chỉ kiểm waypoint. R02 cắt đất tại các đoạn gốc 1–4; R01/R03 không cắt theo bộ polygon hiện có. Test T03 bổ sung dùng polygon giả lập nằm giữa hai đầu ngoài đất. Natural Earth có giới hạn tỷ lệ và không mô tả đầy đủ luồng, độ sâu, cầu cảng hoặc đảo nhỏ; kết quả không thay thế hải đồ.')
bang(35,[
('Đi qua đất','Hard','Chỉ số segment giao polygon','feasible=False; LAND_CROSSING; fitness=None.'),
('Vùng cấm','Ngoài phạm vi hiện tại','Chưa có dataset hoặc phép kiểm','CHƯA TRIỂN KHAI; không tuyên bố tuyến đã kiểm vùng cấm.'),
('Sóng >2 m','Soft','(Hs−2)/2, chặn [0,1]','WAVE_HEIGHT_EXCEEDED; vẫn có thể feasible. Ngưỡng giả định.'),
('Sai tọa độ / thiếu dữ liệu','Hard cho gió/sóng','Ngoài miền hoặc missing sau quy tắc tra cứu','MANDATORY_WEATHER_INVALID; fitness=None. Tọa độ sai có thể bị validator ném lỗi, chưa mọi nhánh đều trả dict.'),
('Vi phạm khác','Hard / Soft','Đoạn ≤0,01 NM, spacing >5 NM, SOG≤0: hard. Đường vòng >1,05×R01: soft.','NEAR_ZERO_SEGMENT; SAMPLING_SPACING_INVALID; NON_POSITIVE_SOG; EXCESSIVE_DETOUR.')])
doan(38,'Tách khả thi khỏi chất lượng: có hard violation thì feasible=False, fitness=None. Fitness của tuyến hợp lệ hiện bằng fuel_t, không cộng penalty hoặc CO₂. Mức vi phạm chuẩn hóa được lưu riêng: sóng theo tỷ lệ vượt ngưỡng; đường vòng theo max(0, distance/reference−1,05)×1,0, từng mức chặn [0,1]. Tổng cộng các bản ghi có thể lớn hơn 1 và phụ thuộc mật độ mẫu; chưa dùng tổng này làm điểm tối ưu. R03 có soft EXCESSIVE_DETOUR (ratio≈1,055322), không có vi phạm sóng trong lần chạy hiện có.')
bang(40,[
('Input / output','evaluate_route(route, departure_utc, ship, weather, land, cfg). Trả feasible, violations, distance_nm, duration_h, fuel_t, co2_t, fitness, segments.','src/evaluator.py; API chung, không gọi thuật toán tối ưu.'),
('Khoảng cách','Vincenty WGS84; 1 NM=1.852 m.','src/route_geometry.py; T01/T02 và test một độ xích đạo.'),
('Thời gian','Δt=Δd/SOG; STW=12 kn. SOG=STW+1,94384449×(uo×hướng đông+vo×hướng bắc).','Tra cứu ở đầu khoảng mẫu; tích phân tiến. Thiếu dòng chảy thì bỏ hiệu chỉnh và ghi lại; không mô hình hóa trôi ngang/điều chỉnh hướng lái.'),
('Nhiên liệu','Fuel_t=Σ(5.000×190×Δt_h)/1.000.000.','Công suất/SFOC cố định; tham số giả định, không tự coi MCR là tải liên tục.'),
('CO₂','CO₂_t=Fuel_t×3,114 (HFO).','Estimated tank-to-wake; không phải vòng đời; CF còn cần xác nhận nguồn.'),
('Fitness / feasibility','feasible khi không có hard; fitness=fuel_t nếu feasible.','Không cộng fuel và CO₂ như hai mục tiêu độc lập. Mọi tuyến dùng chung hàm.')])
doan(43,'Lượt chạy R01 khởi hành 10/10/2024 00:00 UTC, đến 12/10/2024 14:41:20 UTC. Mỗi hàng dưới là một segment gốc; Hs, u10/v10 và uo/vo là mẫu đầu segment, không phải giá trị trung bình. Δt/fuel cộng toàn bộ khoảng mẫu trong segment. Các tọa độ đầu/cuối xem D1; nhật ký đầy đủ và SOG từng mẫu có trong evaluation_results.json. CO₂ segment = Fuel_kg/1.000×3,114. Mẫu đầu tiên: SOG=11,996732 kn, Δt=0,390063 h, fuel=370,559841 kg; CO₂≈1,153923 t.')
hang=[]
for s in tuyen[0]['segments']:
    w=s['sample_intervals'][0]['weather']
    def so(x):return 'thiếu' if x is None else f'{x:.3f}'
    hang.append((str(s['segment_index']),f"{s['distance_nm']:.3f}",s['departure_utc'][:19].replace('T',' '),f"Hs={so(w['wave_hs_m'])} m; u/v={so(w['wind_u_mps'])}/{so(w['wind_v_mps'])}; uo/vo={so(w['current_u_mps'])}/{so(w['current_v_mps'])} m/s",f"{s['duration_h']:.3f}",f"{s['fuel_t']*1000:.3f}"))
bang(44,hang)
b=Table(cac_nut[47],tai_lieu._body)
rut_gon={k:tuyen[0][k] for k in ['route_id','feasible','violations','distance_nm','duration_h','fuel_t','co2_t','fitness']}
b.cell(0,0).text=json.dumps(rut_gon,ensure_ascii=False,indent=2)
doan(49,'Trích trực tiếp outputs/evaluation_results.json, tuyến R01. Các giá trị biểu diễn ước tính mô hình, không phải đo đạc nhiên liệu/CO₂ của tàu thực.')
bang(51,[
('Baseline','R01: tuyến tham chiếu thủ công khả thi trong mô hình. Rhumb Line giữ hướng, không mặc nhiên ngắn nhất.'),
('Căn cứ hợp lệ','Không cắt polygon Natural Earth; spacing đạt; gió/sóng hợp lệ theo quy tắc hiện tại; cùng departure. Chưa có vùng cấm, bathymetry hay giới hạn mớn nước.'),
('Evaluator chung','Cả R01/R02/R03 chạy evaluate_route(); xem evaluation_results.json và src/evaluator.py.'),
('Fuel và CO₂','Không cộng đồng thời vì CF cố định: CO₂=3,114×fuel. Fuel là mục tiêu chính.'),
('Trọng số / thời gian','Không có tổng mục tiêu có trọng số. expected_max_duration_h=72 là kỳ vọng trong config, chưa là hard constraint được evaluator thực thi. Phải kiểm coverage bắt buộc; điểm đích cuối chưa được truy vấn thời tiết riêng nên còn thiếu kiểm tra ETA cuối tuyệt đối.')])
mong_doi=['0 NM','Chênh lệch <1e-9 NM','Hai đầu ngoài đất, segment cắt đất bị loại','Chỉ số dương, feasible=True','Invalid, không điền 0','CO₂ tăng đúng tỷ lệ','Đầu ra giống nhau','Thời gian thuận < tĩnh < ngược','Báo invalid, fitness=None','Distance và thời gian tăng']
b=Table(cac_nut[55],tai_lieu._body)
ten_test=[r.cells[1].text for r in list(b.rows)[1:]]
bang(55,[(x['id'],ten_test[i],mong_doi[i],x['details'],'PASS' if x['passed'] else 'FAIL') for i,x in enumerate(kiem_chung['checks'])])
doan(54,'Log pytest sẵn có: 33 passed in 27.92s. Để đối chiếu đúng 10 tình huống của biểu mẫu, đã chạy thêm script kiểm chứng độc lập; 10/10 đạt. Các ca giả lập kiểm toán học/logic, không thay thế kiểm tra dữ liệu thực. Timestamp UTC: '+kiem_chung['timestamp_utc']+'. Script/log bổ sung ở thư mục temp cạnh báo cáo.')
doan(58,'Bài kiểm tra toán học độc lập (không phải tàu thực): d=100 NM, SOG=10 kn → Δt=10 h. P=1.000 kW, SFOC=200 g/kWh → Fuel=1.000×200×10/1.000=2.000 kg=2 t. Với CF minh họa 3,114 → CO₂=6,228 t. Code tinh_nhien_lieu_tan()/tinh_co2_tan() trả 10 h, 2 t, 6,228 t; chênh lệch bằng 0 ở độ chính xác hiển thị. Bằng chứng: test_vi_du_tinh_tay_100_nm và temp/kiem_chung_bao_cao.json.')
bang(60,[
('ModuleNotFoundError numpy/pandas trên máy thành viên','Python chạy code chưa cài thư viện trong đúng môi trường','Cài bằng chính python.exe dùng chạy script: python -m pip install -r requirements.txt. Cần xác nhận chạy lại trên máy từng thành viên.'),
('Bản đồ khác dù copy mã','Tệp manual_routes.json trên máy bạn có thể khác bản cuối','Đồng bộ JSON và kiểm counts R01/R02/R03=11/5/11. Bản đồ hiện có và manual_routes.json là bằng chứng cục bộ.'),
('Sóng NaN ở điểm sát bờ','Ô gần nhất trên lưới 0,5° bị mask','Chọn ô hữu hạn gần nhất ≤30 NM, ghi selection_method/distance; test ven bờ pass. Đây là thay đổi giả định dữ liệu, chưa chứng minh độ chính xác vật lý.'),
('CSV trống, time Excel hiển thị lạ','NaN xuất thành ô trống; Excel tự suy đoán định dạng','Giữ NetCDF làm nguồn; import CSV với time dạng text; không tự đổi NaN thành 0.')])
bang(63,[
('Bản đồ land/vùng','outputs/maps/map_domain.png; screenshots/2_1_land_domain.png','Có'),
('Bản đồ ba tuyến','outputs/maps/manual_routes.png','Có'),
('Bảng kết quả','outputs/tables/route_results.csv; route_results.png','Có'),
('JSON / segment logs','outputs/evaluation_results.json','Có'),
('Tests / kết quả','tests/; outputs/test_results.txt; temp/kiem_chung_bao_cao.json cạnh báo cáo','Có log; chưa xác nhận ảnh Terminal pytest'),
('README / requirements','README.md; requirements.txt','Có; README chưa cập nhật đầy đủ')])
doan(66,'1. Tàu mẫu, STW, công suất và SFOC là giả định; chưa hiệu chuẩn tàu thực.\n2. CF=3,114 đang ghi provisional; cần xác nhận nguồn và loại nhiên liệu; CO₂ chỉ tank-to-wake.\n3. Gió 0,25°, sóng 0,5°, dòng chảy khoảng 1/12°; thời gian dòng chảy là trung bình ngày. Nearest neighbour không thể hiện biến động dưới ô lưới.\n4. Chọn ô sóng hữu hạn ≤30 NM là giả định; chưa kiểm tra kết nối biển qua đất hoặc độ nhạy bán kính.\n5. Gió/sóng chưa tác động tới tốc độ/công suất. Dòng chảy chỉ chiếu dọc hướng tuyến, chưa giải bài toán giữ hướng do dòng ngang.\n6. Natural Earth 1:10 triệu không thay thế hải đồ, độ sâu, mớn nước, vùng cấm và luồng cảng.\n7. Tra cứu thời tiết tại đầu khoảng mẫu; chưa kiểm riêng điểm đích cuối. Giới hạn 72 h chưa được thực thi thành constraint.\n8. Các chỉ số R02 là phép tích lũy chẩn đoán trên tuyến không khả thi; không so sánh để công bố tiết kiệm.\n9. Bản đồ chưa phủ trường Hs thật theo UTC như nhiệm vụ 2.8 đề nghị. Cần bổ sung trước nghiệm thu đầy đủ.\n10. Chưa chạy tối ưu COA/RIME/hybrid và chưa đủ điều kiện kết luận tuyến tối ưu hoặc mức tiết kiệm.')
bang(68,[
('Đặng Long Ngũ','Kịch bản, tuyến, hình học, tích hợp evaluator','config/; data/routes/; src/route_geometry.py; src/evaluator.py','Chưa có biên bản xác nhận; Nguyệt/Thùy rà soát theo phân công.'),
('Nguyễn Trần Như Nguyệt','Nguồn dữ liệu, metadata, chuẩn hóa, weather_at','data/source_register.csv; src/normalize_data.py; src/weather.py','Chưa có biên bản xác nhận; Ngũ/Thùy rà soát theo phân công.'),
('Nguyễn Phương Thùy','Land mask, constraints, tests, bản đồ và bảng','src/map_domain.py; src/constraints.py; tests/; outputs/maps/','Chưa có biên bản xác nhận; Ngũ/Nguyệt rà soát theo phân công.')])
doan(71,'1. Quy tắc sóng ven bờ: đã thử ô gần nhất và gặp NaN; ô hữu hạn gần nhất cách khoảng 16–23,4 NM. Hiện cho phép ≤30 NM. Xin thầy xác nhận mức chấp nhận cho mô hình thử và yêu cầu kiểm tra độ nhạy/kết nối biển hoặc thay dataset/điểm tiếp cận.')
doan(72,'2. Mô hình tàu/khí tượng: đang giữ STW=12 kn, P=5.000 kW, SFOC=190 và CF=3,114 giả định; gió/sóng chỉ dùng kiểm dữ liệu/ràng buộc. Xin thầy chốt phạm vi toy model và nguồn cần xác minh CF trước khi báo cáo phát thải.')
doan(73,'3. Phạm vi nghiệm thu: waypoint giữa thực tế 9/3/9 khác giá trị 2 trong YAML; README chưa đồng bộ; còn kiểm ETA cuối, giới hạn thời gian và hình phủ Hs. Xin thầy xác nhận lựa chọn waypoint và thứ tự hoàn thiện các kiểm tra trước STEP 3.')
bang(75,[
('Đọc dữ liệu','python src/read_processed.py; metadata tại normalization_report.json; ảnh C1.','Nhật ký cục bộ; Nguyệt xác nhận lại.'),
('Đánh giá ba tuyến','python src/evaluator.py; evaluation_results.json: R01/R03 feasible, R02 invalid.','Nhật ký cục bộ; Ngũ xác nhận lại.'),
('Unit tests','python -m pytest -q; log 33 passed in 27.92s; bổ sung 10/10 ca biểu mẫu.','Nhật ký cục bộ; Thùy xác nhận lại.'),
('Bản đồ / giao cắt','manual_routes.png; route_geometry.json: R01/R03 không cắt, R02 cắt đoạn 1–4.','Nhật ký cục bộ; cả nhóm xác nhận.')])
doan(77,'Nhật ký kiểm chứng bổ sung lúc '+kiem_chung['timestamp_utc']+': 10/10 ca đạt. Tệp temp/kiem_chung_bao_cao.json và script temp/kiem_chung_bao_cao.py đi kèm bản báo cáo. Log pytest gốc outputs/test_results.txt ghi 33 passed in 27.92s; không gộp thành 43 unit tests.')
for i in range(80,94):
    p=Paragraph(cac_nut[i],tai_lieu._body)
    p.text=p.text.replace('☐','☑',1)
doan(94,'☐  15. README đã có nhưng còn trạng thái/đường dẫn cũ; cần hoàn chỉnh hướng dẫn chạy và giới hạn mô hình.')
doan(95,'☐  16. Chưa có xác nhận cả ba thành viên tự giải thích luồng dữ liệu và một lỗi minh họa.')
bang(97,[
('Số checklist đạt /16','14/16 theo bằng chứng hiện có, có các giới hạn kỹ thuật nêu ở I1/J1; chưa nghiệm thu cuối.'),
('Data thật / log truy cập','Có tệp dữ liệu, source_register và ảnh đọc; thời điểm tải theo register, không phải nhật ký máy chủ.'),
('10 tình huống kiểm thử','10/10 kiểm chứng bổ sung PASS; bộ pytest hiện có 33 PASS.'),
('Tuyến cắt đất bị loại','Có; R02 feasible=False, LAND_CROSSING, fitness=None.'),
('COA–RIME ở STEP 2','Chưa triển khai; hoãn sang STEP 3 sau nghiệm thu.'),
('Đề nghị','Cần bổ sung mục 15–16 và rà soát các giới hạn ở I1/J1. Chưa đề nghị chuyển STEP 3.')])

# Chèn phụ lục hình và số liệu, giữ toàn bộ trình tự A–K của mẫu.
tai_lieu.add_page_break()
tai_lieu.add_heading('PHỤ LỤC 1. BẢN ĐỒ VÀ KẾT QUẢ THẬT',level=1)
tai_lieu.add_paragraph('Hình PL1. Ba tuyến thủ công; nguồn outputs/maps/manual_routes.png. Các điểm gần cảng có thể chồng nhau; kết luận giao cắt dựa trên kiểm hình học.')
tai_lieu.add_picture(str(du_an/'outputs/maps/manual_routes.png'),width=Cm(14.5))
tai_lieu.add_page_break()
tai_lieu.add_heading('Bảng PL1. So sánh các tuyến theo cùng evaluator',level=2)
bt=tai_lieu.add_table(rows=1,cols=7)
bt.style='Table Grid'
for o,s in zip(bt.rows[0].cells,['Tuyến','NM','Giờ','Fuel (t)','CO₂ (t)','Khả thi','Fitness']):o.text=s
for r in tuyen:
    vals=[r['route_id'],f"{r['distance_nm']:.3f}",f"{r['duration_h']:.3f}",f"{r['fuel_t']:.3f}",f"{r['co2_t']:.3f}",'Có' if r['feasible'] else 'Không','—' if r['fitness'] is None else f"{r['fitness']:.3f}"]
    for o,s in zip(bt.add_row().cells,vals):o.text=s
tai_lieu.add_paragraph('Nguồn: outputs/evaluation_results.json và outputs/tables/route_results.csv. R01: không vi phạm; R02: 1 vi phạm cắt đất và 90 bản ghi thời tiết không hợp lệ; R03: 1 soft violation đường vòng. Fuel/CO₂ chỉ là ước tính; số R02 không dùng để so sánh lợi ích. Chưa có kết quả tối ưu.')
tai_lieu.add_picture(str(du_an/'outputs/tables/route_results.png'),width=Cm(16.5))
tai_lieu.add_paragraph('Hình PL2. Bảng xuất tự động từ result_table.py; nguồn outputs/tables/route_results.png.')
tai_lieu.add_heading('Bảng PL2. Đối chiếu CO₂ từng segment R01',level=2)
bt=tai_lieu.add_table(rows=1,cols=4);bt.style='Table Grid'
for o,s in zip(bt.rows[0].cells,['Segment','Fuel (t)','CF (tCO₂/t-fuel)','CO₂ tính từ fuel (t)']):o.text=s
for s in tuyen[0]['segments']:
    for o,v in zip(bt.add_row().cells,[str(s['segment_index']),f"{s['fuel_t']:.6f}",'3,114',f"{s['fuel_t']*3.114:.6f}"]):o.text=v
tai_lieu.add_paragraph('Các số CO₂ segment tính lại từ fuel segment bằng cùng CF; tổng có thể lệch chữ số cuối do làm tròn. Nhật ký mẫu thời tiết/SOG nằm trong JSON gốc.')

# Định dạng các bảng có nhiều nội dung, lặp đầu bảng khi sang trang.
for b in tai_lieu.tables:
    if b.rows:
        pr=b.rows[0]._tr.get_or_add_trPr()
        if pr.find(qn('w:tblHeader')) is None:pr.append(OxmlElement('w:tblHeader'))
    for hang in b.rows:
        pr=hang._tr.get_or_add_trPr()
        if pr.find(qn('w:cantSplit')) is None:pr.append(OxmlElement('w:cantSplit'))
        for o in hang.cells:
            for p in o.paragraphs:
                p.paragraph_format.space_after=Pt(4)
                p.paragraph_format.keep_with_next=False
                for r in p.runs:r.font.size=Pt(9)
for p in tai_lieu.paragraphs:
    if not p.style.name.startswith(('Heading','Title','Subtitle')):
        p.paragraph_format.space_after=Pt(6)
        for r in p.runs:
            if r.font.size is None:r.font.size=Pt(10.5)
for chi_so in (39,67):
    Paragraph(cac_nut[chi_so],tai_lieu._body).paragraph_format.page_break_before=True
tai_lieu.save(tep_ra)
print(tep_ra)
