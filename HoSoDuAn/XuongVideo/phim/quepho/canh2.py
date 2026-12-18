# -*- coding: utf-8 -*-
"""Boi canh rieng cho tung noi trong phim — thay cho viec dung chung mot canh
dong ang cho moi cau. Dung lai cac ham ve co san trong canh.py."""
import math, random
from bang import *
from canh import (troi, may, mat_troi, nui, dai_co, cay, thong, nha_tranh,
                  nha_pho, nha_mai_vom, nuoc, da, dat, bui_co, loi_mon,
                  hang_rao, rai_co, tan_goc, den_duong, _v, CHAN_TROI)

NET = VIEN


# ---------------------------------------------------------------- mien Tay
def dua(x, y, c=260, nghieng=0):
    """Cay dua: than cong, tau la toa xuong. Dau hieu nhan ra mien Tay."""
    ng = math.radians(nghieng)
    dx = math.sin(ng) * c * 0.22
    g = (f'<path d="M{x-11:.0f},{y:.0f} q{dx*0.5-4:.0f},{-c*0.55:.0f} '
         f'{dx:.0f},{-c:.0f} l22,0 q{-dx*0.5+8:.0f},{c*0.45:.0f} '
         f'{-dx+11:.0f},{c:.0f} Z" fill="#8B6F4A" stroke="{NET}" '
         f'stroke-width="{N_XA:.1f}" stroke-linejoin="round"/>')
    tx, ty = x + dx, y - c
    for a in (-78, -42, -8, 26, 62, 98):
        ex = tx + math.cos(math.radians(a)) * c * 0.56
        ey = ty + math.sin(math.radians(a)) * c * 0.30
        g += (f'<path d="M{tx:.0f},{ty:.0f} Q{(tx+ex)/2:.0f},{ty-c*0.16:.0f} '
              f'{ex:.0f},{ey:.0f} Q{(tx+ex)/2:.0f},{ty+c*0.04:.0f} {tx:.0f},{ty:.0f} Z" '
              f'fill="#3E8C3A" stroke="{NET}" stroke-width="{N_NHO*1.6:.1f}" '
              f'stroke-linejoin="round"/>')
    for i in range(3):
        g += (f'<circle cx="{tx + (i-1)*15:.0f}" cy="{ty + 20:.0f}" r="11" '
              f'fill="#6E8F3A" stroke="{NET}" stroke-width="{N_NHO*1.4:.1f}"/>')
    return g


def chuoi(x, y, c=180):
    """Bui chuoi: than mem, tau la to toa ra."""
    g = (f'<rect x="{x-10:.0f}" y="{y-c:.0f}" width="20" height="{c:.0f}" '
         f'fill="#6E8F4A" stroke="{NET}" stroke-width="{N_XA:.1f}"/>')
    for a in (-66, -30, 0, 30, 66):
        dx = math.sin(math.radians(a)) * c * 0.62
        dy = -math.cos(math.radians(a)) * c * 0.32
        g += (f'<path d="M{x:.0f},{y-c:.0f} q{dx*0.5:.0f},{dy*1.5:.0f} {dx:.0f},{dy:.0f} '
              f'q{-dx*0.4:.0f},{-dy*0.2:.0f} {-dx:.0f},{-dy*0.1:.0f} Z" fill="#4E9B36" '
              f'stroke="{NET}" stroke-width="{N_NHO*1.5:.1f}" stroke-linejoin="round"/>')
    return g


def nha_ton(x, y, c=160):
    """Nha mai ton thap mien Tay: mai xanh re quat, tuong vang, cua go."""
    w = c * 1.5
    g = (f'<path d="M{x-w/2-16:.0f},{y-c*0.52:.0f} L{x:.0f},{y-c:.0f} '
         f'L{x+w/2+16:.0f},{y-c*0.52:.0f} Z" fill="#5E8C86" stroke="{NET}" '
         f'stroke-width="{N_XA:.1f}" stroke-linejoin="round"/>')
    for i in range(5):
        px = x - w/2 + i * w/4
        g += (f'<line x1="{px:.0f}" y1="{y-c*0.52:.0f}" '
              f'x2="{x*0.35+px*0.65:.0f}" y2="{y-c*0.86:.0f}" stroke="#4A7570" '
              f'stroke-width="3"/>')
    g += (f'<rect x="{x-w/2:.0f}" y="{y-c*0.52:.0f}" width="{w:.0f}" '
          f'height="{c*0.52:.0f}" fill="#EFE2BE" stroke="{NET}" '
          f'stroke-width="{N_XA:.1f}"/>')
    g += (f'<rect x="{x-c*0.14:.0f}" y="{y-c*0.34:.0f}" width="{c*0.28:.0f}" '
          f'height="{c*0.34:.0f}" rx="3" fill="#8B5F39" stroke="{NET}" '
          f'stroke-width="{N_XA:.1f}"/>')
    return g


def vuon_xa(y, dac=1.0):
    """Dai cay xanh o duong chan troi thay cho day nui — mien Tay khong co nui."""
    g = ''
    random.seed(77)
    n = int(11 * dac)
    for i in range(n):
        x = -60 + i * (W + 120) / max(1, n - 1)
        c = random.randint(130, 220)
        if i % 3 == 0:
            g += dua(x, y, c + 60, random.randint(-16, 16))
        elif i % 3 == 1:
            g += chuoi(x, y, c)
        else:
            g += cay(x, y, c)
    return g


def kenh_xa(y, day=64):
    """Kenh nho chay ngang o xa, co luc binh troi."""
    g = (f'<rect x="-200" y="{y:.0f}" width="{W+400}" height="{day:.0f}" '
         f'fill="#6FA8C4" stroke="{NET}" stroke-width="{N_XA:.1f}"/>')
    random.seed(91)
    for i in range(12):
        bx = random.randint(-20, W + 20)
        g += (f'<ellipse cx="{bx}" cy="{y + random.randint(10, day-10)}" '
              f'rx="{random.randint(14,30)}" ry="{random.randint(6,11)}" '
              f'fill="#4E9B36" stroke="{NET}" stroke-width="{N_NHO*1.3:.1f}"/>')
    return g



def _hcn(x, y, w, h, mau, net=N_CHINH, r=0, mo=None):
    o = f' opacity="{mo}"' if mo else ''
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'rx="{r:.0f}" fill="{mau}" stroke="{NET}" stroke-width="{net:.1f}"{o}/>')


# ---------------------------------------------------------------- trong nha
def _nen_tuong(mau_tuong='#F0E9D8', mau_san='#D5C4A4', y_san=None):
    """Phong trong nha: tuong tren, san duoi, chan tuong."""
    ys = y_san if y_san else H * 0.52
    g = (f'<rect x="0" y="0" width="{W}" height="{ys:.0f}" fill="{mau_tuong}"/>'
         f'<rect x="0" y="{ys:.0f}" width="{W}" height="{H-ys:.0f}" fill="{mau_san}"/>'
         f'<rect x="0" y="{ys-18:.0f}" width="{W}" height="18" fill="{hex_toi(mau_san)}"/>')
    return g


