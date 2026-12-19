# -*- coding: utf-8 -*-
"""Luu anh dang nam trong clipboard Windows ra file PNG.

  python luu_clip.py <duong_dan_ra.png>
"""
import sys
from PIL import ImageGrab

out = sys.argv[1]
im = ImageGrab.grabclipboard()
if im is None or isinstance(im, list):
    print('KHONG CO ANH TRONG CLIPBOARD')
    sys.exit(1)
im = im.convert('RGB')
im.save(out)
print('DA LUU %s %dx%d' % (out, im.size[0], im.size[1]))
