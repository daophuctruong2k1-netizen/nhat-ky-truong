# -*- coding: utf-8 -*-
"""
XƯỞNG VIDEO AI – bộ công cụ tự động hoá quy trình làm phim hoạt hình AI (kênh Chuyện Làng Việt)

Lệnh (chạy trong thư mục chứa xuong.py):
  python xuong.py prompt   <thu_muc_phim>                 # đọc KichBan_*.xlsx -> sinh prompt ảnh K + prompt video, điền cột prompt_video_san
  python xuong.py kiemtra  <video.mp4>                    # ảnh tổng quan + dò cắt cảnh + đo máy trôi
  python xuong.py ghep     <thu_muc_clip> <ra.mp4>        # bỏ logo Gemini, nối xfade 0.4s, fade đầu/cuối
  python xuong.py chia     <phim.mp4> <so_phan>           # chia phim thành các phần ~đều nhau, cắt đúng chỗ chuyển clip
  python xuong.py bia      <video.mp4> <giay> "<Series>" "<Tập • Phần>" "<Dòng 1>" "<Dòng 2>"
  python xuong.py anh_api  <thu_muc_phim> <ma_anh>        # (TỐN PHÍ) tạo ảnh K bằng OpenAI gpt-image
  python xuong.py video_api <thu_muc_phim> <ma_clip>      # (TỐN PHÍ) tạo video từ ảnh K bằng Gemini API
  python xuong.py tudong   <thu_muc_phim> <tu_clip> <den_clip>   # (TỐN PHÍ) ảnh -> kiểm tra -> video -> kiểm tra, dừng chờ duyệt
"""
import sys, os, re, json, glob, subprocess, unicodedata, base64, time, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = {}
if os.path.exists(os.path.join(HERE, "config.json")):
    CFG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
FFMPEG = CFG.get("ffmpeg", "ffmpeg"); FFPROBE = CFG.get("ffprobe", "ffprobe")

STATIC = "STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic)."
STYLE_VI = "Phong cách hoạt hình 3D ấm áp (not photorealistic), không chữ."

def run(cmd, capture=False):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    if r.returncode != 0 and not capture:
        print(r.stderr[-2000:]); raise SystemExit("Lỗi khi chạy: " + " ".join(cmd[:3]))
    return r

def duration(f):
    return float(run([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], True).stdout.strip())

def slug(t):
    t = unicodedata.normalize("NFD", t.replace("đ", "d").replace("Đ", "D"))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return "".join(w.capitalize() for w in re.split(r"[^A-Za-z0-9]+", t) if w)

# ---------------------------------------------------------------- đọc kịch bản
def load_phim(folder):
    import openpyxl
    xl = glob.glob(os.path.join(folder, "KichBan_*.xlsx"))
    if not xl: raise SystemExit("Không thấy file KichBan_*.xlsx trong " + folder)
    wb = openpyxl.load_workbook(xl[0])
    def table(name):
        ws = wb[name]; hdr = [c.value for c in ws[1]]
        return [dict(zip(hdr, [c.value for c in r])) for r in ws.iter_rows(min_row=2) if r[0].value]
    return xl[0], wb, table("KichBan"), {r["ten"]: r for r in table("NhanVat")}, {r["ten"]: r for r in table("DiaDiem")}

def kname(ma):  # T1-C05 -> T1_K05 ; C05 -> K05
    return ma.replace("-C", "_K") if "-C" in ma else "K" + ma[1:]

