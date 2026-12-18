# -*- coding: utf-8 -*-
"""Do vat va moi truong PHAN UNG lai hanh dong cua nhan vat.
Doc mo ta bang chu trong dienbien.json, tim tu khoa, ve hieu ung canh nguoi.
Phan ung chi hien o CHANG 2 va CHANG 3 — vi no la HAU QUA cua viec vua lam.
"""
import math, random

NET, N = '#2B2118', 4

# tu khoa -> ten hieu ung. Doc theo thu tu, lay cai dau tien khop.
TU_KHOA = (
    (('bui', 'khoi', 'mu '),                     'bui'),
    (('roi ', 'rot', 'lan ra', 'lan loc', 'do '), 'roi'),
    (('nuoc', 'song', 'gon vong', 'bot ', 'van'), 'nuoc'),
    (('rung', 'lac lu', 'dung dua', 'ban bat'),  'rung'),
    (('noi trang', 'noi len', 'bung'),           'noi'),
    (('siet', 'cang', 'chat nhau', 'cao dan'),   'siet'),
    (('gach cheo', 'doi so', 'dam '),            'danh_dau'),
    (('bay len', 'bay ', 'tung'),                'bay'),
    (('xap tien', 'coc tien', 'tien xep', 'day len', 'day hon',
      'voi xuong', 'hut mat', 'gon lon'),         'voi'),
    (('bang go', 'tren bang', 'ghi so', 'ke them', 'them mot dong',
      'viet sat', 'danh sach', 'cham cong'),      'them_chu'),
    (('lun', 'vet', 'xuoc', 'luong', 'vo ra', 'vo nhan', 'lat ',
      'khep lai', 'keu rin', 'keu ram'),          'vet'),
)

def loai(mo_ta):
    t = (mo_ta or '').lower()
    for cum, ten in TU_KHOA:
        if any(k in t for k in cum):
            return ten
    return ''

# ------------------------------------------------------------------ hieu ung
def _bui(x, y, cc, r, m):
    """Bui boc mu duoi chan — dam dan theo chang."""
    g = ''
    for i in range(7 + m * 4):
        a  = r.uniform(3.34, 6.08)
        d  = cc * r.uniform(0.10, 0.30 + m * 0.16)
        bk = cc * r.uniform(0.045, 0.105)
        g += (f'<circle cx="{x + math.cos(a)*d:.0f}" cy="{y + math.sin(a)*d*0.42:.0f}" '
              f'r="{bk:.0f}" fill="#C9BA96" opacity="{0.26 + m*0.16:.2f}"/>')
    return g

def _roi(x, y, cc, r, m):
    """Vat roi: o chang 2 dang roi lung chung, chang 3 da nam duoi dat."""
    g = ''
    for i in range(2 + m):
        dx = r.uniform(-0.62, 0.62) * cc
        if m >= 2:                                   # da cham dat, nam nghieng
            yy, goc = y - cc * 0.03, r.uniform(-96, -62)
        else:
            yy, goc = y - cc * r.uniform(0.40, 0.85), r.uniform(-54, 14)
        d = cc * r.uniform(0.20, 0.38)
        g += (f'<g transform="translate({x+dx:.0f},{yy:.0f}) rotate({goc:.0f})">'
              f'<rect x="{-d/2:.0f}" y="-5" width="{d:.0f}" height="10" rx="3" '
              f'fill="#8C939B" stroke="{NET}" stroke-width="{N}"/></g>')
        if m < 2:                                    # vet gio khi dang roi
            g += (f'<line x1="{x+dx:.0f}" y1="{yy-cc*0.16:.0f}" x2="{x+dx:.0f}" '
                  f'y2="{yy-cc*0.04:.0f}" stroke="#FFF" stroke-width="3" opacity="0.40"/>')
    return g

