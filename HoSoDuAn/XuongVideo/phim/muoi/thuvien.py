# -*- coding: utf-8 -*-
"""Thu vien hinh ve SVG dung chung cho moi phim.
Moi ham tra ve mot chuoi SVG. Toa do trong he cua mot canh: 0..1600 ngang, 0..900 doc,
duong dat nam o y=640, dai dat nau phia duoi tu y=640 den 900.
"""

NET = '#15110c'          # mau net: khong dung #000
DAT = '#8a5a33'
DAT2 = '#6f4526'

# ---------------------------------------------------------------- nen nhieu lop
def nen(troi_tren='#9fd8ea', troi_duoi='#e4f4fa', doi='#7bb15f', ruong='#9ccf79'):
    """Nen nhieu lop cho khung NGANG: duong chan troi cao (y=380) de troi khong trong hoac.
    Dat nau tu y=470 tro xuong -> cho dat chu, khong de len canh."""
    return f'''
  <defs>
    <linearGradient id="gTroi" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{troi_tren}"/><stop offset="1" stop-color="{troi_duoi}"/>
    </linearGradient>
  </defs>
  <rect x="-200" y="-200" width="2000" height="1300" fill="url(#gTroi)"/>

  <!-- doi xa, hai lop cho co chieu sau -->
  <path d="M-200 420 Q 180 318 560 404 Q 900 330 1300 412 Q 1550 372 1800 420 Z" fill="{doi}" opacity=".55"/>
  <path d="M-200 430 Q 320 364 760 430 Q 1150 380 1800 430 Z" fill="{doi}" opacity=".85"/>

  <!-- dai co -->
  <rect x="-200" y="273" width="2000" height="256" fill="{ruong}"/>
  <path d="M-200 672 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17
           l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17
           l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17
           l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17
           l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17
           l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17
           l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17
           l22 -17 l22 17 l22 -17 l22 17 l22 -17 l22 17 L1800 744 L-200 744 Z" fill="{ruong}"/>

  <!-- dat nau: nua duoi khung, cho dat chu -->
  <rect x="-200" y="596" width="2000" height="460" fill="{DAT}"/>
  <path d="M-200 664 H1800" stroke="{NET}" stroke-width="5" opacity=".3"/>
  <g opacity=".45" fill="{DAT2}">
    <ellipse cx="170"  cy="630" rx="15" ry="9"/><ellipse cx="455"  cy="724" rx="11" ry="7"/>
    <ellipse cx="300"  cy="826" rx="13" ry="8"/><ellipse cx="760"  cy="643" rx="12" ry="7"/>
    <ellipse cx="1000" cy="761" rx="15" ry="9"/><ellipse cx="1290" cy="659" rx="11" ry="7"/>
    <ellipse cx="1480" cy="797" rx="13" ry="8"/><ellipse cx="620"  cy="868" rx="12" ry="7"/>
    <ellipse cx="1180" cy="860" rx="14" ry="8"/>
  </g>
  <g opacity=".3" stroke="{DAT2}" stroke-width="8" stroke-linecap="round">
    <path d="M200 736 h150"/><path d="M640 806 h180"/><path d="M1120 756 h140"/>
    <path d="M330 884 h170"/><path d="M1300 846 h160"/>
  </g>'''


def may(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#fff">'
            f'<ellipse cx="0" cy="0" rx="48" ry="22"/><ellipse cx="34" cy="-10" rx="34" ry="24"/>'
            f'<ellipse cx="-32" cy="-4" rx="30" ry="18"/></g>')


def mattroi(x, y, r=52, gat=False):
    """gat=True: nang gat, co tia."""
    tia = ''
    if gat:
        tia = '<g stroke="#f7c948" stroke-width="11" stroke-linecap="round" opacity=".85">'
        for i in range(12):
            import math
            a = i * math.pi / 6
            x1, y1 = math.cos(a) * (r + 16), math.sin(a) * (r + 16)
            x2, y2 = math.cos(a) * (r + 44), math.sin(a) * (r + 44)
            tia += f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}"/>'
        tia += '</g>'
    mau = '#ffd43b' if gat else '#ffe88a'
    return (f'<g transform="translate({x} {y})">{tia}'
            f'<circle cx="0" cy="0" r="{r}" fill="{mau}" stroke="{NET}" stroke-width="7"/></g>')


