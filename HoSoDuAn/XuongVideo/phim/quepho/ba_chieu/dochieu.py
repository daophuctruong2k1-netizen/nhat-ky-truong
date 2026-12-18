# -*- coding: utf-8 -*-
"""Tinh xem voi moi goc may, CHAN va DAU nguoi roi vao pixel nao cua khung doc.
Khong can Blender — chi hinh hoc phoi canh. Blender: sensor_fit VERTICAL, 36mm.
"""
import io, json, math, os
D = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, D)
from gocmay import GOC

W, H = 1080, 1920
SEN = 36.0                      # sensor_height, vi sensor_fit = 'VERTICAL'
NGUOI_CAO = 1.70                # met
DUNG_TAI = (0.0, 13.0)          # nhan vat dung quanh (x=0, y=13)

def _chieu(diem, tu, nhin, ong):
    """Tra ve (x_pixel, y_pixel) cua mot diem 3D tren khung anh."""
    d = [nhin[i] - tu[i] for i in range(3)]
    n = math.sqrt(sum(v*v for v in d))
    f = [v/n for v in d]                                  # truc nhin (toi)
    up0 = (0.0, 0.0, 1.0)
    r = [f[1]*up0[2] - f[2]*up0[1],                       # phai = f x up
         f[2]*up0[0] - f[0]*up0[2],
         f[0]*up0[1] - f[1]*up0[0]]
    nr = math.sqrt(sum(v*v for v in r)) or 1.0
    r = [v/nr for v in r]
    u = [r[1]*f[2] - r[2]*f[1],                           # len = phai x f
         r[2]*f[0] - r[0]*f[2],
         r[0]*f[1] - r[1]*f[0]]
    v = [diem[i] - tu[i] for i in range(3)]
    z = sum(v[i]*f[i] for i in range(3))                  # xa may quay bao nhieu
    if z <= 0.01:
        return None
    x = sum(v[i]*r[i] for i in range(3))
    y = sum(v[i]*u[i] for i in range(3))
    # chieu: toa do tren cam bien (mm) -> pixel
    px = W/2 + (x/z) * ong / SEN * H
    py = H/2 - (y/z) * ong / SEN * H
    return (px, py)

def do_mot_goc(ten):
    nhin, tu, ong, khau, net, viec = GOC[ten]
    chan = _chieu((DUNG_TAI[0], DUNG_TAI[1], 0.0), tu, nhin, ong)
    dau  = _chieu((DUNG_TAI[0], DUNG_TAI[1], NGUOI_CAO), tu, nhin, ong)
    if not chan or not dau:
        return None
    cao_px = abs(chan[1] - dau[1])
    return dict(chan=round(chan[1]), cao=round(cao_px),
                tam=round(chan[0]), viec=viec)

if __name__ == '__main__':
    ra = {}
    print(f'{"goc":12s} {"chan(px)":>9s} {"cao nguoi":>10s} {"tam x":>7s}  nhan xet')
    for g in GOC:
        d = do_mot_goc(g)
        if not d:
            print(f'{g:12s}  (khong thay)'); continue
        ra[g] = d
        nx = []
        if not (0 < d['chan'] < H):      nx.append('CHAN NGOAI KHUNG')
        if d['cao'] < 110:               nx.append('nguoi qua nho')
        if d['cao'] > H * 0.75:          nx.append('nguoi qua to')
        if d['chan'] - d['cao'] < 0:     nx.append('DAU BI CAT')
        if d['chan'] > H * 0.92:         nx.append('chan sat day khung')
        print(f'{g:12s} {d["chan"]:9d} {d["cao"]:10d} {d["tam"]:7d}  '
              + ('  '.join(nx) if nx else 'dat'))
    json.dump(ra, io.open(os.path.join(D, 'cho_dung.json'), 'w'), indent=1)
    print('\n-> da ghi cho_dung.json')