def chuong_bo(bo=TROI_NGAY):
    """Chuong bo TRONG: cot go, rom nen, mang an can, dinh treo tren cot."""
    ys = H * 0.50
    g = _nen_tuong('#D7C8A6', '#C6B48C', ys)
    # vach go doc
    for i in range(9):
        x = i * (W / 8.0)
        g += _hcn(x - 16, ys - 300, 32, 300, '#9A7549', N_XA)
    # xa ngang
    g += _hcn(-20, ys - 316, W + 40, 34, '#8B5F39', N_CHINH)
    # cua chuong sang o giua
    g += _hcn(W * 0.36, ys - 266, W * 0.28, 266, '#DCCBA4', N_XA)
    # dinh treo thung tren cot (chi tiet khep vong voi canh cuoi)
    g += (f'<circle cx="{W*0.80:.0f}" cy="{ys-230:.0f}" r="9" fill="{NET}"/>')
    # mang an chay dai suot chuong + hang rao go ngan o giua
    g += (f'<path d="M{-20:.0f},{H*0.64:.0f} L{W+20:.0f},{H*0.64:.0f} '
          f'L{W+40:.0f},{H*0.72:.0f} L{-40:.0f},{H*0.72:.0f} Z" fill="#8B5F39" '
          f'stroke="{NET}" stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    g += (f'<path d="M{-30:.0f},{H*0.655:.0f} L{W+30:.0f},{H*0.655:.0f} '
          f'L{W+34:.0f},{H*0.675:.0f} L{-34:.0f},{H*0.675:.0f} Z" '
          f'fill="#D8BD7E" opacity=".9"/>')
    for i in range(6):                     # hang rao go ngan chuong
        hx = W * 0.06 + i * W * 0.18
        g += (f'<rect x="{hx:.0f}" y="{H*0.56:.0f}" width="16" '
              f'height="{H*0.14:.0f}" fill="#A07A4C" stroke="{NET}" '
              f'stroke-width="{N_XA:.1f}"/>')
    for yy in (H * 0.585, H * 0.645):
        g += (f'<rect x="{W*0.04:.0f}" y="{yy:.0f}" width="{W*0.92:.0f}" '
              f'height="13" fill="#B08C5C" stroke="{NET}" '
              f'stroke-width="{N_XA:.1f}"/>')
    # thung treo tren dinh (vat khep vong cuoi phim)
    g += (f'<line x1="{W*0.80:.0f}" y1="{ys-230:.0f}" x2="{W*0.80:.0f}" '
          f'y2="{ys-150:.0f}" stroke="#A98B5E" stroke-width="5"/>'
          f'<path d="M{W*0.80-34:.0f},{ys-150:.0f} l68,0 l-10,66 l-48,0 Z" '
          f'fill="#9C6B46" stroke="{NET}" stroke-width="{N_CHINH:.1f}" '
          f'stroke-linejoin="round"/>')
    # dong rom lon goc trai + xo nuoc + bao cam
    g += (f'<path d="M{W*0.02:.0f},{H-20:.0f} q{W*0.10:.0f},{-H*0.20:.0f} '
          f'{W*0.24:.0f},{-H*0.02:.0f} Z" fill="#E0C579" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    for i in range(16):
        bx = W*0.04 + i*W*0.013; by = H-40-i*6
        g += (f'<line x1="{bx:.0f}" y1="{by:.0f}" x2="{bx+34:.0f}" y2="{by-12:.0f}" '
              f'stroke="#C8A851" stroke-width="4" stroke-linecap="round"/>')
    g += (f'<path d="M{W*0.62:.0f},{H*0.80:.0f} l{W*0.10:.0f},0 '
          f'l{-W*0.014:.0f},{H*0.08:.0f} l{-W*0.072:.0f},0 Z" fill="#4A7570" '
          f'stroke="{NET}" stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    g += (f'<path d="M{W*0.625:.0f},{H*0.80:.0f} q{W*0.045:.0f},{-H*0.035:.0f} '
          f'{W*0.09:.0f},0" fill="none" stroke="{NET}" stroke-width="{N_XA:.1f}"/>')
    for i in range(3):
        g += (f'<path d="M{W*(0.80+i*0.055):.0f},{H*0.84:.0f} '
              f'l{W*0.05:.0f},0 l{-W*0.008:.0f},{H*0.07:.0f} '
              f'l{-W*0.034:.0f},0 Z" fill="#CBB98E" stroke="{NET}" '
              f'stroke-width="{N_XA:.1f}" stroke-linejoin="round"/>')
    # rom rai nen
    random.seed(7)
    for i in range(70):
        x = random.randint(-20, W + 20); y = random.randint(int(ys) + 10, H)
        a = random.randint(-40, 40)
        g += (f'<line x1="{x}" y1="{y}" x2="{x+random.randint(26,54)}" y2="{y+a//6}" '
              f'stroke="#D8BD7E" stroke-width="{random.uniform(3,6):.1f}" '
              f'stroke-linecap="round"/>')
    return g


def lop_hoc(bo=TROI_NGAY):
    """Lop hoc que: bang den lon, ban go, cua so sang."""
    ys = H * 0.54
    g = _nen_tuong('#E6ECE4', '#CDC3AE', ys)
    g += _hcn(W * 0.08, H * 0.14, W * 0.58, H * 0.26, '#2C3A33', N_CHINH, 8)
    g += _hcn(W * 0.08, H * 0.40, W * 0.58, 20, '#8B5F39', N_XA)
    for i, l in enumerate((0.74, 0.52, 0.64, 0.38)):     # chu phan tren bang
        g += (f'<line x1="{W*0.12:.0f}" y1="{H*(0.19+i*0.047):.0f}" '
              f'x2="{W*(0.12+0.50*l):.0f}" y2="{H*(0.19+i*0.047):.0f}" '
              f'stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" '
              f'opacity=".86"/>')
    g += (f'<circle cx="{W*0.14:.0f}" cy="{H*0.385:.0f}" r="9" fill="#F3EFE2"/>')
    for i in range(2):                      # cua so nhin ra vuon dua
        wx, wy = W * 0.74, H * (0.16 + i * 0.18)
        g += _hcn(wx, wy, W * 0.18, H * 0.13, '#BBDDEA', N_CHINH, 6)
        g += (f'<rect x="{wx:.0f}" y="{wy + H*0.085:.0f}" width="{W*0.18:.0f}" '
              f'height="{H*0.045:.0f}" fill="#6FAE4E"/>')
        g += dua(wx + W * 0.09, wy + H * 0.115, 120, 8)
        g += (f'<rect x="{wx:.0f}" y="{wy:.0f}" width="{W*0.18:.0f}" '
              f'height="{H*0.13:.0f}" rx="6" fill="none" stroke="{NET}" '
              f'stroke-width="{N_CHINH:.1f}"/>'
              f'<line x1="{wx + W*0.09:.0f}" y1="{wy:.0f}" '
              f'x2="{wx + W*0.09:.0f}" y2="{wy + H*0.13:.0f}" stroke="{NET}" '
              f'stroke-width="{N_XA:.1f}"/>')
    # ban hoc hai hang
    for i, (bx, by, bw) in enumerate(((W*0.06, H*0.70, W*0.38), (W*0.56, H*0.70, W*0.38),
                                      (W*0.10, H*0.86, W*0.36), (W*0.58, H*0.86, W*0.36))):
        g += _hcn(bx, by, bw, 34, '#B9854A', N_CHINH, 5)
        g += _hcn(bx + 14, by + 34, 18, 90, '#9A6E3C', N_XA)
        g += _hcn(bx + bw - 32, by + 34, 18, 90, '#9A6E3C', N_XA)
        g += _hcn(bx + 10, by - 44, bw - 20, 20, '#A5763F', N_XA, 4)   # ghe bang
        g += _hcn(bx + bw*0.60, by - 26, bw*0.26, 26, '#C14A33', N_XA, 5)  # cap
    return g


def kho_hang(bo=TROI_NGAY):
    """Trong kho: tuong ton, ke sat cao, thung carton, den tran."""
    ys = H * 0.50
    g = _nen_tuong('#D8DCDE', '#9EA4A8', ys)
    for i in range(14):                     # song ton tren tuong
        g += (f'<line x1="{i*W/13:.0f}" y1="0" x2="{i*W/13:.0f}" y2="{ys:.0f}" '
              f'stroke="#BFC5C8" stroke-width="7"/>')
    for i in range(3):                      # den tran
        g += _hcn(W * (0.14 + i * 0.30), 40, W * 0.16, 22, '#FDF3C8', N_XA, 6)
    # hai ke hang hai ben
    for bx in (W * 0.02, W * 0.70):
        g += _hcn(bx, ys - 330, W * 0.28, 330, '#8A9299', N_CHINH, 4)
        for r in range(3):
            g += _hcn(bx, ys - 330 + r * 110, W * 0.28, 16, '#6E767C', N_XA)
            for c in range(2):
                g += _hcn(bx + 18 + c * W * 0.13, ys - 330 + r * 110 + 22,
                          W * 0.11, 78, '#C79A63', N_XA, 4)
    return g


def cong_truong(bo=TROI_NGAY):
    """Cong truong: nha xay do, gian giao va luoi xanh."""
    g = troi(bo) + may(260, 120, 34) + mat_troi(900, 136, 48)
    g += _hcn(W * 0.10, CHAN_TROI - 430, W * 0.80, CHAN_TROI - 60 + 430, '#CFC9B8', N_CHINH)
    for r in range(6):                      # cua so trong chua lap
        for c in range(4):
            g += _hcn(W * 0.16 + c * W * 0.18, CHAN_TROI - 400 + r * 110,
                      W * 0.12, 74, '#6E7A80', N_XA)
    # gian giao: cot doc + thanh ngang
    for i in range(5):
        x = W * 0.06 + i * W * 0.22
        g += (f'<line x1="{x:.0f}" y1="{CHAN_TROI-440:.0f}" x2="{x:.0f}" y2="{H:.0f}" '
              f'stroke="#9AA3AA" stroke-width="13" stroke-linecap="round"/>')
    for r in range(5):
        y = CHAN_TROI - 400 + r * 150
        g += (f'<line x1="{W*0.02:.0f}" y1="{y:.0f}" x2="{W*0.98:.0f}" y2="{y:.0f}" '
              f'stroke="#9AA3AA" stroke-width="11" stroke-linecap="round"/>')
        g += (f'<rect x="{W*0.02:.0f}" y="{y:.0f}" width="{W*0.96:.0f}" height="150" '
              f'fill="#6FBF73" opacity=".16"/>')
    g += dat(H * 0.80, '#B6AC97', '#C6BCA6')
    # dong cat + dong gach + xe rua o san
    g += (f'<path d="M{W*0.04:.0f},{H*0.95:.0f} q{W*0.12:.0f},{-H*0.13:.0f} '
          f'{W*0.26:.0f},0 Z" fill="#D9C79A" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    for r_ in range(4):
        for c_ in range(5 - r_):
            g += _hcn(W*0.60 + c_*46 + r_*23, H*0.95 - r_*26, 44, 24,
                      '#B5533A', N_XA, 2)
    g += (f'<circle cx="{W*0.46:.0f}" cy="{H*0.93:.0f}" r="26" fill="#3A3A3A" '
          f'stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>'
          f'<path d="M{W*0.42:.0f},{H*0.86:.0f} l{W*0.14:.0f},0 '
          f'l{-W*0.02:.0f},{H*0.05:.0f} l{-W*0.10:.0f},0 Z" fill="#4C78A8" '
          f'stroke="{NET}" stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>'
          f'<line x1="{W*0.55:.0f}" y1="{H*0.86:.0f}" x2="{W*0.62:.0f}" '
          f'y2="{H*0.90:.0f}" stroke="#8A9299" stroke-width="8" '
          f'stroke-linecap="round"/>')
    # CAN CAU THAP: thu nhin mot cai la biet ngay day la cong truong
    cx, cy = W * 0.86, CHAN_TROI - 330
    g += (f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{cx:.0f}" y2="{CHAN_TROI-60:.0f}" '
          f'stroke="#E0A32E" stroke-width="18" stroke-linecap="round"/>')
    for i in range(4):                         # gian thap: cheo qua cheo lai
        yy = cy + i * 100
        g += (f'<path d="M{cx-9:.0f},{yy:.0f} l18,52 m0,-52 l-18,52" '
              f'fill="none" stroke="#E0A32E" stroke-width="5" opacity="0.9"/>')
    g += (f'<line x1="{W*0.24:.0f}" y1="{cy-26:.0f}" x2="{W*0.93:.0f}" '
          f'y2="{cy-26:.0f}" stroke="#E0A32E" stroke-width="15" '
          f'stroke-linecap="round"/>'                      # can ngang
          f'<path d="M{cx:.0f},{cy-26:.0f} l{-W*0.14:.0f},{-120:.0f} '
          f'l{W*0.11:.0f},0" fill="none" stroke="#E0A32E" stroke-width="7"/>'
          f'<line x1="{W*0.34:.0f}" y1="{cy-20:.0f}" x2="{W*0.34:.0f}" '
          f'y2="{cy+210:.0f}" stroke="#55595C" stroke-width="5"/>'   # day cap
          f'<rect x="{W*0.30:.0f}" y="{cy+210:.0f}" width="{W*0.08:.0f}" '
          f'height="52" rx="6" fill="#8A6B3C" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}"/>')                          # kien hang treo
    # tang tren cung XAY DO: lo gach, chua trat
    for c_ in range(9):
        for r_ in range(3):
            g += _hcn(W*0.12 + c_*W*0.085 + (W*0.042 if r_ % 2 else 0),
                      CHAN_TROI - 470 + r_*30, W*0.078, 26, '#A8583E', N_XA, 2)
    return g


def phong_tro(bo=TROI_NGAY):
    """Trong phong tro chat: tuong lo, mot bong den, chieu, day phoi."""
    ys = H * 0.56
    g = _nen_tuong('#CFC6B4', '#A89377', ys)
    g += _hcn(W * 0.64, H * 0.30, W * 0.26, H * 0.16, '#8EA8B4', N_CHINH, 4)   # cua so
    g += (f'<line x1="{W*0.77:.0f}" y1="{H*0.30:.0f}" x2="{W*0.77:.0f}" '
          f'y2="{H*0.46:.0f}" stroke="{NET}" stroke-width="{N_XA:.1f}"/>')
    g += (f'<line x1="{W*0.50:.0f}" y1="0" x2="{W*0.50:.0f}" y2="90" '
          f'stroke="{NET}" stroke-width="5"/>'
          f'<circle cx="{W*0.50:.0f}" cy="112" r="34" fill="#FBEFA8" '
          f'stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>')
    # day phoi
    g += (f'<path d="M0,{H*0.26:.0f} Q{W/2:.0f},{H*0.31:.0f} {W:.0f},{H*0.26:.0f}" '
          f'fill="none" stroke="{NET}" stroke-width="4"/>')
    for i, m in enumerate(('#C86A5A', '#5A7EA8', '#D9CFC0')):
        g += _hcn(W * (0.14 + i * 0.24), H * 0.275, W * 0.14, H * 0.11, m, N_XA, 4)
    # chieu trai san + do dac cua phong tro chat
    g += (f'<path d="M{W*0.04:.0f},{H*0.80:.0f} L{W*0.70:.0f},{H*0.80:.0f} '
          f'L{W*0.82:.0f},{H*0.96:.0f} L{-W*0.04:.0f},{H*0.96:.0f} Z" '
          f'fill="#C9B98F" stroke="{NET}" stroke-width="{N_CHINH:.1f}" '
          f'stroke-linejoin="round"/>')
    for i in range(6):
        g += (f'<line x1="{W*(0.06+i*0.11):.0f}" y1="{H*0.80:.0f}" '
              f'x2="{W*(0.03+i*0.13):.0f}" y2="{H*0.96:.0f}" stroke="#B5A478" '
              f'stroke-width="4"/>')
    g += _hcn(W * 0.74, H * 0.60, W * 0.20, H * 0.14, '#7A6A52', N_CHINH, 6)   # vali
    g += (f'<path d="M{W*0.80:.0f},{H*0.60:.0f} q{W*0.04:.0f},{-H*0.03:.0f} '
          f'{W*0.08:.0f},0" fill="none" stroke="{NET}" stroke-width="{N_XA:.1f}"/>')
    g += (f'<circle cx="{W*0.12:.0f}" cy="{H*0.70:.0f}" r="{W*0.052:.0f}" '
          f'fill="#C9CED3" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>'
          f'<rect x="{W*0.105:.0f}" y="{H*0.70:.0f}" width="{W*0.03:.0f}" '
          f'height="{H*0.07:.0f}" fill="#9AA3AA" stroke="{NET}" '
          f'stroke-width="{N_XA:.1f}"/>')                                      # quat
    return g


def quan_hanh(bo=TROI_NGAY):
    """Quan tap hoa dau lang: mai ton, ke hang hai ben, duong lang phia sau."""
    g = troi(bo) + may(200, 130, 34) + mat_troi(870, 140, 50)
    g += dai_co(day=34)
    g += vuon_xa(CHAN_TROI + 24, 0.9)
    g += dat(CHAN_TROI + 34, '#CDBE97', '#DCCDA6')
    # nen quan: san xi mang
    g += _hcn(-20, H * 0.62, W + 40, H * 0.40, '#C2BBAA', N_XA)
    # mai ton nghieng
    g += (f'<path d="M{W*0.02:.0f},{H*0.13:.0f} L{W*0.98:.0f},{H*0.09:.0f} '
          f'L{W*0.98:.0f},{H*0.135:.0f} L{W*0.02:.0f},{H*0.175:.0f} Z" '
          f'fill="#9AA3AA" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>')
    # hai cot chong mai
    for x in (W * 0.05, W * 0.90):
        g += _hcn(x, H * 0.13, 26, H * 0.53, '#B9854A', N_CHINH)
    # ke hang hai ben, co hang lat vat
    random.seed(5)
    for bx in (W * 0.02, W * 0.74):
        g += _hcn(bx, H * 0.40, W * 0.24, H * 0.24, '#C7B89A', N_CHINH, 4)
        for r in range(3):
            g += _hcn(bx, H * 0.40 + r * H * 0.08, W * 0.24, 12, '#A08B63', N_NHO * 1.6)
            for c in range(3):
                g += _hcn(bx + 12 + c * W * 0.074, H * 0.40 + r * H * 0.08 + 16,
                          W * 0.06, H * 0.055,
                          random.choice(['#E8503A', '#F2A03D', '#7E8B52', '#2C638B']),
                          N_NHO * 1.6, 3)
    return g


def _mot_ao(y0, y1, x0t, x1t, x0d, x1d, nuoc, mat, song=0.0, chet=False, sd=0):
    """MOT CAI AO nhin cheo: hinh thang (xa hep, gan rong), bo dat dap quanh,
       coc tre cang luoi, mat nuoc co song. Dung chung cho ao tot va ao chet."""
    import random
    r = random.Random(300 + sd)
    g = ''
    BO = 34
    # --- bo dat dap quanh ao (vanh ngoai) ---
    g += (f'<path d="M{x0t-BO:.0f},{y0-BO*0.5:.0f} L{x1t+BO:.0f},{y0-BO*0.5:.0f} '
          f'L{x1d+BO*1.8:.0f},{y1+BO:.0f} L{x0d-BO*1.8:.0f},{y1+BO:.0f} Z" '
          f'fill="#9C8456" stroke="{NET}" stroke-width="{N_CHINH:.1f}" '
          f'stroke-linejoin="round"/>')
    g += (f'<path d="M{x0t-BO:.0f},{y0-BO*0.5:.0f} L{x1t+BO:.0f},{y0-BO*0.5:.0f} '
          f'L{x1t+BO:.0f},{y0-BO*0.5+10:.0f} L{x0t-BO:.0f},{y0-BO*0.5+10:.0f} Z" '
          f'fill="#B49A6A"/>')
    # --- long ao ---
    g += (f'<path d="M{x0t:.0f},{y0:.0f} L{x1t:.0f},{y0:.0f} L{x1d:.0f},{y1:.0f} '
          f'L{x0d:.0f},{y1:.0f} Z" fill="{nuoc}" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    # --- song nuoc: cac duong cong theo chieu sau ---
    n_s = 7
    for i in range(n_s):
        t = (i + 1) / (n_s + 1.0)
        yy = y0 + (y1 - y0) * t
        xa = x0t + (x0d - x0t) * t
        xb = x1t + (x1d - x1t) * t
        bien = 5 + t * 16
        g += (f'<path d="M{xa+10:.0f},{yy:.0f} Q{(xa+xb)/2:.0f},{yy-bien:.0f} '
              f'{xb-10:.0f},{yy:.0f}" fill="none" stroke="{mat}" '
              f'stroke-width="{2.5 + t*3:.1f}" opacity=".55"/>')
    # --- vet sang truot tren mat nuoc ---
    g += (f'<path d="M{x0t:.0f},{y0:.0f} L{(x0t+x1t)/2:.0f},{y0:.0f} '
          f'L{(x0d+x1d)/2 + 80:.0f},{y1:.0f} L{x0d:.0f},{y1:.0f} Z" '
          f'fill="{mat}" opacity=".22"/>')
    # --- coc tre cam quanh bo, cang luoi ---
    n_c = 9
    dinh = []
    for i in range(n_c):
        t = i / (n_c - 1.0)
        cx = x0d + (x1d - x0d) * t
        cy = y1 + 8
        cao = 70
        g += (f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{cx:.0f}" y2="{cy-cao:.0f}" '
              f'stroke="#9A7549" stroke-width="7" stroke-linecap="round"/>')
        dinh.append((cx, cy - cao))
    for i in range(n_c - 1):
        g += (f'<line x1="{dinh[i][0]:.0f}" y1="{dinh[i][1]:.0f}" '
              f'x2="{dinh[i+1][0]:.0f}" y2="{dinh[i+1][1]:.0f}" stroke="#7E8B52" '
              f'stroke-width="4"/>')
        g += (f'<line x1="{dinh[i][0]:.0f}" y1="{dinh[i][1]+26:.0f}" '
              f'x2="{dinh[i+1][0]:.0f}" y2="{dinh[i+1][1]+26:.0f}" stroke="#7E8B52" '
              f'stroke-width="3" opacity=".8"/>')
    return g


def _guong_quat(x, y, c=1.0, chay=True):
    """Guong quat nuoc that: moto dat tren phao, truc dai, cac BANH GUONG
       hinh tron co canh, nua chim nua noi, tung bot trang khi chay."""
    import math as _m
    g = ''
    L = 190 * c
    doc = 0.085                      # do doc cua truc theo chieu sau
    # phao do + moto
    g += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{44*c:.0f}" ry="{15*c:.0f}" '
          f'fill="#C8CED2" stroke="{NET}" stroke-width="{N_XA:.1f}"/>')
    g += (f'<rect x="{x-28*c:.0f}" y="{y-56*c:.0f}" width="{56*c:.0f}" '
          f'height="{46*c:.0f}" rx="7" fill="#3F6B36" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}"/>')
    g += (f'<rect x="{x-14*c:.0f}" y="{y-66*c:.0f}" width="{28*c:.0f}" '
          f'height="{12*c:.0f}" rx="4" fill="#2C3A33" stroke="{NET}" '
          f'stroke-width="{N_XA:.1f}"/>')
    # truc
    g += (f'<line x1="{x+22*c:.0f}" y1="{y-34*c:.0f}" x2="{x+L:.0f}" '
          f'y2="{y-34*c + L*doc:.0f}" stroke="#8A9299" stroke-width="{8*c:.0f}" '
          f'stroke-linecap="round"/>')
    # bon banh guong
    for i in range(4):
        t = 0.30 + i * 0.23
        gx = x + L * t
        gy = y - 34 * c + L * t * doc
        r_ = 30 * c
        g += (f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{r_*0.42:.0f}" '
              f'ry="{r_:.0f}" fill="#E4E8EA" stroke="{NET}" '
              f'stroke-width="{N_CHINH:.1f}"/>')
        for a in range(0, 360, 45):          # canh guong
            g += (f'<line x1="{gx:.0f}" y1="{gy:.0f}" '
                  f'x2="{gx + _m.cos(_m.radians(a))*r_*0.42:.0f}" '
                  f'y2="{gy + _m.sin(_m.radians(a))*r_:.0f}" stroke="#9AA3AA" '
                  f'stroke-width="{3.2*c:.0f}"/>')
        g += (f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{r_*0.14:.0f}" '
              f'ry="{r_*0.14:.0f}" fill="#7C848C" stroke="{NET}" '
              f'stroke-width="{N_NHO*1.4:.1f}"/>')
        if chay:
            # bot trang tung ra sau banh guong
            for j in range(5):
                bx = gx + (j - 2) * 15 * c
                by = gy + r_ * 0.86 + abs(j - 2) * 5 * c
                g += (f'<circle cx="{bx:.0f}" cy="{by:.0f}" '
                      f'r="{(11 - abs(j-2)*2)*c:.0f}" fill="#FFFFFF" '
                      f'opacity=".80"/>')
            g += (f'<ellipse cx="{gx:.0f}" cy="{gy + r_*1.05:.0f}" '
                  f'rx="{r_*1.5:.0f}" ry="{r_*0.34:.0f}" fill="none" '
                  f'stroke="#DCEEF6" stroke-width="{3.4*c:.0f}" opacity=".8"/>')
    return g


def _chong_canh(x, y, c=1.0):
    """Chong canh ao: bon coc tre, san van, mai la."""
    w, h_ = 150 * c, 120 * c
    g = ''
    for dx_ in (-w/2, w/2):
        g += (f'<line x1="{x+dx_:.0f}" y1="{y:.0f}" x2="{x+dx_:.0f}" '
              f'y2="{y-h_:.0f}" stroke="#9A7549" stroke-width="{9*c:.0f}"/>')
    g += (f'<rect x="{x-w/2-8:.0f}" y="{y-h_-14*c:.0f}" width="{w+16:.0f}" '
          f'height="{14*c:.0f}" fill="#B9854A" stroke="{NET}" '
          f'stroke-width="{N_XA:.1f}"/>')
    g += (f'<path d="M{x-w/2-24:.0f},{y-h_-14*c:.0f} L{x:.0f},{y-h_-74*c:.0f} '
          f'L{x+w/2+24:.0f},{y-h_-14*c:.0f} Z" fill="{TRANH}" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    return g


def _cau_van(x0, y0, x1, y1, rong=56):
    """Cau van go chay tu bo ra giua ao."""
    g = (f'<path d="M{x0-rong/2:.0f},{y0:.0f} L{x0+rong/2:.0f},{y0:.0f} '
         f'L{x1+rong*0.34:.0f},{y1:.0f} L{x1-rong*0.34:.0f},{y1:.0f} Z" '
         f'fill="#B9854A" stroke="{NET}" stroke-width="{N_CHINH:.1f}" '
         f'stroke-linejoin="round"/>')
    for i in range(7):
        t = i / 6.0
        xa = (x0 - rong/2) + ((x1 - rong*0.34) - (x0 - rong/2)) * t
        xb = (x0 + rong/2) + ((x1 + rong*0.34) - (x0 + rong/2)) * t
        yy = y0 + (y1 - y0) * t
        g += (f'<line x1="{xa:.0f}" y1="{yy:.0f}" x2="{xb:.0f}" y2="{yy:.0f}" '
              f'stroke="#9A6E3C" stroke-width="3"/>')
    return g


def ao_tom(bo=TROI_NGAY):
    """Ao tom DANG TOT: hai ao hinh thang, bo dat dap, coc tre cang luoi,
       guong quat nuoc chay tung bot, chong canh, cau van ra giua ao."""
    g = troi(bo) + may(240, 124, 36) + mat_troi(840, 140, 52)
    g += dai_co(day=28)
    g += vuon_xa(CHAN_TROI + 26, 0.7)
    g += dat(CHAN_TROI + 30, '#A8904F', '#BBA164')
    yA0, yA1 = CHAN_TROI + 110, CHAN_TROI + 330
    g += _mot_ao(yA0, yA1, 210, 880, 60, 1030, '#2F86B8', '#7FC6E6', sd=1)
    g += _chong_canh(905, yA0 + 16, 0.74)
    yB0, yB1 = CHAN_TROI + 420, CHAN_TROI + 700
    g += _mot_ao(yB0, yB1, 90, 1010, -60, 1140, '#2F86B8', '#7FC6E6', sd=2)
    g += _guong_quat(165, yB1 - 30, 0.9)
    g += _guong_quat(690, yB0 + 70, 0.66)
    g += _cau_van(560, yB1 + 14, 520, yB0 + 50, 60)
    # BO DAT rong o duoi — cho nguoi dung, de thay ro la dung tren bo
    g += dat(yB1 + 10, '#9C8447', '#AE965C')
    g += _bo_ao(yB1 + 10)
    return g


def _bo_ao(y0, chet=False):
    """Do dac tren bo ao: coc tre, thung, luoi — cho ro day la BO khong phai nuoc."""
    import random
    r = random.Random(7 if not chet else 11)
    g = ''
    for i in range(9):                      # hang coc tre chay ngang bo
        x = 40 + i * 128 + r.randint(-16, 16)
        yc = y0 + 34 + r.randint(0, 18)
        g += (f'<line x1="{x}" y1="{yc}" x2="{x+r.randint(-6,6)}" y2="{yc-72}" '
              f'stroke="#8A6E3C" stroke-width="11" stroke-linecap="round"/>')
    g += (f'<path d="M40,{y0+8} Q540,{y0-6} 1040,{y0+8}" fill="none" '
          f'stroke="#6E5A32" stroke-width="7" stroke-dasharray="26 18"/>')
    for x, w, h in ((118, 86, 62), (812, 74, 54)):   # thung nhua lan loc
        g += (f'<rect x="{x}" y="{y0+58-h}" width="{w}" height="{h}" rx="9" '
              f'fill="{"#7E8A6B" if chet else "#3F7FA8"}" stroke="{NET}" '
              f'stroke-width="{N_CHINH}"/>')
    if chet:                                # dat nut ne
        for i in range(7):
            x = 60 + i * 150 + r.randint(-20, 20); yv = y0 + 30 + r.randint(0, 40)
            g += (f'<path d="M{x},{yv} l{r.randint(20,46)},{r.randint(-10,10)} '
                  f'l{r.randint(16,40)},{r.randint(-8,12)}" fill="none" '
                  f'stroke="#6B5A33" stroke-width="4" opacity="0.8"/>')
    return g


def ao_chet(bo=TROI_NGAY):
    """Ao CHET: cung hai cai ao do, nhung nuoc duc, tom noi trang kin mat,
       guong quat dung im nghieng, bo dat nut ne, troi xam."""
    import random
    g = troi(('#BFC9CE', '#CFD6D9', '#DFE4E4'))
    g += may(300, 140, 44) + may(820, 116, 38)
    g += dai_co(day=28, mau='#9AA077', mau_tren='#A7AD84')
    g += vuon_xa(CHAN_TROI + 26, 0.5)
    g += dat(CHAN_TROI + 30, '#A08A4C', '#B09A5E')
    r = random.Random(13)
    _BO_CHET = True

    def _tom(x, y, rr):
        return (f'<g transform="translate({x:.0f} {y:.0f}) '
                f'rotate({r.randint(-50,50)})">'
                f'<path d="M{-rr:.0f},{-rr*0.30:.0f} '
                f'Q{rr*0.30:.0f},{-rr*0.95:.0f} {rr*0.80:.0f},{rr*0.10:.0f} '
                f'Q{rr*0.20:.0f},{-rr*0.34:.0f} {-rr*0.72:.0f},{rr*0.22:.0f} Z" '
                f'fill="#FBF6EC" stroke="{NET}" stroke-width="{N_NHO*1.3:.1f}" '
                f'stroke-linejoin="round"/>'
                f'<path d="M{rr*0.74:.0f},{rr*0.06:.0f} l{rr*0.48:.0f},'
                f'{-rr*0.26:.0f} l{-rr*0.06:.0f},{rr*0.56:.0f} Z" fill="#EFE4D2" '
                f'stroke="{NET}" stroke-width="{N_NHO:.1f}"/>'
                f'<line x1="{-rr*0.95:.0f}" y1="{-rr*0.26:.0f}" '
                f'x2="{-rr*1.5:.0f}" y2="{-rr*0.62:.0f}" stroke="{NET}" '
                f'stroke-width="{N_NHO:.1f}"/>'
                f'<circle cx="{-rr*0.84:.0f}" cy="{-rr*0.28:.0f}" '
                f'r="{rr*0.11:.0f}" fill="{NET}"/></g>')

    yA0, yA1 = CHAN_TROI + 110, CHAN_TROI + 330
    g += _mot_ao(yA0, yA1, 210, 880, 60, 1030, '#6E7D74', '#99A79C', sd=1)
    for i in range(22):
        t = r.random()
        yy = yA0 + (yA1 - yA0) * t
        xa = 210 + (60 - 210) * t; xb = 880 + (1030 - 880) * t
        g += _tom(r.uniform(xa + 20, xb - 20), yy, 15 + t * 13)
    g += _chong_canh(905, yA0 + 16, 0.74)

    yB0, yB1 = CHAN_TROI + 420, CHAN_TROI + 700
    g += _mot_ao(yB0, yB1, 90, 1010, -60, 1140, '#6E7D74', '#99A79C', sd=2)
    for i in range(34):
        t = r.random()
        yy = yB0 + (yB1 - yB0) * t
        xa = 90 + (-60 - 90) * t; xb = 1010 + (1140 - 1010) * t
        g += _tom(r.uniform(max(0, xa) + 20, min(W, xb) - 20), yy, 19 + t * 21)
    # guong quat DUNG IM, nghieng
    g += (f'<g transform="rotate(-9 165 {yB1-30:.0f})">'
          + _guong_quat(165, yB1 - 30, 0.9, chay=False) + '</g>')
    g += _guong_quat(690, yB0 + 70, 0.66, chay=False)
    g += _cau_van(560, yB1 + 14, 520, yB0 + 50, 60)
    # BO DAT rong o duoi — cho nguoi dung, thay ro la dung tren bo
    g += dat(yB1 + 10, '#8E7A44', '#9E8B55')
    g += _bo_ao(yB1 + 10, chet=True)
    # dat nut ne o bo truoc
    for i in range(10):
        x0 = r.randint(0, W); y0 = r.randint(int(yB1 + 90), H - 30)
        g += (f'<path d="M{x0},{y0} l{r.randint(34,76)},{r.randint(-14,14)} '
              f'l{r.randint(22,54)},{r.randint(-12,12)}" fill="none" '
              f'stroke="#7A6A45" stroke-width="4" stroke-linecap="round"/>')
    return g


def vuon_chuoi(bo=TROI_NGAY):
    """Chinh ba cai ao chet o tren, gio phu kin chuoi — cu lat cua phim."""
    g = troi(bo) + may(260, 130, 40) + mat_troi(820, 136, 54)
    g += dai_co(day=30)
    g += kenh_xa(CHAN_TROI - 40, 40)
    g += dat(CHAN_TROI + 30, '#7FA85A', '#93BA69')
    random.seed(23)
    # ba dai chuoi theo dung vi tri ba cai ao
    # mat ao cu con dong nuoc giua vuon — chuoi moc tren bo ao chet
    g += (f'<path d="M{W*0.04:.0f},{CHAN_TROI+470:.0f} '
          f'L{W*0.96:.0f},{CHAN_TROI+470:.0f} L{W*1.04:.0f},{CHAN_TROI+700:.0f} '
          f'L{-W*0.04:.0f},{CHAN_TROI+700:.0f} Z" fill="#6E8478" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    for i in range(5):
        yy = CHAN_TROI + 500 + i * 42
        g += (f'<path d="M{W*0.08:.0f},{yy} Q{W/2:.0f},{yy-14} {W*0.92:.0f},{yy}" '
              f'fill="none" stroke="#8CA096" stroke-width="5" opacity=".7"/>')
    g += loi_mon(CHAN_TROI + 120, H + 20, 110, 520, '#C7AC79')
    for i, yy in enumerate((CHAN_TROI + 150, CHAN_TROI + 430, CHAN_TROI + 820)):
        c = 150 + i * 105
        for j in range(5 + i * 2):
            x = -60 + j * (W + 120) / (4 + i * 2) + random.randint(-52, 52)
            if abs(x - W * 0.5) < 90 + i * 40:
                continue                      # chua loi di o giua
            # than chuoi
            g += (f'<rect x="{x-9-i*3:.0f}" y="{yy-c:.0f}" width="{18+i*6:.0f}" '
                  f'height="{c:.0f}" fill="#6E8F4A" stroke="{NET}" '
                  f'stroke-width="{N_XA:.1f}"/>')
            # tau la toa ra
            for a in (-62, -28, 0, 28, 62):
                dx = math.sin(math.radians(a)) * (c * 0.62)
                dy = -math.cos(math.radians(a)) * (c * 0.34)
                g += (f'<path d="M{x:.0f},{yy-c:.0f} q{dx*0.5:.0f},{dy*1.5:.0f} '
                      f'{dx:.0f},{dy:.0f} q{-dx*0.4:.0f},{-dy*0.2:.0f} '
                      f'{-dx:.0f},{-dy*0.1:.0f} Z" fill="#4E9B36" stroke="{NET}" '
                      f'stroke-width="{N_NHO*1.5:.1f}" stroke-linejoin="round"/>')
    return g


def dau_cau(bo=TROI_NGAY):
    """Dau cau be tong qua kenh, co cho cam tam bang go."""
    g = troi(bo) + may(220, 128, 36) + may(900, 150, 32) + mat_troi(850, 142, 52)
    g += dai_co(day=30)
    g += vuon_xa(CHAN_TROI + 26, 0.8)
    g += nuoc(CHAN_TROI + 34, 150)
    # cau chay cheo vao sau
    g += (f'<path d="M{-W*0.10:.0f},{H:.0f} L{W*0.40:.0f},{CHAN_TROI+40:.0f} '
          f'L{W*0.62:.0f},{CHAN_TROI+40:.0f} L{W*1.10:.0f},{H:.0f} Z" '
          f'fill="#C6C1B4" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>')
    for i in range(7):                      # lan can
        t = i / 6.0
        x0 = -W * 0.10 + (W * 0.40 + W * 0.10) * t
        x1 = W * 1.10 - (W * 1.10 - W * 0.62) * t
        y = H - (H - CHAN_TROI - 40) * t
        g += (f'<line x1="{x0:.0f}" y1="{y:.0f}" x2="{x0:.0f}" y2="{y-70+t*40:.0f}" '
              f'stroke="#9AA3AA" stroke-width="8"/>'
              f'<line x1="{x1:.0f}" y1="{y:.0f}" x2="{x1:.0f}" y2="{y-70+t*40:.0f}" '
              f'stroke="#9AA3AA" stroke-width="8"/>')
    g += dat(CHAN_TROI + 184, '#BFA978', '#CFBA8B')
    g += rai_co(CHAN_TROI + 220, H + 30, 16, 31, '#8FAE5E')
    # bien ten cau + ghe da duoi chan cau
    # bien ten cau: cot cam xuong dat han
    g += (f'<line x1="{W*0.88:.0f}" y1="{H*0.88:.0f}" x2="{W*0.88:.0f}" '
          f'y2="{CHAN_TROI+250:.0f}" stroke="#8A9299" stroke-width="14"/>')
    g += _hcn(W * 0.72, CHAN_TROI + 180, W * 0.32, 80, '#2C638B', N_CHINH, 8)
    g += (f'<line x1="{W*0.76:.0f}" y1="{CHAN_TROI+220:.0f}" '
          f'x2="{W*1.00:.0f}" y2="{CHAN_TROI+220:.0f}" stroke="#FFFFFF" '
          f'stroke-width="9" stroke-linecap="round"/>')
    # tiem sua xe cua Dat: mai ton, thung do nghe, lop xe, bang go cu
    g += (f'<path d="M{W*0.60:.0f},{H*0.60:.0f} L{W*1.04:.0f},{H*0.60:.0f} '
          f'L{W*1.04:.0f},{H*0.66:.0f} L{W*0.60:.0f},{H*0.66:.0f} Z" '
          f'fill="#9AA6AC" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>')
    for x in (W * 0.63, W * 0.99):
        g += _hcn(x, H * 0.66, 16, H * 0.20, '#8B5F39', N_XA)
    g += _hcn(W * 0.66, H * 0.745, W * 0.16, H * 0.075, '#B5743C', N_CHINH, 6)
    for i in range(3):
        g += (f'<circle cx="{W*(0.87+i*0.045):.0f}" cy="{H*0.80:.0f}" r="34" '
              f'fill="#3A3A3A" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>'
              f'<circle cx="{W*(0.87+i*0.045):.0f}" cy="{H*0.80:.0f}" r="13" '
              f'fill="#C9C4BA"/>')
    # tam bang go nam xua, da muc, lat mat sau son lai
    g += (f'<g transform="rotate(-7 {W*0.19:.0f} {H*0.72:.0f})">'
          f'<rect x="{W*0.08:.0f}" y="{H*0.60:.0f}" width="{W*0.22:.0f}" '
          f'height="{H*0.13:.0f}" rx="6" fill="#C8A96B" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}"/>'
          f'<rect x="{W*0.095:.0f}" y="{H*0.617:.0f}" width="{W*0.19:.0f}" '
          f'height="{H*0.095:.0f}" rx="4" fill="#2C638B"/>'
          f'<line x1="{W*0.115:.0f}" y1="{H*0.652:.0f}" x2="{W*0.265:.0f}" '
          f'y2="{H*0.652:.0f}" stroke="#FFFFFF" stroke-width="8" '
          f'stroke-linecap="round"/>'
          f'<line x1="{W*0.115:.0f}" y1="{H*0.686:.0f}" x2="{W*0.220:.0f}" '
          f'y2="{H*0.686:.0f}" stroke="#FFFFFF" stroke-width="8" '
          f'stroke-linecap="round"/>'
          f'<line x1="{W*0.09:.0f}" y1="{H*0.73:.0f}" x2="{W*0.29:.0f}" '
          f'y2="{H*0.726:.0f}" stroke="#8A7244" stroke-width="5"/></g>')
    g += _hcn(W * 0.175, H * 0.73, 15, H * 0.12, '#8B5F39', N_XA)

    # quan nuoc nho chan cau + xe may dung
    g += (f'<path d="M{W*0.02:.0f},{H*0.70:.0f} L{W*0.26:.0f},{H*0.66:.0f} '
          f'L{W*0.26:.0f},{H*0.70:.0f} L{W*0.02:.0f},{H*0.74:.0f} Z" '
          f'fill="#A7673C" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>')
    for x in (W * 0.03, W * 0.23):
        g += _hcn(x, H * 0.70, 16, H * 0.17, '#8B5F39', N_XA)
    g += _hcn(W * 0.05, H * 0.80, W * 0.18, 20, '#C9A253', N_CHINH, 4)
    for i in range(3):
        g += (f'<circle cx="{W*(0.075+i*0.06):.0f}" cy="{H*0.788:.0f}" r="13" '
              f'fill="#E8503A" stroke="{NET}" stroke-width="{N_XA:.1f}"/>')
    g += (f'<circle cx="{W*0.40:.0f}" cy="{H*0.90:.0f}" r="30" fill="#3A3A3A" '
          f'stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>'
          f'<circle cx="{W*0.56:.0f}" cy="{H*0.90:.0f}" r="30" fill="#3A3A3A" '
          f'stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>'
          f'<path d="M{W*0.39:.0f},{H*0.875:.0f} l{W*0.08:.0f},{-H*0.022:.0f} '
          f'l{W*0.08:.0f},{H*0.004:.0f} l{-W*0.01:.0f},{H*0.024:.0f} Z" '
          f'fill="#B23A2E" stroke="{NET}" stroke-width="{N_CHINH:.1f}" '
          f'stroke-linejoin="round"/>')
    return g


def tiem_sua_xe(bo=TROI_NGAY):
    """Tiem sua xe duoi chan cau: mai ton thap, do nghe, lop xe."""
    g = troi(('#F2C98A', '#F7DCA8', '#FBEFCF'))       # chieu vang am
    g += may(250, 132, 34) + mat_troi(210, 150, 60, '#F9B65C')
    g += dai_co(day=30, mau='#9FB06A', mau_tren='#AFBF78')
    g += vuon_xa(CHAN_TROI + 28, 0.7)
    g += dat(CHAN_TROI + 34, '#C8AE7C', '#D7BE8C')
    # mai ton tiem
    g += (f'<path d="M{W*0.04:.0f},{H*0.34:.0f} L{W*0.96:.0f},{H*0.32:.0f} '
          f'L{W*0.96:.0f},{H*0.345:.0f} L{W*0.04:.0f},{H*0.405:.0f} Z" '
          f'fill="#A7673C" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>')
    for x in (W * 0.07, W * 0.88):
        g += _hcn(x, H * 0.34, 24, H * 0.46, '#8B5F39', N_CHINH)
    # bang do nghe tren tuong
    g += _hcn(W * 0.10, H * 0.40, W * 0.26, H * 0.16, '#C7B89A', N_CHINH, 4)
    for i in range(4):
        g += (f'<line x1="{W*0.13 + i*W*0.06:.0f}" y1="{H*0.42:.0f}" '
              f'x2="{W*0.13 + i*W*0.06:.0f}" y2="{H*0.52:.0f}" stroke="#7C848C" '
              f'stroke-width="7" stroke-linecap="round"/>')
    # nen tiem: vet dau, do nghe rai, dat nen xi mang
    g += _hcn(-20, H * 0.66, W + 40, H * 0.40, '#BCA882', N_XA)
    random.seed(41)
    for i in range(8):
        vx = random.randint(40, W - 40); vy = random.randint(int(H * 0.70), H - 40)
        g += (f'<ellipse cx="{vx}" cy="{vy}" rx="{random.randint(26,62)}" '
              f'ry="{random.randint(9,18)}" fill="#6E6353" opacity=".40"/>')
    for i, (ox, oy) in enumerate(((W*0.12, H*0.80), (W*0.26, H*0.90), (W*0.70, H*0.86))):
        g += (f'<line x1="{ox:.0f}" y1="{oy:.0f}" x2="{ox+62:.0f}" y2="{oy-14:.0f}" '
              f'stroke="#8A9299" stroke-width="11" stroke-linecap="round"/>')
    # thung do nghe
    g += _hcn(W * 0.04, H * 0.84, W * 0.14, 70, '#C14A33', N_CHINH, 6)
    g += _hcn(W * 0.04, H * 0.84, W * 0.14, 16, '#9E3A28', N_XA)
    # lop xe xep chong
    for i in range(3):
        g += (f'<circle cx="{W*0.86:.0f}" cy="{H*0.66 - i*52:.0f}" r="46" '
              f'fill="#3A3A3A" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>'
              f'<circle cx="{W*0.86:.0f}" cy="{H*0.66 - i*52:.0f}" r="19" '
              f'fill="#C8AE7C" stroke="{NET}" stroke-width="{N_NHO*1.6:.1f}"/>')
    return g


def hien_nha(bo=TROI_NGAY):
    """Hien nha ong Ba: san gach, cot go, ghe tre, chieu muon."""
    g = troi(('#F0C487', '#F6DAA6', '#FCEFD2'))
    g += may(760, 150, 36) + mat_troi(180, 168, 58, '#F8B257')
    g += dai_co(day=32, mau='#9DAE68', mau_tren='#ADBE76')
    g += vuon_xa(CHAN_TROI + 24, 0.8)
    g += dat(CHAN_TROI + 34, '#C3AC7E', '#D2BB8D')
    # nha: tuong + mai tranh phu ca be ngang
    g += (f'<path d="M{-40:.0f},{H*0.40:.0f} L{W*0.50:.0f},{H*0.20:.0f} '
          f'L{W+40:.0f},{H*0.40:.0f} Z" fill="{TRANH}" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}" stroke-linejoin="round"/>')
    g += _hcn(-40, H * 0.40, W + 80, H * 0.26, '#EDE2C6', N_CHINH)
    g += _hcn(W * 0.38, H * 0.44, W * 0.24, H * 0.22, '#9A6E3C', N_CHINH, 6)  # cua
    for x in (W * 0.12, W * 0.84):                                            # cot hien
        g += _hcn(x, H * 0.40, 26, H * 0.30, '#8B5F39', N_CHINH)
    # san gach
    g += _hcn(-20, H * 0.66, W + 40, H * 0.36, '#C9B393', N_XA)
    for i in range(7):
        g += (f'<line x1="0" y1="{H*0.70 + i*H*0.045:.0f}" x2="{W}" '
              f'y2="{H*0.70 + i*H*0.045:.0f}" stroke="#B5A07F" stroke-width="4"/>')
    # chong tre lon + chum nuoc + day phoi
    g += _hcn(W * 0.54, H * 0.70, W * 0.34, 26, '#C9A253', N_CHINH, 5)
    for i in range(7):
        g += (f'<line x1="{W*(0.555+i*0.047):.0f}" y1="{H*0.70:.0f}" '
              f'x2="{W*(0.555+i*0.047):.0f}" y2="{H*0.726:.0f}" '
              f'stroke="#A8822F" stroke-width="4"/>')
    for x in (W * 0.57, W * 0.84):
        g += _hcn(x, H * 0.726, 16, 110, '#B08C42', N_XA)
    g += (f'<path d="M{W*0.10:.0f},{H*0.74:.0f} q{-W*0.03:.0f},{H*0.08:.0f} '
          f'{W*0.02:.0f},{H*0.12:.0f} l{W*0.11:.0f},0 '
          f'q{W*0.05:.0f},{-H*0.04:.0f} {W*0.02:.0f},{-H*0.12:.0f} Z" '
          f'fill="#8A6B4A" stroke="{NET}" stroke-width="{N_CHINH:.1f}" '
          f'stroke-linejoin="round"/>')
    g += (f'<ellipse cx="{W*0.175:.0f}" cy="{H*0.742:.0f}" rx="{W*0.075:.0f}" '
          f'ry="{H*0.016:.0f}" fill="#6E9BB4" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}"/>')
    g += (f'<path d="M0,{H*0.52:.0f} Q{W/2:.0f},{H*0.56:.0f} {W:.0f},{H*0.52:.0f}" '
          f'fill="none" stroke="{NET}" stroke-width="4"/>')
    for i, m in enumerate(('#C86A5A', '#D9CFC0', '#5A7EA8')):
        g += _hcn(W * (0.18 + i * 0.26), H * 0.535, W * 0.13, H * 0.09, m, N_XA, 4)
    return g


CANH2 = {
    'chuong_bo':   chuong_bo,
    'lop_hoc':     lop_hoc,
    'kho_hang':    kho_hang,
    'cong_truong': cong_truong,
    'phong_tro':   phong_tro,
    'quan_hanh':   quan_hanh,
    'ao_tom':      ao_tom,
    'ao_chet':     ao_chet,
    'vuon_chuoi':  vuon_chuoi,
    'dau_cau':     dau_cau,
    'tiem_sua_xe': tiem_sua_xe,
    'hien_nha':    hien_nha,
}

# vung dat dung duoc cho tung canh moi
DAT_DUNG2 = {
    'chuong_bo':   (H * 0.52, H - 40),
    'lop_hoc':     (H * 0.56, H - 40),
    'kho_hang':    (H * 0.51, H - 40),
    'cong_truong': (H * 0.56, H - 40),
    'phong_tro':   (H * 0.57, H - 40),
    'quan_hanh':   (H * 0.58, H - 40),
    'ao_tom':      (CHAN_TROI + 750, H - 40),
    'ao_chet':     (CHAN_TROI + 750, H - 40),
    'vuon_chuoi':  (CHAN_TROI + 200, H - 40),
    'dau_cau':     (CHAN_TROI + 200, H - 40),
    'tiem_sua_xe': (H * 0.58, H - 40),
    'hien_nha':    (H * 0.60, H - 40),
}
