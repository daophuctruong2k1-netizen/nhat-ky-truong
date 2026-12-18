# -*- coding: utf-8 -*-
"""Tu can nen 3D: render -> do -> chinh exposure/lift/sat -> lap toi khi dat.
Dat theo skill phoi-mau-dien-anh: sang 132-142, bao hoa 0.40-0.55, tuong phan 45-62.
"""
import colorsys, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
BL = r'D:\blender\blender-4.5.9-windows-x64\blender.exe'
CANH, GOC = 'dau_cau', 'trung'

def do(f):
    from PIL import Image
    i = Image.open(f).convert('RGB').resize((140, 249))
    px = list(i.getdata()); n = len(px)
    ds = [0.299*p[0] + 0.587*p[1] + 0.114*p[2] for p in px]
    tb = sum(ds)/n
    sd = (sum((d-tb)**2 for d in ds)/n) ** 0.5
    sat = sum(colorsys.rgb_to_hsv(*[c/255 for c in p])[1] for p in px)/n
    toi = sum(1 for d in ds if d < 24) * 100.0 / n       # bao nhieu % den dac
    return tb, sat, sd, toi

exp, lift, sat_n = 0.55, 0.050, 1.38
for vong in range(1, 7):
    env = dict(os.environ, NEN_EXP=f'{exp:.3f}', NEN_LIFT=f'{lift:.4f}',
               NEN_SAT=f'{sat_n:.3f}', PYTHONIOENCODING='utf-8')
    subprocess.run([BL, '-b', '-P', 'nen3d.py', '--', CANH, 'can', GOC],
                   cwd=D, env=env, stdout=subprocess.DEVNULL,
                   stderr=subprocess.DEVNULL, timeout=600)
    f = os.path.join(D, 'can', f'{CANH}__{GOC}.png')
    if not os.path.exists(f):
        print('khong render duoc'); break
    sang, bh, tp, toi = do(f)
    ok = (132 <= sang <= 142) and (0.40 <= bh <= 0.55) and (45 <= tp <= 62) and toi < 6
    print(f'vong {vong}: exp{exp:5.2f} lift{lift:.3f} sat{sat_n:4.2f} -> '
          f'sang{sang:6.1f} bao hoa{bh:5.2f} tuong phan{tp:5.1f} den dac{toi:5.1f}%  '
          + ('DAT' if ok else 'chinh'))
    if ok:
        print(f'\n=> CHOT: exposure={exp:.3f} lift={lift:.4f} saturation={sat_n:.3f}')
        break
    exp   += (137.0 - sang) / 255.0 * 1.5
    sat_n  = max(0.90, min(1.60, sat_n + (0.47 - bh) * 1.1))
    if toi > 6:  lift += 0.022
    elif tp > 62: lift += 0.012
    elif tp < 45: lift = max(0.02, lift - 0.012)
