# -*- coding: utf-8 -*-
"""Tu tong hop nhac nen don gian (khong vi pham ban quyen), vui tuoi nhe nhang cho video huong dan."""
import numpy as np
import wave, struct, sys
sys.stdout.reconfigure(encoding="utf-8")

SR = 44100
DUR = 63.0  # du cho 60s video + du

t = np.linspace(0, DUR, int(SR*DUR), endpoint=False)
out = np.zeros_like(t)

# Hop am lap: C - G - Am - F (vong hoa am vui tuoi, pho bien, khong thuoc ban quyen ai)
chords = [
    [261.63, 329.63, 392.00],   # C major
    [196.00, 246.94, 293.66],   # G major
    [220.00, 261.63, 329.63],   # A minor
    [174.61, 220.00, 261.63],   # F major
]
bar_len = 2.0  # moi hop am 2 giay
n_bars = int(DUR / bar_len) + 1

def phong_bao(n, attack=0.05, release=0.3, sr=SR):
    env = np.ones(n)
    a = int(attack*sr); r = int(release*sr)
    if a > 0: env[:a] = np.linspace(0, 1, a)
    if r > 0: env[-r:] = np.linspace(1, 0, r)
    return env

# Pad nen (hop am giu dai, am luong nho)
for i in range(n_bars):
    start = i * bar_len
    end = min(start + bar_len, DUR)
    if start >= DUR:
        break
    idx0, idx1 = int(start*SR), int(end*SR)
    n = idx1 - idx0
    if n <= 0:
        continue
    seg_t = t[idx0:idx1] - start
    chord = chords[i % len(chords)]
    seg = np.zeros(n)
    for f in chord:
        seg += 0.06 * np.sin(2*np.pi*f*seg_t)
    seg *= phong_bao(n, attack=0.15, release=0.15)
    out[idx0:idx1] += seg

# Giai dieu arpeggio nhe nhang tren nen (plucky, tempo vua)
arp_note_len = 0.25
n_notes = int(DUR / arp_note_len)
for i in range(n_notes):
    start = i * arp_note_len
    if start >= DUR:
        break
    chord = chords[int(start / bar_len) % len(chords)]
    f = chord[i % len(chord)] * 2  # cao hon 1 quang 8 cho sang
    idx0 = int(start*SR); idx1 = min(int((start+arp_note_len)*SR), len(t))
    n = idx1 - idx0
    if n <= 0:
        continue
    seg_t = t[idx0:idx1] - start
    seg = 0.05 * np.sin(2*np.pi*f*seg_t) * np.exp(-seg_t*6)
    out[idx0:idx1] += seg

# Fade in/out tong the
fade_n = int(1.0 * SR)
out[:fade_n] *= np.linspace(0, 1, fade_n)
out[-fade_n:] *= np.linspace(1, 0, fade_n)

# Chuan hoa am luong, tranh clip
out = out / (np.max(np.abs(out)) + 1e-9) * 0.5

pcm = (out * 32767).astype(np.int16)
with wave.open("nhac_nen.wav", "w") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(pcm.tobytes())

print("Da luu nhac_nen.wav, dai %.1fs" % DUR)
