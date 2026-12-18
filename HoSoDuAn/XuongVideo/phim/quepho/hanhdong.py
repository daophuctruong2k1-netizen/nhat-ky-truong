# -*- coding: utf-8 -*-
"""Hanh dong cua tung cau, lay tu PHAN_CANH.md.

HD[so_cau] = (boi_canh, [(ma_nhan_vat, kieu_dien_xuat), ...])
  ma_nhan_vat: ma trong hoso.HS, hoac 'x' = nguoi lang vo danh,
               'y' = nguoi pho vo danh, 'z' = can bo / nhan vien
  kieu_dien_xuat: khoa trong dien.DIEN

boi_canh = None nghia la giu nguyen boi canh cua kichban.json.
Chin cau gan sai boi canh trong kichban.json duoc sua o day:
  19, 20, 32, 33, 34, 37, 42, 43, 56
"""

HD = {
 # --- khoi 1: hook -------------------------------------------------------
 1:  ('lang_que',  [('x', 'dat_bo')]),
 2:  ('lang_que',  [('x', 'quay_nguoi')]),
 3:  ('lang_que',  [('x', 'chi_tay')]),
 4:  ('lang_que',  [('x', 'chi_tay')]),
 5:  ('lang_que',  [('x', 'cui_mat')]),

 # --- khoi 2: hai tram nguoi ---------------------------------------------
 6:  ('lang_que',  [('x', 'buoc_di')]),
 7:  ('ruong',     [('x', 'xoe_tay')]),
 8:  ('thanh_pho', [('y', 'nguoc_nhin')]),
 9: ('dau_cau',    [('x', 'dap_bua')]),
 10: ('dau_cau',  [('x', 'xach_tui')]),
 11: ('dau_cau',  []),                       # canh khong co nhan vat

 # --- khoi 3: so lieu di cu ----------------------------------------------
 12: ('lop_hoc',  [('lai', 'viet_bang')]),
 13: ('lop_hoc',  [('lai', 'viet_bang')]),
 14: ('lop_hoc',  [('lai', 'viet_bang')]),
 15: ('phong_tro', [('y', 'xach_tui')]),
 16: ('lang_que',  [('z', 'cam_co')]),
 17: ('lang_que',  [('z', 'cam_co')]),

 # --- khoi 4: nam dau vao viec -------------------------------------------
 18: (('kho_hang', 'cong_truong'), [('kien','be_thung',0), ('trang','dua_hang',0), ('dat','leo_giao',1)]),
 19: ('hien_nha',  [('x', 'dua_hang')]),      # SUA: dang gan thanh_pho
 20: (('quan_hanh', 'ao_tom'),   [('hanh','keo_cua',0), ('son','cuoc_dat',1)]),
 21: ('quan_hanh',  [('z', 'nguoc_nhin')]),

 # --- khoi 5: bai toan thu nhap ------------------------------------------
 22: ('phong_tro', [('trang', 'ngoi_thup')]),
 23: (('thanh_pho', 'lang_que'), [('y','xach_tui',0), ('x','cuoc_dat',1)]),
 24: ('quan_hanh',  [('z', 'chi_tay')]),
 25: (('thanh_pho', 'lang_que'), [('y','dem_tien',0), ('x','dem_tien',1)]),
 26: ('quan_hanh',  [('hanh', 'dem_tien')]),
 27: ('quan_hanh',  [('z', 'nhun_vai')]),
 28: ('quan_hanh',  [('z', 'nguoc_nhin')]),
 29: ('dau_cau',  []),

 # --- khoi 6: cu gay cua phe que -----------------------------------------
 30: ('ao_tom',  [('son', 'voc_nuoc')]),
 31: ('ao_chet',  [('son', 'vot_tom')]),
 32: ('ao_chet',  [('son', 'om_dau')]),      # SUA: dang gan thanh_pho
 33: ('ao_chet',    [('son', 'vot_tom')]),
 34: ('ao_chet',  [('x', 'cui_mat')]),       # SUA
 35: ('dau_cau',   [('x', 'xach_tui'), ('y', 'buoc_di')]),
 36: ('hien_nha',  [('z', 'nguoc_nhin')]),
 37: ('cong_truong',[('dat', 'nga_giao')]),
 38: ('cong_truong', [('dat', 'nga_giao')]),
 39: ('cong_truong',  [('z', 'om_dau')]),

 # --- khoi 7: bai toan mua nha -------------------------------------------
 40: ('quan_hanh',  [('trang', 'keo_cua'), ('kien', 'be_thung')]),
 41: ('thanh_pho', [('trang', 'dem_tien'), ('kien', 'khoanh_tay')]),
 42: ('thanh_pho', [('z', 'nguoc_nhin')]),       # SUA: dang gan ven_song
 43: ('thanh_pho', [('z', 'xoe_tay')]),       # SUA
 44: ('phong_tro', [('y', 'dang_tay')]),
 45: ('phong_tro', [('y', 'ngoi_thup')]),
 46: ('phong_tro', [('y', 'buoc_di')]),
 47: ('thanh_pho', [('trang', 'cui_mat'), ('kien', 'cui_mat')]),
 48: ('lang_que',  [('x', 'vo_cot')]),
 49: (('ao_chet', 'hien_nha'),  [('son','ngoi_thup',0), ('son','dem_tien',1)]),
 50: ('hien_nha',  [('z', 'nguoc_nhin')]),

 # --- khoi 8: cu lat ------------------------------------------------------
 51: ('ao_chet',     [('son', 'trong_cay')]),
 52: ('vuon_chuoi',     [('son', 'trong_cay')]),
 53: ('quan_hanh', [('hanh', 'quay_video')]),
 54: ('quan_hanh', [('hanh', 'goi_banh')]),
 55: ('vuon_chuoi', [('son', 'chat_la')]),
 56: ('vuon_chuoi',     [('son', 'chat_la'), ('hanh', 'dua_hang')]),   # SUA
 57: ('vuon_chuoi',  [('z', 'nguoc_nhin')]),

 # --- khoi 9: cai gia cua pho --------------------------------------------
 58: ('thanh_pho', [('y', 'khoanh_tay')]),
 59: ('thanh_pho', [('y', 'khoanh_tay')]),
 60: ('thanh_pho', [('y', 'cui_mat')]),
 61: ('thanh_pho', [('y', 'quet_mat')]),
 62: ('thanh_pho', [('y', 'om_nguc')]),
 63: ('thanh_pho', [('y', 'chi_tay')]),
 64: ('hien_nha',  [('kien', 'xach_tui')]),
 65: ('kho_hang', [('kien', 'nghe_dien_thoai')]),
 66: ('hien_nha',  [('z', 'nguoc_nhin')]),
 67: ('thanh_pho', [('y', 'xach_tui')]),
 68: ('thanh_pho', [('y', 'xach_tui')]),

 # --- khoi 10: nguoi ve giua duong ---------------------------------------
 69: ('dau_cau',  [('z', 'cui_mat')]),
 70: ('dau_cau',  [('x', 'xach_tui')]),
 71: ('dau_cau',  [('x', 'xach_tui')]),
 72: ('thanh_pho',  [('trang', 'nghe_dien_thoai'), ('son', 'om_nguc')]),
 73: ('thanh_pho', [('trang', 'nhun_vai')]),
 74: ('dau_cau',  [('x', 'vay_tay')]),
 75: ('dau_cau',  [('x', 'vay_tay')]),
 76: ('dau_cau',  [('z', 'nguoc_nhin')]),

 # --- khoi 11: so lieu chot -----------------------------------------------
 77: ('phong_tro', [('y', 'xep_hang')]),
 78: ('quan_hanh',  [('x', 'dem_tien')]),
 79: ('lang_que',  [('z', 'chi_tay')]),
 80: ('lang_que',  [('x', 'nguoc_nhin')]),
 81: ('lang_que',  [('x', 'dem_tien')]),
 82: ('hien_nha',  [('x', 'xoe_tay')]),
 83: ('ruong',     [('x', 'dem_tien'), ('y', 'dem_tien')]),
 84: ('phong_tro', [('y', 'cui_mat')]),
 85: ('hien_nha',  [('z', 'nguoc_nhin')]),
 86: ('hien_nha',  [('z', 'xoe_tay')]),

 # --- khoi 12: ba nguoi va tam bang ---------------------------------------
 87: ('quan_hanh', [('trang', 'keo_cua')]),
 88: ('lop_hoc',  [('lai', 'viet_bang')]),
 89: ('tiem_sua_xe',  [('dat', 'van_oc_ngoi')]),
 90: ('dau_cau',   [('dat', 'ngoi_xe_lan')]),

 # --- khoi 13: chin nguoi ve giua chung ------------------------------------
 91: ('ruong',     [('x', 'xoe_tay')]),
 92: ('ruong',     [('x', 'cuoc_dat')]),
 93: ('kho_hang',     [('x', 'be_thung')]),
 94: ('ruong',  [('z', 'chi_tay')]),
 95: ('ruong',  [('z', 'dang_tay')]),
 96: ('ruong',      [('trang', 'nghe_dien_thoai')]),
 97: ('ruong',  [('z', 'nghe_dien_thoai')]),
 98: ('ruong',  [('z', 'khoanh_tay')]),

 # --- khoi 14: ket ---------------------------------------------------------
 99: ('chuong_bo', [('x', 'cui_mat')]),
 100: ('phong_tro', [('y', 'cui_mat')]),
 101: ('hien_nha',  [('x', 'dem_tien')]),
 102: ('dau_cau',  [('x', 'quay_nguoi')]),
 103: ('dau_cau',  []),
 104: ('dau_cau',  []),
}

