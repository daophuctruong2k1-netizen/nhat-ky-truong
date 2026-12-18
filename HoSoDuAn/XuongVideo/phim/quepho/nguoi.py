# -*- coding: utf-8 -*-
"""Nhan vat theo dung so do kenh DAO GIA DINH:
   dau = 28,6% chieu cao nguoi (ellipse hoi bet ngang) · CO TAI · KHONG CO CO ·
   mat ellipse DAC DEN khong long trang · co ma hong ·
   tay chan la ong CO GAP KHUYU/GOI · ban tay = dau tron cua ong, khong ngon ·
   moi mang mau co mot vet toi hon 20%."""
import math
from bang import *

def _ong(p, day, mau, toi=True):
    """Chuoi diem -> ong bo tron co vien."""
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in p)
    s = (f'<path d="{d}" fill="none" stroke="{VIEN}" stroke-width="{day + N_CHINH*2:.1f}" '
         f'stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="{d}" fill="none" stroke="{mau}" stroke-width="{day:.1f}" '
         f'stroke-linecap="round" stroke-linejoin="round"/>')
    return s

def ve(x, y_chan, cao, da=0, ao=0, quan=0, toc=0, kieu_toc='ngan', giay=0,
       tay_T=(22, 14), tay_P=(22, 14), chan_T=0, chan_P=0, mat='cuoi',
       ma_hong=True, phu_kien='', nghieng=0, hoa_van='', cui=0, n_chan=0):
    """x = tam nguoi · y_chan = cao do ban chan · cao = chieu cao ca nguoi.
       tay_T/tay_P = (goc vai, goc khuyu) tinh bang do, duong = ra ngoai."""
    C = cao
    dinh  = y_chan - C
    dr    = C * 0.385            # be ngang dau (ChunVerse: dau to)
    dc    = C * 0.370            # chieu cao dau
    tam_d = dinh + dc / 2
    y_vai = dinh + dc * 0.96     # dau de len than
    y_hong= y_chan - C * 0.330   # chan dai 33%
    tr    = dr * 0.65 / 2        # nua be ngang than
    md = DA[da % len(DA)]; ma = AO[ao % len(AO)]
    mq = QUAN[quan % len(QUAN)]; mt = TOC[toc % len(TOC)]; mg = GIAY[giay % len(GIAY)]
    g = []

    # --- chan: ong thuon CO GAP GOI ---
    d_chan = dr * 0.21
    for s, gc in ((-1, chan_T), (1, chan_P)):
        x0 = x + s * tr * 0.52
        xg = x0 + math.sin(math.radians(gc)) * C * 0.05
        yg = (y_hong + y_chan) / 2
        x1 = xg + math.sin(math.radians(gc * 1.6)) * C * 0.06
        y1 = y_chan - d_chan * 0.42
        g.append(_ong([(x0, y_hong), (xg, yg), (x1, y1)], d_chan, mq))
        g.append(f'<ellipse cx="{x1 + s*d_chan*0.26:.1f}" cy="{y_chan - d_chan*0.26:.1f}" '
                 f'rx="{d_chan*0.72:.1f}" ry="{d_chan*0.38:.1f}" fill="{mg}" '
                 f'stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')

    N_PHAN_CHAN = len(g)      # moi thu tu day tro di thuoc than tren
    # --- than: chu nhat bo goc + vet toi mot ben ---
    g.append(f'<rect x="{x-tr:.1f}" y="{y_vai:.1f}" width="{tr*2:.1f}" '
             f'height="{y_hong-y_vai:.1f}" rx="{tr*0.30:.1f}" fill="{ma}" '
             f'stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>'
             f'<path d="M{x+tr*0.26:.1f},{y_vai+N_CHINH:.1f} L{x+tr-N_CHINH:.1f},'
             f'{y_vai+N_CHINH:.1f} L{x+tr-N_CHINH:.1f},{y_hong-N_CHINH:.1f} '
             f'L{x+tr*0.26:.1f},{y_hong-N_CHINH:.1f} Z" fill="{hex_toi(ma)}" '
             f'opacity=".45" stroke="none"/>')
    if hoa_van == 'soc':
        n = 4
        for i in range(n):
            yy = y_vai + (y_hong - y_vai) * (0.18 + i * 0.20)
            g.append(f'<line x1="{x-tr+N_CHINH*0.6:.1f}" y1="{yy:.1f}" '
                     f'x2="{x+tr-N_CHINH*0.6:.1f}" y2="{yy:.1f}" stroke="#FFFFFF" '
                     f'stroke-width="{(y_hong-y_vai)*0.085:.1f}" opacity=".80"/>')
    elif hoa_van == 'cham':
        for i in range(6):
            cx = x - tr*0.52 + (i % 3) * tr * 0.52
            cy = y_vai + (y_hong-y_vai) * (0.28 + (i // 3) * 0.34)
            g.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{tr*0.13:.1f}" '
                     f'fill="#FFFFFF" opacity=".75"/>')

    # --- tay: ong CO GAP KHUYU ---
    d_tay = dr * 0.19
    dai1, dai2 = C * 0.130, C * 0.120
    for s, (gv, gk) in ((-1, tay_T), (1, tay_P)):
        vx, vy = x + s * tr * 0.90, y_vai + C * 0.030
        a1 = math.radians(gv)
        kx, ky = vx + s * math.sin(a1) * dai1, vy + math.cos(a1) * dai1
        a2 = math.radians(gv + gk)
        bx, by = kx + s * math.sin(a2) * dai2, ky + math.cos(a2) * dai2
        g.append(_ong([(vx, vy), (kx, ky), (bx, by)], d_tay, md))

    # --- dau: ellipse hoi bet ngang ---
    g.append(f'<ellipse cx="{x:.1f}" cy="{tam_d:.1f}" rx="{dr/2:.1f}" ry="{dc/2:.1f}" '
             f'fill="{md}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')
    # tai
    for s in (-1, 1):
        g.append(f'<circle cx="{x + s*dr*0.49:.1f}" cy="{dinh + dc*0.56:.1f}" '
                 f'r="{dr*0.082:.1f}" fill="{md}" stroke="{VIEN}" '
                 f'stroke-width="{N_NHO*1.4:.1f}"/>')

    # --- toc: mang dac phu 30-40% tren dau ---
    if kieu_toc != 'hoi':
        if kieu_toc == 'non':
            g.append(f'<ellipse cx="{x:.1f}" cy="{dinh+dc*0.12:.1f}" rx="{dr*0.76:.1f}" '
                     f'ry="{dc*0.10:.1f}" fill="{TRANH}" stroke="{VIEN}" '
                     f'stroke-width="{N_CHINH:.1f}"/>'
                     f'<path d="M{x-dr*0.40:.1f},{dinh+dc*0.12:.1f} '
                     f'Q{x:.1f},{dinh-dc*0.34:.1f} {x+dr*0.40:.1f},{dinh+dc*0.12:.1f} Z" '
                     f'fill="{TRANH}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')
        elif kieu_toc == 'mu':
            g.append(f'<path d="M{x-dr*0.52:.1f},{dinh+dc*0.30:.1f} '
                     f'a{dr*0.52:.1f},{dc*0.34:.1f} 0 0,1 {dr*1.04:.1f},0 Z" '
                     f'fill="{ma}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>'
                     f'<path d="M{x+dr*0.14:.1f},{dinh+dc*0.30:.1f} '
                     f'q{dr*0.44:.1f},{-dc*0.02:.1f} {dr*0.46:.1f},{dc*0.10:.1f} '
                     f'l{-dr*0.46:.1f},0 Z" fill="{hex_toi(ma)}" stroke="{VIEN}" '
                     f'stroke-width="{N_NHO*1.4:.1f}"/>')
        elif kieu_toc == 'dai':
            # 3 mang roi: hai lon doc hai ben RIA dau, roi mang dinh de len
            for s in (-1, 1):
                g.append(f'<path d="M{x + s*dr*0.44:.1f},{dinh+dc*0.26:.1f} '
                         f'q{s*dr*0.20:.1f},{dc*0.30:.1f} {s*dr*0.13:.1f},{dc*0.70:.1f} '
                         f'l{-s*dr*0.21:.1f},0 '
                         f'q{s*dr*0.05:.1f},{-dc*0.40:.1f} {-s*dr*0.04:.1f},{-dc*0.70:.1f} Z" '
                         f'fill="{mt}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}" '
                         f'stroke-linejoin="round"/>')
            g.append(f'<path d="M{x-dr*0.53:.1f},{dinh+dc*0.34:.1f} '
                     f'a{dr*0.53:.1f},{dc*0.38:.1f} 0 0,1 {dr*1.06:.1f},0 '
                     f'q{-dr*0.30:.1f},{-dc*0.12:.1f} {-dr*0.53:.1f},{-dc*0.04:.1f} '
                     f'q{-dr*0.23:.1f},{dc*0.06:.1f} {-dr*0.53:.1f},{dc*0.16:.1f} Z" '
                     f'fill="{mt}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}" '
                     f'stroke-linejoin="round"/>')
        elif kieu_toc == 'bui':
            g.append(f'<circle cx="{x+dr*0.30:.1f}" cy="{dinh-dc*0.02:.1f}" '
                     f'r="{dr*0.20:.1f}" fill="{mt}" stroke="{VIEN}" '
                     f'stroke-width="{N_NHO*1.6:.1f}"/>'
                     f'<path d="M{x-dr*0.50:.1f},{dinh+dc*0.28:.1f} '
                     f'a{dr*0.50:.1f},{dc*0.32:.1f} 0 0,1 {dr*1.00:.1f},0 Z" '
                     f'fill="{mt}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')
        else:   # ngan
            g.append(f'<path d="M{x-dr*0.51:.1f},{dinh+dc*0.30:.1f} '
                     f'a{dr*0.51:.1f},{dc*0.34:.1f} 0 0,1 {dr*1.02:.1f},0 '
                     f'q{-dr*0.26:.1f},{-dc*0.10:.1f} {-dr*0.56:.1f},{dc*0.02:.1f} '
                     f'q{-dr*0.22:.1f},{dc*0.04:.1f} {-dr*0.46:.1f},{-dc*0.02:.1f} Z" '
                     f'fill="{mt}" stroke="{VIEN}" stroke-width="{N_CHINH:.1f}" '
                     f'stroke-linejoin="round"/>')

    # --- ma hong ---
    if ma_hong:
        for s in (-1, 1):
            g.append(f'<ellipse cx="{x + s*dr*0.31:.1f}" cy="{dinh+dc*0.64:.1f}" '
                     f'rx="{dr*0.11:.1f}" ry="{dc*0.075:.1f}" fill="{MA_HONG}" '
                     f'opacity=".26"/>')

    # --- mat: ellipse DUNG DAC DEN, khong long trang ---
    mr = dr * 0.215 / 2
    mh = dc * 0.235 / 2
    mx = dr * 0.42 / 2
    my = dinh + dc * 0.52
    for s in (-1, 1):
        ex = x + s * mx
        if mat == 'nham':
            g.append(f'<path d="M{ex-mr*1.3:.1f},{my:.1f} q{mr*1.3:.1f},{mh*1.2:.1f} '
                     f'{mr*2.6:.1f},0" fill="none" stroke="{VIEN}" '
                     f'stroke-width="{N_NHO*1.6:.1f}" stroke-linecap="round"/>')
            continue
        # LONG TRANG + con nguoi den + dom sang  (kieu ChunVerse)
        g.append(f'<ellipse cx="{ex:.1f}" cy="{my:.1f}" rx="{mr:.1f}" ry="{mh:.1f}" '
                 f'fill="#FFFFFF" stroke="{VIEN}" stroke-width="{N_NHO*1.5:.1f}"/>')
        cr = mr * 0.58
        cy = my + (mh * 0.16 if mat == 'buon' else 0)
        g.append(f'<circle cx="{ex:.1f}" cy="{cy:.1f}" r="{cr:.1f}" fill="{VIEN}"/>'
                 f'<circle cx="{ex-cr*0.32:.1f}" cy="{cy-cr*0.36:.1f}" r="{cr*0.32:.1f}" '
                 f'fill="#FFFFFF"/>')
        if mat in ('buon', 'gian'):
            k = 1 if mat == 'gian' else -1
            g.append(f'<line x1="{ex-mr*1.15:.1f}" y1="{my-mh*1.65 + k*s*mh*0.45:.1f}" '
                     f'x2="{ex+mr*1.15:.1f}" y2="{my-mh*1.65 - k*s*mh*0.45:.1f}" '
                     f'stroke="{VIEN}" stroke-width="{N_NHO*1.6:.1f}" stroke-linecap="round"/>')

    # --- mui: cham rat nho giua hai mat ---
    g.append(f'<circle cx="{x:.1f}" cy="{dinh+dc*0.615:.1f}" r="{dr*0.026:.1f}" fill="{VIEN}"/>')

    # --- mieng: cung cuoi don, rong 25% be ngang dau, o 75% chieu cao dau ---
    mw = dr * 0.30 / 2
    myy = dinh + dc * 0.70
    if mat == 'cuoi':
        # mom chu D ngua to, to den, co vach rang TRANG — dac trung ChunVerse
        h = dc * 0.17
        g.append(f'<path d="M{x-mw:.1f},{myy:.1f} L{x+mw:.1f},{myy:.1f} '
                 f'Q{x:.1f},{myy+h:.1f} {x-mw:.1f},{myy:.1f} Z" fill="{VIEN}" '
                 f'stroke="{VIEN}" stroke-width="{N_NHO:.1f}" stroke-linejoin="round"/>'
                 f'<path d="M{x-mw*0.86:.1f},{myy+h*0.055:.1f} L{x+mw*0.86:.1f},'
                 f'{myy+h*0.055:.1f} L{x+mw*0.70:.1f},{myy+h*0.30:.1f} '
                 f'L{x-mw*0.70:.1f},{myy+h*0.30:.1f} Z" fill="#FFFFFF"/>')
    elif mat == 'ha':
        g.append(f'<ellipse cx="{x:.1f}" cy="{myy+dc*0.035:.1f}" rx="{mw*0.82:.1f}" '
                 f'ry="{dc*0.075:.1f}" fill="{VIEN}"/>'
                 f'<path d="M{x-mw*0.68:.1f},{myy-dc*0.008:.1f} l{mw*1.36:.1f},0" '
                 f'stroke="#FFFFFF" stroke-width="{N_NHO*1.2:.1f}"/>')
    elif mat in ('buon', 'gian'):
        g.append(f'<path d="M{x-mw*0.8:.1f},{myy+dc*0.045:.1f} q{mw*0.8:.1f},'
                 f'{-dc*0.085:.1f} {mw*1.6:.1f},0" fill="none" stroke="{VIEN}" '
                 f'stroke-width="{N_NHO*1.7:.1f}" stroke-linecap="round"/>')
    else:
        # mat THUONG: mieng gan thang, KHONG cuoi — tin binh thuong khong phai tin vui
        g.append(f'<path d="M{x-mw*0.7:.1f},{myy:.1f} q{mw*0.7:.1f},{dc*0.012:.1f} '
                 f'{mw*1.4:.1f},0" fill="none" stroke="{VIEN}" '
                 f'stroke-width="{N_NHO*1.7:.1f}" stroke-linecap="round"/>')

    # --- cui: gap than tren quanh hong, chan giu nguyen ---
    if cui:
        chan_svg = ''.join(g[:N_PHAN_CHAN])
        tren_svg = ''.join(g[N_PHAN_CHAN:]) + phu_kien
        s = (chan_svg + f'<g transform="rotate({cui:.2f} {x:.1f} {y_hong:.1f})">'
             + tren_svg + '</g>')
    else:
        s = ''.join(g) + phu_kien
    if n_chan:
        s = f'<g transform="translate({n_chan:.1f} 0)">{s}</g>'
    if nghieng:
        s = f'<g transform="rotate({nghieng} {x:.0f} {y_chan:.0f})">{s}</g>'
    return s

def vi_tri_tay(x, y_chan, cao, goc, ben='P', cui=0):
    """Toa do BAN TAY, dung dung cong thuc ve tay trong ve().
       goc = (goc_vai, goc_khuyu) · ben 'T' trai / 'P' phai · cui = goc gap than."""
    C = cao
    dr = C * 0.385; dc = C * 0.370
    dinh = y_chan - C
    y_vai = dinh + dc * 0.96
    y_hong = y_chan - C * 0.330
    tr = dr * 0.65 / 2
    dai1, dai2 = C * 0.130, C * 0.120
    sg = -1 if ben == 'T' else 1
    gv, gk = goc
    vx, vy = x + sg * tr * 0.90, y_vai + C * 0.030
    a1 = math.radians(gv)
    kx, ky = vx + sg * math.sin(a1) * dai1, vy + math.cos(a1) * dai1
    a2 = math.radians(gv + gk)
    bx, by = kx + sg * math.sin(a2) * dai2, ky + math.cos(a2) * dai2
    if cui:                      # than tren xoay quanh hong -> tay xoay theo
        a = math.radians(cui)
        dx_, dy_ = bx - x, by - y_hong
        bx = x + dx_ * math.cos(a) - dy_ * math.sin(a)
        by = y_hong + dx_ * math.sin(a) + dy_ * math.cos(a)
    return bx, by


def bong(x, y_chan, cao, nang=1):
    """Bong do theo HUONG NANG cua nen 3D (mat troi ben phai, hoi truoc),
       nen bong nga sang trai va keo dai — nhan vat dinh vao mat dat."""
    r  = cao * 0.305 * 0.80
    le = -nang * r * 0.52                      # bong nga ve phia khuat nang
    return (f'<g opacity="0.19">'
            f'<ellipse cx="{x + le:.1f}" cy="{y_chan + cao*0.008:.1f}" '
            f'rx="{r*1.34:.1f}" ry="{r*0.185:.1f}" fill="#1A1206" '
            f'transform="rotate({-nang*5:.0f} {x:.1f} {y_chan:.1f})"/>'
            f'<ellipse cx="{x:.1f}" cy="{y_chan + cao*0.010:.1f}" '
            f'rx="{r*0.78:.1f}" ry="{r*0.15:.1f}" fill="#120C04" opacity="0.72"/>'
            f'</g>')

def bien_ten(ten, x, y_chan, cao, nen='#FFFFFF', chu=VIEN):
    """Vien thuoc tren dau: cao 75px o khung 900, cach dinh dau 58px."""
    k = cao / 450.0
    h = 75 * k
    w = (len(ten) * 20 + 56) * k
    yb = y_chan - cao - 58 * k - h
    return (f'<rect x="{x-w/2:.1f}" y="{yb:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{h/2:.1f}" fill="{nen}" stroke="{VIEN}" stroke-width="{4.5*k:.1f}"/>'
            f'<text x="{x:.1f}" y="{yb+h*0.70:.1f}" text-anchor="middle" '
            f'font-family="BVP,sans-serif" font-size="{34*k:.0f}" fill="{chu}">{ten}</text>')
