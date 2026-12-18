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
# Chan nhan vat nen nam o dau khung hinh (phan tram tu tren xuong).
# Dat chan truoc, co nguoi la HE QUA cua phoi canh — dung nhu may quay that.
CHO_CHAN = {
    'toan_cao':   0.84,   # nhin tu cao: nguoi o lung khung, thay ca vung
    'toan':       0.82,
    'trung':      0.84,
    'can':        0.90,   # cao trao: nguoi gan, chan sat day khung
    'thap':       0.82,   # nhin nguoc len
    'tren_xuong': 0.86,   # nhin tu tren xuong: nguoi be nho giua khung
    'ben_hong':   0.80,
    'xa_mo':      0.78,
}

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
    muon_y = CHO_CHAN.get(ten, 0.74) * H
    # Di tren MAT DAT doc huong may quay nhin, tim cho ma chan roi dung muon_y.
    d = [nhin[0] - tu[0], nhin[1] - tu[1], 0.0]
    n = math.sqrt(d[0]**2 + d[1]**2) or 1.0
    f = [d[0]/n, d[1]/n, 0.0]
    lo, hi, diem = 0.8, 240.0, None
    for _ in range(60):                       # do nhi phan: xa dan thi chan cao dan
        gi = (lo + hi) / 2
        p = (tu[0] + f[0]*gi, tu[1] + f[1]*gi, 0.0)
        c = _chieu(p, tu, nhin, ong)
        if c is None:
            lo = gi; continue
        diem = p
        if c[1] > muon_y:                     # chan dang qua thap -> lui ra xa
            lo = gi
        else:
            hi = gi
    if diem is None:
        return None
    z = math.sqrt((diem[0]-tu[0])**2 + (diem[1]-tu[1])**2)
    chan = _chieu(diem, tu, nhin, ong)
    dau  = _chieu((diem[0], diem[1], NGUOI_CAO), tu, nhin, ong)
    if not chan or not dau:
        return None
    cao_px = abs(chan[1] - dau[1])
    return dict(chan=round(chan[1]), cao=round(cao_px),
                tam=round(chan[0]), xa=round(z, 2), viec=viec)

if __name__ == '__main__':
    ra = {}
    print(f'{"goc":12s} {"chan(px)":>9s} {"cao nguoi":>10s} {"tam x":>7s} {"cach may":>8s}  nhan xet')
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
        print(f'{g:12s} {d["chan"]:9d} {d["cao"]:10d} {d["tam"]:7d} {d["xa"]:6.1f}  '
              + ('  '.join(nx) if nx else 'dat'))
    json.dump(ra, io.open(os.path.join(D, 'cho_dung.json'), 'w'), indent=1)
    print('\n-> da ghi cho_dung.json')