# ngoai hinh cho ba vai vo danh (giu nhat quan trong ca phim)
VAI_PHU = {
 'x': dict(da=1, ao=5, quan=1, toc=2, kieu_toc='non', giay=0, hoa_van=''),
 'y': dict(da=0, ao=4, quan=0, toc=0, kieu_toc='ngan', giay=1, hoa_van='soc'),
 'z': dict(da=0, ao=6, quan=2, toc=0, kieu_toc='ngan', giay=1, hoa_van=''),
}


# ---------------------------------------------------------------------------
# BANG DIEN BIEN: moi cau 3 chang (bat dau -> dien ra -> ket qua).
# Nguoi xem phai hieu su viec CHI BANG HINH, khong can doan.
import io as _io, json as _json, os as _os
_f = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'dienbien.json')
if _os.path.exists(_f):
    DB = _json.load(_io.open(_f, encoding='utf-8'))
    for _so, _d in DB.items():
        _nguoi = {}
        for _i, _ch in enumerate(_d['chang']):
            _k = (_ch['ai'], _ch.get('dai', 0))
            _nguoi.setdefault(_k, [None, None, None])[_i] = _ch['lam']
        _ds = []
        for (_ai, _dai), _ba in _nguoi.items():
            # chang nao trong thi giu tu the cua chang truoc do
            for _i in range(3):
                if _ba[_i] is None:
                    _ba[_i] = _ba[_i-1] if _i else next(
                        (x for x in _ba if x), 'dung')
            _ds.append((_ai, _ba, _dai) if isinstance(_d['bc'], list)
                       else (_ai, _ba))
        HD[int(_so)] = (tuple(_d['bc']) if isinstance(_d['bc'], list)
                        else _d['bc'], _ds)
    PHAN_UNG = {int(k): v.get('phan_ung', '') for k, v in DB.items()}
else:
    PHAN_UNG = {}
