# -*- coding: utf-8 -*-
"""Thu ghep: NEN 3D render san + NHAN VAT phang 2D + HUD."""
import io, sys, base64, random
sys.path.insert(0, '.')
import nguoi, hud, hoso
from bang import *

def anh_nen(canh, goc):
    f = f'ba_chieu/{canh}__{goc}.png'
    b = base64.b64encode(io.open(f, 'rb').read()).decode()
    return (f'<image x="0" y="0" width="{W}" height="{H}" '
            f'preserveAspectRatio="xMidYMid slice" '
            f'xlink:href="data:image/png;base64,{b}"/>')

def nv(x, y, c, ma=None, **k):
    t = hoso.ve_tham_so(ma, **k) if ma else k
    return nguoi.bong(x, y, c) + nguoi.ve(x, y, c, **t)

def dam(x_tam, rong, y, c, n, seed, hang=2):
    random.seed(seed); g = ''; moi = max(1, n // hang)
    for h in range(hang - 1, -1, -1):
        k = 1 - h * .13; cc, yy = c * k, y - h * c * .18
        b = rong / max(1, moi); x0 = x_tam - rong/2 + (b*.5 if h % 2 else 0)
        for i in range(moi):
            g += nv(x0 + i*b + random.randint(-12, 12), yy, cc,
                    da=random.randint(0,2), ao=random.randint(0,9),
                    quan=random.randint(0,2), toc=random.randint(0,2),
                    kieu_toc=random.choice(['ngan','dai','mu','non','bui']),
                    giay=random.randint(0,2), mat='cuoi',
                    hoa_van=random.choice(['','soc','cham']),
                    tay_T=(random.randint(10,24), 12), tay_P=(random.choice([14,118]), 12))
    return g

THU = [
 ('lang_que', 'toan',      lambda: nv(520, 700, 350, 'son') + dam(1200, 330, 660, 170, 6, 3),
                           7, 'NĂM THỨ NHẤT', (74, 31), 'SƠN AO TÔM',
                           'Sơn vay ba mươi triệu đào ao'),
 ('ven_song', 'tren_xuong',lambda: nv(760, 690, 300, 'son', mat='buon'),
                           7, 'SÔNG ĐỔI DÒNG', (41, 69), 'SƠN AO TÔM',
                           'Ba ao chết trắng trong bốn ngày'),
 ('lang_que', 'thap',      lambda: nv(560, 716, 392, 'son', mat='cuoi')
                                 + nv(900, 690, 330, 'hanh', mat='cuoi'),
                           12, 'KẺ GỤC CỨU NGƯỜI ĐỨNG', (62, 70), '',
                           'Lá xanh duy nhất là của Sơn'),
 ('thanh_pho','ben_hong',  lambda: nv(500, 706, 340, 'trang') + nv(1010, 686, 300, 'kien'),
                           15, 'CÁI GIÁ CỦA PHE PHỐ', (68, 67), '',
                           'Bốn mươi ba người lỡ đám tang'),
]

for i, (canh, goc, ve, nam, chuong, diem, the, chu) in enumerate(THU):
    g = anh_nen(canh, goc)
    g += ('<defs><linearGradient id="mo" x1="0" y1="0" x2="0" y2="1">'
          '<stop offset="0" stop-color="#17120C" stop-opacity="0"/>'
          '<stop offset=".45" stop-color="#17120C" stop-opacity=".32"/>'
          '<stop offset="1" stop-color="#17120C" stop-opacity=".62"/></linearGradient></defs>')
    g += ve()
    g += f'<rect x="0" y="664" width="{W}" height="236" fill="url(#mo)"/>'
    g += hud.dong_ho(nam, 20, chuong)
    if the: g += f'<rect x="40" y="596" width="{len(the)*24+56}" height="62" rx="14" fill="#F7EFD9" stroke="#231F20" stroke-width="5"/><text x="66" y="639" font-family="BVP,sans-serif" font-size="36" fill="#231F20">{the}</text>'
    g += hud.phu_de(chu)
    html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
            f'@font-face{{font-family:BVP;src:url("fonts/BeVietnamPro-Black.ttf")}}'
            f'html,body{{margin:0}}#san{{width:{W}px;height:{H}px;overflow:hidden}}</style>'
            f'</head><body><div id="san">'
            f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink">{g}</svg></div></body></html>')
    io.open(f'g{i}.html', 'w', encoding='utf-8').write(html)
    print('viet g%d.html  %s / %s' % (i, canh, goc))
