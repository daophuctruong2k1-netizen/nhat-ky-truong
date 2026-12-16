# -*- coding: utf-8 -*-
"""Kho do dac cho boi canh: moi mon ve thanh KHOI (thay 2 mat) de dung 2.5D."""
import khonggian as K
NET = K.NET

def _k(x, y, w, h, d, mat, ben, tren, r=0):
    """Khoi hop co mat ben + mat tren."""
    return (f'<path d="M{x+w} {y} l{d} {-d*.6:.0f} v{h} l{-d} {d*.6:.0f} Z" fill="{ben}" '
            f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x} {y} l{d} {-d*.6:.0f} h{w} l{-d} {d*.6:.0f} Z" fill="{tren}" '
            f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{mat}" '
            f'stroke="{NET}" stroke-width="5"/>')

# ---------------- do trong nha ----------------
def sofa(x, y, s=1.0, mau='#7f8fa0', dam='#60707f', nhat='#9cadbd'):
    w, h = 400*s, 92*s
    return (_k(x, y, w, h, 40*s, mau, dam, nhat, 10*s)
            + f'<path d="M{x-16*s:.0f} {y:.0f} q0 {-86*s:.0f} {52*s:.0f} {-86*s:.0f} '
              f'h{(w-72*s):.0f} q{52*s:.0f} 0 {52*s:.0f} {86*s:.0f} Z" fill="{nhat}" '
              f'stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            + ''.join(f'<rect x="{x+34*s+i*128*s:.0f}" y="{y-66*s:.0f}" width="{72*s:.0f}" '
                      f'height="{52*s:.0f}" rx="{11*s:.0f}" fill="{"#e3b9a0" if i%2 else "#cbd8e2"}" '
                      f'stroke="{NET}" stroke-width="{4*s:.1f}"/>' for i in range(3))
            + f'<rect x="{x-20*s:.0f}" y="{y+h-4:.0f}" width="{18*s:.0f}" height="{22*s:.0f}" fill="{NET}"/>'
            + f'<rect x="{x+w-4:.0f}" y="{y+h-4:.0f}" width="{18*s:.0f}" height="{22*s:.0f}" fill="{NET}"/>')

def ban_tra(x, y, s=1.0):
    return (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{104*s:.0f}" ry="{27*s:.0f}" fill="#b5844f" '
            f'stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            f'<ellipse cx="{x:.0f}" cy="{y-7*s:.0f}" rx="{104*s:.0f}" ry="{27*s:.0f}" fill="#caa06a" '
            f'stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            f'<path d="M{x-62*s:.0f} {y+16*s:.0f} v{44*s:.0f} M{x+62*s:.0f} {y+16*s:.0f} v{44*s:.0f}" '
            f'stroke="{NET}" stroke-width="{7*s:.1f}" stroke-linecap="round"/>'
            # am chen
            + f'<ellipse cx="{x-24*s:.0f}" cy="{y-18*s:.0f}" rx="{23*s:.0f}" ry="{14*s:.0f}" fill="#f0ece0" '
              f'stroke="{NET}" stroke-width="{4*s:.1f}"/>'
            + f'<path d="M{x-4*s:.0f} {y-24*s:.0f} q{14*s:.0f} {-4*s:.0f} {12*s:.0f} {8*s:.0f}" fill="none" '
              f'stroke="{NET}" stroke-width="{4*s:.1f}"/>'
            + ''.join(f'<ellipse cx="{x+26*s+i*28*s:.0f}" cy="{y-10*s:.0f}" rx="{11*s:.0f}" ry="{6*s:.0f}" '
                      f'fill="#fff" stroke="{NET}" stroke-width="{3.4*s:.1f}"/>' for i in range(2)))

