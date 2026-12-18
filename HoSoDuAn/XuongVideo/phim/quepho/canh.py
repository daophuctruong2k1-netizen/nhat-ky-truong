# -*- coding: utf-8 -*-
"""Boi canh dung bang SAU DAI NGANG, KHONG co luoi san phoi canh.
Chan troi o 56% chieu cao khung. Moi dai la mot nhom SVG rieng de trôi khac toc do."""
import math, random
from bang import *

def _v(net=None):
    return f'stroke="{VIEN}" stroke-width="{net or N_XA:.1f}" stroke-linejoin="round"'

# ---------- DAI 1: TROI ----------
def troi(bo=TROI_NGAY, id=None):
    a, b, c = bo
    if id is None:                      # moi bang mau mot id rieng, khong de nhau
        id = 't' + format(abs(hash((a, b, c))) % 99991, 'x')
    return (f'<defs><linearGradient id="{id}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/>'
            f'<stop offset="1" stop-color="{c}"/></linearGradient></defs>'
            f'<rect x="-200" y="-100" width="{W+400}" height="{H+200}" fill="url(#{id})"/>')

# ---------- DAI 2: MAY, MAT TROI ----------
def may(x, y, r=38):
    """MOT path khep kin: day phang + ba cung tron tren. Khong co hop trang loi ra."""
    p = (f'M{x-r*1.85:.1f},{y+r*.32:.1f} '
         f'a{r*.72:.1f},{r*.72:.1f} 0 0,1 {r*.92:.1f},{-r*.62:.1f} '
         f'a{r:.1f},{r:.1f} 0 0,1 {r*1.42:.1f},{-r*.10:.1f} '
         f'a{r*.80:.1f},{r*.80:.1f} 0 0,1 {r*1.36:.1f},{r*.72:.1f} Z')
    return f'<path d="{p}" fill="{MAY}" {_v()} stroke-linejoin="round"/>'

def mat_troi(x=1250, y=130, r=50, mau=MAT_TROI, quang=QUANG):
    return (f'<circle cx="{x}" cy="{y}" r="{r*1.62:.0f}" fill="{quang}" opacity=".38"/>'
            f'<circle cx="{x}" cy="{y}" r="{r*1.28:.0f}" fill="{quang}" opacity=".34"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{mau}" {_v()}/>')

# ---------- DAI 3: NUI ----------
def nui(dinh=None, mau=NUI, toi=NUI_TOI, day=CHAN_TROI):
    """Tam giac can canh thang, moi nui chia mot mat toi."""
    dinh = dinh or [(230, 345), (470, 250), (700, 320), (1010, 232), (1290, 330), (1520, 285)]
    g = []
    for x, y in dinh:
        r = (day - y) * 1.35
        g.append(f'<path d="M{x-r:.0f},{day:.0f} L{x:.0f},{y:.0f} L{x+r:.0f},{day:.0f} Z" '
                 f'fill="{mau}" {_v()}/>'
                 f'<path d="M{x:.0f},{y:.0f} L{x+r:.0f},{day:.0f} L{x+r*.18:.0f},{day:.0f} Z" '
                 f'fill="{toi}" stroke="none"/>')
    return ''.join(g)

# ---------- DAI 4: CHAN TROI (dai co mong) ----------
def dai_co(y=None, day=54, mau=CO, mau_tren=CO_SANG):
    y = y or CHAN_TROI
    return (f'<rect x="-200" y="{y:.0f}" width="{W+400}" height="{day}" fill="{mau}" '
            f'{_v()}/>'
            f'<rect x="-200" y="{y:.0f}" width="{W+400}" height="{day*.34:.0f}" '
            f'fill="{mau_tren}" stroke="none"/>')

# ---------- DAI 5: VAT DUNG TREN CHAN TROI ----------
def cay(x, y, c=150, tan=TAN, toi=TAN_TOI, than=THAN):
    r = c * .40
    ty = y - c + r
    return (f'<rect x="{x-c*.075:.0f}" y="{ty:.0f}" width="{c*.15:.0f}" height="{c-r*.5:.0f}" '
            f'fill="{than}" {_v()}/>'
            f'<circle cx="{x-r*.62:.0f}" cy="{ty+r*.30:.0f}" r="{r*.68:.0f}" fill="{toi}" {_v()}/>'
            f'<circle cx="{x+r*.60:.0f}" cy="{ty+r*.26:.0f}" r="{r*.70:.0f}" fill="{toi}" {_v()}/>'
            f'<circle cx="{x:.0f}" cy="{ty:.0f}" r="{r:.0f}" fill="{tan}" {_v()}/>')

