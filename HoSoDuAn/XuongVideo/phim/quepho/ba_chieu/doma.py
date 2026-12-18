# -*- coding: utf-8 -*-
"""TU DO chieu cao diem nhin cua tung goc may, sao cho CHAN nhan vat
nam dung o y=676 (ngay tren vung phu de) va dau khong vuot qua y=96.
Chay: blender -b -P doma.py
"""
import bpy, os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
import nen3d
from gocmay import GOC

W, H = 1600, 900
CHAN_MUON = 676          # chan nhan vat o day
CAO_NGUOI = 1.70

def do(sc, cam, x=0, y=12):
    c = world_to_camera_view(sc, cam, Vector((x, y, 0)))
    d = world_to_camera_view(sc, cam, Vector((x, y, CAO_NGUOI)))
    return (1 - c.y) * H, abs(c.y - d.y) * H

nen3d.xoa_het(); nen3d.lang_que()     # canh nao cung cung mat dat z=0
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = W, H

ra = {}
for g, (nhin, dat, ong, khau, net, viec) in GOC.items():
    tot, sai_tot = None, 1e9
    # do chieu cao diem nhin: thap -> chan tut xuong, cao -> chan len
    for dz in [x * 0.1 for x in range(-40, 81)]:
        n2 = (nhin[0], nhin[1], nhin[2] + dz)
        for o in [x for x in bpy.data.objects if x.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        cam = nen3d.may_quay(n2, dat, ong, khau, net)
        bpy.context.view_layer.update()
        chan, cao = do(sc, cam)
        if cao < 60 or cao > 700:      # nguoi qua nho hoac qua to thi bo
            continue
        sai = abs(chan - CHAN_MUON)
        if sai < sai_tot:
            sai_tot, tot = sai, (n2, chan, cao)
    if tot:
        n2, chan, cao = tot
        ra[g] = dict(nhin=[round(v, 2) for v in n2], dat=list(dat), ong=ong,
                     khau=khau, net=net, chan=round(chan), cao=round(cao), viec=viec)
        print(f'{g:12s} nhin_z {nhin[2]:5.1f} -> {n2[2]:5.1f}  chan y={chan:4.0f}  nguoi cao {cao:4.0f}px', flush=True)
    else:
        print(f'{g:12s} KHONG DO DUOC', flush=True)

json.dump(ra, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'goc_da_do.json'), 'w'), indent=1)
print('da ghi goc_da_do.json')
