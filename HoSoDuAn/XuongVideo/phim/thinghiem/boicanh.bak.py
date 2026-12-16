# -*- coding: utf-8 -*-
"""13 boi canh 2.5D: san phoi canh tu ve diem xa, do dac co khoi, bong do tren san.
Moi boi canh dung dung voi loi dang doc (luat anh Truong 16/12/2026)."""
import math
import khonggian as K
NET = K.NET

def _troi(tren, duoi, cao=330):
    # LUON phu kin 1600x900 truoc, roi moi ve dai gradient -> khong bao gio lo nen den
    return (f'<rect width="1600" height="900" fill="{duoi}"/>'
            f'<defs><linearGradient id="g_{tren[1:]}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{tren}"/><stop offset="1" stop-color="{duoi}"/></linearGradient></defs>'
            f'<rect width="1600" height="{cao}" fill="url(#g_{tren[1:]})"/>')

def _van(i=0):
    """Van nen mịn phu kin khung: mat gan nhu khong thay, nhung may quay dich
    la pixel doi -> het khung chet (luat do tu 33.000 khung)."""
    return (f'<defs><pattern id="v{i}" width="14" height="14" patternUnits="userSpaceOnUse">'
            f'<circle cx="4" cy="4" r="2.6" fill="#000" opacity=".055"/>'
            f'<circle cx="9.5" cy="8.5" r="1.9" fill="#fff" opacity=".10"/>'
            f'<path d="M0 13.5 h14" stroke="#000" stroke-width="1.1" opacity=".035"/>'
            f'<path d="M13.5 0 v14" stroke="#000" stroke-width="1.1" opacity=".028"/>'
            f'</pattern></defs>'
            f'<rect x="-120" y="-120" width="1840" height="1140" fill="url(#v{i})"/>')

def _roi():
    return ('<defs><radialGradient id="roi" cx="50%" cy="30%" r="78%">'
            '<stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#1d2733" stop-opacity=".33"/></radialGradient></defs>'
            '<rect width="1600" height="900" fill="url(#roi)"/>')

def _cua_so(x, y, w=150, h=120, kinh='#a8d8e6'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{kinh}" stroke="{NET}" stroke-width="7"/>'
            f'<path d="M{x+w/2} {y} v{h} M{x} {y+h/2} h{w}" stroke="{NET}" stroke-width="6"/>'
            f'<path d="M{x+10} {y+12} l{w*.4:.0f} {h*.4:.0f}" stroke="#fff" stroke-width="7" opacity=".5"/>')

# ---------------------------------------------------------------- 1. GIANG DUONG
def giang_duong(t=0.0):
    ban = ''
    for i, (z, n) in enumerate(((.78, 7), (.52, 6), (.24, 5), (.02, 4))):
        y = K.diem(0, z)[1]
        s = 1 - z * .78
        ban += (f'<path d="M{K.diem(-480, z)[0]:.0f} {y-54*s:.0f} h{(K.diem(2080,z)[0]-K.diem(-480,z)[0]):.0f} '
                f'v{16*s:.0f} h{-(K.diem(2080,z)[0]-K.diem(-480,z)[0]):.0f} Z" fill="#b98b5e" '
                f'stroke="{NET}" stroke-width="{4*s+2:.1f}"/>')
    return (_troi('#e6ddcc', '#f2ebdd') + K.tuong_sau(330, 330, '#e3d9c4', '#cfc3a9')
            + f'<rect x="420" y="70" width="760" height="190" rx="8" fill="#3c5e4c" stroke="{NET}" stroke-width="8"/>'
            + f'<path d="M470 120 h300 M470 160 h420 M470 200 h260" stroke="#dfe8dd" stroke-width="8" stroke-linecap="round"/>'
            + K.san_gach(0, 1, '#ded3bd', '#c7baa3', 26, 17) + ban
            + K.cay_canh(96, 668, .9) + K.cay_canh(1504, 668, .9) + _van(0))

