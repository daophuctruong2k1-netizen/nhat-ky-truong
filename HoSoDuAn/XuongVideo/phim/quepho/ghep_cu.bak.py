# -*- coding: utf-8 -*-
"""Ghep khung PNG + giong doc thanh MP4."""
import io, json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
FPS = 25
NGHI = 0.26

kb  = json.load(io.open(os.path.join(D, 'kichban.json'), encoding='utf-8'))
dai = json.load(io.open(os.path.join(D, 'dodai.json'), encoding='utf-8'))

# 1. noi cac file giong, chen khoang lang giua cac cau
lst = os.path.join(D, 'nhac.txt')
with io.open(lst, 'w', encoding='utf-8') as f:
    for c in kb:
        i = f"c{c['so']:03d}"
        f.write(f"file '{os.path.join(D,'giong',i+'.wav')}'\n".replace('\\', '/'))
        f.write(f"outpoint {dai[i] + NGHI}\n")

tieng = os.path.join(D, 'tieng.wav')
subprocess.run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst,
                '-af', 'apad=pad_dur=0.4', tieng], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 2. ghep khung + tieng
ra = os.path.join(D, 'QueVsPho.mp4')
subprocess.run(['ffmpeg', '-y', '-framerate', str(FPS),
                '-i', os.path.join(D, 'khung', '%06d.png'), '-i', tieng,
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '20',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                '-shortest', ra], check=True)
mb = os.path.getsize(ra) / 1024 / 1024
print(f'XONG: {ra}  {mb:.1f} MB')
