from pathlib import Path
import io
import re
import tokenize


THU_MUC_DU_AN = Path(r"C:\Users\Admin\OneDrive\Desktop\GreenShip_STEP2")
CAC_TEP = list((THU_MUC_DU_AN / "src").glob("*.py")) + list(
    (THU_MUC_DU_AN / "tests").glob("*.py")
)

# Chỉ đổi tên định danh do dự án tự đặt. Không đổi tên thư viện hoặc thuộc tính thư viện.
BANG_DOI_TEN = {
    "PROJECT_ROOT": "THU_MUC_GOC",
    "RAW_DIR": "THU_MUC_DU_LIEU_GOC",
    "OUTPUT_DIR": "THU_MUC_KET_QUA",
    "PROCESSED_DIR": "THU_MUC_DA_XU_LY",
    "INPUTS": "CAC_DAU_VAO",
    "DATASETS": "CAC_BO_DU_LIEU",
    "CANONICAL_UNITS": "DON_VI_CHUAN",
    "FILES": "CAC_TEP_DU_LIEU",
    "QUERIES": "CAC_TRUY_VAN",
    "SHAPEFILE": "TEP_SHAPEFILE",
    "SCENARIO_FILE": "TEP_KICH_BAN",
    "MAP_DIR": "THU_MUC_BAN_DO",
    "DEFAULT_OUTPUT_FILE": "TEP_KET_QUA_MAC_DINH",
    "DEFAULT_PROCESSED_DIR": "THU_MUC_XU_LY_MAC_DINH",
    "DEFAULT_ROUTES_FILE": "TEP_TUYEN_MAC_DINH",
    "DEFAULT_SCENARIO_FILE": "TEP_KICH_BAN_MAC_DINH",
    "DEFAULT_SHAPEFILE": "TEP_SHAPEFILE_MAC_DINH",
    "OUTPUT_FILE": "TEP_KET_QUA",
    "METRES_PER_NAUTICAL_MILE": "SO_MET_MOI_HAI_LY",
    "Point": "Diem",
    "routes": "cac_tuyen",
    "route": "tuyen",
    "route_id": "ma_tuyen",
    "waypoints": "cac_diem_tuyen",
    "results": "cac_ket_qua",
    "result": "ket_qua",
    "rows": "cac_dong",
    "row": "dong",
    "path": "duong_dan",
    "paths": "cac_duong_dan",
    "input_path": "duong_dan_dau_vao",
    "output_path": "duong_dan_ket_qua",
    "file_path": "duong_dan_tep",
    "figure_path": "duong_dan_hinh",
    "check_path": "duong_dan_kiem_tra",
    "map_path": "duong_dan_ban_do",
    "report_path": "duong_dan_bao_cao",
    "csv_path": "duong_dan_csv",
    "json_path": "duong_dan_json",
    "dataset": "bo_du_lieu",
    "datasets": "cac_bo_du_lieu",
    "variables": "cac_bien",
    "variable": "bien",
    "values": "cac_gia_tri",
    "value": "gia_tri",
    "frame": "bang_du_lieu",
    "display": "bang_hien_thi",
    "fig": "hinh",
    "ax": "truc",
    "ring": "vong_da_giac",
    "rings": "cac_vong_da_giac",
    "point": "diem",
    "points": "cac_diem",
    "start": "diem_dau",
    "end": "diem_cuoi",
    "sampled": "cac_diem_mau",
    "samples": "cac_mau",
    "sample_gaps": "cac_khoang_cach_mau",
    "gap": "khoang_cach",
    "latitude": "vi_do",
    "longitude": "kinh_do",
    "latitudes": "cac_vi_do",
    "longitudes": "cac_kinh_do",
    "lat": "vi_do",
    "lon": "kinh_do",
    "timestamp": "thoi_diem",
    "query_time": "thoi_diem_truy_van",
    "query_time_naive": "thoi_diem_khong_mui_gio",
    "query": "truy_van",
    "notes": "cac_ghi_chu",
    "note": "ghi_chu",
    "errors": "cac_loi",
    "error": "loi",
    "missing": "cac_tep_thieu",
    "missing_variables": "cac_bien_thieu",
    "store": "kho_du_lieu",
    "weather_store": "kho_thoi_tiet",
    "report": "bao_cao",
    "reports": "cac_bao_cao",
    "geometry_report": "bao_cao_hinh_hoc",
    "distance_nm": "khoang_cach_nm",
    "maximum_spacing_nm": "khoang_cach_toi_da_nm",
    "land_mask": "mat_na_dat",
    "violating_segments": "cac_doan_vi_pham",
    "scenario": "kich_ban",
    "domain": "pham_vi",
    "origin": "diem_di",
    "destination": "diem_den",
    "origins": "cac_diem_di",
    "destinations": "cac_diem_den",
    "endpoints": "cac_diem_dau_cuoi",
    "styles": "cac_kieu_duong",
    "style": "kieu_duong",
    "parser": "bo_phan_tich",
    "args": "tham_so",
    "selected": "du_lieu_da_chon",
    "selected_files": "cac_tep_da_chon",
    "finite": "mat_na_huu_han",
    "missing_count": "so_gia_tri_thieu",
    "missing_percent": "ty_le_thieu",
    "total_count": "tong_so_gia_tri",
    "valid_count": "so_gia_tri_hop_le",
    "minimum": "gia_tri_nho_nhat",
    "maximum": "gia_tri_lon_nhat",
    "name": "ten",
    "group": "nhom",
    "group_name": "ten_nhom",
    "specification": "dac_ta",
    "common": "thong_tin_chung",
    "data": "du_lieu",
    "bounds": "gioi_han",
    "lookup": "ket_qua_tra_cuu",
    "wind": "gio",
    "waves": "song",
    "currents": "dong_chay",
    "mandatory_valid": "du_lieu_bat_buoc_hop_le",
    "raw_routes": "cac_tuyen_tho",
    "raw_route": "tuyen_tho",
    "raw_waypoints": "cac_diem_tuyen_tho",
    "seen_ids": "cac_ma_da_gap",
    "payload": "noi_dung",
    "spacing": "khoang_cach_mau",
    "sample_gaps": "cac_khoang_cach_mau",
    "largest_gap": "khoang_cach_lon_nhat",
    "interval_count": "so_khoang",
    "segment_points": "cac_diem_doan",
    "segment_bbox": "hop_bao_doan",
    "midpoint": "diem_giua",
    "bounding_boxes": "cac_hop_bao",
    "bbox": "hop_bao",
    "crosses_land": "cat_dat",
    "required_coordinates": "cac_toa_do_bat_buoc",
    "missing_coordinates": "cac_toa_do_thieu",
    "surface_depth": "do_sau_mat",
    "original_unit": "don_vi_goc",
    "variable_stats": "thong_ke_bien",
    "columns": "cac_cot",
    "selected": "phan_da_chon",
    "preferred": "cac_cot_uu_tien",
    "remaining": "cac_cot_con_lai",
    "print_all": "in_toan_bo",
    "candidates": "cac_ten_ung_vien",
    "lat_name": "ten_vi_do",
    "lon_name": "ten_kinh_do",
    "time_name": "ten_thoi_gian",
    "depth_name": "ten_do_sau",
    "ds": "bo_du_lieu_tho",
    "stream": "luong_tep",
    "header": "dau_tep",
    "record_header": "dau_ban_ghi",
    "_record_number": "_so_ban_ghi",
    "content": "noi_dung_ban_ghi",
    "content_length_words": "do_dai_ban_ghi",
    "shape_type": "loai_hinh",
    "number_of_parts": "so_phan",
    "number_of_points": "so_diem",
    "parts": "cac_vi_tri_phan",
    "point_offset": "vi_tri_diem",
    "boundaries": "cac_ranh_gioi",
    "inside": "nam_ben_trong",
    "crosses": "co_giao_nhau",
    "intersection_x": "kinh_do_giao",
    "crossing_x": "kinh_do_cat",
    "previous_x": "kinh_do_truoc",
    "previous_y": "vi_do_truoc",
    "current_x": "kinh_do_hien_tai",
    "current_y": "vi_do_hien_tai",
    "north": "phia_bac",
    "south": "phia_nam",
    "east": "phia_dong",
    "west": "phia_tay",
    "endpoint": "diem_dau_cuoi",
    "mini": "truong_hop_nho",
    "mini_points": "cac_diem_truong_hop_nho",
    "mini_status": "trang_thai_truong_hop_nho",
    "output": "du_lieu_xuat",
    "table": "bang",
    "cell": "o_bang",
    "_column": "_cot",
    "routes_file": "tep_tuyen",
    "shapefile": "tep_shapefile",
    "processed_dir": "thu_muc_da_xu_ly",
    "time_utc": "thoi_gian_utc",
    "first": "diem_thu_nhat",
    "second": "diem_thu_hai",
    "third": "diem_thu_ba",
    "first_start": "dau_doan_thu_nhat",
    "first_end": "cuoi_doan_thu_nhat",
    "second_start": "dau_doan_thu_hai",
    "second_end": "cuoi_doan_thu_hai",
    "edge_start": "dau_canh",
    "edge_end": "cuoi_canh",
    "closed_ring": "cac_canh_vong_khep_kin",
    "containing_ring_count": "so_vong_chua_diem",
    "fraction": "ti_le",
    "gaps": "cac_khoang_cach",
    "angle": "goc",
    "coefficient": "he_so",
    "vector1": "vecto_1",
    "vector2": "vecto_2",
    "weight1": "trong_so_1",
    "weight2": "trong_so_2",
    "dot": "tich_vo_huong",
    "lat1": "vi_do_1",
    "lat2": "vi_do_2",
    "lon1": "kinh_do_1",
    "lon2": "kinh_do_2",
    "longitude_difference": "chenh_lech_kinh_do",
    "lambda_value": "gia_tri_lambda",
    "previous_lambda": "lambda_truoc",
    "delta_lat": "chenh_lech_vi_do",
    "delta_lon": "chenh_lech_kinh_do",
    "delta_sigma": "chenh_lech_sigma",
    "factor_a": "he_so_a",
    "factor_b": "he_so_b",
    "invalid_file": "tep_khong_hop_le",
    "item": "muc",
    "raw": "du_lieu_tho",
    "exc_type": "loai_ngoai_le",
    "exc_value": "gia_tri_ngoai_le",
    "traceback": "vet_loi",
    "_scalar": "chuyen_gia_tri_don",
    "_coord_name": "tim_ten_toa_do",
    "inspect_file": "kiem_tra_tep",
    "write_audit_figure": "ghi_hinh_kiem_tra",
    "read_polygon_rings": "doc_cac_vong_da_giac",
    "point_in_ring": "diem_nam_trong_vong",
    "point_on_land": "diem_nam_tren_dat",
    "overlaps_domain": "giao_voi_pham_vi",
    "_iso_utc": "dinh_dang_utc",
    "normalize_one": "chuan_hoa_mot_bo",
    "utc_text": "chuoi_utc",
    "read_file": "doc_tep",
    "_validate_point": "kiem_tra_diem",
    "_parse_waypoint": "doc_diem_tuyen",
    "load_routes": "doc_cac_tuyen",
    "_haversine_distance_m": "tinh_khoang_cach_haversine_m",
    "geodesic_distance_m": "tinh_khoang_cach_trac_dia_m",
    "geodesic_distance_nm": "tinh_khoang_cach_trac_dia_nm",
    "_great_circle_point": "noi_suy_duong_tron_lon",
    "sample_segment": "chia_diem_tren_doan",
    "sample_route": "chia_diem_tren_tuyen",
    "route_distance_nm": "tinh_khoang_cach_tuyen_nm",
    "_ring_bbox": "tao_hop_bao_vong",
    "_bbox_overlaps": "hai_hop_bao_giao_nhau",
    "_point_in_ring": "diem_o_trong_vong",
    "_orientation": "tinh_huong_ba_diem",
    "_on_segment": "diem_nam_tren_doan",
    "_segments_intersect": "hai_doan_giao_nhau",
    "LandMask": "MatNaDatLien",
    "check_route_land_intersection": "kiem_tra_tuyen_cat_dat",
    "evaluate_route_geometry": "danh_gia_hinh_hoc_tuyen",
    "_configured_spacing": "doc_khoang_cach_cau_hinh",
    "build_report": "tao_bao_cao",
    "_utc_timestamp": "doi_sang_thoi_diem_utc",
    "WeatherStore": "KhoDuLieuThoiTiet",
    "_lookup": "tra_cuu",
    "_invalid_result": "tao_ket_qua_khong_hop_le",
    "parse_args": "doc_tham_so_dong_lenh",
    "dataset_table": "tao_bang_du_lieu",
    "print_table": "in_bang_du_lieu",
    "test_exactly_three_manual_routes_exist": "test_co_dung_ba_tuyen_thu_cong",
    "test_every_route_has_at_least_two_waypoints": "test_moi_tuyen_co_it_nhat_hai_diem",
    "test_all_routes_share_origin_and_destination": "test_cac_tuyen_chung_diem_di_va_diem_den",
    "test_all_coordinates_are_in_valid_ranges": "test_moi_toa_do_nam_trong_gioi_han",
    "test_one_degree_at_equator_is_about_sixty_nautical_miles": "test_mot_do_xich_dao_xap_xi_sau_muoi_hai_ly",
    "test_every_route_has_positive_distance": "test_moi_tuyen_co_khoang_cach_duong",
    "test_segment_sampling_never_exceeds_five_nautical_miles": "test_chia_doan_khong_vuot_nam_hai_ly",
    "test_sampling_preserves_segment_endpoints": "test_chia_diem_giu_nguyen_hai_dau_doan",
    "test_expected_land_classification": "test_phan_loai_cat_dat_dung_du_kien",
    "test_r03_is_an_alternative_not_claimed_as_shortest": "test_r03_la_tuyen_thay_the_khong_goi_la_ngan_nhat",
    "test_invalid_longitude_is_rejected": "test_loai_kinh_do_khong_hop_le",
    "test_open_sea_query_is_valid": "test_truy_van_ngoai_bien_hop_le",
    "test_outside_spatial_domain_is_invalid": "test_ngoai_pham_vi_khong_gian_khong_hop_le",
    "test_outside_time_domain_is_invalid": "test_ngoai_pham_vi_thoi_gian_khong_hop_le",
    "test_missing_land_cell_is_not_replaced_by_zero": "test_o_thieu_tren_dat_khong_bi_thay_bang_khong",
}