def _nuoc(x, y, cc, r, m):
    """Gon nuoc lan ra tu cho tay cham — vong cang rong theo chang."""
    g = ''
    for i in range(2 + m):
        bk = cc * (0.085 + i * 0.062 + m * 0.034)
        g += (f'<ellipse cx="{x:.0f}" cy="{y - cc*0.02:.0f}" rx="{bk:.0f}" '
              f'ry="{bk*0.30:.0f}" fill="none" stroke="#EAF6FF" stroke-width="4" '
              f'opacity="{0.60 - i*0.13:.2f}"/>')
    for i in range(m * 3):                           # giot bat len
        a = r.uniform(3.4, 6.0)
        g += (f'<circle cx="{x + math.cos(a)*cc*0.26:.0f}" '
              f'cy="{y - cc*0.10 + math.sin(a)*cc*0.10:.0f}" r="{cc*0.022:.0f}" '
              f'fill="#CDEBFF" opacity="0.8"/>')
    return g

def _rung(x, y, cc, r, m):
    """Vet rung: ba net cong hai ben vat — cang ve sau cang manh."""
    g = ''
    for ben in (-1, 1):
        for i in range(1 + m):
            dx = ben * cc * (0.26 + i * 0.075)
            g += (f'<path d="M{x+dx:.0f},{y-cc*0.62:.0f} q{ben*9},{cc*0.13:.0f} '
                  f'0,{cc*0.26:.0f}" fill="none" stroke="#6E6253" stroke-width="4" '
                  f'opacity="{0.34 + m*0.16:.2f}" stroke-linecap="round"/>')
    return g

def _noi(x, y, cc, r, m):
    """Vat noi trang len mat nuoc, don ve mot goc."""
    g = ''
    for i in range(4 + m * 5):
        xx = x + r.uniform(-0.85, 0.85) * cc
        yy = y - cc * r.uniform(0.02, 0.16)
        d  = cc * r.uniform(0.045, 0.085)
        g += (f'<ellipse cx="{xx:.0f}" cy="{yy:.0f}" rx="{d:.0f}" ry="{d*0.42:.0f}" '
              f'fill="#E8E4D6" stroke="{NET}" stroke-width="3" '
              f'transform="rotate({r.uniform(-28,28):.0f} {xx:.0f} {yy:.0f})"/>')
    return g

def _siet(x, y, cc, r, m):
    """Day buoc siet lai / chong cao dan: hai mui ten chum vao."""
    g = ''
    d = cc * (0.52 - m * 0.13)
    for ben in (-1, 1):
        g += (f'<path d="M{x + ben*d:.0f},{y-cc*0.50:.0f} l{-ben*cc*0.09:.0f},'
              f'{-cc*0.05:.0f} m{ben*cc*0.09:.0f},{cc*0.05:.0f} l{-ben*cc*0.09:.0f},'
              f'{cc*0.05:.0f}" fill="none" stroke="#B4442E" stroke-width="5" '
              f'opacity="{0.50+m*0.20:.2f}" stroke-linecap="round"/>')
    return g

def _danh_dau(x, y, cc, r, m):
    """Gach cheo do — danh dau mot nguoi/mot o da bo cuoc."""
    if m < 1:
        return ''
    d = cc * 0.30
    return (f'<g opacity="{0.56 + m*0.24:.2f}" stroke="#C4392A" stroke-width="7" '
            f'stroke-linecap="round">'
            f'<line x1="{x-d:.0f}" y1="{y-cc*0.78:.0f}" x2="{x+d:.0f}" y2="{y-cc*0.30:.0f}"/>'
            f'<line x1="{x+d:.0f}" y1="{y-cc*0.78:.0f}" x2="{x-d:.0f}" y2="{y-cc*0.30:.0f}"/>'
            f'</g>')

