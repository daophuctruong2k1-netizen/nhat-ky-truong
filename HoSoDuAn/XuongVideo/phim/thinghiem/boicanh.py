# -*- coding: utf-8 -*-
"""13 boi canh 2.5D, moi canh bay bien do dac nhu phong that
(luat anh Truong 16/12/2026: noi den cai gi thi dung dung cai do)."""
import math
import khonggian as K
import dodac as V
NET = K.NET

def _troi(tren, duoi, cao=330):
    return (f'<rect width="1600" height="900" fill="{duoi}"/>'
            f'<defs><linearGradient id="g_{tren[1:]}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{tren}"/><stop offset="1" stop-color="{duoi}"/></linearGradient></defs>'
            f'<rect width="1600" height="{cao}" fill="url(#g_{tren[1:]})"/>')

def _van(i=0):
    return (f'<defs><pattern id="v{i}" width="14" height="14" patternUnits="userSpaceOnUse">'
            f'<circle cx="4" cy="4" r="2.6" fill="#000" opacity=".055"/>'
            f'<circle cx="9.5" cy="8.5" r="1.9" fill="#fff" opacity=".10"/>'
            f'<path d="M0 13.5 h14" stroke="#000" stroke-width="1.1" opacity=".035"/>'
            f'<path d="M13.5 0 v14" stroke="#000" stroke-width="1.1" opacity=".028"/>'
            f'</pattern></defs>'
            f'<rect x="-120" y="-120" width="1840" height="1140" fill="url(#v{i})"/>')

def _cua_so(x, y, w=170, h=132, kinh='#bcd9e6'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{kinh}" stroke="{NET}" stroke-width="7"/>'
            f'<path d="M{x+w/2} {y} v{h} M{x} {y+h/2} h{w}" stroke="{NET}" stroke-width="6"/>'
            f'<path d="M{x+10} {y+12} l{w*.38:.0f} {h*.38:.0f}" stroke="#fff" stroke-width="8" opacity=".5"/>')

def _chan_tuong(mau='#b8a98e'):
    return f'<rect y="306" width="1600" height="26" fill="{mau}" stroke="{NET}" stroke-width="5"/>'

# ============================ 1. GIANG DUONG ============================
def giang_duong(t=0.0):
    ban = ''
    for z, n in ((.74, 7), (.48, 6), (.22, 5)):
        y = K.diem(0, z)[1]; s = 1 - z * .62
        xl = K.diem(-480, z)[0]; xr = K.diem(2080, z)[0]
        ban += (f'<path d="M{xl:.0f} {y-58*s:.0f} h{xr-xl:.0f} v{18*s:.0f} h{-(xr-xl):.0f} Z" '
                f'fill="#b98b5e" stroke="{NET}" stroke-width="{4*s+2:.1f}"/>'
                f'<path d="M{xl:.0f} {y-40*s:.0f} h{xr-xl:.0f}" stroke="#8d6a46" stroke-width="{3*s+1:.1f}"/>')
    return (_troi('#e6ddcc', '#f2ebdd') + K.tuong_sau(330, 330, '#e8dec9', '#d2c6ac') + _chan_tuong()
            + f'<rect x="400" y="60" width="800" height="200" rx="8" fill="#3c5e4c" stroke="{NET}" stroke-width="8"/>'
            + f'<path d="M448 108 h300 M448 150 h440 M448 192 h260" stroke="#dfe8dd" stroke-width="9" stroke-linecap="round"/>'
            + f'<rect x="392" y="256" width="816" height="16" fill="#8d7152" stroke="{NET}" stroke-width="5"/>'
            + V.bang_trang(1250, 84, 240, 140, .9) + V.dong_ho(190, 130, 1.0)
            + V.den_tran(520, 0, 1.0) + V.den_tran(1080, 0, 1.0)
            + K.san_gach(0, 1, '#ded3bd', '#c7baa3', 26, 17) + ban
            + V.ban_vp(640, 500, .62) + V.cay_canh(86, 690, 1.0) + V.cay_canh(1516, 684, .92)
            + _van(0))

