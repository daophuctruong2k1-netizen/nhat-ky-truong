# -*- coding: utf-8 -*-
"""Tao giong doc cho 111 cau, do do dai THAT tu file WAV.
Chay bang venv rieng: C:\\Users\\Admin\\Pictures\\XuongVideo\\giongviet-venv"""
import json, os, wave
import soundfile as sf
from vieneu import Vieneu

D = os.path.dirname(os.path.abspath(__file__))
kb = json.load(open(os.path.join(D, 'kichban.json'), encoding='utf-8'))
ra = os.path.join(D, 'giong'); os.makedirs(ra, exist_ok=True)

tts = Vieneu(backbone_device='cpu', codec_device='cpu')
voice = tts.get_preset_voice('Hải Đăng')

dai, lam = {}, 0
for c in kb:
    i = f"c{c['so']:03d}"
    f = os.path.join(ra, i + '.wav')
    if not os.path.exists(f):
        sf.write(f, tts.infer(c['chu'], voice=voice), tts.sample_rate)
        lam += 1
    w = wave.open(f); dai[i] = round(w.getnframes() / w.getframerate(), 3); w.close()
    if c['so'] % 10 == 0:
        print(f"  {i} {dai[i]:5.2f}s | {c['chu'][:46]}", flush=True)

json.dump(dai, open(os.path.join(D, 'dodai.json'), 'w'), indent=1)
print(f"XONG {len(dai)} cau (moi tao {lam}) | TONG {sum(dai.values())/60:.2f} phut")
