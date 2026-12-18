# -*- coding: utf-8 -*-
"""Can mau cac anh nen 3D DA render — khong phai render lai.
Dat theo skill phoi-mau-dien-anh: sang 128-142, bao hoa 0.40-0.55,
tuong phan 45-64, lech nong-lanh trong khoang cho phep tung canh.
"""
import colorsys, os, sys
from PIL import Image, ImageEnhance, ImageFilter

D = os.path.dirname(os.path.abspath(__file__))

# Lech nong-lanh (R-B) mong muon theo CANH — moi noi mot cam xuc.
# Que va pho phai nhin ra ngay la HAI NOI KHAC NHAU, bang mau chu khong chi bang vat.
# R-B duong = am (nang, dat, nguoi); am = lanh (be tong, kinh, bong ram).
NHIET = {
    'lang_que':  (16, 30),    # theo skill, ha bot cho khoi am vang
    'ven_song':  (14, 28),
    'ruong':     (16, 30),
    'hien_nha':  (18, 32),
    'quan_hanh': (16, 32),
    'dau_cau':   (0, 14),     # noi giap ranh hai phe: trung tinh
    'thanh_pho': (-32, -18),  # pho: cach que it nhat 40 diem
    'phong_tro': (-34, -18),  # tro cong nhan: lanh nhat phim
    'ao_chet':   (-22, -6),   # ao chet: het sinh khi
}
# Theo skill phoi-mau-que-pho: QUE va PHO phai khac nhau ca ba so, khong chi nhiet.
# Que: sang hon, tuoi hon, am hon. Pho: toi hon, nhat hon, lanh hon.
CHUAN = {
    'que': dict(sang=(136, 147), bao_hoa=(0.42, 0.53), tuong_phan=(43, 57)),
    'pho': dict(sang=(124, 138), bao_hoa=(0.17, 0.27), tuong_phan=(44, 58)),
}
BEN = {'thanh_pho': 'pho', 'phong_tro': 'pho', 'ao_chet': 'pho'}  # ao chet: het sinh khi
TUONG_PHAN = (46, 66)

def do(im):
    s = im.convert('RGB').resize((132, 234))
    px = list(s.getdata()); n = len(px)
    ds = [0.299*p[0] + 0.587*p[1] + 0.114*p[2] for p in px]
    tb = sum(ds)/n
    sd = (sum((d-tb)**2 for d in ds)/n) ** 0.5
    bh = sum(colorsys.rgb_to_hsv(*[c/255 for c in p])[1] for p in px)/n
    rb = sum(p[0] for p in px)/n - sum(p[2] for p in px)/n
    return tb, bh, sd, rb

# ---- BANG MAU CO DINH (skill phoi-mau-que-pho) ----------------------------
# Day la mau chot cua "phoi mau hai hoa": ca khung chi dung MOT BO MAU,
# khong phai hang tram sac do lon xon nhu anh render ra.
BANG = {
 # Que: XANH LA la chinh, vang chi diem xuyet — khong de vang khe hai mat.
 'que': ['#C6DCE8', '#A8C8DC', '#B4C878', '#A0BC62', '#88B055', '#74984A',
         '#60803E', '#4C6634', '#D2BE70', '#B09060', '#8A6646', '#6B4C33',
         '#E8E2D0', '#5A5340'],
 # Pho: xam LANH nhung van co sac (xanh duong, bien hieu), khong duoc den thui.
 # Phai co du MUC TRUNG GIAN, khong thi mat duong roi vao ranh gioi hai mau
 # va loang lo thanh tung mang den — loi thay ro o canh pho.
 # Pho Viet Nam: mat tien nha phan lon la XAM-KEM trung tinh, khong phai
 # xanh duong choi. Chi them vai diem mau o bien hieu.
 'pho': ['#E6E7E4', '#D4D5D1', '#C2C3BE', '#B0B2AE', '#9EA1A0', '#8C9094',
         '#7A7F85', '#686D74', '#575C63', '#464B52', '#363B41', '#6E8CA8',
         '#C06A4A', '#D8AE62'],
}

def _bang_anh(ten):
    """Dung mot anh-bang-mau de Pillow quantize theo dung bo mau nay."""
    ms = [tuple(int(h[i:i+2], 16) for i in (1, 3, 5)) for h in BANG[ten]]
    p = Image.new('P', (1, 1))
    pal = []
    for m in ms:
        pal += list(m)
    pal += [0, 0, 0] * (256 - len(ms))
    p.putpalette(pal)
    return p

def phang_mau(im, ten, pha=0.72):
    """Ep anh ve BANG MAU co dinh, roi tron lai voi anh goc de con chi tiet.
       pha = 1.0 thi phang hoan toan nhu tranh ve; 0.0 thi giu nguyen."""
    # lam min truoc: bot lon nhon, khong thi quantize ra nhieu dom
    min_ = im.filter(ImageFilter.GaussianBlur(1.4))
    q = min_.quantize(palette=_bang_anh(ten), dither=Image.Dither.NONE).convert('RGB')
    return Image.blend(im, q, pha)

def _kenh(im, kr, kg, kb):
    return im.point([min(255, int(i*kr)) for i in range(256)] +
                    [min(255, int(i*kg)) for i in range(256)] +
                    [min(255, int(i*kb)) for i in range(256)])