# ---------------------------------------------------------------- 2. PHONG TRO
def phong_tro(t=0.0):
    return (_troi('#d8cbb4', '#e8dcc6') + K.tuong_sau(330, 330, '#d9cdb5', '#c2b49a')
            + _cua_so(680, 92, 240, 160, '#bcd9e6')
            + f'<path d="M180 96 h260 v150 h-260 Z" fill="#c9b79a" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M200 130 h220 M200 170 h180 M200 210 h200" stroke="#a8977c" stroke-width="7"/>'
            + K.san_gach(0, 1, '#d8c9af', '#c0b096', 24, 15)
            # giuong, noi com, quat cu, chau quan ao
            + K.hop(1120, 580, 360, 92, 54, '#9e7f5f', '#7c6147', '#b89573')
            + f'<rect x="1150" y="548" width="150" height="56" rx="12" fill="#e4e0d2" stroke="{NET}" stroke-width="6"/>'
            + K.hop(190, 616, 128, 70, 36, '#8f9aa3', '#6f7a84', '#a8b2bb')
            + f'<circle cx="254" cy="594" r="34" fill="#cfd8de" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M254 594 l24 -14 M254 594 l-6 28 M254 594 l-22 -16" stroke="{NET}" stroke-width="5"/>'
            + K.hop(560, 646, 108, 56, 30, '#5f8fa8', '#49708a', '#79a8bd') + _van(1))

# ---------------------------------------------------------------- 3. BENH VIEN
def benh_vien(t=0.0):
    return (_troi('#dfeaef', '#eef5f7') + K.tuong_sau(330, 330, '#e8f0f3', '#cfdde3')
            + f'<rect x="640" y="86" width="320" height="120" rx="8" fill="#fff" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M800 110 v72 M764 146 h72" stroke="#d4504f" stroke-width="18" stroke-linecap="round"/>'
            + _cua_so(206, 108, 170, 130, '#cfe6ef') + _cua_so(1226, 108, 170, 130, '#cfe6ef')
            + K.san_gach(0, 1, '#d5dde1', '#bcc7cc', 26, 17)
            # giuong benh, man hinh, tu thuoc
            + K.hop(1130, 596, 330, 86, 48, '#eef2f4', '#cdd6da', '#ffffff')
            + f'<rect x="1250" y="516" width="118" height="54" rx="10" fill="#dfe8ec" stroke="{NET}" stroke-width="6"/>'
            + f'<rect x="1206" y="440" width="12" height="160" fill="#9aa5ab" stroke="{NET}" stroke-width="5"/>'
            + f'<rect x="1182" y="400" width="60" height="46" rx="6" fill="#48535f" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M1192 424 l10 -12 l8 20 l10 -26 l10 18 h6" stroke="#6fe08a" stroke-width="4" fill="none"/>'
            + K.tu_ho_so(190, 600, .64) + _van(2))

# ---------------------------------------------------------------- 4. VAN PHONG
def van_phong(t=0.0):
    return (_troi('#cfd9e2', '#eaf0f4') + K.tuong_sau(330, 330, '#dde5ec', '#c3cfd8')
            + f'<rect x="520" y="52" width="560" height="248" rx="6" fill="#a9d4e8" stroke="{NET}" stroke-width="8"/>'
            + f'<g stroke="{NET}" stroke-width="6"><path d="M800 52 v248"/><path d="M520 176 h560"/></g>'
            + '<g opacity=".5"><rect x="560" y="150" width="62" height="26" fill="#8fa8bb"/>'
              '<rect x="646" y="118" width="54" height="58" fill="#7e97aa"/>'
              '<rect x="846" y="132" width="70" height="44" fill="#8fa8bb"/>'
              '<rect x="942" y="106" width="58" height="70" fill="#7e97aa"/></g>'
            + f'<path d="M530 62 l118 108" stroke="#fff" stroke-width="16" opacity=".42"/>'
            + K.bang_treo(226, 276, 262, 150) + K.tu_ho_so(1404, 300, .76)
            + K.san_gach(0, 1, '#c2cdd8', '#aab6c2', 26, 17)
            + K.ban_lam_viec(470, 388, 240, .6) + K.may_tinh(454, 332, .56) + K.ghe_xoay(470, 404, .5)
            + K.ban_lam_viec(1122, 388, 240, .6) + K.may_tinh(1138, 332, .56) + K.ghe_xoay(1122, 404, .5)
            + K.ban_lam_viec(362, 648, 390, .98) + K.may_tinh(338, 558, .9)
            + K.ban_lam_viec(1246, 648, 390, .98) + K.may_tinh(1270, 558, .9)
            + K.cay_canh(82, 670, .96) + K.cay_canh(1516, 408, .68) + _van(3))

