# -*- coding: utf-8 -*-
"""Dung phim 'Co dat khong nghe vs Co nghe khong nha' — ban DOC 1080x1920 (TikTok / Shorts)."""
import io, json, math, random, sys
sys.path.insert(0, '.')
import canh, nguoi, hud, hoso, dien, hanhdong, thoigian, bang, mau
from bang import *
import nen3d_ghep as n3d
import phanung, tiencanh
import os as _os3d

_f3 = _os3d.path.join(_os3d.path.dirname(_os3d.path.abspath(__file__)),
                      'ba_chieu', 'goc_tung_cau.json')
GOC_CAU = json.load(io.open(_f3, encoding='utf-8')) if _os3d.path.exists(_f3) else {}
EP3D = None            # khi dang dung nen 3D: (y chan, chieu cao nguoi)

def goc_cua(so):
    i = int(so) - 1
    return GOC_CAU[i] if 0 <= i < len(GOC_CAU) else 'toan'

def nen_3d(so, bc):
    """Cau nay co nen 3D khong? -> (ten_nen, y_chan, cao_nguoi) hoac None."""
    if isinstance(bc, (list, tuple)):      # cau chia doi -> giu nen SVG
        return None
    g = goc_cua(so)
    if not n3d.co_anh(bc, g):
        return None
    y, cao = n3d.noi_dung(g)
    return (f'{bc}__{g}', y, cao) if y else None


KB = json.load(io.open('kichban.json', encoding='utf-8'))
try:
    DAI = json.load(io.open('dodai.json', encoding='utf-8'))
except FileNotFoundError:
    DAI = {}
NGHI = 0.0                       # khoang lang giua hai cau

# ---------------------------------------------------------------- bo cuc
# dao cu ve TRUOC nguoi (nam sau lung): bang den, cua cuon, tam son, xe may, ban
DAO_CU_NEN = {'viet_bang', 'keo_cua', 'quet_son', 'van_oc', 'goi_banh'}

# hanh dong chay MOT LUOT theo tien do cau (con lai lap theo chu ky)
MOT_LUOT = {'xoe_tay', 'quay_nguoi', 'cui_mat', 'nguoc_nhin', 'om_dau', 'chi_tay',
            'keo_cua', 'keo_thung', 'treo_day', 'be_thung', 'xep_hang', 'quet_son',
            'trong_cay', 'voc_nuoc', 'dua_hang', 'dang_tay', 'cam_co', 'dem_tien'}

PHA = 7                       # so tu the sinh cho mot hanh dong