def nang_bong(im, nguong=96, muc=0.76):
    """Nang rieng VUNG TOI len, giu vung sang nguyen.
       Pho co nha cao che nang nen bong do thanh mang den dac — phai nang."""
    b = [int(i + (nguong - i) * muc) if i < nguong else i for i in range(256)]
    return im.point(b * 3)


def can(f, canh):
    im = Image.open(f).convert('RGB')
    if BEN.get(canh) == 'pho':
        im = nang_bong(im)
    c = CHUAN[BEN.get(canh, 'que')]
    SANG, BAO_HOA = c['sang'], c['bao_hoa']
    TP = c['tuong_phan']
    lo, hi = NHIET.get(canh, (0, 24))
    giua = (lo + hi) / 2.0
    for vong in range(14):
        sang, bh, tp, rb = do(im)
        ok_s = SANG[0] <= sang <= SANG[1]
        ok_b = BAO_HOA[0] <= bh <= BAO_HOA[1]
        ok_r = lo <= rb <= hi
        if ok_s and ok_b and ok_r:
            break
        if not ok_s:                                  # chinh do sang
            im = ImageEnhance.Brightness(im).enhance(
                max(0.70, min(1.36, 1 + (sum(SANG)/2 - sang) / 420.0)))
        if not ok_b:                                  # chinh bao hoa
            im = ImageEnhance.Color(im).enhance(
                max(0.50, min(1.32, 1 + (sum(BAO_HOA)/2 - bh) * 1.15)))
        if not ok_r:                                  # chinh nong-lanh
            d = (giua - rb) / 255.0 * 0.42
            im = _kenh(im, 1 + d, 1 + d*0.16, 1 - d)
    for _ in range(5):                                # ep tuong phan vao khoang
        sang, bh, tp, rb = do(im)
        if TP[0] <= tp <= TP[1]:
            break
        im = ImageEnhance.Contrast(im).enhance(
            max(0.62, min(1.42, 1 + (sum(TP)/2 - tp) / 90.0)))
    sang, bh, tp, rb = do(im)
    if not (SANG[0] - 6 <= sang <= SANG[1] + 6):      # chinh sang lan cuoi
        im = ImageEnhance.Brightness(im).enhance(
            max(0.74, min(1.30, 1 + (sum(SANG)/2 - sang) / 360.0)))
        sang, bh, tp, rb = do(im)
    # ---- PHANG MAU: ca khung chi con mot bo mau -> hai hoa, de nhin ----
    # KHONG quantize nua: no lam vo chi tiet (mai nha loang den).
    # Thay bang giam nhe so sac do, giu nguyen hinh.
    im = im.filter(ImageFilter.SMOOTH)
    # Phang mau lam MAT bao hoa va keo nhiet ve giua -> phai can lai lan nua.
    for _ in range(8):
        sang, bh, tp, rb = do(im)
        ok = (SANG[0]-6 <= sang <= SANG[1]+6 and BAO_HOA[0] <= bh <= BAO_HOA[1]
              and lo <= rb <= hi)
        if ok:
            break
        if not (SANG[0]-6 <= sang <= SANG[1]+6):
            im = ImageEnhance.Brightness(im).enhance(
                max(0.78, min(1.26, 1 + (sum(SANG)/2 - sang) / 340.0)))
        if not (BAO_HOA[0] <= bh <= BAO_HOA[1]):
            im = ImageEnhance.Color(im).enhance(
                max(0.55, min(1.34, 1 + (sum(BAO_HOA)/2 - bh) * 1.5)))
        if not (lo <= rb <= hi):
            d = (giua - rb) / 255.0 * 0.46
            im = _kenh(im, 1 + d, 1 + d*0.14, 1 - d)
    sang, bh, tp, rb = do(im)

    # ghi ra JPG cho NHE — 45 anh PNG hon 100 MB, trinh duyet tai khong xue
    ra = f.rsplit('.', 1)[0] + '.jpg'
    im.save(ra, quality=90, optimize=True)
    if ra != f and os.path.exists(f):
        os.remove(f)
    return sang, bh, tp, rb, os.path.getsize(ra) // 1024

if __name__ == '__main__':
    thu = os.path.join(D, sys.argv[1] if len(sys.argv) > 1 else 'doc')
    fs = sorted(x for x in os.listdir(thu) if x.endswith(('.png', '.jpg')) and '__' in x)
    print(f'can {len(fs)} anh nen...')
    xau = 0
    for x in fs:
        canh = x.split('__')[0]
        s, b, t, r, kb = can(os.path.join(thu, x), canh)
        lo, hi = NHIET.get(canh, (0, 24))
        cc = CHUAN[BEN.get(canh, 'que')]
        nx = []
        if not (cc['sang'][0]-7 <= s <= cc['sang'][1]+7):  nx.append('SANG')
        if not (cc['tuong_phan'][0]-6 <= t <= cc['tuong_phan'][1]+6): nx.append('TUONG PHAN')
        if not (cc['bao_hoa'][0]-0.06 <= b <= cc['bao_hoa'][1]+0.06): nx.append('BAO HOA')
        if not (lo-8 <= r <= hi+8):            nx.append('NHIET')
        if nx: xau += 1
        print(f'  {x[:-4]:28s} sang{s:6.1f} bh{b:5.2f} tp{t:5.1f} R-B{r:+7.1f} '
              f'{kb:4d}KB  ' + ('  '.join(nx) if nx else 'dat'))
    print(f'\n{len(fs)-xau}/{len(fs)} anh dat')
