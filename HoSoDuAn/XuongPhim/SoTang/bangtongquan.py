# -*- coding: utf-8 -*-
import sys, os
from PIL import Image
out = sys.argv[1]; files = sys.argv[2:]
tw, th = 255, 453
cols = 4; rows = (len(files)+cols-1)//cols
sheet = Image.new('RGB', (tw*cols, th*rows), (255,255,255))
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB').resize((tw, th), Image.LANCZOS)
    sheet.paste(im, ((i%cols)*tw, (i//cols)*th))
sheet.save(out)
print(out, sheet.size)