# ============================ 2. PHONG TRO ============================
def phong_tro(t=0.0):
    day = ''.join(f'<path d="M{300+i*58} 118 v{30+(i%3)*14}" stroke="{NET}" stroke-width="4"/>'
                  f'<rect x="{292+i*58}" y="{146+(i%3)*14}" width="34" height="46" rx="4" '
                  f'fill="{["#c98a9a","#7f9ab5","#d9b06a","#8aa882"][i%4]}" stroke="{NET}" stroke-width="4"/>'
                  for i in range(6))
    return (_troi('#dccfb8', '#eadeca') + K.tuong_sau(330, 330, '#ddd1b9', '#c4b69b') + _chan_tuong('#a89a7e')
            + _cua_so(1180, 96, 200, 150) + V.rem(1150, 260, 1.0, '#c98a9a')
            + f'<path d="M292 118 h320" stroke="{NET}" stroke-width="5"/>' + day
            + V.dong_ho(150, 150, .8) + V.tranh(640, 110, 130, 96, 1.0)
            + V.den_tran(820, 0, .85)
            + K.san_gach(0, 1, '#d8c9af', '#c0b096', 24, 15)
            + V.giuong(1080, 620, 1.0) + V.tu_bep(170, 596, .78) + V.chan_bat(520, 540, .6)
            + V.quat_cay(700, 700, .8)
            + f'<ellipse cx="398" cy="712" rx="54" ry="22" fill="#5f8fa8" stroke="{NET}" stroke-width="6"/>'
            + f'<ellipse cx="398" cy="700" rx="54" ry="22" fill="#79a8bd" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M352 700 q46 -26 92 0" fill="none" stroke="#cfe0e8" stroke-width="7"/>'
            + V.coc(912, 702, .9, '#d9822b')
            + _van(1))

# ============================ 3. BENH VIEN ============================
def benh_vien(t=0.0):
    nhip = ' '.join(f'l{10} {-14 if i%3==1 else (16 if i%3==2 else 0)}' for i in range(9))
    return (_troi('#dfeaef', '#eef5f7') + K.tuong_sau(330, 330, '#e9f1f4', '#cfdde3') + _chan_tuong('#b4c3c9')
            + f'<rect x="660" y="80" width="280" height="110" rx="8" fill="#fff" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M800 102 v66 M768 135 h64" stroke="#d4504f" stroke-width="17" stroke-linecap="round"/>'
            + _cua_so(200, 104, 180, 136, '#d2e8f0') + _cua_so(1220, 104, 180, 136, '#d2e8f0')
            + f'<rect x="420" y="112" width="180" height="46" rx="6" fill="#4a7fa8" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M444 136 h96 M560 128 l22 8 l-22 8 Z" stroke="#fff" fill="#fff" stroke-width="7"/>'
            + V.den_tran(620, 0, .8) + V.den_tran(1000, 0, .8)
            + K.san_gach(0, 1, '#dfe6ea', '#c6d0d5', 26, 17)
            + V.giuong(1030, 630, 1.05)
            + f'<path d="M980 620 v-190" stroke="{NET}" stroke-width="7"/>'          # coc truyen
            + f'<path d="M952 430 h56 v64 q-28 20 -56 0 Z" fill="#cfe8f2" stroke="{NET}" stroke-width="5"/>'
            + f'<path d="M980 494 q-14 54 8 120" fill="none" stroke="#9fb6c4" stroke-width="4"/>'
            + f'<rect x="1366" y="452" width="96" height="74" rx="7" fill="#39414c" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M1378 500 {nhip}" fill="none" stroke="#6fe08a" stroke-width="4.5"/>'
            + f'<path d="M1414 526 v98" stroke="{NET}" stroke-width="8"/>'
            + V.tu_ho_so(130, 640, .74) + V.ghe_cho(330, 690, 3, .8) + V.cay_canh(1530, 700, .8)
            + _van(2))

