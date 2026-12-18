# -*- coding: utf-8 -*-
"""Dau vet thoi gian: moi moc nam phai doi MOT THU NHIN THAY DUOC tren nhan
vat hoac do vat cua ho. Hoc tu video mau ZSGuuk8D6 (xe may tray, dien thoai
nut, ao da rach khuyu tu nam 2 den nam 4; dan de 2 -> 5 -> 12 -> 80 con)."""
import math
from bang import *

NAM = [0, 1, 3, 7, 10, 12, 15, 17, 20]


def _muc(nam):
    """0.0 (dau phim) -> 1.0 (nam 20)."""
    return max(0.0, min(1.0, nam / 20.0))


# ---------------------------------------------------------------- dau vet
def dau_vet(ma, phe, nam, x, y_chan, cao):
    """Lop phu ve TREN nguoi: vet va, vet rach, dep to ong — doi theo nam."""
    s = cao / 500.0
    m = _muc(nam)
    g = ''
    dinh = y_chan - cao
    y_than = dinh + cao * 0.46
    y_goi = y_chan - cao * 0.16

    if phe == 'pho':
        # len pho: nam cang cao, do cang so — rach khuyu, sut chi, giay ha mom
        if nam >= 7:
            g += (f'<path d="M{x-cao*0.20:.1f},{y_than:.1f} '
                  f'l{cao*0.035:.1f},{cao*0.022:.1f} l{-cao*0.018:.1f},{cao*0.026:.1f}" '
                  f'fill="none" stroke="{VIEN}" stroke-width="{3.2*s:.1f}" '
                  f'stroke-linecap="round"/>')              # rach khuyu tay
        if nam >= 12:
            g += (f'<rect x="{x+cao*0.06:.1f}" y="{y_than+cao*0.05:.1f}" '
                  f'width="{cao*0.070:.1f}" height="{cao*0.055:.1f}" rx="{2*s:.1f}" '
                  f'fill="#8E8372" stroke="{VIEN}" stroke-width="{2.6*s:.1f}"/>')
            g += (f'<line x1="{x+cao*0.06:.1f}" y1="{y_than+cao*0.078:.1f}" '
                  f'x2="{x+cao*0.130:.1f}" y2="{y_than+cao*0.078:.1f}" '
                  f'stroke="{VIEN}" stroke-width="{2.0*s:.1f}" '
                  f'stroke-dasharray="{4*s:.1f} {4*s:.1f}"/>')   # mieng va vai
        if nam >= 17:
            g += (f'<path d="M{x-cao*0.085:.1f},{y_chan-cao*0.012:.1f} '
                  f'l{cao*0.030:.1f},{-cao*0.020:.1f}" fill="none" stroke="{VIEN}" '
                  f'stroke-width="{3.0*s:.1f}" stroke-linecap="round"/>')  # giay ha mom
    else:
        # o lai que: nam dau nhieu va nhat, ve sau lanh dan
        n_va = 3 if nam <= 1 else (2 if nam <= 7 else (1 if nam <= 12 else 0))
        for i in range(n_va):
            px = x - cao * 0.10 + i * cao * 0.085
            g += (f'<rect x="{px:.1f}" y="{y_goi - i*cao*0.045:.1f}" '
                  f'width="{cao*0.050:.1f}" height="{cao*0.040:.1f}" rx="{2*s:.1f}" '
                  f'fill="#A8956F" stroke="{VIEN}" stroke-width="{2.4*s:.1f}"/>')
    return g


def dep_to_ong(x, y_chan, cao, so_va=3):
    """Doi dep to ong va may cho — vat moc cua Son, nhac thang trong loi ke."""
    s = cao / 500.0
    g = ''
    for ben in (-1, 1):
        bx = x + ben * cao * 0.055
        g += (f'<ellipse cx="{bx:.1f}" cy="{y_chan - 5*s:.1f}" rx="{cao*0.055:.1f}" '
              f'ry="{cao*0.020:.1f}" fill="#E4E0D4" stroke="{VIEN}" '
              f'stroke-width="{2.8*s:.1f}"/>')
        g += (f'<path d="M{bx-cao*0.030:.1f},{y_chan-cao*0.020:.1f} '
              f'q{cao*0.030:.1f},{-cao*0.022:.1f} {cao*0.060:.1f},0" fill="none" '
              f'stroke="{VIEN}" stroke-width="{2.8*s:.1f}"/>')
    for i in range(so_va):                      # cac mieng va khac mau
        vx = x - cao * 0.060 + i * cao * 0.048
        g += (f'<line x1="{vx:.1f}" y1="{y_chan-cao*0.016:.1f}" '
              f'x2="{vx+cao*0.022:.1f}" y2="{y_chan-cao*0.002:.1f}" stroke="#C25B3F" '
              f'stroke-width="{3.4*s:.1f}" stroke-linecap="round"/>')
    return g