def tivi(x, y, s=1.0):
    return (_k(x, y, 250*s, 62*s, 30*s, '#8a7256', '#6b573f', '#a2886a', 5*s)
            + f'<rect x="{x+34*s:.0f}" y="{y-150*s:.0f}" width="{182*s:.0f}" height="{112*s:.0f}" rx="{7*s:.0f}" '
              f'fill="#232a33" stroke="{NET}" stroke-width="{6*s:.1f}"/>'
            + f'<rect x="{x+44*s:.0f}" y="{y-140*s:.0f}" width="{162*s:.0f}" height="{92*s:.0f}" fill="#4c6b84"/>'
            + f'<path d="M{x+50*s:.0f} {y-134*s:.0f} l{54*s:.0f} {42*s:.0f}" stroke="#9fc6dd" '
              f'stroke-width="{10*s:.1f}" opacity=".6"/>'
            + f'<path d="M{x+112*s:.0f} {y-38*s:.0f} v{16*s:.0f}" stroke="{NET}" stroke-width="{7*s:.1f}"/>')

def tu_ly(x, y, s=1.0):
    r = _k(x, y, 150*s, 230*s, 32*s, '#9c7a52', '#7b5e3c', '#b6926a', 5*s)
    for i in range(3):
        r += (f'<rect x="{x+14*s:.0f}" y="{y+18*s+i*70*s:.0f}" width="{122*s:.0f}" height="{52*s:.0f}" '
              f'fill="#c9e2ea" stroke="{NET}" stroke-width="{4*s:.1f}" opacity=".9"/>')
        r += ''.join(f'<rect x="{x+26*s+j*38*s:.0f}" y="{y+40*s+i*70*s:.0f}" width="{14*s:.0f}" '
                     f'height="{28*s:.0f}" rx="{3*s:.0f}" fill="{"#e0d3b8" if j%2 else "#d4b48a"}" '
                     f'stroke="{NET}" stroke-width="{3*s:.1f}"/>' for j in range(3))
    return r

def giuong(x, y, s=1.0):
    return (_k(x, y, 380*s, 80*s, 42*s, '#9e7f5f', '#7c6147', '#b89573', 6*s)
            + f'<path d="M{x-10*s:.0f} {y:.0f} v{-116*s:.0f} h{66*s:.0f} v{116*s:.0f}" fill="#8a6c4e" '
              f'stroke="{NET}" stroke-width="{5*s:.1f}" stroke-linejoin="round"/>'
            + f'<rect x="{x+60*s:.0f}" y="{y-40*s:.0f}" width="{300*s:.0f}" height="{44*s:.0f}" rx="{10*s:.0f}" '
              f'fill="#cdd9e2" stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            + f'<rect x="{x+68*s:.0f}" y="{y-76*s:.0f}" width="{104*s:.0f}" height="{42*s:.0f}" rx="{14*s:.0f}" '
              f'fill="#fff" stroke="{NET}" stroke-width="{5*s:.1f}"/>')

def tham(x, y, w, s=1.0, mau='#c2706a'):
    return (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w*s:.0f}" ry="{w*.3*s:.0f}" fill="{mau}" '
            f'stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{w*.74*s:.0f}" ry="{w*.22*s:.0f}" fill="none" '
            f'stroke="#f0d9c4" stroke-width="{6*s:.1f}"/>')

def tranh(x, y, w=150, h=110, s=1.0):
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w*s:.0f}" height="{h*s:.0f}" fill="#c9a876" '
            f'stroke="{NET}" stroke-width="{7*s:.1f}"/>'
            f'<rect x="{x+12*s:.0f}" y="{y+12*s:.0f}" width="{(w-24)*s:.0f}" height="{(h-24)*s:.0f}" '
            f'fill="#9fc8d8"/>'
            f'<path d="M{x+16*s:.0f} {y+(h-16)*s:.0f} l{(w*.32)*s:.0f} {-(h*.42)*s:.0f} '
            f'l{(w*.26)*s:.0f} {(h*.26)*s:.0f} l{(w*.2)*s:.0f} {-(h*.2)*s:.0f} '
            f'l{(w*.18)*s:.0f} {(h*.36)*s:.0f} Z" fill="#6f9e6a"/>'
            f'<circle cx="{x+(w*.74)*s:.0f}" cy="{y+(h*.3)*s:.0f}" r="{10*s:.0f}" fill="#f3d98a"/>')

