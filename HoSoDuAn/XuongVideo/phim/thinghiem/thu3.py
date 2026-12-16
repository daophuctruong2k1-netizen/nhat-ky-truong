# -*- coding: utf-8 -*-
import thuvien as T, io

def canh(x, y, s, ao, nhan, **k):
    """Ve nhan vat roi dat dao cu DUNG VAO TAY."""
    return T.nong_dan(x, y, s, ao, **k), T.tay_o_dau(x, y, s, 'P', k.get('tay_P',16),
            k.get('khuyu_P',24), k.get('nghieng',0), k.get('cui',0)), \
           T.tay_o_dau(x, y, s, 'T', k.get('tay_T',16), k.get('khuyu_T',24),
            k.get('nghieng',0), k.get('cui',0))

a_sv, a_P, a_T = canh(230, 640, 1.15, '#6b4a32', 'cuốc đất',
                      non=True, net_mat='thuong', tay_T=62, tay_P=78,
                      cui=22, nghieng=-8, khuyu_T=26, khuyu_P=8)
b_sv, b_P, b_T = canh(630, 640, 1.15, '#4a6b7c', 'gánh hàng',
                      non=True, net_mat='thuong', tay_T=74, tay_P=18,
                      nghieng=5, buoc=16, khuyu_T=-46, khuyu_P=18)
c_sv, c_P, c_T = canh(1020, 640, 1.15, '#7a5c3a', 'cào muối',
                      non=True, net_mat='cuoi', tay_T=56, tay_P=70,
                      cui=12, buoc=22, khuyu_T=18, khuyu_P=6)
d_sv, d_P, d_T = canh(1400, 640, 1.15, '#8c6a4a', 'hoảng hốt',
                      non=True, net_mat='la', tay_T=106, tay_P=110,
                      nghieng=-12, xoay_dau=-7, khuyu_T=32, khuyu_P=32)

h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0}} #san{{width:1600px;height:900px;position:relative}}
.n{{font-family:BVP,sans-serif;font-size:26px;fill:#15110c}}
</style></head><body><div id="san"><svg viewBox="0 0 1600 900" width="1600" height="900">
<rect width="1600" height="900" fill="#cfe8f5"/>
<rect y="560" width="1600" height="80" fill="#7fae5c"/>
<rect y="640" width="1600" height="260" fill="#8b6246"/>

{a_sv}{T.cai_cuoc(a_P[0], a_P[1], 26, .88)}
<text class="n" x="230" y="740" text-anchor="middle">cuốc đất</text>

{b_sv}{T.don_ganh(630, 508, .6, -6)}
<text class="n" x="630" y="740" text-anchor="middle">gánh hàng</text>

{c_sv}{T.cai_cao(c_P[0], c_P[1], 22, .88)}
<text class="n" x="1020" y="740" text-anchor="middle">cào muối</text>

{d_sv}
<text class="n" x="1400" y="740" text-anchor="middle">hoảng hốt</text>
</svg></div></body></html>'''
io.open('thu3.html','w',encoding='utf-8').write(h)
