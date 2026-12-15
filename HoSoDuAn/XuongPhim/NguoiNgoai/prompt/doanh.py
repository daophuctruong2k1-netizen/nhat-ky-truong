import sys, os
from PIL import Image
import numpy as np

def do(p):
    im = Image.open(p).convert('RGB')
    w,h = im.size
    a = np.asarray(im).astype(np.float64)
    R,G,B = a[:,:,0].mean(), a[:,:,1].mean(), a[:,:,2].mean()
    Y = 0.299*a[:,:,0] + 0.587*a[:,:,1] + 0.114*a[:,:,2]
    hsv = np.asarray(im.convert('HSV')).astype(np.float64)
    sat = hsv[:,:,1].mean()
    hi = (Y>200).mean()*100
    lo = (Y<40).mean()*100
    return dict(file=os.path.basename(p), w=w, h=h, bright=Y.mean(), sat=sat,
                hi=hi, lo=lo, rb=R/B)

print(f"{'file':<28}{'size':<12}{'bright':>8}{'sat':>7}{'%>200':>8}{'%<40':>7}{'R/B':>7}  verdict")
for p in sys.argv[1:]:
    d = do(p)
    bad = []
    if d['w']<941 or d['h']<1670: bad.append('size')
    if not (119 <= d['bright'] <= 130): bad.append('bright')
    if d['sat']>70: bad.append('sat')
    if d['hi']<12: bad.append('%>200')
    if d['lo']>10: bad.append('%<40')
    if d['rb']>1.3: bad.append('R/B')
    v = 'DAT' if not bad else 'TRUOT: '+','.join(bad)
    print(f"{d['file']:<28}{str(d['w'])+'x'+str(d['h']):<12}{d['bright']:>8.1f}{d['sat']:>7.1f}{d['hi']:>8.1f}{d['lo']:>7.1f}{d['rb']:>7.2f}  {v}")