# ---------------------------------------------------------------- 5. SAN BAY
def san_bay(t=0.0):
    may = ''.join(f'<ellipse cx="{(i*520 + t*9) % 2000 - 220:.0f}" cy="{66 + (i%2)*40}" '
                  f'rx="{64+(i%3)*20}" ry="{26+(i%2)*8}" fill="#fff" opacity=".9"/>' for i in range(5))
    return (_troi('#8cc8e8', '#dcedf5') + may
            + f'<path d="M0 330 h1600" stroke="{NET}" stroke-width="6"/>'
            # may bay ngoai cua kinh
            + f'<g transform="translate(1080 196) scale(.78)">'
              f'<path d="M-150 0 q40 -30 150 -30 q110 0 150 24 q-40 20 -150 20 q-110 0 -150 -14 Z" '
              f'fill="#eef2f5" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
              f'<path d="M-20 -8 l-66 -58 h32 l86 52 Z" fill="#cdd8de" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
              f'<path d="M-40 10 l-40 44 h26 l56 -38 Z" fill="#cdd8de" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
              f'<circle cx="104" cy="-4" r="11" fill="#9fc4d8" stroke="{NET}" stroke-width="5"/></g>'
            + f'<rect y="286" width="1600" height="46" fill="#9aa7ae" stroke="{NET}" stroke-width="6"/>'
            + K.san_gach(0, 1, '#cdd4d8', '#b2bbc0', 26, 17)
            # bang gio bay + vali
            + f'<rect x="90" y="332" width="330" height="128" rx="8" fill="#2f3b48" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M120 372 h150 M120 404 h220 M120 436 h180" stroke="#f0c04a" stroke-width="9" stroke-linecap="round"/>'
            + K.hop(1140, 648, 130, 170, 40, '#c75f5f', '#9c4848', '#dd8080')
            + f'<path d="M1180 478 v-40 h50 v40" fill="none" stroke="{NET}" stroke-width="7"/>'
            + K.hop(560, 666, 104, 134, 32, '#4a7fa8', '#376183', '#6ba0c8') + _van(4))

# ---------------------------------------------------------------- 6. BUA COM
def bua_com(t=0.0):
    hoi = ''.join(f'<circle cx="{800 + math.sin(t*1.4+i)*14:.0f}" cy="{540 - ((t*32+i*34) % 110):.0f}" '
                  f'r="{9 + ((t*32+i*34) % 110)*.14:.0f}" fill="#fff" opacity="{.5 - ((t*32+i*34)%110)*.004:.2f}"/>'
                  for i in range(4))
    return (_troi('#e9dcc2', '#f3e9d6') + K.tuong_sau(330, 330, '#e0d2b8', '#c9b99c')
            + _cua_so(1200, 96, 200, 150, '#bcd9e6')
            + f'<rect x="200" y="100" width="190" height="140" rx="8" fill="#b08858" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M295 100 v140" stroke="{NET}" stroke-width="6"/>'
            + K.san_gach(0, 1, '#dcc6a6', '#c3ac8c', 24, 15)
            # mam com tron + bat dua
            + K.hop(620, 626, 360, 90, 52, '#a8794e', '#845c38', '#c0946a')
            + f'<ellipse cx="800" cy="598" rx="150" ry="40" fill="#e8dcc0" stroke="{NET}" stroke-width="7"/>'
            + f'<ellipse cx="800" cy="588" rx="58" ry="20" fill="#fff" stroke="{NET}" stroke-width="6"/>'
            + f'<ellipse cx="700" cy="600" rx="34" ry="13" fill="#fff" stroke="{NET}" stroke-width="5"/>'
            + f'<ellipse cx="900" cy="600" rx="34" ry="13" fill="#fff" stroke="{NET}" stroke-width="5"/>'
            + hoi + K.cay_canh(1498, 664, .84) + _van(5))

# ---------------------------------------------------------------- 7. NHA RIENG
def nha_rieng(t=0.0):
    return (_troi('#e4dcd0', '#f0eae1') + K.tuong_sau(330, 330, '#e6ddd0', '#ccc0ae')
            + _cua_so(1150, 86, 230, 170, '#bcd9e6')
            + K.bang_treo(300, 266, 230, 140)
            + K.san_gach(0, 1, '#dcc7ad', '#c4b094', 24, 15)
            # sofa, ban tra, den dung, ke sach
            + K.hop(540, 648, 430, 108, 56, '#7f8fa0', '#64717f', '#9aa9b8')
            + f'<path d="M330 540 q0 -40 44 -40 h374 q44 0 44 40" fill="#8fa0b2" stroke="{NET}" stroke-width="7"/>'
            + f'<ellipse cx="1010" cy="672" rx="106" ry="26" fill="#a8794e" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M966 680 v44 M1054 680 v44" stroke="{NET}" stroke-width="7" stroke-linecap="round"/>'
            + f'<path d="M1300 700 v-180" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M1254 520 h92 l-14 -58 h-64 Z" fill="#e8d089" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
            + K.tu_ho_so(140, 652, .72) + _van(6))

