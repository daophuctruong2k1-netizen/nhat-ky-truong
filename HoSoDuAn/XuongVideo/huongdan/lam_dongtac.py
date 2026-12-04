# -*- coding: utf-8 -*-
"""Render 5 buoc, moi buoc co mockup cua so + con tro chuot di chuyen toi bam nut."""
import sys, os, math, shutil
sys.stdout.reconfigure(encoding="utf-8")
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BD = 'C:/Windows/Fonts/arialbd.ttf'
REG = 'C:/Windows/Fonts/arial.ttf'

NEN_TOI = (42, 28, 24)
NEN_NHAT = (58, 38, 32)
CUA_SO = (74, 50, 43)
CUA_SO_VIEN = (100, 70, 60)
VANG = (247, 227, 168)
DO = (196, 64, 42)
TRANG = (255, 255, 255)
DEN = (20, 12, 10)
XANH_OK = (90, 170, 110)

OUT = os.path.dirname(os.path.abspath(__file__))
FPS = 24
ANIM_S = 2.5
ANIM_F = int(ANIM_S * FPS)
D = 12.3
HOLD_S = D - ANIM_S

WIN_L, WIN_R = 130, 950
WIN_T, WIN_B = 320, 1100
BTN_W, BTN_H = 400, 120
BTN_CX, BTN_CY = (WIN_L+WIN_R)//2, WIN_T + 90 + (WIN_B-WIN_T-90)//2
CURSOR_START = (WIN_R + 110, WIN_B + 150)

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

def ve_cua_so(d, nhan_app):
    d.rounded_rectangle([WIN_L, WIN_T, WIN_R, WIN_B], radius=28, fill=CUA_SO, outline=CUA_SO_VIEN, width=4)
    d.rounded_rectangle([WIN_L, WIN_T, WIN_R, WIN_T+90], radius=28, fill=(86, 58, 50))
    d.rectangle([WIN_L, WIN_T+60, WIN_R, WIN_T+90], fill=(86, 58, 50))
    for i, c in enumerate([DO, VANG, (140,110,90)]):
        d.ellipse([WIN_L+40+i*54, WIN_T+32, WIN_L+40+i*54+28, WIN_T+60], fill=c)
    f_app = ImageFont.truetype(BD, 40)
    d.text((WIN_L+220, WIN_T+24), nhan_app, font=f_app, fill=VANG)

def ve_nut(d, nhan_nut, ep=0.0, da_bam=False):
    scale = 1.0 - 0.08*ep
    w, h = BTN_W*scale, BTN_H*scale
    x0, y0 = BTN_CX - w/2, BTN_CY - h/2
    x1, y1 = BTN_CX + w/2, BTN_CY + h/2
    mau = DO if not da_bam else XANH_OK
    d.rounded_rectangle([x0, y0, x1, y1], radius=h/2, fill=mau)
    f = ImageFont.truetype(BD, 46)
    ve_chu(d, nhan_nut, f, BTN_CX, BTN_CY - f.size/2 - 2, VANG, mau, 0)

def ve_con_tro(im_rgba, pos, bam=False):
    cx, cy = pos
    d = ImageDraw.Draw(im_rgba)
    s = 1.0
    pts = [(cx, cy), (cx, cy+34*s), (cx+9*s, cy+26*s), (cx+15*s, cy+40*s),
           (cx+22*s, cy+37*s), (cx+16*s, cy+23*s), (cx+26*s, cy+22*s)]
    d.polygon(pts, fill=TRANG, outline=DEN)
    if bam:
        d.line(pts, fill=DEN, width=3, joint="curve")

def ve_ripple(im_rgba, pos, tien_do):
    # tien_do 0..1, vong tron lan ra mo dan
    d = ImageDraw.Draw(im_rgba, 'RGBA')
    r = 20 + tien_do*70
    alpha = int(180 * (1 - tien_do))
    d.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], outline=(255,255,255,alpha), width=6)

def ease_out(t):
    return 1 - (1 - t) ** 3

