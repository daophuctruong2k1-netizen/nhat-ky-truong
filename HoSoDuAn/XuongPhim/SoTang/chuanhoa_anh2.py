# -*- coding: utf-8 -*-
"""Chuan hoa anh K Tap 4 - ban co tham so, de giu khac biet GIO TRONG NGAY.

  python chuanhoa_anh2.py <vao> <ra> <do_sang_dich> <tran_R/B>

- do_sang_dich: canh trua/sang 138.5, canh chang vang / den mot nguon 118-128.
- tran R/B    : canh lanh 1.05, canh trua 1.26, canh chieu vang 1.60 (chi HA do am
                khi vuot tran, khong bao gio tu them am).
Cat ve 9:16 -> 1530x2720, lifted blacks, ha bao hoa ve <= 67.
"""
import sys
import numpy as np
from PIL import Image

TARGET_SAT = 67.0
W, H = 1530, 2720


def lum(a):
    return 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]


def hsv_sat(a):
    mx = a.max(axis=2); mn = a.min(axis=2)
    return (np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0.0)).mean() * 255


def pipeline(base, k, dich):
    g = lum(base)[..., None]
    a = np.clip(g + (base - g) * k, 0, 1)
    a = 8 / 255.0 + a * (1 - 8 / 255.0)
    lo, hi = 0.3, 3.0
    for _ in range(35):
        gm = (lo + hi) / 2
        if lum(np.power(a, gm)).mean() * 255 > dich:
            lo = gm
        else:
            hi = gm
    return np.power(a, (lo + hi) / 2)


def do(path, out, dich, tran_rb, san_rb=None):
    im = Image.open(path).convert('RGB')
    w, h = im.size
    want = 9 / 16
    if w / h > want:
        nw = int(round(h * want)); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    elif w / h < want:
        nh = int(round(w / want)); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize((W, H), Image.LANCZOS)
    base = np.asarray(im).astype(np.float32) / 255.0

    rb = base[..., 0].mean() / max(base[..., 2].mean(), 1e-6)
    if rb > tran_rb:
        base[..., 2] = np.clip(base[..., 2] * (rb / tran_rb), 0, 1)
    elif san_rb is not None and rb < san_rb:
        base[..., 2] = np.clip(base[..., 2] * (rb / san_rb), 0, 1)

    a = pipeline(base, 1.0, dich)
    if hsv_sat(a) > TARGET_SAT:
        lo, hi = 0.15, 1.0
        for _ in range(18):
            k = (lo + hi) / 2
            if hsv_sat(pipeline(base, k, dich)) > TARGET_SAT:
                hi = k
            else:
                lo = k
        a = pipeline(base, (lo + hi) / 2, dich)

    out_im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))
    out_im.save(out)
    b = np.asarray(out_im).astype(np.float32)
    gg = lum(b)
    print('%-28s %dx%d sang=%6.1f  R-B=%+5.1f  R/B=%4.2f' %
          (out.replace('\\', '/').split('/')[-1], W, H, gg.mean(),
           b[..., 0].mean() - b[..., 2].mean(),
           b[..., 0].mean() / max(b[..., 2].mean(), 1)))


if __name__ == '__main__':
    do(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]),
       float(sys.argv[5]) if len(sys.argv) > 5 else None)