# ============================ 4. VAN PHONG ============================
def van_phong(t=0.0):
    toa = '<g opacity=".55">' + ''.join(
        f'<rect x="{540+i*70}" y="{96+(i%3)*34}" width="{54}" height="{150-(i%3)*30}" '
        f'fill="{"#8fa8bb" if i%2 else "#7e97aa"}"/>' for i in range(8)) + '</g>'
    return (_troi('#cfd9e2', '#eaf0f4') + K.tuong_sau(330, 330, '#dde6ed', '#c3cfd8')
            + f'<rect x="500" y="48" width="600" height="258" rx="6" fill="#aedaee" stroke="{NET}" stroke-width="8"/>'
            + toa
            + f'<g stroke="{NET}" stroke-width="6"><path d="M800 48 v258"/><path d="M500 177 h600"/></g>'
            + f'<path d="M512 58 l126 112" stroke="#fff" stroke-width="17" opacity=".45"/>'
            + _chan_tuong('#aab6c2')
            + V.bang_trang(170, 92, 250, 146, 1.0) + V.lich(1230, 96, 1.0)
            + V.den_tran(400, 0, .8) + V.den_tran(800, 0, .8) + V.den_tran(1200, 0, .8)
            + K.san_gach(0, 1, '#c6d1db', '#aeb9c4', 26, 17)
            # day ban xa
            + V.ban_vp(430, 452, .58) + V.may_tinh(452, 392, .54) + V.ghe_xoay(500, 470, .5)
            + V.ban_vp(980, 452, .58) + V.may_tinh(1002, 392, .54) + V.ghe_xoay(1050, 470, .5)
            # day ban gan
            + V.ban_vp(170, 650, .92) + V.may_tinh(206, 556, .86) + V.chong_giay(400, 644, .9)
            + V.ban_vp(1056, 650, .92) + V.may_tinh(1092, 556, .86) + V.coc(1300, 646, .9)
            + V.ghe_xoay(300, 700, .82) + V.ghe_xoay(1186, 700, .82)
            + V.tu_ho_so(1430, 630, .86) + V.may_in(1430, 452, .6)
            + V.cay_nuoc(60, 630, .82) + V.cay_canh(700, 706, .9)
            + _van(3))

# ============================ 5. SAN BAY ============================
def san_bay(t=0.0):
    may = ''.join(f'<ellipse cx="{(i*520 + t*5) % 2000 - 220:.0f}" cy="{62 + (i%2)*38}" '
                  f'rx="{64+(i%3)*20}" ry="{25+(i%2)*8}" fill="#fff" opacity=".9"/>' for i in range(5))
    return (_troi('#8cc8e8', '#dcedf5') + may
            + f'<g transform="translate(1110 186) scale(.76)">'
              f'<path d="M-150 0 q40 -30 150 -30 q110 0 150 24 q-40 20 -150 20 q-110 0 -150 -14 Z" '
              f'fill="#eef2f5" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
              f'<path d="M-20 -8 l-66 -58 h32 l86 52 Z" fill="#cdd8de" stroke="{NET}" stroke-width="6"/>'
              f'<path d="M-40 10 l-40 44 h26 l56 -38 Z" fill="#cdd8de" stroke="{NET}" stroke-width="6"/>'
              f'<circle cx="104" cy="-4" r="11" fill="#9fc4d8" stroke="{NET}" stroke-width="5"/></g>'
            + f'<rect y="282" width="1600" height="50" fill="#9aa7ae" stroke="{NET}" stroke-width="6"/>'
            # vach kinh nha ga
            + ''.join(f'<path d="M{i*200} 0 v282" stroke="#b9ccd8" stroke-width="7" opacity=".7"/>' for i in range(9))
            + K.san_gach(0, 1, '#d7dee2', '#bfc8cd', 26, 17)
            + f'<rect x="70" y="372" width="360" height="140" rx="8" fill="#2f3b48" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M100 414 h150 M100 448 h230 M100 482 h186" stroke="#f0c04a" stroke-width="9" stroke-linecap="round"/>'
            + f'<path d="M352 414 h48 M352 448 h48 M352 482 h48" stroke="#8fd8a0" stroke-width="9"/>'
            + V.ghe_cho(560, 654, 4, .92)
            # vali
            + f'<rect x="1086" y="534" width="128" height="166" rx="12" fill="#c75f5f" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M1120 534 v-44 h60 v44" fill="none" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M1086 600 h128" stroke="#9c4848" stroke-width="6"/>'
            + f'<circle cx="1108" cy="706" r="9" fill="{NET}"/><circle cx="1192" cy="706" r="9" fill="{NET}"/>'
            + f'<rect x="1270" y="590" width="100" height="116" rx="10" fill="#4a7fa8" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M1296 590 v-32 h48 v32" fill="none" stroke="{NET}" stroke-width="6"/>'
            + V.cay_canh(1520, 700, .8) + _van(4))

