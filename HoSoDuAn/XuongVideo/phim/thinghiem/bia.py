# -*- coding: utf-8 -*-
"""Anh bia cho video: ban doc 1080x1920 (TikTok) va ban ngang 1600x900 (YouTube)."""
import io, json, hoso, dien, thuvien as T, khonggian as K
DAN = hoso.doc_dan('thinghiem')

def nguoi(ma, x, y, s, hd='dung', p=.25, ten=True):
    tt = dien.DIEN[hd](p)
    return (K.bong(x, y + 3, 56 * s)
            + hoso.ve(DAN[ma], x, y, s, boi_canh='cong_vien', **tt)
            + (dien.bang_ten(DAN[ma]['ten'], x, y, s, DAN[ma]['ao']) if ten else ''))

def cot(x, day, cao, mau, so, nhan):
    return (f'<rect x="{x}" y="{day-cao}" width="150" height="{cao}" rx="10" fill="{mau}" '
            f'stroke="#1d2733" stroke-width="8"/>'
            f'<text x="{x+75}" y="{day-cao-26}" text-anchor="middle" font-family="BVP" font-size="76" '
            f'fill="#fff" stroke="#1d2733" stroke-width="13" paint-order="stroke">{so}</text>'
            f'<rect x="{x-18}" y="{day+16}" width="186" height="50" rx="25" fill="{mau}" '
            f'stroke="#fff" stroke-width="5"/>'
            f'<text x="{x+75}" y="{day+52}" text-anchor="middle" font-family="BVP" font-size="30" '
            f'fill="#fff">{nhan}</text>')

def lam(W, H, ten_file):
    doc = H > W
    cx = W / 2
    # nen
    g = (f'<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="#ffd98a"/><stop offset=".42" stop-color="#f6e2c0"/>'
         f'<stop offset="1" stop-color="#dfeaf4"/></linearGradient>'
         f'<pattern id="v" width="16" height="16" patternUnits="userSpaceOnUse">'
         f'<circle cx="4" cy="4" r="2.8" fill="#000" opacity=".05"/>'
         f'<circle cx="11" cy="10" r="2" fill="#fff" opacity=".12"/></pattern></defs>'
         f'<rect width="{W}" height="{H}" fill="url(#n)"/>')
    if doc:
        tieu_y, hoi_y, cot_day, ng_y, ns = 300, 470, 1310, 1700, 1.55
        c1, c2 = cx - 230, cx + 80
    else:
        tieu_y, hoi_y, cot_day, ng_y, ns = 170, 280, 660, 790, 1.05
        c1, c2 = cx - 210, cx + 60
    # tieu de
    g += (f'<text x="{cx}" y="{tieu_y}" text-anchor="middle" font-family="BVP" '
          f'font-size="{128 if doc else 96}" fill="#f5c518" stroke="#3a2208" '
          f'stroke-width="{26 if doc else 20}" paint-order="stroke">20 NGƯỜI</text>'
          f'<text x="{cx}" y="{tieu_y + (132 if doc else 96)}" text-anchor="middle" font-family="BVP" '
          f'font-size="{112 if doc else 84}" fill="#fff" stroke="#1d2733" '
          f'stroke-width="{24 if doc else 18}" paint-order="stroke">27 NĂM</text>')
    # cau hoi
    yq = hoi_y + (190 if doc else 110)
    g += (f'<rect x="{cx-(430 if doc else 400)}" y="{yq-62}" width="{(860 if doc else 800)}" '
          f'height="{96 if doc else 84}" rx="{48 if doc else 42}" fill="#1d2733" opacity=".9"/>'
          f'<text x="{cx}" y="{yq}" text-anchor="middle" font-family="BVP" '
          f'font-size="{58 if doc else 52}" fill="#fff">CƯỚI SỚM hay CƯỚI MUỘN?</text>')
    # bieu do
    g += cot(c1, cot_day, 310 if doc else 210, '#d4504f', '62', 'CƯỚI SỚM')
    g += cot(c2, cot_day, 350 if doc else 236, '#3f7fb5', '68', 'CƯỚI MUỘN')
    g += (f'<line x1="{c1-70}" y1="{cot_day}" x2="{c2+220}" y2="{cot_day}" stroke="#1d2733" stroke-width="9"/>')
    # nhan vat hai ben
    if doc:
        g += nguoi('nam', 150, ng_y, ns) + nguoi('thuy', 330, ng_y + 70, ns * .92)
        g += nguoi('quyen', 760, ng_y + 70, ns * .92) + nguoi('bao', 940, ng_y, ns)
    else:
        g += nguoi('nam', 150, ng_y, ns) + nguoi('thuy', 330, ng_y + 48, ns * .92)
        g += nguoi('quyen', 1270, ng_y + 48, ns * .92) + nguoi('bao', 1450, ng_y, ns)
    g += f'<rect width="{W}" height="{H}" fill="url(#v)"/>'
    html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
            f'@font-face{{font-family:BVP;src:url("../fonts/BeVietnamPro-Black.ttf")}}'
            f'html,body{{margin:0}}#san{{width:{W}px;height:{H}px;overflow:hidden}}</style></head>'
            f'<body><div id="san"><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">{g}</svg>'
            f'</div></body></html>')
    io.open(ten_file, 'w', encoding='utf-8').write(html)

lam(1080, 1920, 'bia_doc.html')
lam(1600, 900, 'bia_ngang.html')
print('da sinh bia_doc.html + bia_ngang.html')
