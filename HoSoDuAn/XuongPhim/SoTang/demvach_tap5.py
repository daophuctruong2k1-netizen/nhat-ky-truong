# -*- coding: utf-8 -*-
"""Dem vach phan trang tren mat go. python demvach_tap5.py <anh> <y0%> <y1%> [<x0%> <x1%>]"""
import sys
import numpy as np
from PIL import Image

f = sys.argv[1]
y0, y1 = float(sys.argv[2]), float(sys.argv[3])
x0, x1 = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0.0, 1.0)
im = np.asarray(Image.open(f).convert('RGB')).astype(float)
H, W, _ = im.shape
sub = im[int(H * y0):int(H * y1), int(W * x0):int(W * x1)]
g = sub.mean(axis=2)
# vach phan = sang hon han nen go
thr = g.mean() + 1.6 * g.std()
mask = (g > thr)
col = mask.mean(axis=0)
on = col > (col.max() * 0.35)
runs, cur = [], 0
for v in on:
    if v:
        cur += 1
    elif cur:
        runs.append(cur); cur = 0
if cur:
    runs.append(cur)
runs = [r for r in runs if r >= max(2, int(sub.shape[1] * 0.004))]
print('%s  y %.2f-%.2f  => %d vach  (be rong: %s)' % (f.split('/')[-1], y0, y1, len(runs), runs))
