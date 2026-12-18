# -*- coding: utf-8 -*-
"""Dem so vach phan trang tren mot dai ngang cua anh."""
import sys, io
import numpy as np
from PIL import Image

def dem(path, y0, y1, x0, x1, out=None):
    im = np.asarray(Image.open(path).convert('L')).astype(float)
    band = im[y0:y1, x0:x1]
    col = band.mean(axis=0)
    th = (col.min() + col.max()) / 2.0
    m = col > th
    runs, prev, w, widths = 0, False, 0, []
    for v in m:
        if v and not prev:
            runs += 1; w = 1
        elif v:
            w += 1
        elif prev:
            widths.append(w)
        prev = v
    if prev: widths.append(w)
    big = [x for x in widths if x >= 5]
    s = 'so vach (rong>=5px) = %d | tat ca = %s\n' % (len(big), widths)
    if out: io.open(out, 'a', encoding='utf-8').write(s)
    return len(big), s

if __name__ == '__main__':
    p = sys.argv[1]
    y0, y1, x0, x1 = [int(v) for v in sys.argv[2:6]]
    n, s = dem(p, y0, y1, x0, x1)
    io.open('_cnt.txt', 'w', encoding='utf-8').write(s)
