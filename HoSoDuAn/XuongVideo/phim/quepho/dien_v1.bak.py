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
     cui=18 + _tien(p) * 18, tay_T=(96, 132), tay_P=(-92, -128), mat='buon'),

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
     tay_T=(-104 + _tien(p) * 150, -34 + _tien(p) * 70),
     tay_P=(-96 + _tien(p) * 142, -30 + _tien(p) * 64), mat='thuong'),

 'be_thung': lambda p: dict(                       # cui nhac -> len vai -> dat
     cui=26 - _tien(p) * 24,
     tay_T=(58 + _tien(p) * 58, 92 - _tien(p) * 26),
     tay_P=(-56 - _tien(p) * 56, -90 + _tien(p) * 24), mat='thuong'),

 'xep_hang': lambda p: dict(                       # nhac mon hang len ke
     cui=16 - _tien(p) * 18,
     tay_P=(40 + _tien(p) * 78, 60 - _tien(p) * 22), tay_T=(16, 12)),

 'keo_cua': lambda p: dict(                        # nam tay cam -> keo len het
     cui=10 - _tien(p) * 14,
     tay_T=(52 + _tien(p) * 92, 70 - _tien(p) * 40),
     tay_P=(48 + _tien(p) * 94, 66 - _tien(p) * 38), mat='thuong'),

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

 'dap_chan': lambda p: dict(                       # dam dat cho chat
     cui=12, chan_P=_nhip(p, 2) * 22, tay_T=(18, 14), tay_P=(18, 14)),
}

# cac net mat co the ghi de tu kich ban
NET_MAT = ('cuoi', 'thuong', 'buon', 'gian', 'ha', 'nham')


