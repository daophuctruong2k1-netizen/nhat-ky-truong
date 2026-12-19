# -*- coding: utf-8 -*-
"""Dien xuat cho phim que-pho.

Moi kieu dien xuat la mot ham nhan pha p (0..1) va tra ve dict tham so cho
nguoi.ve(). Mot cau duoc chia thanh N pha; dungphim.py sinh ca N pha ra SVG
roi JS doi pha theo thoi gian -> nhan vat THAT SU cu dong, khong phai chi
xoay ca cum.

Moi hanh dong deu co:
  - tu the bat dau   (p = 0.0)
  - cac tu the giua  (0 < p < 1)
  - tu the ket thuc  (p = 1.0)
va dao cu di kem, ve theo dung pha do (xem ham dao_cu ben duoi).
"""
import math
import nguoi
from bang import VIEN, N_CHINH, N_NHO, TRANH, CO_TOI, DAT, BUN, KINH, TUONG

# ---------------------------------------------------------------- tien ich
def _nhip(p, lan=1.0):
    """Dao dong muot: 0 -> 1 -> 0 trong mot pha."""
    return math.sin(p * math.pi * lan)

def _tien(p):
    """Tien deu 0 -> 1, lam muot hai dau (ease in-out)."""
    return p * p * (3 - 2 * p)


