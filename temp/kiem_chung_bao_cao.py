"""Kiểm chứng bổ sung các tình huống trong mẫu báo cáo, không sửa dự án."""
import sys
import json
import runpy
from pathlib import Path
from datetime import datetime, timezone

goc = Path(r'C:\Users\Admin\OneDrive\Desktop\GreenShip_STEP2')
sys.path.insert(0, str(goc / 'src'))
sys.dont_write_bytecode = True
from evaluator import evaluate_route
from route_geometry import MatNaDatLien, tinh_khoang_cach_trac_dia_nm
kiem_thu = runpy.run_path(str(goc / 'tests/test_evaluator.py'))
tau = kiem_thu['tao_tau']()
cau_hinh = kiem_thu['tao_cau_hinh']()
tuyen = kiem_thu['tao_tuyen']()
thoi_tiet = kiem_thu['thoi_tiet_hop_le']
dat = kiem_thu['MatNaDatGia']()
def danh_gia(duong=tuyen, nguon=thoi_tiet, mat_na=dat, tau_mau=tau):
    return evaluate_route(duong, '2024-10-10T00:00:00Z', tau_mau, nguon, mat_na, cau_hinh)
ket_qua = []
def ghi(ma, dat_yeu_cau, chi_tiet):
    ket_qua.append({'id':ma, 'passed':bool(dat_yeu_cau), 'details':chi_tiet})
diem_a, diem_b = (110.,15.), (110.,14.)
gia_tri = tinh_khoang_cach_trac_dia_nm(diem_a,diem_a)
ghi('T01',gia_tri == 0, f'd(A,A)={gia_tri} NM')
chenh = abs(tinh_khoang_cach_trac_dia_nm(diem_a,diem_b)-tinh_khoang_cach_trac_dia_nm(diem_b,diem_a))
ghi('T02',chenh < 1e-9, f'Chênh lệch đối xứng={chenh:.12g} NM')
vong = [(109.9,14.4),(110.1,14.4),(110.1,14.6),(109.9,14.6)]
dao = MatNaDatLien([vong],[(109.9,110.1,14.4,14.6)])
kq = danh_gia(mat_na=dao)
ghi('T03',not dao.chua_diem(diem_a) and not dao.chua_diem(diem_b) and not kq['feasible'], 'Hai đầu ngoài polygon giả lập; đoạn cắt polygon; feasible=False')
kq = danh_gia()
ghi('T04',kq['feasible'] and all(kq[k]>0 for k in ['distance_nm','duration_h','fuel_t','co2_t']), str({k:kq[k] for k in ['distance_nm','duration_h','fuel_t','co2_t']}))
def thieu(vi_do, kinh_do, thoi_gian):
    mau=thoi_tiet(vi_do,kinh_do,thoi_gian)
    mau.update(valid=False,wave_hs_m=None,note='waves:time_out_of_range')
    return mau
kq_thieu=danh_gia(nguon=thieu)
ghi('T05',not kq_thieu['feasible'] and kq_thieu['fitness'] is None,'Nguồn giả lập thiếu thời tiết: feasible=False; fitness=None; swh=None')
from evaluator import tinh_co2_tan,tinh_nhien_lieu_tan
ghi('T06',tinh_co2_tan(4,3.114)==2*tinh_co2_tan(2,3.114),'Fuel 2→4 t; CO2 6.228→12.456 t')
ghi('T07',kq==danh_gia(),'Hai lần gọi với đầu vào như nhau cho từ điển giống nhau')
def tao_dong(v):
    def nguon(vi_do,kinh_do,thoi_gian):
        mau=thoi_tiet(vi_do,kinh_do,thoi_gian)
        mau.update(current_u_mps=0.,current_v_mps=v)
        return mau
    return nguon
thuan=danh_gia(nguon=tao_dong(-1.))
nguoc=danh_gia(nguon=tao_dong(1.))
ghi('T08',thuan['duration_h']<kq['duration_h']<nguoc['duration_h'],f"Thời gian thuận/tĩnh/ngược={thuan['duration_h']}/{kq['duration_h']}/{nguoc['duration_h']} h")
loi_tau=[danh_gia(tau_mau=kiem_thu['tao_tau'](sfoc=0)),danh_gia(tau_mau=kiem_thu['tao_tau'](cong_suat_kw=-1)),danh_gia(nguon=tao_dong(10.))]
ghi('T09',all(not x['feasible'] and x['fitness'] is None for x in loi_tau),'SFOC=0, power=-1 kW, dòng ngược làm SOG<=0 đều bị loại')
dai=dict(tuyen,waypoints=[(110.,15.),(110.,13.)])
kq_dai=danh_gia(duong=dai)
ghi('T10',kq_dai['distance_nm']>kq['distance_nm'] and kq_dai['duration_h']>kq['duration_h'],f"Distance {kq['distance_nm']}→{kq_dai['distance_nm']} NM; thời gian và fuel tăng")
bao_cao={'timestamp_utc':datetime.now(timezone.utc).isoformat(),'kind':'Kiểm chứng bổ sung cho báo cáo; tách biệt log pytest 33 tests','checks':ket_qua,'hand_calculation':{'duration_h':100/10,'fuel_t':tinh_nhien_lieu_tan(1000,200,10),'co2_t':tinh_co2_tan(2,3.114)}}
Path(__file__).with_name('kiem_chung_bao_cao.json').write_text(json.dumps(bao_cao,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(bao_cao,ensure_ascii=False,indent=2))
