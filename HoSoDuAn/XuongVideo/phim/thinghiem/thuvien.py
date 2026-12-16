# -*- coding: utf-8 -*-
"""Bo hinh cho video dang THI NGHIEM SO SANH (hoc tu mau TikTok anh Truong gui).
Dac diem: nhan vat nguoi que dau to, than chu nhat co TEN, tay chan net manh
dau co cham tron; nen MO NHOE; hai the diem hai ben; nhan moc thoi gian."""

NET   = '#2b2b2b'
DA    = '#edc29a'
MA    = '#f2a0a0'
TOC   = '#3b2c22'
DO    = '#e8767a'
XANH  = '#6f9fe0'
VANG  = '#f5c518'


# ========================================================== NHAN VAT
def nguoi(x, y, s=1.0, ten='', ao='#7c6fd0', toc='bui', net_mat='cuoi',
          tay_T=-18, tay_P=18, da=DA, quan='#3e4a63'):
    """Nguoi ve thuc te hon kieu que: co co, vai, khop khuyu tay va dau goi,
    ban tay va ban chan that. Dau chiem ~1/4 chieu cao, khong phai chibi.
    y la vi tri CHAN cham dat."""
    toc_m = TOC
    if toc == 'bui':
        t = (f'<path d="M-45 -286 q2 -52 45 -52 q43 0 45 52 q-8 -26 -45 -26 q-37 0 -45 26 Z" fill="{toc_m}"/>'
             f'<path d="M-45 -286 q-4 -16 2 -30" stroke="{toc_m}" stroke-width="12" fill="none" stroke-linecap="round"/>'
             f'<path d="M45 -286 q4 -16 -2 -30" stroke="{toc_m}" stroke-width="12" fill="none" stroke-linecap="round"/>'
             f'<circle cx="0" cy="-352" r="17" fill="{toc_m}" stroke="{NET}" stroke-width="4"/>')
    elif toc == 'ngan':
        t = (f'<path d="M-45 -288 q2 -50 45 -50 q43 0 45 50 q-14 -22 -45 -22 q-31 0 -45 22 Z" fill="{toc_m}"/>'
             f'<path d="M-45 -288 q-2 -12 0 -22" stroke="{toc_m}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif toc == 'dai':
        t = (f'<path d="M-45 -288 q2 -50 45 -50 q43 0 45 50 q-10 -24 -45 -24 q-35 0 -45 24 Z" fill="{toc_m}"/>'
             f'<path d="M-46 -290 q-14 44 -8 86 q10 -10 16 -36" fill="{toc_m}"/>'
             f'<path d="M46 -290 q14 44 8 86 q-10 -10 -16 -36" fill="{toc_m}"/>')
    else:  # re ngoi (tre con)
        t = (f'<path d="M-44 -288 q2 -50 44 -50 q42 0 44 50 q-16 -20 -30 -18 '
             f'q-8 -12 -20 -6 q-16 2 -38 24 Z" fill="{toc_m}"/>')
    def cap_mat(may_T, may_P, mo=1.0):
        return (f'<ellipse cx="-18" cy="-278" rx="13" ry="{14*mo:.0f}" fill="#fff" stroke="{NET}" stroke-width="5"/>'
                f'<ellipse cx="18" cy="-278" rx="13" ry="{14*mo:.0f}" fill="#fff" stroke="{NET}" stroke-width="5"/>'
                f'<circle cx="-17" cy="-276" r="7" fill="{NET}"/><circle cx="19" cy="-276" r="7" fill="{NET}"/>'
                f'<circle cx="-20" cy="-281" r="2.8" fill="#fff"/><circle cx="16" cy="-281" r="2.8" fill="#fff"/>'
                f'<path d="{may_T}" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
                f'<path d="{may_P}" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    if net_mat == 'cuoi':
        m = cap_mat('M-29 -300 q13 -9 26 -3', 'M3 -303 q13 -6 26 3', .92)
        mieng = (f'<path d="M-15 -256 q15 17 30 0 q-15 6 -30 0 Z" fill="{NET}" stroke="{NET}" '
                 f'stroke-width="5" stroke-linejoin="round"/>')
    elif net_mat == 'buon':
        m = cap_mat('M-29 -302 q13 5 26 -1', 'M3 -301 q13 -6 26 1', .86)
        mieng = f'<path d="M-13 -252 q13 -12 26 0" stroke="{NET}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif net_mat == 'la':
        m = cap_mat('M-30 -306 q13 -4 27 2', 'M3 -304 q14 -6 27 2', 1.22)
        mieng = (f'<ellipse cx="0" cy="-252" rx="13" ry="16" fill="#8c3a3a" stroke="{NET}" stroke-width="5"/>'
                 f'<path d="M-9 -262 q9 -5 18 0" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>')
    else:
        m = cap_mat('M-29 -301 q13 -5 26 0', 'M3 -301 q13 -5 26 0', 1.0)
        mieng = f'<path d="M-10 -255 h20" stroke="{NET}" stroke-width="5" stroke-linecap="round"/>'
    sang = sum(int(ao.lstrip('#')[k:k+2], 16) for k in (0, 2, 4)) / 3 if ao.startswith('#') else 128
    mau_ten = NET if sang > 150 else '#fff'
    chu = (f'<text x="0" y="-168" text-anchor="middle" font-family="BVP,sans-serif" '
           f'font-weight="800" font-size="19" fill="{mau_ten}">{ten}</text>') if ten else ''
    # goc tay: bap tay xoay theo tay_T/tay_P, cang tay gap nhe
    import math
    def canh_tay(vai_x, goc, ben):
        """goc: do chia ra khoi than (0 = buong thang, cang lon cang giang rong).
        ben: -1 tay trai, +1 tay phai."""
        r = math.radians(abs(goc))
        kx = vai_x + ben * 34 * math.sin(r)
        ky = -206 + 34 * math.cos(r)
        r2 = math.radians(abs(goc) + 14)
        bx = kx + ben * 34 * math.sin(r2)
        by = ky + 34 * math.cos(r2)
        return (f'<path d="M{vai_x} -206 L{kx:.0f} {ky:.0f}" fill="none" '
                f'stroke="{ao}" stroke-width="23" stroke-linecap="round"/>'
                f'<path d="M{kx:.0f} {ky:.0f} L{bx:.0f} {by:.0f}" fill="none" '
                f'stroke="{da}" stroke-width="17" stroke-linecap="round"/>'
                f'<ellipse cx="{bx:.0f}" cy="{by+6:.0f}" rx="11" ry="13" fill="{da}" '
                f'stroke="{NET}" stroke-width="5"/>')
    return f'''<g transform="translate({x} {y}) scale({s})">
    <ellipse cx="0" cy="4" rx="54" ry="11" fill="#00000022"/>
    <g stroke="{NET}" stroke-width="4">
      <path d="M-20 -124 L-23 -62 L-21 -8" fill="none" stroke="{quan}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M20 -124 L23 -62 L21 -8" fill="none" stroke="{quan}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M-23 -62 L-21 -8" fill="none" stroke="{quan}" stroke-width="22" stroke-linecap="round"/>
      <path d="M23 -62 L21 -8" fill="none" stroke="{quan}" stroke-width="22" stroke-linecap="round"/>
    </g>
    <path d="M-34 -2 q-4 -12 10 -12 h18 q6 0 6 10 q0 6 -8 6 h-20 q-6 0 -6 -4 Z"
          fill="{NET}" stroke="{NET}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M34 -2 q4 -12 -10 -12 h-18 q-6 0 -6 10 q0 6 8 6 h20 q6 0 6 -4 Z"
          fill="{NET}" stroke="{NET}" stroke-width="4" stroke-linejoin="round"/>
    {canh_tay(-37, tay_T, -1)}
    {canh_tay(37, tay_P, 1)}
    <path d="M-37 -214 q0 -24 16 -30 h42 q16 6 16 30 l5 72 q-39 10 -84 0 Z"
          fill="{ao}" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    {chu}
    <rect x="-11" y="-250" width="22" height="26" rx="7" fill="{da}" stroke="{NET}" stroke-width="4"/>
    <path d="M-21 -244 q21 16 42 0" fill="{ao}" stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>
    <ellipse cx="0" cy="-286" rx="46" ry="50" fill="{da}" stroke="{NET}" stroke-width="7"/>
    <ellipse cx="-47" cy="-284" rx="7" ry="10" fill="{da}" stroke="{NET}" stroke-width="4"/>
    <ellipse cx="47" cy="-284" rx="7" ry="10" fill="{da}" stroke="{NET}" stroke-width="4"/>
    {t}
    {m}
    <ellipse cx="-29" cy="-264" rx="9" ry="6" fill="{MA}" opacity=".75"/>
    <ellipse cx="29" cy="-264" rx="9" ry="6" fill="{MA}" opacity=".75"/>
    {mieng}
  </g>'''



# ================================================== GIAO DIEN THI NGHIEM
def thanh_tieude(chu='THÍ NGHIỆM SINH TỒN'):
    """Thanh tieu de nho goc tren trai - chay suot video."""
    return (f'<text x="42" y="52" font-family="BVP,sans-serif" font-weight="800" '
            f'font-size="27" fill="#fff" letter-spacing="2" opacity=".95">{chu}</text>')


def the_diem(x, y, nhan, diem, mau, rong=420):
    """The diem bo goc vien trang: ten nhom o tren, so diem to o duoi."""
    return f'''<g transform="translate({x} {y})">
    <rect x="{-rong//2}" y="-6" width="{rong}" height="108" rx="20" fill="#00000022"/>
    <rect x="{-rong//2}" y="-12" width="{rong}" height="108" rx="20"
          fill="{mau}" stroke="#ffffff" stroke-width="6"/>
    <text x="0" y="26" text-anchor="middle" font-family="BVP,sans-serif"
          font-weight="700" font-size="30" fill="#fff" letter-spacing="2">{nhan}</text>
    <text x="0" y="76" text-anchor="middle" font-family="BVP,sans-serif"
          font-weight="900" font-size="44" fill="#fff" stroke="{NET}" stroke-width="5"
          paint-order="stroke" letter-spacing="1">{diem}</text>
  </g>'''


def nhan_moc(x, y, chu):
    """Nhan moc thoi gian nen den bo goc, chu vang - vi du '23 → 30 TUỔI'."""
    w = max(190, 20 * len(chu))
    return f'''<g transform="translate({x} {y})">
    <rect x="{-w//2}" y="-26" width="{w}" height="46" rx="12" fill="#1a1a1a" opacity=".92"/>
    <text x="0" y="8" text-anchor="middle" font-family="BVP,sans-serif"
          font-weight="800" font-size="26" fill="{VANG}" letter-spacing="2">{chu}</text>
  </g>'''


def nen_mo(mau_tren, mau_duoi, do_cao_san=600, vat=''):
    """Nen MO NHOE kieu mau: khoi mau lon + lam mo bang filter.
    'vat' la cac hinh do dac trong phong, cung bi lam mo."""
    return f'''
  <defs>
    <filter id="mo" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="9"/>
    </filter>
    <linearGradient id="gNen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{mau_tren}"/><stop offset="1" stop-color="{mau_duoi}"/>
    </linearGradient>
  </defs>
  <rect x="-200" y="-200" width="2000" height="1400" fill="url(#gNen)"/>
  <g filter="url(#mo)">
    <rect x="-200" y="{do_cao_san}" width="2000" height="700" fill="#00000018"/>
    {vat}
  </g>
  <rect x="-200" y="-200" width="2000" height="1400" fill="#ffffff14"/>'''


def phong_cuoi():
    """Do dac phong cuoi: hoanh phi do, den long, ban, hoa - se bi lam mo."""
    return f'''
    <rect x="560" y="300" width="400" height="230" rx="10" fill="#b5342f"/>
    <rect x="608" y="334" width="304" height="162" rx="6" fill="#d8b23c"/>
    <rect x="470" y="520" width="600" height="150" rx="8" fill="#8c3a28"/>
    <circle cx="330" cy="300" r="52" fill="#d64540"/><circle cx="1200" cy="296" r="52" fill="#d64540"/>
    <rect x="325" y="248" width="10" height="56" fill="#b08030"/>
    <rect x="1195" y="244" width="10" height="56" fill="#b08030"/>
    <ellipse cx="740" cy="512" rx="62" ry="18" fill="#efe3cf"/>
    <ellipse cx="900" cy="516" rx="56" ry="16" fill="#e8c653"/>
    <g fill="#f08aa0">
      <circle cx="150" cy="330" r="22"/><circle cx="192" cy="362" r="19"/>
      <circle cx="128" cy="382" r="18"/><circle cx="176" cy="412" r="20"/>
      <circle cx="140" cy="444" r="17"/>
    </g>
    <rect x="128" y="330" width="13" height="230" fill="#7a5a3a"/>'''


def phong_lamviec():
    """Do dac van phong: ban, man hinh, tu - se bi lam mo."""
    return f'''
    <rect x="-200" y="430" width="2000" height="180" fill="#dfe3e8"/>
    <rect x="520" y="300" width="440" height="80" rx="8" fill="#6f9fe0"/>
    <g fill="#9aa5b1">
      <rect x="120" y="346" width="26" height="26"/><rect x="300" y="346" width="26" height="26"/>
      <rect x="1080" y="346" width="26" height="26"/><rect x="1300" y="346" width="26" height="26"/>
    </g>
    <rect x="60" y="440" width="300" height="26" rx="6" fill="#cfd6dd"/>
    <rect x="1240" y="440" width="300" height="26" rx="6" fill="#cfd6dd"/>
    <rect x="90" y="400" width="150" height="46" rx="6" fill="#7fb7c9"/>
    <rect x="1340" y="400" width="150" height="46" rx="6" fill="#7fb7c9"/>'''


# ============================================== NHAN VAT NONG DAN (theo anh mau)
def nong_dan(x, y, s=1.0, ao='#6b4a32', non=True, net_mat='thuong',
             tay_T=16, tay_P=16, da='#d9a878', ria=False, quan='#4a5a3c',
             nghieng=0, cui=0, buoc=0, xoay_dau=0, lat=False,
             khuyu_T=24, khuyu_P=24):
    """nghieng: do nga than sang hai ben (am = nga trai)
       cui:     do cui nguoi ve truoc (0-26)
       buoc:    do dang chan (0 = dung yen, cang lon cang sai buoc)
       xoay_dau: lac dau
       lat:     lat nguoc nhan vat (nhin sang trai)
       khuyu_T/P: do gap khuyu tay - cho tu the cam do, voi tay"""
    """Nong dan Viet: non la chop, ao nau dai tay, mat tron mat to, net vien den day.
    Tay va chan ve bang HINH CO VIEN RIENG (khong phai net day) nen thay ro
    bap tay, cang tay, ban tay, dui, cang chan, ban chan.
    y la CHAN cham dat."""
    import math
    non_svg = ''
    if non:
        non_svg = (f'<path d="M-64 -246 Q0 -326 64 -246 Q0 -226 -64 -246 Z" fill="#d9c08a" '
                   f'stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
                   f'<path d="M-42 -254 Q0 -302 42 -254" fill="none" stroke="#b89f6a" stroke-width="4"/>'
                   f'<path d="M-23 -246 Q0 -270 23 -246" fill="none" stroke="#b89f6a" stroke-width="4"/>')
    if net_mat == 'cuoi':
        mat = (f'<ellipse cx="-20" cy="-218" rx="11" ry="12" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<ellipse cx="20" cy="-218" rx="11" ry="12" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<circle cx="-19" cy="-217" r="6" fill="{NET}"/><circle cx="21" cy="-217" r="6" fill="{NET}"/>'
               f'<circle cx="-22" cy="-221" r="2.4" fill="#fff"/><circle cx="18" cy="-221" r="2.4" fill="#fff"/>')
        mieng = f'<path d="M-12 -196 q12 13 24 0" stroke="{NET}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif net_mat == 'la':
        mat = (f'<ellipse cx="-20" cy="-219" rx="12" ry="15" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<ellipse cx="20" cy="-219" rx="12" ry="15" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<circle cx="-19" cy="-218" r="7" fill="{NET}"/><circle cx="21" cy="-218" r="7" fill="{NET}"/>'
               f'<circle cx="-22" cy="-222" r="2.6" fill="#fff"/><circle cx="18" cy="-222" r="2.6" fill="#fff"/>')
        mieng = f'<ellipse cx="0" cy="-193" rx="11" ry="13" fill="#7d3636" stroke="{NET}" stroke-width="5"/>'
    else:
        mat = (f'<ellipse cx="-20" cy="-218" rx="11" ry="13" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<ellipse cx="20" cy="-218" rx="11" ry="13" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<circle cx="-19" cy="-217" r="6" fill="{NET}"/><circle cx="21" cy="-217" r="6" fill="{NET}"/>'
               f'<circle cx="-22" cy="-221" r="2.4" fill="#fff"/><circle cx="18" cy="-221" r="2.4" fill="#fff"/>')
        mieng = f'<path d="M-9 -194 h18" stroke="{NET}" stroke-width="5" stroke-linecap="round"/>'
    ria_svg = (f'<path d="M-14 -188 q14 7 28 0" stroke="{NET}" stroke-width="6" fill="none" '
               f'stroke-linecap="round"/>') if ria else ''

    def chi(ax, ay, goc1, goc2, ben, d1, d2, r1, r2, mau1, mau2, ban):
        """Ve mot chi (tay hoac chan) thanh hai doan co VIEN RIENG + ban tay/chan."""
        a1 = math.radians(abs(goc1)); a2 = math.radians(abs(goc2))
        kx = ax + ben * d1 * math.sin(a1); ky = ay + d1 * math.cos(a1)
        bx = kx + ben * d2 * math.sin(a2); by = ky + d2 * math.cos(a2)
        g1 = math.degrees(math.atan2(kx - ax, ky - ay))
        g2 = math.degrees(math.atan2(bx - kx, by - ky))
        o = (f'<g transform="translate({ax} {ay}) rotate({-g1:.1f})">'
             f'<rect x="{-r1}" y="{-r1}" width="{r1*2}" height="{d1+r1*2:.0f}" rx="{r1}" '
             f'fill="{mau1}" stroke="{NET}" stroke-width="6"/></g>'
             f'<g transform="translate({kx:.0f} {ky:.0f}) rotate({-g2:.1f})">'
             f'<rect x="{-r2}" y="{-r2}" width="{r2*2}" height="{d2+r2*2:.0f}" rx="{r2}" '
             f'fill="{mau2}" stroke="{NET}" stroke-width="6"/></g>')
        if ban == 'tay':
            o += (f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="13" fill="{da}" stroke="{NET}" stroke-width="6"/>'
                  f'<path d="M{bx-7:.0f} {by+3:.0f} q7 6 14 0" stroke="{NET}" stroke-width="3.5" fill="none"/>')
        else:
            o += (f'<path d="M{bx-16*ben:.0f} {by:.0f} q{-3*ben} -13 {13*ben} -13 '
                  f'q{14*ben} 0 {16*ben} 9 q{1*ben} 6 {-6*ben} 6 Z" fill="{NET}" '
                  f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>')
        return o

    lx = -1 if lat else 1
    return f'''<g transform="translate({x} {y}) scale({s*lx} {s})">
    <ellipse cx="0" cy="6" rx="54" ry="11" fill="#00000026"/>
    {chi(-26, -78, 4 + buoc, 2 + buoc * .6, -1, 40, 36, 15, 13, quan, quan, 'chan')}
    {chi(26, -78, 4 + buoc, 2 + buoc * .6, 1, 40, 36, 15, 13, quan, quan, 'chan')}
    <g transform="translate(0 -78) rotate({nghieng + cui * .35}) translate(0 78)">
    {chi(-44, -146, tay_T, tay_T + khuyu_T, -1, 34, 30, 14, 12, ao, da, 'tay')}
    {chi(44, -146, tay_P, tay_P + khuyu_P, 1, 34, 30, 14, 12, ao, da, 'tay')}
    <path d="M-46 -152 q2 -30 20 -36 h52 q18 6 20 36 l5 80 q-50 12 -102 0 Z"
          fill="{ao}" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M-23 -186 q23 21 46 0" fill="none" stroke="{NET}" stroke-width="5"/>
    <rect x="-12" y="-196" width="24" height="22" rx="7" fill="{da}" stroke="{NET}" stroke-width="5"/>
    <g transform="translate(0 -196) rotate({xoay_dau}) translate(0 196)">
    <ellipse cx="0" cy="-214" rx="45" ry="45" fill="{da}" stroke="{NET}" stroke-width="7"/>
    <ellipse cx="-46" cy="-212" rx="7" ry="10" fill="{da}" stroke="{NET}" stroke-width="5"/>
    <ellipse cx="46" cy="-212" rx="7" ry="10" fill="{da}" stroke="{NET}" stroke-width="5"/>
    <path d="M-32 -238 q14 -7 26 -2" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M6 -240 q14 -5 26 2" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>
    {mat}
    {mieng}
    {ria_svg}
    {non_svg}
    </g>
    </g>
  </g>'''


# ====================================================== DAO CU CAM TAY
def cai_cuoc(x, y, goc=0, s=1.0):
    return f'''<g transform="translate({x} {y}) rotate({goc}) scale({s})">
    <rect x="-5" y="-96" width="10" height="130" rx="5" fill="#a37a45" stroke="{NET}" stroke-width="5"/>
    <path d="M-30 34 h60 l-8 30 h-44 Z" fill="#8f9398" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
  </g>'''


def don_ganh(x, y, s=1.0, goc=-4):
    return f'''<g transform="translate({x} {y}) rotate({goc}) scale({s})">
    <path d="M-150 0 q150 -26 300 0" fill="none" stroke="#a37a45" stroke-width="13" stroke-linecap="round"/>
    <g stroke="{NET}" stroke-width="5" fill="none">
      <path d="M-138 4 v44"/><path d="M138 4 v44"/>
    </g>
    <path d="M-176 48 h76 l-12 46 h-52 Z" fill="#c9a26a" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M100 48 h76 l-12 46 h-52 Z" fill="#c9a26a" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
  </g>'''


def cai_cao(x, y, goc=-20, s=1.0):
    return f'''<g transform="translate({x} {y}) rotate({goc}) scale({s})">
    <rect x="-5" y="-110" width="10" height="150" rx="5" fill="#a37a45" stroke="{NET}" stroke-width="5"/>
    <rect x="-46" y="38" width="92" height="15" rx="6" fill="#8f6a3e" stroke="{NET}" stroke-width="6"/>
    <g stroke="{NET}" stroke-width="5" stroke-linecap="round">
      <path d="M-36 53 v18"/><path d="M-18 53 v18"/><path d="M0 53 v18"/>
      <path d="M18 53 v18"/><path d="M36 53 v18"/>
    </g>
  </g>'''


def cai_thung(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})">
    <path d="M-34 -42 L34 -42 L26 6 L-26 6 Z" fill="#c9a26a" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <ellipse cx="0" cy="-42" rx="34" ry="9" fill="#e0bd84" stroke="{NET}" stroke-width="6"/>
    <path d="M-34 -42 q34 -34 68 0" fill="none" stroke="{NET}" stroke-width="5"/>
  </g>'''


def tay_o_dau(x, y, s=1.0, ben='P', goc=16, khuyu=24, nghieng=0, cui=0, lat=False):
    """Tra ve (tx, ty): toa do BAN TAY tren khung hinh, de dat dao cu vao dung tay.
    Tham so phai trung voi loi goi nong_dan tuong ung."""
    import math
    b = 1 if ben == 'P' else -1
    vai_x, vai_y = 44 * b, -146
    a1 = math.radians(abs(goc)); a2 = math.radians(abs(goc) + khuyu)
    kx = vai_x + b * 34 * math.sin(a1); ky = vai_y + 34 * math.cos(a1)
    bx = kx + b * 30 * math.sin(a2); by = ky + 30 * math.cos(a2)
    # xoay theo nghieng + cui quanh diem (0, -78)
    g = math.radians(nghieng + cui * .35)
    rx = bx * math.cos(g) - (by + 78) * math.sin(g)
    ry = bx * math.sin(g) + (by + 78) * math.cos(g) - 78
    lx = -1 if lat else 1
    return (x + rx * s * lx, y + ry * s)


# ============================================ TU THE NGOI (nhan vat thuoc ve canh)
def nong_dan_ngoi(x, y, s=1.0, ao='#6b4a32', non=True, net_mat='thuong',
                  da='#d9a878', quan='#4a5a3c', lat=False, xoay_dau=0):
    """Ngoi xep bang tren san. y = mat san. Than thap, chan gap ngang,
    hai tay chong ve truoc - dang ngoi ben bep."""
    non_svg = ''
    if non:
        non_svg = (f'<path d="M-62 -196 Q0 -272 62 -196 Q0 -178 -62 -196 Z" fill="#d9c08a" '
                   f'stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
                   f'<path d="M-40 -204 Q0 -250 40 -204" fill="none" stroke="#b89f6a" stroke-width="4"/>')
    if net_mat == 'buon':
        mat = (f'<ellipse cx="-20" cy="-170" rx="11" ry="12" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<ellipse cx="20" cy="-170" rx="11" ry="12" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<circle cx="-19" cy="-168" r="6" fill="{NET}"/><circle cx="21" cy="-168" r="6" fill="{NET}"/>'
               f'<circle cx="-22" cy="-172" r="2.4" fill="#fff"/><circle cx="18" cy="-172" r="2.4" fill="#fff"/>')
        mieng = f'<path d="M-11 -142 q11 -9 22 0" stroke="{NET}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        may_mat = (f'<path d="M-32 -192 q14 4 26 10" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
                   f'<path d="M6 -182 q14 -6 26 -10" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    else:
        mat = (f'<ellipse cx="-20" cy="-170" rx="11" ry="13" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<ellipse cx="20" cy="-170" rx="11" ry="13" fill="#fff" stroke="{NET}" stroke-width="5"/>'
               f'<circle cx="-19" cy="-169" r="6" fill="{NET}"/><circle cx="21" cy="-169" r="6" fill="{NET}"/>'
               f'<circle cx="-22" cy="-173" r="2.4" fill="#fff"/><circle cx="18" cy="-173" r="2.4" fill="#fff"/>')
        mieng = f'<path d="M-9 -145 h18" stroke="{NET}" stroke-width="5" stroke-linecap="round"/>'
        may_mat = (f'<path d="M-32 -190 q14 -7 26 -2" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
                   f'<path d="M6 -192 q14 -5 26 2" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    lx = -1 if lat else 1
    return f'''<g transform="translate({x} {y}) scale({s*lx} {s})">
    <ellipse cx="0" cy="-2" rx="62" ry="12" fill="#00000026"/>
    <path d="M-56 -6 q-6 -32 22 -34 h68 q28 2 22 34 q-56 10 -112 0 Z"
          fill="{quan}" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M-58 -16 q-14 -4 -16 -22 q-2 -16 14 -16 q12 0 14 14" fill="{da}"
          stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M58 -16 q14 -4 16 -22 q2 -16 -14 -16 q-12 0 -14 14" fill="{da}"
          stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M-46 -104 q2 -26 18 -32 h56 q16 6 18 32 l6 66 q-52 11 -104 0 Z"
          fill="{ao}" stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M-23 -138 q23 20 46 0" fill="none" stroke="{NET}" stroke-width="5"/>
    <rect x="-12" y="-148" width="24" height="20" rx="7" fill="{da}" stroke="{NET}" stroke-width="5"/>
    <g transform="translate(0 -150) rotate({xoay_dau}) translate(0 150)">
    <ellipse cx="0" cy="-166" rx="44" ry="44" fill="{da}" stroke="{NET}" stroke-width="7"/>
    <ellipse cx="-45" cy="-164" rx="7" ry="10" fill="{da}" stroke="{NET}" stroke-width="5"/>
    <ellipse cx="45" cy="-164" rx="7" ry="10" fill="{da}" stroke="{NET}" stroke-width="5"/>
    {may_mat}{mat}{mieng}{non_svg}
    </g></g>'''


# ================================================== NHAN VAT BAN 2: THAT HON
def nguoi2(x, y, s=1.0, ao='#6b4a32', da='#e0b088', toc='#2f2218', quan='#44536b',
           kieu_toc='ngan', net_mat='thuong', non=False, rau=False, gioi='nam', khuyen=True,
           tay_T=16, tay_P=16, khuyu_T=26, khuyu_P=26,
           nghieng=0, cui=0, buoc=0, xoay_dau=0, lat=False, ten=''):
    """Nhan vat co khoi: dau co ma va cam, co mui, co co ao, ban tay co ngon,
    than co vai xuoi va eo thop. y = CHAN cham dat."""
    import math
    D = '#00000022'
    NU = (gioi == 'nu')
    # ---- toc
    toc_sau = ''
    if kieu_toc == 'ngan':
        toc_svg = (f'<path d="M-46 -222 q4 -46 46 -46 q42 0 46 46 q-10 -18 -46 -18 q-36 0 -46 18 Z" '
                   f'fill="{toc}" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
                   f'<path d="M-46 -222 q-5 14 -2 26" fill="none" stroke="{toc}" stroke-width="9" stroke-linecap="round"/>'
                   f'<path d="M46 -222 q5 14 2 26" fill="none" stroke="{toc}" stroke-width="9" stroke-linecap="round"/>')
    elif kieu_toc == 'dai':
        toc_sau = (f'<path d="M-52 -224 q0 -48 52 -48 q52 0 52 48 l8 96 q-16 10 -22 -4 l-8 -84 '
                   f'q-30 10 -60 0 l-8 84 q-6 14 -22 4 Z" fill="{toc}" stroke="{NET}" '
                   f'stroke-width="6" stroke-linejoin="round"/>')
        toc_svg = (f'<path d="M-45 -226 q6 -46 45 -46 q39 0 45 46 q-14 -20 -45 -20 q-31 0 -45 20 Z" '
                   f'fill="{toc}" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>')
    elif kieu_toc == 'bui':
        toc_svg = (f'<circle cx="0" cy="-272" r="20" fill="{toc}" stroke="{NET}" stroke-width="6"/>'
                   f'<path d="M-46 -220 q4 -48 46 -48 q42 0 46 48 q-10 -18 -46 -18 q-36 0 -46 18 Z" '
                   f'fill="{toc}" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>')
    else:
        toc_svg = (f'<path d="M-44 -228 q10 -40 44 -40 q34 0 44 40 q-20 -12 -44 -12 q-24 0 -44 12 Z" '
                   f'fill="{toc}" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>')
    if non:
        toc_svg += (f'<path d="M-64 -238 Q0 -318 64 -238 Q0 -220 -64 -238 Z" fill="#d9c08a" '
                    f'stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
                    f'<path d="M-42 -246 Q0 -294 42 -246" fill="none" stroke="#b89f6a" stroke-width="4"/>')
    # ---- mat
    if net_mat == 'cuoi':
        m = (f'<path d="M-29 -224 q11 -8 22 -2" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<path d="M7 -226 q11 -6 22 2" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<ellipse cx="-18" cy="-208" rx="10" ry="11" fill="#fff" stroke="{NET}" stroke-width="4.5"/>'
             f'<ellipse cx="18" cy="-208" rx="10" ry="11" fill="#fff" stroke="{NET}" stroke-width="4.5"/>'
             f'<circle cx="-17" cy="-207" r="5.5" fill="{NET}"/><circle cx="19" cy="-207" r="5.5" fill="{NET}"/>'
             f'<circle cx="-20" cy="-210" r="2.2" fill="#fff"/><circle cx="16" cy="-210" r="2.2" fill="#fff"/>'
             f'<path d="M-13 -182 q13 14 26 0" stroke="{NET}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    elif net_mat == 'la':
        m = (f'<path d="M-30 -230 q11 -9 22 -4" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<path d="M8 -234 q11 -5 22 4" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<ellipse cx="-18" cy="-208" rx="11" ry="14" fill="#fff" stroke="{NET}" stroke-width="4.5"/>'
             f'<ellipse cx="18" cy="-208" rx="11" ry="14" fill="#fff" stroke="{NET}" stroke-width="4.5"/>'
             f'<circle cx="-17" cy="-207" r="6" fill="{NET}"/><circle cx="19" cy="-207" r="6" fill="{NET}"/>'
             f'<circle cx="-20" cy="-211" r="2.4" fill="#fff"/><circle cx="16" cy="-211" r="2.4" fill="#fff"/>'
             f'<ellipse cx="0" cy="-180" rx="10" ry="12" fill="#86403f" stroke="{NET}" stroke-width="5"/>')
    elif net_mat == 'buon':
        m = (f'<path d="M-30 -220 q11 3 22 8" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<path d="M8 -212 q11 -5 22 -8" stroke="{NET}" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<ellipse cx="-18" cy="-206" rx="10" ry="11" fill="#fff" stroke="{NET}" stroke-width="4.5"/>'
             f'<ellipse cx="18" cy="-206" rx="10" ry="11" fill="#fff" stroke="{NET}" stroke-width="4.5"/>'
             f'<circle cx="-17" cy="-204" r="5.5" fill="{NET}"/><circle cx="19" cy="-204" r="5.5" fill="{NET}"/>'
             f'<path d="M-12 -178 q12 -10 24 0" stroke="{NET}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    else:
        _w = 4 if gioi == 'nu' else 6.5
        m = (f'<path d="M-30 -226 q11 -7 22 -2" stroke="{NET}" stroke-width="{_w}" fill="none" stroke-linecap="round"/>'
             f'<path d="M8 -228 q11 -5 22 2" stroke="{NET}" stroke-width="{_w}" fill="none" stroke-linecap="round"/>'
             f'<ellipse cx="-18" cy="-208" rx="10" ry="12" fill="#fff" stroke="{NET}" stroke-width="4.5"/>'
             f'<ellipse cx="18" cy="-208" rx="10" ry="12" fill="#fff" stroke="{NET}" stroke-width="4.5"/>'
             f'<circle cx="-17" cy="-207" r="5.5" fill="{NET}"/><circle cx="19" cy="-207" r="5.5" fill="{NET}"/>'
             f'<circle cx="-20" cy="-210" r="2.2" fill="#fff"/><circle cx="16" cy="-210" r="2.2" fill="#fff"/>'
             f'<path d="M-9 -180 h18" stroke="{NET}" stroke-width="5" stroke-linecap="round"/>')
    mui = (f'<path d="M0 -206 q-5 12 2 16" fill="none" stroke="{NET}" stroke-width="3.5" stroke-linecap="round"/>'
           if NU else
           f'<path d="M0 -206 q-7 15 3 19" fill="none" stroke="{NET}" stroke-width="5" stroke-linecap="round"/>')
    if NU:   # long mi + moi hong + go ma cao
        them = (f'<path d="M-27 -214 q4 -5 9 -6 M-25 -219 q5 -4 10 -4 M27 -214 q-4 -5 -9 -6 '
                f'M25 -219 q-5 -4 -10 -4" stroke="{NET}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
                f'<ellipse cx="0" cy="-179" rx="11" ry="6" fill="#d4736f" opacity=".5"/>')
    else:    # quai ham + bong rau
        them = (f'<path d="M-37 -186 q10 20 37 22 q27 -2 37 -22" fill="none" stroke="{NET}" '
                f'stroke-width="3.2" opacity=".45"/>'
                f'<ellipse cx="0" cy="-180" rx="23" ry="13" fill="#9a8168" opacity=".16"/>')
    rau_svg = (f'<path d="M-15 -172 q15 15 30 0 q-3 20 -15 20 q-12 0 -15 -20 Z" fill="#dcdcdc" '
               f'stroke="{NET}" stroke-width="4.5" stroke-linejoin="round"/>') if rau else ''

    def chi(ax, ay, g1, g2, ben, d1, d2, r1, r2, c1, c2, kieu):
        a1, a2 = math.radians(abs(g1)), math.radians(abs(g2))
        kx = ax + ben*d1*math.sin(a1); ky = ay + d1*math.cos(a1)
        bx = kx + ben*d2*math.sin(a2); by = ky + d2*math.cos(a2)
        t1 = math.degrees(math.atan2(kx-ax, ky-ay)); t2 = math.degrees(math.atan2(bx-kx, by-ky))
        o = (f'<g transform="translate({ax} {ay}) rotate({-t1:.1f})"><rect x="{-r1}" y="{-r1}" '
             f'width="{r1*2}" height="{d1+r1*2:.0f}" rx="{r1}" fill="{c1}" stroke="{NET}" stroke-width="5.5"/></g>'
             f'<g transform="translate({kx:.0f} {ky:.0f}) rotate({-t2:.1f})"><rect x="{-r2}" y="{-r2}" '
             f'width="{r2*2}" height="{d2+r2*2:.0f}" rx="{r2}" fill="{c2}" stroke="{NET}" stroke-width="5.5"/></g>')
        if kieu == 'tay':
            o += (f'<g transform="translate({bx:.0f} {by:.0f}) rotate({-t2:.1f})">'
                  f'<path d="M-11 0 q-2 -13 11 -13 q13 0 11 13 q0 15 -11 15 q-11 0 -11 -15 Z" fill="{da}" '
                  f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
                  f'<path d="M-5 4 v8 M1 5 v9 M7 4 v8" stroke="{NET}" stroke-width="3" stroke-linecap="round"/></g>')
        else:
            o += (f'<path d="M{bx-17*ben:.0f} {by+2:.0f} q{-3*ben} -14 {14*ben} -14 q{15*ben} 0 {17*ben} 10 '
                  f'q{1*ben} 6 {-7*ben} 6 Z" fill="#30271f" stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>')
        return o

    # nu: mat thon cam nhon, vai hep eo thop ro; nam: mat vuong quai ham banh, vai rong
    if NU:
        dau_d = ("M-40 -214 q0 -54 40 -54 q40 0 40 54 q0 30 -12 46 q-11 14 -28 14 "
                 "q-17 0 -28 -14 q-12 -16 -12 -46 Z")
        than_d = ("M-37 -158 q0 -25 18 -31 q19 6 38 0 q18 6 18 31 q7 23 2 42 q-3 16 1 36 "
                  "q0 13 -6 21 q-28 11 -68 0 q-6 -8 -6 -21 q4 -20 1 -36 q-5 -19 2 -42 Z")
        vai_x, r_tay1, r_tay2 = 38, 12, 11
        tai_y, tai_x = -204, 41
    else:
        dau_d = ("M-45 -212 q0 -56 45 -56 q45 0 45 56 q0 30 -10 44 q-6 9 -15 13 q-9 4 -20 4 "
                 "q-11 0 -20 -4 q-9 -4 -15 -13 q-10 -14 -10 -44 Z")
        than_d = ("M-45 -158 q0 -27 21 -33 q24 6 48 0 q21 6 21 33 q5 35 3 57 q0 14 -6 22 "
                  "q-32 11 -84 0 q-6 -8 -6 -22 q-2 -22 3 -57 Z")
        vai_x, r_tay1, r_tay2 = 44, 14, 12
        tai_y, tai_x = -204, 45
    lx = -1 if lat else 1
    ten_svg = ''
    if ten:
        sang = sum(int(ao.lstrip('#')[k:k+2], 16) for k in (0, 2, 4)) / 3
        ten_svg = (f'<text x="0" y="-104" text-anchor="middle" font-family="BVP,sans-serif" '
                   f'font-size="23" fill="{NET if sang > 150 else "#fff"}">{ten}</text>')
    return f'''<g transform="translate({x} {y}) scale({s*lx} {s})">
    <ellipse cx="0" cy="6" rx="56" ry="12" fill="#00000026"/>
    {chi(-24, -84, 4+buoc, 2+buoc*.6, -1, 44, 40, 15, 13, quan, quan, 'chan')}
    {chi(24, -84, 4+buoc, 2+buoc*.6, 1, 44, 40, 15, 13, quan, quan, 'chan')}
    <g transform="translate(0 -84) rotate({nghieng + cui*.35}) translate(0 84)">
    {chi(-vai_x, -150, tay_T, tay_T+khuyu_T, -1, 36, 32, r_tay1, r_tay2, ao, ao, 'tay')}
    {chi(vai_x, -150, tay_P, tay_P+khuyu_P, 1, 36, 32, r_tay1, r_tay2, ao, ao, 'tay')}
    <path d="{than_d}" fill="{ao}" stroke="{NET}" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="M-38 -120 q38 12 76 0" fill="none" stroke="{D}" stroke-width="7"/>
    <path d="M{-18 if NU else -22} -190 q{18 if NU else 22} {18 if NU else 20} {36 if NU else 44} 0
             l-7 18 q-11 8 -22 0 Z" fill="{da}" stroke="{NET}" stroke-width="5.5" stroke-linejoin="round"/>
    <path d="M{-20 if NU else -22} -188 l9 24 l12 -12 l12 12 l9 -24" fill="none" stroke="{NET}"
          stroke-width="5.5" stroke-linejoin="round" stroke-linecap="round"/>
    {ten_svg}
    <g transform="translate(0 -190) rotate({xoay_dau}) translate(0 190)">
    {toc_sau}
    <path d="{dau_d}" fill="{da}" stroke="{NET}" stroke-width="6.5" stroke-linejoin="round"/>
    <ellipse cx="{-tai_x}" cy="{tai_y}" rx="7" ry="10" fill="{da}" stroke="{NET}" stroke-width="5"/>
    <ellipse cx="{tai_x}" cy="{tai_y}" rx="7" ry="10" fill="{da}" stroke="{NET}" stroke-width="5"/>
    {f'<circle cx="{-tai_x}" cy="{tai_y+13}" r="5" fill="#f0c04a" stroke="{NET}" stroke-width="3.5"/><circle cx="{tai_x}" cy="{tai_y+13}" r="5" fill="#f0c04a" stroke="{NET}" stroke-width="3.5"/>' if NU and khuyen else ''}
    <ellipse cx="-27" cy="-189" rx="9" ry="6" fill="#e59a8e" opacity="{.62 if NU else .4}"/>
    <ellipse cx="27" cy="-189" rx="9" ry="6" fill="#e59a8e" opacity="{.62 if NU else .4}"/>
    {them}{mui}{m}{rau_svg}{toc_svg}
    </g></g></g>'''


# ====================================== TRANG PHUC: nhin la biet nghe
def voan_cuoi(x=0, y=0, s=1.0):
    """Khan voan: ve TRUOC nguoi2 de nam sau dau."""
    return (f'<g transform="translate({x} {y}) scale({s})" opacity=".82">'
            f'<path d="M-58 -232 q-26 80 -10 142 q-20 8 -30 -6 q-16 -72 4 -140 Z" fill="#fff" '
            f'stroke="{NET}" stroke-width="4"/>'
            f'<path d="M58 -232 q26 80 10 142 q20 8 30 -6 q16 -72 -4 -140 Z" fill="#fff" '
            f'stroke="{NET}" stroke-width="4"/></g>')


def do_nghe(nghe, x=0, y=0, s=1.0):
    """Phu kien dap len nguoi2 (goi SAU nguoi2, cung x/y/s). Nhin la biet nghe."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if nghe == 'vanphong':          # so mi co be + ca vat + the nhan vien
        g += (f'<path d="M-23 -172 l15 20 l-10 13 l-13 -21 Z" fill="#fff" stroke="{NET}" '
              f'stroke-width="4.5" stroke-linejoin="round"/>'
              f'<path d="M23 -172 l-15 20 l10 13 l13 -21 Z" fill="#fff" stroke="{NET}" '
              f'stroke-width="4.5" stroke-linejoin="round"/>'
              f'<path d="M0 -152 l8 9 l-5 40 l-6 0 l-5 -40 Z" fill="#b23a3a" stroke="{NET}" '
              f'stroke-width="4.5" stroke-linejoin="round"/>'
              f'<rect x="17" y="-128" width="25" height="33" rx="4" fill="#eef2f5" '
              f'stroke="{NET}" stroke-width="4"/>'
              f'<path d="M17 -116 h25" stroke="{NET}" stroke-width="3"/>'
              f'<path d="M24 -128 v-9 h11 v9" fill="none" stroke="{NET}" stroke-width="3.5"/>')
    elif nghe == 'congnhan':        # mu cung + ao phan quang
        g += (f'<path d="M-50 -238 q0 -40 50 -40 q50 0 50 40 h12 q4 10 -6 12 h-112 q-10 -2 -6 -12 Z" '
              f'fill="#f0b429" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
              f'<path d="M-24 -268 q24 -8 48 0" fill="none" stroke="#c8941a" stroke-width="5"/>'
              f'<path d="M-30 -158 l12 72 M30 -158 l-12 72" stroke="#f5e663" stroke-width="9" '
              f'stroke-linecap="round" opacity=".95"/>'
              f'<path d="M-38 -116 h76" stroke="#f5e663" stroke-width="9" stroke-linecap="round"/>')
    elif nghe == 'sinhvien':        # mu cu nhan + ao thung
        g += (f'<path d="M-56 -258 L0 -282 L56 -258 L0 -234 Z" fill="#232a3a" stroke="{NET}" '
              f'stroke-width="6" stroke-linejoin="round"/>'
              f'<path d="M0 -234 v14" stroke="{NET}" stroke-width="5"/>'
              f'<path d="M44 -262 v34" stroke="#f5c518" stroke-width="5"/>'
              f'<circle cx="44" cy="-226" r="7" fill="#f5c518" stroke="{NET}" stroke-width="4"/>'
              f'<path d="M-27 -166 q27 20 54 0 l11 26 q-38 16 -76 0 Z" fill="#232a3a" '
              f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
              f'<path d="M-14 -146 l14 34 l14 -34" fill="none" stroke="#f5c518" stroke-width="6" '
              f'stroke-linejoin="round"/>')
    elif nghe == 'bacsi':           # ao blouse + ong nghe
        g += (f'<path d="M-41 -166 l16 82 h-20 l-4 -78 Z" fill="#fff" stroke="{NET}" stroke-width="5"/>'
              f'<path d="M41 -166 l-16 82 h20 l4 -78 Z" fill="#fff" stroke="{NET}" stroke-width="5"/>'
              f'<path d="M-19 -164 q-16 34 -2 56 M19 -164 q16 34 2 56" fill="none" stroke="#5b8fb0" '
              f'stroke-width="6" stroke-linecap="round"/>'
              f'<circle cx="16" cy="-106" r="11" fill="#cfd8de" stroke="{NET}" stroke-width="5"/>')
    elif nghe == 'nongdan':         # non la + khan quang co
        g += (f'<path d="M-64 -238 Q0 -318 64 -238 Q0 -220 -64 -238 Z" fill="#d9c08a" '
              f'stroke="{NET}" stroke-width="7" stroke-linejoin="round"/>'
              f'<path d="M-42 -246 Q0 -294 42 -246" fill="none" stroke="#b89f6a" stroke-width="4"/>'
              f'<path d="M-25 -170 q25 18 50 0 l5 17 q-30 14 -60 0 Z" fill="#9c5f52" '
              f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>')
    elif nghe == 'codau':           # vay cuoi + khan voan
        g += (f'<path d="M-54 -150 q-30 86 -18 126 q72 15 144 0 q12 -40 -18 -126 Z" fill="#fff" '
              f'stroke="{NET}" stroke-width="6" stroke-linejoin="round" transform="translate(-18 0)"/>'
              f'<path d="M-40 -162 q40 26 80 0 l-8 22 q-32 14 -64 0 Z" fill="#f7f7f7" '
              f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
              f'<circle cx="0" cy="-124" r="7" fill="#f0c04a" stroke="{NET}" stroke-width="4"/>'
              f'<circle cx="0" cy="-100" r="6" fill="#f0c04a" stroke="{NET}" stroke-width="4"/>')
    elif nghe == 'churer':          # chu re: vest + no
        g += (f'<path d="M-26 -172 l15 20 l-9 58 l-13 -68 Z" fill="#2b3240" stroke="{NET}" stroke-width="5"/>'
              f'<path d="M26 -172 l-15 20 l9 58 l13 -68 Z" fill="#2b3240" stroke="{NET}" stroke-width="5"/>'
              f'<path d="M-17 -150 l17 9 l-17 9 Z M17 -150 l-17 9 l17 9 Z" fill="#b23a3a" '
              f'stroke="{NET}" stroke-width="4" stroke-linejoin="round"/>'
              f'<circle cx="0" cy="-141" r="5" fill="#8e2b2b" stroke="{NET}" stroke-width="3.5"/>')
    return g + '</g>'


def kinh(x=0, y=0, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<circle cx="-18" cy="-208" r="16" fill="#cfe6f0" opacity=".45" stroke="{NET}" stroke-width="4.5"/>'
            f'<circle cx="18" cy="-208" r="16" fill="#cfe6f0" opacity=".45" stroke="{NET}" stroke-width="4.5"/>'
            f'<path d="M-2 -208 h4 M-34 -210 l-10 -4 M34 -210 l10 -4" stroke="{NET}" stroke-width="4"/></g>')


# ============================ TRANG PHUC MO RONG: moi tang lop mot kieu
def ao_dai(x=0, y=0, s=1.0, mau='#d85f7a', hoa=True, quan='#f3f0e8'):
    """Ao dai nu: ta dai xe hai ben, co cao, quan ong rong."""
    h = (f'<path d="M-30 -100 q10 -12 22 -4 M14 -70 q11 -13 23 -5 M-20 -40 q10 -12 22 -4" '
         f'fill="none" stroke="#fff" stroke-width="4" opacity=".65"/>') if hoa else ''
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-30 -152 q-14 70 -16 146 q14 6 26 0 q4 -74 12 -140 Z" fill="{mau}" '
            f'stroke="{NET}" stroke-width="5.5" stroke-linejoin="round"/>'
            f'<path d="M30 -152 q14 70 16 146 q-14 6 -26 0 q-4 -74 -12 -140 Z" fill="{mau}" '
            f'stroke="{NET}" stroke-width="5.5" stroke-linejoin="round"/>'
            f'<path d="M-19 -176 q19 16 38 0 l4 16 q-23 11 -46 0 Z" fill="{mau}" '
            f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-6 -172 v150" stroke="{NET}" stroke-width="3.5" opacity=".5"/>{h}</g>')

def ao_ba_ba(x=0, y=0, s=1.0, mau='#5a7f6e', khan=True):
    """Ao ba ba nam bo + khan ran quan co."""
    k = (f'<path d="M-30 -176 q30 18 60 0 l10 20 q-40 16 -80 0 Z" fill="#c8b89a" '
         f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
         f'<path d="M-22 -170 h44 M-26 -160 h52" stroke="#8d7f66" stroke-width="3.5"/>') if khan else ''
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-3 -168 v124" stroke="{NET}" stroke-width="4" opacity=".55"/>'
            f'<circle cx="-9" cy="-146" r="4.5" fill="#efe6cf" stroke="{NET}" stroke-width="3"/>'
            f'<circle cx="-9" cy="-118" r="4.5" fill="#efe6cf" stroke="{NET}" stroke-width="3"/>'
            f'<circle cx="-9" cy="-90" r="4.5" fill="#efe6cf" stroke="{NET}" stroke-width="3"/>'
            f'<path d="M22 -112 h26 v30 h-26 Z" fill="none" stroke="{NET}" stroke-width="3.5"/>{k}</g>')

def tap_de(x=0, y=0, s=1.0, mau='#d8a0a8'):
    """Tap de noi tro."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-24 -170 l24 14 l24 -14" fill="none" stroke="{mau}" stroke-width="7"/>'
            f'<path d="M-26 -152 q26 10 52 0 q10 58 4 104 q-30 11 -60 0 q-6 -46 4 -104 Z" '
            f'fill="{mau}" stroke="{NET}" stroke-width="5.5" stroke-linejoin="round"/>'
            f'<rect x="-15" y="-86" width="30" height="26" rx="4" fill="none" stroke="{NET}" stroke-width="4"/></g>')

def vest(x=0, y=0, s=1.0, mau='#2b3240', so_mi='#fff', ca_vat='#7a2f3c'):
    """Vest doanh nhan: hai ta, khuy, khan tui nguc."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-26 -174 l16 22 l-10 108 l-18 -116 Z" fill="{mau}" stroke="{NET}" stroke-width="5"/>'
            f'<path d="M26 -174 l-16 22 l10 108 l18 -116 Z" fill="{mau}" stroke="{NET}" stroke-width="5"/>'
            f'<path d="M-11 -168 l11 14 l11 -14 l-5 -6 q-6 4 -12 0 Z" fill="{so_mi}" '
            f'stroke="{NET}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M0 -150 l7 9 l-5 44 l-4 0 l-5 -44 Z" fill="{ca_vat}" stroke="{NET}" stroke-width="4"/>'
            f'<circle cx="-4" cy="-86" r="4.5" fill="#d9c58a" stroke="{NET}" stroke-width="3"/>'
            f'<path d="M-30 -130 l12 -5 l3 9 Z" fill="{so_mi}" stroke="{NET}" stroke-width="3"/></g>')

def ao_len_gia(x=0, y=0, s=1.0, mau='#7d6a8f'):
    """Ao len nguoi cao tuoi: co lo, hoa van ngang, khan quang."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-21 -176 q21 17 42 0 l4 14 q-25 11 -50 0 Z" fill="{mau}" '
            f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-36 -130 h72 M-37 -104 h74 M-36 -78 h72" stroke="#00000026" stroke-width="6"/></g>')

def ao_thun_tre(x=0, y=0, s=1.0, chu='', mau_chu='#f5c518', balo=True):
    """Ao thun sinh vien + ba lo deo vai."""
    b = (f'<path d="M-40 -158 q-14 10 -12 40 l6 56 q-16 4 -20 -8 l-8 -60 q0 -26 18 -34 Z" '
         f'fill="#4a6b8a" stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
         f'<path d="M40 -158 q14 10 12 40 l-6 56 q16 4 20 -8 l8 -60 q0 -26 -18 -34 Z" '
         f'fill="#4a6b8a" stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>') if balo else ''
    t = (f'<text x="0" y="-108" text-anchor="middle" font-family="BVP,sans-serif" '
         f'font-size="22" fill="{mau_chu}">{chu}</text>') if chu else ''
    return (f'<g transform="translate({x} {y}) scale({s})">{b}'
            f'<path d="M-20 -178 q20 15 40 0 l4 12 q-24 10 -48 0 Z" fill="#00000022"/>{t}</g>')

def bao_ho(x=0, y=0, s=1.0, mau_mu='#f0b429'):
    """Do bao ho cong nhan: mu cung, ao phan quang, day deo, gang tay."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-50 -238 q0 -40 50 -40 q50 0 50 40 h12 q4 10 -6 12 h-112 q-10 -2 -6 -12 Z" '
            f'fill="{mau_mu}" stroke="{NET}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-24 -268 q24 -8 48 0" fill="none" stroke="#c8941a" stroke-width="5"/>'
            f'<path d="M-34 -156 l13 74 M34 -156 l-13 74" stroke="#f5e663" stroke-width="10" '
            f'stroke-linecap="round"/><path d="M-38 -112 h76" stroke="#f5e663" stroke-width="10" '
            f'stroke-linecap="round"/>'
            f'<rect x="-13" y="-104" width="26" height="20" rx="4" fill="#6b6b6b" '
            f'stroke="{NET}" stroke-width="4"/></g>')
