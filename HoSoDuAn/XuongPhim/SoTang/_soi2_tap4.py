# -*- coding: utf-8 -*-
"""Do bo cuc 24 anh Tap 4, co chi dinh toa do chu the that cho tung canh (--nv).
Canh can do vat khong co nhan vat -> do khong chi dinh, phan 'nhan vat' chi la tham khao."""
import io, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'anh', 'tap4')
SK = r'C:\Users\Admin\.claude\skills\bo-cuc-khung-hinh\do_bo_cuc.py'

# toa do mat nhan vat, quy ve khung chuan 1080x1920 (anh that 1530x2720)
NV = {}
for line in io.open(os.path.join(HERE, '_nv_tap4.txt'), encoding='utf-8'):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    k, xy = line.split('=')
    NV[k.strip()] = xy.strip()

buf = []
for n in range(1, 25):
    k = 'K%02d' % n
    f = os.path.join(D, k + '.png')
    cmd = [sys.executable, SK, f]
    if k in NV:
        cmd += ['--nv', NV[k]]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    buf.append(r.stdout + r.stderr)
io.open(os.path.join(D, '_dobocuc_tap4.txt'), 'w', encoding='utf-8').write(''.join(buf))