def hangrao(y=620, x0=-200, x1=1800):
    cot = ''.join(f'<rect x="{x}" y="{y-44}" width="13" height="56" fill="#b2884f" stroke="{NET}" stroke-width="6"/>'
                  for x in range(x0, x1, 190))
    return (f'<g><path d="M{x0} {y-32} H{x1}" stroke="#b2884f" stroke-width="13"/>'
            f'<path d="M{x0} {y-32} H{x1}" stroke="{NET}" stroke-width="5" opacity=".4"/>'
            f'<path d="M{x0} {y-10} H{x1}" stroke="#b2884f" stroke-width="13"/>'
            f'<path d="M{x0} {y-10} H{x1}" stroke="{NET}" stroke-width="5" opacity=".4"/>{cot}</g>')


def tumco(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="#5f9b3f" stroke-width="6" '
            f'fill="none" stroke-linecap="round">'
            f'<path d="M0 0 q-5 -16 -12 -22"/><path d="M0 0 q0 -18 1 -26"/><path d="M0 0 q6 -15 13 -21"/></g>')


# ---------------------------------------------------------------- dao cu
def o_ruong_muoi(x, y, s=1.0, nuoc='#b4dbe6'):
    """Thua ruong muoi dang thu hoach: cac o TRANG XOA vi muoi da ket tinh,
    chi con vien nuoc mong o mep tren. Bo dat nau day giua cac o.
    Trang moi la dau hieu nguoi xem nhan ra ruong muoi."""
    o = ''
    for h in range(2):
        ty = h * 64
        co = 1.0 + h * 0.24
        for c in range(3):
            tx = (c - 1) * 148 * co
            w1, w2, hh = 60 * co, 76 * co, 27 * co
            o += f'''
      <g transform="translate({tx:.0f} {ty})">
        <path d="M{-w1:.0f} {-hh:.0f} L{w1:.0f} {-hh:.0f} L{w2:.0f} {hh:.0f} L{-w2:.0f} {hh:.0f} Z"
              fill="#fbfbf6" stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>
        <path d="M{-w1:.0f} {-hh:.0f} L{w1:.0f} {-hh:.0f} L{w1*1.04:.0f} {-hh*0.4:.0f} L{-w1*1.04:.0f} {-hh*0.4:.0f} Z"
              fill="{nuoc}" stroke="none"/>
        <g stroke="#cdd4d2" stroke-width="4" fill="none" stroke-linecap="round" opacity=".9">
          <path d="M{-w2*0.78:.0f} {hh*0.12:.0f} h{w2*1.56:.0f}"/>
          <path d="M{-w2*0.72:.0f} {hh*0.52:.0f} h{w2*1.44:.0f}"/>
        </g>
        <path d="M{-w2*0.56:.0f} {hh*0.82:.0f} q{w2*0.56:.0f} -15 {w2*1.12:.0f} 0 z"
              fill="#fff" stroke="{NET}" stroke-width="4" stroke-linejoin="round"/>
      </g>'''
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-296 -48 L296 -48 L370 96 L-370 96 Z" fill="#9a6a40" stroke="{NET}"
          stroke-width="6" stroke-linejoin="round"/>
    {o}
    <path d="M-370 96 H370" stroke="#7a4e2c" stroke-width="8" stroke-linecap="round"/>
  </g>'''


def dong_muoi(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-92 0 Q-46 -78 0 -84 Q46 -78 92 0 Z" fill="#fdfdfb" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M-40 -30 q16 -14 32 -2" stroke="#d8dde0" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M12 -48 q14 -10 26 0" stroke="#d8dde0" stroke-width="5" fill="none" stroke-linecap="round"/>
    <ellipse cx="0" cy="2" rx="92" ry="12" fill="#e9ecee" stroke="{NET}" stroke-width="6"/>
  </g>'''


def thung(x, y, s=1.0, day=True):
    day_svg = ('<path d="M-38 -14 Q0 -30 38 -14" fill="#fdfdfb" stroke="' + NET + '" stroke-width="6"/>') if day else ''
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-44 -16 L-34 26 Q0 36 34 26 L44 -16 Z" fill="#c89a5c" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <ellipse cx="0" cy="-16" rx="44" ry="13" fill="#d9ae70" stroke="{NET}" stroke-width="7"/>
    {day_svg}
    <path d="M-30 0 h60 M-32 12 h64" stroke="{NET}" stroke-width="4" opacity=".35"/>
  </g>'''


def cai_cao(x, y, goc=0, s=1.0):
    """Cao go gom muoi."""
    return f'''<g transform="translate({x} {y}) rotate({goc}) scale({s})">
    <path d="M0 0 L0 108" stroke="#a9763f" stroke-width="12" stroke-linecap="round"/>
    <path d="M0 0 L0 108" stroke="{NET}" stroke-width="5" opacity=".35" stroke-linecap="round"/>
    <rect x="-46" y="104" width="92" height="17" rx="5" fill="#b2884f" stroke="{NET}" stroke-width="6"/>
  </g>'''


def don_ganh(x, y, s=1.0, nghieng=0):
    """Don ganh hai dau hai thung muoi."""
    return f'''<g transform="translate({x} {y}) rotate({nghieng}) scale({s})">
    <path d="M-120 0 Q0 -16 120 0" fill="none" stroke="#a9763f" stroke-width="13" stroke-linecap="round"/>
    <path d="M-112 2 L-112 40" stroke="{NET}" stroke-width="5"/>
    <path d="M112 2 L112 40" stroke="{NET}" stroke-width="5"/>
    {thung(-112, 56, .72)}
    {thung(112, 56, .72)}
  </g>'''


def cong_nuoc(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <rect x="-70" y="-56" width="140" height="56" rx="8" fill="#9b7246" stroke="{NET}" stroke-width="7"/>
    <rect x="-46" y="-40" width="92" height="40" fill="#2f2a26"/>
    <path d="M-46 0 Q-20 36 -8 86 M46 0 Q20 36 8 86" fill="#bfe0ea" stroke="{NET}" stroke-width="6"/>
    <path d="M-30 20 Q0 48 30 20" fill="#cfe9f0" stroke="none" opacity=".8"/>
  </g>'''


