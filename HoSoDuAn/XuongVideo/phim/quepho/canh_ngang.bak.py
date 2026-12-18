# -*- coding: utf-8 -*-
"""Boi canh dung bang SAU DAI NGANG, KHONG co luoi san phoi canh.
Chan troi o 56% chieu cao khung. Moi dai la mot nhom SVG rieng de trôi khac toc do."""
import math, random
from bang import *

def _v(net=None):
    return f'stroke="{VIEN}" stroke-width="{net or N_XA:.1f}" stroke-linejoin="round"'

# ---------- DAI 1: TROI ----------
def troi(bo=TROI_NGAY, id='t'):
    a, b, c = bo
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

# ---------- GHEP CANH SAN ----------
def lang_que(bo=TROI_NGAY):
    g = troi(bo) + may(230, 120) + may(620, 86, 30) + may(1420, 140, 34) + mat_troi()
    g += nui()
    g += dai_co()
    for x, c in ((120,150),(300,128),(1330,142),(1510,120)):
        g += cay(x, CHAN_TROI+20, c)
    for x in (470, 1130):
        g += thong(x, CHAN_TROI+20, 128)
    for x, c in ((640,148),(820,162),(990,140)):
        g += nha_tranh(x, CHAN_TROI+20, c)
    g += dat()
    return g

def ven_song(bo=TROI_NGAY):
    """Bo song: song o XA phia sau, bo dat RONG o truoc de nhan vat dung.
       Nha va cay dung o BO BEN KIA, sau song."""
    g = troi(bo) + may(300, 110) + may(1280, 96, 32) + mat_troi(1180, 120)
    g += nui([(260, 326), (560, 268), (900, 308), (1240, 256), (1520, 318)])
    g += dai_co(day=24)                                   # bo ben kia: 504..528
    for x, c in ((150, 108), (1470, 112)):
        g += cay(x, CHAN_TROI + 22, c)
    for x, c in ((680, 104), (860, 112)):
        g += nha_tranh(x, CHAN_TROI + 22, c)
    g += nuoc(CHAN_TROI + 24, 62)                         # song o xa: 528..590
    # bo gan: dai co mong roi den bai dat RONG cho nhan vat dung
    g += (f'<rect x="-200" y="586" width="{W+400}" height="20" fill="{CO_TOI}" '
          f'stroke="{VIEN}" stroke-width="{N_XA:.1f}"/>')
    g += dat(604, DAT, '#DCC08A')                         # bai dat rong: 604..900
    return g

def thanh_pho(bo=TROI_NGAY):
    g = troi(bo) + may(380, 96, 30) + may(1180, 120, 34) + mat_troi(1340, 112, 44)
    for i, (x, c, t) in enumerate(((140,300,6),(290,380,8),(440,250,5),(620,420,9),
                                   (790,320,7),(960,460,10),(1140,280,6),(1310,360,8),
                                   (1480,300,7))):
        g += nha_pho(x, CHAN_TROI+14, c, t, TUONG if i % 2 else '#EDE9D8')
    g += nha_mai_vom(1040, CHAN_TROI+14, 150)
    g += dai_co(day=28, mau=KE_GACH, mau_tren=VIA_HE)
    g += dat(CHAN_TROI+28, VIA_HE, '#F3EDD8', co_gach=True)
    return g

def ruong(bo=TROI_NGAY):
    g = troi(bo) + may(520, 104) + may(1340, 128, 30) + mat_troi(300, 120, 46)
    g += nui([(180,352),(520,300),(1180,292),(1480,340)])
    g += dai_co(day=36)
    for x, c in ((90,120),(1540,126)):
        g += cay(x, CHAN_TROI+14, c)
    g += nha_tranh(1310, CHAN_TROI+14, 120)
    g += dat(CHAN_TROI+36, '#9FC96A', '#B4D97E')
    # luong ruong: cac dai ngang xen ke
    for i in range(7):
        yy = CHAN_TROI + 60 + i*i*6.5
        if yy > H: break
        g += (f'<rect x="-200" y="{yy:.0f}" width="{W+400}" height="{8+i*2.4:.0f}" '
              f'fill="{BUN}" opacity=".30"/>')
    return g

CANH = {'lang_que': lang_que, 'ven_song': ven_song, 'thanh_pho': thanh_pho, 'ruong': ruong}

# VUNG DAT DUNG DUOC cua tung canh: (y_tren, y_duoi).
# Chan nhan vat PHAI nam trong khoang nay — ngoai khoang la dung tren troi/tren song.
DAT_DUNG = {
    'lang_que':  (CHAN_TROI + 70,  H - 20),     # 574 .. 880  co tien canh
    'ven_song':  (620, H - 20),                 # 620 .. 880  bai dat rong truoc song
    'thanh_pho': (CHAN_TROI + 45,  H - 20),     # 549 .. 880  via he
    'ruong':     (CHAN_TROI + 50,  H - 20),     # 554 .. 880  bo ruong
}

def kiem_dat(ten_canh, y_chan, ai=''):
    """Bao loi ngay neu dat nhan vat ra ngoai vung dat. Goi truoc khi ve."""
    tren, duoi = DAT_DUNG[ten_canh]
    if not (tren <= y_chan <= duoi):
        raise ValueError(
            f'{ai or "Nhan vat"} dat o y={y_chan:.0f} trong canh "{ten_canh}" '
            f'— ngoai vung dat ({tren:.0f}..{duoi:.0f}). '
            f'Nho hon {tren:.0f} la dung tren song/tren troi.')
    return y_chan