# ---------------------------------------------------------------- bang dien
# Chu thich moi kieu: tu the bat dau -> giua -> ket thuc
DIEN = {

 # --- dung / cho doi -------------------------------------------------------
 'dung': lambda p: dict(
     tay_T=(16 + _nhip(p, 2) * 5, 12), tay_P=(16 - _nhip(p, 2) * 5, 12)),

 'cui_mat': lambda p: dict(                       # ngang mat -> cui xuong
     cui=_tien(p) * 13, tay_T=(9, 8), tay_P=(9, 8), mat='buon'),

 'nguoc_nhin': lambda p: dict(                    # thang -> ngua co nhin len
     cui=-_tien(p) * 15, tay_T=(14, 10), tay_P=(22 + _nhip(p) * 10, 16),
     mat='ha'),

 'xoe_tay': lambda p: dict(                       # tay buong -> xoe ra truoc
     tay_T=(14 + _tien(p) * 48, 10 + _tien(p) * 52),
     tay_P=(14 + _tien(p) * 48, 10 + _tien(p) * 52), mat='thuong'),

 'nhun_vai': lambda p: dict(                      # buong -> nhac vai -> buong
     tay_T=(18 + _nhip(p) * 54, 14 + _nhip(p) * 40),
     tay_P=(18 + _nhip(p) * 54, 14 + _nhip(p) * 40), mat='thuong'),

 'om_dau': lambda p: dict(                         # dung -> thup xuong om dau
     cui=18 + _tien(p) * 18, tay_T=(128, -78), tay_P=(128, -78), mat='buon'),

 'om_nguc': lambda p: dict(
     cui=10, tay_T=(58 + _nhip(p) * 6, 86), tay_P=(14, 10), mat='buon'),

 'quet_mat': lambda p: dict(                       # dua tay quet nuoc mat
     cui=8, tay_P=(70 + _nhip(p) * 16, 104), tay_T=(12, 10), mat='buon'),

 'khoanh_tay': lambda p: dict(
     tay_T=(74, 96), tay_P=(-72, -94), cui=4 + _nhip(p, 2) * 2, mat='thuong'),

 'chi_tay': lambda p: dict(                        # ha tay -> gio ngang chi
     tay_P=(_tien(p) * 104, 10 + _tien(p) * 8), tay_T=(18, 12), mat='thuong'),

 'vay_tay': lambda p: dict(
     tay_P=(118 + _nhip(p, 3) * 22, 24), tay_T=(16, 12), mat='cuoi'),

 # --- di chuyen ------------------------------------------------------------
 'buoc_di': lambda p: dict(
     chan_T=math.sin(p * 2 * math.pi) * 17, chan_P=-math.sin(p * 2 * math.pi) * 17,
     tay_T=(20 + math.sin(p * 2 * math.pi) * 20, 12),
     tay_P=(20 - math.sin(p * 2 * math.pi) * 20, 12)),

 'xach_tui': lambda p: dict(                       # mot tay xach, buoc deu
     chan_T=math.sin(p * 2 * math.pi) * 15, chan_P=-math.sin(p * 2 * math.pi) * 15,
     tay_P=(8, 6), tay_T=(20 + math.sin(p * 2 * math.pi) * 16, 12), cui=4),

 'chay': lambda p: dict(
     chan_T=math.sin(p * 2 * math.pi) * 30, chan_P=-math.sin(p * 2 * math.pi) * 30,
     tay_T=(44 + math.sin(p * 2 * math.pi) * 34, 58),
     tay_P=(44 - math.sin(p * 2 * math.pi) * 34, 58), cui=9, mat='ha'),

 'quay_nguoi': lambda p: dict(                     # xoay lung -> quay mat lai
     tay_T=(16, 12), tay_P=(16, 12), nghieng=(1 - _tien(p)) * 4),

 # --- lam viec tay chan ----------------------------------------------------
 'cuoc_dat': lambda p: dict(                       # gio cuoc len -> bo xuong
     cui=14 + _nhip(p) * 20,
     tay_T=(-18 + _tien(p) * 96, 30 + _tien(p) * 26),
     tay_P=(-12 + _tien(p) * 98, 26 + _tien(p) * 24), mat='thuong'),

 'be_thung': lambda p: dict(                       # cui nhac -> len vai -> dat
     cui=26 - _tien(p) * 24,
     tay_T=(58 + _tien(p) * 58, 92 - _tien(p) * 26),
     tay_P=(-56 - _tien(p) * 56, -90 + _tien(p) * 24), mat='thuong'),

 'xep_hang': lambda p: dict(                       # nhac mon hang len ke
     cui=16 - _tien(p) * 18,
     tay_P=(40 + _tien(p) * 78, 60 - _tien(p) * 22), tay_T=(16, 12)),

 'keo_cua': lambda p: dict(
     cui=10 - _tien(min(1, p*1.6)) * 14 + max(0, p-0.62) * 44,
     tay_T=(52 + _tien(min(1, p*1.6)) * 92 - max(0, p-0.62) * 220,
            70 - _tien(min(1, p*1.6)) * 40 + max(0, p-0.62) * 90),
     tay_P=(48 + _tien(min(1, p*1.6)) * 94 - max(0, p-0.62) * 224,
            66 - _tien(min(1, p*1.6)) * 38 + max(0, p-0.62) * 88), mat='cuoi'),
 'dap_bua': lambda p: dict(                        # vung bua len -> dap xuong
     cui=8 + _nhip(p) * 16,
     tay_P=(-120 + _tien(p) * 186, -40 + _tien(p) * 76), tay_T=(34, 46)),

 'leo_giao': lambda p: dict(                       # tay voi len, chan dap bac
     cui=6, tay_T=(132 + _nhip(p) * 16, 28),
     tay_P=(96 + _nhip(p, 2) * 40, 34),
     chan_T=14 + _nhip(p) * 16, chan_P=-10 - _nhip(p) * 12),

 'van_oc': lambda p: dict(                         # ngoi, tay van toi van lui
     cui=22, tay_P=(62 + math.sin(p * 2 * math.pi) * 26, 94), tay_T=(20, 16),
     mat='thuong'),

 'goi_banh': lambda p: dict(                       # hai tay gap la, buoc day
     cui=24, tay_T=(54 + _nhip(p, 2) * 12, 88), tay_P=(-52 - _nhip(p, 2) * 12, -86)),

 'chat_la': lambda p: dict(                        # gio dao -> chat xuong
     cui=10 + _nhip(p) * 10,
     tay_P=(-92 + _tien(p) * 150, -30 + _tien(p) * 62), tay_T=(42, 54)),

 'trong_cay': lambda p: dict(                      # cui moi ho, dat cay, lap
     cui=30 + _nhip(p) * 8, tay_T=(62, 98), tay_P=(58 + _nhip(p, 2) * 14, 94)),

 'voc_nuoc': lambda p: dict(                       # cui vo nuoc -> dung len
     cui=32 - _tien(p) * 30, tay_T=(66 - _tien(p) * 30, 100),
     tay_P=(62 - _tien(p) * 28, 96)),

 'viet_bang': lambda p: dict(                      # tay dua phan ngang bang
     tay_P=(106 + math.sin(p * 2 * math.pi) * 18, 22), tay_T=(14, 10),
     cui=2, mat='thuong'),

 'quet_son': lambda p: dict(                       # keo co son tu trai sang phai
     cui=12, tay_P=(72 + math.sin(p * 2 * math.pi) * 30, 58), tay_T=(22, 18)),

 'cam_co': lambda p: dict(                         # cui cam co xuong dat
     cui=22 + _nhip(p) * 10, tay_P=(56 + _nhip(p) * 18, 88), tay_T=(18, 14)),

 'dem_tien': lambda p: dict(                       # hai tay truoc nguc, dem
     cui=14, tay_T=(60, 94), tay_P=(-56 - _nhip(p, 4) * 10, -92)),

 'dua_hang': lambda p: dict(                       # voi len gia -> dua ra truoc
     tay_P=(_tien(p) * 86, 14 + _tien(p) * 46), tay_T=(16, 12), cui=4, mat='cuoi'),

 'nghe_dien_thoai': lambda p: dict(                # ap dien thoai vao tai
     tay_P=(126, 118), tay_T=(14, 10), cui=3 + _nhip(p, 2) * 2, mat='thuong'),

 'vo_cot': lambda p: dict(                         # dat tay len cot, vo hai cai
     tay_P=(96 + _nhip(p, 4) * 14, 30), tay_T=(16, 12), mat='thuong'),

 'dang_tay': lambda p: dict(                       # dang hai tay cham hai tuong
     tay_T=(_tien(p) * 92, 8), tay_P=(_tien(p) * 92, 8), mat='thuong'),

 'keo_thung': lambda p: dict(                      # nam thung -> thung truot ra
     tay_T=(38 - _tien(p) * 24, 22), tay_P=(34 - _tien(p) * 22, 20),
     cui=6, mat='thuong'),

 'treo_day': lambda p: dict(                       # cuon day -> treo len dinh
     cui=12 - _tien(p) * 14, tay_P=(44 + _tien(p) * 92, 64 - _tien(p) * 30),
     tay_T=(20, 16)),

 'ngoi_xe_lan': lambda p: dict(
     chan_T=-74, chan_P=-70, cui=6,
     tay_T=(84 + _nhip(p, 2) * 14, 30), tay_P=(80 + _nhip(p, 2) * 16, 28),
     mat='thuong'),
 'van_oc_ngoi': lambda p: dict(
     chan_T=-74, chan_P=-70, cui=10,
     tay_T=(96 + _nhip(p, 3) * 14, 26), tay_P=(104 + _nhip(p, 3) * 16, 22),
     mat='thuong'),
 'dat_bo': lambda p: dict(
     tay_T=(18 + _nhip(p, 2) * 6, 14),
     tay_P=(62 + _tien(p) * 16, 22), mat='buon',
     chan_T=_nhip(p, 2) * 13, chan_P=-_nhip(p, 2) * 13),
 'nga_giao': lambda p: dict(
     cui=_tien(p) * 84, chan_T=-_tien(p) * 52, chan_P=-_tien(p) * 46,
     tay_T=(-40 - _tien(p) * 60, 20), tay_P=(-36 - _tien(p) * 64, 18), mat='buon'),
 'ngoi_thup': lambda p: dict(                      # thup xuong, KHONG gap ngang
     cui=16 + _tien(p) * 18, chan_T=-46 - _tien(p) * 16,
     chan_P=-42 - _tien(p) * 14,
     tay_T=(44 + _tien(p) * 20, 96), tay_P=(40 + _tien(p) * 22, 92), mat='buon'),
 'vot_tom': lambda p: dict(
     cui=22 + _nhip(p) * 18,
     tay_T=(64 + _nhip(p) * 34, 36), tay_P=(60 + _nhip(p) * 36, 32), mat='buon'),
 'quay_video': lambda p: dict(
     tay_T=(74 + _nhip(p, 2) * 8, 86), tay_P=(16, 12), mat='cuoi'),
 'dap_chan': lambda p: dict(                       # dam dat cho chat
     cui=12, chan_P=_nhip(p, 2) * 22, tay_T=(18, 14), tay_P=(18, 14)),
}

