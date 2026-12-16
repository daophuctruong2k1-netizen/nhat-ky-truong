# -*- coding: utf-8 -*-
import sys, io, math
sys.path.insert(0, '../muoi')
import thuvien as M
import importlib.util as iu
sp = iu.spec_from_file_location('ng','thuvien.py'); NG = iu.module_from_spec(sp); sp.loader.exec_module(NG)
NET = '#2b2b2b'

def nhan_que(x, y, chu, tx, ty):
    rong = len(chu)*19 + 42; nx = x - rong/2
    return (f'<g><line x1="{x}" y1="{y+16}" x2="{tx}" y2="{ty}" stroke="{NET}" stroke-width="3.5"/>'
            f'<circle cx="{tx}" cy="{ty}" r="7" fill="#f5c518" stroke="{NET}" stroke-width="3.5"/>'
            f'<rect x="{nx}" y="{y-26}" width="{rong}" height="44" rx="12" fill="#f5c518" '
            f'stroke="{NET}" stroke-width="4"/><text x="{x}" y="{y+6}" text-anchor="middle" '
            f'font-family="BVP,sans-serif" font-size="26" fill="{NET}">{chu}</text></g>')

def go(x, y, s):
    """Go muoi hinh non, co bong do, vien day."""
    w, h = 92*s, 74*s
    return (f'<ellipse cx="{x}" cy="{y+5*s}" rx="{w*.62:.0f}" ry="{10*s:.0f}" fill="#00000026"/>'
            f'<path d="M{x-w/2:.0f} {y:.0f} L{x:.0f} {y-h:.0f} L{x+w/2:.0f} {y:.0f} Z" '
            f'fill="#fdfdfd" stroke="{NET}" stroke-width="{max(3,5*s):.1f}" stroke-linejoin="round"/>'
            f'<path d="M{x:.0f} {y-h:.0f} L{x+w/2:.0f} {y:.0f} L{x+w*.16:.0f} {y:.0f} Z" fill="#dbe9ef"/>')

# ====== BO CUC KHO NGANG: 3 DAI DAY, khong phai 5 dai mong ======
# troi 0-178 (20%) | bien+bo 178-300 | RUONG MUOI 300-612 (vung chinh, 35%) | mat cat 612-900 (32%)
t = 2.4
may = ''.join(M.may(((i*430 + t*7) % 2100) - 250, 60 + (i%2)*34, 1.0 + (i%3)*.2) for i in range(5))
chim = ''.join(M.chim(1150 + i*94 + (t*54) % 280, 118 + math.sin(t*1.6+i)*9, .85) for i in range(3))

# ruong: 4 hang gan->xa, hang gan GO TO, hang xa go nho -> ra chieu sau that
hang = ''
for bo, co, n, lech in ((330, .34, 9, 0), (386, .52, 7, 48), (460, .74, 6, 96), (552, 1.0, 5, 150)):
    hang += (f'<path d="M-40 {bo} h1680" stroke="#8a6a46" stroke-width="{3+co*4:.0f}" opacity=".8"/>')
    for k in range(n):
        hang += go(lech + k*(1700/n) - 60, bo, co)

h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0}} #san{{width:1600px;height:900px;position:relative;overflow:hidden}}
#tukhoa{{position:absolute;left:0;right:0;text-align:center;font-family:BVP,sans-serif;
  font-size:80px;color:#f5c518;-webkit-text-stroke:13px #4a2d10;paint-order:stroke;top:22px}}
#phude{{position:absolute;left:10%;right:10%;text-align:center;font-family:BVP,sans-serif;
  font-size:48px;color:#fff;-webkit-text-stroke:9px #15110c;paint-order:stroke;top:74%}}
</style></head><body><div id="san"><svg viewBox="0 0 1600 900" width="1600" height="900">
<defs><linearGradient id="tr" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#7fcde8"/><stop offset="1" stop-color="#d8eff7"/></linearGradient>
<linearGradient id="bi" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#3d7fa8"/><stop offset="1" stop-color="#6fb0cc"/></linearGradient></defs>
<rect width="1600" height="300" fill="url(#tr)"/>
{may}{chim}
<rect y="178" width="1600" height="84" fill="url(#bi)"/>
<path d="M0 240 q90 -9 180 0 t180 0 t180 0 t180 0 t180 0 t180 0 t180 0 t180 0 t180 0"
      fill="none" stroke="#bfe2ee" stroke-width="4" opacity=".7"/>
<rect y="262" width="1600" height="48" fill="#e6d3ac"/>
<!-- thuyen xa: cho biet day la bien -->
<g transform="translate(250 212) scale(.55)"><path d="M-46 0 h92 l-14 20 h-64 Z" fill="#8a5a3a"
  stroke="{NET}" stroke-width="5" stroke-linejoin="round"/><path d="M0 -2 v-44 l34 32 Z" fill="#fff"
  stroke="{NET}" stroke-width="5" stroke-linejoin="round"/></g>
<g transform="translate(1320 206) scale(.44)"><path d="M-46 0 h92 l-14 20 h-64 Z" fill="#7a5c3a"
  stroke="{NET}" stroke-width="5" stroke-linejoin="round"/><path d="M0 -2 v-40 l30 28 Z" fill="#f2efe6"
  stroke="{NET}" stroke-width="5" stroke-linejoin="round"/></g>
<rect y="300" width="1600" height="312" fill="#cfe3ea"/>
{hang}
{M.cay_phi_lao(66, 318, .70)}{M.cay_phi_lao(1556, 322, .64)}
{M.nha_xa(1420, 304, .46)}
{M.choi_muoi(176, 312, .44)}
<!-- nhan vat o DAI GAN nen to hon, dao cu nhin ra -->
{NG.nong_dan(560, 596, .46, '#6b4a32', True, 'thuong', 56, 70, cui=14, buoc=22, khuyu_T=18, khuyu_P=6)}
{M.cai_cao(596, 548, 24, .46)}
{NG.nong_dan(1046, 600, .48, '#4a6b7c', True, 'cuoi', 74, 20, nghieng=5, buoc=14, khuyu_T=-46, khuyu_P=18)}
{M.don_ganh(1046, 524, .30)}
{NG.nong_dan(856, 470, .30, '#7a5c3a', True, 'thuong', 34, 30, nghieng=-4)}
{M.mat_cat_dat(612, 290)}
{nhan_que(370, 254, 'GÒ MUỐI PHƠI 7 NGÀY', 404, 316)}
{nhan_que(1216, 404, 'RUỘNG DẪN NƯỚC BIỂN', 1150, 452)}
{nhan_que(292, 820, 'MẠCH NƯỚC MẶN', 228, 762)}
</svg>
<div id="tukhoa">NGHỀ MUỐI</div>
<div id="phude">Mỗi hạt muối phải phơi <span style="color:#f5c518">bảy ngày nắng</span></div>
</div></body></html>'''
io.open('demo.html','w',encoding='utf-8').write(h); print('ok')
