# -*- coding: utf-8 -*-
"""Dat K01 va K17 canh nhau + phep thu silhouette (to den nhan vat).
Dung de kiem tra cu DAO THE co doc duoc khong."""
import sys, numpy as np
from PIL import Image

def silhouette(path):
    """To den tho: lay vung co do bao hoa/toi khac han nen sang -> dung edge-free
    cach don gian: nguong do sang + do bao hoa de tach nguoi khoi san gach/tuong voi."""
    im = Image.open(path).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    r, g, b = a[...,0], a[...,1], a[...,2]
    lum = 0.299*r+0.587*g+0.114*b
    mx = a.max(axis=2); mn = a.min(axis=2)
    sat = np.where(mx>0, (mx-mn)/np.maximum(mx,1e-6), 0)
    # nguoi = vung toi (quan ao navy, toc den, bong trong cua) HOAC vung sang nhung
    # it bao hoa nam tren nen gach do (ao kem) -> dung ket hop
    dark = lum < 110
    blueish = (b > r + 8) & (lum < 170)
    out = np.where(dark | blueish, 0, 255).astype(np.uint8)
    return Image.fromarray(out)

def main(k01, k17, out):
    w, h = 420, 747
    tiles = [Image.open(k01).convert('RGB').resize((w,h), Image.LANCZOS),
             Image.open(k17).convert('RGB').resize((w,h), Image.LANCZOS),
             silhouette(k01).convert('RGB').resize((w,h), Image.LANCZOS),
             silhouette(k17).convert('RGB').resize((w,h), Image.LANCZOS)]
    sheet = Image.new('RGB', (w*2+12, h*2+12), (235,235,235))
    pos = [(0,0),(w+12,0),(0,h+12),(w+12,h+12)]
    for t,p in zip(tiles,pos): sheet.paste(t,p)
    sheet.save(out); print(out, sheet.size)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