def dong_ho(x, y, s=1.0):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{36*s:.0f}" fill="#f4efe2" stroke="{NET}" '
            f'stroke-width="{6*s:.1f}"/>'
            f'<path d="M{x:.0f} {y:.0f} v{-22*s:.0f} M{x:.0f} {y:.0f} l{15*s:.0f} {9*s:.0f}" '
            f'stroke="{NET}" stroke-width="{5*s:.1f}" stroke-linecap="round"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4*s:.0f}" fill="{NET}"/>')

def quat_cay(x, y, s=1.0):
    return (f'<path d="M{x:.0f} {y:.0f} v{-150*s:.0f}" stroke="{NET}" stroke-width="{8*s:.1f}"/>'
            f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{34*s:.0f}" ry="{11*s:.0f}" fill="#b9c3cb" '
            f'stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            f'<circle cx="{x:.0f}" cy="{y-176*s:.0f}" r="{42*s:.0f}" fill="#dde6ec" stroke="{NET}" '
            f'stroke-width="{6*s:.1f}"/>'
            + ''.join(f'<path d="M{x:.0f} {y-176*s:.0f} l{34*s*__import__("math").cos(i*2.1):.0f} '
                      f'{34*s*__import__("math").sin(i*2.1):.0f}" stroke="{NET}" stroke-width="{4*s:.1f}"/>'
                      for i in range(3)))

def rem(x, w=210, s=1.0, mau='#c98a9a'):
    return ''.join(f'<path d="M{x+i*(w*s/5):.0f} 0 q{(w*s/10):.0f} {120*s:.0f} 0 {250*s:.0f} '
                   f'h{(w*s/5):.0f} q{-(w*s/10):.0f} {-130*s:.0f} 0 {-250*s:.0f} Z" fill="{mau}" '
                   f'opacity="{.86 if i%2 else .95}" stroke="{NET}" stroke-width="{4*s:.1f}"/>'
                   for i in range(5))

def gia_sach(x, y, s=1.0):
    r = _k(x, y, 160*s, 210*s, 28*s, '#8d6f4e', '#6e553a', '#a98a64', 4*s)
    import random
    for i in range(3):
        yy = y + 16*s + i*68*s
        r += f'<rect x="{x+10*s:.0f}" y="{yy+46*s:.0f}" width="{140*s:.0f}" height="{6*s:.0f}" fill="{NET}"/>'
        for j in range(6):
            h2 = (34 + (i*7 + j*13) % 14) * s
            r += (f'<rect x="{x+16*s+j*22*s:.0f}" y="{yy+46*s-h2:.0f}" width="{17*s:.0f}" height="{h2:.0f}" '
                  f'fill="{["#c0603f","#3f7f8f","#d1a33c","#6b8f4e","#9a5f8f","#4f6fa8"][(i+j)%6]}" '
                  f'stroke="{NET}" stroke-width="{3*s:.1f}"/>')
    return r

def ban_an(x, y, s=1.0):
    return (_k(x, y, 380*s, 26*s, 52*s, '#a8794e', '#845c38', '#c0946a', 6*s)
            + ''.join(f'<path d="M{x+30*s+i*300*s:.0f} {y+26*s:.0f} v{78*s:.0f}" stroke="{NET}" '
                      f'stroke-width="{10*s:.1f}" stroke-linecap="round"/>' for i in range(2)))

