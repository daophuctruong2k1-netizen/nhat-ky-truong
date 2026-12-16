# -*- coding: utf-8 -*-
"""Khung mau hoan chinh: boi canh dai ngang + dam dong so le + nguoi cat mep + HUD."""
import io, sys, random
sys.path.insert(0, '.')
import canh, nguoi, hud
from bang import *

g = canh.lang_que()

# --- dam dong: 4 hang so le, hang sau nho hon 11%, buoc 135px +-20 ngau nhien ---
random.seed(11)
for hang in (2, 1, 0):                         # 3 hang, hang sau ve TRUOC
    k = 1.0 - hang * 0.11
    c = CAO_DAM * k
    y = Y_CHAN - hang * 45
    buoc = 178 * k
    x0 = 120 + (buoc * 0.5 if hang % 2 else 0)
    n = int((W - 200) / buoc)
    for i in range(n):
        x = x0 + i * buoc + random.randint(-20, 20)
        g += nguoi.bong(x, y, c)
        g += nguoi.ve(x, y, c, da=random.randint(0,2), ao=random.randint(0,9),
                      quan=random.randint(0,2), toc=random.randint(0,2),
                      kieu_toc=random.choice(['ngan','ngan','dai','mu','non','bui']),
                      giay=random.randint(0,2), mat=random.choice(['cuoi','cuoi','cuoi','thuong']),
                      hoa_van=random.choice(['','','soc','cham']),
                      tay_T=(random.randint(10,26), 12),
                      tay_P=(random.choice([14,18,22,120]), 12))

# --- hai nguoi sat mep bi cat nua nguoi, to nhat (115%) ---
for x in (-10, W + 14):
    c = CAO_DAM * 1.15
    g += nguoi.bong(x, Y_CHAN + 10, c)
    g += nguoi.ve(x, Y_CHAN + 10, c, da=1, ao=3, quan=0, toc=0, mat='cuoi',
                  hoa_van='soc', tay_T=(18,12), tay_P=(18,12))

g += hud.dong_ho(7, 20, 'NĂM SÔNG ĐỔI DÒNG')
g += hud.the_nhan_vat('SƠN AO TÔM', 'vay 600 triệu, ba ao chết trắng', 'NĂM 7')
g += hud.phu_de('Ba ao chết trắng')

html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
        f'@font-face{{font-family:BVP;src:url("../fonts/BeVietnamPro-Black.ttf")}}'
        f'html,body{{margin:0}}#san{{width:{W}px;height:{H}px;overflow:hidden}}</style></head>'
        f'<body><div id="san"><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">{g}</svg>'
        f'</div></body></html>')
io.open('thu3.html','w',encoding='utf-8').write(html)
print('ok')
