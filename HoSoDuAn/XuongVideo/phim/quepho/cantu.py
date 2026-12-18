# -*- coding: utf-8 -*-
"""Tu can mau: do khung that -> chinh he so -> do lai, lap toi khi dat.
Khong doan bang mat. Theo skill phoi-mau-dien-anh.
"""
import colorsys, io, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mau

D = os.path.dirname(os.path.abspath(__file__))
KB = json.load(io.open(os.path.join(D, 'kichban.json'), encoding='utf-8'))

# chuong -> R-B MUC TIEU (diem) va bao hoa muc tieu
DICH = {
    'LUẬT CHƠI': (24, 0.46), 'NĂM THỨ NHẤT': (20, 0.45),
    'CHÍN NGƯỜI BỎ CUỘC': (2, 0.38), 'SÔNG ĐỔI DÒNG': (8, 0.42),
    'SƠN KHÔNG CHỊU BỎ': (16, 0.44), 'KẺ GỤC CỨU NGƯỜI ĐỨNG': (-10, 0.34),
    'CÁI GIÁ CỦA PHE PHỐ': (-16, 0.36), 'TRANG PHÁ LUẬT': (14, 0.45),
    'GẶP LẠI': (30, 0.52), 'AI THẮNG AI THUA': (6, 0.43),
    'CHÍN NGƯỜI': (18, 0.45), 'BÀI HỌC': (26, 0.48),
}
SANG_DICH = 137.0

def cau_dai_dien():
    """Moi chuong lay mot cau o giua chuong."""
    nhom = {}
    for c in KB:
        nhom.setdefault(c['chuong'], []).append(c['so'])
    return {ch: ds[len(ds)//2] for ch, ds in nhom.items()}

def do(f):
    from PIL import Image
    i = Image.open(f).convert('RGB')
    i = i.resize((150, max(1, int(150 * i.height / i.width))))
    px = list(i.getdata()); n = len(px)
    r = sum(p[0] for p in px)/n; g = sum(p[1] for p in px)/n; b = sum(p[2] for p in px)/n
    ds = [0.299*p[0]+0.587*p[1]+0.114*p[2] for p in px]
    tb = sum(ds)/n
    sat = sum(colorsys.rgb_to_hsv(*[c/255 for c in p])[1] for p in px)/n
    return tb, sat, r-b

def chup(sos):
    subprocess.run(['node', 'soi.js'] + [str(s) for s in sos], cwd=D,
                   check=True, stdout=subprocess.DEVNULL)

def ghi_bang(bang):
    s = io.open(os.path.join(D, 'mau.py'), encoding='utf-8').read()
    for ch, (r, g, b, bu, bh) in bang.items():
        cu = re.search(r"(\n    '" + re.escape(ch) + r"':\s*\()([^)]*)(\))", s)
        vs = cu.group(2).split(',')[-1].strip()
        s = s[:cu.start(2)] + f"{r:.3f}, {g:.3f}, {b:.3f}, {bu:+.3f}, {bh:.3f}, {vs}" + s[cu.end(2):]
    io.open(os.path.join(D, 'mau.py'), 'w', encoding='utf-8').write(s)

def doc_bang():
    import importlib
    importlib.reload(mau)
    return {ch: list(v[:5]) for ch, v in mau.MAU_CHUONG.items()}

if __name__ == '__main__':
    dd = cau_dai_dien()
    sos = [dd[ch] for ch in DICH if ch in dd]
    for vong in range(1, 7):
        subprocess.run([sys.executable, 'dungphim.py'], cwd=D, check=True,
                       stdout=subprocess.DEVNULL)
        chup(sos)
        bang = doc_bang(); xong = 0
        print(f'--- vong {vong} ---')
        for ch, (rb_d, bh_d) in DICH.items():
            if ch not in dd: continue
            f = os.path.join(D, f'soi_{dd[ch]}.png')
            if not os.path.exists(f): continue
            sang, bh, rb = do(f)
            l_rb, l_bh, l_s = rb_d - rb, bh_d - bh, SANG_DICH - sang
            ok = abs(l_rb) <= 7 and abs(l_bh) <= 0.05 and abs(l_s) <= 8
            xong += ok
            print(f'  {ch[:22]:22s} sang{sang:6.1f} bh{bh:5.2f} R-B{rb:+6.1f}'
                  f'   {"DAT" if ok else "chinh"}')
            if ok: continue
            r, g, b, bu, bhs = bang[ch]
            r  += l_rb * 0.0016; b -= l_rb * 0.0016     # keo nong-lanh
            bhs = max(0.55, min(1.50, bhs + l_bh * 0.9))  # keo bao hoa
            bu  = max(-0.22, min(0.14, bu + l_s / 255.0 * 0.75))  # keo sang
            bang[ch] = [max(0.80, min(1.25, r)), g, max(0.80, min(1.25, b)), bu, bhs]
        ghi_bang(bang)
        print(f'  => {xong}/{len(DICH)} chuong dat')
        if xong == len(DICH):
            print('CAN MAU XONG'); break