# ---------------------------------------------------------------- dao cu
def dao_cu(kieu, x, y_chan, cao, p=0.0, huong=1):
    """Dao cu di kem hanh dong, ve SAU nhan vat (de khong bi than che).
       huong = 1 quay phai, -1 quay trai."""
    s = cao / 500.0                      # he so theo chieu cao nguoi
    h = huong
    nc = max(2.0, N_CHINH * s * 1.4)

    if kieu == 'cuoc_dat':
        # can cuoc xoay theo pha: gio cao -> bo xuong dat
        goc = -58 + _tien(p) * 96
        ax, ay = x + h * 18 * s, y_chan - 150 * s
        dx = math.sin(math.radians(goc)) * 150 * s * h
        dy = math.cos(math.radians(goc)) * 150 * s
        return (f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{ax+dx:.1f}" y2="{ay+dy:.1f}" '
                f'stroke="#8B5F39" stroke-width="{7*s:.1f}" stroke-linecap="round"/>'
                f'<path d="M{ax+dx:.1f},{ay+dy:.1f} l{h*30*s:.1f},{-6*s:.1f} '
                f'l{-h*4*s:.1f},{22*s:.1f} Z" fill="#9AA3AA" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}" stroke-linejoin="round"/>')

    if kieu == 'be_thung':
        # thung carton di tu ngang hong len ngang vai
        ty = y_chan - (120 + _tien(p) * 150) * s
        tw = 90 * s
        return (f'<rect x="{x + h*22*s - tw/2:.1f}" y="{ty:.1f}" width="{tw:.1f}" '
                f'height="{tw*0.78:.1f}" rx="{5*s:.1f}" fill="#C79A63" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>'
                f'<line x1="{x + h*22*s - tw/2:.1f}" y1="{ty+tw*0.30:.1f}" '
                f'x2="{x + h*22*s + tw/2:.1f}" y2="{ty+tw*0.30:.1f}" stroke="{VIEN}" '
                f'stroke-width="{nc*0.6:.1f}"/>')

    if kieu == 'dap_bua':
        goc = -74 + _tien(p) * 104
        ax, ay = x + h * 24 * s, y_chan - 170 * s
        dx = math.sin(math.radians(goc)) * 120 * s * h
        dy = math.cos(math.radians(goc)) * 120 * s
        return (f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{ax+dx:.1f}" y2="{ay+dy:.1f}" '
                f'stroke="#8B5F39" stroke-width="{6.5*s:.1f}" stroke-linecap="round"/>'
                f'<rect x="{ax+dx-16*s:.1f}" y="{ay+dy-13*s:.1f}" width="{32*s:.1f}" '
                f'height="{26*s:.1f}" rx="{4*s:.1f}" fill="#7C848C" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>')

    if kieu == 'chat_la':
        goc = -56 + _tien(p) * 98
        ax, ay = x + h * 20 * s, y_chan - 160 * s
        dx = math.sin(math.radians(goc)) * 104 * s * h
        dy = math.cos(math.radians(goc)) * 104 * s
        return (f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{ax+dx:.1f}" y2="{ay+dy:.1f}" '
                f'stroke="#C9CED3" stroke-width="{8*s:.1f}" stroke-linecap="round" '
                f'stroke-dasharray="none"/>'
                f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{ax+dx*0.26:.1f}" '
                f'y2="{ay+dy*0.26:.1f}" stroke="#6B4A2E" stroke-width="{9*s:.1f}" '
                f'stroke-linecap="round"/>')

    if kieu == 'xach_tui':
        ty = y_chan - 92 * s + _nhip(p, 2) * 7 * s
        return (f'<path d="M{x+h*44*s-30*s:.1f},{ty:.1f} h{60*s:.1f} '
                f'l{-7*s:.1f},{76*s:.1f} h{-46*s:.1f} Z" fill="#9C6B46" '
                f'stroke="{VIEN}" stroke-width="{nc:.1f}" stroke-linejoin="round"/>'
                f'<path d="M{x+h*44*s-16*s:.1f},{ty:.1f} q{16*s:.1f},{-26*s:.1f} '
                f'{32*s:.1f},0" fill="none" stroke="{VIEN}" stroke-width="{nc:.1f}"/>')

    if kieu == 'goi_banh':
        # la chuoi tren ban + banh thanh hinh dan
        by = y_chan - 92 * s
        w  = (40 + _tien(p) * 46) * s
        return (f'<rect x="{x-80*s:.1f}" y="{by:.1f}" width="{160*s:.1f}" '
                f'height="{10*s:.1f}" fill="#8B5F39" stroke="{VIEN}" '
                f'stroke-width="{nc*0.7:.1f}"/>'
                f'<rect x="{x-w/2:.1f}" y="{by-26*s:.1f}" width="{w:.1f}" '
                f'height="{26*s:.1f}" rx="{6*s:.1f}" fill="#4E9B36" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>')

    if kieu == 'viet_bang':
        return (f'<rect x="{x-150*s:.1f}" y="{y_chan-430*s:.1f}" width="{300*s:.1f}" '
                f'height="{210*s:.1f}" rx="{6*s:.1f}" fill="#2C3A33" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>'
                + ''.join(f'<line x1="{x-120*s:.1f}" y1="{y_chan-(390-i*44)*s:.1f}" '
                          f'x2="{x-120*s + (190*s*min(1,max(0,p*3-i))):.1f}" '
                          f'y2="{y_chan-(390-i*44)*s:.1f}" stroke="#FFFFFF" '
                          f'stroke-width="{5*s:.1f}" stroke-linecap="round"/>'
                          for i in range(3)))

    if kieu == 'dem_tien':
        n = 1 + int(_tien(p) * 5)
        return ''.join(f'<rect x="{x+h*38*s-22*s:.1f}" y="{y_chan-(150+i*9)*s:.1f}" '
                       f'width="{44*s:.1f}" height="{22*s:.1f}" rx="{2*s:.1f}" '
                       f'fill="#C8D6A8" stroke="{VIEN}" stroke-width="{nc*0.7:.1f}"/>'
                       for i in range(n))

    if kieu == 'van_oc':
        # xe may dung chan chong + banh sau quay
        gx = x + h * 120 * s
        goc = p * 360
        return (f'<circle cx="{gx:.1f}" cy="{y_chan-40*s:.1f}" r="{40*s:.1f}" '
                f'fill="#3A3A3A" stroke="{VIEN}" stroke-width="{nc:.1f}"/>'
                f'<line x1="{gx:.1f}" y1="{y_chan-40*s:.1f}" '
                f'x2="{gx + math.cos(math.radians(goc))*34*s:.1f}" '
                f'y2="{y_chan-40*s + math.sin(math.radians(goc))*34*s:.1f}" '
                f'stroke="#C9CED3" stroke-width="{4*s:.1f}"/>'
                f'<rect x="{gx-h*96*s:.1f}" y="{y_chan-120*s:.1f}" width="{96*s:.1f}" '
                f'height="{42*s:.1f}" rx="{8*s:.1f}" fill="#B23A2E" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>')

    if kieu == 'nghe_dien_thoai':
        return (f'<rect x="{x+h*46*s:.1f}" y="{y_chan-300*s:.1f}" width="{20*s:.1f}" '
                f'height="{36*s:.1f}" rx="{3*s:.1f}" fill="#2B3440" stroke="{VIEN}" '
                f'stroke-width="{nc*0.7:.1f}"/>')

    if kieu == 'keo_thung' or kieu == 'treo_day':
        # soi thung: dai dan khi keo, cuon tron khi treo
        if kieu == 'keo_thung':
            dai = (210 - _tien(p) * 170) * s
            return (f'<path d="M{x+h*30*s:.1f},{y_chan-130*s:.1f} '
                    f'q{h*dai*0.5:.1f},{36*s:.1f} {h*dai:.1f},{10*s:.1f}" fill="none" '
                    f'stroke="#B99A6B" stroke-width="{6*s:.1f}" stroke-linecap="round"/>')
        r = 26 * s
        cy = y_chan - (150 + _tien(p) * 150) * s
        return (f'<circle cx="{x+h*40*s:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" '
                f'stroke="#B99A6B" stroke-width="{6*s:.1f}"/>'
                f'<circle cx="{x+h*40*s:.1f}" cy="{cy:.1f}" r="{r*0.62:.1f}" fill="none" '
                f'stroke="#B99A6B" stroke-width="{5*s:.1f}"/>')

    if kieu == 'quet_son':
        return (f'<rect x="{x-110*s:.1f}" y="{y_chan-280*s:.1f}" width="{220*s:.1f}" '
                f'height="{120*s:.1f}" rx="{4*s:.1f}" fill="#A8703C" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>'
                f'<rect x="{x-110*s:.1f}" y="{y_chan-280*s:.1f}" '
                f'width="{220*s*_tien(p):.1f}" height="{120*s:.1f}" fill="#E8C44A"/>')

    if kieu == 'cam_co':
        cy = y_chan - (30 + (1 - _tien(p)) * 120) * s
        return (f'<line x1="{x+h*54*s:.1f}" y1="{cy:.1f}" x2="{x+h*54*s:.1f}" '
                f'y2="{cy-70*s:.1f}" stroke="#8B5F39" stroke-width="{4*s:.1f}"/>'
                f'<path d="M{x+h*54*s:.1f},{cy-70*s:.1f} l{h*40*s:.1f},{12*s:.1f} '
                f'l{-h*40*s:.1f},{12*s:.1f} Z" fill="#D94A32" stroke="{VIEN}" '
                f'stroke-width="{nc*0.7:.1f}"/>')

    if kieu == 'dua_hang':
        gx = x + h * (30 + _tien(p) * 70) * s
        return (f'<rect x="{gx-20*s:.1f}" y="{y_chan-210*s:.1f}" width="{40*s:.1f}" '
                f'height="{40*s:.1f}" rx="{4*s:.1f}" fill="#E8503A" stroke="{VIEN}" '
                f'stroke-width="{nc*0.8:.1f}"/>')

    if kieu == 'trong_cay':
        cao_cay = (10 + _tien(p) * 54) * s
        return (f'<line x1="{x+h*56*s:.1f}" y1="{y_chan:.1f}" x2="{x+h*56*s:.1f}" '
                f'y2="{y_chan-cao_cay:.1f}" stroke="#4E9B36" '
                f'stroke-width="{5*s:.1f}" stroke-linecap="round"/>'
                f'<ellipse cx="{x+h*56*s:.1f}" cy="{y_chan-cao_cay:.1f}" '
                f'rx="{16*s:.1f}" ry="{9*s:.1f}" fill="#68C149" stroke="{VIEN}" '
                f'stroke-width="{nc*0.6:.1f}"/>')

    if kieu == 'keo_cua':
        # cua cuon keo len: chieu cao tam cua giam dan
        hc = (210 - _tien(p) * 180) * s
        return (f'<rect x="{x-150*s:.1f}" y="{y_chan-300*s:.1f}" width="{300*s:.1f}" '
                f'height="{hc:.1f}" fill="#9AA3AA" stroke="{VIEN}" '
                f'stroke-width="{nc:.1f}"/>'
                + ''.join(f'<line x1="{x-150*s:.1f}" y1="{y_chan-300*s+i*18*s:.1f}" '
                          f'x2="{x+150*s:.1f}" y2="{y_chan-300*s+i*18*s:.1f}" '
                          f'stroke="{VIEN}" stroke-width="{nc*0.5:.1f}"/>'
                          for i in range(1, int(hc / (18*s)) + 1)))

    if kieu == 'xep_hang':
        gy = y_chan - (120 + _tien(p) * 150) * s
        return (f'<rect x="{x+h*40*s-18*s:.1f}" y="{gy:.1f}" width="{36*s:.1f}" '
                f'height="{30*s:.1f}" rx="{3*s:.1f}" fill="#F2A03D" stroke="{VIEN}" '
                f'stroke-width="{nc*0.8:.1f}"/>')

    return ''


def co_dao_cu(kieu):
    return bool(dao_cu(kieu, 500, 1500, 500, 0.5))
