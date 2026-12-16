# -*- coding: utf-8 -*-
"""HO SO NHAN VAT — moi phim mot dan dien vien rieng.

Luat anh Truong 16/12/2026: moi cau chuyen co nhan vat khac nhau, trang phuc va
kieu toc khac nhau; phai can doi cho hop noi dung, boi canh va nhan vat.

Cach dung:
    import hoso
    dan = hoso.tao_dan('thinghiem', [
        ('anh_nam',  dict(gioi='nam', tuoi='tre',    nghe='vanphong')),
        ('chi_lan',  dict(gioi='nu',  tuoi='tre',    nghe='vanphong')),
        ('ba_tu',    dict(gioi='nu',  tuoi='gia',    nghe='nongdan')),
    ])
    svg = hoso.ve(dan['anh_nam'], x=400, y=600, s=1.0, net_mat='cuoi', tay_T=30)

Ho so luu ra <ten_phim>_dandienvien.json -> cac canh sau doc lai, trang phuc
khong bao gio tu doi giua cac canh.
"""
import json, io, os, importlib.util as _iu
_sp = _iu.spec_from_file_location('_tv', os.path.join(os.path.dirname(__file__), 'thuvien.py'))
T = _iu.module_from_spec(_sp); _sp.loader.exec_module(T)

# ---- bang mau theo tang lop: chon sao cho dung canh khong ai dung ai
MAU_AO = {
    'vanphong':  ['#eef2f6', '#dfe7ef', '#e8eef4', '#d7e3ec'],
    'doanhnhan': ['#2b3240', '#39405160', '#333a47', '#242a36'],
    'nongdan':   ['#6b4a32', '#5a7f6e', '#7a6246', '#4f6b58'],
    'congnhan':  ['#d9822b', '#c96f24', '#b86324', '#e08e39'],
    'sinhvien':  ['#3f6b85', '#6b5f9e', '#3f8560', '#a85f5f'],
    'noitro':    ['#c98a9a', '#9eb5a0', '#b58fa8', '#8fa6bd'],
    'caotuoi':   ['#7d6a8f', '#6f7d6a', '#8a7360', '#6a7585'],
    'codau':     ['#ffffff'], 'churer': ['#2b3240'],
}
MAU_QUAN = {'vanphong': '#39465c', 'doanhnhan': '#262c38', 'nongdan': '#4a5a3c',
            'congnhan': '#3f4a5a', 'sinhvien': '#2f3a4d', 'noitro': '#5c5148',
            'caotuoi': '#4e4a52', 'codau': '#ffffff', 'churer': '#262c38'}
TOC_TRE  = ['#2f2218', '#241a12', '#1f1710', '#3a2a1c']
TOC_GIA  = ['#d8d8d8', '#c8c8c8', '#b9b4ae']
KIEU_NAM = {'tre': ['ngan', 're'], 'trungnien': ['ngan', 're'], 'gia': ['re', 'ngan']}
KIEU_NU  = {'tre': ['dai', 'bui'], 'trungnien': ['bui', 'dai'], 'gia': ['bui']}
DA = ['#e0b088', '#d6a97f', '#e8bd96', '#cfa078']


