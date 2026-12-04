# -*- coding: utf-8 -*-
"""Render 5 buoc dung ANH CHUP THAT (Notepad/ChatGPT/Gemini/CapCut/TikTok), co con tro chuot di chuyen + bam."""
import sys, os, shutil
sys.stdout.reconfigure(encoding="utf-8")
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BD = 'C:/Windows/Fonts/arialbd.ttf'
REG = 'C:/Windows/Fonts/arial.ttf'

NEN_TOI = (42, 28, 24)
NEN_NHAT = (58, 38, 32)
VANG = (247, 227, 168)
DO = (196, 64, 42)
TRANG = (255, 255, 255)
DEN = (20, 12, 10)
XANH_OK = (90, 170, 110)

OUT = os.path.dirname(os.path.abspath(__file__))
ANH_THAT = os.path.join(OUT, "anh_that")
FPS = 24
ANIM_S = 1.8
ANIM_F = int(ANIM_S * FPS)
D = 8.6
HOLD_S = D - ANIM_S

BAND_T, BAND_B = 320, 1100
BAND_H = BAND_B - BAND_T

def ve_chu(d, t, f, cx, y, fill, stroke, sw):
    w = d.textlength(t, font=f)
    d.text((cx - w/2, y), t, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)

def vua(d, t, co_max, le):
    s = co_max
    while s > 28 and d.textlength(t, font=ImageFont.truetype(BD, s)) > W - 2*le:
        s -= 2
    return ImageFont.truetype(BD, s)

def nen_goc(buoc, tieu_de, mota, so_thu_tu):
    im = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        a = y / H
        c = tuple(int(NEN_TOI[i] + (NEN_NHAT[i]-NEN_TOI[i])*a) for i in range(3))
        d.line([(0,y),(W,y)], fill=c)

    f_buoc = ImageFont.truetype(BD, 54)
    tw = d.textlength(buoc, font=f_buoc)
    by = 160
    d.rounded_rectangle([(W-tw)/2-50, by-18, (W+tw)/2+50, by+f_buoc.size+22], radius=36, fill=DO)
    ve_chu(d, buoc, f_buoc, W/2, by, VANG, DO, 0)

    f_tit = vua(d, tieu_de, 92, 70)
    ve_chu(d, tieu_de, f_tit, W/2, H*0.62, VANG, DEN, 6)

    f_mo = ImageFont.truetype(REG, 46)
    for j, dong in enumerate(mota.split("\n")):
        ve_chu(d, dong, f_mo, W/2, H*0.70 + j*62, TRANG, DEN, 4)

    f_so = ImageFont.truetype(BD, 340)
    mau_mo = tuple(min(255, c + 22) for c in NEN_NHAT)
    d.text((W-240, H-300), str(so_thu_tu), font=f_so, fill=mau_mo, stroke_width=0)
    return im

def dat_anh_that(nen, duong_dan_anh):
    anh = Image.open(duong_dan_anh).convert('RGB')
    ow, oh = anh.size
    scale = min(W/ow, BAND_H/oh)
    nw, nh = int(ow*scale), int(oh*scale)
    anh = anh.resize((nw, nh), Image.LANCZOS)
    px = (W - nw)//2
    py = BAND_T + (BAND_H - nh)//2
    d = ImageDraw.Draw(nen)
    vien = 6
    d.rectangle([px-vien, py-vien, px+nw+vien, py+nh+vien], outline=(120,90,70), width=vien)
    nen.paste(anh, (px, py))
    return px, py, scale

def ve_con_tro(im_rgba, pos, bam=False):
    cx, cy = pos
    d = ImageDraw.Draw(im_rgba)
    pts = [(cx, cy), (cx, cy+34), (cx+9, cy+26), (cx+15, cy+40),
           (cx+22, cy+37), (cx+16, cy+23), (cx+26, cy+22)]
    d.polygon(pts, fill=TRANG, outline=DEN)
    if bam:
        d.line(pts, fill=DEN, width=3, joint="curve")

