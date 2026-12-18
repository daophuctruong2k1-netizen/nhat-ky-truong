# -*- coding: utf-8 -*-
"""Ghep NEN 3D (anh Blender) vao bo dung thay cho nen SVG phang.
Boi canh nao co anh 3D thi dung anh; khong co thi giu SVG nhu cu.
"""
import io, json, os

D   = os.path.dirname(os.path.abspath(__file__))
THU = os.path.join(D, 'ba_chieu', 'doc')
W, H = 1080, 1920

def _cho_dung():
    f = os.path.join(D, 'ba_chieu', 'cho_dung.json')
    return json.load(io.open(f)) if os.path.exists(f) else {}

CHO_DUNG = _cho_dung()

def co_anh(bc, goc):
    return os.path.exists(os.path.join(THU, f'{bc}__{goc}.jpg')) or \
           os.path.exists(os.path.join(THU, f'{bc}__{goc}.png'))

def duong(bc, goc):
    j = os.path.join(THU, f'{bc}__{goc}.jpg')
    return (f'ba_chieu/doc/{bc}__{goc}.jpg' if os.path.exists(j)
            else f'ba_chieu/doc/{bc}__{goc}.png')

def danh_sach():
    """Moi (boi canh, goc) co anh — de nhung san vao <defs>."""
    ra = []
    if not os.path.isdir(THU):
        return ra
    for f in sorted(os.listdir(THU)):
        if '__' not in f or not f.endswith(('.png', '.jpg')):
            continue
        bc, g = f.rsplit('.', 1)[0].split('__', 1)
        if g in CHO_DUNG:
            ra.append((bc, g))
    return ra

def the_anh(bc, goc):
    return (f'<image id="n3_{bc}__{goc}" href="{duong(bc, goc)}" '
            f'x="0" y="0" width="{W}" height="{H}" '
            f'preserveAspectRatio="xMidYMid slice" style="display:none"/>')

def tat_ca_the():
    return ''.join(the_anh(b, g) for b, g in danh_sach())

def noi_dung(goc):
    """Voi mot goc may: (y chan nguoi, chieu cao nguoi tinh bang pixel)."""
    d = CHO_DUNG.get(goc)
    return (d['chan'], d['cao']) if d else (None, None)

if __name__ == '__main__':
    ds = danh_sach()
    print(f'co {len(ds)} anh nen 3D')
    bc = sorted({b for b, _ in ds})
    for b in bc:
        gs = [g for x, g in ds if x == b]
        print(f'  {b:12s} {len(gs)} goc: {" ".join(sorted(gs))}')
    print('\nCHO DUNG tung goc:')
    for g, d in CHO_DUNG.items():
        print(f'  {g:12s} chan y={d["chan"]:5d}  nguoi cao {d["cao"]:4d}px')