# ============================ 6. BUA COM ============================
def bua_com(t=0.0):
    hoi = ''.join(f'<circle cx="{798 + math.sin(t*0.9+i)*11:.0f}" cy="{556 - ((t*18+i*34) % 110):.0f}" '
                  f'r="{8 + ((t*18+i*34) % 110)*.13:.0f}" fill="#fff" '
                  f'opacity="{.46 - ((t*18+i*34)%110)*.0036:.2f}"/>' for i in range(4))
    return (_troi('#e9dcc2', '#f3e9d6') + K.tuong_sau(330, 330, '#e2d4ba', '#cbbb9e') + _chan_tuong('#b09e80')
            + _cua_so(1230, 100, 190, 142) + V.rem(1200, 250, 1.0, '#d9b06a')
            + V.tranh(180, 104, 160, 116, 1.0) + V.dong_ho(470, 150, .9)
            + f'<rect x="620" y="96" width="220" height="34" rx="6" fill="#c6354f" stroke="{NET}" stroke-width="5"/>'
            + f'<text x="730" y="122" text-anchor="middle" font-family="BVP,sans-serif" font-size="23" '
              f'fill="#f5d87a">GIA ĐÌNH</text>'
            + V.den_tran(800, 0, 1.0)
            + K.san_gach(0, 1, '#dcc6a6', '#c3ac8c', 24, 15)
            + V.tu_bep(80, 520, .72) + V.chan_bat(430, 470, .56)
            + V.ban_an(610, 620, 1.0) + V.mam_com(800, 596, 1.0) + hoi
            + V.ghe_go(540, 672, .95) + V.ghe_go(1032, 672, .95, lat=True)
            + V.cay_canh(1510, 702, .82) + _van(5))

# ============================ 7. NHA RIENG ============================
def nha_rieng(t=0.0):
    return (_troi('#e6dece', '#f1ebe1') + K.tuong_sau(330, 330, '#e8dfd0', '#cfc3b0') + _chan_tuong('#b5a78f')
            + _cua_so(1160, 92, 220, 162) + V.rem(1130, 280, 1.0, '#9fb6c4')
            + V.tranh(250, 100, 180, 126, 1.0) + V.dong_ho(620, 146, 1.0)
            + f'<rect x="760" y="104" width="130" height="94" fill="#c9a876" stroke="{NET}" stroke-width="6"/>'
            + f'<rect x="772" y="116" width="106" height="70" fill="#e8d7bd"/>'
            + f'<circle cx="806" cy="146" r="13" fill="#bb8f6a"/><circle cx="846" cy="146" r="13" fill="#bb8f6a"/>'
            + V.den_tran(960, 0, .9)
            + K.san_gach(0, 1, '#dcc7ad', '#c4b094', 24, 15)
            + V.tham(760, 712, 300, 1.0, '#c2706a')
            + V.sofa(430, 614, 1.0) + V.ban_tra(770, 676, 1.0)
            + V.tivi(1120, 560, 1.0) + V.tu_ly(100, 470, .9) + V.gia_sach(1430, 500, .86)
            + V.quat_cay(1356, 706, .84) + V.cay_canh(40, 710, .8)
            + _van(6))

# ============================ 8. TRUONG HOC ============================
def truong_hoc(t=0.0):
    return (_troi('#9fd6ea', '#dff0f7')
            + f'<path d="M160 330 v-230 h800 v230" fill="#f2dcac" stroke="{NET}" stroke-width="8"/>'
            + f'<path d="M140 100 h840 l-36 -46 h-768 Z" fill="#c4553f" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
            + ''.join(_cua_so(206 + i*180, 134, 120, 96) for i in range(4))
            + f'<rect x="440" y="252" width="250" height="40" rx="5" fill="#2f4a3c" stroke="{NET}" stroke-width="5"/>'
            + f'<text x="565" y="281" text-anchor="middle" font-family="BVP,sans-serif" font-size="25" '
              f'fill="#f5d87a">TRƯỜNG</text>'
            + f'<path d="M1010 330 v-150 h420 v150" fill="#ead0a0" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M990 180 h460 l-30 -38 h-400 Z" fill="#b84d3a" stroke="{NET}" stroke-width="6"/>'
            + ''.join(_cua_so(1046 + i*150, 212, 108, 86) for i in range(2))
            + K.san_gach(0, 1, '#d2c9b1', '#b8b096', 26, 17)
            + f'<path d="M1300 646 v-280" stroke="{NET}" stroke-width="10"/>'
            + f'<path d="M1306 370 h100 l-20 32 l20 32 h-100 Z" fill="#d4403f" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
            + f'<path d="M1336 392 l11 18 l20 2 l-15 13 l5 20 l-21 -11 l-21 11 l5 -20 l-15 -13 l20 -2 Z" fill="#f5c518"/>'
            + V.ghe_go(180, 668, 1.1) + V.ghe_go(330, 668, 1.1)
            # xe dap
            + f'<g transform="translate(830 688)"><circle r="34" fill="none" stroke="{NET}" stroke-width="7"/>'
              f'<circle cx="96" r="34" fill="none" stroke="{NET}" stroke-width="7"/>'
              f'<path d="M0 0 l34 -44 h30 l32 44 M34 -44 l24 44 M64 -44 v-14 h22" fill="none" '
              f'stroke="#4a7fa8" stroke-width="7" stroke-linejoin="round"/></g>'
            + V.cay_canh(1520, 700, 1.1) + V.cay_canh(60, 706, .94) + _van(7))