def thong(x, y, c=150, mau=TAN_TOI):
    g = []
    for i, k in enumerate((1.0, .74, .50)):
        w = c * .40 * k
        yb = y - c * (.10 + i * .26)
        yt = yb - c * .40
        g.append(f'<path d="M{x-w:.0f},{yb:.0f} L{x:.0f},{yt:.0f} L{x+w:.0f},{yb:.0f} Z" '
                 f'fill="{mau}" {_v()}/>')
    g.append(f'<rect x="{x-c*.05:.0f}" y="{y-c*.13:.0f}" width="{c*.10:.0f}" '
             f'height="{c*.13:.0f}" fill="{THAN}" {_v()}/>')
    return ''.join(g)

def nha_tranh(x, y, c=150):
    w = c * .78
    return (f'<rect x="{x-w*.42:.0f}" y="{y-c*.52:.0f}" width="{w*.84:.0f}" '
            f'height="{c*.52:.0f}" fill="{TUONG}" {_v()}/>'
            f'<path d="M{x-w*.62:.0f},{y-c*.50:.0f} L{x:.0f},{y-c:.0f} '
            f'L{x+w*.62:.0f},{y-c*.50:.0f} Z" fill="{TRANH}" {_v()}/>'
            f'<rect x="{x-w*.13:.0f}" y="{y-c*.33:.0f}" width="{w*.26:.0f}" '
            f'height="{c*.33:.0f}" rx="{w*.13:.0f}" fill="{THAN}" {_v(N_NHO)}/>'
            f'<rect x="{x+w*.16:.0f}" y="{y-c*.42:.0f}" width="{w*.16:.0f}" '
            f'height="{c*.16:.0f}" fill="{KINH}" {_v(N_NHO)}/>')

def nha_pho(x, y, c=220, tang=4, mau=TUONG):
    w = c * .46
    g = [f'<rect x="{x-w/2:.0f}" y="{y-c:.0f}" width="{w:.0f}" height="{c:.0f}" '
         f'fill="{mau}" {_v()}/>']
    for t in range(tang):
        for k in (-1, 1):
            g.append(f'<rect x="{x + k*w*.26 - w*.15:.0f}" '
                     f'y="{y - c + c*.10 + t*(c*.86/tang):.0f}" width="{w*.30:.0f}" '
                     f'height="{c*.52/tang:.0f}" rx="{w*.04:.0f}" fill="{KINH}" {_v(N_NHO)}/>')
    return ''.join(g)

def nha_mai_vom(x, y, c=200):
    w = c * .80
    return (f'<rect x="{x-w/2:.0f}" y="{y-c*.62:.0f}" width="{w:.0f}" height="{c*.62:.0f}" '
            f'fill="{TUONG}" {_v()}/>'
            f'<path d="M{x-w*.56:.0f},{y-c*.60:.0f} a{w*.56:.0f},{c*.40:.0f} 0 0,1 '
            f'{w*1.12:.0f},0 Z" fill="{VOM}" {_v()}/>'
            + ''.join(f'<rect x="{x-w*.40+i*w*.26:.0f}" y="{y-c*.46:.0f}" width="{w*.09:.0f}" '
                      f'height="{c*.46:.0f}" fill="{KE_GACH}" {_v(N_NHO)}/>' for i in range(4)))

def nuoc(y=None, day=None):
    y = y or CHAN_TROI + 54
    day = day or (H - y + 40)
    g = [f'<rect x="-200" y="{y:.0f}" width="{W+400}" height="{day:.0f}" fill="{NUOC}"/>']
    random.seed(7)
    for i in range(14):
        xx, yy = random.randint(-100, W+60), y + random.randint(14, int(day*.8))
        g.append(f'<path d="M{xx},{yy} q22,-9 44,0 q22,9 44,0" fill="none" stroke="#FFFFFF" '
                 f'stroke-width="{N_NHO:.1f}" stroke-linecap="round" opacity=".75"/>')
    return ''.join(g)

def da(x, y, r=34, mau='#B9B2A6'):
    return (f'<path d="M{x-r:.0f},{y:.0f} q{r*.1:.0f},{-r*.95:.0f} {r*.85:.0f},{-r*.80:.0f} '
            f'q{r*.9:.0f},{-r*.1:.0f} {r*1.15:.0f},{r*.80:.0f} Z" fill="{mau}" {_v()}/>'
            f'<path d="M{x+r*.15:.0f},{y-r*.72:.0f} q{r*.75:.0f},{r*.05:.0f} '
            f'{r*.85:.0f},{r*.72:.0f} L{x+r*.15:.0f},{y:.0f} Z" fill="{hex_toi(mau)}" '
            f'stroke="none"/>')

