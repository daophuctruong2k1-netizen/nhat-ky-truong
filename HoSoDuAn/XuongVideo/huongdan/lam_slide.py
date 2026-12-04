# -*- coding: utf-8 -*-
"""5 slide huong dan lam phim AI don gian, phong cach don gian/so do (khong dung anh phim that)."""
import sys, os
sys.stdout.reconfigure(encoding="utf-8")
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BD = 'C:/Windows/Fonts/arialbd.ttf'
REG = 'C:/Windows/Fonts/arial.ttf'

NEN_TOI = (42, 28, 24)      # nau do tham, nen chinh
NEN_NHAT = (58, 38, 32)
VANG = (247, 227, 168)
DO = (196, 64, 42)
TRANG = (255, 255, 255)
DEN = (20, 12, 10)

OUT = os.path.dirname(os.path.abspath(__file__))

def ve_chu(d, t, f, cx, y, fill, stroke, sw):
    w = d.textlength(t, font=f)
    d.text((cx - w/2, y), t, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)

def nen_gradient(im, tren, duoi):
    d = ImageDraw.Draw(im)
    for y in range(H):
        a = y / H
        c = tuple(int(tren[i] + (duoi[i]-tren[i])*a) for i in range(3))
        d.line([(0,y),(W,y)], fill=c)

def icon_bongden(d, cx, cy, s):
    # Y tuong: bong den
    r = s*0.55
    d.ellipse([cx-r, cy-r*1.2, cx+r, cy+r*0.8], outline=VANG, width=10)
    d.rectangle([cx-r*0.35, cy+r*0.55, cx+r*0.35, cy+r*1.0], outline=VANG, width=10)
    d.line([(cx-r*0.3, cy+r*1.05),(cx+r*0.3, cy+r*1.05)], fill=VANG, width=10)
    for ang in (-50,-20,20,50):
        import math
        rad = math.radians(ang-90)
        x1 = cx + math.cos(rad)*r*1.35; y1 = cy + math.sin(rad)*r*1.35
        x2 = cx + math.cos(rad)*r*1.7;  y2 = cy + math.sin(rad)*r*1.7
        d.line([(x1,y1),(x2,y2)], fill=VANG, width=8)

def icon_nhanvat(d, cx, cy, s):
    # Nhan vat AI: mat tron + ngoi sao lap lanh (dai dien ChatGPT tao anh)
    r = s*0.5
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=VANG, width=10)
    d.ellipse([cx-r*0.32, cy-r*0.12, cx-r*0.08, cy+r*0.12], fill=VANG)
    d.ellipse([cx+r*0.08, cy-r*0.12, cx+r*0.32, cy+r*0.12], fill=VANG)
    d.arc([cx-r*0.4, cy, cx+r*0.4, cy+r*0.55], start=20, end=160, fill=VANG, width=10)
    # ngoi sao nho goc tren phai
    sx, sy, sr = cx+r*0.95, cy-r*0.95, s*0.22
    pts = []
    import math
    for i in range(8):
        ang = math.radians(i*45)
        rr = sr if i%2==0 else sr*0.4
        pts.append((sx+math.cos(ang)*rr, sy+math.sin(ang)*rr))
    d.polygon(pts, fill=DO)

def icon_video(d, cx, cy, s):
    r = s*0.55
    d.rounded_rectangle([cx-r, cy-r*0.7, cx+r, cy+r*0.7], radius=24, outline=VANG, width=10)
    tri = [(cx-r*0.28, cy-r*0.38), (cx-r*0.28, cy+r*0.38), (cx+r*0.42, cy)]
    d.polygon(tri, fill=VANG)

def icon_ghep(d, cx, cy, s):
    # Film strip
    r = s*0.55
    d.rounded_rectangle([cx-r*0.55, cy-r, cx+r*0.55, cy+r], radius=16, outline=VANG, width=10)
    for i in range(-3,4):
        yy = cy + i*r*0.26
        d.rectangle([cx-r*0.4, yy-r*0.07, cx+r*0.4, yy+r*0.07], fill=VANG)

def icon_dang(d, cx, cy, s):
    # Dien thoai + mui ten len
    r = s*0.55
    d.rounded_rectangle([cx-r*0.42, cy-r*0.95, cx+r*0.42, cy+r*0.95], radius=28, outline=VANG, width=10)
    d.ellipse([cx-r*0.07, cy+r*0.65, cx+r*0.07, cy+r*0.8], fill=VANG)
    ax, ay = cx, cy-r*0.15
    d.line([(ax, ay+r*0.55), (ax, ay-r*0.35)], fill=DO, width=12)
    d.polygon([(ax-r*0.25, ay), (ax+r*0.25, ay), (ax, ay-r*0.5)], fill=DO)

SLIDES = [
    ("BƯỚC 1", "VIẾT Ý TƯỞNG", "Chỉ cần một câu chuyện ngắn,\ncó cảm xúc là đủ", icon_bongden),
    ("BƯỚC 2", "TẠO NHÂN VẬT", "Dùng ChatGPT vẽ ảnh nhân vật\ntheo đúng ý mình", icon_nhanvat),
    ("BƯỚC 3", "BIẾN ẢNH THÀNH VIDEO", "Gemini AI cho nhân vật\ncử động và nói chuyện", icon_video),
    ("BƯỚC 4", "GHÉP LẠI", "Nối các đoạn, thêm chuyển cảnh\ncho mượt mà", icon_ghep),
    ("BƯỚC 5", "ĐĂNG LÊN", "Chia sẻ bộ phim của bạn\nvới cả thế giới", icon_dang),
]

def vua(d, t, co_max, le):
    s = co_max
    while s > 30 and d.textlength(t, font=ImageFont.truetype(BD, s)) > W - 2*le:
        s -= 2
    return ImageFont.truetype(BD, s)

for i, (buoc, tieu_de, mota, icon_fn) in enumerate(SLIDES, start=1):
    im = Image.new('RGB', (W, H))
    nen_gradient(im, NEN_TOI, NEN_NHAT)
    d = ImageDraw.Draw(im)

    # nhan BUOC x o tren, huy hieu do bo tron
    f_buoc = ImageFont.truetype(BD, 54)
    tw = d.textlength(buoc, font=f_buoc)
    by = 160
    d.rounded_rectangle([(W-tw)/2-50, by-18, (W+tw)/2+50, by+f_buoc.size+22], radius=36, fill=DO)
    ve_chu(d, buoc, f_buoc, W/2, by, VANG, DO, 0)

    # icon giua khung
    icon_fn(d, W/2, H*0.42, 320)

    # tieu de lon
    f_tit = vua(d, tieu_de, 92, 70)
    ve_chu(d, tieu_de, f_tit, W/2, H*0.62, VANG, DEN, 6)

    # mo ta 2 dong
    f_mo = ImageFont.truetype(REG, 46)
    for j, dong in enumerate(mota.split("\n")):
        ve_chu(d, dong, f_mo, W/2, H*0.70 + j*62, TRANG, DEN, 4)

    # so thu tu lon mo nen goc duoi, mau gan nen de tinh te
    f_so = ImageFont.truetype(BD, 340)
    mau_mo = tuple(min(255, c + 22) for c in NEN_NHAT)
    d.text((W-240, H-300), str(i), font=f_so, fill=mau_mo, stroke_width=0)

    ra = os.path.join(OUT, f"slide{i}.png")
    im.save(ra)
    print("Da luu", ra)