# ============================ 9. DAM CUOI ============================
def dam_cuoi(t=0.0):
    tim = ''.join(f'<path d="M{140+i*186} {116 + math.sin(t*0.8+i)*5:.0f} q-16 -20 -30 -6 q-12 12 30 40 '
                  f'q42 -28 30 -40 q-14 -14 -30 6 Z" fill="{"#e88ca0" if i%2 else "#f3b3c0"}" '
                  f'stroke="{NET}" stroke-width="4"/>' for i in range(8))
    return (_troi('#f3d9e2', '#fbeef2')
            + f'<rect y="0" width="1600" height="330" fill="#eac6d2"/>'
            + f'<path d="M0 0 q90 160 0 330 M1600 0 q-90 160 0 330" fill="#d4879c" stroke="{NET}" stroke-width="7"/>'
            + f'<rect x="600" y="58" width="400" height="170" rx="12" fill="#c6354f" stroke="{NET}" stroke-width="8"/>'
            + f'<text x="800" y="178" text-anchor="middle" font-family="BVP,sans-serif" font-size="96" fill="#f5d87a">HỶ</text>'
            + tim + f'<path d="M0 330 h1600" stroke="{NET}" stroke-width="6"/>'
            + V.den_tran(330, 0, .8) + V.den_tran(1270, 0, .8)
            + K.san_gach(0, 1, '#e2cdd4', '#c9b0b9', 24, 15)
            # ban tiec hai ben + banh cuoi
            + V.ban_an(120, 620, .82) + V.mam_com(268, 598, .64)
            + V.ban_an(1180, 620, .82)
            + f'<path d="M1300 596 h160 v-50 h-160 Z M1328 546 h104 v-42 h-104 Z M1352 504 h56 v-34 h-56 Z" '
              f'fill="#fff" stroke="{NET}" stroke-width="6"/>'
            + f'<circle cx="1380" cy="462" r="11" fill="#e07a90" stroke="{NET}" stroke-width="4"/>'
            + V.ghe_go(60, 672, .8) + V.ghe_go(1480, 672, .8, lat=True)
            + V.cay_canh(760, 712, .72) + _van(8))

# ============================ 10. TOA AN ============================
def toa_an(t=0.0):
    return (_troi('#d2cbc0', '#e6e0d7') + K.tuong_sau(330, 330, '#d8d0c4', '#bdb4a6') + _chan_tuong('#a89f91')
            + f'<rect x="580" y="62" width="440" height="200" rx="6" fill="#a99884" stroke="{NET}" stroke-width="8"/>'
            + f'<path d="M800 90 v138 M736 116 h128 M706 116 l-26 58 h52 Z M894 116 l26 58 h-52 Z" '
              f'fill="#e0d4bf" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
            + f'<rect x="200" y="110" width="200" height="130" rx="5" fill="#8d9c88" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M226 150 h148 M226 180 h110 M226 210 h130" stroke="#e6ece4" stroke-width="7"/>'
            + V.dong_ho(1300, 150, 1.0)
            + K.san_gach(0, 1, '#d3c9ba', '#bbb1a2', 24, 15)
            # buc tham phan cao + hai ban hai ben (xa nhau = ly than)
            + V._k(600, 430, 400, 110, 48, '#7a6248', '#5c4935', '#96795a', 6)
            + f'<rect x="742" y="396" width="116" height="44" rx="4" fill="#fff" stroke="{NET}" stroke-width="6"/>'
            + f'<path d="M760 414 h80 M760 428 h56" stroke="#9aa5ab" stroke-width="5"/>'
            + f'<path d="M912 400 l40 -26 l16 24 l-40 26 Z" fill="#8d6f4e" stroke="{NET}" stroke-width="5"/>'  # bua
            + V.ban_an(100, 650, .72) + V.ban_an(1180, 650, .72)
            + V.ghe_go(150, 700, .9) + V.ghe_go(1360, 700, .9, lat=True)
            + V.cay_canh(1530, 706, .74) + _van(9))

