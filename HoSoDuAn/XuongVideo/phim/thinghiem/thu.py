# -*- coding: utf-8 -*-
import thuvien as T, io
svg = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0;background:#000}} #san{{width:1600px;height:900px;position:relative;overflow:hidden}}
#phude{{position:absolute;left:8%;right:8%;bottom:58px;text-align:center;font-family:BVP,sans-serif;
  font-weight:700;font-size:48px;color:#fff;-webkit-text-stroke:9px #15110c;paint-order:stroke fill}}
</style></head><body><div id="san">
<svg viewBox="0 0 1600 900" width="1600" height="900">
  {T.nen_mo('#f3d9c4', '#d99a73', 600, T.phong_cuoi())}
  {T.nguoi(520, 770, 1.0, 'NAM', '#5a6b8c', 'ngan', 'cuoi', 22, 30)}
  {T.nguoi(760, 770, 1.0, 'LINH', '#ffffff', 'dai', 'cuoi', 26, 20)}
  {T.nguoi(1080, 772, .7, 'BÉ', '#4fb3c7', 're', 'la', 38, 42)}
  {T.thanh_tieude()}
  {T.the_diem(430, 96, 'CƯỚI SỚM', '? ĐIỂM', T.DO)}
  {T.the_diem(1170, 96, 'CƯỚI MUỘN', '? ĐIỂM', T.XANH)}
  {T.nhan_moc(800, 236, '23 → 30 TUỔI')}
</svg>
<div id="phude">Mười người cưới năm hai mươi ba tuổi.</div>
</div></body></html>'''
io.open('thu.html','w',encoding='utf-8').write(svg)
print('xong')
