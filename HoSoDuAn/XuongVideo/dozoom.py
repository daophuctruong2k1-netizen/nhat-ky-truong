# dozoom.py <first.png> <last.png> <cx> <cy> <cw> <ch>
# Phong to khung DAU quanh tam khung hinh, roi so voi khung CUOI tren mot o chi co NEN.
# In ra muc may day vao (%). 0.0% = khong troi.
import sys
from PIL import Image, ImageChops, ImageStat
a = Image.open(sys.argv[1]).convert('L')
b = Image.open(sys.argv[2]).convert('L')
x, y, w, h = map(int, sys.argv[3:7])
W, H = a.size
box = (x, y, x+w, y+h)
out = []
for i in range(0, 251):
    s = 1 + i/1000.0
    nw, nh = int(W*s), int(H*s)
    aa = a.resize((nw, nh), Image.LANCZOS)
    ox, oy = (nw-W)//2, (nh-H)//2
    aa = aa.crop((ox, oy, ox+W, oy+H))
    d = ImageChops.difference(aa.crop(box), b.crop(box))
    out.append((ImageStat.Stat(d).mean[0], s))
out.sort()
print("day vao %.1f%%   (sai lech %.2f ; o muc 0%% sai lech %.2f)" %
      ((out[0][1]-1)*100, out[0][0], [v for v, s in out if abs(s-1) < 1e-9][0]))