def build_prompts(folder):
    path, wb, rows, NV, DD = load_phim(folder)
    out = []; last = {}
    for i, r in enumerate(rows):
        names = [x.strip() for x in str(r["nhan_vat"]).split(",")]
        d = r["dia_diem"]; dd = DD[d]; k = kname(r["ma_clip"])
        prev = rows[i-1] if i else None
        att = []
        if prev and prev["dia_diem"] == d:
            att.append(kname(prev["ma_clip"]) + ".png")
            giu = (f"GIỮ NGUYÊN Y HỆT ẢNH {kname(prev['ma_clip'])} (ảnh đính kèm đầu tiên): cùng địa điểm, góc máy, hướng nhìn, vị trí mọi đồ vật "
                   f"({dd['vat_gi_o_dau']}), màu sắc, ánh sáng, khuôn mặt và trang phục. Chỉ cách khung trước vài giây.\nCHỈ THAY ĐỔI: {r['mo_ta_canh']}\n")
        elif d in last:
            att.append(last[d] + ".png")
            giu = f"Bối cảnh {d} GIỐNG HỆT ảnh {last[d]} (ảnh đính kèm đầu tiên): giữ nguyên vị trí mọi đồ vật ({dd['vat_gi_o_dau']}).\nCẢNH: {r['mo_ta_canh']}\n"
        else:
            giu = f"Bối cảnh theo đúng ảnh BoiCanh_{slug(d)}.png: giữ nguyên vị trí mọi đồ vật ({dd['vat_gi_o_dau']}).\nCẢNH: {r['mo_ta_canh']}\n"
        att += [f"BoiCanh_{slug(d)}.png"] + [f"HoSo_{slug(n)}.png" for n in names]
        tp = "\n".join(f"- {n}: {NV[n]['trang_phuc_co_dinh']}" for n in names)
        p_img = (f"Giữ nguyên 100% khuôn mặt, kiểu tóc, vóc dáng, trang phục theo ảnh hồ sơ. Khung dọc 9:16, sắc nét, không chữ.\n{giu}"
                 f"KHÔNG có: {dd['KHONG_co']}\nNHÂN VẬT (chỉ vẽ đúng những người này):\n{tp}\n"
                 f"GÓC QUAY RỘNG, thấy nhân vật từ đầu đến chân, chiếm 50–60% chiều cao khung. Tỉ lệ thật, không vật lơ lửng. {STYLE_VI}")
        # prompt video
        outfits = "; ".join(f"{n}: {NV[n]['trang_phuc_co_dinh']}" for n in names)
        lines = []
        for ln in str(r["thoai"] or "").split("\n"):
            if ":" in ln:
                who, say = ln.split(":", 1)
                lines.append(f'{who.strip()}: "{say.strip()}"')
        voices = "; ".join(f"{n}: {NV[n]['giong_noi']}" for n in names)
        p_vid = (f"Use the uploaded image as the FIRST FRAME. Keep {', '.join(names)} exactly as in this frame for the whole video: same faces, hair and clothing ({outfits}). "
                 f"No outfit changes, no other people. Stylized 3D animation, vertical 9:16, lighting exactly as in the first frame. {STATIC}\n"
                 f"{r['hanh_dong']}\n" + "\n".join(lines) +
                 f"\nNatural lip-sync in Vietnamese, northern accent. Voices – {voices}. Ambient: {dd['am_thanh_nen']}. No music, no subtitles, no text.")
        out.append(dict(ma=r["ma_clip"], k=k, att=att, p_img=p_img, p_vid=p_vid))
        last[d] = k
    return path, wb, out

def cmd_prompt(folder):
    path, wb, out = build_prompts(folder)
    ws = wb["KichBan"]; hdr = [c.value for c in ws[1]]
    ci = hdr.index("prompt_video_san") + 1; ai = hdr.index("anh_tham_chieu") + 1
    for i, o in enumerate(out, start=2):
        ws.cell(i, ci, o["p_vid"]); ws.cell(i, ai, ws.cell(i, ai).value or o["k"] + ".png")
    wb.save(path)
    pdir = os.path.join(folder, "prompt"); os.makedirs(pdir, exist_ok=True)
    for o in out:
        open(os.path.join(pdir, f"{o['k']}_anh.txt"), "w", encoding="utf-8").write("Ảnh đính kèm: " + ", ".join(o["att"]) + ".\n" + o["p_img"])
        open(os.path.join(pdir, f"{o['ma']}_video.txt"), "w", encoding="utf-8").write(o["p_vid"])
    print(f"Đã tạo {len(out)} prompt ảnh + {len(out)} prompt video trong {pdir} và điền cột prompt_video_san.")

