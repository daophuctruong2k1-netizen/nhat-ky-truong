# -*- coding: utf-8 -*-
import io, importlib.util as iu
import khonggian as K
sp = iu.spec_from_file_location('ng','thuvien.py'); NG = iu.module_from_spec(sp); sp.loader.exec_module(NG)

def nguoi_san(x_san, z, nghe=None, deo_kinh=False, **k):
    """Nhan vat dung tren san 2.5D: xa thi nho va nhat dan, co bong do."""
    x, y = K.diem(x_san, z)
    s = (1 - z * .80) * .95
    return (f'<g opacity="{1 - z*.22:.2f}">{K.bong(x, y + 4, 56*s)}{NG.nguoi2(x, y, s, **k)}'
            + (NG.do_nghe(nghe, x, y, s) if nghe else '')
            + (NG.kinh(x, y, s) if deo_kinh else '') + '</g>')

h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0}} #san{{width:1600px;height:900px;position:relative;overflow:hidden}}
#tukhoa{{position:absolute;left:0;right:0;text-align:center;font-family:BVP,sans-serif;
  font-size:58px;color:#fff;-webkit-text-stroke:11px #15110c;paint-order:stroke;top:18px}}
#phude{{position:absolute;left:9%;right:9%;text-align:center;font-family:BVP,sans-serif;
  font-size:46px;color:#fff;-webkit-text-stroke:9px #15110c;paint-order:stroke;top:77%}}
</style></head><body><div id="san"><svg viewBox="0 0 1600 900" width="1600" height="900">
<defs>
<linearGradient id="tw" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#cfd9e2"/><stop offset="1" stop-color="#eaf0f4"/></linearGradient>
<linearGradient id="ngoai" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#9fd0e8"/><stop offset="1" stop-color="#dcedf5"/></linearGradient>
<radialGradient id="roi" cx="50%" cy="30%" r="76%">
<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#1d2733" stop-opacity=".34"/>
</radialGradient></defs>

<!-- TUONG SAU + cua kinh nhin ra pho (chieu sau) -->
<rect width="1600" height="300" fill="url(#tw)"/>
<rect x="520" y="52" width="560" height="248" rx="6" fill="url(#ngoai)" stroke="{K.NET}" stroke-width="8"/>
<g stroke="{K.NET}" stroke-width="6"><path d="M800 52 v248"/><path d="M520 176 h560"/></g>
<g opacity=".55">
  <rect x="560" y="150" width="62" height="26" fill="#8fa8bb"/><rect x="646" y="120" width="54" height="56" fill="#7e97aa"/>
  <rect x="844" y="134" width="70" height="42" fill="#8fa8bb"/><rect x="940" y="108" width="58" height="68" fill="#7e97aa"/>
</g>
<path d="M530 62 l120 110" stroke="#fff" stroke-width="16" opacity=".4"/>
<path d="M0 300 h1600" stroke="{K.NET}" stroke-width="7"/>
{K.bang_treo(226, 276, 268, 152)}
{K.tu_ho_so(1402, 300, .78)}

<!-- SAN THAM phoi canh tu ve diem xa -->
{K.san_gach(0.0, 1.0, '#9aa7b4', '#87949f', 13, 8)}

<!-- DAY BAN: xa -> gan, moi ban mot nhan vien -->
{K.ban_lam_viec(468, 388, 250, .62)}{K.may_tinh(452, 330, .58)}{K.ghe_xoay(468, 404, .52)}
{K.ban_lam_viec(1124, 388, 250, .62)}{K.may_tinh(1140, 330, .58)}{K.ghe_xoay(1124, 404, .52)}
{K.cay_canh(1512, 404, .72)}
{K.ban_lam_viec(360, 646, 400, 1.0)}{K.may_tinh(336, 554, .92)}
{K.ban_lam_viec(1248, 646, 400, 1.0)}{K.may_tinh(1272, 554, .92)}
{K.cay_canh(80, 668, 1.0)}

<!-- NHAN VIEN: so mi co be, ca vat, the nhan vien - nhin la biet dan van phong -->
{nguoi_san(300, .56, 'vanphong', False, ao='#eef2f6', quan='#39465c', kieu_toc='ngan',
           net_mat='thuong', tay_T=24, tay_P=18)}
{nguoi_san(1320, .54, 'vanphong', True, ao='#e6edf4', quan='#2f3a4d', kieu_toc='dai',
           toc='#241a12', net_mat='cuoi', tay_T=18, tay_P=26)}
{nguoi_san(640, .08, 'vanphong', False, ao='#f2f5f8', quan='#36425a', kieu_toc='ngan',
           net_mat='cuoi', tay_T=46, tay_P=16, khuyu_P=10, nghieng=-3)}
{nguoi_san(1000, .06, 'vanphong', True, ao='#e9eff5', quan='#2c3647', kieu_toc='bui',
           toc='#2a1f16', net_mat='thuong', tay_T=14, tay_P=44, khuyu_T=10, nghieng=2)}

<rect width="1600" height="900" fill="url(#roi)"/>
{K.the_diem(60, 338, 'THÀNH THỊ', '30,4 TUỔI', '#3f7fb5', 300)}
{K.nhan_moc(800, 612, 'TP.HCM — NƠI ĐẦU TIÊN VƯỢT MỐC 30')}
<text x="800" y="878" text-anchor="middle" font-family="BVP,sans-serif" font-size="21"
      fill="#eef3f7" opacity=".92">Nguồn: Điều tra dân số và nhà ở giữa kỳ 2024 — Tổng cục Thống kê</text>
</svg>
<div id="tukhoa">THÀNH PHỐ CƯỚI MUỘN NHẤT NƯỚC</div>
<div id="phude">Ở thành phố Hồ Chí Minh, tuổi cưới là <span style="color:#f5c518">ba mươi phẩy bốn</span></div>
</div></body></html>'''
io.open('vp.html','w',encoding='utf-8').write(h); print('ok')
