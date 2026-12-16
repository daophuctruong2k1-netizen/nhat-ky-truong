# -*- coding: utf-8 -*-
import io, importlib.util as iu
import khonggian as K
sp = iu.spec_from_file_location('ng','thuvien.py'); NG = iu.module_from_spec(sp); sp.loader.exec_module(NG)

# nhan vat dung tren san: z cang lon cang xa -> nho dan, mo dan (khong khi xa)
def nguoi_tren_san(x_san, z, ao, **k):
    x, y = K.diem(x_san, z)
    s = (1 - z * .80) * .92
    mo = 1 - z * .26
    return (f'<g opacity="{mo:.2f}">{K.bong(x, y + 4, 58 * s)}'
            f'{NG.nong_dan(x, y, s, ao, **k)}</g>')

h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0}} #san{{width:1600px;height:900px;position:relative;overflow:hidden}}
#tukhoa{{position:absolute;left:0;right:0;text-align:center;font-family:BVP,sans-serif;
  font-size:62px;color:#fff;-webkit-text-stroke:11px #15110c;paint-order:stroke;top:20px}}
#phude{{position:absolute;left:9%;right:9%;text-align:center;font-family:BVP,sans-serif;
  font-size:46px;color:#fff;-webkit-text-stroke:9px #15110c;paint-order:stroke;top:77%}}
</style></head><body><div id="san"><svg viewBox="0 0 1600 900" width="1600" height="900">
<defs><linearGradient id="tg" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#b9a284"/><stop offset="1" stop-color="#e2cfae"/></linearGradient>
<radialGradient id="roi" cx="50%" cy="34%" r="72%">
<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#2a1d10" stop-opacity=".40"/>
</radialGradient></defs>

<!-- TUONG SAU lui ve xa -->
<rect width="1600" height="300" fill="url(#tg)"/>
<path d="M0 300 h1600" stroke="{K.NET}" stroke-width="6"/>
{K.cua_so(176, 108)}{K.cua_so(1274, 108)}
<!-- tranh treo tuong, co mat ben -->
{K.hop(700, 96, 200, 128, 20, '#9fc4d8', '#7ba2b8', '#bcd9e6')}

<!-- SAN PHOI CANH: tu ve diem xa, ke gach thua dan -->
{K.san_gach(0.0, 1.0, '#cbb99c', '#ad9879', 13, 8)}

<!-- do dac co KHOI, dat theo do sau khac nhau -->
{K.hop(96, 342, 152, 64, 30)}
{K.hop(286, 330, 104, 52, 24, '#7b9e74', '#5e7d58', '#96bb8e')}
{K.hop(1368, 342, 148, 62, 30)}
{K.hop(1222, 330, 100, 50, 24, '#7b9e74', '#5e7d58', '#96bb8e')}

{K.den_tran(800, 56, 1.0)}

<!-- NHAN VAT: the phang 2D dung trong khong gian 3D, co bong do tren san -->
{nguoi_tren_san(220, .70, '#6b4a32', non=False, net_mat='thuong', tay_T=24, tay_P=20)}
{nguoi_tren_san(1420, .70, '#4a6b7c', non=False, net_mat='cuoi', tay_T=20, tay_P=28)}
{nguoi_tren_san(330, .10, '#a85f5f', non=False, net_mat='cuoi', tay_T=36, tay_P=16, nghieng=-4, buoc=12)}
{nguoi_tren_san(1300, .10, '#3f6b55', non=False, net_mat='thuong', tay_T=16, tay_P=38, nghieng=3, buoc=10)}

<rect width="1600" height="900" fill="url(#roi)"/>
{K.the_diem(72, 352, 'NĂM 2009', '24,5 TUỔI', '#d4504f')}
{K.the_diem(1198, 352, 'NĂM 2024', '27,3 TUỔI', '#3f7fb5')}
{K.nhan_moc(800, 622, '15 NĂM — TĂNG 2,8 TUỔI')}
<text x="800" y="876" text-anchor="middle" font-family="BVP,sans-serif" font-size="21" fill="#f3ead8" opacity=".9">Nguồn: Điều tra dân số và nhà ở giữa kỳ 2024 — Tổng cục Thống kê</text>
</svg>
<div id="tukhoa">THÍ NGHIỆM: NGƯỜI VIỆT CƯỚI MUỘN DẦN</div>
<div id="phude">Mười lăm năm, tuổi cưới tăng <span style="color:#f5c518">gần ba tuổi</span></div>
</div></body></html>'''
io.open('demo25.html','w',encoding='utf-8').write(h); print('ok')