# ---------- DAI 6: MAT DAT TIEN CANH ----------
def dat(y=None, mau=CO, tren=CO_SANG, co_gach=False):
    y = y or (CHAN_TROI + 54)
    g = [f'<rect x="-200" y="{y:.0f}" width="{W+400}" height="{H-y+200:.0f}" fill="{mau}"/>',
         f'<rect x="-200" y="{y:.0f}" width="{W+400}" height="26" fill="{tren}"/>']
    if co_gach:   # chi la hoa van, net 2px tuong phan cuc thap
        ke = hex_toi(mau, .96)
        for i in range(9):
            yy = y + 34 + i * i * 7.2
            if yy > H: break
            g.append(f'<line x1="-200" y1="{yy:.0f}" x2="{W+200}" y2="{yy:.0f}" '
                     f'stroke="{ke}" stroke-width="2"/>')
        for i in range(-6, 19):
            g.append(f'<line x1="{800 + (i*100-800)*.26:.0f}" y1="{y+34:.0f}" '
                     f'x2="{i*160-400:.0f}" y2="{H+40}" stroke="{ke}" stroke-width="2"/>')
    return ''.join(g)

def co_lac(n=26, y=None):
    """Tung co nho tren mat dat tien canh."""
    y = y or (CHAN_TROI + 100)
    random.seed(3)
    return ''.join(
        f'<path d="M{random.randint(-40,W+40)},{y+random.randint(0,int(H-y-30))} '
        f'l-7,-15 M0,0" fill="none" stroke="{CO_TOI}" stroke-width="{N_NHO:.1f}" '
        f'stroke-linecap="round" transform="translate(0,0)"/>' for _ in range(n))


# ---------- TIEN CANH (lap day vung dat rong cua khung doc) ----------
def bui_co(x, y, c=1.0, mau=CO_TOI, sang=CO_SANG):
    """Tum co ba la, to dan khi xuong gan."""
    w, h = 34*c, 40*c
    return (f'<path d="M{x:.0f},{y:.0f} q{-w*.55:.0f},{-h*.42:.0f} {-w*.34:.0f},{-h:.0f} '
            f'q{w*.40:.0f},{h*.34:.0f} {w*.34:.0f},{h*.12:.0f} '
            f'q{-w*.06:.0f},{-h*.80:.0f} {w*.16:.0f},{-h*.98:.0f} '
            f'q{w*.22:.0f},{h*.42:.0f} {w*.04:.0f},{h*.90:.0f} '
            f'q{w*.30:.0f},{-h*.36:.0f} {w*.62:.0f},{-h*.52:.0f} '
            f'q{-w*.30:.0f},{h*.46:.0f} {-w*.30:.0f},{h*.52:.0f} Z" '
            f'fill="{mau}" stroke="{VIEN}" stroke-width="{N_NHO*c:.1f}" stroke-linejoin="round"/>'
            f'<path d="M{x-w*.10:.0f},{y:.0f} q{-w*.04:.0f},{-h*.58:.0f} {w*.10:.0f},{-h*.74:.0f}" '
            f'fill="none" stroke="{sang}" stroke-width="{N_NHO*c*.9:.1f}" stroke-linecap="round"/>')

def loi_mon(y_tren, y_duoi, rong_tren=90, rong_duoi=430, mau='#D9BE8C'):
    """Duong mon chay tu xa ra gan — tao chieu sau cho khung doc."""
    xm = W * .5
    return (f'<path d="M{xm-rong_tren/2:.0f},{y_tren:.0f} L{xm+rong_tren/2:.0f},{y_tren:.0f} '
            f'L{xm+rong_duoi/2:.0f},{y_duoi:.0f} L{xm-rong_duoi/2:.0f},{y_duoi:.0f} Z" '
            f'fill="{mau}" stroke="{VIEN}" stroke-width="{N_XA:.1f}" stroke-linejoin="round"/>')

