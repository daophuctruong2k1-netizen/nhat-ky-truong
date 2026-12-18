# -*- coding: utf-8 -*-
"""Nap HDRI (bau troi that) va mo hinh 3D CC0 vao canh Blender.
Dung chung voi nen3d.py.  Kho asset: D:/blender/kho
Tat ca asset trong kho deu CC0 -> dung thuong mai thoai mai, khong can ghi nguon.
"""
import bpy, os, math

KHO   = r"D:/blender/kho"
HDRI  = os.path.join(KHO, "hdri")
MODEL = os.path.join(KHO, "model")
KIT   = os.path.join(KHO, "kit", "kit-cidade-lowpoly-main", "models")

# Ten HDRI co san (file *_2k.hdr trong D:/blender/kho/hdri)
TROI = {
    'trua':     'qwantani_noon_puresky',        # nang trua gat
    'chieu':    'qwantani_sunset_puresky',      # hoang hon vang
    'am_u':     'kloofendal_overcast_puresky',  # troi am, mua phun
    'sang':     'kloppenheim_05_puresky',       # sang som diu
    'trong':    'syferfontein_0d_clear_puresky' # troi trong xanh
}


def troi_hdri(kieu='trua', manh=1.0, xoay_do=0.0, hien_nen=True):
    """Thay bau troi Nishita bang HDRI that. Tra ve world vua tao."""
    ten = TROI.get(kieu, kieu)
    duong = os.path.join(HDRI, ten + '_2k.hdr')
    if not os.path.exists(duong):
        raise FileNotFoundError(duong)

    w = bpy.data.worlds.new('troi_' + kieu)
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)

    out = nt.nodes.new('ShaderNodeOutputWorld')
    bg  = nt.nodes.new('ShaderNodeBackground')
    bg.inputs['Strength'].default_value = manh
    env = nt.nodes.new('ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(duong)
    mp  = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Rotation'].default_value[2] = math.radians(xoay_do)  # xoay huong mat troi
    tc  = nt.nodes.new('ShaderNodeTexCoord')

    L = nt.links.new
    L(tc.outputs['Generated'], mp.inputs['Vector'])
    L(mp.outputs['Vector'],    env.inputs['Vector'])
    L(env.outputs['Color'],    bg.inputs['Color'])
    L(bg.outputs['Background'], out.inputs['Surface'])

    if not hien_nen:          # chi lay anh sang, nen van la mau phang
        w.cycles_visibility.camera = False if hasattr(w, 'cycles_visibility') else None
        bpy.context.scene.render.film_transparent = True
    return w


def _nap(duong, vi_tri, xoay_z, co, ten_goc):
    truoc = set(bpy.data.objects.keys())
    bpy.ops.import_scene.gltf(filepath=duong)
    moi = [o for o in bpy.data.objects if o.name not in truoc]
    goc = [o for o in moi if o.parent is None]

    rong = bpy.data.objects.new(ten_goc, None)      # empty lam cha
    bpy.context.collection.objects.link(rong)
    for o in goc:
        o.parent = rong
    rong.location = vi_tri
    rong.rotation_euler[2] = math.radians(xoay_z)
    rong.scale = (co, co, co)
    return rong


def mo_hinh(ten, x=0.0, y=0.0, z=0.0, xoay_z=0.0, co=1.0):
    """Nap mo hinh Poly Haven (CC0) tu D:/blender/kho/model/<ten>/
    Vi du: mo_hinh('CoffeeCart_01', x=3, y=1, xoay_z=-30)"""
    duong = os.path.join(MODEL, ten, ten + '_1k.gltf')
    if not os.path.exists(duong):
        raise FileNotFoundError(duong)
    return _nap(duong, (x, y, z), xoay_z, co, 'ph_' + ten)


def kit(nhom, ten, x=0.0, y=0.0, z=0.0, xoay_z=0.0, co=1.0):
    """Nap mo hinh low-poly tu kit CC0.
    nhom: agro / casas / comercio / industria / infra ... (xem thu muc)
    Vi du: kit('agro', 'curral_leiteria', x=-20, y=40, co=2)"""
    duong = os.path.join(KIT, nhom, ten + '.glb')
    if not os.path.exists(duong):
        raise FileNotFoundError(duong)
    return _nap(duong, (x, y, z), xoay_z, co, 'kit_' + ten)


def danh_sach():
    """In ra nhung gi dang co trong kho."""
    print('HDRI :', sorted(f[:-7] for f in os.listdir(HDRI) if f.endswith('.hdr')))
    print('MODEL:', sorted(os.listdir(MODEL)))
    if os.path.isdir(KIT):
        for n in sorted(os.listdir(KIT)):
            p = os.path.join(KIT, n)
            if os.path.isdir(p):
                print('KIT/%-12s' % n, len(os.listdir(p)), 'file')
