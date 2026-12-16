# -*- coding: utf-8 -*-
import hoso, io
dan = hoso.tao_dan('mau', [
    ('nam_vp',   dict(gioi='nam', tuoi='tre',       nghe='vanphong',  ten='nhân viên')),
    ('nu_vp',    dict(gioi='nu',  tuoi='tre',       nghe='vanphong',  ten='nhân viên', kinh=True)),
    ('sep',      dict(gioi='nam', tuoi='trungnien', nghe='doanhnhan', ten='doanh nhân')),
    ('cong_nhan',dict(gioi='nam', tuoi='tre',       nghe='congnhan',  ten='công nhân')),
    ('sv',       dict(gioi='nu',  tuoi='tre',       nghe='sinhvien',  ten='sinh viên')),
    ('noi_tro',  dict(gioi='nu',  tuoi='trungnien', nghe='noitro',    ten='nội trợ')),
    ('ong_gia',  dict(gioi='nam', tuoi='gia',       nghe='caotuoi',   ten='cao tuổi')),
    ('ba_nong',  dict(gioi='nu',  tuoi='gia',       nghe='nongdan',   ten='nông dân')),
])
tu_the = [dict(net_mat='thuong', tay_T=24, tay_P=18), dict(net_mat='cuoi', tay_T=18, tay_P=26),
          dict(net_mat='thuong', tay_T=30, tay_P=14), dict(net_mat='cuoi', tay_T=16, tay_P=32, buoc=10),
          dict(net_mat='cuoi', tay_T=26, tay_P=20), dict(net_mat='thuong', tay_T=20, tay_P=28),
          dict(net_mat='buon', tay_T=22, tay_P=22), dict(net_mat='cuoi', tay_T=28, tay_P=16)]
ns = ''
for i, (ma, nv) in enumerate(dan.items()):
    x = 150 + i * 186
    ns += hoso.voan(nv, x, 700, 1.02) + hoso.ve(nv, x, 700, 1.02, **tu_the[i])
    ns += (f'<text x="{x}" y="770" text-anchor="middle" font-family="BVP,sans-serif" '
           f'font-size="23" fill="#15110c">{nv["ten"]}</text>'
           f'<text x="{x}" y="800" text-anchor="middle" font-family="BVP,sans-serif" '
           f'font-size="18" fill="#6b6257">{nv["gioi"]} · {nv["tuoi"]}</text>')
h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0}} #san{{width:1600px;height:900px;position:relative}}
</style></head><body><div id="san"><svg viewBox="0 0 1600 900" width="1600" height="900">
<rect width="1600" height="900" fill="#f2ebdd"/><rect y="700" width="1600" height="200" fill="#ddd2bb"/>
<text x="800" y="76" text-anchor="middle" font-family="BVP,sans-serif" font-size="40" fill="#2b2b2b">DÀN DIỄN VIÊN — MỖI NGƯỜI MỘT BỘ NHẬN DIỆN</text>
{ns}</svg></div></body></html>'''
io.open('dan.html','w',encoding='utf-8').write(h); print('ok')