def hang_rao(y, x0=-40, x1=None, cao=58, buoc=92):
    x1 = W + 40 if x1 is None else x1
    g, x = [], x0
    while x < x1:
        g.append(f'<rect x="{x:.0f}" y="{y-cao:.0f}" width="{14}" height="{cao}" rx="5" '
                 f'fill="{THAN}" stroke="{VIEN}" stroke-width="{N_NHO:.1f}"/>')
        x += buoc
    for k in (.34, .68):
        g.append(f'<rect x="{x0:.0f}" y="{y-cao*(1-k)-9:.0f}" width="{x1-x0:.0f}" height="11" '
                 f'fill="{THAN}" stroke="{VIEN}" stroke-width="{N_NHO:.1f}"/>')
    return ''.join(g)

def rai_co(y_tren, y_duoi, n=26, seed=3, mau=CO_TOI):
    """Rai tum co theo chieu sau: cang xuong cang to."""
    random.seed(seed)
    g = []
    for i in range(n):
        t = (i + .5) / n
        y = y_tren + (y_duoi - y_tren) * (t ** .74)
        c = .55 + 1.75 * t
        x = random.randint(-30, W + 30)
        if abs(x - W*.5) < 60 + 190*t:      # chua loi mon o giua
            x += int((200 + 240*t) * (1 if x > W*.5 else -1))
        g.append((y, bui_co(x, y, c, mau)))
    return ''.join(s for _, s in sorted(g))

def tan_goc(ben='trai', y=None, c=1.0, tan=TAN, toi=TAN_TOI):
    """Cum la che mot goc duoi khung — khong co than, khong bi lung lang."""
    y = (H - 150) if y is None else y
    x = -40 if ben == 'trai' else W + 40
    k = 1 if ben == 'trai' else -1
    r = 150 * c
    g = []
    for dx, dy, kr, mau in ((0, 0, 1.0, toi), (.82, -.46, .86, tan),
                            (1.48, .18, .74, toi), (.46, .62, .78, tan)):
        g.append(f'<circle cx="{x + k*dx*r:.0f}" cy="{y + dy*r:.0f}" r="{kr*r:.0f}" '
                 f'fill="{mau}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')
    return ''.join(g)

def den_duong(x, y, c=1.0, quay='phai'):
    """Cot den co tay vuon ngang va chup den."""
    k = 1 if quay == 'phai' else -1
    h, w = 230 * c, 15 * c
    v = f'stroke="{VIEN}" stroke-width="{N_XA:.1f}" stroke-linejoin="round"'
    return (f'<rect x="{x-w/2:.0f}" y="{y-h:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'fill="#8E8A7E" {v}/>'
            f'<path d="M{x:.0f},{y-h+6*c:.0f} q{k*62*c:.0f},{-4*c:.0f} {k*70*c:.0f},{34*c:.0f}" '
            f'fill="none" stroke="{VIEN}" stroke-width="{11*c:.1f}" stroke-linecap="round"/>'
            f'<path d="M{x+k*48*c:.0f},{y-h+36*c:.0f} L{x+k*92*c:.0f},{y-h+36*c:.0f} '
            f'L{x+k*80*c:.0f},{y-h+62*c:.0f} L{x+k*60*c:.0f},{y-h+62*c:.0f} Z" '
            f'fill="{MAT_TROI}" {v}/>')

# ---------- GHEP CANH SAN (KHUNG DOC 1080x1920) ----------
# Kho doc: it vat hon nhung TO hon, xep theo CHIEU SAU chu khong dan ngang.
def lang_que(bo=TROI_NGAY):
    g = troi(bo) + may(170, 150, 40) + may(610, 104, 32) + may(940, 196, 36)
    g += mat_troi(830, 150, 58)
    import canh2 as _c2
    g += dai_co()
    g += _c2.kenh_xa(CHAN_TROI - 52, 46)
    g += _c2.vuon_xa(CHAN_TROI + 26, 1.0)
    for x, c in ((300, 150), (760, 166)):
        g += _c2.nha_ton(x, CHAN_TROI + 26, c)
    g += dat()
    g += loi_mon(CHAN_TROI + 96, H + 20)
    g += rai_co(CHAN_TROI + 92, H + 30, 30, 3)
    g += hang_rao(CHAN_TROI + 150, -40, 330, 52, 86)
    g += hang_rao(CHAN_TROI + 150, 750, W + 40, 52, 86)
    g += tan_goc('trai', H - 130, 1.05) + tan_goc('phai', H - 40, 1.18)
    return g

