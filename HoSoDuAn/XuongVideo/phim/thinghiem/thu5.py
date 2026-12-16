# -*- coding: utf-8 -*-
import thuvien as T, io
def bo(x, gioi, ao, toc, kt, nghe, ten, **k):
    return (T.nguoi2(x, 700, 1.25, ao=ao, toc=toc, kieu_toc=kt, gioi=gioi, **k)
            + (T.do_nghe(nghe, x, 700, 1.25) if nghe else '')
            + f'<text x="{x}" y="782" text-anchor="middle" font-family="BVP,sans-serif" font-size="25" fill="#15110c">{ten}</text>')
h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0}} #san{{width:1600px;height:900px;position:relative}}
</style></head><body><div id="san"><svg viewBox="0 0 1600 900" width="1600" height="900">
<rect width="1600" height="900" fill="#f0e8da"/><rect y="700" width="1600" height="200" fill="#dbcfb8"/>
<text x="420" y="84" text-anchor="middle" font-family="BVP,sans-serif" font-size="34" fill="#2b4a7a">NAM</text>
<text x="1160" y="84" text-anchor="middle" font-family="BVP,sans-serif" font-size="34" fill="#9c3f6b">NỮ</text>
{bo(200,'nam','#eef2f6','#2f2218','ngan','vanphong','văn phòng',quan='#39465c',net_mat='thuong',tay_T=24,tay_P=18)}
{bo(440,'nam','#6b4a32','#2a1f16','re','nongdan','nông dân',quan='#4a5a3c',net_mat='cuoi',tay_T=20,tay_P=28)}
{bo(680,'nam','#3f6b55','#241a12','ngan','sinhvien','sinh viên',quan='#2f3a4d',net_mat='cuoi',tay_T=30,tay_P=16)}
{bo(940,'nu','#eef2f6','#241a12','dai','vanphong','văn phòng',quan='#39465c',net_mat='thuong',tay_T=18,tay_P=26)}
{bo(1180,'nu','#a85f5f','#2a1f16','bui','nongdan','nông dân',quan='#4a5a3c',net_mat='cuoi',tay_T=26,tay_P=20)}
{T.voan_cuoi(1420,700,1.25)}{bo(1420,'nu','#f5f5f5','#241a12','dai','codau','cô dâu',quan='#f5f5f5',net_mat='cuoi',tay_T=22,tay_P=24)}
</svg></div></body></html>'''
io.open('thu5.html','w',encoding='utf-8').write(h)
