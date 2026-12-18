# -*- coding: utf-8 -*-
"""Phong cach sach/toi gian: anh that lam nen full-bleed (backdrop mo), anh goc net dat giua,
chu toi gian kieu caption (khong vien den day, khong huy hieu to), con tro muot hon."""
import sys, os, shutil
sys.stdout.reconfigure(encoding="utf-8")
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
BD = 'C:/Windows/Fonts/arialbd.ttf'
REG = 'C:/Windows/Fonts/arial.ttf'

VANG = (247, 210, 120)
TRANG = (255, 255, 255)
DEN = (10, 8, 6)

OUT = os.path.dirname(os.path.abspath(__file__))
ANH_THAT = os.path.join(OUT, "anh_that")
FPS = 24
ANIM_S = 1.6
ANIM_F = int(ANIM_S * FPS)
D = 7.6
HOLD_S = D - ANIM_S

MARGIN = 72

def vua(d, t, co_max, co_min, le, font_path=BD):
    s = co_max
    while s > co_min and d.textlength(t, font=ImageFont.truetype(font_path, s)) > W - 2*le:
        s -= 2
    return ImageFont.truetype(font_path, s)

def ve_chu_shadow(d, t, f, x, y, fill):
    d.text((x+2, y+3), t, font=f, fill=(0, 0, 0, 160))
    d.text((x, y), t, font=f, fill=fill)

def nen_backdrop(duong_dan_anh):
    anh = Image.open(duong_dan_anh).convert('RGB')
    ow, oh = anh.size
    scale = max(W/ow, H/oh)
    nw, nh = int(ow*scale)+2, int(oh*scale)+2
    anh = anh.resize((nw, nh), Image.LANCZOS)
    x0 = (nw - W)//2
    y0 = (nh - H)//2
    anh = anh.crop((x0, y0, x0+W, y0+H))
    anh = anh.filter(ImageFilter.GaussianBlur(36))
    toi = Image.new('RGB', (W, H), (0, 0, 0))
    anh = Image.blend(anh, toi, 0.45)
    return anh

def dat_anh_that(nen, duong_dan_anh, vung_tren, vung_duoi):
    anh = Image.open(duong_dan_anh).convert('RGB')
    ow, oh = anh.size
    vung_h = vung_duoi - vung_tren
    scale = min((W - 2*MARGIN)/ow, vung_h/oh)
    nw, nh = int(ow*scale), int(oh*scale)
    anh_rs = anh.resize((nw, nh), Image.LANCZOS)
    px = (W - nw)//2
    py = vung_tren + (vung_h - nh)//2

    bong = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bong)
    bd.rectangle([px, py, px+nw, py+nh], fill=(0, 0, 0, 200))
    bong = bong.filter(ImageFilter.GaussianBlur(26))
    nen.paste(Image.alpha_composite(nen.convert('RGBA'), bong).convert('RGB'), (0, 0))

    nen.paste(anh_rs, (px, py))
    return px, py, scale

