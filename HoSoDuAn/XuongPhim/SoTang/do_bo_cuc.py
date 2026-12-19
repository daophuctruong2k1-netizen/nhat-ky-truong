# -*- coding: utf-8 -*-
"""Do bo cuc + anh sang 24 anh K (khung 1530x2720, quy ve he toa do 1080x1920).

  python do_bo_cuc.py <nv.txt> anh/tap5/K*.png

nv.txt: moi dong  "K02 724 634"  = ma anh, toa do MAT nhan vat chinh (he 1080x1920).
Anh 0 mat thi bo qua dong do.
Do: kich thuoc, do sang TB, R-B, bao hoa TB, ty le mang sang (>200), lech 3 lop.
"""
import io
import os
import sys

import numpy as np
from PIL import Image

W0, H0 = 1080, 1920


def lum(a):
    return 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]


def sat(a):
    mx = a.max(axis=2)
    mn = a.min(axis=2)
    return np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0.0)


def main():
    nv = {}
    args = sys.argv[1:]
    if args and args[0].endswith('.txt'):
        for line in io.open(args[0], encoding='utf-8'):
            p = line.split()
            if len(p) >= 3:
                nv[p[0]] = (int(p[1]), int(p[2]))
        args = args[1:]
    print('%-5s %-11s %6s %6s %6s %6s  %s' %
          ('ma', 'kichthuoc', 'sang', 'R-B', 'bhoa', '%sang', 'ghi chu'))
    loi = 0
    for f in args:
        k = os.path.basename(f)[:3]
        im = Image.open(f).convert('RGB')
        w, h = im.size
        a = np.asarray(im).astype(np.float32)
        g = lum(a)
        s = sat(a / 255.0).mean() * 255
        rb = a[..., 0].mean() - a[..., 2].mean()
        pct = (g > 200).mean() * 100
        note = []
        if w < 1530 or h < 2720:
            note.append('KICH THUOC NHO')
        if abs(w / h - 9 / 16) > 0.005:
            note.append('KHONG PHAI 9:16')
        if s > 70:
            note.append('BAO HOA CAO')
        # lech 3 lop: so bao hoa 1/3 tren (hau canh) voi dai giua (trung canh)
        sa = sat(a / 255.0)
        hau = sa[:int(h * 0.30)].mean()
        trung = sa[int(h * 0.30):int(h * 0.75)].mean()
        if hau >= trung:
            note.append('hau canh KHONG bac hon trung canh')
        if k in nv:
            x, y = nv[k]
            okx = any(abs(x - c) <= 43 for c in (356, 724, 540))
            oky = any(abs(y - c) <= 77 for c in (634, 1286))
            if not okx:
                note.append('mat x=%d lech' % x)
            if not oky:
                note.append('mat y=%d lech' % y)
            if not (60 <= x <= 910 and 190 <= y <= 1430):
                note.append('mat ngoai hop an toan')
        if note:
            loi += 1
        print('%-5s %5dx%-5d %6.1f %+6.1f %6.1f %6.1f  %s' %
              (k, w, h, g.mean(), rb, s, pct, '; '.join(note) if note else 'sach'))
    print('--- %d anh, %d anh co ghi chu ---' % (len(args), loi))


if __name__ == '__main__':
    main()