# cac net mat co the ghi de tu kich ban
NET_MAT = ('cuoi', 'thuong', 'buon', 'gian', 'ha', 'nham')


# ---------------------------------------------------------------- dao cu
def dao_cu(kieu, x, y_chan, cao, p=0.0, huong=1):
    """Dao cu di kem hanh dong. Dao cu CAM TAY duoc dat dung vao ban tay
       (tinh bang nguoi.vi_tri_tay) nen tay that su nam lay no."""
    if kieu not in DIEN:
        return ''
    t = DIEN[kieu](p)
    cui = t.get('cui', 0)
    s = cao / 500.0
    h = huong
    # San net phai HA theo co nguoi: nguoi trong dam dong chi cao ~80px,
    # de san 2,4 thi net nuot het mau ao va mat -> ca dam den thui.
    nc = max(0.85 if s < 0.42 else 2.4, N_CHINH * s * 1.5)

    def tay(ben):
        g = t.get('tay_P' if ben == 'P' else 'tay_T', (16, 12))
        return nguoi.vi_tri_tay(x, y_chan, cao, g, ben, cui)

    # ---------- dung cu co can: cuoc, bua, dao ----------
    # can quay theo PHA: gio cao (goc am) -> bo xuong dat (goc duong),
    # goc tinh tu phuong thang dung, goc dat tai ban tay phai.
    if kieu in ('cuoc_dat', 'dap_bua', 'chat_la'):
        bx, by = tay('P')
        g0, g1, dai, mau_can = {
            'cuoc_dat': (-66,  58, 230, '#8B5F39'),
            'dap_bua':  (-78,  42, 175, '#8B5F39'),
            'chat_la':  (-58,  46, 150, '#6B4A2E'),
        }[kieu]
        goc = g0 + _tien(p) * (g1 - g0)
        a = math.radians(goc)
        ux, uy = h * math.sin(a), math.cos(a)
        ex, ey = bx + ux * dai * s, by + uy * dai * s
        g = (f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
             f'stroke="{mau_can}" stroke-width="{12*s:.1f}" stroke-linecap="round"/>')
        gd = math.degrees(math.atan2(uy, ux))
        if kieu == 'cuoc_dat':
            # moi truong phan ung: ho ao sau dan, dong dat dap len ben canh
            rh = (60 + _tien(p) * 110) * s
            g = (f'<ellipse cx="{x + h*120*s:.1f}" cy="{y_chan + 6*s:.1f}" '
                 f'rx="{rh:.1f}" ry="{rh*0.34:.1f}" fill="#6B5A3A" stroke="{VIEN}" '
                 f'stroke-width="{nc:.1f}"/>'
                 f'<ellipse cx="{x + h*120*s:.1f}" cy="{y_chan + 10*s:.1f}" '
                 f'rx="{rh*0.74:.1f}" ry="{rh*0.22:.1f}" fill="#4E86A8" '
                 f'opacity="{0.25 + _tien(p)*0.55:.2f}"/>'
                 f'<path d="M{x - h*140*s:.1f},{y_chan + 4*s:.1f} '
                 f'q{h*44*s:.1f},{-(26 + _tien(p)*40)*s:.1f} {h*88*s:.1f},{4*s:.1f} Z" '
                 f'fill="#7A6540" stroke="{VIEN}" stroke-width="{nc:.1f}" '
                 f'stroke-linejoin="round"/>') + g
            g += (f'<g transform="translate({ex:.1f} {ey:.1f}) rotate({gd:.1f})">'
                  f'<path d="M{-6*s:.1f},{-12*s:.1f} l{16*s:.1f},{-26*s:.1f} '
                  f'l{26*s:.1f},{20*s:.1f} l{-22*s:.1f},{30*s:.1f} Z" fill="#8F99A3" '
                  f'stroke="{VIEN}" stroke-width="{nc:.1f}" stroke-linejoin="round"/></g>')
        elif kieu == 'dap_bua':
            g += (f'<g transform="translate({ex:.1f} {ey:.1f}) rotate({gd:.1f})">'
                  f'<rect x="{-26*s:.1f}" y="{-16*s:.1f}" width="{52*s:.1f}" '
                  f'height="{32*s:.1f}" rx="{5*s:.1f}" fill="#7C848C" stroke="{VIEN}" '
                  f'stroke-width="{nc:.1f}"/></g>')
        else:
            g += (f'<g transform="translate({ex:.1f} {ey:.1f}) rotate({gd:.1f})">'
                  f'<path d="M{-8*s:.1f},{-9*s:.1f} l{96*s:.1f},{-6*s:.1f} '
                  f'l{4*s:.1f},{20*s:.1f} l{-100*s:.1f},{4*s:.1f} Z" fill="#CDD4DA" '
                  f'stroke="{VIEN}" stroke-width="{nc:.1f}" stroke-linejoin="round"/></g>')
        return g

    # ---------- vat cam mot tay ----------
    if kieu == 'dat_bo':
        bx, by = tay('P')
        cx = x + h * 270 * s
        cb = 250 * s
        g = (f'<path d="M{bx:.1f},{by:.1f} Q{(bx+cx)/2:.1f},{by + 40*s:.1f} '
             f'{cx - h*66*s:.1f},{y_chan - cb*0.82:.1f}" fill="none" '
             f'stroke="#A98B5E" stroke-width="{5*s:.1f}"/>')
        g += (f'<ellipse cx="{cx:.1f}" cy="{y_chan - cb*0.52:.1f}" '
              f'rx="{cb*0.62:.1f}" ry="{cb*0.36:.1f}" fill="#C9A878" '
              f'stroke="{VIEN}" stroke-width="{nc:.1f}"/>')
        for dxx in (-0.42, -0.16, 0.16, 0.42):
            g += (f'<path d="M{cx + cb*dxx:.1f},{y_chan - cb*0.26:.1f} '
                  f'l{cb*0.11:.1f},0 l{cb*0.015:.1f},{cb*0.26:.1f} '
                  f'l{-cb*0.14:.1f},0 Z" fill="#B08F60" stroke="{VIEN}" '
                  f'stroke-width="{nc*0.85:.1f}" stroke-linejoin="round"/>')
        g += (f'<ellipse cx="{cx - h*cb*0.62:.1f}" cy="{y_chan - cb*0.80:.1f}" '
              f'rx="{cb*0.26:.1f}" ry="{cb*0.22:.1f}" fill="#C9A878" stroke="{VIEN}" '
              f'stroke-width="{nc:.1f}"/>')
        for s_ in (-1, 1):
            g += (f'<path d="M{cx - h*cb*0.62 + s_*cb*0.16:.1f},'
                  f'{y_chan - cb*0.96:.1f} q{s_*cb*0.10:.1f},{-cb*0.16:.1f} '
                  f'{s_*cb*0.02:.1f},{-cb*0.22:.1f}" fill="none" stroke="{VIEN}" '
                  f'stroke-width="{nc*1.1:.1f}" stroke-linecap="round"/>')
        g += (f'<circle cx="{cx - h*cb*0.70:.1f}" cy="{y_chan - cb*0.84:.1f}" '
              f'r="{cb*0.045:.1f}" fill="{VIEN}"/>')
        return g

    if kieu in ('nga_giao', 'leo_giao'):
        # gian giao sat sau lung + thanh go roi theo pha
        gx = x + h * 150 * s
        g = ''
        for i in range(3):
            g += (f'<line x1="{gx - 70*s:.1f}" y1="{y_chan:.1f}" '
                  f'x2="{gx - 70*s:.1f}" y2="{y_chan - 520*s:.1f}" stroke="#9AA3AA" '
                  f'stroke-width="{13*s:.1f}" stroke-linecap="round"/>')
            g += (f'<line x1="{gx + 90*s:.1f}" y1="{y_chan:.1f}" '
                  f'x2="{gx + 90*s:.1f}" y2="{y_chan - 520*s:.1f}" stroke="#9AA3AA" '
                  f'stroke-width="{13*s:.1f}" stroke-linecap="round"/>')
            break
        for r_ in range(4):
            yy = y_chan - 110 * s - r_ * 135 * s
            g += (f'<line x1="{gx - 86*s:.1f}" y1="{yy:.1f}" x2="{gx + 106*s:.1f}" '
                  f'y2="{yy:.1f}" stroke="#B9854A" stroke-width="{11*s:.1f}" '
                  f'stroke-linecap="round"/>')
        if kieu == 'leo_giao':
            return g
        rr = _tien(p)
        g += (f'<g transform="translate({gx - 40*s + rr*30*s:.1f} '
              f'{y_chan - 470*s + rr*430*s:.1f}) rotate({rr*140:.0f})">'
              f'<rect x="{-60*s:.1f}" y="{-7*s:.1f}" width="{120*s:.1f}" '
              f'height="{14*s:.1f}" fill="#B9854A" stroke="{VIEN}" '
              f'stroke-width="{nc:.1f}"/></g>')
        if p > 0.55:                 # bui bay len khi cham dat
            for i in range(5):
                g += (f'<circle cx="{x + (i-2)*34*s:.1f}" cy="{y_chan - 14*s:.1f}" '
                      f'r="{(10 + i*3)*s:.1f}" fill="#C9BFA8" '
                      f'opacity="{(p-0.55)*1.4:.2f}"/>')
        return g

    if kieu == 'vot_tom':
        bx, by = tay('P')
        ex, ey = bx + h * 120 * s, by + 120 * s
        g = (f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
             f'stroke="#8B5F39" stroke-width="{9*s:.1f}" stroke-linecap="round"/>'
             f'<ellipse cx="{ex:.1f}" cy="{ey + 20*s:.1f}" rx="{54*s:.1f}" '
             f'ry="{24*s:.1f}" fill="#E7E2D4" opacity=".85" stroke="{VIEN}" '
             f'stroke-width="{nc:.1f}"/>')
        for i in range(4):           # tom chet trang trong vot
            g += (f'<ellipse cx="{ex + (i-1.5)*20*s:.1f}" cy="{ey + 16*s:.1f}" '
                  f'rx="{13*s:.1f}" ry="{6*s:.1f}" fill="#FBF6EC" stroke="{VIEN}" '
                  f'stroke-width="{nc*0.7:.1f}"/>')
        return g

    if kieu == 'quay_video':
        bx, by = tay('T')
        return (f'<rect x="{bx-16*s:.1f}" y="{by-30*s:.1f}" width="{32*s:.1f}" '
                f'height="{58*s:.1f}" rx="{5*s:.1f}" fill="#2B3440" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>'
                f'<circle cx="{bx:.1f}" cy="{by-14*s:.1f}" r="{7*s:.1f}" '
                f'fill="#6FBF73"/>'
                f'<rect x="{x - 110*s:.1f}" y="{y_chan - 120*s:.1f}" '
                f'width="{220*s:.1f}" height="{16*s:.1f}" fill="#8B5F39" '
                f'stroke="{VIEN}" stroke-width="{nc*0.8:.1f}"/>'
                + ''.join(f'<rect x="{x - 90*s + i*62*s:.1f}" '
                          f'y="{y_chan - 150*s:.1f}" width="{46*s:.1f}" '
                          f'height="{32*s:.1f}" rx="{9*s:.1f}" fill="#4E9B36" '
                          f'stroke="{VIEN}" stroke-width="{nc:.1f}"/>' for i in range(3)))

    if kieu == 'xach_tui':
        bx, by = tay('P')
        w, hh = 78 * s, 96 * s
        return (f'<path d="M{bx-w/2:.1f},{by+10*s:.1f} h{w:.1f} l{-8*s:.1f},{hh:.1f} '
                f'h{-(w-16*s):.1f} Z" fill="#9C6B46" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}" stroke-linejoin="round"/>'
                f'<path d="M{bx-18*s:.1f},{by+10*s:.1f} q{18*s:.1f},{-26*s:.1f} '
                f'{36*s:.1f},0" fill="none" stroke="{VIEN}" stroke-width="{nc:.1f}"/>')

    if kieu == 'cam_co':
        bx, by = tay('P')
        return (f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx:.1f}" y2="{by-96*s:.1f}" '
                f'stroke="#8B5F39" stroke-width="{7*s:.1f}" stroke-linecap="round"/>'
                f'<path d="M{bx:.1f},{by-96*s:.1f} l{h*54*s:.1f},{16*s:.1f} '
                f'l{-h*54*s:.1f},{16*s:.1f} Z" fill="#D94A32" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}" stroke-linejoin="round"/>')

    if kieu == 'nghe_dien_thoai':
        bx, by = tay('P')
        return (f'<rect x="{bx-13*s:.1f}" y="{by-22*s:.1f}" width="{26*s:.1f}" '
                f'height="{46*s:.1f}" rx="{5*s:.1f}" fill="#2B3440" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>')

    if kieu == 'dem_tien':
        bx, by = tay('P'); ax, ay = tay('T')
        cx, cy = (bx + ax) / 2, (by + ay) / 2
        n = 1 + int(_tien(p) * 5)
        return ''.join(f'<rect x="{cx-30*s:.1f}" y="{cy-i*11*s:.1f}" width="{60*s:.1f}" '
                       f'height="{26*s:.1f}" rx="{3*s:.1f}" fill="#C8D6A8" '
                       f'stroke="{VIEN}" stroke-width="{nc*0.75:.1f}"/>' for i in range(n))

    if kieu == 'dua_hang':
        bx, by = tay('P')
        return (f'<rect x="{bx-26*s:.1f}" y="{by-24*s:.1f}" width="{52*s:.1f}" '
                f'height="{48*s:.1f}" rx="{5*s:.1f}" fill="#E8503A" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>')

    if kieu == 'be_thung':
        bx, by = tay('P'); ax, ay = tay('T')
        cx, cy = (bx + ax) / 2, (by + ay) / 2
        w = 112 * s
        return (f'<rect x="{cx-w/2:.1f}" y="{cy-w*0.36:.1f}" width="{w:.1f}" '
                f'height="{w*0.80:.1f}" rx="{6*s:.1f}" fill="#C79A63" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>'
                f'<line x1="{cx-w/2:.1f}" y1="{cy-w*0.06:.1f}" x2="{cx+w/2:.1f}" '
                f'y2="{cy-w*0.06:.1f}" stroke="{VIEN}" stroke-width="{nc*0.65:.1f}"/>')

    if kieu == 'xep_hang':
        bx, by = tay('P')
        return (f'<rect x="{bx-22*s:.1f}" y="{by-20*s:.1f}" width="{44*s:.1f}" '
                f'height="{38*s:.1f}" rx="{4*s:.1f}" fill="#F2A03D" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>')

    if kieu == 'keo_thung':
        bx, by = tay('T')
        dai = (300 - _tien(p) * 250) * s
        return (f'<path d="M{bx:.1f},{by:.1f} q{h*dai*0.5:.1f},{46*s:.1f} '
                f'{h*dai:.1f},{14*s:.1f}" fill="none" stroke="#B99A6B" '
                f'stroke-width="{9*s:.1f}" stroke-linecap="round"/>')

    if kieu == 'treo_day':
        bx, by = tay('P')
        r = 34 * s
        return (f'<circle cx="{bx:.1f}" cy="{by+r*0.4:.1f}" r="{r:.1f}" fill="none" '
                f'stroke="#B99A6B" stroke-width="{8*s:.1f}"/>'
                f'<circle cx="{bx:.1f}" cy="{by+r*0.4:.1f}" r="{r*0.58:.1f}" fill="none" '
                f'stroke="#B99A6B" stroke-width="{7*s:.1f}"/>')

    # ---------- vat trong canh (ve truoc nguoi, nam sau lung) ----------
    if kieu == 'keo_cua':
        # quan tap hoa: mai ton + hai cot + cua cuon keo len
        hc = (330 - _tien(p) * 288) * s
        w  = 470 * s
        dinh = y_chan - 430 * s
        return (f'<rect x="{x-w/2-16*s:.1f}" y="{dinh-34*s:.1f}" width="{w+32*s:.1f}" '
                f'height="{30*s:.1f}" rx="{4*s:.1f}" fill="#9AA3AA" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>'
                f'<rect x="{x-w/2-14*s:.1f}" y="{dinh:.1f}" width="{14*s:.1f}" '
                f'height="{430*s:.1f}" fill="#C7B89A" stroke="{VIEN}" '
                f'stroke-width="{nc*0.8:.1f}"/>'
                f'<rect x="{x+w/2:.1f}" y="{dinh:.1f}" width="{14*s:.1f}" '
                f'height="{430*s:.1f}" fill="#C7B89A" stroke="{VIEN}" '
                f'stroke-width="{nc*0.8:.1f}"/>'
                f'<rect x="{x-w/2:.1f}" y="{dinh:.1f}" width="{w:.1f}" '
                f'height="{430*s:.1f}" fill="#EFE7D2"/>'
                f'<rect x="{x-w/2:.1f}" y="{dinh:.1f}" width="{w:.1f}" height="{hc:.1f}" '
                f'fill="#8E979E" stroke="{VIEN}" stroke-width="{nc:.1f}"/>'
                + ''.join(f'<line x1="{x-w/2:.1f}" y1="{dinh+i*22*s:.1f}" '
                          f'x2="{x+w/2:.1f}" y2="{dinh+i*22*s:.1f}" stroke="{VIEN}" '
                          f'stroke-width="{nc*0.45:.1f}"/>'
                          for i in range(1, max(1, int(hc / (22*s))))))

    if kieu == 'viet_bang' and False:
        w, hh = 330 * s, 230 * s
        by = y_chan - 470 * s
        g = (f'<rect x="{x-w/2:.1f}" y="{by:.1f}" width="{w:.1f}" height="{hh:.1f}" '
             f'rx="{7*s:.1f}" fill="#2C3A33" stroke="{VIEN}" stroke-width="{nc:.1f}"/>')
        for i in range(3):
            l = min(1, max(0, p * 3 - i))
            if l > 0:
                g += (f'<line x1="{x-w*0.40:.1f}" y1="{by+hh*(0.26+i*0.24):.1f}" '
                      f'x2="{x-w*0.40 + w*0.78*l:.1f}" y2="{by+hh*(0.26+i*0.24):.1f}" '
                      f'stroke="#FFFFFF" stroke-width="{6*s:.1f}" stroke-linecap="round"/>')
        return g

    if kieu == 'quet_son':
        w, hh = 250 * s, 140 * s
        by = y_chan - 330 * s
        return (f'<rect x="{x-w/2:.1f}" y="{by:.1f}" width="{w:.1f}" height="{hh:.1f}" '
                f'rx="{5*s:.1f}" fill="#A8703C" stroke="{VIEN}" stroke-width="{nc:.1f}"/>'
                f'<rect x="{x-w/2:.1f}" y="{by:.1f}" width="{w*_tien(p):.1f}" '
                f'height="{hh:.1f}" fill="#E8C44A"/>')

    if kieu in ('ngoi_xe_lan', 'van_oc_ngoi'):
        yb = y_chan                      # banh lon sau, cho ngoi, gac chan
        r = 86 * s
        g = (f'<circle cx="{x - h*18*s:.1f}" cy="{yb - r:.1f}" r="{r:.1f}" fill="none" '
             f'stroke="#3A3A3A" stroke-width="{11*s:.1f}"/>')
        for a in range(0, 360, 45):
            g += (f'<line x1="{x - h*18*s:.1f}" y1="{yb - r:.1f}" '
                  f'x2="{x - h*18*s + math.cos(math.radians(a))*r:.1f}" '
                  f'y2="{yb - r + math.sin(math.radians(a))*r:.1f}" '
                  f'stroke="#9AA3AA" stroke-width="{4*s:.1f}"/>')
        g += (f'<circle cx="{x + h*86*s:.1f}" cy="{yb - 26*s:.1f}" r="{26*s:.1f}" '
              f'fill="#3A3A3A" stroke="{VIEN}" stroke-width="{nc:.1f}"/>')
        g += (f'<rect x="{min(x - h*56*s, x + h*56*s):.1f}" y="{yb - 150*s:.1f}" '
              f'width="{112*s:.1f}" height="{18*s:.1f}" rx="{5*s:.1f}" fill="#2C638B" '
              f'stroke="{VIEN}" stroke-width="{nc:.1f}"/>')
        g += (f'<line x1="{x + h*48*s:.1f}" y1="{yb - 150*s:.1f}" '
              f'x2="{x + h*92*s:.1f}" y2="{yb - 60*s:.1f}" stroke="#7C848C" '
              f'stroke-width="{9*s:.1f}" stroke-linecap="round"/>')
        if kieu == 'van_oc_ngoi':        # xe may dang sua truoc mat
            gx = x + h * 172 * s
            g += (f'<circle cx="{gx:.1f}" cy="{yb-72*s:.1f}" r="{66*s:.1f}" '
                  f'fill="#3A3A3A" stroke="{VIEN}" stroke-width="{nc:.1f}"/>'
                  + ''.join(f'<line x1="{gx:.1f}" y1="{yb-72*s:.1f}" '
                            f'x2="{gx + math.cos(math.radians(p*360+a))*58*s:.1f}" '
                            f'y2="{yb-72*s + math.sin(math.radians(p*360+a))*58*s:.1f}" '
                            f'stroke="#C9CED3" stroke-width="{4*s:.1f}"/>'
                            for a in (0, 90, 180, 270)))
        return g

    if kieu == 'van_oc':
        gx = x + h * 150 * s
        goc = p * 360
        return (f'<rect x="{min(gx, gx-h*150*s):.1f}" y="{y_chan-150*s:.1f}" '
                f'width="{150*s:.1f}" height="{52*s:.1f}" rx="{10*s:.1f}" '
                f'fill="#B23A2E" stroke="{VIEN}" stroke-width="{nc:.1f}"/>'
                f'<circle cx="{gx:.1f}" cy="{y_chan-50*s:.1f}" r="{50*s:.1f}" '
                f'fill="#3A3A3A" stroke="{VIEN}" stroke-width="{nc:.1f}"/>'
                f'<circle cx="{gx:.1f}" cy="{y_chan-50*s:.1f}" r="{18*s:.1f}" '
                f'fill="#C9CED3" stroke="{VIEN}" stroke-width="{nc*0.6:.1f}"/>'
                + ''.join(f'<line x1="{gx:.1f}" y1="{y_chan-50*s:.1f}" '
                          f'x2="{gx + math.cos(math.radians(goc+a))*44*s:.1f}" '
                          f'y2="{y_chan-50*s + math.sin(math.radians(goc+a))*44*s:.1f}" '
                          f'stroke="#C9CED3" stroke-width="{4*s:.1f}"/>'
                          for a in (0, 90, 180, 270)))

    if kieu == 'goi_banh':
        by = y_chan - 110 * s
        w = (56 + _tien(p) * 60) * s
        return (f'<rect x="{x-110*s:.1f}" y="{by:.1f}" width="{220*s:.1f}" '
                f'height="{14*s:.1f}" fill="#8B5F39" stroke="{VIEN}" '
                f'stroke-width="{nc*0.8:.1f}"/>'
                f'<rect x="{x-w/2:.1f}" y="{by-34*s:.1f}" width="{w:.1f}" '
                f'height="{34*s:.1f}" rx="{8*s:.1f}" fill="#4E9B36" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>')

    if kieu == 'trong_cay':
        cao_cay = (14 + _tien(p) * 70) * s
        cx = x + h * 70 * s
        return (f'<ellipse cx="{cx:.1f}" cy="{y_chan:.1f}" rx="{30*s:.1f}" '
                f'ry="{11*s:.1f}" fill="#846945" stroke="{VIEN}" '
                f'stroke-width="{nc*0.7:.1f}"/>'
                f'<line x1="{cx:.1f}" y1="{y_chan:.1f}" x2="{cx:.1f}" '
                f'y2="{y_chan-cao_cay:.1f}" stroke="#4E9B36" stroke-width="{7*s:.1f}" '
                f'stroke-linecap="round"/>'
                f'<ellipse cx="{cx:.1f}" cy="{y_chan-cao_cay:.1f}" rx="{22*s:.1f}" '
                f'ry="{12*s:.1f}" fill="#68C149" stroke="{VIEN}" '
                f'stroke-width="{nc*0.7:.1f}"/>')

    return ''


def co_dao_cu(kieu):
    return bool(dao_cu(kieu, 500, 1500, 500, 0.5))
