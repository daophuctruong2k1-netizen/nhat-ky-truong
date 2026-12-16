# -*- coding: utf-8 -*-
"""Voi moi (canh, goc): chieu cac diem tren MAT DAT 3D ra toa do PIXEL 2D.
Nho vay nhan vat phang dat dung cho, dung ti le, khong lo lung.
Chay: blender -b -P moc.py -- <thu_muc_ra>
"""
import bpy, json, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpy_extras.object_utils import world_to_camera_view
import nen3d
from gocmay import GOC

W, H = 1600, 900
CAO_NGUOI = 1.70        # mot nguoi cao 1,7 don vi trong canh 3D

def ra_pixel(sc, cam, p):
    v = world_to_camera_view(sc, cam, p)
    return (v.x * W, (1 - v.y) * H, v.z)      # z = khoang cach truoc may quay

thu = os.path.abspath(sys.argv[sys.argv.index('--') + 1])
ket = {}
for ten_canh, ham in nen3d.CANH.items():
    nen3d.xoa_het(); ham()
    for g, (nhin, dat, ong, khau, net, _) in GOC.items():
        for o in [x for x in bpy.data.objects if x.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        cam = nen3d.may_quay(nhin, dat, ong, khau, net)
        sc  = bpy.context.scene
        sc.render.resolution_x, sc.render.resolution_y = W, H
        bpy.context.view_layer.update()
        m = {}
        # 5 cho dung duoc tren mat dat, trai sang phai, o do sau nhan vat hay dung
        for ten, (x, y) in (('trai_xa', (-7, 17)), ('trai', (-4, 12)),
                            ('giua', (0, 12)), ('phai', (4, 12)),
                            ('phai_xa', (7, 17))):
            from mathutils import Vector
            chan = ra_pixel(sc, cam, Vector((x, y, 0)))
            dau  = ra_pixel(sc, cam, Vector((x, y, CAO_NGUOI)))
            m[ten] = dict(x=round(chan[0]), y_chan=round(chan[1]),
                          cao=round(abs(chan[1] - dau[1])), xa=round(chan[2], 2),
                          trong_khung=bool(0 <= chan[0] <= W and 0 <= chan[1] <= H and chan[2] > 0))
        ket[f'{ten_canh}__{g}'] = m

json.dump(ket, open(os.path.join(thu, 'moc.json'), 'w'), indent=1)
print('XONG', len(ket), 'cap canh-goc')
for k in list(ket)[:3]:
    print(' ', k, ket[k]['giua'])
