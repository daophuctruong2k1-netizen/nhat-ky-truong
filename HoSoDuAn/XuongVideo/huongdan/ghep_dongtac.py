# -*- coding: utf-8 -*-
import subprocess, sys, os
sys.stdout.reconfigure(encoding="utf-8")

OUT = os.path.dirname(os.path.abspath(__file__))
N = 5
FPS = 24
ANIM_S = 1.6
D = 7.6
HOLD_S = D - ANIM_S
T = 0.4
W, H = 1080, 1920

# Buoc 1: tung step -> stepN.mp4 (anim frames + hold anh tinh), khong co am thanh
for i in range(1, N + 1):
    frames_dir = os.path.join(OUT, f"frames{i}", "f%03d.png")
    hold_img = os.path.join(OUT, f"hold{i}.png")
    step_out = os.path.join(OUT, f"step{i}.mp4")
    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(FPS), "-i", frames_dir,
        "-loop", "1", "-t", f"{HOLD_S:.3f}", "-i", hold_img,
        "-filter_complex",
        f"[0:v]fps={FPS},format=yuv420p[a];[1:v]fps={FPS},format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]",
        "-map", "[v]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
        "-r", str(FPS),
        step_out,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(f"step{i}:", r.returncode)
    if r.returncode != 0:
        print(r.stderr[-2000:])
        sys.exit(1)

# Buoc 2: xfade chain cac stepN.mp4 lai, KHONG am thanh
inputs = []
for i in range(1, N + 1):
    inputs += ["-i", os.path.join(OUT, f"step{i}.mp4")]

filters = []
prev_v = "0:v"
cum_dur = D
for i in range(1, N):
    offset = cum_dur - T
    out_label = f"vx{i}" if i < N - 1 else "vfull"
    filters.append(
        f"[{prev_v}][{i}:v]xfade=transition=fade:duration={T}:offset={offset:.6f}[{out_label}]"
    )
    prev_v = out_label
    cum_dur = cum_dur + D - T

total_dur = N * D - (N - 1) * T
fade_out_start = total_dur - 0.6
filters.append(f"[vfull]fade=t=in:st=0:d=0.6,fade=t=out:st={fade_out_start:.6f}:d=0.6[vout]")

filter_complex = ";".join(filters)

cmd = [
    "ffmpeg", "-y", *inputs,
    "-filter_complex", filter_complex,
    "-map", "[vout]",
    "-t", f"{total_dur:.3f}",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
    "-an",
    "-movflags", "+faststart",
    "HuongDan_LamPhimAI.mp4",
]
print("Tong thoi luong: %.2fs" % total_dur)
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print(r.stdout[-2000:])
print(r.stderr[-2000:])
print("RETURN CODE:", r.returncode)
