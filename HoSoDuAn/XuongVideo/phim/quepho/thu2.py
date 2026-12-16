# -*- coding: utf-8 -*-
import io, sys
sys.path.insert(0, '.')
import canh, nguoi
from bang import *
ten = sys.argv[1] if len(sys.argv) > 1 else 'lang_que'
g = canh.CANH[ten]()
# nguoi ba bac
for x, k, da, ao in ((300,'gan',0,0), (700,'gan',2,3), (1050,'giua',1,5),
                     (1250,'giua',3,2), (560,'xa',4,8), (900,'xa',0,6)):
    c = CAO_NGUOI * BAC[k]
    y = H*0.93 if k=='gan' else (H*0.80 if k=='giua' else H*0.72)
    g += nguoi.bong(x, y, c) + nguoi.ve(x, y, c, da=da, ao=ao, quan=da, toc=ao%4,
                                        mat='cuoi', tay_T=14, tay_P=14, giay=ao%4)
html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{{margin:0}}'
        f'#san{{width:{W}px;height:{H}px;overflow:hidden}}</style></head><body><div id="san">'
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">{g}</svg></div></body></html>')
io.open('thu2.html','w',encoding='utf-8').write(html)
print('ok', ten)