# ---------------------------------------------------------------- 8. TRUONG HOC
def truong_hoc(t=0.0):
    return (_troi('#9fd6ea', '#dff0f7')
            # day nha hoc 2 tang, co chieu sau
            + f'<path d="M180 300 v-220 h760 v220" fill="#f0d9a8" stroke="{NET}" stroke-width="8"/>'
            + f'<path d="M160 110 h800 l-34 -44 h-732 Z" fill="#c4553f" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
            + ''.join(_cua_so(236 + i*170, 142, 112, 92, '#bcd9e6') for i in range(4))
            + f'<path d="M1000 300 v-130 h420 v130" fill="#e8cf9c" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M980 170 h460 l-28 -36 h-404 Z" fill="#b84d3a" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
            + f'<path d="M0 330 h1600" stroke="{NET}" stroke-width="6"/>'
            + K.san_gach(0, 1, '#c9c0a8', '#aea68f', 26, 17)
            # cot co + ghe da + cay
            + f'<path d="M1290 640 v-260" stroke="{NET}" stroke-width="9"/>'
            + f'<path d="M1296 384 h92 l-18 30 l18 30 h-92 Z" fill="#d4403f" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
            + f'<path d="M1322 404 l10 16 l18 2 l-14 12 l5 18 l-19 -10 l-19 10 l5 -18 l-14 -12 l18 -2 Z" fill="#f5c518"/>'
            + K.hop(180, 646, 230, 44, 34, '#9e8a6c', '#7d6c52', '#b8a383')
            + K.cay_canh(1510, 672, 1.0) + K.cay_canh(60, 672, .86) + _van(7))

# ---------------------------------------------------------------- 9. DAM CUOI
def dam_cuoi(t=0.0):
    tim = ''.join(f'<path d="M{150+i*190} {120 + math.sin(t*1.2+i)*7:.0f} '
                  f'q-16 -20 -30 -6 q-12 12 30 40 q42 -28 30 -40 q-14 -14 -30 6 Z" '
                  f'fill="{"#e88ca0" if i%2 else "#f3b3c0"}" stroke="{NET}" stroke-width="4"/>' for i in range(8))
    return (_troi('#f3d9e2', '#fbeef2')
            # phong cuoi: man do, chu HY, hoa
            + f'<rect y="0" width="1600" height="330" fill="#e8c3cf"/>'
            + f'<path d="M0 0 q90 150 0 300 M1600 0 q-90 150 0 300" fill="#d4879c" stroke="{NET}" stroke-width="7"/>'
            + f'<rect x="620" y="64" width="360" height="160" rx="12" fill="#c6354f" stroke="{NET}" stroke-width="8"/>'
            + f'<text x="800" y="178" text-anchor="middle" font-family="BVP,sans-serif" font-size="92" fill="#f5d87a">HỶ</text>'
            + tim + f'<path d="M0 330 h1600" stroke="{NET}" stroke-width="6"/>'
            + K.san_gach(0, 1, '#d8bfc6', '#bda2ab', 24, 15)
            # ban tiec + banh cuoi
            + K.hop(1120, 636, 330, 92, 50, '#f0e4e8', '#cdbcc2', '#ffffff')
            + f'<path d="M1210 604 h150 v-44 h-150 Z M1236 560 h98 v-38 h-98 Z" fill="#fff" stroke="{NET}" stroke-width="6"/>'
            + f'<circle cx="1285" cy="512" r="10" fill="#e07a90" stroke="{NET}" stroke-width="4"/>'
            + K.cay_canh(120, 668, .9) + _van(8))

# ---------------------------------------------------------------- 10. TOA AN
def toa_an(t=0.0):
    return (_troi('#cdc6bc', '#e2dcd3') + K.tuong_sau(330, 330, '#d4ccc0', '#b9b0a2')
            + f'<rect x="600" y="70" width="400" height="180" rx="6" fill="#a99884" stroke="{NET}" stroke-width="8"/>'
            + f'<path d="M800 96 v128 M740 120 h120 M716 120 l-24 54 h48 Z M884 120 l24 54 h-48 Z" '
              f'fill="#d9cdb8" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
            + K.san_gach(0, 1, '#d3c9ba', '#bbb1a2', 24, 15)
            # ban toa cao + hai ghe hai ben (xa nhau)
            + K.hop(620, 470, 360, 92, 48, '#7a6248', '#5c4935', '#96795a')
            + K.hop(170, 660, 170, 62, 36, '#8a7458', '#6b5942', '#a68b69')
            + K.hop(1266, 660, 170, 62, 36, '#8a7458', '#6b5942', '#a68b69')
            # to giay ly hon tren ban
            + f'<rect x="742" y="436" width="116" height="48" rx="4" fill="#fff" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M760 454 h80 M760 470 h56" stroke="#9aa5ab" stroke-width="5"/>' + _van(9))

