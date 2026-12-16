# -*- coding: utf-8 -*-
"""Ghep khung PNG + giong thanh MP4. Giong dat dung moc thoi gian trong kich ban."""
import json, os, subprocess, sys, wave

D = os.path.dirname(os.path.abspath(__file__))
kb = json.load(open(os.path.join(D, 'kichban.json'), encoding='utf-8'))
dodai = json.load(open(os.path.join(D, 'dodai.json')))
TT = json.load(open(os.path.join(D, 'thongtin.json')))
FPS, TONG, NGHI = 30, TT['tong'], 0.26
RA = os.path.join(D, 'ThiNghiemCuoi.mp4')

# 1) dung mot duong tieng dai bang phim, dat tung cau dung cho
tam = os.path.join(D, 'tieng.wav')
loc, dau, t = [], [], 0.6
for c in kb['canh']:
    dau.append(t); t += dodai[c['id']] + NGHI

sr = 48000                       # VieNeu v3turbo
vao = []
for i, c in enumerate(kb['canh']):
    vao += ['-i', os.path.join(D, 'giong', c['id'] + '.wav')]
    loc.append(f'[{i}:a]adelay={int(dau[i]*1000)}|{int(dau[i]*1000)},apad[a{i}]')
tron = ''.join(f'[a{i}]' for i in range(len(kb['canh'])))
loc.append(f'{tron}amix=inputs={len(kb["canh"])}:normalize=0:duration=longest[mix]')
loc.append(f'[mix]atrim=0:{TONG},loudnorm=I=-14:TP=-1.5:LRA=11[out]')

print('1/2 dung duong tieng...')
r = subprocess.run(['ffmpeg', '-y', '-v', 'error', *vao,
                    '-filter_complex', ';'.join(loc), '-map', '[out]',
                    '-ar', str(sr), '-ac', '2', tam], capture_output=True, text=True)
if r.returncode: print(r.stderr[-2000:]); sys.exit(1)

print('2/2 ghep hinh + tieng...')
r = subprocess.run(['ffmpeg', '-y', '-v', 'error',
                    '-framerate', str(FPS), '-i', os.path.join(D, 'khung', '%05d.png'),
                    '-i', tam,
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    '-shortest', RA], capture_output=True, text=True)
if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
os.remove(tam)
mb = os.path.getsize(RA) / 1048576
print(f'XONG: {RA}  ({mb:.1f} MB)')
