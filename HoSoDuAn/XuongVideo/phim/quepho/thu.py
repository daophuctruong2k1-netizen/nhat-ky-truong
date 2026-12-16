# -*- coding: utf-8 -*-
import io, sys
sys.path.insert(0, '.')
import nguoi
from bang import *
g = f'<rect width="{W}" height="{H}" fill="#CFE6F5"/>'
g += f'<rect y="{H*0.62:.0f}" width="{W}" height="{H*0.38:.0f}" fill="{CO}"/>'
mau = [(0,0,0,0,'ngan','cuoi',  (22,14),(22,14),0,'soc'),
       (1,1,1,1,'dai','cuoi',   (16,10),(16,10),1,''),
       (2,4,2,0,'mu','cuoi',    (20,12),(118,46),2,'cham'),
       (0,2,0,2,'bui','buon',   (12,8),(12,8),0,''),
       (1,5,1,0,'non','cuoi',   (124,40),(18,12),1,'soc'),
       (2,8,2,1,'hoi','gian',   (34,20),(34,20),2,'')]
TEN = ['HẠNH','SƠN','KIÊN','LÀI','TRANG','ĐẠT']
for i,(da,ao,qu,to,kt,mt,tT,tP,gi,hv) in enumerate(mau):
    x = 180 + i*215
    g += nguoi.bong(x, Y_CHAN, CAO_CHINH)
    g += nguoi.ve(x, Y_CHAN, CAO_CHINH, da=da, ao=ao, quan=qu, toc=to, kieu_toc=kt,
                  mat=mt, tay_T=tT, tay_P=tP, giay=gi, hoa_van=hv)
    if i < 2:
        g += nguoi.bien_ten(TEN[i], x, Y_CHAN, CAO_CHINH)
# ba bac chieu sau ben phai
for i,(ten,k) in enumerate(BAC.items()):
    x = 1430 + i*62
    g += nguoi.bong(x, Y_CHAN, CAO_DAM*k) + nguoi.ve(x, Y_CHAN, CAO_DAM*k, da=i, ao=i+3,
                                                      mat='cuoi', giay=i)
html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
        f'@font-face{{font-family:BVP;src:url("../fonts/BeVietnamPro-Black.ttf")}}'
        f'html,body{{margin:0}}#san{{width:{W}px;height:{H}px;overflow:hidden}}</style></head>'
        f'<body><div id="san"><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">{g}</svg>'
        f'</div></body></html>')
io.open('thu.html','w',encoding='utf-8').write(html)
print('ok')
