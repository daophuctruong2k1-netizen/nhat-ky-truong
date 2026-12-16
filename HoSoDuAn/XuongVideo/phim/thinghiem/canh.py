# -*- coding: utf-8 -*-
"""Kho hinh canh lu: nui chong lop, nha san, vat chim duoi nuoc, day co re giun."""
import math
NET = '#2b2b2b'

def nui_chong_lop():
    """3 lop nui, lop xa nhat mau, co chieu sau that."""
    def day(y, cao, mau, vien, n, lech):
        d = f'M-60 {y+cao} '
        for k in range(n):
            x0 = lech + k*(1760/n) - 60
            d += f'L{x0:.0f} {y+cao} Q{x0+(1760/n)*.5:.0f} {y - cao*.1:.0f} {x0+1760/n:.0f} {y+cao} '
        return (f'<path d="{d} L1720 {y+cao} Z" fill="{mau}" stroke="{vien}" stroke-width="4"/>')
    return (day(120, 230, '#a8d49a', '#8fc182', 4, -120) +
            day(176, 236, '#7fc072', '#63a85a', 3, 60) +
            day(226, 230, '#5faa55', '#4a8f43', 3, -200))

def nha_san(x, y, s=1.0):
    """Nha san go cot cao: mai ton co hang, van go tung tam, cua so song,
    ong khoi. y = CHAN COT cham nuoc."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <g stroke="{NET}" stroke-width="7" stroke-linecap="round">
      <path d="M-150 0 v-96"/><path d="M-52 0 v-96"/><path d="M52 0 v-96"/><path d="M150 0 v-96"/>
    </g>
    <path d="M-150 -62 h300" stroke="#8a5f3a" stroke-width="9"/>
    <rect x="-186" y="-116" width="372" height="22" rx="4" fill="#b07f4e" stroke="{NET}" stroke-width="6"/>
    <g stroke="#8a5f3a" stroke-width="3">
      <path d="M-150 -116 v22"/><path d="M-96 -116 v22"/><path d="M-42 -116 v22"/>
      <path d="M12 -116 v22"/><path d="M66 -116 v22"/><path d="M120 -116 v22"/>
    </g>
    <rect x="-170" y="-250" width="340" height="136" fill="#c99a63" stroke="{NET}" stroke-width="7"/>
    <g stroke="#a87b48" stroke-width="3.5">
      <path d="M-170 -222 h340"/><path d="M-170 -192 h340"/><path d="M-170 -162 h340"/><path d="M-170 -134 h340"/>
    </g>
    <rect x="-120" y="-214" width="72" height="86" rx="4" fill="#7d5733" stroke="{NET}" stroke-width="6"/>
    <g stroke="#3e2a16" stroke-width="5"><path d="M-104 -214 v86"/><path d="M-84 -214 v86"/><path d="M-64 -214 v86"/></g>
    <rect x="52" y="-216" width="90" height="70" rx="4" fill="#e8d4a8" stroke="{NET}" stroke-width="6"/>
    <g stroke="{NET}" stroke-width="5"><path d="M97 -216 v70"/><path d="M52 -181 h90"/></g>
    <path d="M-196 -250 L0 -322 L196 -250 Z" fill="#8f9aa3" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <g stroke="#6f7a84" stroke-width="3.5">
      <path d="M-150 -268 L0 -322"/><path d="M-104 -285 L0 -322"/><path d="M150 -268 L0 -322"/><path d="M104 -285 L0 -322"/>
    </g>
    <rect x="68" y="-368" width="38" height="56" fill="#6b7177" stroke="{NET}" stroke-width="6"/>
    <rect x="60" y="-380" width="54" height="18" rx="4" fill="#565c61" stroke="{NET}" stroke-width="6"/>
  </g>'''

def khoi(x, y, t=0.0, s=1.0):
    r = ''
    for i in range(4):
        p = (t * .34 + i * .25) % 1
        r += (f'<circle cx="{x + math.sin(p*5.4+i)*17*s:.0f}" cy="{y - p*132*s:.0f}" '
              f'r="{(15 + p*25)*s:.0f}" fill="#fff" opacity="{.82 - p*.72:.2f}"/>')
    return r

def cot_dien(x, y, cao=300, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-6" y="{-cao}" width="12" height="{cao}" fill="#6f7a84" stroke="{NET}" stroke-width="4"/>'
            f'<rect x="-34" y="{-cao-6}" width="68" height="11" rx="3" fill="#6f7a84" stroke="{NET}" stroke-width="4"/></g>')

def nha_chim(x, y, s=1.0):
    """Nha ngoi bi ngap: thay mai tung hang, tuong, cua so. y = NOC."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-206 110 L0 0 L206 110 Z" fill="#7e8c96" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <g stroke="#64727c" stroke-width="4">
      <path d="M-154 138 h308"/><path d="M-120 120 h240"/><path d="M-86 102 h172"/><path d="M-52 84 h104"/>
    </g>
    <rect x="-176" y="110" width="352" height="190" fill="#dfe8ec" stroke="{NET}" stroke-width="7"/>
    <rect x="-134" y="154" width="86" height="76" rx="4" fill="#9fd0d8" stroke="{NET}" stroke-width="6"/>
    <g stroke="{NET}" stroke-width="5"><path d="M-91 154 v76"/><path d="M-134 192 h86"/></g>
    <rect x="48" y="154" width="86" height="76" rx="4" fill="#9fd0d8" stroke="{NET}" stroke-width="6"/>
    <g stroke="{NET}" stroke-width="5"><path d="M91 154 v76"/><path d="M48 192 h86"/></g>
    <rect x="-34" y="206" width="68" height="94" rx="4" fill="#8a6a46" stroke="{NET}" stroke-width="6"/>
  </g>'''

def dua_chim(x, y, s=1.0):
    la = ''
    for g in (-74, -36, 0, 36, 74, 150, -150):
        la += (f'<path d="M0 {-240} q{g*1.5:.0f} {-34 if abs(g)<90 else 30} {g*2.3:.0f} {40 if abs(g)<90 else 86}" '
               f'fill="none" stroke="#3f7f4a" stroke-width="15" stroke-linecap="round"/>')
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-9 0 q-7 -124 5 -242" fill="none" stroke="#8a6a46" stroke-width="19" stroke-linecap="round"/>'
            f'{la}</g>')

def hang_rao_chim(y, x0=-40, x1=1660, s=1.0):
    r = f'<path d="M{x0} {y-30} H{x1}" stroke="#8a6a46" stroke-width="8"/>'
    r += f'<path d="M{x0} {y-64} H{x1}" stroke="#8a6a46" stroke-width="8"/>'
    x = x0
    while x < x1:
        r += f'<rect x="{x}" y="{y-86}" width="13" height="92" rx="4" fill="#9c7a52" stroke="{NET}" stroke-width="4"/>'
        x += 74
    return r

def nuoc_phu(y_mat, y_day, dam='#3f8f86'):
    """Lop nuoc trong mo phu len moi vat chim + gon song trang o mat nuoc."""
    return (f'<rect y="{y_mat}" width="1600" height="{y_day-y_mat}" fill="{dam}" opacity=".40"/>'
            f'<path d="M0 {y_mat} q70 -11 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0" '
            f'fill="none" stroke="#eaf6f7" stroke-width="7" opacity=".92"/>'
            f'<path d="M0 {y_mat+16} q70 9 140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0 t140 0" '
            f'fill="none" stroke="#cfeaea" stroke-width="4" opacity=".6"/>')

def day_dat(y, cao=200):
    """Day: dat nau, re cay phan nhanh, giun, soi."""
    r = f'<rect y="{y}" width="1600" height="{cao}" fill="#8b6246"/>'
    r += f'<path d="M0 {y} h1600" stroke="#6f4d37" stroke-width="7"/>'
    for i, x in enumerate((130, 470, 860, 1270, 1520)):
        r += (f'<path d="M{x} {y} q-7 50 -26 84 M{x} {y} q9 56 30 92 M{x-20} {y+70} q-24 26 -40 40 '
              f'M{x+26} {y+80} q22 22 38 34" fill="none" stroke="#6f4d37" stroke-width="7" stroke-linecap="round"/>')
    for x, yy in ((300, 110), (720, 148), (1120, 96), (1400, 152)):
        r += (f'<path d="M{x} {y+yy} q13 -15 27 0 q13 15 27 0" fill="none" stroke="#c98a93" '
              f'stroke-width="11" stroke-linecap="round"/>')
    for x, yy, rr in ((210, 66, 10), (620, 120, 8), (980, 60, 11), (1340, 118, 9), (1530, 72, 8)):
        r += f'<ellipse cx="{x}" cy="{y+yy}" rx="{rr+5}" ry="{rr}" fill="#6f4d37" opacity=".7"/>'
    return r

def mua(t, n=30, w=1700, h=560):
    return ''.join(f'<line x1="{(i*79+int(t*330))%w-70}" y1="{(i*47)%h}" '
                   f'x2="{(i*79+int(t*330))%w-98}" y2="{(i*47)%h+50}" '
                   f'stroke="#d5e9f0" stroke-width="3" opacity=".6"/>' for i in range(n))