def bao_muoi(x, y, s=1.0, chu='NHẬP'):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-52 -96 L52 -96 L62 20 Q0 34 -62 20 Z" fill="#e8e2d4" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M-52 -96 q26 -16 52 0 q26 -16 52 0" fill="#d7cfbd" stroke="{NET}" stroke-width="6"/>
    <rect x="-40" y="-62" width="80" height="34" rx="5" fill="#fff" stroke="{NET}" stroke-width="5"/>
    <text x="0" y="-38" text-anchor="middle" font-family="BVP,sans-serif" font-weight="900"
          font-size="23" fill="{NET}">{chu}</text>
  </g>'''


def tam_bang(x, y, s=1.0, chu='DI SẢN'):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <rect x="-98" y="-74" width="196" height="148" rx="10" fill="#fff8e6" stroke="{NET}" stroke-width="8"/>
    <rect x="-82" y="-58" width="164" height="116" rx="6" fill="none" stroke="#c99a2e" stroke-width="6"/>
    <text x="0" y="6" text-anchor="middle" font-family="BVP,sans-serif" font-weight="900"
          font-size="34" fill="#9a6b16">{chu}</text>
    <circle cx="0" cy="44" r="16" fill="#e4b23c" stroke="{NET}" stroke-width="5"/>
  </g>'''