def _bay(x, y, cc, r, m):
    """Bui rom / la bay len khi cham vao."""
    g = ''
    for i in range(3 + m * 4):
        a  = r.uniform(3.6, 5.8)
        d  = cc * r.uniform(0.14, 0.46 + m * 0.18)
        xx = x + math.cos(a) * d
        yy = y - cc * 0.34 + math.sin(a) * d * 0.70
        g += (f'<ellipse cx="{xx:.0f}" cy="{yy:.0f}" rx="{cc*0.030:.0f}" '
              f'ry="{cc*0.011:.0f}" fill="#D6C489" opacity="{0.44+m*0.14:.2f}" '
              f'transform="rotate({r.uniform(0,180):.0f} {xx:.0f} {yy:.0f})"/>')
    return g

def _voi(x, y, cc, r, m):
    """Xap tien: ben nay day len thi ben kia vot di — thay NGAY trong khung."""
    g = ''
    cao = cc * (0.08 + m * 0.075)                    # cang ve sau cang day
    for i in range(int(2 + m * 2)):
        yy = y - cc * 0.52 - i * cc * 0.035
        g += (f'<rect x="{x + cc*0.40:.0f}" y="{yy:.0f}" width="{cc*0.26:.0f}" '
              f'height="{cc*0.032:.0f}" rx="2" fill="#B9C98E" stroke="{NET}" '
              f'stroke-width="3"/>')
    g += (f'<path d="M{x + cc*0.53:.0f},{y - cc*0.62 - cao:.0f} l0,{-cc*0.14:.0f} '
          f'm{-cc*0.05:.0f},{cc*0.05:.0f} l{cc*0.05:.0f},{-cc*0.05:.0f} '
          f'l{cc*0.05:.0f},{cc*0.05:.0f}" fill="none" stroke="#4E7A33" '
          f'stroke-width="5" opacity="{0.45+m*0.25:.2f}" stroke-linecap="round"/>')
    return g

def _them_chu(x, y, cc, r, m):
    """Bang go: moi chang them mot dong, dong moi nhat dam hon."""
    g = ''
    bx, by = x - cc * 0.92, y - cc * 1.16
    bw, bh = cc * 0.62, cc * 0.46
    g += (f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" '
          f'rx="5" fill="#6B5435" stroke="{NET}" stroke-width="{N}"/>')
    for i in range(m + 2):
        g += (f'<line x1="{bx + bw*0.12:.0f}" y1="{by + bh*(0.24 + i*0.21):.0f}" '
              f'x2="{bx + bw*(0.52 if i < m + 1 else 0.86):.0f}" '
              f'y2="{by + bh*(0.24 + i*0.21):.0f}" stroke="#F0E6CE" '
              f'stroke-width="{5 if i == m + 1 else 3}" '
              f'opacity="{0.95 if i == m + 1 else 0.60}" stroke-linecap="round"/>')
    return g

def _vet(x, y, cc, r, m):
    """Vet lun / xuoc / luong dat — dau tich viec vua lam de lai tren mat dat."""
    g = ''
    for i in range(1 + m):
        x0 = x + r.uniform(-0.46, 0.46) * cc
        d  = cc * (0.28 + m * 0.17)
        g += (f'<path d="M{x0 - d/2:.0f},{y - cc*0.012:.0f} '
              f'q{d/2:.0f},{r.uniform(-7, 7):.0f} {d:.0f},0" fill="none" '
              f'stroke="#5F4E2E" stroke-width="{5 + m}" opacity="{0.45+m*0.18:.2f}" '
              f'stroke-linecap="round"/>')
    return g

VE = {'bui': _bui, 'roi': _roi, 'nuoc': _nuoc, 'rung': _rung, 'noi': _noi,
      'siet': _siet, 'danh_dau': _danh_dau, 'bay': _bay,
      'voi': _voi, 'them_chu': _them_chu, 'vet': _vet}

def ve(mo_ta, x, y, cc, chang, so=0):
    """chang 0/1/2. Chang 0 chua co phan ung (viec vua bat dau)."""
    if chang < 1:
        return ''
    t = loai(mo_ta)
    if not t:
        return ''
    return VE[t](x, y, max(60.0, cc), random.Random(so * 131 + chang), chang)