def ghe_go(x, y, s=1.0, lat=False):
    f = -1 if lat else 1
    return (_k(x, y, 74*s, 16*s, 24*s, '#9e7f5f', '#7c6147', '#b89573', 4*s)
            + f'<path d="M{x + (0 if not lat else 74*s):.0f} {y:.0f} v{-78*s:.0f} h{f*12*s:.0f} v{78*s:.0f}" '
              f'fill="#a8855f" stroke="{NET}" stroke-width="{5*s:.1f}" stroke-linejoin="round"/>'
            + ''.join(f'<path d="M{x+10*s+i*54*s:.0f} {y+16*s:.0f} v{56*s:.0f}" stroke="{NET}" '
                      f'stroke-width="{7*s:.1f}" stroke-linecap="round"/>' for i in range(2)))

def mam_com(x, y, s=1.0):
    r = (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{150*s:.0f}" ry="{40*s:.0f}" fill="#e8dcc0" '
         f'stroke="{NET}" stroke-width="{6*s:.1f}"/>')
    r += (f'<ellipse cx="{x:.0f}" cy="{y-10*s:.0f}" rx="{48*s:.0f}" ry="{18*s:.0f}" fill="#fff" '
          f'stroke="{NET}" stroke-width="{5*s:.1f}"/>'                       # bat canh
          f'<ellipse cx="{x:.0f}" cy="{y-13*s:.0f}" rx="{38*s:.0f}" ry="{12*s:.0f}" fill="#d9c98f"/>')
    r += (f'<ellipse cx="{x-82*s:.0f}" cy="{y+4*s:.0f}" rx="{38*s:.0f}" ry="{14*s:.0f}" fill="#fff" '
          f'stroke="{NET}" stroke-width="{4*s:.1f}"/>'                       # dia rau
          f'<path d="M{x-96*s:.0f} {y:.0f} q{14*s:.0f} {-12*s:.0f} {28*s:.0f} 0" stroke="#6f9e5a" '
          f'stroke-width="{7*s:.1f}" fill="none"/>')
    r += (f'<ellipse cx="{x+82*s:.0f}" cy="{y+4*s:.0f}" rx="{38*s:.0f}" ry="{14*s:.0f}" fill="#fff" '
          f'stroke="{NET}" stroke-width="{4*s:.1f}"/>'                       # dia ca
          f'<ellipse cx="{x+82*s:.0f}" cy="{y:.0f}" rx="{25*s:.0f}" ry="{8*s:.0f}" fill="#d9a06a" '
          f'stroke="{NET}" stroke-width="{3.4*s:.1f}"/>')
    for i, dx in enumerate((-116, 116)):                                     # hai bat com + dua
        r += (f'<ellipse cx="{x+dx*s:.0f}" cy="{y-24*s:.0f}" rx="{25*s:.0f}" ry="{10*s:.0f}" fill="#fff" '
              f'stroke="{NET}" stroke-width="{4*s:.1f}"/>'
              f'<path d="M{x+(dx+16)*s:.0f} {y-30*s:.0f} l{10*s:.0f} {-22*s:.0f} '
              f'M{x+(dx+22)*s:.0f} {y-30*s:.0f} l{10*s:.0f} {-22*s:.0f}" stroke="#a8854f" '
              f'stroke-width="{4*s:.1f}"/>')
    return r