def ve_highlight(im_rgba, pos, r=46, alpha=90):
    d = ImageDraw.Draw(im_rgba, 'RGBA')
    d.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], outline=(255,255,255,alpha), width=5)

def ve_ripple(im_rgba, pos, tien_do):
    d = ImageDraw.Draw(im_rgba, 'RGBA')
    r = 20 + tien_do*70
    alpha = int(180 * (1 - tien_do))
    d.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], outline=(255,255,255,alpha), width=6)

def ease_out(t):
    return 1 - (1 - t) ** 3

# (buoc, tieu_de, mota, file_anh, diem_bam_trong_anh_goc)
BUOC = [
    ("BƯỚC 1", "VIẾT Ý TƯỞNG", "Chỉ cần một câu chuyện ngắn,\ncó cảm xúc là đủ", "notepad.jpg", (208, 56)),
    ("BƯỚC 2", "TẠO NHÂN VẬT", "Dùng ChatGPT vẽ ảnh nhân vật\ntheo đúng ý mình", "chatgpt.jpg", (700, 444)),
    ("BƯỚC 3", "BIẾN ẢNH THÀNH VIDEO", "Gemini AI cho nhân vật\ncử động và nói chuyện", "gemini.jpg", (710, 389)),
    ("BƯỚC 4", "GHÉP LẠI", "Nối các đoạn, thêm chuyển cảnh\ncho mượt mà", "capcut.jpg", (1452, 22)),
    ("BƯỚC 5", "ĐĂNG LÊN", "Chia sẻ bộ phim của bạn\nvới cả thế giới", "tiktok_login.jpg", (783, 225)),
]

click_frame = ANIM_F - 1
press_frames = set(range(click_frame, click_frame+5))

for idx, (buoc, tieu_de, mota, file_anh, diem) in enumerate(BUOC, start=1):
    folder = os.path.join(OUT, f"frames{idx}")
    if os.path.exists(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)

    nen = nen_goc(buoc, tieu_de, mota, idx)
    px, py, scale = dat_anh_that(nen, os.path.join(ANH_THAT, file_anh))
    click_x = px + diem[0]*scale
    click_y = py + diem[1]*scale
    cursor_start = (min(W-40, click_x + 260), min(H-60, click_y + 300))

    for f in range(ANIM_F):
        frame = nen.copy()
        t = f / (ANIM_F - 1)
        t_e = ease_out(min(t, 1.0))
        cx = cursor_start[0] + (click_x - cursor_start[0]) * t_e
        cy = cursor_start[1] + (click_y - cursor_start[1]) * t_e

        da_bam = f >= click_frame
        if da_bam:
            ve_highlight(frame, (click_x, click_y))
            d = ImageDraw.Draw(frame)
            d.ellipse([click_x+14, click_y-46, click_x+74, click_y+14], fill=XANH_OK)
            d.line([(click_x+26, click_y-14),(click_x+40, click_y),(click_x+62, click_y-28)],
                   fill=TRANG, width=6, joint="curve")

        if f >= click_frame and f < click_frame + 10:
            ve_ripple(frame, (click_x, click_y), (f - click_frame) / 10)

        ve_con_tro(frame, (cx, cy), bam=(f in press_frames))
        frame.save(os.path.join(folder, f"f{f:03d}.png"))

    hold = nen.copy()
    ve_highlight(hold, (click_x, click_y))
    d = ImageDraw.Draw(hold)
    d.ellipse([click_x+14, click_y-46, click_x+74, click_y+14], fill=XANH_OK)
    d.line([(click_x+26, click_y-14),(click_x+40, click_y),(click_x+62, click_y-28)],
           fill=TRANG, width=6, joint="curve")
    ve_con_tro(hold, (click_x, click_y))
    hold.save(os.path.join(OUT, f"hold{idx}.png"))

    print(f"Da xong buoc {idx}: {ANIM_F} frame + hold (anh {file_anh})")

print("XONG TAT CA")
