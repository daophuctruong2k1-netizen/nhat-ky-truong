# -*- coding: utf-8 -*-
"""Ba kieu bo cuc hoc tu khung that cua kenh mau."""
import io, sys, random
sys.path.insert(0, '.')
import canh, nguoi, hud
from bang import *

CANH_DANG_VE = 'lang_que'

def nv(x, y, c, ai='', **k):
    canh.kiem_dat(CANH_DANG_VE, y, ai)       # chan phai o tren dat, khong tren song
    return nguoi.bong(x, y, c) + nguoi.ve(x, y, c, **k)

def cum(x_tam, rong, y, c, n, seed=1, hang=3):
    """Dam dong GOM CUM, khong dan deu kin khung."""
    random.seed(seed)
    g = ''
    moi = max(1, n // hang)
    for h in range(hang - 1, -1, -1):
        k = 1.0 - h * 0.12
        cc = c * k
        yy = y - h * c * 0.17
        buoc = rong / max(1, moi)
        x0 = x_tam - rong/2 + (buoc*0.5 if h % 2 else 0)
        for i in range(moi):
            x = x0 + i*buoc + random.randint(-14, 14)
            g += nv(x, yy, cc, ai=f'nguoi dam dong hang {h}', da=random.randint(0,2), ao=random.randint(0,9),
                    quan=random.randint(0,2), toc=random.randint(0,2),
                    kieu_toc=random.choice(['ngan','ngan','dai','mu','non','bui']),
                    giay=random.randint(0,2),
                    mat=random.choice(['cuoi','cuoi','cuoi','thuong']),
                    hoa_van=random.choice(['','','soc','cham']),
                    tay_T=(random.randint(10,24), 12),
                    tay_P=(random.choice([14,20,118]), 12))
    return g

def kieu_A():
    """Dam dong gom giua + MOT nguoi RAT TO mep phai cat nua nguoi."""
    global CANH_DANG_VE
    CANH_DANG_VE = 'lang_que'
    g = canh.lang_que()
    g += cum(700, 780, Y_CHAN, CAO_DAM*0.86, 15, 5, 3)
    g += nv(1540, 876, H*0.62, ai='nguoi mep phai', da=0, ao=1, quan=0, toc=0, kieu_toc='ngan',
            mat='cuoi', hoa_van='soc', tay_T=(16,10), tay_P=(16,10))
    g += hud.dong_ho(7, 20, 'NĂM SÔNG ĐỔI DÒNG')
    g += hud.phu_de('Ba ao chết trắng')
    return g

def kieu_B():
    """Hai cum hai ben, khoang trong o giua — dung khi so hai phe."""
    global CANH_DANG_VE
    CANH_DANG_VE = 'lang_que'
    g = canh.lang_que()
    g += cum(330, 520, Y_CHAN, CAO_DAM*0.80, 12, 7, 3)
    g += cum(1270, 520, Y_CHAN, CAO_DAM*0.80, 12, 9, 3)
    g += nv(800, 838, CAO_CHINH*1.02, ai='Son', da=1, ao=4, quan=1, toc=0, kieu_toc='non',
            mat='buon', tay_T=(12,8), tay_P=(12,8))
    g += hud.dong_ho(7, 20, 'HAI PHE')
    g += hud.the_nhan_vat('SƠN AO TÔM', 'vay 600 triệu, ba ao chết trắng', 'NĂM 7')
    g += hud.phu_de('Sơn mất tất cả')
    return g

def kieu_C():
    """Mot nguoi chinh lech tam + vai nguoi nho phia sau — canh thoai.
       Canh ven song: dat dung duoc CHI TU y=709 tro xuong (bo cat truoc song)."""
    global CANH_DANG_VE
    CANH_DANG_VE = 'ven_song'
    g = canh.ven_song()
    g += cum(1215, 370, 748, CAO_DAM*0.54, 6, 13, 2)
    g += nv(520, 866, CAO_CHINH*0.96, ai='Hanh', da=0, ao=0, quan=0, toc=1,
            kieu_toc='dai', mat='cuoi', hoa_van='cham', tay_T=(14,10), tay_P=(120,44))
    g += nv(830, 838, CAO_CHINH*0.86, ai='Son', da=2, ao=5, quan=2, toc=0,
            kieu_toc='mu', mat='thuong', tay_T=(18,12), tay_P=(18,12))
    g += hud.dong_ho(12, 20, 'NĂM BÁNH TÉT')
    g += hud.the_nhan_vat('HẠNH TẠP HOÁ', 'một video chín mươi nghìn lượt xem', 'NĂM 12')
    g += hud.phu_de('Đơn về từ bốn mươi tỉnh')
    return g

ten = sys.argv[1] if len(sys.argv) > 1 else 'A'
g = {'A': kieu_A, 'B': kieu_B, 'C': kieu_C}[ten]()
html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
        f'@font-face{{font-family:BVP;src:url("../fonts/BeVietnamPro-Black.ttf")}}'
        f'html,body{{margin:0}}#san{{width:{W}px;height:{H}px;overflow:hidden}}</style></head>'
        f'<body><div id="san"><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">{g}</svg>'
        f'</div></body></html>')
io.open(f'bc{ten}.html','w',encoding='utf-8').write(html)
print('ok', ten)
