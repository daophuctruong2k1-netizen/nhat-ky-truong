# -*- coding: utf-8 -*-
"""Dot sua thu 3: theo ket qua soi anh cua hai nhom."""
import io

# ---------------------------------------------------------------- dien.py
p = "dien.py"
s = io.open(p, encoding="utf-8").read()
# om dau: hai tay that su gap len om dau (truoc kia goc am lam tay bien mat)
s = s.replace("tay_T=(96, 132), tay_P=(-92, -128), mat='buon'",
              "tay_T=(150, -116), tay_P=(150, -116), mat='buon'")
# lop hoc da co bang den san -> do cu viet_bang chi con vien phan
s = s.replace("    if kieu == 'viet_bang':", "    if kieu == 'viet_bang' and False:")
io.open(p, "w", encoding="utf-8").write(s)

# ---------------------------------------------------------------- thoigian.py
p = "thoigian.py"
s = io.open(p, encoding="utf-8").read()

them = '''
DEM_KHUYA = ('bốn giờ sáng', 'nửa đêm', 'ba giờ sáng', 'rạng sáng',
             'tờ mờ sáng', 'đêm khuya')


def lop_dem(cau):
    """Cau nhac gio khuya thi khung phai TOI that, khong sang trung."""
    c = (cau or '').lower()
    if not any(t in c for t in DEM_KHUYA):
        return ''
    return (f'<rect x="0" y="0" width="{W}" height="{H}" fill="#101A33" '
            f'opacity=".54"/>'
            f'<ellipse cx="{W*0.78:.0f}" cy="{H*0.13:.0f}" rx="{W*0.32:.0f}" '
            f'ry="{H*0.11:.0f}" fill="#F4E39B" opacity=".14"/>')


def gia_di(cau, x, y_chan, cao):
    """Nguoi duoc ta la gia (80 tuoi) thi phai nhin ra gia: toc bac, gay."""
    c = (cau or '').lower()
    if not any(t in c for t in ('tám mươi tuổi', 'ông cụ', 'bảy mươi tuổi',
                                'giờ tám mươi')):
        return ''
    C = cao
    dinh = y_chan - C
    g = (f'<path d="M{x-C*0.150:.0f},{dinh+C*0.085:.0f} '
         f'q{C*0.150:.0f},{-C*0.075:.0f} {C*0.300:.0f},0 '
         f'q{-C*0.020:.0f},{C*0.050:.0f} {-C*0.300:.0f},0 Z" fill="#E8E6E0" '
         f'stroke="{VIEN}" stroke-width="{N_CHINH:.1f}"/>')      # toc bac
    g += (f'<line x1="{x+C*0.300:.0f}" y1="{y_chan-C*0.470:.0f}" '
          f'x2="{x+C*0.330:.0f}" y2="{y_chan:.0f}" stroke="#8B5F39" '
          f'stroke-width="{max(5, C*0.028):.0f}" stroke-linecap="round"/>')  # gay
    return g
'''
s = s.replace("\ndef giua_canh(bc, y_chan, seed=0):", them + "\n\ndef giua_canh(bc, y_chan, seed=0):")
io.open(p, "w", encoding="utf-8").write(s)

# ---------------------------------------------------------------- canh2.py
p = "canh2.py"
s = io.open(p, encoding="utf-8").read()
# dau cau: them tiem sua xe cua Dat + tam bang go cu lat mat son lai
s = s.replace("""    # quan nuoc nho chan cau + xe may dung""",
"""    # tiem sua xe cua Dat: mai ton, thung do nghe, lop xe, bang go cu
    g += (f'<path d="M{W*0.60:.0f},{H*0.60:.0f} L{W*1.04:.0f},{H*0.60:.0f} '
          f'L{W*1.04:.0f},{H*0.66:.0f} L{W*0.60:.0f},{H*0.66:.0f} Z" '
          f'fill="#9AA6AC" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>')
    for x in (W * 0.63, W * 0.99):
        g += _hcn(x, H * 0.66, 16, H * 0.20, '#8B5F39', N_XA)
    g += _hcn(W * 0.66, H * 0.745, W * 0.16, H * 0.075, '#B5743C', N_CHINH, 6)
    for i in range(3):
        g += (f'<circle cx="{W*(0.87+i*0.045):.0f}" cy="{H*0.80:.0f}" r="34" '
              f'fill="#3A3A3A" stroke="{NET}" stroke-width="{N_CHINH:.1f}"/>'
              f'<circle cx="{W*(0.87+i*0.045):.0f}" cy="{H*0.80:.0f}" r="13" '
              f'fill="#C9C4BA"/>')
    # tam bang go nam xua, da muc, lat mat sau son lai
    g += (f'<g transform="rotate(-7 {W*0.40:.0f} {H*0.72:.0f})">'
          f'<rect x="{W*0.29:.0f}" y="{H*0.60:.0f}" width="{W*0.22:.0f}" '
          f'height="{H*0.13:.0f}" rx="6" fill="#C8A96B" stroke="{NET}" '
          f'stroke-width="{N_CHINH:.1f}"/>'
          f'<rect x="{W*0.305:.0f}" y="{H*0.617:.0f}" width="{W*0.19:.0f}" '
          f'height="{H*0.095:.0f}" rx="4" fill="#2C638B"/>'
          f'<line x1="{W*0.325:.0f}" y1="{H*0.652:.0f}" x2="{W*0.475:.0f}" '
          f'y2="{H*0.652:.0f}" stroke="#FFFFFF" stroke-width="8" '
          f'stroke-linecap="round"/>'
          f'<line x1="{W*0.325:.0f}" y1="{H*0.686:.0f}" x2="{W*0.430:.0f}" '
          f'y2="{H*0.686:.0f}" stroke="#FFFFFF" stroke-width="8" '
          f'stroke-linecap="round"/>'
          f'<line x1="{W*0.30:.0f}" y1="{H*0.73:.0f}" x2="{W*0.50:.0f}" '
          f'y2="{H*0.726:.0f}" stroke="#8A7244" stroke-width="5"/></g>')
    g += _hcn(W * 0.385, H * 0.73, 15, H * 0.12, '#8B5F39', N_XA)

    # quan nuoc nho chan cau + xe may dung""")
io.open(p, "w", encoding="utf-8").write(s)

# ---------------------------------------------------------------- dungphim.py
p = "dungphim.py"
s = io.open(p, encoding="utf-8").read()
s = s.replace("        g += thoigian.mu_bui(c['chu'])      # bui min thi phai thay mu",
              "        g += thoigian.mu_bui(c['chu'])      # bui min thi phai thay mu\n"
              "        g += thoigian.lop_dem(c['chu'])     # bon gio sang thi phai toi")
# nguoi duoc ta la gia thi ve toc bac va gay
s = s.replace("""            g += thoigian.dau_vet(ma, hoso.HS[ma]['phe'], c['nam'], x, y, cc)""",
              """            g += thoigian.dau_vet(ma, hoso.HS[ma]['phe'], c['nam'], x, y, cc)
            g += thoigian.gia_di(c['chu'], x, y, cc)""")
s = s.replace("""            g += dat_nguoi(x, y, cc, None, j=i, dx=dx, huong=huong,
                           mat=mt, **hanhdong.VAI_PHU[ma])""",
              """            g += dat_nguoi(x, y, cc, None, j=i, dx=dx, huong=huong,
                           mat=mt, **hanhdong.VAI_PHU[ma])
            g += thoigian.gia_di(c['chu'], x, y, cc)""")
io.open(p, "w", encoding="utf-8").write(s)

print("xong dot 3")