# ---------------------------------------------------------------- 11. CONG VIEN
def cong_vien(t=0.0):
    la = ''.join(f'<ellipse cx="{(i*230 + t*26) % 1800 - 100:.0f}" '
                 f'cy="{330 + math.sin(t*1.3+i)*48 + ((t*20+i*60) % 300):.0f}" rx="11" ry="7" '
                 f'fill="#c98a4a" opacity=".8" transform="rotate({(t*54+i*40)%360} {(i*230+t*26)%1800-100:.0f} 420)"/>'
                 for i in range(7))
    return (_troi('#8fcfe8', '#dff0f7')
            + f'<path d="M-40 300 q220 -140 440 -44 q190 78 400 -22 q200 -96 420 6 q180 90 420 -14 v370 H-40 Z" '
              f'fill="#7fb86a" stroke="#5f9b4e" stroke-width="5"/>'
            + f'<path d="M0 330 h1600" stroke="{NET}" stroke-width="5" opacity=".4"/>'
            + K.san_gach(0, 1, '#b7c99e', '#9db185', 24, 15)
            # ho nuoc + ghe da + cay to
            + f'<ellipse cx="1180" cy="512" rx="300" ry="62" fill="#79b8cc" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M980 506 q50 -9 100 0 t100 0 t100 0" fill="none" stroke="#d6eef4" stroke-width="5"/>'
            + K.hop(226, 626, 250, 46, 36, '#9e8a6c', '#7d6c52', '#b8a383')
            + f'<path d="M250 672 v44 M430 672 v44" stroke="{NET}" stroke-width="7" stroke-linecap="round"/>'
            + K.cay_canh(96, 664, 1.25) + K.cay_canh(1512, 656, 1.1) + la + _van(10))

# ---------------------------------------------------------------- 12. BANG DIEM
def bang_diem(t=0.0):
    sao = ''.join(f'<circle cx="{(i*167+83)%1560+20}" cy="{(i*97+41)%260+20}" r="{1.6+(i%3)*.8}" '
                  f'fill="#f0b63c" opacity="{.28+((math.sin(t*2+i)+1)/2)*.42:.2f}"/>' for i in range(26))
    return (_troi('#cfe4f2', '#eaf4fb', 420) + sao
            + f'<path d="M0 470 h1600" stroke="#9fc0d8" stroke-width="4" opacity=".7"/>'
            + K.san_gach(0, 1, '#dbe9f3', '#c2d8e8', 26, 17)
            + f'<circle cx="800" cy="300" r="250" fill="#fff" opacity=".45"/>' + _van(11))

# ---------------------------------------------------------------- 13. KET
def ket(t=0.0):
    anh = ''.join(f'<circle cx="{(i*211+105)%1560+20}" cy="{(i*83+37)%300+20}" r="{2+(i%3)}" '
                  f'fill="#ffe9a8" opacity="{.35+((math.sin(t*1.6+i)+1)/2)*.45:.2f}"/>' for i in range(22))
    return (_troi('#f0b26a', '#f6dfb8', 420) + anh
            + f'<circle cx="800" cy="236" r="86" fill="#ffd98a" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M-40 420 q220 -96 440 -30 q190 58 400 -16 q200 -72 420 4 q180 66 420 -10 v480 H-40 Z" '
              f'fill="#c98f5c" stroke="{NET}" stroke-width="6"/>'
            + K.san_gach(.1, 1, '#d8a873', '#bd8f5e', 22, 14) + _van(12))

BOI_CANH = {'giang_duong': giang_duong, 'phong_tro': phong_tro, 'benh_vien': benh_vien,
            'van_phong': van_phong, 'san_bay': san_bay, 'bua_com': bua_com,
            'nha_rieng': nha_rieng, 'truong_hoc': truong_hoc, 'dam_cuoi': dam_cuoi,
            'toa_an': toa_an, 'cong_vien': cong_vien, 'bang_diem': bang_diem, 'ket': ket}