# ---------------------------------------------------------------- vat dem duoc
# so luong vat trong canh tang/giam theo nam -> so lieu NAM TRONG CANH
DEM = {
    'ao_tom':      lambda n: 1,
    'vuon_chuoi':  lambda n: max(3, min(16, 3 + int(n * 0.7))),
    'quan_hanh':   lambda n: max(2, min(12, 2 + int(n * 0.5))),
    'tiem_sua_xe': lambda n: max(1, min(7, 1 + int(n * 0.3))),
    'kho_hang':    lambda n: max(4, min(18, 4 + int(n * 0.7))),
    'chuong_bo':   lambda n: max(0, min(9, int(n * 0.45))),
}


def vat_dem(bc, nam, y_chan, seed=0):
    """Ve dung so luong vat ma nam do dang co — khong phai chu, ma la vat that."""
    if bc not in DEM:
        return ''
    n = DEM[bc](nam)
    if n <= 0:
        return ''
    g = ''
    import random
    r = random.Random(1000 + seed + nam)
    if bc == 'chuong_bo' and nam < 20:           # nam 20 da ban het bo
        for i in range(n):
            bx = 90 + (i % 5) * (W - 180) / 4.0 + r.randint(-24, 24)
            by = y_chan - 20 - (i // 5) * 96
            c = 58 - (i // 5) * 8
            g += (f'<ellipse cx="{bx:.0f}" cy="{by:.0f}" rx="{c:.0f}" ry="{c*0.56:.0f}" '
                  f'fill="#C9B79A" stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>'
                  f'<circle cx="{bx+c*0.78:.0f}" cy="{by-c*0.26:.0f}" r="{c*0.38:.0f}" '
                  f'fill="#C9B79A" stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>')
    elif bc in ('quan_hanh', 'kho_hang'):        # thung hang chong len
        for i in range(n):
            bx = 70 + (i % 6) * (W - 140) / 5.0
            by = y_chan - 16 - (i // 6) * 64
            g += (f'<rect x="{bx:.0f}" y="{by-58:.0f}" width="78" height="58" rx="5" '
                  f'fill="#C79A63" stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>'
                  f'<line x1="{bx:.0f}" y1="{by-30:.0f}" x2="{bx+78:.0f}" '
                  f'y2="{by-30:.0f}" stroke="{VIEN}" stroke-width="{N_NHO*1.6:.1f}"/>')
    elif bc == 'tiem_sua_xe':                    # xe cho sua xep hang
        for i in range(n):
            bx = 110 + i * (W - 220) / max(1, n - 1 if n > 1 else 1)
            g += (f'<circle cx="{bx:.0f}" cy="{y_chan-34:.0f}" r="34" fill="#3A3A3A" '
                  f'stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>'
                  f'<rect x="{bx-30:.0f}" y="{y_chan-96:.0f}" width="60" height="40" '
                  f'rx="8" fill="#B23A2E" stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>')
    return g


# ---------------------------------------------------------------- bieu cam
BUON = ('mất', 'chết', 'liệm', 'tang', 'gãy', 'ngã', 'bệnh', 'ung thư',
        'nợ', 'lỗ', 'thua', 'bỏ cuộc', 'thất bại', 'khóc', 'buồn', 'cô đơn',
        'muộn', 'hỏng', 'trắng tay', 'vỡ', 'đau', 'thôi việc', 'cạn', 'mặn',
        'không có', 'không phải', 'không đủ', 'không ai', 'chưa mua được',
        'im lặng', 'bụi mịn', 'kẹt xe', 'nuốt', 'quay lưng', 'điên',
        'ở lại thành phố', 'làm thuê', 'bỏ quê', 'rời đi', 'rời quê',
        'phá luật', 'vi phạm', 'thấp hơn', 'ít hơn', 'chen', 'bốn giờ sáng')
GIAN = ('cãi', 'giận', 'đuổi', 'chửi', 'tranh', 'kiện', 'ép', 'quỵt', 'phá')
VUI  = ('lãi', 'mua được', 'trả xong', 'cưới', 'đậu', 'mừng',
        'thành công', 'nghìn lượt', 'bán hết', 'sống được', 'hoà nhau',
        'ngủ ngon', 'khoẻ nhất', 'giàu nhất', 'trả lại')


def bieu_cam(cau, mac_dinh='thuong'):
    """Mat phai hop voi cai dang ke — khong cuoi khi bao tin bo mat."""
    c = (cau or '').lower()
    for t in BUON:
        if t in c:
            return 'buon'
    for t in GIAN:
        if t in c:
            return 'gian'
    for t in VUI:
        if t in c:
            return 'cuoi'
    return mac_dinh


# ---------------------------------------------------------------- so lieu trong canh
import re as _re


CHU_SO = {'không':0,'một':1,'mốt':1,'hai':2,'ba':3,'bốn':4,'tư':4,'năm':5,'lăm':5,
          'sáu':6,'bảy':7,'tám':8,'chín':9,'mười':10}


def _doc_so(t):
    """Doc so tieng Viet: 'nam tram hai muoi tu' -> 524, 'muoi bon' -> 14."""
    tu = [w for w in t.split() if w]
    tong = 0      # phan da chot (tram, muoi)
    n = 0         # chu so dang cho
    co = False
    cho_n = False
    for w in tu:
        if w == 'trăm':
            tong += (n if cho_n else 1) * 100
            n = 0; cho_n = False; co = True
        elif w in ('mươi', 'mười'):
            tong += (n if cho_n else 1) * 10
            n = 0; cho_n = False; co = True
        elif w in ('linh', 'lẻ'):
            co = True
        elif w in CHU_SO:
            if cho_n:          # hai chu so lien nhau khong co don vi: '19'
                n = n * 10 + CHU_SO[w]
            else:
                n = CHU_SO[w]
            cho_n = True; co = True
        else:
            break
    return (str(tong + n), 1) if co else ('', 0)

def so_trong_canh(cau, y, mau_trai='#4B6231', mau_phai='#263A68'):
    """Dua con so trong loi ke LEN TAM BANG dung trong khung, de nguoi xem
       luot khong nghe kip van doc duoc. Doc ca so viet bang chu."""
    c = (cau or '').lower()
    # BO NAM ra khoi cau: 'nam hai nghin muoi chin' la MOC THOI GIAN,
    # khong phai so lieu. De lai se hien sai thanh '52 nghin'.
    c = _re.sub(r'năm\s+hai\s+(?:nghìn|ngàn)(?:\s+(?:không|một|mốt|hai|ba|bốn|tư|'
                r'năm|lăm|sáu|bảy|tám|chín|mười|mươi|linh))*', ' ', c)
    c = _re.sub(r'năm\s+(?:19|20)\d\d', ' ', c)
    c = _re.sub(r'(?:19|20)\d\d', ' ', c)
    # 'nam thu hai muoi', 'thang thu tu' cung la MOC, khong phai so lieu
    c = _re.sub(r'(?:năm|tháng|ngày) thứ\s+(?:không|một|mốt|hai|ba|bốn|tư|năm|'
                r'lăm|sáu|bảy|tám|chín|mười|mươi|trăm|nhất)(?:\s+(?:không|một|'
                r'mốt|hai|ba|bốn|tư|năm|lăm|sáu|bảy|tám|chín|mười|mươi))*',
                ' ', c)
    ds = []
    # 1) so viet bang chu so
    for m in _re.finditer(r'(\d+(?:[.,]\d+)?)\s*(triệu|nghìn|phần trăm|%|người|con|héc-ta)?', c):
        if m.group(1):
            ds.append((m.group(1), (m.group(2) or '').strip()))
    # 2) so viet bang chu:  "tam phay nam hai trieu"
    for m in _re.finditer(
            r'((?:không|một|mốt|hai|ba|bốn|tư|năm|lăm|sáu|bảy|tám|chín|mười)'
            r'(?:\s+(?:không|một|mốt|hai|ba|bốn|tư|năm|lăm|sáu|bảy|tám|chín|'
            r'mười|mươi|trăm|phẩy))*)'
            r'\s*(triệu|nghìn|phần trăm|người|con|hộ|%)?', c):
        cum, dv = m.group(1), (m.group(2) or '')
        if not dv and len(cum.split()) < 2:
            continue                      # bo so le loi khong co don vi
        if 'phẩy' in cum:
            a, b = cum.split('phẩy', 1)
            sa, _ = _doc_so(a.strip()); sb, _ = _doc_so(b.strip())
            if sa:
                ds.append((f'{sa},{sb}' if sb else sa, dv))
        else:
            sa, _ = _doc_so(cum.strip())
            if sa and sa != '0':
                ds.append((sa, dv))
    if not ds:
        return ''
    # bo trung, giu toi da 2 con so dat nhat
    thay, ket = set(), []
    for v, d in ds:
        if v not in thay:
            thay.add(v); ket.append((v, d))
    ket = ket[:2]
    g = ''
    rong, cao = 330, 152
    for i, (num, dv) in enumerate(ket):
        x = (W * 0.5 - rong - 22) if (len(ket) == 2 and i == 0) else \
            (W * 0.5 + 22 if len(ket) == 2 else W * 0.5 - rong / 2)
        mau = mau_trai if i == 0 else mau_phai
        g += (f'<g><rect x="{x:.0f}" y="{y:.0f}" width="{rong}" height="{cao}" rx="16" '
              f'fill="{mau}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>'
              f'<text x="{x + rong/2:.0f}" y="{y + cao*(0.60 if dv else 0.70):.0f}" '
              f'text-anchor="middle" font-family="BVP,sans-serif" font-size="80" '
              f'fill="#FFFFFF">{num}</text>')
        if dv:
            g += (f'<text x="{x + rong/2:.0f}" y="{y + cao*0.90:.0f}" '
                  f'text-anchor="middle" font-family="BVP,sans-serif" font-size="34" '
                  f'fill="#F2E7C8">{dv.upper()}</text>')
        g += '</g>'
    return g


# ---------------------------------------------------------------- tien canh
MU = ('bụi mịn', 'microgam', 'ô nhiễm', 'khói', 'khuyến cáo của tổ chức y tế')


def mu_bui(cau):
    """Cau noi ve bui min thi khung phai thay mu that, khong phai troi trong veo."""
    c = (cau or '').lower()
    if not any(t in c for t in MU):
        return ''
    g = (f'<defs><linearGradient id="mub" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="#C9B88A" stop-opacity=".82"/>'
         f'<stop offset="0.62" stop-color="#C2B690" stop-opacity=".40"/>'
         f'<stop offset="1" stop-color="#BFB393" stop-opacity=".16"/>'
         f'</linearGradient></defs>'
         f'<rect x="0" y="0" width="{W}" height="{H*0.80:.0f}" fill="url(#mub)"/>')
    return g


DEM_KHUYA = ('bốn giờ sáng', 'nửa đêm', 'ba giờ sáng', 'rạng sáng',
             'tờ mờ sáng', 'đêm khuya')


def lop_dem(cau):
    """Cau nhac gio khuya thi khung phai TOI that, khong sang trung."""
    c = (cau or '').lower()
    if not any(t in c for t in DEM_KHUYA):
        return ''
    return (f'<rect x="0" y="0" width="{W}" height="{H}" fill="#101A33" '
            f'opacity=".54"/>'
            f'<ellipse cx="{W*0.78:.0f}" cy="{H*0.13:.0f}" rx="{W*0.32:.0f}" '
            f'ry="{H*0.11:.0f}" fill="#F4E39B" opacity=".14"/>')


def gia_di(cau, x, y_chan, cao):
    """Nguoi duoc ta la gia (80 tuoi) thi phai nhin ra gia: toc bac, gay."""
    c = (cau or '').lower()
    if not any(t in c for t in ('tám mươi tuổi', 'ông cụ', 'bảy mươi tuổi',
                                'giờ tám mươi')):
        return ''
    C = cao
    dinh = y_chan - C
    g = (f'<path d="M{x-C*0.150:.0f},{dinh+C*0.085:.0f} '
         f'q{C*0.150:.0f},{-C*0.075:.0f} {C*0.300:.0f},0 '
         f'q{-C*0.020:.0f},{C*0.050:.0f} {-C*0.300:.0f},0 Z" fill="#E8E6E0" '
         f'stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')      # toc bac
    g += (f'<line x1="{x+C*0.300:.0f}" y1="{y_chan-C*0.470:.0f}" '
          f'x2="{x+C*0.330:.0f}" y2="{y_chan:.0f}" stroke="#8B5F39" '
          f'stroke-width="{max(5, C*0.028):.0f}" stroke-linecap="round"/>')  # gay
    return g


def giua_canh(bc, y_chan, seed=0):
    """Lap khoang giua chan nhan vat va mep duoi — cho khung khoi rong khong."""
    import random
    r = random.Random(900 + seed)
    y0 = min(H - 400, max(y_chan + 30, H * 0.66))
    g = ''
    if bc in ('lang_que', 'ruong', 'dau_cau', 'vuon_chuoi'):
        # muong nuoc nho chay ngang + bui co lon hai ben
        g += (f'<path d="M-30,{y0+120:.0f} Q{W*0.32:.0f},{y0+56:.0f} '
              f'{W*0.66:.0f},{y0+122:.0f} T{W+30:.0f},{y0+108:.0f} '
              f'L{W+30:.0f},{y0+188:.0f} Q{W*0.60:.0f},{y0+208:.0f} '
              f'-30,{y0+194:.0f} Z" fill="#6C9BB5" stroke="{VIEN}" '
              f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
        for i in range(5):
            lx = -20 + i * (W + 40) / 4.0 + r.randint(-30, 30)
            g += (f'<ellipse cx="{lx:.0f}" cy="{y0+150+r.randint(-14,14)}" '
                  f'rx="{r.randint(34,54)}" ry="{r.randint(12,20)}" fill="#4E8C4A" '
                  f'stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>')
        for i in range(6):                      # bui co cao hai ben muong
            bx = r.randint(-40, W + 40)
            hc = r.randint(90, 150)
            by = y0 + r.choice([10, 20, 210, 224])
            for k in range(4):
                a = -36 + k * 24
                g += (f'<path d="M{bx},{by} q{a*0.8:.0f},{-hc*0.52:.0f} '
                      f'{a*1.5:.0f},{-hc:.0f}" fill="none" stroke="#3F7A38" '
                      f'stroke-width="{N_CHINH:.1f}" stroke-linecap="round"/>')
    elif bc in ('ao_tom', 'ao_chet'):
        for i in range(4):                      # coc tre cam xuong, day luoi chung
            bx = 70 + i * (W - 140) / 3.0
            g += (f'<rect x="{bx-9:.0f}" y="{y0+30}" width="18" height="190" '
                  f'fill="#A98B5E" stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>')
        g += (f'<path d="M60,{y0+64} Q{W/2:.0f},{y0+112} {W-60},{y0+64}" '
              f'fill="none" stroke="{VIEN}" stroke-width="4" '
              f'stroke-dasharray="14 10"/>')
    elif bc in ('quan_hanh', 'hien_nha', 'tiem_sua_xe', 'chuong_bo'):
        for i in range(4):                      # chum, thung, bao xep sat may
            bx = 60 + i * (W - 120) / 3.0 + r.randint(-24, 24)
            cc = r.randint(120, 180)
            g += (f'<path d="M{bx-cc*0.42:.0f},{y0+60} q{-cc*0.10:.0f},{cc*0.46:.0f} '
                  f'{cc*0.08:.0f},{cc*0.70:.0f} l{cc*0.68:.0f},0 '
                  f'q{cc*0.18:.0f},{-cc*0.24:.0f} {cc*0.06:.0f},{-cc*0.70:.0f} Z" '
                  f'fill="{r.choice(["#8A6B4A","#A87B46","#6E7D74"])}" stroke="{VIEN}" '
                  f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    elif bc in ('thanh_pho', 'cong_truong', 'kho_hang', 'phong_tro'):
        # vach ke duong / mep via he + hai chiec xe may dung
        g += (f'<rect x="-30" y="{y0+96}" width="{W+60}" height="26" '
              f'fill="#9AA0A6" opacity=".55"/>')
        for bx in (W * 0.16, W * 0.84):
            g += (f'<circle cx="{bx-52:.0f}" cy="{y0+170}" r="38" fill="#3A3A3A" '
                  f'stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>'
                  f'<circle cx="{bx+52:.0f}" cy="{y0+170}" r="38" fill="#3A3A3A" '
                  f'stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>'
                  f'<path d="M{bx-62:.0f},{y0+136} l104,-26 l40,6 l-14,36 Z" '
                  f'fill="{"#B23A2E" if bx < W/2 else "#2F5E8A"}" stroke="{VIEN}" '
                  f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    elif bc == 'lop_hoc':
        for i in range(3):                      # day ghe co hoc tro ngoi quay lung
            bx = 150 + i * (W - 300) / 2.0
            g += (f'<rect x="{bx-96:.0f}" y="{y0+120}" width="192" height="24" '
                  f'rx="6" fill="#A5763F" stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>'
                  f'<circle cx="{bx:.0f}" cy="{y0+76}" r="46" fill="#2B2118"/>'
                  f'<path d="M{bx-54:.0f},{y0+122} q54,-56 108,0 Z" fill="#4C78A8" '
                  f'stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>')
    return g


def tien_canh(bc, seed=0):
    """Lap nua duoi khung: vat o rat gan may, lon va toi hon, tao chieu sau."""
    import random
    r = random.Random(500 + seed)
    y = H - 10
    g = ''
    if bc in ('lang_que', 'ruong', 'ven_song', 'vuon_chuoi', 'dau_cau', 'ao_tom', 'ao_chet'):
        for i in range(7):                       # la chuoi lon o tien canh
            bx = r.randint(-80, W + 80)
            cc = r.randint(210, 330)
            ng = r.randint(-30, 30)
            g += (f'<path d="M{bx},{y} q{-cc*0.44:.0f},{-cc*0.52:.0f} '
                  f'{-cc*0.16+ng:.0f},{-cc:.0f} q{cc*0.36:.0f},{cc*0.40:.0f} '
                  f'{cc*0.16:.0f},{cc:.0f} Z" fill="#2E6B28" stroke="{VIEN}" '
                  f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round" '
                  f'opacity=".92"/>')
    elif bc in ('quan_hanh', 'hien_nha', 'tiem_sua_xe'):
        g += (f'<rect x="-40" y="{H-150}" width="{W+80}" height="160" rx="10" '
              f'fill="#8B6A42" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')
        for i in range(5):                       # ro, thung hang o mep duoi
            bx = -30 + i * (W + 60) / 4.0 + r.randint(-26, 26)
            cc = r.randint(110, 170)
            g += (f'<path d="M{bx-cc*0.5:.0f},{H-140} l{cc:.0f},0 '
                  f'l{-cc*0.14:.0f},{cc*0.70:.0f} l{-cc*0.72:.0f},0 Z" '
                  f'fill="{r.choice(["#C79A63","#B8743C","#9C8456"])}" stroke="{VIEN}" '
                  f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    elif bc in ('thanh_pho', 'cong_truong', 'kho_hang'):
        for i in range(4):                       # thung hang / coc sat tien canh
            bx = -20 + i * (W + 40) / 3.0 + r.randint(-20, 20)
            w = r.randint(190, 260)
            g += (f'<rect x="{bx-w/2:.0f}" y="{H-r.randint(150,220)}" width="{w}" '
                  f'height="260" rx="8" fill="#8C939A" stroke="{VIEN}" '
                  f'stroke-width="{N_CHINH:.1f}"/>')
    elif bc in ('lop_hoc', 'phong_tro', 'chuong_bo'):
        g += (f'<rect x="-40" y="{H-170}" width="{W+80}" height="180" rx="12" '
              f'fill="#9A7549" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')
    return g
