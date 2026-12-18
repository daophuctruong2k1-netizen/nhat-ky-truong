# -*- coding: utf-8 -*-
"""Lop TIEN CANH MO ve bang SVG, de ngay truoc ong kinh.
Lam bang SVG chu khong phai 3D vi: dat dung cho, dung mau, dung do mo,
va doi duoc ma khong phai render lai hai tieng.
Luat: tien canh la VIEN KHUNG, khong duoc che giua — nhan vat o giua.
"""
import math, random

W, H = 1080, 1920

# Moi noi mot loai tien canh — nhin la biet dang o dau.
LOAI = {
    'lang_que':  'la_chuoi',
    'ven_song':  'la_dua',
    'ruong':     'bong_lua',
    'hien_nha':  'la_chuoi',
    'quan_hanh': 'la_chuoi',
    'dau_cau':   'la_dua',
    'ao_tom':    'co_lau',
    'ao_chet':   'co_lau',
    'vuon_chuoi':'la_chuoi',
    'chuong_bo': 'co_lau',
    'lop_hoc':   '',
    'thanh_pho': 'canh_kho',     # pho: canh cay troc, khong xanh muot
    'phong_tro': 'day_dien',     # tro: day dien vat ngang goc khung
    'kho_hang':  'canh_kho',
    'cong_truong':'canh_kho',
    'tiem_sua_xe':'canh_kho',
    'phong_tro_2':'day_dien',
}
MAU = {'la_chuoi': '#16351A', 'la_dua': '#143018', 'bong_lua': '#2E3A16',
       'co_lau': '#1B3320', 'canh_kho': '#241D16', 'day_dien': '#191A1E'}


def _la_dai(x, y, dai, rong, goc, mau):
    """Mot chiec la thuon: cuong o goc, ban la xoe ra."""
    r = math.radians(goc)
    dx, dy = math.cos(r) * dai, math.sin(r) * dai
    nx, ny = -math.sin(r) * rong, math.cos(r) * rong
    return (f'<path d="M{x:.0f},{y:.0f} '
            f'Q{x+dx*0.5+nx:.0f},{y+dy*0.5+ny:.0f} {x+dx:.0f},{y+dy:.0f} '
            f'Q{x+dx*0.5-nx:.0f},{y+dy*0.5-ny:.0f} {x:.0f},{y:.0f} Z" '
            f'fill="{mau}"/>')


def ve(bc, seed=0):
    """Tra ve lop tien canh mo cho mot boi canh."""
    t = LOAI.get(bc if isinstance(bc, str) else '', 'la_chuoi')
    if not t:
        return ''
    r = random.Random(hash(str(bc)) % 9999 + seed)
    m = MAU[t]
    g = ''

    if t == 'day_dien':                      # pho tro: day dien vat cheo goc
        for i in range(3):
            y0 = H * (0.06 + i * 0.05) + r.randint(-20, 20)
            g += (f'<path d="M-40,{y0:.0f} Q{W*0.5:.0f},{y0 + 120 + i*40:.0f} '
                  f'{W+40},{y0 - 30:.0f}" fill="none" stroke="{m}" '
                  f'stroke-width="{13 - i*2}"/>')
        return f'<g class="tc" opacity="0.54" filter="url(#mo_tc)">{g}</g>'

    if t == 'canh_kho':                      # pho: canh cay troc la
        for ben in (0, 1):
            x0 = -60 if ben == 0 else W + 60
            h = 1 if ben == 0 else -1
            for i in range(3):
                y0 = H * (0.10 + i * 0.13) + r.randint(-30, 30)
                g += (f'<path d="M{x0},{y0:.0f} q{h*W*0.16:.0f},{r.randint(-40,40)} '
                      f'{h*W*0.30:.0f},{r.randint(40,130)}" fill="none" '
                      f'stroke="{m}" stroke-width="{r.randint(15,27)}" '
                      f'stroke-linecap="round"/>')
                for j in range(2):           # nhanh con
                    g += (f'<path d="M{x0 + h*W*0.13:.0f},{y0 + 20 + j*34:.0f} '
                          f'q{h*60:.0f},{r.randint(-40,40)} {h*110:.0f},'
                          f'{r.randint(20,80)}" fill="none" stroke="{m}" '
                          f'stroke-width="{r.randint(7,13)}" stroke-linecap="round"/>')
        return f'<g class="tc" opacity="0.56" filter="url(#mo_tc)">{g}</g>'

    # ---- la cay: hai cum o hai MEP DUOI, chua trong giua cho nhan vat ----
    cum = (
        (-30,        H * 0.995,  (-78, -8),  1.00),   # goc trai duoi
        (W + 30,     H * 0.985,  (188, 258), 0.92),   # goc phai duoi
        (-20,        H * 0.055,  (16, 62),   0.64),   # goc trai tren, nho hon
    )
    for cx, cy, (g0, g1), k in cum:
        n = 4 if k > 0.8 else 2
        for i in range(n):
            goc = r.uniform(g0, g1)
            dai = H * r.uniform(0.15, 0.26) * k
            if t == 'bong_lua':
                dai *= 0.74
            rong = dai * (0.055 if t == 'bong_lua' else
                          0.085 if t == 'la_dua' else 0.165)
            g += _la_dai(cx + r.randint(-30, 30), cy + r.randint(-40, 40),
                         dai, rong, goc, m)
            if t == 'bong_lua':              # them hat lua doc than
                for j in range(5):
                    rr = math.radians(goc)
                    px = cx + math.cos(rr) * dai * (0.3 + j * 0.14)
                    py = cy + math.sin(rr) * dai * (0.3 + j * 0.14)
                    g += (f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="9" ry="16" '
                          f'fill="{m}" transform="rotate({goc:.0f} {px:.0f} {py:.0f})"/>')
    return f'<g class="tc" opacity="0.58" filter="url(#mo_tc)">{g}</g>'


def bo_loc():
    """The <filter> lam mo — tien canh phai MO thi moi ra chieu sau."""
    return ('<filter id="mo_tc" x="-20%" y="-20%" width="140%" height="140%">'
            '<feGaussianBlur stdDeviation="17"/></filter>')
