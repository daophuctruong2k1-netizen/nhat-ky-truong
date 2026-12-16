# -*- coding: utf-8 -*-
"""Khong gian 2.5D bang SVG: san phoi canh tu ve diem xa, tuong lui,
vat co mat ben, bong do tren san. Nhan vat van la the phang 2D."""
NET = '#3a3a3a'
VX, VY = 800, 330      # diem tu
Y0 = 760                # do cao chan nguoi dung gan nhat          # diem tu (vanishing point)

def diem(x_san, z):
    """Doi toa do san (x ngang, z do sau 0=gan nhat 1=xa nhat) -> toa do khung."""
    k = z ** .82                      # cang xa cang don lai nhanh
    return (VX + (x_san - VX) * (1 - k * .62), Y0 - (Y0 - VY) * k)

def san_gach(z0=0.0, z1=1.0, mau='#c9b79a', ke='#ab9679', n_doc=11, n_ngang=7):
    """San hinh thang tu ve diem xa + ke gach thua dan khi ra xa."""
    xl0, y0 = diem(-520, z0); xr0, _ = diem(2120, z0)
    xl1, y1 = diem(-520, z1); xr1, _ = diem(2120, z1)
    if z0 <= 0.001:                   # mep gan: keo ra ngoai khung cho kin
        xl0, xr0, y0 = -260, 1860, 920
    r = (f'<path d="M{xl0:.0f} {y0:.0f} L{xr0:.0f} {y0:.0f} L{xr1:.0f} {y1:.0f} '
         f'L{xl1:.0f} {y1:.0f} Z" fill="{mau}" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>')
    for i in range(1, n_doc):                      # ke doc: tu ve diem tu
        xs = -520 + i * (2640 / n_doc)
        ax, ay = diem(xs, z0); bx, by = diem(xs, z1)
        r += f'<line x1="{ax:.0f}" y1="{ay:.0f}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{ke}" stroke-width="3"/>'
    for j in range(1, n_ngang):                    # ke ngang: thua dan ra xa
        z = z0 + (z1 - z0) * (j / n_ngang) ** 1.7
        ax, ay = diem(-520, z); bx, _ = diem(2120, z)
        r += f'<line x1="{ax:.0f}" y1="{ay:.0f}" x2="{bx:.0f}" y2="{ay:.0f}" stroke="{ke}" stroke-width="3"/>'
    return r

def tuong_sau(y_chan=330, cao=300, mau='#dcc9a8', vien='#c2ad8a'):
    return (f'<rect y="{y_chan-cao}" width="1600" height="{cao}" fill="{mau}"/>'
            f'<path d="M0 {y_chan} h1600" stroke="{NET}" stroke-width="6"/>'
            f'<path d="M0 {y_chan-cao+58} h1600" stroke="{vien}" stroke-width="5"/>')

def hop(x, y, w, h, d=34, mat='#b4793f', ben='#8d5c2d', tren='#cf9558'):
    """Khoi hop thay 2 mat -> cho cam giac khoi, khong phang."""
    return (f'<path d="M{x+w} {y} l{d} {-d*.62:.0f} v{h} l{-d} {d*.62:.0f} Z" fill="{ben}" '
            f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x} {y} l{d} {-d*.62:.0f} h{w} l{-d} {d*.62:.0f} Z" fill="{tren}" '
            f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{mat}" stroke="{NET}" stroke-width="5"/>')

def bong(x, y, rx, mo=.26):
    """Bong do ellipse tren san - thu gan vat vao mat san."""
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.26:.0f}" fill="#000" opacity="{mo}"/>'

def cua_so(x, y, w=150, h=120):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#a8d8e6" '
            f'stroke="{NET}" stroke-width="7"/>'
            f'<path d="M{x+w/2} {y} v{h} M{x} {y+h/2} h{w}" stroke="{NET}" stroke-width="6"/>'
            f'<path d="M{x+10} {y+12} l{w*.42:.0f} {h*.42:.0f}" stroke="#fff" stroke-width="7" opacity=".55"/>')

def den_tran(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M0 -86 v44" stroke="{NET}" stroke-width="5"/>'
            f'<path d="M-44 0 L0 -44 L44 0 Z" fill="#e8d089" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="2" rx="44" ry="10" fill="#fdf3cd" stroke="{NET}" stroke-width="5"/>'
            f'<path d="M-62 14 L62 14 L104 150 L-104 150 Z" fill="#fff6c9" opacity=".22"/></g>')

def the_diem(x, y, nhan, diem_so, mau, rong=330):
    """The diem bo goc, co mat ben -> the noi len khoi nen."""
    return (f'<path d="M{x+rong} {y} l14 -9 v128 l-14 9 Z" fill="#00000055"/>'
            f'<rect x="{x}" y="{y}" width="{rong}" height="128" rx="20" fill="{mau}" '
            f'stroke="#fff" stroke-width="7"/>'
            f'<text x="{x+rong/2}" y="{y+46}" text-anchor="middle" font-family="BVP,sans-serif" '
            f'font-size="30" fill="#fff">{nhan}</text>'
            f'<text x="{x+rong/2}" y="{y+106}" text-anchor="middle" font-family="BVP,sans-serif" '
            f'font-size="54" fill="#fff">{diem_so}</text>')

def nhan_moc(x, y, chu):
    rong = len(chu) * 21 + 48
    return (f'<rect x="{x-rong/2}" y="{y-30}" width="{rong}" height="56" rx="14" fill="#15110c" '
            f'stroke="#f5c518" stroke-width="4"/>'
            f'<text x="{x}" y="{y+10}" text-anchor="middle" font-family="BVP,sans-serif" '
            f'font-size="32" fill="#f5c518">{chu}</text>')