def ve_con_tro(im_rgba, pos, bam=False):
    cx, cy = pos
    S = 4
    big = Image.new('RGBA', (60*S, 60*S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(big)
    pts = [(2*S, 2*S), (2*S, 40*S), (12*S, 31*S), (18*S, 46*S),
           (25*S, 43*S), (19*S, 29*S), (30*S, 28*S)]
    shadow_pts = [(x+3*S, y+4*S) for x, y in pts]
    bd.polygon(shadow_pts, fill=(0, 0, 0, 110))
    bd.polygon(pts, fill=(255, 255, 255, 255), outline=(25, 20, 15, 255))
    big = big.resize((60, 60), Image.LANCZOS)
    im_rgba.paste(big, (int(cx)-2, int(cy)-2), big)

def ve_ripple(im_rgba, pos, tien_do):
    d = ImageDraw.Draw(im_rgba, 'RGBA')
    r = 14 + tien_do*60
    alpha = int(200 * (1 - tien_do))
    d.ellipse([pos[0]-r, pos[1]-r, pos[0]+r, pos[1]+r], outline=(255, 255, 255, alpha), width=4)
    r2 = 6 + tien_do*18
    a2 = int(140 * (1 - tien_do))
    d.ellipse([pos[0]-r2, pos[1]-r2, pos[0]+r2, pos[1]+r2], fill=(255, 255, 255, a2))

def ease_out(t):
    return 1 - (1 - t) ** 3

VUNG_TREN, VUNG_DUOI = 150, 1280
SCRIM_H = 560

# (buoc, nhan_app, tieu_de, mota, file_anh, diem_bam_trong_anh_goc)
BUOC = [
    ("BƯỚC 1", "Ý TƯỞNG", "Viết ý tưởng ngắn", "Chỉ cần một câu chuyện ngắn, có cảm xúc là đủ", "notepad.jpg", (208, 56)),
    ("BƯỚC 2", "CHATGPT", "Tạo ảnh nhân vật", "Dùng ChatGPT vẽ ảnh nhân vật theo đúng ý mình", "chatgpt.jpg", (700, 444)),
    ("BƯỚC 3", "GEMINI", "Biến ảnh thành video", "Gemini AI cho nhân vật cử động và nói chuyện", "gemini.jpg", (710, 389)),
    ("BƯỚC 4", "CAPCUT", "Ghép các đoạn lại", "Nối các đoạn, thêm chuyển cảnh cho mượt mà", "capcut.jpg", (1452, 22)),
    ("BƯỚC 5", "TIKTOK", "Đăng lên cho mọi người xem", "Chia sẻ bộ phim của bạn với cả thế giới", "tiktok_login.jpg", (783, 225)),
]

click_frame = ANIM_F - 1
press_frames = set(range(click_frame, click_frame+3))

for idx, (buoc, nhan_app, tieu_de, mota, file_anh, diem) in enumerate(BUOC, start=1):
    folder = os.path.join(OUT, f"frames{idx}")
    if os.path.exists(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)

    nen = nen_backdrop(os.path.join(ANH_THAT, file_anh))
    px, py, scale = dat_anh_that(nen, os.path.join(ANH_THAT, file_anh), VUNG_TREN, VUNG_DUOI)
    click_x = px + diem[0]*scale
    click_y = py + diem[1]*scale
    cursor_start = (min(W-60, click_x + 230), min(H-80, click_y + 260))

    # lop scrim + chu, ve 1 lan dung lai moi frame
    scrim = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for i in range(SCRIM_H):
        a = int(195 * (i / SCRIM_H) ** 1.4)
        y = H - SCRIM_H + i
        sd.line([(0, y), (W, y)], fill=(8, 6, 5, a))

    ty = H - SCRIM_H + 60
    f_nhan = ImageFont.truetype(BD, 34)
    ve_chu_shadow(sd, f"{buoc} · {nhan_app}", f_nhan, MARGIN, ty, VANG)

    f_tit = vua(sd, tieu_de, 76, 44, MARGIN)
    ve_chu_shadow(sd, tieu_de, f_tit, MARGIN, ty + 56, TRANG)

    f_mo = vua(sd, mota, 42, 30, MARGIN, font_path=REG)
    ve_chu_shadow(sd, mota, f_mo, MARGIN, ty + 56 + f_tit.size + 26, (235, 230, 222))

    nen_rgba = nen.convert('RGBA')
    nen_rgba = Image.alpha_composite(nen_rgba, scrim)

    for f in range(ANIM_F):
        frame = nen_rgba.copy()
        t = f / (ANIM_F - 1)
        t_e = ease_out(min(t, 1.0))
        cx = cursor_start[0] + (click_x - cursor_start[0]) * t_e
        cy = cursor_start[1] + (click_y - cursor_start[1]) * t_e

        da_bam = f >= click_frame
        if f >= click_frame and f < click_frame + 9:
            ve_ripple(frame, (click_x, click_y), (f - click_frame) / 9)

        ve_con_tro(frame, (cx, cy), bam=(f in press_frames))
        frame.convert('RGB').save(os.path.join(folder, f"f{f:03d}.png"), quality=92)

    hold = nen_rgba.copy()
    ve_con_tro(hold, (click_x, click_y))
    hold.convert('RGB').save(os.path.join(OUT, f"hold{idx}.png"), quality=92)

    print(f"Da xong buoc {idx}: {ANIM_F} frame + hold (anh {file_anh})")

print("XONG TAT CA")