BANG_DOI_CHU = {
    "Run reproducible STEP 2 weather lookup checks and save their output.":
        "Chạy các truy vấn thời tiết STEP 2 có thể lặp lại và lưu kết quả.",
    "Audit the raw NetCDF inputs used by GreenShip STEP 2.":
        "Kiểm tra các tệp NetCDF gốc được dùng trong GreenShip STEP 2.",
    "This script reads files without modifying them and writes machine-readable":
        "Chương trình chỉ đọc tệp, không sửa dữ liệu và ghi thông tin có cấu trúc",
    "metadata and quality statistics to outputs/. Missing values remain missing.":
        "cùng thống kê chất lượng vào outputs/. Giá trị thiếu vẫn được giữ nguyên.",
    "Save a compact generated result; this is not a terminal screenshot.":
        "Lưu bảng kết quả gọn; đây không phải ảnh chụp Terminal.",
    "Draw the STEP 2 data domain and check model endpoints against land polygons.":
        "Vẽ miền dữ liệu STEP 2 và kiểm tra các điểm đầu cuối với polygon đất liền.",
    "The Natural Earth shapefile is read with Python's standard library so this":
        "Tệp Natural Earth được đọc bằng thư viện chuẩn của Python để chương trình",
    "evidence script does not add a GIS package dependency. Later geometric route":
        "không phải cài thêm gói GIS. Phần kiểm tra hình học tuyến ở bước sau",
    "intersection code should use a tested geometry library.":
        "cần dùng phương pháp hình học đã được kiểm thử.",
    "Read Polygon records from an ESRI shapefile as (longitude, latitude) rings.":
        "Đọc các bản ghi Polygon của shapefile ESRI thành vòng (kinh độ, vĩ độ).",
    "Draw the three STEP 2 manual routes over Natural Earth land.":
        "Vẽ ba tuyến thủ công STEP 2 trên nền đất liền Natural Earth.",
    "Normalize GreenShip STEP 2 weather inputs without filling missing values.":
        "Chuẩn hóa dữ liệu thời tiết GreenShip STEP 2 mà không điền giá trị thiếu.",
    "Read and display the three normalized STEP 2 NetCDF files.":
        "Đọc và hiển thị ba tệp NetCDF STEP 2 đã chuẩn hóa.",
    "Evaluate manual route geometry for GreenShip STEP 2.":
        "Đánh giá hình học các tuyến thủ công của GreenShip STEP 2.",
    "This module:": "Mô-đun này:",
    "- reads routes whose waypoint order is [longitude, latitude];":
        "- đọc tuyến có thứ tự tọa độ [kinh độ, vĩ độ];",
    "- calculates WGS84 geodesic distance in nautical miles;":
        "- tính khoảng cách trắc địa WGS84 theo hải lý;",
    "- samples every route segment at no more than the configured spacing;":
        "- chia điểm trên từng đoạn theo khoảng cách tối đa đã cấu hình;",
    "- checks whole route segments against Natural Earth land polygons;":
        "- kiểm tra toàn bộ đoạn tuyến với polygon đất liền Natural Earth;",
    "- writes a deterministic JSON report.": "- ghi báo cáo JSON có kết quả ổn định.",
    "Natural Earth is used only for research screening, not navigation.":
        "Natural Earth chỉ dùng để sàng lọc nghiên cứu, không dùng để dẫn đường.",
    "Return a validated (longitude, latitude) point.":
        "Trả về điểm (kinh độ, vĩ độ) đã được kiểm tra.",
    "Accept [lon, lat] or a mapping with longitude/latitude keys.":
        "Chấp nhận [kinh độ, vĩ độ] hoặc đối tượng có khóa longitude/latitude.",
    "Load and validate manual routes from JSON.": "Đọc và kiểm tra các tuyến thủ công từ JSON.",
    "Stable spherical fallback used only if Vincenty's iteration fails.":
        "Dùng công thức hình cầu ổn định khi phép lặp Vincenty không hội tụ.",
    "Calculate ellipsoidal distance with Vincenty's WGS84 inverse method.":
        "Tính khoảng cách ellipsoid bằng phương pháp nghịch đảo Vincenty trên WGS84.",
    "Return WGS84 geodesic distance in nautical miles.":
        "Trả về khoảng cách trắc địa WGS84 theo hải lý.",
    "Interpolate a point along the short great-circle arc.":
        "Nội suy điểm theo cung đường tròn lớn ngắn.",
    "Sample a segment so every consecutive WGS84 gap is <= the limit.":
        "Chia điểm trên đoạn để mọi khoảng cách WGS84 liên tiếp không vượt giới hạn.",
    "Sample every segment while keeping shared waypoints only once.":
        "Chia điểm trên mọi đoạn và chỉ giữ waypoint chung một lần.",
    "Sum geodesic distances for all original route segments.":
        "Cộng khoảng cách trắc địa của mọi đoạn tuyến gốc.",
    "Natural Earth rings plus bounding boxes for fast screening.":
        "Các vòng Natural Earth và hộp bao dùng để kiểm tra nhanh.",
    "Check every sampled subsegment and return violating original segments.":
        "Kiểm tra từng đoạn nhỏ và trả về các đoạn gốc vi phạm.",
    "Calculate deterministic geometry diagnostics for one route.":
        "Tính các chỉ số hình học ổn định cho một tuyến.",
    "Evaluate all routes and return a serializable report.":
        "Đánh giá mọi tuyến và trả về báo cáo có thể ghi thành JSON.",
    "Nearest-neighbour weather lookup for normalized STEP 2 datasets.":
        "Tra cứu thời tiết theo điểm gần nhất từ dữ liệu STEP 2 đã chuẩn hóa.",
    "Open normalized weather files once and answer deterministic lookups.":
        "Mở các tệp thời tiết đã chuẩn hóa một lần và trả kết quả ổn định.",
    "Convenience interface matching the STEP 2 data contract.":
        "Giao diện tiện dụng tuân theo hợp đồng dữ liệu STEP 2.",
    "Print normalized NetCDF data as terminal tables.":
        "In dữ liệu NetCDF đã chuẩn hóa thành bảng trên Terminal.",
    "Examples:": "Ví dụ:",
    "The --all option can print hundreds of thousands of rows and should only be":
        "Tùy chọn --all có thể in hàng trăm nghìn dòng và chỉ nên dùng",
    "used when a complete terminal dump is explicitly required.":
        "khi thật sự cần hiển thị toàn bộ dữ liệu trên Terminal.",
    "Tests for manual routes, WGS84 distance, sampling, and land screening.":
        "Kiểm thử tuyến thủ công, khoảng cách WGS84, chia điểm và phát hiện đất.",
    "# Even-odd rule handles exterior rings and holes for this diagnostic plot.":
        "# Quy tắc chẵn-lẻ xử lý vòng ngoài và lỗ rỗng trên bản đồ kiểm tra.",
    "# Great-circle interpolation is extremely close over short marine segments.":
        "# Nội suy đường tròn lớn có sai khác rất nhỏ trên các đoạn biển ngắn.",
    "# Recheck with WGS84 and add intervals if ellipsoidal gaps exceed the limit.":
        "# Kiểm tra lại bằng WGS84 và tăng số khoảng nếu vượt giới hạn.",
    "# Endpoints and midpoint detect a segment that lies wholly within land.":
        "# Điểm đầu, điểm giữa và điểm cuối giúp phát hiện đoạn nằm hoàn toàn trên đất.",
    "# Loading before closing the file ensures the returned table owns data.":
        "# Nạp dữ liệu trước khi đóng tệp để bảng trả về vẫn chứa đầy đủ dữ liệu.",
    "# Natural Earth is loaded once because full segment screening is relatively expensive.":
        "# Chỉ nạp Natural Earth một lần vì kiểm tra toàn bộ đoạn cần nhiều thời gian.",
    "Research screening only; not suitable for navigation.":
        "Chỉ dùng để sàng lọc nghiên cứu; không phù hợp cho dẫn đường.",
}


