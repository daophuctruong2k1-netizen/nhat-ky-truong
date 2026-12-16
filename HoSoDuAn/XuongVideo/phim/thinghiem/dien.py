# -*- coding: utf-8 -*-
"""Thu vien DIEN XUAT: moi hanh dong = tu the + dao cu, co nhieu PHA de nhan vat
tu cu dong (hoat hinh ve tay 8 hinh/giay), khong phai dung im cho may quay lia."""
import math
import thuvien as T
import khonggian as K
NET = K.NET

# ---- tung hanh dong: ham(pha 0..1) -> dict tham so cho nguoi2 ----
def _s(p, b=1.0):            # dao dong muot theo pha
    return math.sin(p * 2 * math.pi) * b

DIEN = {
 'dung':      lambda p: dict(tay_T=16+_s(p,7), tay_P=16-_s(p,7), khuyu_T=26+_s(p,5), khuyu_P=26-_s(p,5)),
 'be_con':    lambda p: dict(tay_T=46+_s(p,4), khuyu_T=104, tay_P=-44-_s(p,4), khuyu_P=-100,
                             cui=5+_s(p,2), net_mat='cuoi'),
 'ru_con':    lambda p: dict(tay_T=50, khuyu_T=108, tay_P=-48, khuyu_P=-104,
                             nghieng=_s(p,7), cui=8, net_mat='thuong'),
 'cai_nhau':  lambda p: dict(tay_P=120+_s(p,26), khuyu_P=146, tay_T=24, khuyu_P2=0,
                             nghieng=5+_s(p,3), net_mat='gian'),
 'chi_tay':   lambda p: dict(tay_P=104+_s(p,14), khuyu_P=118, tay_T=20, net_mat='thuong'),
 'ky_giay':   lambda p: dict(cui=24, tay_P=62+_s(p,9), khuyu_P=96, tay_T=18, net_mat='buon'),
 'keo_vali':  lambda p: dict(tay_P=46, khuyu_P=58, tay_T=14+_s(p,16), buoc=16+_s(p,12), net_mat='thuong'),
 'buoc_di':   lambda p: dict(buoc=18+_s(p,16), tay_T=22+_s(p,20), tay_P=22-_s(p,20)),
 'om_nhau':   lambda p: dict(tay_P=92, khuyu_P=128, tay_T=86, khuyu_T=122, net_mat='cuoi', nghieng=_s(p,2)),
 'ngoi_guc':  lambda p: dict(cui=34+_s(p,3), tay_T=96, khuyu_T=140, tay_P=-92, khuyu_P=-136, net_mat='buon'),
 'mot_minh':  lambda p: dict(cui=12+_s(p,2), tay_T=8, tay_P=8, net_mat='buon', nghieng=_s(p,1.5)),
 'vui_mung':  lambda p: dict(tay_T=146+_s(p,16), khuyu_T=166, tay_P=-142-_s(p,16), khuyu_P=-162,
                             net_mat='cuoi', cui=-4),
 'met_moi':   lambda p: dict(cui=20+_s(p,3), tay_T=10, tay_P=84, khuyu_P=104, net_mat='buon'),
 'kem_con':   lambda p: dict(cui=18, tay_P=74+_s(p,8), khuyu_P=102, tay_T=16, net_mat='thuong'),
 'nam_tay':   lambda p: dict(tay_P=66, khuyu_P=72, tay_T=14+_s(p,10), buoc=10+_s(p,8), net_mat='cuoi'),
 'lam_viec':  lambda p: dict(cui=14, tay_T=58+_s(p,8), khuyu_T=88, tay_P=-56-_s(p,8), khuyu_P=-86),
 'nang_ly':   lambda p: dict(tay_P=-112-_s(p,8), khuyu_P=-140, tay_T=18, net_mat='cuoi'),
 'tho_doc':   lambda p: dict(cui=22+_s(p,5), tay_T=48, khuyu_T=70, tay_P=48, khuyu_P=70, net_mat='buon'),
}