# ====================================== DO VAN PHONG (khoi 2.5D, co mat ben)
def ban_lam_viec(x, y, w=300, s=1.0, mau='#b98b5e', ben='#8f6840', tren='#d4a877'):
    d = 40 * s; h = 96 * s; w = w * s
    return (f'<g><path d="M{x-w/2} {y-h} l{d} {-d*.58:.0f} h{w} l{-d} {d*.58:.0f} Z" fill="{tren}" '
            f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x+w/2} {y-h} l{d} {-d*.58:.0f} v{14*s:.0f} l{-d} {d*.58:.0f} Z" fill="{ben}" '
            f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{14*s:.0f}" fill="{mau}" '
            f'stroke="{NET}" stroke-width="5"/>'
            f'<rect x="{x-w/2+10*s}" y="{y-h+14*s}" width="{12*s:.0f}" height="{h-14*s:.0f}" '
            f'fill="{ben}" stroke="{NET}" stroke-width="5"/>'
            f'<rect x="{x+w/2-22*s}" y="{y-h+14*s}" width="{12*s:.0f}" height="{h-14*s:.0f}" '
            f'fill="{ben}" stroke="{NET}" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y+3}" rx="{w*.56:.0f}" ry="{10*s:.0f}" fill="#000" opacity=".2"/></g>')

def may_tinh(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-52 0 h104 l10 10 h-124 Z" fill="#8d949b" stroke="{NET}" stroke-width="5" '
            f'stroke-linejoin="round"/>'
            f'<rect x="-58" y="-74" width="116" height="74" rx="6" fill="#39414c" stroke="{NET}" stroke-width="6"/>'
            f'<rect x="-50" y="-66" width="100" height="58" rx="3" fill="#7fb4cc"/>'
            f'<path d="M-42 -56 h58 M-42 -44 h74 M-42 -32 h48 M-42 -20 h66" stroke="#dbeef5" stroke-width="5"/>'
            f'<path d="M-50 -66 l34 58" stroke="#fff" stroke-width="9" opacity=".22"/></g>')

def ghe_xoay(x, y, s=1.0, mau='#3d4654'):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="0" cy="2" rx="46" ry="10" fill="#000" opacity=".2"/>'
            f'<path d="M-40 0 L0 -34 L40 0" fill="none" stroke="{NET}" stroke-width="6" stroke-linecap="round"/>'
            f'<rect x="-6" y="-78" width="12" height="46" fill="#6b7480" stroke="{NET}" stroke-width="5"/>'
            f'<rect x="-46" y="-98" width="92" height="26" rx="8" fill="{mau}" stroke="{NET}" stroke-width="6"/>'
            f'<path d="M-42 -98 q-8 -74 42 -74 q50 0 42 74 Z" fill="{mau}" stroke="{NET}" '
            f'stroke-width="6" stroke-linejoin="round"/></g>')

def tu_ho_so(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M62 -206 l26 -16 v206 l-26 16 Z" fill="#7e6a52" stroke="{NET}" stroke-width="5" '
            f'stroke-linejoin="round"/>'
            f'<path d="M-62 -206 l26 -16 h124 l-26 16 Z" fill="#b39a79" stroke="{NET}" stroke-width="5" '
            f'stroke-linejoin="round"/>'
            f'<rect x="-62" y="-206" width="124" height="206" fill="#a08860" stroke="{NET}" stroke-width="6"/>'
            f'<g stroke="{NET}" stroke-width="5" fill="none">'
            f'<path d="M-62 -140 h124"/><path d="M-62 -74 h124"/></g>'
            f'<g fill="#5f5141" stroke="{NET}" stroke-width="4">'
            f'<rect x="-18" y="-182" width="36" height="9" rx="4"/>'
            f'<rect x="-18" y="-116" width="36" height="9" rx="4"/>'
            f'<rect x="-18" y="-50" width="36" height="9" rx="4"/></g>'
            f'<ellipse cx="0" cy="4" rx="70" ry="12" fill="#000" opacity=".2"/></g>')

def cay_canh(x, y, s=1.0):
    la = ''
    for g, l in ((-54, 70), (-30, 104), (0, 124), (30, 104), (54, 70)):
        la += (f'<path d="M0 -46 C{g*.5:.0f} {-46-l*.5:.0f} {g*1.25:.0f} {-46-l*.86:.0f} {g:.0f} {-46-l:.0f} '
               f'C{g*.52:.0f} {-46-l*.74:.0f} {g*.2:.0f} {-46-l*.34:.0f} 0 -46 Z" '
               f'fill="#4f9a52" stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
               f'<path d="M0 -46 Q{g*.6:.0f} {-46-l*.62:.0f} {g*.94:.0f} {-46-l*.95:.0f}" '
               f'fill="none" stroke="#3c7d40" stroke-width="3.5"/>')
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="0" cy="4" rx="42" ry="9" fill="#000" opacity=".2"/>'
            f'<path d="M-34 -52 h68 l-9 52 h-50 Z" fill="#c47a53" stroke="{NET}" stroke-width="6" '
            f'stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-52" rx="34" ry="8" fill="#d89067" stroke="{NET}" stroke-width="5"/>'
            f'{la}</g>')

def bang_treo(x, y, w=260, h=150, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M{w/2} {-h} l14 -9 v{h} l-14 9 Z" fill="#00000044"/>'
            f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="6" fill="#f3efe4" '
            f'stroke="{NET}" stroke-width="6"/>'
            f'<path d="M{-w/2+22} {-h+34} h{w-60} M{-w/2+22} {-h+64} h{w-110} M{-w/2+22} {-h+94} h{w-80}" '
            f'stroke="#a8b2bb" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{-w/2+22} {-h+124} h{w-150}" stroke="#d4504f" stroke-width="7" stroke-linecap="round"/></g>')