def tao_dan(ten_phim, danh_sach, thu_muc='.'):
    """Tao dan dien vien, tu can doi mau sao cho khong ai dung ai.
    danh_sach: [(ma_nhan_vat, {gioi, tuoi, nghe, ...tuy chon}), ...]"""
    dung = set(); dan = {}
    for i, (ma, t) in enumerate(danh_sach):
        gioi = t.get('gioi', 'nam'); tuoi = t.get('tuoi', 'tre'); nghe = t.get('nghe', 'vanphong')
        bang = MAU_AO.get(nghe, MAU_AO['vanphong'])
        ao = t.get('ao') or next((c for c in bang if c not in dung), bang[i % len(bang)])
        dung.add(ao)
        toc_bang = TOC_GIA if tuoi == 'gia' else TOC_TRE
        toc = t.get('toc') or toc_bang[i % len(toc_bang)]
        kieu_bang = (KIEU_NU if gioi == 'nu' else KIEU_NAM)[tuoi]
        dan[ma] = {
            'ma': ma, 'ten': t.get('ten', ma), 'gioi': gioi, 'tuoi': tuoi, 'nghe': nghe,
            'ao': ao, 'quan': t.get('quan', MAU_QUAN.get(nghe, '#39465c')),
            'toc': toc, 'kieu_toc': t.get('kieu_toc') or kieu_bang[i % len(kieu_bang)],
            'da': t.get('da') or DA[i % len(DA)],
            'rau': t.get('rau', gioi == 'nam' and tuoi == 'gia'),
            'kinh': t.get('kinh', False), 'khuyen': t.get('khuyen', gioi == 'nu'),
            'phu_kien': t.get('phu_kien', []),
        }
    p = os.path.join(thu_muc, f'{ten_phim}_dandienvien.json')
    io.open(p, 'w', encoding='utf-8').write(json.dumps(dan, ensure_ascii=False, indent=2))
    return dan


def doc_dan(ten_phim, thu_muc='.'):
    return json.loads(io.open(os.path.join(thu_muc, f'{ten_phim}_dandienvien.json'),
                              encoding='utf-8').read())


# nghe nao chi mac khi dang O CHO LAM, ra ngoai thi mac thuong
CHO_LAM = {'congnhan': ('van_phong', 'truong_hoc'),
           'vanphong': ('van_phong', 'giang_duong'),
           'doanhnhan': ('van_phong', 'dam_cuoi', 'toa_an'),
           'nongdan': ('cong_vien', 'truong_hoc'),
           'bacsi': ('benh_vien',),
           'noitro': ('nha_rieng', 'bua_com', 'phong_tro'),
           'sinhvien': ('giang_duong', 'truong_hoc', 'cong_vien', 'san_bay')}

def ve(nv, x, y, s=1.0, boi_canh=None, **tu_the):
    """Ve nhan vat theo ho so. Do nghe chi dap khi dang o dung cho lam
    (ra toa khong doi mu bao ho) — mau ao va kieu toc van giu nguyen de nhan dien."""
    nghe = nv['nghe']
    noi = CHO_LAM.get(nghe)
    if boi_canh is not None and noi is not None and boi_canh not in noi:
        nghe = '_thuong'          # giu mau ao nhan dien, bo do nghe
    g = T.nguoi2(x, y, s, ao=nv['ao'], da=nv['da'], toc=nv['toc'], quan=nv['quan'],
                 kieu_toc=nv['kieu_toc'], gioi=nv['gioi'], rau=nv['rau'],
                 khuyen=nv['khuyen'], **tu_the)
    # lop do nghe: moi tang lop mot kieu rieng
    if nghe == 'vanphong':
        g += T.do_nghe('vanphong', x, y, s)
    elif nghe == 'doanhnhan':
        g += T.vest(x, y, s, nv['ao'])
    elif nghe == 'congnhan':
        g += T.bao_ho(x, y, s)
    elif nghe == 'sinhvien':
        g += T.ao_thun_tre(x, y, s, balo=True)
    elif nghe == 'nongdan':
        g += (T.ao_ba_ba(x, y, s, nv['ao']) if nv['gioi'] == 'nam'
              else T.ao_ba_ba(x, y, s, nv['ao'], khan=False))
        g += T.do_nghe('nongdan', x, y, s)
    elif nghe == 'noitro':
        g += T.tap_de(x, y, s)
    elif nghe == 'caotuoi':
        g += T.ao_len_gia(x, y, s, nv['ao'])
    elif nghe == 'codau':
        g += T.do_nghe('codau', x, y, s)
    elif nghe == 'churer':
        g += T.vest(x, y, s)
    elif nghe == 'aodai':
        g += T.ao_dai(x, y, s, nv['ao'])
    if nv['kinh']:
        g += T.kinh(x, y, s)
    return g


def voan(nv, x, y, s=1.0):
    """Lop ve TRUOC nhan vat (sau lung) — vd khan voan co dau."""
    return T.voan_cuoi(x, y, s) if nv['nghe'] == 'codau' else ''