def tu_bep(x, y, s=1.0):
    r = _k(x, y, 300*s, 110*s, 34*s, '#cbd3d9', '#a9b3bb', '#e2e8ec', 4*s)
    r += ''.join(f'<rect x="{x+14*s+i*96*s:.0f}" y="{y+16*s:.0f}" width="{80*s:.0f}" height="{78*s:.0f}" '
                 f'rx="{4*s:.0f}" fill="#eef3f6" stroke="{NET}" stroke-width="{4*s:.1f}"/>'
                 f'<rect x="{x+44*s+i*96*s:.0f}" y="{y+48*s:.0f}" width="{20*s:.0f}" height="{6*s:.0f}" '
                 f'rx="{3*s:.0f}" fill="{NET}"/>' for i in range(3))
    r += (f'<rect x="{x+60*s:.0f}" y="{y-54*s:.0f}" width="{96*s:.0f}" height="{36*s:.0f}" rx="{5*s:.0f}" '
          f'fill="#7d8790" stroke="{NET}" stroke-width="{5*s:.1f}"/>'      # bep ga
          f'<ellipse cx="{x+86*s:.0f}" cy="{y-36*s:.0f}" rx="{15*s:.0f}" ry="{7*s:.0f}" fill="#39414a"/>'
          f'<ellipse cx="{x+130*s:.0f}" cy="{y-36*s:.0f}" rx="{15*s:.0f}" ry="{7*s:.0f}" fill="#39414a"/>')
    r += (f'<path d="M{x+186*s:.0f} {y-40*s:.0f} h{66*s:.0f} v{-34*s:.0f} h{-66*s:.0f} Z" fill="#d7dde2" '
          f'stroke="{NET}" stroke-width="{5*s:.1f}"/>')                     # noi com
    return r

def chan_bat(x, y, s=1.0):
    r = _k(x, y, 150*s, 160*s, 26*s, '#b9c3cb', '#99a3ab', '#d2dae0', 4*s)
    for i in range(2):
        yy = y + 24*s + i*66*s
        r += f'<rect x="{x+10*s:.0f}" y="{yy+42*s:.0f}" width="{130*s:.0f}" height="{5*s:.0f}" fill="{NET}"/>'
        r += ''.join(f'<ellipse cx="{x+32*s+j*44*s:.0f}" cy="{yy+36*s:.0f}" rx="{17*s:.0f}" ry="{7*s:.0f}" '
                     f'fill="#fff" stroke="{NET}" stroke-width="{3.4*s:.1f}"/>' for j in range(3))
    return r

# ---------------- do van phong ----------------
def ban_vp(x, y, s=1.0):
    return (_k(x, y, 300*s, 22*s, 46*s, '#8f9aa3', '#6f7a84', '#a8b2bb', 4*s)
            + f'<path d="M{x+16*s:.0f} {y+22*s:.0f} v{70*s:.0f} M{x+280*s:.0f} {y+22*s:.0f} v{70*s:.0f}" '
              f'stroke="{NET}" stroke-width="{9*s:.1f}" stroke-linecap="round"/>')

def may_tinh(x, y, s=1.0):
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{124*s:.0f}" height="{84*s:.0f}" rx="{6*s:.0f}" '
            f'fill="#2b3340" stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            f'<rect x="{x+9*s:.0f}" y="{y+9*s:.0f}" width="{106*s:.0f}" height="{62*s:.0f}" fill="#5a86a8"/>'
            f'<path d="M{x+16*s:.0f} {y+22*s:.0f} h{60*s:.0f} M{x+16*s:.0f} {y+38*s:.0f} h{80*s:.0f} '
            f'M{x+16*s:.0f} {y+54*s:.0f} h{46*s:.0f}" stroke="#cfe3ef" stroke-width="{5*s:.1f}"/>'
            f'<path d="M{x+52*s:.0f} {y+84*s:.0f} v{16*s:.0f} h{20*s:.0f} v{-16*s:.0f}" fill="#6f7a84" '
            f'stroke="{NET}" stroke-width="{4*s:.1f}"/>'
            f'<rect x="{x+28*s:.0f}" y="{y+100*s:.0f}" width="{68*s:.0f}" height="{7*s:.0f}" rx="{3*s:.0f}" '
            f'fill="#4e5862" stroke="{NET}" stroke-width="{3.4*s:.1f}"/>')