def lop_phan_ung(so, x, y, cc):
    """Do vat / moi truong phan ung lai viec nhan vat vua lam.
       Chia 7 pha thanh 3 chang y het nhan vat, nen phan ung DI THEO hanh dong:
       chang 1 chua co gi, chang 2 bat dau, chang 3 ro nhat."""
    mt = hanhdong.PHAN_UNG.get(so, '')
    if not mt or not phanung.loai(mt):
        return ''
    khung = []
    for i in range(PHA):
        ch = min(2, i * 3 // PHA)
        khung.append('<g class="ph" style="display:none">'
                     + phanung.ve(mt, x, y, cc, ch, so) + '</g>')
    return f'<g class="pu">{"".join(khung)}</g>'

def dat_nguoi(x, y, c, ma=None, mat='thuong', j=0, dx=None, huong=1, **them):
    """Ve mot nguoi. dx = kieu dien xuat trong dien.DIEN -> sinh PHA tu the,
       JS doi tu the theo thoi gian nen nhan vat that su cu dong."""
    # dx co the la MOT kieu, hoac BA kieu noi nhau (bat dau -> dien ra -> ket qua)
    chuoi = dx if isinstance(dx, (list, tuple)) else [dx]
    chuoi = [k for k in chuoi if k and k in dien.DIEN]
    if not chuoi:
        t = hoso.ve_tham_so(ma, mat, **them) if ma else dict(them, mat=mat)
        g = nguoi.bong(x, y, c) + nguoi.ve(x, y, c, **t)
        return (f'<g class="ng" data-x="{x:.0f}" data-y="{y:.0f}" data-p="{j}">{g}</g>')

    # chia PHA khung thanh len(chuoi) chang deu nhau
    nc = len(chuoi)
    khung = []
    for i in range(PHA):
        ic = min(nc - 1, i * nc // PHA)          # dang o chang thu may
        d0 = ic * PHA // nc                      # chang nay bat dau tu khung nao
        d1 = max(d0 + 1, (ic + 1) * PHA // nc)   # va ket thuc o khung nao
        pha_p = (i - d0) / max(1, d1 - 1 - d0)   # tien do RIENG trong chang do
        dx_i = chuoi[ic]
        ham = dien.DIEN[dx_i]
        t = (dict(hoso.ve_tham_so(ma, mat, **them)) if ma
             else dict(them, mat=mat))
        tu_the = dict(ham(pha_p))
        # CAM XUC CUA CAU THANG: kieu dien xuat khong duoc tu y cuoi
        if tu_the.get('mat') == 'cuoi' and mat != 'cuoi':
            tu_the['mat'] = mat
        t.update(tu_the)
        dc = dien.dao_cu(dx_i, x, y, c, pha_p, huong)
        than = nguoi.bong(x, y, c) + nguoi.ve(x, y, c, **t)
        khung.append('<g class="ph" style="display:none">'
                     + ((dc + than) if dx_i in DAO_CU_NEN else (than + dc))
                     + '</g>')
    # chuoi 3 chang -> chay MOT LUOT (co dien bien).
    # Mot kieu duy nhat: viec lam an thi LAP (nguoi van dang lam),
    # cu chi mot lan (om dau, chi tay) thi chay mot luot roi giu.
    LAM_MAI = {'dem_tien', 'vot_tom', 'cuoc_dat', 'van_oc', 'keo_cua', 'goi_banh',
               'chat_la', 'be_thung', 'keo_thung', 'quet_son', 'xep_hang',
               'dua_hang', 'trong_cay', 'voc_nuoc', 'dat_bo', 'viet_bang',
               'van_oc_ngoi', 'leo_giao', 'treo_day', 'dap_chan', 'quay_video'}
    if nc > 1:
        lap = 0
    elif chuoi[0] in LAM_MAI:
        lap = 1
    else:
        lap = 0 if chuoi[0] in MOT_LUOT else 1
    return (f'<g class="ng" data-x="{x:.0f}" data-y="{y:.0f}" data-p="{j}" '
            f'data-n="{PHA}" data-lap="{lap}">{"".join(khung)}</g>')

# mat dam dong phai hop cai dang ke, khong cuoi khi bao tin buon
MAT_DAM = {'buon': ['buon', 'buon', 'buon', 'thuong'],
           'gian': ['gian', 'gian', 'thuong'],
           'cuoi': ['cuoi', 'cuoi', 'thuong'],
           'thuong': ['thuong', 'thuong', 'thuong', 'cuoi']}
# tu the dam dong: moi nguoi mot kieu, khong ai giong ai
DANG_DAM = [
    dict(tay_T=(16, 10), tay_P=(18, 12)),                 # buong tay
    dict(tay_T=(14, 8),  tay_P=(126, 54)),                # mot tay chong hong
    dict(tay_T=(120, 48), tay_P=(16, 10)),
    dict(tay_T=(58, 96), tay_P=(62, 92)),                 # khoanh truoc nguoi
    dict(tay_T=(-34, 22), tay_P=(24, 14)),                # mot tay dua ra
    dict(tay_T=(20, 12), tay_P=(-40, 26)),
    dict(tay_T=(96, 120), tay_P=(100, 116)),              # chap tay truoc bung
    dict(tay_T=(12, 6),  tay_P=(148, 30)),                # tay gai dau
    dict(tay_T=(142, 34), tay_P=(14, 8)),
    dict(tay_T=(34, 70), tay_P=(30, 66)),                 # hai tay om nhe
]


# SO NGUOI THAT theo loi ke. Cau nao noi bao nhieu nguoi thi tren hinh bay nhieu.
# Hoc tu video mau: boi canh THU NHO lai, nguoi rai khap chieu sau, gan to xa nho.
DONG_THAT = {6: 200, 7: 100, 8: 100, 12: 120, 35: 120, 67: 120,
             70: 100, 71: 60, 74: 174, 75: 174, 78: 90, 102: 200, 104: 60}


def quan_chung(x_tam, rong, y, c, n, seed, hang=3, ten_canh='lang_que',
               mt='thuong', thu=1.0, mo_xa=False):
    """Dam dong GOM CUM (khong dan deu), hang sau nho hon va cao hon.
       thu: thu nho ca dam de lot duoc nhieu nguoi (hoc tu video mau rung rong).
       mo_xa: hang cang sau cang mo di, cho cam giac sau nhu suong trong rung."""
    random.seed(seed)
    g, moi = '', max(1, n // hang)
    for h in range(hang - 1, -1, -1):
        if EP3D:
            yy = y - h * c * 0.40          # lui han ra sau, khong dung sat nhau
            cc = co_sau(ten_canh, yy, 0.78 * thu)
        else:
            tren, duoi = canh.DAT_DUNG[ten_canh]
            yy = max(tren + 2, min(duoi - 2, y - h * c * 0.19))
            t = max(0.0, min(1.0, (yy - tren) / max(1.0, duoi - tren)))
            cc = (H * 0.17 + (H * 0.40 - H * 0.17) * t) * 0.78 * thu
        buoc = rong / max(1, moi)
        x0 = x_tam - rong / 2 + (buoc * .5 if h % 2 else 0)
        # hang cang sau cang mo: dung cach video mau tao chieu sau bang suong
        if mo_xa and h:
            g += f'<g opacity="{max(0.42, 1.0 - h * 0.11):.2f}">'
        for i in range(moi):
            g += dat_nguoi(x0 + i * buoc + random.randint(-14, 14), yy, cc,
                j=h * 10 + i,
                da=random.randint(0, 2), ao=random.randint(0, 9),
                quan=random.randint(0, 2), toc=random.randint(0, 2),
                kieu_toc=random.choice(['ngan','ngan','dai','mu','non','bui']),
                giay=random.randint(0, 2),
                mat=random.choice(MAT_DAM.get(mt, ['thuong', 'thuong', 'cuoi'])),
                hoa_van=random.choice(['','','soc','cham']),
                **random.choice(DANG_DAM))
        if mo_xa and h:
            g += '</g>'
    return g

# cao do chan theo tung canh (lay tu DAT_DUNG, chua le)
def chan(ten_canh, phan=0.92):
    if EP3D:                               # nen 3D: dat chan dung duong dat that
        return EP3D[0] - (0.92 - phan) * EP3D[1] * 0.55
    tren, duoi = canh.DAT_DUNG[ten_canh]
    return tren + (duoi - tren) * phan

def co_sau(ten_canh, y_chan, k=1.0):
    """Chieu cao nguoi theo DO SAU. Hai nguoi dung canh nhau phai gan bang nhau.
       O duong chan troi nguoi cao 15% khung, o day khung cao 46%."""
    if EP3D:                               # nen 3D: chieu cao do tu chinh may quay
        lui = max(0.0, (EP3D[0] - y_chan) / max(1.0, EP3D[1] * 0.92))
        return EP3D[1] * max(0.34, 1.0 - lui * 0.52) * k
    tren, duoi = canh.DAT_DUNG[ten_canh]
    t = max(0.0, min(1.0, (y_chan - tren) / max(1.0, duoi - tren)))
    return (H * 0.17 + (H * 0.40 - H * 0.17) * t) * k

PHE_PHO = {'thanh_pho', 'phong_tro', 'kho_hang', 'cong_truong'}
TEN_NOI = {'thanh_pho': 'TRÊN PHỐ', 'phong_tro': 'PHÒNG TRỌ',
           'kho_hang': 'KHO HÀNG', 'cong_truong': 'CÔNG TRÌNH',
           'lang_que': 'Ở QUÊ', 'ruong': 'NGOÀI RUỘNG', 'ao_tom': 'AO TÔM',
           'ao_chet': 'AO CHẾT', 'quan_hanh': 'CÁI QUÁN', 'hien_nha': 'Ở NHÀ',
           'vuon_chuoi': 'VƯỜN CHUỐI', 'dau_cau': 'ĐẦU CẦU',
           'chuong_bo': 'CHUỒNG BÒ', 'lop_hoc': 'LỚP HỌC',
           'tiem_sua_xe': 'TIỆM SỬA XE'}


def _mot_mang(c, k, bc, ds, dam, cho_dai=False, y_ep=None):
    """Dung MOT mang canh: boi canh bc + nhung nhan vat ds.
       cho_dai=True khi mang nay chi chiem mot dai cua khung chia doi."""
    g = ''
    mt = thoigian.bieu_cam(c['chu'])
    ten_co_mat = []

    dong = DONG_THAT.get(c['so'])          # loi ke co noi so nguoi khong

    if not ds:
        if dong:
            # CANH DONG NGUOI: thu nho boi canh, rai nguoi khap chieu sau.
            y = chan(bc, 0.30)
            n = min(dong, 72)              # 72 hinh da doc ra la "rat dong" ma van ro mat
            g += quan_chung(W*.50, W*1.16, y, co_sau(bc, y), n, 800+k, 6, bc,
                            mt=thoigian.bieu_cam(c['chu']), thu=0.66, mo_xa=True)
        elif dam:
            y = chan(bc, 0.36)
            g += quan_chung(W*.50, W*.92, y, co_sau(bc, y), max(dam, 6), 800+k, 3, bc,
                            mt=thoigian.bieu_cam(c['chu']))
        if not cho_dai:
            g += thoigian.tien_canh(bc, seed=c['so'])
        return g, ten_co_mat, int(W*.5), chan(bc, 0.36)

    if dong and not cho_dai:
        # co nhan vat chinh dien O TRUOC, dam dong thu nho rai phia sau
        yq = chan(bc, 0.20)
        g += quan_chung(W*.50, W*1.14, yq, co_sau(bc, yq), min(dong, 60), 500+k, 5, bc,
                        mt=mt, thu=0.60, mo_xa=True)
    elif dam >= 6 and not cho_dai:
        yq = chan(bc, 0.24)
        g += quan_chung(W*.52, W*.86, yq, co_sau(bc, yq), min(dam, 18), 500+k, 3, bc,
                        mt=mt)

    g += thoigian.vat_dem(bc, c['nam'], chan(bc, 0.30), seed=c['so'])

    n = len(ds)
    if n == 1:
        # Skill bo-cuc-khung-hinh: CAM dat nhan vat o dai giua (x 486-594).
        # Dat o diem manh 1/3. Chon ben theo PHE, dung luat truc da dat:
        # phe que luon ben TRAI, phe pho luon ben PHAI — nguoi xem nho duoc.
        if cho_dai:
            vx = W * 0.64
        else:
            vx = W * 0.672 if bc in PHE_PHO else W * 0.330
        vi_tri = [(vx, 0.52)]
    elif n == 2:
        vi_tri = [(W*0.30, 0.46), (W*0.70, 0.40)]
    else:
        vi_tri = [(W*0.22, 0.50), (W*0.52, 0.42), (W*0.81, 0.36)]

    for i, (ma, dx) in enumerate(ds[:3]):
        x, ph = vi_tri[i]
        y  = chan(bc, ph) if y_ep is None else (y_ep - i * 14)
        cc = co_sau(bc, y, (1.04 if n == 1 else 1.0) * (0.70 if cho_dai else 1.0))
        dx1 = dx[0] if isinstance(dx, (list, tuple)) and dx else dx
        if dx1 and dx1.startswith(('ngoi_', 'van_oc_ngoi')):
            cc = cc * 0.74          # co chan -> nguoi THAP han xuong
            y = y - cc * 0.06
        if y_ep is None:
            if not EP3D:
                canh.kiem_dat(bc, y, f"cau {c['so']} nhan vat {ma}")
        huong = 1 if x <= W*0.5 else -1
        if ma in hoso.HS:
            g += dat_nguoi(x, y, cc, ma, mt, j=i, dx=dx, huong=huong)
            g += thoigian.dau_vet(ma, hoso.HS[ma]['phe'], c['nam'], x, y, cc)
            g += thoigian.gia_di(c['chu'], x, y, cc)
            if ma == 'son':
                g += thoigian.dep_to_ong(x, y, cc, 3)
            ten_co_mat.append(hoso.HS[ma]['ten'].upper())
            ten_nv = hoso.HS[ma]['ten'].split()[0].lower()
            co_nhac = ten_nv in c['chu'].lower()
            if not cho_dai and co_nhac:
                cui0 = dien.DIEN[dx1](0.5).get('cui', 0) if dx1 in dien.DIEN else 0
                ha = abs(cui0) / 90.0 * cc * 0.30
                g += nguoi.bien_ten(hoso.HS[ma]['ten'], x, y - ha, cc)
        else:
            g += dat_nguoi(x, y, cc, None, j=i, dx=dx, huong=huong,
                           mat=mt, **hanhdong.VAI_PHU[ma])
            g += thoigian.gia_di(c['chu'], x, y, cc)
    # do vat / moi truong phan ung — dat o chan NGUOI DAU TIEN cua cau
    if ds:
        _x0, _ph0 = vi_tri[0]
        _y0 = chan(bc, _ph0) if y_ep is None else y_ep
        _cc0 = co_sau(bc, _y0, 0.70 if cho_dai else 1.0)
        _mt0 = hanhdong.PHAN_UNG.get(c['so'], '')
        _ly = _y0
        if phanung.loai(_mt0) in ('nuoc', 'noi'):
            _ly = _y0 - _cc0 * 0.62      # mat nuoc o tam tay, khong duoi chan
        elif phanung.loai(_mt0) == 'bay':
            _ly = _y0 - _cc0 * 0.20
        g += lop_phan_ung(c['so'], _x0, _ly, _cc0)
    if not cho_dai and not EP3D:
        g += thoigian.giua_canh(bc, chan(bc, vi_tri[0][1]), seed=c['so'])
        g += thoigian.tien_canh(bc, seed=c['so'])
        g += thoigian.mu_bui(c['chu'])      # bui min thi phai thay mu
        g += thoigian.lop_dem(c['chu'])     # bon gio sang thi phai toi
    tam = int(vi_tri[0][0] if n == 1 else W*0.5)
    y_dau = chan(bc, vi_tri[0][1])
    return g, ten_co_mat, tam, y_dau


def dung_canh(c, k):
    """Mot cau -> mot khung. Neu loi doc nhac HAI NOI cung luc thi khung
       CHIA DOI theo chieu ngang, moi dai mot noi, co vach ngan o giua.
       Tra ve (svg, co_may_quay, tam_x, boi_canh_de_hien)."""
    hd = hanhdong.HD.get(c['so'])
    bc = (hd[0] if hd and hd[0] else c['canh'])
    ds = hd[1] if hd else []
    dam = c['dam']

    # ---------- KHUNG CHIA DOI: bc la danh sach hai boi canh ----------
    if isinstance(bc, (list, tuple)):
        bc_tren, bc_duoi = bc[0], bc[1]
        ds_tren = [t for t in ds if len(t) < 3 or t[2] == 0]
        ds_duoi = [t for t in ds if len(t) > 2 and t[2] == 1]
        ds_tren = [(m, d) for m, d, *_ in ds_tren]
        ds_duoi = [(m, d) for m, d, *_ in ds_duoi]
        VACH = int(H * 0.50)
        dai = [(bc_tren, ds_tren, int(H*0.105), VACH - 10),
               (bc_duoi, ds_duoi, VACH + 10, int(H*0.885))]
        g = ''
        ten_co_mat = []
        for i, (b, d, y0, y1) in enumerate(dai):
            tren_dat, duoi_dat = canh.DAT_DUNG[b]
            # lay phan canh tu (mep dat - 520) tro xuong: thay ca nha/gian giao
            dy = (y0 + 24) - (tren_dat - 520)
            y_ep = min(duoi_dat - 30,
                       max(tren_dat + 40, (y0 + (y1 - y0) * 0.88) - dy))
            mang, tcm, _, _ = _mot_mang(c, k + i*37, b, d, 0,
                                        cho_dai=True, y_ep=y_ep)
            ten_co_mat += tcm
            nen = canh.CANH[b]()
            g += (f'<g clip-path="url(#dai{c["so"]}_{i})">'
                  f'<g transform="translate(0 {dy:.0f})">{nen}{mang}</g></g>'
                  f'<rect x="0" y="{y0}" width="{W}" height="{y1-y0}" fill="none" '
                  f'stroke="{bang.VIEN}" stroke-width="7"/>')
            nh = TEN_NOI.get(b, 'Ở QUÊ')
            rong = 60 + len(nh) * 30
            pho = b in PHE_PHO
            g += (f'<rect x="22" y="{y0+16}" width="{rong}" height="62" rx="14" '
                  f'fill="{"#2C4A7A" if pho else "#3E6B35"}" stroke="{bang.VIEN}" '
                  f'stroke-width="5"/>'
                  f'<text x="{22+rong/2:.0f}" y="{y0+59}" text-anchor="middle" '
                  f'font-family="BVP,sans-serif" font-size="38" fill="#FFF">{nh}</text>')
        # vach ngan dam o giua + hai nhan "O LAI QUE" / "LEN THANH PHO"
        g += (f'<rect x="-10" y="{VACH-12}" width="{W+20}" height="24" '
              f'fill="{bang.VIEN}"/>')
        g = (f'<defs>'
             f'<clipPath id="dai{c["so"]}_0"><rect x="0" y="{dai[0][2]}" '
             f'width="{W}" height="{dai[0][3]-dai[0][2]}"/></clipPath>'
             f'<clipPath id="dai{c["so"]}_1"><rect x="0" y="{dai[1][2]}" '
             f'width="{W}" height="{dai[1][3]-dai[1][2]}"/></clipPath>'
             f'</defs>') + g
        g += thoigian.so_trong_canh(c['chu'], H * 0.455, )
        if (c.get('the') or '').strip().upper() in ten_co_mat:
            c['the'] = ''
        return g, 'tron', int(W*0.5), '_chiadoi'

    # ---------- khung thuong ----------
    g, ten_co_mat, tam, _ = _mot_mang(c, k, bc, [(m, d) for m, d, *_ in ds], dam)
    g += thoigian.so_trong_canh(c['chu'], H * 0.205)
    n = len(ds)
    co = 'vua' if n == 1 else 'xa'
    if (c.get('the') or '').strip().upper() in ten_co_mat:
        c['the'] = ''
    return g, co, tam, bc


# ---------------------------------------------------------------- may quay dong
# Khung dung im suot 6 phut thi xem CHAN, du noi dung hay.
# Moi cau mot kieu chuyen dong cham, chon theo viec cau do dang ke.
DAY_VAO = ('nhận ra', 'quyết định', 'không chịu', 'vẫn', 'nhưng', 'cuối cùng',
           'chết', 'mất', 'gãy', 'bỏ cuộc', 'thất bại', 'nợ', 'phá sản')
KEO_RA  = ('cả nước', 'tất cả', 'trung bình', 'tổng', 'một trăm', 'hai mươi năm',
           'bài học', 'kết quả', 'hoá ra', 'cả xóm', 'cả làng')
LIA     = ('trong khi', 'còn', 'ngược lại', 'so với', 'bên kia', 'phe')

def kieu_may(c, k):
    ch = c['chu'].lower()
    if any(w in ch for w in DAY_VAO):
        return 'day'                      # day vao: don nen, cang thang
    if any(w in ch for w in KEO_RA):
        return 'ra'                       # keo ra: mo rong, tong ket
    if any(w in ch for w in LIA):
        return 'lia'                      # lia ngang: so sanh hai ben
    return ('day', 'lia', 'ra', 'day')[k % 4]


# ---------------------------------------------------------------- lap canh
moc, canh_js, t = [], [], 0.0
for k, c in enumerate(KB):
    i  = f"c{c['so']:03d}"
    dc = DAI.get(i, max(1.5, len(c['chu'].split()) * 0.30))
    # cau nay co nen 3D khong? Co thi dat nguoi theo chinh may quay cua goc do.
    _bc0 = hanhdong.HD.get(c['so'], ('lang_que', []))[0]
    # TAT nen 3D: bo anh Blender dung do bi hong (nha trong suot, cua so bay
    # ra ngoai tuong, mat dat la co). Ve lai hoan toan bang ma SVG nhu ban V4.
    _n3 = None
    EP3D = (_n3[1], _n3[2]) if _n3 else None
    svg, co, tam, bc = dung_canh(c, k)
    if _n3:
        bc = _n3[0]
    EP3D = None
    canh_js.append(dict(bd=round(t, 3), kt=round(t + dc, 3), canh=bc,
                        co=co, tam=tam, nam=c['nam'], chuong=c['chuong'],
                        diem=c['diem'], chu=c['chu'], the=c['the'],
                        hoi=c['cau_hoi'], mau=mau.id_cau(c['chuong'], c['chu']),
                        may=kieu_may(c, k)))
    moc.append(f'<g id="nv_{k}" style="display:none">{svg}</g>')
    t += dc + NGHI
TONG = round(t, 2)

def _boc_noi(n, noi_dung):
    l = mau.loc_noi(n)
    return (f'<g filter="url(#{l})">{noi_dung}</g>') if l else noi_dung

boi_canh = ''.join(f'<g id="bc_{n}" style="display:none">{_boc_noi(n, f())}</g>'
                   for n, f in canh.CANH.items())
tien_canh = ''.join(f'<g id="tc_{n}" style="display:none">{tiencanh.ve(n)}</g>'
                    for n in canh.CANH)
boi_canh += ''.join(f'<g id="bc_{b}__{g}" style="display:none">'
                    f'{n3d.the_anh(b, g).replace(chr(34)+"display:none"+chr(34), chr(34)+chr(34))}'
                    f'</g>' for b, g in n3d.danh_sach())
boi_canh += (f'<g id="bc__chiadoi" style="display:none">'
             f'<rect x="0" y="0" width="{W}" height="{H}" fill="#1D1913"/></g>')

# ---------------------------------------------------------------- trang HTML
JS = """
const C = CANH_JS, TONG = TONG_GIAY;
const Q = i => document.getElementById(i);
let bc_hien = null, nv_hien = -1;

function esc(s){ return s.replace(/&/g,'&amp;').replace(/</g,'&lt;'); }

function seek(t){
  let k = -1;
  for (let i = 0; i < C.length; i++) if (t >= C[i].bd - 0.26 && t < C[i].kt + 0.20) { k = i; break; }
  if (k < 0) { for (let i = C.length - 1; i >= 0; i--) if (t >= C[i].bd) { k = i; break; } }
  if (k < 0) k = 0;
  const c = C[k], truoc = k > 0 ? C[k-1] : null;

  // doi BANG MAU theo doan truyen — moi chuong mot nhiet mau.
  // Canh dung nen 3D thi nen DA duoc can mau roi: chong them loc nua
  // se thanh ca khung mot mau (xanh thui). Nen bo qua.
  const gr = Q('grade');
  const ten_mau = (c.canh && String(c.canh).indexOf('__') >= 0) ? '' : c.mau;
  const want = ten_mau ? 'url(#' + ten_mau + ')' : 'none';
  if (gr && gr.getAttribute('filter') !== want) gr.setAttribute('filter', want);
  if (bc_hien !== c.canh) {
    document.querySelectorAll('[id^=bc_]').forEach(g => g.style.display = 'none');
    const g = Q('bc_' + c.canh); if (g) g.style.display = '';
    document.querySelectorAll('[id^=tc_]').forEach(x => x.style.display = 'none');
    const tc = Q('tc_' + String(c.canh).split('__')[0]);
    if (tc) tc.style.display = '';
    bc_hien = c.canh;
  }
  if (nv_hien !== k) {
    document.querySelectorAll('[id^=nv_]').forEach(g => g.style.display = 'none');
    const g = Q('nv_' + k); if (g) g.style.display = '';
    nv_hien = k;
    Q('lop_chu').innerHTML = HUD(c);
  }

  // ===== MAY QUAY: dung yen trong cau, chuyen muot 0.7s khi sang cau moi =====
  const ZOOM = { tron: 1.00, xa: 1.03, vua: 1.12, gan: 1.30 };
  const zd = ZOOM[c.co] || 1.20;
  const xd = (c.co === 'xa') ? 540 : (540 + (c.tam - 540) * 0.70);
  const tz = truoc ? (ZOOM[truoc.co] || 1.20) : zd;
  const tx = truoc ? ((truoc.co === 'xa') ? 540 : (540 + (truoc.tam - 540) * 0.70)) : xd;
  const r  = Math.min(1, Math.max(0, (t - c.bd + 0.26) / 0.70));
  const e  = r < .5 ? 4*r*r*r : 1 - Math.pow(-2*r + 2, 3) / 2;
  let zoom = tz + (zd - tz) * e, camx = tx + (xd - tx) * e;

  // MAY QUAY DONG suot ca cau — khong dung yen nhu anh chup.
  // Rat cham (3-5%) de khong lam chong mat, nhung du de khung "song".
  const tien = Math.min(1, Math.max(0, (t - c.bd) / Math.max(0.6, c.kt - c.bd)));
  const muot = tien * tien * (3 - 2 * tien);          // vao cham, ra cham
  if (c.may === 'day')      zoom *= 1 + 0.052 * muot;  // day vao: don nen
  else if (c.may === 'ra')  zoom *= 1.048 - 0.048 * muot;  // keo ra: mo rong
  else if (c.may === 'lia') camx += (k % 2 ? -1 : 1) * 46 * muot;  // lia ngang
  const camy = (c.co === 'tron') ? 960 :
    1080 + (c.co === 'gan' ? -26 : (c.co === 'vua' ? -10 : 0));
  Q('may').setAttribute('transform',
    'translate(540 960) scale(' + zoom.toFixed(4) + ') '
    + 'translate(' + (-camx).toFixed(1) + ' ' + (-camy).toFixed(1) + ')');

  // ===== NGUOI CU DONG THAT: doi tu the theo thoi gian =====
  const kp = Q('nv_' + k);
  const dai_cau = Math.max(0.5, c.kt - c.bd);
  // PHAN UNG cua do vat / moi truong: chay MOT LUOT theo tien do cau,
  // nen nguoi xem thay viec dan toi hau qua chu khong phai hai thu roi rac.
  if (kp) kp.querySelectorAll('.pu').forEach(g => {
    const ds = g.querySelectorAll('.ph');
    if (!ds.length) return;
    const dai_cau = Math.max(0.6, c.kt - c.bd);
    const u = Math.min(1, Math.max(0, (t - c.bd) / (dai_cau * 0.80)));
    const i = Math.min(ds.length - 1, Math.round(u * (ds.length - 1)));
    for (let q = 0; q < ds.length; q++)
      ds[q].style.display = (q === i) ? '' : 'none';
  });

  if (kp) kp.querySelectorAll('.ng').forEach(g => {
    const x = +g.dataset.x, y = +g.dataset.y, p = +g.dataset.p;
    const n = +(g.dataset.n || 0);

    if (n > 1) {
      // nhan vat CO HANH DONG: chon tu the theo pha
      let u;
      if (g.dataset.lap === '1') {
        // hanh dong lap: mot chu ky 1.25s, di len roi xuong cho muot
        const chu_ky = 1.25;
        const v = ((t - c.bd + p * 0.17) % chu_ky) / chu_ky;
        u = v < 0.5 ? v * 2 : (1 - v) * 2;
      } else {
        // hanh dong mot luot: chay dung mot lan theo tien do cau
        u = Math.min(1, Math.max(0, (t - c.bd) / (dai_cau * 0.78)));
      }
      const i = Math.min(n - 1, Math.max(0, Math.round(u * (n - 1))));
      const ds = g.querySelectorAll('.ph');
      for (let q = 0; q < ds.length; q++)
        ds[q].style.display = (q === i) ? '' : 'none';
      // nguoi dang lam viec thi chi tho nhe, khong nhun nhay
      const tho = 1 + Math.sin(t * 2.0 + p) * 0.006;
      g.setAttribute('transform',
        'translate(' + x + ' ' + y + ') scale(1 ' + tho.toFixed(4) + ') '
        + 'translate(' + (-x) + ' ' + (-y) + ')');
      return;
    }

    // quan chung dung cho: nhun, nghieng, tho
    const f = t * 2.1 + p * 1.9;
    const nhun = Math.sin(f) * 3.2 + Math.sin(f * 2.3) * 1.4;
    const ngh  = Math.sin(f * 0.72 + p) * 1.3;
    const tho  = 1 + Math.sin(f * 1.05) * 0.011;
    g.setAttribute('transform',
      'translate(' + x + ' ' + y + ') rotate(' + ngh.toFixed(3) + ') '
      + 'scale(1 ' + tho.toFixed(4) + ') '
      + 'translate(' + (-x) + ' ' + (-y + nhun).toFixed(2) + ')');
  });

  // ===== CHU: hien dan trong 0.3s dau cau =====
  const hc = Math.min(1, Math.max(0, (t - c.bd) / 0.30));
  Q('lop_chu').setAttribute('opacity', hc.toFixed(3));
}
window.seek = seek; window.TONG = TONG;
"""

def js_hud():
    """Ham JS sinh HUD cho tung cau — chay trong trinh duyet."""
    return """
function HUD(c){
  let s = '';
  if (c.nam > 0) s += DONG_HO(c.nam, c.chuong);
  if (c.diem)    s += BANG_DIEM(c.diem[0], c.diem[1]);
  if (c.the)     s += THE(c.the);
  s += PHU_DE(c.chu, c.hoi);
  return s;
}"""

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Que vs Pho</title>
<style>
@font-face{{font-family:BVP;src:url("../fonts/BeVietnamPro-Black.ttf")}}
html,body{{margin:0;background:#000}}
#san{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}
</style></head><body><div id="san">
<svg id="khung" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
 <defs>{mau.tat_ca_loc()}{tiencanh.bo_loc()}</defs>
 <g id="grade" filter="url(#g_luat_choi)">
  <g id="may">{boi_canh}<g id="moi">{''.join(moc)}</g>{tien_canh}</g>
 </g>
 <defs><linearGradient id="mo" x1="0" y1="0" x2="0" y2="1">
   <stop offset="0" stop-color="#17120C" stop-opacity="0"/>
   <stop offset="0.45" stop-color="#17120C" stop-opacity=".30"/>
   <stop offset="1" stop-color="#17120C" stop-opacity=".60"/></linearGradient></defs>
 <rect x="0" y="{int(H*0.74)}" width="{W}" height="{int(H*0.26)}" fill="url(#mo)"/>
 <g id="lop_chu"></g>
</svg></div>
<script>
{js_hud()}
{hud.JS_HUD}
{JS.replace('CANH_JS', json.dumps(canh_js, ensure_ascii=False)).replace('TONG_GIAY', str(TONG))}
</script></body></html>"""

io.open('phim.html', 'w', encoding='utf-8').write(html)
print(f'{len(KB)} canh | {TONG:.1f} giay = {TONG/60:.2f} phut | '
      f'{len(html)/1024/1024:.1f} MB')
print('do dai that:', 'CO' if DAI else 'CHUA (dung uoc luong)')
