# -*- coding: utf-8 -*-
"""Do toa do MAT that tren anh da chuan hoa (1530x2720) va quy ve he 1080x1920.

Tim mang DA NGUOI lon nhat o nua tren khung (loc theo mau da hoat hinh),
lay trong tam mang do roi nhich len 1/5 chieu cao mang = ngang tam mat.

  python do_mat.py anh/tap5/K02.png ...
"""
import os
import sys

import numpy as np
from PIL import Image


def skin(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx = a.max(axis=2)
    mn = a.min(axis=2)
    return ((r > 95) & (g > 50) & (b > 35) & (mx - mn > 15) &
            (r > g + 12) & (g > b - 5) & (r < 252))


def main():
    for f in sys.argv[1:]:
        im = Image.open(f).convert('RGB')
        W, H = im.size
        a = np.asarray(im).astype(np.int32)
        m = skin(a)
        m[int(H * 0.62):] = False          # chi xet nua tren khung
        if m.sum() < 500:
            print('%-4s khong tim thay mang da' % os.path.basename(f)[:3])
            continue
        # gom theo hang/cot bang cach lay vung dac nhat
        colsum = m.sum(axis=0).astype(float)
        rowsum = m.sum(axis=1).astype(float)
        k = 61
        ker = np.ones(k) / k
        cs = np.convolve(colsum, ker, mode='same')
        rs = np.convolve(rowsum, ker, mode='same')
        cx = int(np.argmax(cs))
        # vung hang: lay dai lien tuc quanh dinh
        peak = int(np.argmax(rs))
        thr = rs[peak] * 0.45
        top = peak
        while top > 0 and rs[top] > thr:
            top -= 1
        bot = peak
        while bot < H - 1 and rs[bot] > thr:
            bot += 1
        eye = top + int((bot - top) * 0.30)
        x = round(cx * 1080.0 / W)
        y = round(eye * 1920.0 / H)
        print('%-4s %4d %4d   (mang da cao %d px)' %
              (os.path.basename(f)[:3], x, y, bot - top))


if __name__ == '__main__':
    main()