def ghe_xoay(x, y, s=1.0):
    return (f'<path d="M{x:.0f} {y:.0f} v{-44*s:.0f}" stroke="{NET}" stroke-width="{8*s:.1f}"/>'
            f'<path d="M{x-36*s:.0f} {y+10*s:.0f} l{36*s:.0f} {-10*s:.0f} l{36*s:.0f} {10*s:.0f}" fill="none" '
            f'stroke="{NET}" stroke-width="{6*s:.1f}"/>'
            f'<rect x="{x-44*s:.0f}" y="{y-72*s:.0f}" width="{88*s:.0f}" height="{30*s:.0f}" rx="{8*s:.0f}" '
            f'fill="#44505e" stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            f'<rect x="{x-38*s:.0f}" y="{y-150*s:.0f}" width="{76*s:.0f}" height="{84*s:.0f}" rx="{12*s:.0f}" '
            f'fill="#546273" stroke="{NET}" stroke-width="{5*s:.1f}"/>')

def tu_ho_so(x, y, s=1.0):
    r = _k(x, y, 130*s, 190*s, 26*s, '#9aa5ad', '#7c868e', '#b4bec6', 4*s)
    for i in range(4):
        r += (f'<rect x="{x+12*s:.0f}" y="{y+12*s+i*44*s:.0f}" width="{106*s:.0f}" height="{34*s:.0f}" '
              f'fill="#b9c3cb" stroke="{NET}" stroke-width="{4*s:.1f}"/>'
              f'<rect x="{x+52*s:.0f}" y="{y+25*s+i*44*s:.0f}" width="{26*s:.0f}" height="{7*s:.0f}" '
              f'rx="{3*s:.0f}" fill="{NET}"/>')
    return r

def may_in(x, y, s=1.0):
    return (_k(x, y, 130*s, 70*s, 26*s, '#cfd6dc', '#aab3ba', '#e4eaee', 4*s)
            + f'<rect x="{x+18*s:.0f}" y="{y-20*s:.0f}" width="{94*s:.0f}" height="{22*s:.0f}" fill="#fff" '
              f'stroke="{NET}" stroke-width="{4*s:.1f}"/>'
            + f'<circle cx="{x+108*s:.0f}" cy="{y+22*s:.0f}" r="{6*s:.0f}" fill="#6fc07a"/>')

def cay_nuoc(x, y, s=1.0):
    return (_k(x, y, 74*s, 130*s, 20*s, '#e6ebee', '#c3cad0', '#f2f6f8', 4*s)
            + f'<path d="M{x+14*s:.0f} {y:.0f} v{-96*s:.0f} q{23*s:.0f} {-30*s:.0f} {46*s:.0f} 0 v{96*s:.0f} Z" '
              f'fill="#9fd3e8" stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            + f'<rect x="{x+26*s:.0f}" y="{y+44*s:.0f}" width="{22*s:.0f}" height="{10*s:.0f}" fill="#4a7fa8"/>')

def bang_trang(x, y, w=260, h=150, s=1.0):
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w*s:.0f}" height="{h*s:.0f}" rx="{5*s:.0f}" fill="#fbfbf7" '
            f'stroke="{NET}" stroke-width="{7*s:.1f}"/>'
            f'<path d="M{x+20*s:.0f} {y+34*s:.0f} h{w*.52*s:.0f} M{x+20*s:.0f} {y+62*s:.0f} h{w*.72*s:.0f} '
            f'M{x+20*s:.0f} {y+90*s:.0f} h{w*.4*s:.0f}" stroke="#7f93a4" stroke-width="{6*s:.1f}"/>'
            f'<path d="M{x+20*s:.0f} {y+116*s:.0f} h{w*.3*s:.0f}" stroke="#d4504f" stroke-width="{6*s:.1f}"/>')

def lich(x, y, s=1.0):
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{96*s:.0f}" height="{112*s:.0f}" fill="#fff" '
            f'stroke="{NET}" stroke-width="{6*s:.1f}"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{96*s:.0f}" height="{28*s:.0f}" fill="#d4504f" '
            f'stroke="{NET}" stroke-width="{5*s:.1f}"/>'
            + ''.join(f'<rect x="{x+10*s+(i%4)*21*s:.0f}" y="{y+38*s+(i//4)*22*s:.0f}" width="{14*s:.0f}" '
                      f'height="{13*s:.0f}" fill="#c8d2da"/>' for i in range(12)))

