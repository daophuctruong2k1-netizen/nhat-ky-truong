# -*- coding: utf-8 -*-
import thuvien as T, io
h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0}} .n{{font-family:BVP,sans-serif;font-size:24px;fill:#15110c}}
#san{{width:1600px;height:900px;position:relative}}
</style></head><body><div id="san"><svg viewBox="0 0 1600 900" width="1600" height="900">
<rect width="1600" height="900" fill="#efe6d6"/><rect y="640" width="1600" height="260" fill="#d8c9ad"/>
<text class="n" x="400" y="80" text-anchor="middle" font-size="30">BẢN CŨ</text>
<text class="n" x="1100" y="80" text-anchor="middle" font-size="30">BẢN MỚI — THẬT HƠN</text>
{T.nong_dan(250, 640, 1.2, '#a85f5f', False, 'thuong', 22, 26)}
{T.nong_dan(540, 640, 1.2, '#4a6b7c', False, 'cuoi', 26, 22)}
{T.nguoi2(880, 640, 1.2, '#a85f5f', kieu_toc='ngan', net_mat='thuong', tay_T=22, tay_P=26)}
{T.nguoi2(1120, 640, 1.2, '#4a6b7c', kieu_toc='dai', toc='#241a12', net_mat='cuoi', tay_T=26, tay_P=22)}
{T.nguoi2(1370, 640, 1.2, '#6b4a32', kieu_toc='re', toc='#d8d8d8', da='#d6a97f', net_mat='buon', rau=True, non=True, tay_T=20, tay_P=30)}
</svg></div></body></html>'''
io.open('thu4.html','w',encoding='utf-8').write(h)