def doi_dinh_danh(noi_dung):
    cac_token = list(tokenize.generate_tokens(io.StringIO(noi_dung).readline))
    ket_qua = []
    token_truoc = None
    for token in cac_token:
        loai, chuoi, bat_dau, ket_thuc, dong = token
        # Không đổi thuộc tính sau dấu chấm để tránh làm hỏng API thư viện.
        if loai == tokenize.NAME and token_truoc != "." and chuoi in BANG_DOI_TEN:
            chuoi = BANG_DOI_TEN[chuoi]
            token = tokenize.TokenInfo(loai, chuoi, bat_dau, ket_thuc, dong)
        ket_qua.append(token)
        if loai not in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT):
            token_truoc = chuoi
    return tokenize.untokenize(ket_qua)


for tep in CAC_TEP:
    noi_dung = tep.read_text(encoding="utf-8")
    for cu, moi in BANG_DOI_CHU.items():
        noi_dung = noi_dung.replace(cu, moi)
    noi_dung = doi_dinh_danh(noi_dung)
    # Giữ nguyên tên tham số bắt buộc của hàm chuẩn và thư viện ngoài.
    noi_dung = noi_dung.replace("diem_dau=1", "start=1")
    noi_dung = noi_dung.replace("            vi_do=vi_do,", "            latitude=vi_do,")
    noi_dung = noi_dung.replace("            kinh_do=kinh_do,", "            longitude=kinh_do,")
    noi_dung = noi_dung.replace("self.rings", "self.cac_vong_da_giac")
    noi_dung = noi_dung.replace("self.bounding_boxes", "self.cac_hop_bao")
    noi_dung = noi_dung.replace("self.processed_dir", "self.thu_muc_da_xu_ly")
    noi_dung = noi_dung.replace("self.datasets", "self.cac_bo_du_lieu")
    noi_dung = noi_dung.replace(".from_shapefile(", ".doc_tu_shapefile(")
    noi_dung = noi_dung.replace("def from_shapefile(", "def doc_tu_shapefile(")
    noi_dung = noi_dung.replace(".contains(", ".chua_diem(")
    noi_dung = noi_dung.replace("def contains(", "def chua_diem(")
    noi_dung = noi_dung.replace(".segment_intersects_land(", ".doan_cat_dat(")
    noi_dung = noi_dung.replace("def segment_intersects_land(", "def doan_cat_dat(")
    noi_dung = noi_dung.replace("._lookup(", ".tra_cuu(")
    noi_dung = noi_dung.replace("def _lookup(", "def tra_cuu(")
    noi_dung = noi_dung.replace("._invalid_result(", ".tao_ket_qua_khong_hop_le(")
    noi_dung = noi_dung.replace("def _invalid_result(", "def tao_ket_qua_khong_hop_le(")
    noi_dung = noi_dung.replace("self.close()", "self.dong()")
    noi_dung = noi_dung.replace("def close(", "def dong(")
    noi_dung = noi_dung.replace("chay_chuong_trinh", "main")
    # Bỏ chú thích kiểu trả về dạng: def ham(...) -> kieu:
    noi_dung = re.sub(r"\)([ \t]*)->[ \t]*[^:\n]+:", r"):", noi_dung)
    if "print(json.dumps" in noi_dung and "# Cau hinh Terminal UTF-8" not in noi_dung:
        if "import sys\n" not in noi_dung:
            noi_dung = noi_dung.replace("import json\n", "import json\nimport sys\n", 1)
        noi_dung = noi_dung.replace(
            "def main():\n",
            "def main():\n"
            "    # Cau hinh Terminal UTF-8 de hien thi tieng Viet co dau.\n"
            "    if hasattr(sys.stdout, \"reconfigure\"):\n"
            "        sys.stdout.reconfigure(encoding=\"utf-8\")\n",
            1,
        )
    tep.write_text(noi_dung, encoding="utf-8")
    print(f"Da cap nhat: {tep}")
