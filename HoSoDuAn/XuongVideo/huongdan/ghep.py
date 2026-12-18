# -*- coding: utf-8 -*-
import subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")

N = 5
D = 12.3    # thoi luong moi slide (co zoom)
T = 0.4     # crossfade
FPS = 30
W, H = 1080, 1920

inputs = []
for i in range(1, N + 1):
    # moi slide la anh tinh -> video D giay, co zoom nhe (Ken Burns)
    inputs += ["-loop", "1", "-t", str(D), "-i", f"slide{i}.png"]

filters = []
zoom_frames = int(D * FPS)
for i in range(N):
    # zoom tu 1.0 den 1.08, pan nhe xuong duoi mot chut
    filters.append(
        f"[{i}:v]scale={W*2}:{H*2},zoompan=z='min(zoom+0.0007,1.08)':d={zoom_frames}:"
        f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},setsar=1[v{i}]"
    )

prev_v = "v0"
cum_dur = D
for i in range(1, N):
    offset = cum_dur - T
    out_label = f"vx{i}" if i < N - 1 else "vfull"
    filters.append(
        f"[{prev_v}][v{i}]xfade=transition=fade:duration={T}:offset={offset:.6f}[{out_label}]"
    )
    prev_v = out_label
    cum_dur = cum_dur + D - T

total_dur = N * D - (N - 1) * T
fade_out_start = total_dur - 0.6
filters.append(f"[vfull]fade=t=in:st=0:d=0.6,fade=t=out:st={fade_out_start:.6f}:d=0.6[vout]")

filter_complex = ";".join(filters)

cmd = [
    "ffmpeg", "-y", *inputs,
    "-i", "nhac_nen.wav",
    "-filter_complex", filter_complex,
    "-map", "[vout]", "-map", f"{N}:a",
    "-t", f"{total_dur:.3f}",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
    "-c:a", "aac", "-b:a", "160k",
    "-movflags", "+faststart",
    "HuongDan_LamPhimAI.mp4",
]
print("Tong thoi luong: %.2fs" % total_dur)
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print(r.stdout[-2000:])
print(r.stderr[-2000:])
print("RETURN CODE:", r.returncode)