# ---- dao cu di kem, ve SAU nhan vat ----
def dao_cu(kieu, x, y, s, p=0.0):
    if kieu in ('be_con', 'ru_con'):          # em be trong tay
        bx, by = x + 12*s, y - 158*s + _s(p, 3)*s
        return (f'<g><ellipse cx="{bx:.0f}" cy="{by:.0f}" rx="{30*s:.0f}" ry="{21*s:.0f}" '
                f'fill="#f3dcc2" stroke="{NET}" stroke-width="{5*s:.1f}"/>'
                f'<circle cx="{bx+16*s:.0f}" cy="{by-14*s:.0f}" r="{17*s:.0f}" fill="#f0c9a4" '
                f'stroke="{NET}" stroke-width="{5*s:.1f}"/>'
                f'<circle cx="{bx+12*s:.0f}" cy="{by-16*s:.0f}" r="{2.6*s:.1f}" fill="{NET}"/>'
                f'<circle cx="{bx+22*s:.0f}" cy="{by-16*s:.0f}" r="{2.6*s:.1f}" fill="{NET}"/></g>')
    if kieu == 'keo_vali':
        vx, vy = x + 56*s, y - 10*s
        return (f'<g><rect x="{vx:.0f}" y="{vy-84*s:.0f}" width="{54*s:.0f}" height="{84*s:.0f}" rx="{7*s:.0f}" '
                f'fill="#c75f5f" stroke="{NET}" stroke-width="{5*s:.1f}"/>'
                f'<path d="M{vx+14*s:.0f} {vy-84*s:.0f} v{-30*s:.0f} h{26*s:.0f} v{30*s:.0f}" fill="none" '
                f'stroke="{NET}" stroke-width="{5*s:.1f}"/>'
                f'<circle cx="{vx+12*s:.0f}" cy="{vy:.0f}" r="{6*s:.0f}" fill="{NET}"/>'
                f'<circle cx="{vx+42*s:.0f}" cy="{vy:.0f}" r="{6*s:.0f}" fill="{NET}"/></g>')
    if kieu == 'ky_giay':
        return (f'<rect x="{x+28*s:.0f}" y="{y-96*s:.0f}" width="{56*s:.0f}" height="{40*s:.0f}" '
                f'fill="#fff" stroke="{NET}" stroke-width="{4*s:.1f}" transform="rotate(-8 {x:.0f} {y:.0f})"/>')
    if kieu == 'nang_ly':
        return (f'<path d="M{x-46*s:.0f} {y-236*s:.0f} h{30*s:.0f} l{-5*s:.0f} {26*s:.0f} h{-20*s:.0f} Z" '
                f'fill="#e8d089" stroke="{NET}" stroke-width="{4*s:.1f}"/>')
    if kieu == 'kem_con':                      # quyen vo tren ban
        return (f'<rect x="{x+34*s:.0f}" y="{y-88*s:.0f}" width="{62*s:.0f}" height="{44*s:.0f}" '
                f'fill="#fdfbf4" stroke="{NET}" stroke-width="{4*s:.1f}"/>')
    return ''

def bang_ten(ten, x, y, s, mau='#1d2733'):
    """Nhan ten tren dau -> nguoi xem biet dang xem ai."""
    if not ten: return ''
    w = (len(ten) * 15 + 30) * s
    return (f'<g><rect x="{x-w/2:.0f}" y="{y-320*s:.0f}" width="{w:.0f}" height="{34*s:.0f}" rx="{17*s:.0f}" '
            f'fill="{mau}" stroke="#fff" stroke-width="{3.5*s:.1f}"/>'
            f'<text x="{x:.0f}" y="{y-296*s:.0f}" text-anchor="middle" font-family="BVP,sans-serif" '
            f'font-size="{21*s:.0f}" fill="#fff">{ten}</text></g>')

def dam_dong(n, x0, x1, y, s, mau_ao, lech=0, p=0.0, nhan='', mau_nhan='#1d2733'):
    """Dam dong XEP HANG ngay ngan: hang truoc hang sau thang loi, cach deu nhau,
    co nhan ghi ro bao nhieu nguoi -> khong trong trai, dem duoc."""
    r = ''
    truoc = (n + 1) // 2
    sau = n - truoc
    for hang, dem in ((1, sau), (0, truoc)):
        if dem <= 0:
            continue
        buoc = (x1 - x0) / dem
        for i in range(dem):
            k2 = i + (0 if hang == 0 else 100)
            xx = x0 + buoc * (i + .5) + (buoc * .5 if hang else 0)
            yy = y - hang * 56
            ss = s * (1.0 if hang == 0 else 0.86)
            tt = DIEN['dung'](p + k2 * 0.19)
            r += (K.bong(xx, yy + 3, 40 * ss)
                  + T.nguoi2(xx, yy, ss, ao=mau_ao[k2 % len(mau_ao)],
                             gioi='nu' if k2 % 2 else 'nam',
                             kieu_toc=('dai' if k2 % 3 == 0 else ('bui' if k2 % 3 == 1 else 'ngan')),
                             net_mat=('cuoi' if k2 % 4 else 'thuong'), **tt))
    if nhan:                                  # nhan ghi ro so nguoi
        cx = (x0 + x1) / 2
        w = (len(nhan) * 17 + 44)
        r += (f'<rect x="{cx - w/2:.0f}" y="{y - 232:.0f}" width="{w:.0f}" height="44" rx="21" '
              f'fill="{mau_nhan}" stroke="#fff" stroke-width="4"/>'
              f'<text x="{cx:.0f}" y="{y - 200:.0f}" text-anchor="middle" font-family="BVP,sans-serif" '
              f'font-size="26" fill="#fff">{nhan}</text>')
    return r


def bien_phe(ten, x, y, mau):
    """Bien ghi ro nguoi nay thuoc phe nao, dat duoi chan."""
    w = len(ten) * 15 + 34
    return (f'<rect x="{x - w/2:.0f}" y="{y + 18:.0f}" width="{w:.0f}" height="40" rx="20" '
            f'fill="{mau}" stroke="#fff" stroke-width="4"/>'
            f'<text x="{x:.0f}" y="{y + 46:.0f}" text-anchor="middle" font-family="BVP,sans-serif" '
            f'font-size="22" fill="#fff">{ten}</text>')
