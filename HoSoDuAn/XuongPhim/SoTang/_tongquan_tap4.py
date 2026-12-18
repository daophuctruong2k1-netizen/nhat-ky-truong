# -*- coding: utf-8 -*-
"""Xep 24 anh Tap 4 thanh mot tam tong quan 6x4 + bang kich thuoc/do sang."""
import io, os
import numpy as np
from PIL import Image, ImageDraw

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anh', 'tap4')
W, H = 255, 453
COLS, ROWS = 6, 4

sheet = Image.new('RGB', (W * COLS, H * ROWS), (20, 20, 20))
d = ImageDraw.Draw(sheet)
rows = []
for n in range(24):
    k = 'K%02d' % (n + 1)
    p = os.path.join(D, k + '.png')
    im = Image.open(p).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    g = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    rows.append('%s  %dx%d  sang=%.1f' % (k, im.size[0], im.size[1], g.mean()))
    sheet.paste(im.resize((W, H)), ((n % COLS) * W, (n // COLS) * H))
    d.text(((n % COLS) * W + 6, (n // COLS) * H + 6), k, fill=(255, 255, 0))
out = os.path.join(D, '_TongQuan_Tap4.png')
sheet.save(out)
io.open(os.path.join(D, '_bang_tap4.txt'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n' + out + '\n')