def chong_giay(x, y, s=1.0):
    return ''.join(f'<rect x="{x - i*2*s:.0f}" y="{y - i*7*s:.0f}" width="{66*s:.0f}" height="{8*s:.0f}" '
                   f'fill="#fdfbf4" stroke="{NET}" stroke-width="{3.4*s:.1f}"/>' for i in range(5))

def coc(x, y, s=1.0, mau='#e08a5a'):
    return (f'<path d="M{x:.0f} {y:.0f} v{-30*s:.0f} h{26*s:.0f} v{30*s:.0f} Z" fill="{mau}" '
            f'stroke="{NET}" stroke-width="{4*s:.1f}"/>'
            f'<path d="M{x+26*s:.0f} {y-24*s:.0f} q{12*s:.0f} {6*s:.0f} 0 {14*s:.0f}" fill="none" '
            f'stroke="{NET}" stroke-width="{4*s:.1f}"/>')

def den_tran(x, y=0, s=1.0):
    return (f'<path d="M{x:.0f} {y:.0f} v{64*s:.0f}" stroke="{NET}" stroke-width="{6*s:.1f}"/>'
            f'<path d="M{x-52*s:.0f} {y+108*s:.0f} l{20*s:.0f} {-44*s:.0f} h{64*s:.0f} l{20*s:.0f} {44*s:.0f} Z" '
            f'fill="#f0e3b8" stroke="{NET}" stroke-width="{5*s:.1f}" stroke-linejoin="round"/>'
            f'<ellipse cx="{x:.0f}" cy="{y+108*s:.0f}" rx="{52*s:.0f}" ry="{10*s:.0f}" fill="#fff6d8" '
            f'opacity=".8"/>')

def ghe_cho(x, y, n=3, s=1.0):
    r = ''
    for i in range(n):
        xx = x + i*84*s
        r += (_k(xx, y, 76*s, 14*s, 18*s, '#6f8fa8', '#55738a', '#8aa8bf', 4*s)
              + f'<path d="M{xx:.0f} {y:.0f} v{-62*s:.0f} h{10*s:.0f} v{62*s:.0f}" fill="#7f9db5" '
                f'stroke="{NET}" stroke-width="{4*s:.1f}"/>')
    r += f'<path d="M{x+8*s:.0f} {y+14*s:.0f} v{44*s:.0f} M{x+n*84*s-20*s:.0f} {y+14*s:.0f} v{44*s:.0f}" ' \
         f'stroke="{NET}" stroke-width="{7*s:.1f}"/>'
    return r

def cay_canh(x, y, s=1.0):
    import math
    r = (f'<path d="M{x-30*s:.0f} {y:.0f} l{8*s:.0f} {-56*s:.0f} h{44*s:.0f} l{8*s:.0f} {56*s:.0f} Z" '
         f'fill="#c87a52" stroke="{NET}" stroke-width="{5*s:.1f}" stroke-linejoin="round"/>')
    for i, (a, l) in enumerate(((-62, 92), (-30, 120), (0, 136), (30, 118), (62, 90))):
        rad = math.radians(a - 90)
        ex, ey = x + l*s*math.cos(rad), y - 56*s + l*s*math.sin(rad)
        r += (f'<path d="M{x:.0f} {y-54*s:.0f} C{x + l*.3*s*math.cos(rad):.0f} '
              f'{y-56*s + l*.55*s*math.sin(rad):.0f}, {ex - 14*s:.0f} {ey + 16*s:.0f}, {ex:.0f} {ey:.0f}" '
              f'fill="none" stroke="#3f8560" stroke-width="{13*s:.1f}" stroke-linecap="round"/>')
    return r