def ven_song(bo=TROI_NGAY):
    """Song o XA, bo dat RONG o truoc cho nhan vat dung theo chieu sau."""
    g = troi(bo) + may(230, 138, 38) + may(880, 110, 32) + mat_troi(790, 142, 52)
    import canh2 as _c2
    g += dai_co(day=30)
    g += _c2.vuon_xa(CHAN_TROI + 30, 0.8)
    for x, c in ((425, 150), (640, 162)):
        g += _c2.nha_ton(x, CHAN_TROI + 30, c)
    g += nuoc(CHAN_TROI + 32, 96)
    y_bo = CHAN_TROI + 128
    g += (f'<rect x="-200" y="{y_bo:.0f}" width="{W+400}" height="26" fill="{CO_TOI}" '
          f'stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>')
    g += dat(y_bo + 26, DAT, '#E6CE9A')
    g += rai_co(y_bo + 60, H + 30, 24, 11, '#9FBF6A')
    for i, (x, r) in enumerate(((150, 44), (880, 56), (470, 38), (980, 34))):
        g += da(x, y_bo + 150 + i * 220, r)
    g += tan_goc('trai', H - 100, 1.00) + tan_goc('phai', H - 20, 1.12)
    return g

def thanh_pho(bo=TROI_NGAY):
    g = troi(bo) + may(260, 126, 34) + may(900, 160, 36) + mat_troi(880, 140, 50)
    for i, (x, c, t) in enumerate(((50, 360, 8), (200, 470, 10), (360, 312, 6),
                                   (530, 530, 12), (700, 384, 8), (860, 488, 11),
                                   (1030, 348, 7))):
        g += nha_pho(x, CHAN_TROI + 18, c, t, TUONG if i % 2 else '#EFEBDC')
    g += nha_mai_vom(640, CHAN_TROI + 18, 210)
    g += dai_co(day=34, mau=KE_GACH, mau_tren=VIA_HE)
    g += dat(CHAN_TROI + 34, VIA_HE, '#F6F1E0', co_gach=True)
    g += loi_mon(CHAN_TROI + 70, H + 20, 150, 620, '#E3DCC4')
    for i, (x, ben) in enumerate(((118, 'phai'), (962, 'trai'),
                                  (58, 'phai'), (1022, 'trai'))):
        g += den_duong(x, CHAN_TROI + 210 + i * 340, 0.72 + i * 0.30, ben)
    return g

def ruong(bo=TROI_NGAY):
    g = troi(bo) + may(330, 128, 36) + may(910, 168, 32) + mat_troi(200, 150, 54)
    import canh2 as _c2
    g += dai_co(day=42)
    g += _c2.vuon_xa(CHAN_TROI + 20, 0.7)
    g += _c2.nha_ton(880, CHAN_TROI + 20, 150)
    g += dat(CHAN_TROI + 42, '#A8D474', '#BFE38C')
    for i in range(9):
        yy = CHAN_TROI + 76 + i * i * 9.0
        if yy > H: break
        g += (f'<rect x="-200" y="{yy:.0f}" width="{W+400}" height="{10+i*3.0:.0f}" '
              f'fill="{BUN}" opacity=".26"/>')
    g += rai_co(CHAN_TROI + 300, H + 30, 13, 21, '#86AE52')
    g += tan_goc('trai', H - 150, 0.96) + tan_goc('phai', H - 50, 1.08)
    return g

CANH = {'lang_que': lang_que, 'ven_song': ven_song, 'thanh_pho': thanh_pho, 'ruong': ruong}

# --- nap them cac boi canh rieng tu canh2.py ---
try:
    import canh2
    CANH.update(canh2.CANH2)
except Exception as _e:
    print('canh2 loi:', _e)

# VUNG DAT DUNG DUOC: (y_tren, y_duoi). Kho doc co vung dat RAT rong.
DAT_DUNG = {
    'lang_que':  (CHAN_TROI + 120, H - 40),
    'ven_song':  (CHAN_TROI + 170, H - 40),
    'thanh_pho': (CHAN_TROI + 80,  H - 40),
    'ruong':     (CHAN_TROI + 90,  H - 40),
}
try:
    DAT_DUNG.update(canh2.DAT_DUNG2)
except Exception:
    pass

def kiem_dat(ten_canh, y_chan, ai=''):
    """Bao loi ngay neu dat nhan vat ra ngoai vung dat. Goi truoc khi ve."""
    tren, duoi = DAT_DUNG[ten_canh]
    if not (tren <= y_chan <= duoi):
        raise ValueError(
            f'{ai or "Nhan vat"} dat o y={y_chan:.0f} trong canh "{ten_canh}" '
            f'— ngoai vung dat ({tren:.0f}..{duoi:.0f}). '
            f'Nho hon {tren:.0f} la dung tren song/tren troi.')
    return y_chan