# ============================ 11. CONG VIEN ============================
def cong_vien(t=0.0):
    la = ''.join(f'<ellipse cx="{(i*230 + t*11) % 1800 - 100:.0f}" '
                 f'cy="{340 + math.sin(t*0.7+i)*30 + ((t*9+i*60) % 300):.0f}" rx="11" ry="7" '
                 f'fill="#c98a4a" opacity=".8"/>' for i in range(7))
    return (_troi('#8fcfe8', '#dff0f7')
            + f'<path d="M-40 330 q220 -140 440 -44 q190 82 400 -24 q200 -100 420 6 q180 94 420 -16 v400 H-40 Z" '
              f'fill="#7fb86a" stroke="#5f9b4e" stroke-width="5"/>'
            + K.san_gach(0, 1, '#c2d3a9', '#a7bb8e', 24, 15)
            + f'<ellipse cx="1130" cy="500" rx="310" ry="64" fill="#79b8cc" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M930 494 q50 -9 100 0 t100 0 t100 0" fill="none" stroke="#d6eef4" stroke-width="5"/>'
            + f'<ellipse cx="1060" cy="486" rx="26" ry="9" fill="#cde8f0" opacity=".8"/>'
            # den duong + thung rac + ghe da
            + f'<path d="M420 660 v-250 q0 -26 26 -26 h30" fill="none" stroke="{NET}" stroke-width="8"/>'
            + f'<path d="M454 384 h52 l-10 40 h-32 Z" fill="#f0e3b8" stroke="{NET}" stroke-width="5"/>'
            + V._k(620, 620, 56, 70, 18, '#6f8f5a', '#55724a', '#8aa873', 5)
            + V.ghe_go(150, 650, 1.3) + V.ghe_go(1350, 648, 1.2, lat=True)
            + V.cay_canh(80, 700, 1.4) + V.cay_canh(1530, 690, 1.25) + V.cay_canh(780, 630, .7)
            + la + _van(10))

# ============================ 12. BANG DIEM ============================
def bang_diem(t=0.0):
    sao = ''.join(f'<circle cx="{(i*167+83)%1560+20}" cy="{(i*97+41)%260+20}" r="{1.8+(i%3)*.9}" '
                  f'fill="#f0b63c" opacity="{.28+((math.sin(t*1.1+i)+1)/2)*.4:.2f}"/>' for i in range(26))
    return (_troi('#cfe4f2', '#eaf4fb', 420) + sao
            + f'<circle cx="800" cy="300" r="250" fill="#fff" opacity=".4"/>'
            + K.san_gach(0, 1, '#dbe9f3', '#c2d8e8', 26, 17)
            + _van(11))

# ============================ 13. KET ============================
def ket(t=0.0):
    anh = ''.join(f'<circle cx="{(i*211+105)%1560+20}" cy="{(i*83+37)%300+20}" r="{2+(i%3)}" '
                  f'fill="#ffe9a8" opacity="{.35+((math.sin(t*1.0+i)+1)/2)*.42:.2f}"/>' for i in range(22))
    return (_troi('#f0b26a', '#f6dfb8', 420) + anh
            + f'<circle cx="800" cy="232" r="88" fill="#ffd98a" stroke="{NET}" stroke-width="7"/>'
            + f'<path d="M-40 420 q220 -100 440 -32 q190 60 400 -16 q200 -76 420 4 q180 70 420 -10 v500 H-40 Z" '
              f'fill="#c98f5c" stroke="{NET}" stroke-width="6"/>'
            + K.san_gach(.1, 1, '#dcae79', '#c19464', 22, 14)
            + V.cay_canh(120, 700, .9) + V.cay_canh(1480, 694, .84) + _van(12))

BOI_CANH = {'giang_duong': giang_duong, 'phong_tro': phong_tro, 'benh_vien': benh_vien,
            'van_phong': van_phong, 'san_bay': san_bay, 'bua_com': bua_com,
            'nha_rieng': nha_rieng, 'truong_hoc': truong_hoc, 'dam_cuoi': dam_cuoi,
            'toa_an': toa_an, 'cong_vien': cong_vien, 'bang_diem': bang_diem, 'ket': ket}
