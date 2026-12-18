# -*- coding: utf-8 -*-
"""Chay do_bo_cuc.py cho 24 anh Tap 4, ghi ket qua ra file utf-8."""
import io, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, 'anh', 'tap4')
SK = r'C:\Users\Admin\.claude\skills\bo-cuc-khung-hinh\do_bo_cuc.py'
files = [os.path.join(D, 'K%02d.png' % n) for n in range(1, 25)]
r = subprocess.run([sys.executable, SK] + files, capture_output=True, text=True,
                   encoding='utf-8', errors='replace')
io.open(os.path.join(D, '_dobocuc_tap4.txt'), 'w', encoding='utf-8').write(r.stdout + '\n' + r.stderr)
