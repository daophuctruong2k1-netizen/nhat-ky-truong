# -*- coding: utf-8 -*-
"""Bang 24 anh Tap 4: kich thuoc, do sang, R-B (do am), moc gio."""
import io, os
import numpy as np
from PIL import Image

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anh', 'tap4')
MOC = {}
for k in ['K01', 'K05', 'K06', 'K07', 'K08', 'K09']:
    MOC[k] = 'SANG SOM SUONG'
for k in ['K10', 'K11', 'K12', 'K13', 'K14', 'K15', 'K17', 'K21']:
    MOC[k] = 'TRUA GAT'
for k in ['K16', 'K18', 'K19', 'K20', 'K22', 'K23']:
    MOC[k] = 'CHIEU VANG'
for k in ['K02', 'K03', 'K04', 'K24']:
    MOC[k] = 'DEN 1 NGUON / CHANG VANG (co y de toi)'

rows = ['%-5s %-11s %7s %7s  %s' % ('ANH', 'KICH THUOC', 'DO SANG', 'R-B', 'MOC GIO')]
for n in range(1, 25):
    k = 'K%02d' % n
    im = Image.open(os.path.join(D, k + '.png')).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    g = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    rows.append('%-5s %-11s %7.1f %+7.1f  %s'
                % (k, '%dx%d' % im.size, g.mean(), a[..., 0].mean() - a[..., 2].mean(), MOC[k]))
io.open(os.path.join(D, '_bang_tap4.txt'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