# ---------------------------------------------------------------- kiểm tra video
def cmd_kiemtra(video):
    base = os.path.splitext(video)[0]
    run([FFMPEG, "-v", "error", "-y", "-i", video, "-vf", "fps=2,scale=160:-1,tile=10x2", "-frames:v", "1", base + "_tongquan.png"])
    r = run([FFMPEG, "-i", video, "-vf", "select='gt(scene,0.25)',showinfo", "-f", "null", "-"], True)
    cuts = re.findall(r"pts_time:([0-9.]+)", r.stderr)
    # đo máy trôi: so 1/3 trên khung đầu và khung cuối
    from PIL import Image, ImageChops, ImageStat
    run([FFMPEG, "-v", "error", "-y", "-ss", "0.1", "-i", video, "-frames:v", "1", base + "_dau.png"])
    run([FFMPEG, "-v", "error", "-y", "-sseof", "-0.2", "-i", video, "-frames:v", "1", base + "_cuoi.png"])
    a = Image.open(base + "_dau.png").convert("L"); b = Image.open(base + "_cuoi.png").convert("L").resize(a.size)
    w, h = a.size; box = (0, 0, w, h // 3)
    diff = ImageStat.Stat(ImageChops.difference(a.crop(box), b.crop(box))).mean[0]
    ket = {"video": os.path.basename(video), "do_dai_giay": round(duration(video), 2),
           "cat_canh_tai_giay": [round(float(c), 2) for c in cuts],
           "do_lech_hau_canh": round(diff, 1),
           "nhan_xet": []}
    if cuts: ket["nhan_xet"].append("Có chỗ cắt cảnh/nhảy hình – xem lại.")
    if diff > 25: ket["nhan_xet"].append("Hậu cảnh đầu và cuối lệch nhiều – có thể máy trôi.")
    if not ket["nhan_xet"]: ket["nhan_xet"].append("Kỹ thuật ổn (không cắt cảnh, máy đứng). Cần người duyệt mặt, trang phục, thoại.")
    json.dump(ket, open(base + "_kiemtra.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(ket, ensure_ascii=False, indent=1)); print("Ảnh tổng quan:", base + "_tongquan.png")
    return ket

# ---------------------------------------------------------------- ghép
def cmd_ghep(folder, out, xf=0.4, fade=0.6):
    clips = sorted(f for f in glob.glob(os.path.join(folder, "*.mp4")) if not f.endswith(out))
    if not clips: raise SystemExit("Không có clip .mp4")
    V = "scale=822:1460,crop=720:1280:51:0,setsar=1,fps=24,format=yuv420p"
    inp = sum([["-i", c] for c in clips], [])
    durs = [duration(c) for c in clips]
    fc = [f"[{i}:v]{V}[v{i}];[{i}:a]aresample=48000[a{i}]" for i in range(len(clips))]
    vprev, aprev, off = "v0", "a0", 0.0
    for i in range(1, len(clips)):
        off += durs[i-1] - xf
        fc.append(f"[{vprev}][v{i}]xfade=transition=fade:duration={xf}:offset={off:.3f}[x{i}]")
        fc.append(f"[{aprev}][a{i}]acrossfade=d={xf}[y{i}]"); vprev, aprev = f"x{i}", f"y{i}"
    total = sum(durs) - xf * (len(clips) - 1)
    fc.append(f"[{vprev}]fade=t=in:st=0:d={fade},fade=t=out:st={total-fade:.3f}:d={fade}[vo]")
    fc.append(f"[{aprev}]afade=t=in:st=0:d={fade},afade=t=out:st={total-fade:.3f}:d={fade}[ao]")
    run([FFMPEG, "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    print(f"Đã ghép {len(clips)} clip -> {out} ({total:.1f} giây)")

def cmd_chia(video, n):
    n = int(n); total = duration(video)
    r = run([FFMPEG, "-i", video, "-vf", "select='gt(scene,0.2)',showinfo", "-f", "null", "-"], True)
    cuts = [float(c) for c in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    marks = [0.0]
    for i in range(1, n):
        target = total * i / n
        marks.append(min(cuts, key=lambda c: abs(c - target)) if cuts else target)
    marks.append(total); base = os.path.splitext(video)[0]
    for i in range(n):
        s, e = marks[i], marks[i+1]; d = e - s; o = f"{base}_Phan{i+1}of{n}.mp4"
        run([FFMPEG, "-v", "error", "-y", "-ss", f"{s:.3f}", "-i", video, "-t", f"{d:.3f}",
             "-vf", f"fade=t=in:st=0:d=0.5,fade=t=out:st={d-0.5:.3f}:d=0.5,format=yuv420p",
             "-af", f"afade=t=in:st=0:d=0.4,afade=t=out:st={d-0.5:.3f}:d=0.5",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", o])
        print(f"Phần {i+1}: {s:.1f}s → {e:.1f}s  ({d:.1f}s)  {o}")

# ---------------------------------------------------------------- ảnh bìa
def font(size):
    for f in [CFG.get("font", ""), "C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if f and os.path.exists(f):
            from PIL import ImageFont; return ImageFont.truetype(f, size)
    from PIL import ImageFont; return ImageFont.load_default()

def cmd_bia(video, giay, series, badge, l1, l2):
    from PIL import Image, ImageDraw
    base = os.path.splitext(video)[0]; tmp = base + "_khung.png"
    run([FFMPEG, "-v", "error", "-y", "-ss", str(giay), "-i", video, "-frames:v", "1", tmp])
    im = Image.open(tmp).convert("RGB").resize((1080, 1920)); im.save(base + "_bia_khongchu.png")
    H = 820; g = Image.new("L", (1080, H), 0); d = ImageDraw.Draw(g)
    for y in range(H): d.line([(0, y), (1080, y)], fill=int(220 * min(1, y / (H * 0.5)) ** 1.2))
    im.paste(Image.new("RGB", (1080, H), (40, 10, 5)), (0, 1920 - H), g); d = ImageDraw.Draw(im)
    def c(y, t, s, fill, st=6):
        f = font(s); w = d.textlength(t, font=f); d.text(((1080 - w) / 2, y), t, font=f, fill=fill, stroke_width=st, stroke_fill=(60, 15, 0))
    y0 = 1265; c(y0, series.upper(), 64, (255, 214, 120), 5)
    f = font(38); w = d.textlength(badge, font=f)
    d.rounded_rectangle([(1080-w)/2-30, y0+90, (1080+w)/2+30, y0+155], radius=33, fill=(200, 30, 30)); d.text(((1080-w)/2, y0+99), badge, font=f, fill="white")
    c(y0 + 175, l1.upper(), 84, (255, 236, 170)); c(y0 + 272, l2.upper(), 96, (255, 255, 255), 8)
    im.save(base + "_bia.png"); os.remove(tmp); print("Ảnh bìa:", base + "_bia.png")

# ---------------------------------------------------------------- API (tốn phí)
def need(key):
    v = CFG.get(key) or os.environ.get(key.upper())
    if not v: raise SystemExit(f"Chưa có {key} trong config.json – chế độ API cần khoá API (tốn phí).")
    return v

def find_item(folder, ma):
    _, _, out = build_prompts(folder)
    for o in out:
        if o["ma"] == ma or o["k"] == ma: return o
    raise SystemExit("Không thấy mã " + ma)

def cmd_anh_api(folder, ma):
    from openai import OpenAI
    o = find_item(folder, ma); anh = os.path.join(folder, "anh_chuan")
    files = [open(os.path.join(anh, a), "rb") for a in o["att"] if os.path.exists(os.path.join(anh, a))]
    if not files: raise SystemExit("Thiếu ảnh tham chiếu trong anh_chuan")
    client = OpenAI(api_key=need("openai_api_key"))
    res = client.images.edit(model=CFG.get("model_anh", "gpt-image-2"), image=files, prompt=o["p_img"],
                             size="1024x1536", quality=CFG.get("chat_luong_anh", "high"))
    os.makedirs(os.path.join(folder, "cho_duyet"), exist_ok=True)
    out = os.path.join(folder, "cho_duyet", o["k"] + ".png")
    open(out, "wb").write(base64.b64decode(res.data[0].b64_json)); print("Ảnh chờ duyệt:", out); return out

def cmd_video_api(folder, ma):
    from google import genai
    from google.genai import types
    o = find_item(folder, ma)
    img = os.path.join(folder, "anh_chuan", o["k"] + ".png")
    if not os.path.exists(img): raise SystemExit("Ảnh K chưa được duyệt (chưa có trong anh_chuan): " + img)
    client = genai.Client(api_key=need("gemini_api_key"))
    op = client.models.generate_videos(model=CFG.get("model_video", "veo-3.1-fast-generate-preview"), prompt=o["p_vid"],
            image=types.Image(image_bytes=open(img, "rb").read(), mime_type="image/png"),
            config=types.GenerateVideosConfig(aspect_ratio="9:16", number_of_videos=1))
    while not op.done:
        time.sleep(10); op = client.operations.get(op)
    v = op.response.generated_videos[0]
    os.makedirs(os.path.join(folder, "video"), exist_ok=True)
    out = os.path.join(folder, "video", o["ma"] + ".mp4")
    client.files.download(file=v.video); v.video.save(out); print("Video:", out); return out

def cmd_tudong(folder, tu, den):
    _, _, out = build_prompts(folder); mas = [o["ma"] for o in out]
    for ma in mas[mas.index(tu): mas.index(den) + 1]:
        k = kname(ma)
        if not os.path.exists(os.path.join(folder, "anh_chuan", k + ".png")):
            cmd_anh_api(folder, ma)
            input(f"[DỪNG] Duyệt ảnh cho_duyet/{k}.png. Đạt thì chép vào anh_chuan rồi bấm Enter (Ctrl+C để dừng)… ")
        v = cmd_video_api(folder, ma); ket = cmd_kiemtra(v)
        input(f"[DỪNG] Xem {v} và báo cáo ở trên. Enter để làm clip tiếp…")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    f = {"prompt": cmd_prompt, "kiemtra": cmd_kiemtra, "ghep": cmd_ghep, "chia": cmd_chia, "bia": cmd_bia,
         "anh_api": cmd_anh_api, "video_api": cmd_video_api, "tudong": cmd_tudong}.get(a[0])
    if not f: print(__doc__); sys.exit(1)
    f(*a[1:])