BUOC = [
    ("BƯỚC 1", "VIẾT Ý TƯỞNG", "Chỉ cần một câu chuyện ngắn,\ncó cảm xúc là đủ", "GHI CHÚ", "LƯU Ý TƯỞNG"),
    ("BƯỚC 2", "TẠO NHÂN VẬT", "Dùng ChatGPT vẽ ảnh nhân vật\ntheo đúng ý mình", "CHATGPT", "TẠO ẢNH"),
    ("BƯỚC 3", "BIẾN ẢNH THÀNH VIDEO", "Gemini AI cho nhân vật\ncử động và nói chuyện", "GEMINI", "TẠO VIDEO"),
    ("BƯỚC 4", "GHÉP LẠI", "Nối các đoạn, thêm chuyển cảnh\ncho mượt mà", "DỰNG VIDEO", "GHÉP NỐI"),
    ("BƯỚC 5", "ĐĂNG LÊN", "Chia sẻ bộ phim của bạn\nvới cả thế giới", "TIKTOK", "ĐĂNG BÀI"),
]

click_frame = ANIM_F - 1
press_frames = set(range(click_frame, click_frame+5))

for idx, (buoc, tieu_de, mota, app, nut) in enumerate(BUOC, start=1):
    folder = os.path.join(OUT, f"frames{idx}")
    if os.path.exists(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)

    nen = nen_goc(buoc, tieu_de, mota, idx)

    for f in range(ANIM_F):
        frame = nen.copy()
        d = ImageDraw.Draw(frame)
        ve_cua_so(d, app)

        t = f / (ANIM_F - 1)
        t_e = ease_out(min(t, 1.0))
        cx = CURSOR_START[0] + (BTN_CX - CURSOR_START[0]) * t_e
        cy = CURSOR_START[1] + (BTN_CY - CURSOR_START[1]) * t_e

        da_bam = f >= click_frame
        ep = 1.0 if f in press_frames else 0.0
        ve_nut(d, nut, ep=ep, da_bam=da_bam)

        if da_bam:
            # dau check nho canh nut
            d.ellipse([BTN_CX+BTN_W/2-10, BTN_CY-BTN_H/2-10, BTN_CX+BTN_W/2+50, BTN_CY-BTN_H/2+50], fill=XANH_OK)
            d.line([(BTN_CX+BTN_W/2+2, BTN_CY-BTN_H/2+18),(BTN_CX+BTN_W/2+16, BTN_CY-BTN_H/2+32),
                    (BTN_CX+BTN_W/2+38, BTN_CY-BTN_H/2+6)], fill=TRANG, width=6, joint="curve")

        if f >= click_frame and f < click_frame + 10:
            ve_ripple(frame, (BTN_CX, BTN_CY), (f - click_frame) / 10)

        ve_con_tro(frame, (cx, cy), bam=(f in press_frames))
        frame.save(os.path.join(folder, f"f{f:03d}.png"))

    # frame giu nguyen (hold) = trang thai cuoi cung cua animation
    hold = nen.copy()
    d = ImageDraw.Draw(hold)
    ve_cua_so(d, app)
    ve_nut(d, nut, ep=0.0, da_bam=True)
    d.ellipse([BTN_CX+BTN_W/2-10, BTN_CY-BTN_H/2-10, BTN_CX+BTN_W/2+50, BTN_CY-BTN_H/2+50], fill=XANH_OK)
    d.line([(BTN_CX+BTN_W/2+2, BTN_CY-BTN_H/2+18),(BTN_CX+BTN_W/2+16, BTN_CY-BTN_H/2+32),
            (BTN_CX+BTN_W/2+38, BTN_CY-BTN_H/2+6)], fill=TRANG, width=6, joint="curve")
    ve_con_tro(hold, (BTN_CX, BTN_CY))
    hold.save(os.path.join(OUT, f"hold{idx}.png"))

    print(f"Da xong buoc {idx}: {ANIM_F} frame + hold")

print("XONG TAT CA")
