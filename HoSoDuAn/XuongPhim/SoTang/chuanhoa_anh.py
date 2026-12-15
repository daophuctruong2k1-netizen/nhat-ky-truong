# -*- coding: utf-8 -*-
"""Chuan hoa anh K cua phim SoTang cho khop 12 anh da duyet.
Cat ve 9:16 -> 1530x2720, can bang trang, ha bao hoa, lifted blacks,
gamma dua do sang trung binh ve ~138.5. Do bao hoa duoc do TREN ANH CUOI."""
import sys, numpy as np
from PIL import Image

TARGET_SANG = 138.5
TARGET_SAT  = 67.0   # HSV S trung binh tren anh cuoi
TARGET_RB   = 1.26
W, H = 1530, 2720

def lum(a):
    return 0.299*a[...,0]+0.587*a[...,1]+0.114*a[...,2]

def hsv_sat(a):           # a float 0..1 -> HSV S trung binh thang 0..255
    mx = a.max(axis=2); mn = a.min(axis=2)
    return (np.where(mx > 0, (mx-mn)/np.maximum(mx, 1e-6), 0.0)).mean()*255

def pipeline(base, k):
    """desat he so k -> lifted blacks -> gamma dat do sang dich"""
    g = lum(base)[...,None]
    a = np.clip(g + (base-g)*k, 0, 1)
    a = 8/255.0 + a*(1-8/255.0)
    lo, hi = 0.3, 3.0
    for _ in range(35):
        gm = (lo+hi)/2
        if lum(np.power(a, gm)).mean()*255 > TARGET_SANG: lo = gm
        else: hi = gm
    return np.power(a, (lo+hi)/2)

def do(path, out):
    im = Image.open(path).convert('RGB')
    w, h = im.size
    want = 9/16
    if w/h > want:
        nw = int(round(h*want)); im = im.crop(((w-nw)//2, 0, (w-nw)//2+nw, h))
    elif w/h < want:
        nh = int(round(w/want)); im = im.crop((0, (h-nh)//2, w, (h-nh)//2+nh))
    im = im.resize((W, H), Image.LANCZOS)
    base = np.asarray(im).astype(np.float32)/255.0

    rb = base[...,0].mean()/max(base[...,2].mean(), 1e-6)
    if rb > TARGET_RB:
        base[...,2] = np.clip(base[...,2]*(rb/TARGET_RB), 0, 1)

    a = pipeline(base, 1.0)
    if hsv_sat(a) > TARGET_SAT:
        lo, hi = 0.15, 1.0
        for _ in range(18):
            k = (lo+hi)/2
            if hsv_sat(pipeline(base, k)) > TARGET_SAT: hi = k
            else: lo = k
        a = pipeline(base, (lo+hi)/2)

    out_im = Image.fromarray(np.clip(a*255, 0, 255).astype(np.uint8))
    out_im.save(out)
    b = np.asarray(out_im).astype(np.float32)
    gg = 0.299*b[...,0]+0.587*b[...,1]+0.114*b[...,2]
    hsv = np.asarray(out_im.convert('HSV')).astype(np.float32)
    print(f"{out.split('/')[-1]:10s} {W}x{H}  sang={gg.mean():6.1f} sat={hsv[:,:,1].mean():5.1f} "
          f">200={100*(gg>200).mean():5.1f}% <40={100*(gg<40).mean():5.1f}% "
          f"R/B={b[...,0].mean()/max(b[...,2].mean(),1):4.2f}")

if __name__ == '__main__':
    do(sys.argv[1], sys.argv[2])