def lo_spa(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <rect x="-34" y="-58" width="68" height="86" rx="12" fill="#eef7f4" stroke="{NET}" stroke-width="7"/>
    <rect x="-24" y="-74" width="48" height="20" rx="6" fill="#8fc7b5" stroke="{NET}" stroke-width="6"/>
    <rect x="-24" y="-18" width="48" height="34" rx="4" fill="#fff" stroke="{NET}" stroke-width="5"/>
    <path d="M-14 -4 h28 M-14 6 h20" stroke="{NET}" stroke-width="4" opacity=".5"/>
    <circle cx="-12" cy="-38" r="5" fill="#cfe3dc"/><circle cx="6" cy="-44" r="6" fill="#cfe3dc"/>
    <circle cx="16" cy="-32" r="4" fill="#cfe3dc"/>
  </g>'''


def co_hoi(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M0 0 L0 -150" stroke="#a9763f" stroke-width="10" stroke-linecap="round"/>
    <path d="M4 -150 Q70 -134 128 -150 L128 -86 Q70 -70 4 -86 Z"
          fill="#e05252" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M30 -128 l12 20 l12 -20 M70 -126 l0 24 M96 -126 l0 24"
          stroke="#ffe08a" stroke-width="6" fill="none" stroke-linecap="round"/>
  </g>'''


def tien(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <rect x="-46" y="-26" width="92" height="52" rx="6" fill="#bfe3b4" stroke="{NET}" stroke-width="6"/>
    <rect x="-40" y="-32" width="92" height="52" rx="6" fill="#d2edc8" stroke="{NET}" stroke-width="6"/>
    <circle cx="6" cy="-6" r="14" fill="none" stroke="{NET}" stroke-width="5"/>
  </g>'''


def gio_thoi(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})" fill="none" stroke="#9fd0e0"
               stroke-width="9" stroke-linecap="round" opacity=".9">
    <path d="M-120 0 h150 q30 0 30 -22 q0 -18 -18 -18"/>
    <path d="M-100 44 h190 q28 0 28 -20"/>
    <path d="M-80 -42 h110 q26 0 26 -18"/>
  </g>'''


def cay_dua(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M0 0 Q-14 -90 -6 -176" fill="none" stroke="#9a7246" stroke-width="20" stroke-linecap="round"/>
    <g stroke="{NET}" stroke-width="6" fill="#3f9e5c">
      <path d="M-6 -176 Q-80 -214 -140 -190 Q-78 -186 -6 -162 Z"/>
      <path d="M-6 -176 Q68 -220 132 -196 Q66 -188 -6 -162 Z"/>
      <path d="M-6 -176 Q-52 -246 -16 -282 Q-2 -228 6 -168 Z"/>
      <path d="M-6 -176 Q58 -248 100 -244 Q42 -212 6 -166 Z"/>
    </g>
  </g>'''


# ============================================================ canh vat lam day nen
def bui_cay(x, y, s=1.0, mau='#4e9e52', mau2='#3f8544'):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M0 0 L0 -46" stroke="#7a5a38" stroke-width="13" stroke-linecap="round"/>
    <circle cx="-44" cy="-66" r="36" fill="{mau2}" stroke="{NET}" stroke-width="6"/>
    <circle cx="42"  cy="-62" r="33" fill="{mau2}" stroke="{NET}" stroke-width="6"/>
    <circle cx="-14" cy="-96" r="40" fill="{mau}"  stroke="{NET}" stroke-width="6"/>
    <circle cx="26"  cy="-92" r="34" fill="{mau}"  stroke="{NET}" stroke-width="6"/>
    <circle cx="4"   cy="-60" r="38" fill="{mau}"  stroke="{NET}" stroke-width="6"/>
  </g>'''


def bui_co_day(x, y, s=1.0, rong=240):
    import random
    r = random.Random(int(x) * 7 + int(y))
    ra = []
    for i in range(int(rong / 26)):
        dx = i * 26 - rong / 2 + r.randint(-5, 5)
        h = r.randint(16, 30)
        ra.append(f'<path d="M{dx} 0 q-4 {-h*0.6:.0f} -9 {-h}"/>'
                  f'<path d="M{dx} 0 q1 {-h*0.7:.0f} 2 {-h-4}"/>'
                  f'<path d="M{dx} 0 q5 {-h*0.6:.0f} 11 {-h+3}"/>')
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="#5f9b3f" stroke-width="5" '
            f'fill="none" stroke-linecap="round">{"".join(ra)}</g>')


def nha_xa(x, y, s=1.0):
    """Nha mai la mien Tay: co hien, cot, cua so, chum chuoi ben hong."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <g transform="translate(-116 -8)">
      <path d="M0 0 Q-16 -54 -6 -104" fill="none" stroke="#6f8f4a" stroke-width="12" stroke-linecap="round"/>
      <path d="M-6 -104 Q-62 -120 -84 -78 Q-44 -86 -6 -92 Z" fill="#4e9e52" stroke="{NET}" stroke-width="5"/>
      <path d="M-6 -104 Q48 -124 72 -84 Q32 -90 -6 -92 Z" fill="#4e9e52" stroke="{NET}" stroke-width="5"/>
      <path d="M-6 -104 Q-30 -158 2 -176 Q10 -136 8 -98 Z" fill="#5cb05f" stroke="{NET}" stroke-width="5"/>
    </g>
    <rect x="-90" y="-84" width="180" height="84" fill="#d6ab74" stroke="{NET}" stroke-width="7"/>
    <path d="M-116 -84 L0 -162 L116 -84 Z" fill="#9c7640" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M-92 -96 L0 -150 L92 -96" fill="none" stroke="{NET}" stroke-width="4" opacity=".4"/>
    <rect x="-24" y="-56" width="48" height="56" fill="#7a5433" stroke="{NET}" stroke-width="6"/>
    <path d="M0 -56 L0 0" stroke="{NET}" stroke-width="4" opacity=".5"/>
    <rect x="-74" y="-66" width="34" height="30" fill="#efdcb0" stroke="{NET}" stroke-width="6"/>
    <path d="M-57 -66 L-57 -36 M-74 -51 L-40 -51" stroke="{NET}" stroke-width="4"/>
    <rect x="42" y="-66" width="34" height="30" fill="#efdcb0" stroke="{NET}" stroke-width="6"/>
    <path d="M59 -66 L59 -36 M42 -51 L76 -51" stroke="{NET}" stroke-width="4"/>
    <path d="M-120 -84 L-120 -8 M120 -84 L120 -8" stroke="#8a6238" stroke-width="9" stroke-linecap="round"/>
  </g>'''


def chim(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{NET}" '
            f'stroke-width="5" stroke-linecap="round" opacity=".55">'
            f'<path d="M-16 0 q8 -9 16 0 q8 -9 16 0"/></g>')


def cay_cau(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M0 0 Q4 -60 0 -118" fill="none" stroke="#7a5a38" stroke-width="11" stroke-linecap="round"/>
    <ellipse cx="0" cy="-140" rx="40" ry="46" fill="#4e9e52" stroke="{NET}" stroke-width="6"/>
    <ellipse cx="-26" cy="-114" rx="26" ry="24" fill="#3f8544" stroke="{NET}" stroke-width="6"/>
    <ellipse cx="27" cy="-110" rx="24" ry="22" fill="#3f8544" stroke="{NET}" stroke-width="6"/>
  </g>'''


def phong_canh(dac=1):
    """Lop canh vat nen dung chung: doi xa thu 3, nha, cay, chim, co day."""
    if dac == 0:
        return (bui_co_day(300, 666, .8, 300) + bui_co_day(1340, 668, .8, 280)
                + chim(420, 150, 1.0) + chim(500, 176, .76))
    return (
        '<path d="M-200 432 Q 120 352 420 428 Q 700 366 980 430 Q 1260 376 1800 432 Z" '
        'fill="#8fc07a" opacity=".6"/>'
        + nha_xa(1468, 520, .92) + nha_xa(236, 512, .74)
        + cay_cau(96, 512, .72) + cay_cau(1700, 508, .66)
        + bui_cay(1420, 528, .66) + bui_cay(370, 522, .54)
        + chim(560, 142, 1.0) + chim(640, 168, .78) + chim(1180, 126, .86)
        + bui_co_day(240, 668, .9, 320) + bui_co_day(900, 670, .8, 280)
        + bui_co_day(1480, 666, .9, 300)
    )


# ============================================================ NEN VEN BIEN (lam muoi)
def nen_bien(troi_tren='#8fd3ea', troi_duoi='#dff2f8'):
    """Dong muoi ven bien, MOT GOC NHIN NGANG duy nhat. Lop tu XA den GAN:
       troi -> BIEN (dai hep o chan troi) -> bo xa (cay, choi, nha dung TREN BO,
       truoc bien) -> ruong muoi (dai nuoc nong) -> bo dat -> nen gan (cho chu).
    Khong co gi nhin tu tren xuong, khong co doi nui."""
    return f'''
  <defs>
    <linearGradient id="gTroi" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{troi_tren}"/><stop offset="1" stop-color="{troi_duoi}"/>
    </linearGradient>
    <linearGradient id="gRuong" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#8fc3d4"/><stop offset="1" stop-color="#bfe0e9"/>
    </linearGradient>
  </defs>
  <rect x="-200" y="-200" width="2000" height="1300" fill="url(#gTroi)"/>

  <!-- 1. BIEN: dai hep nhat, xa nhat -->
  <rect x="-200" y="236" width="2000" height="58" fill="#4f9fc4"/>
  <rect x="-200" y="236" width="2000" height="16" fill="#3f8cb0"/>
  <g stroke="#dff2f8" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8">
    <path d="M-80 412 q20 -7 40 0 q20 7 40 0"/><path d="M300 426 q20 -7 40 0 q20 7 40 0"/>
    <path d="M700 410 q20 -7 40 0 q20 7 40 0"/><path d="M1120 428 q20 -7 40 0 q20 7 40 0"/>
    <path d="M1480 414 q20 -7 40 0 q20 7 40 0"/>
  </g>

  <!-- 2. BO XA: dai dat chay ngang, moi thu tren bo dung o day -->
  <rect x="-200" y="304" width="2000" height="54" fill="#bda77f"/>
  <path d="M-200 442 H1800" stroke="#a88f64" stroke-width="6"/>

  <!-- 3. RUONG MUOI: dai nuoc nong chay ngang, phan chia boi cac bo dat THAP -->
  <rect x="-200" y="364" width="2000" height="136" fill="url(#gRuong)"/>
  <g stroke="#a8c6cf" stroke-width="3" fill="none" opacity=".85">
    <path d="M-200 520 H1800"/><path d="M-200 556 H1800"/><path d="M-200 592 H1800"/>
  </g>
  <!-- bo dat ngan o, chay ngang, THAP va DEU -> doc duoc o goc nhin ngang -->
  <g fill="#c2a376">
    <rect x="-200" y="403" width="2000" height="6"/>
    <rect x="-200" y="450" width="2000" height="7"/>
    <rect x="-200" y="497" width="2000" height="8"/>
  </g>
  <!-- bo doc chia o -->
  <g fill="#c2a376" opacity=".85">
    <rect x="120"  y="372" width="6" height="106"/><rect x="520" y="372" width="6" height="106"/>
    <rect x="980"  y="372" width="6" height="106"/><rect x="1420" y="372" width="6" height="106"/>
  </g>

  <!-- 4. BO DAT TRUOC RUONG -->
  <rect x="-200" y="510" width="2000" height="28" fill="#9a7a50" stroke="{NET}" stroke-width="5"/>

  <!-- 5. MAT CAT LONG DAT: thay dai dat trong, lap kin day khung -->
  {mat_cat_dat(544, 500)}
  {vien_cay_xa(372)}'''


def go_muoi(x, y, s=1.0):
    """Go muoi hinh NON trang - nhin ngang. Day la thu lam nguoi xem nhan ra
    ngay 'day la ruong muoi'. Xep thanh hang trong ruong."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <ellipse cx="4" cy="7" rx="56" ry="11" fill="#5f93a6" opacity=".45"/>
    <path d="M-50 0 L0 -58 L50 0 Z" fill="#fdfdfb" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M-50 0 L0 -58 L6 0 Z" fill="#e4e9eb" opacity=".8"/>
    <ellipse cx="0" cy="1" rx="50" ry="8" fill="#f1f4f5" stroke="{NET}" stroke-width="5"/>
  </g>'''


def hang_go_muoi(y=470):
    """Go muoi DUNG TREN BO RUONG (y = 403, 450, 497 la ba bo ngang),
    khong troi lo lung giua nuoc. Hang xa nho, hang gan to."""
    r = ''
    for bo, co in ((403, .40), (450, .56), (497, .76)):
        for x in (150, 430, 700, 980, 1250, 1520):
            lech = 0 if bo == 403 else (70 if bo == 450 else 140)
            r += go_muoi(x + lech, bo, co)
    return r


def cay_phi_lao(x, y, s=1.0):
    """Cay phi lao ven bien: than nghieng theo gio bien, tan thua."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M0 0 Q10 -70 -4 -136" fill="none" stroke="#7a6a52" stroke-width="12" stroke-linecap="round"/>
    <g stroke="#3f7f58" stroke-width="7" fill="none" stroke-linecap="round">
      <path d="M-4 -136 q-44 -14 -72 2"/><path d="M-4 -136 q42 -20 76 -4"/>
      <path d="M-4 -136 q-30 -40 -14 -70"/><path d="M-4 -136 q34 -36 58 -46"/>
      <path d="M-2 -112 q-40 -8 -62 6"/><path d="M-2 -112 q40 -12 64 2"/>
    </g>
  </g>'''


def choi_muoi(x, y, s=1.0):
    """Choi canh ruong muoi: mai la, chan cao, khong phai nha mai ngoi."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-52 0 L-44 -58 M52 0 L44 -58" stroke="#8a6238" stroke-width="10" stroke-linecap="round"/>
    <rect x="-50" y="-96" width="100" height="40" fill="#d2b584" stroke="{NET}" stroke-width="6"/>
    <path d="M-72 -96 L0 -148 L72 -96 Z" fill="#9c8248" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M-56 -106 L0 -138 L56 -106" fill="none" stroke="{NET}" stroke-width="4" opacity=".4"/>
    <rect x="-16" y="-88" width="32" height="32" fill="#6b533a" stroke="{NET}" stroke-width="5"/>
  </g>'''


def dong_muoi_bat(x, y, s=1.0):
    """Dong muoi phu bat - canh thuong thay o ruong muoi."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-96 0 Q-48 -82 0 -88 Q48 -82 96 0 Z" fill="#fdfdfb" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M-96 0 Q-56 -72 -10 -86 L-10 0 Z" fill="#dfe4e6" opacity=".7"/>
    <path d="M14 -74 Q58 -56 92 -6 L14 -6 Z" fill="#4f8fb5" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <ellipse cx="0" cy="2" rx="96" ry="13" fill="#e9ecee" stroke="{NET}" stroke-width="6"/>
  </g>'''


def phong_canh_bien(dac=1):
    """Canh vat dung TREN BO XA (chan o y=492), nam TRUOC bien va SAU ruong muoi.
    Thuyen thi noi tren bien (y=440). Thu tu lop moi doc duoc."""
    thuyen = ('<g transform="translate(1210 299) scale(.52)">'
              f'<path d="M-46 0 L46 0 L34 20 L-34 20 Z" fill="#c4603f" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
              f'<path d="M0 0 L0 -54 L40 -14 Z" fill="#f0ead8" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/></g>')
    thuyen2 = ('<g transform="translate(470 293) scale(.38)">'
               f'<path d="M-46 0 L46 0 L34 20 L-34 20 Z" fill="#8a6238" stroke="{NET}" stroke-width="8" stroke-linejoin="round"/>'
               f'<path d="M0 0 L0 -50 L36 -12 Z" fill="#e8dfc8" stroke="{NET}" stroke-width="8" stroke-linejoin="round"/></g>')
    if dac == 0:
        return thuyen + chim(430, 150, 1.0) + chim(510, 176, .76)
    return (thuyen + thuyen2
            + cay_phi_lao(110, 372, .74) + cay_phi_lao(1716, 372, .68)
            + cay_phi_lao(1540, 372, .56)
            + choi_muoi(330, 372, .62) + choi_muoi(1300, 372, .54)
            + nha_xa(840, 372, .4)
            + chim(560, 146, 1.0) + chim(640, 172, .78) + chim(1210, 130, .86)
            + chim(1290, 158, .68))


# ====================================================== LOP CAY RAM (lap nen trong)
def cay_chuoi(x, y, s=1.0, lat=False):
    """Cay chuoi: than map, tau la to xoe rong. Lap nen rat tot."""
    q = -1 if lat else 1
    return f'''<g transform="translate({x} {y}) scale({s*q} {s})">
    <path d="M0 0 Q-6 -62 -2 -124" fill="none" stroke="#8a9b5e" stroke-width="20" stroke-linecap="round"/>
    <path d="M0 0 Q-6 -62 -2 -124" fill="none" stroke="#9fb06e" stroke-width="11" stroke-linecap="round"/>
    <g stroke="{NET}" stroke-width="5" stroke-linejoin="round">
      <path d="M-2 -124 q-56 -16 -92 18 q44 24 92 2 Z" fill="#3f8c4a"/>
      <path d="M-2 -124 q58 -18 96 16 q-46 26 -96 4 Z" fill="#4a9c55"/>
      <path d="M-2 -126 q-46 -46 -34 -96 q40 36 38 94 Z" fill="#54a85f"/>
      <path d="M-2 -126 q48 -44 40 -92 q-42 34 -42 90 Z" fill="#3f8c4a"/>
      <path d="M-2 -130 q-10 -58 10 -92 q14 50 -4 92 Z" fill="#5cb267"/>
    </g>
    <g stroke="#2f6b38" stroke-width="3" fill="none" opacity=".7">
      <path d="M-2 -124 L-86 -108"/><path d="M-2 -124 L90 -110"/>
      <path d="M-2 -126 L-34 -218"/><path d="M-2 -126 L36 -216"/>
    </g>
  </g>'''


def bui_ram(x, y, s=1.0, mau='#3f8c4a'):
    """Bui cay ram nhieu tang - dat sat nhau de lap kin nen."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-86 0 q-10 -48 26 -62 q6 -40 44 -38 q34 -14 54 20 q40 2 34 44 q12 24 -12 36 Z"
          fill="{mau}" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M-58 -16 q14 -30 44 -30" stroke="#6fc278" stroke-width="5" fill="none" opacity=".8"/>
    <path d="M10 -40 q24 -8 38 14" stroke="#6fc278" stroke-width="5" fill="none" opacity=".7"/>
  </g>'''


def co_lau(x, y, s=1.0):
    """Khom co lau cao - dung lam tien canh, tao chieu sau."""
    return f'''<g transform="translate({x} {y}) scale({s})">
    <g stroke="#6f9b4a" stroke-width="7" fill="none" stroke-linecap="round">
      <path d="M0 0 q-16 -44 -8 -84"/><path d="M0 0 q14 -48 6 -92"/>
      <path d="M0 0 q-32 -36 -40 -70"/><path d="M0 0 q30 -38 42 -68"/>
      <path d="M0 0 q-6 -52 6 -100"/>
    </g>
    <g fill="#c8b472" stroke="{NET}" stroke-width="4">
      <ellipse cx="-8" cy="-88" rx="7" ry="17"/><ellipse cx="6" cy="-96" rx="7" ry="18"/>
      <ellipse cx="6" cy="-104" rx="6" ry="15"/>
    </g>
  </g>'''


def vien_cay_xa(y=492):
    """Dai cay chay ngang chan troi - lap het mang trong giua bien va ruong."""
    r = ''
    for i, (x, s) in enumerate([(-40,.52),(130,.6),(300,.48),(470,.56),(640,.5),
                                 (820,.58),(1000,.5),(1180,.56),(1360,.48),(1540,.6),(1700,.52)]):
        r += bui_ram(x, y, s, '#357f40' if i % 2 else '#3f8c4a')
    return r


# ============================================ MAT CAT LONG DAT (chu ky hinh anh)
def mat_cat_dat(y=664, cao=440):
    """Bo doi long dat cho nguoi xem thay thu binh thuong khong thay:
    lop dat mat, lop set, mach nuoc man tham xuong, tinh the muoi, re cay, soi, giun.
    Day la thu lam khung hinh khong bao gio trong."""
    d = y
    return f'''<g id="matcat">
    <rect x="-200" y="{d}" width="2000" height="{cao}" fill="#8b6246"/>
    <rect x="-200" y="{d}" width="2000" height="26" fill="#9d7150"/>
    <path d="M-200 {d+26} H1800" stroke="#6f4a31" stroke-width="4" opacity=".6"/>

    <!-- lop set xam nam giua -->
    <path d="M-200 {d+128} q180 -22 380 -6 q210 18 420 -10 q200 -24 400 4
             q190 22 400 -8 q120 -16 200 -4 L1800 {d+186} H-200 Z"
          fill="#7a6a58" opacity=".85"/>
    <!-- mach nuoc man tham xuong -->
    <g stroke="#9fc4cf" stroke-width="7" fill="none" stroke-linecap="round" opacity=".75">
      <path d="M160 {d+30} q-10 46 6 92 q12 36 -4 70"/>
      <path d="M640 {d+28} q14 52 -4 100 q-10 34 8 66"/>
      <path d="M1180 {d+32} q-12 48 8 96 q10 32 -6 62"/>
      <path d="M1560 {d+28} q10 44 -6 88"/>
    </g>
    <!-- tinh the muoi lap lanh trong dat -->
    <g fill="#f4f8f9" stroke="{NET}" stroke-width="3">
      <rect x="240" y="{d+96}" width="13" height="13" transform="rotate(18 246 {d+102})"/>
      <rect x="760" y="{d+118}" width="11" height="11" transform="rotate(-24 765 {d+123})"/>
      <rect x="1280" y="{d+88}" width="14" height="14" transform="rotate(32 1287 {d+95})"/>
      <rect x="1600" y="{d+126}" width="10" height="10" transform="rotate(-12 1605 {d+131})"/>
      <rect x="430" y="{d+156}" width="12" height="12" transform="rotate(8 436 {d+162})"/>
    </g>
    <!-- re cay tha xuong -->
    <g stroke="#6b4b2e" fill="none" stroke-linecap="round">
      <g transform="translate(120 {d})">
        <path d="M0 0 q-6 40 2 76" stroke-width="9"/>
        <path d="M2 48 q-30 18 -44 48" stroke-width="6"/><path d="M2 60 q28 20 40 52" stroke-width="6"/>
        <path d="M-20 80 q-16 14 -22 34" stroke-width="4"/>
      </g>
      <g transform="translate(1700 {d})">
        <path d="M0 0 q8 44 -2 84" stroke-width="9"/>
        <path d="M-1 52 q-34 20 -46 54" stroke-width="6"/><path d="M-1 66 q30 18 44 48" stroke-width="6"/>
      </g>
      <g transform="translate(900 {d})">
        <path d="M0 0 q-4 34 4 62" stroke-width="7"/>
        <path d="M3 40 q-26 16 -36 40" stroke-width="5"/><path d="M3 50 q24 16 34 38" stroke-width="5"/>
      </g>
    </g>
    <!-- soi -->
    <g fill="#a39485" stroke="{NET}" stroke-width="3">
      <ellipse cx="330" cy="{d+204}" rx="16" ry="11"/><ellipse cx="820" cy="{d+238}" rx="13" ry="9"/>
      <ellipse cx="1340" cy="{d+196}" rx="18" ry="12"/><ellipse cx="1520" cy="{d+252}" rx="12" ry="9"/>
      <ellipse cx="560" cy="{d+276}" rx="15" ry="10"/><ellipse cx="1080" cy="{d+300}" rx="14" ry="10"/>
      <ellipse cx="190" cy="{d+312}" rx="12" ry="8"/>
    </g>
    <!-- giun -->
    <g fill="none" stroke="#c98a93" stroke-width="11" stroke-linecap="round">
      <path d="M470 {d+322} q22 -16 44 0 q22 16 44 0"/>
      <path d="M1190 {d+356} q20 14 40 0 q20 -14 40 0"/>
    </g>
    <g fill="none" stroke="{NET}" stroke-width="3" stroke-linecap="round" opacity=".55">
      <path d="M470 {d+322} q22 -16 44 0 q22 16 44 0"/>
      <path d="M1190 {d+356} q20 14 40 0 q20 -14 40 0"/>
    </g>
    <!-- vet dat dam nhat cho co van -->
    <g opacity=".3" fill="#6f4a31">
      <ellipse cx="260" cy="{d+70}" rx="56" ry="13"/><ellipse cx="1000" cy="{d+150}" rx="72" ry="15"/>
      <ellipse cx="1620" cy="{d+70}" rx="60" ry="12"/><ellipse cx="700" cy="{d+360}" rx="86" ry="16"/>
      <ellipse cx="1400" cy="{d+300}" rx="64" ry="13"/>
    </g>
  </g>'''
