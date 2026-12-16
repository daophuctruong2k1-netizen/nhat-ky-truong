# -*- coding: utf-8 -*-
"""Dung boi canh 3D bang Blender, render ra PNG lam nen cho nhan vat 2D.
Chay:  blender -b -P nen3d.py -- <ten_canh> <file_ra>
"""
import bpy, bmesh, math, random, sys, os
from mathutils import Vector

W, H = 1600, 900

# ---------------------------------------------------------------- tien ich
def xoa_het():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for kh in (bpy.data.meshes, bpy.data.materials, bpy.data.lights):
        for x in list(kh):
            kh.remove(x)

def chat(ten, mau, nham=0.86, kim=0.0):
    """Vat lieu phang, mau tuoi, it bong — giong phim hoat hinh."""
    m = bpy.data.materials.new(ten)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*mau, 1)
    b.inputs['Roughness'].default_value = nham
    b.inputs['Metallic'].default_value = kim
    return m

def gan(o, m):
    o.data.materials.clear(); o.data.materials.append(m); return o

def khoi(x, y, z, rx, ry, rz, mau, xoay=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z))
    o = bpy.context.object
    o.scale = (rx, ry, rz)
    o.rotation_euler[2] = xoay
    return gan(o, mau if isinstance(mau, bpy.types.Material) else chat('m', mau))

def tru(x, y, z, r, cao, mau, canh=12, xoay=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=canh, radius=r, depth=cao,
                                        location=(x, y, z))
    o = bpy.context.object
    o.rotation_euler = xoay
    return gan(o, mau if isinstance(mau, bpy.types.Material) else chat('m', mau))

def chop(x, y, z, r, cao, mau, canh=4, xoay_z=0.0):
    bpy.ops.mesh.primitive_cone_add(vertices=canh, radius1=r, depth=cao,
                                    location=(x, y, z))
    o = bpy.context.object
    o.rotation_euler[2] = xoay_z
    return gan(o, mau if isinstance(mau, bpy.types.Material) else chat('m', mau))

def cau(x, y, z, r, mau, phan=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=phan, ring_count=phan//2,
                                         radius=r, location=(x, y, z))
    o = bpy.context.object
    bpy.ops.object.shade_smooth()
    return gan(o, mau if isinstance(mau, bpy.types.Material) else chat('m', mau))

# ---------------------------------------------------------------- vat the
def mat_dat(mau, r=120):
    bpy.ops.mesh.primitive_plane_add(size=r, location=(0, 0, 0))
    o = bpy.context.object
    return gan(o, chat('dat', mau, 0.95))

def bui_tre(x, y, cao=9.0, n=16, seed=1):
    """Bui tre: than tru manh + la nhon toa ra. Dac trung lang Viet."""
    random.seed(seed)
    than = chat(f'tre{seed}', (0.28, 0.50, 0.12), 0.80)
    la   = chat(f'la{seed}',  (0.34, 0.64, 0.15), 0.85)
    for i in range(n):
        gx = x + random.uniform(-1.3, 1.3)
        gy = y + random.uniform(-1.1, 1.1)
        c  = cao * random.uniform(.70, 1.20)
        ng = random.uniform(-.06, .06)
        tru(gx, gy, c/2, 0.062, c, than, 8, (ng, random.uniform(-.05,.05), 0))
        # la: 5 hinh non det toa ra o ngon
        for j in range(14):
            a  = random.uniform(0, 6.28)
            rr = random.uniform(.25, .70)
            h  = c * random.uniform(.58, 1.02)
            o = chop(gx + math.cos(a)*rr, gy + math.sin(a)*rr, h, 0.028, 1.6, la, 3, a)
            o.rotation_euler[0] = random.uniform(1.1, 1.95)  # la cup HAN xuong
            o.rotation_euler[2] = a

def cay_tan(x, y, cao=6.5, seed=1):
    random.seed(seed + 77)
    tru(x, y, cao*0.32, 0.26, cao*0.64, chat(f'tn{seed}', (0.36, 0.25, 0.16)), 8)
    t = chat(f'tt{seed}', (0.20, 0.52, 0.16), 0.90)
    for dx, dy, dz, r in ((0,0,cao*.80,2.0), (.9,.5,cao*.70,1.4),
                          (-.8,.6,cao*.68,1.3), (.2,-.9,cao*.66,1.2)):
        cau(x+dx, y+dy, dz, r, t, 14)

def nha_tranh(x, y, xoay=0.0, c=1.0):
    tuong = chat(f'tg{x:.0f}{y:.0f}', (0.90, 0.87, 0.78), 0.94)
    mai   = chat(f'mi{x:.0f}{y:.0f}', (0.66, 0.50, 0.24), 0.95)
    khoi(x, y, 1.5*c, 4.4*c, 3.4*c, 3.0*c, tuong, xoay)
    chop(x, y, 3.0*c + 1.1*c, 3.8*c, 2.2*c, mai, 4, xoay + math.pi/4)
    khoi(x + math.sin(xoay)*0.1, y - 1.75*c, 0.9*c, 0.9*c, 0.12*c, 1.8*c,
         chat(f'cua{x:.0f}', (0.42, 0.29, 0.18)), xoay)

def nha_tang(x, y, tang=5, mau=(0.86,0.84,0.78), rong=3.4, xoay=0.0):
    c = tang * 3.0
    khoi(x, y, c/2, rong, rong*0.82, c, chat(f'nt{x:.0f}{y:.0f}', mau, 0.80), xoay)
    ks = chat(f'ks{x:.0f}{y:.0f}', (0.30, 0.48, 0.60), 0.18, 0.4)
    for t in range(tang):
        for s in (-1, 1):
            khoi(x + s*(rong/2+0.02)*math.cos(xoay), y + s*(rong/2+0.02)*math.sin(xoay),
                 1.6 + t*3.0, 0.06, rong*0.56, 1.5, ks, xoay)

def nui_xa(x, y, cao, r, mau=(0.52,0.58,0.66)):
    chop(x, y, cao/2, r, cao, chat(f'nx{x:.0f}', mau, 0.98), 5)

def nuoc(y, rong=46, dai=200):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, y, 0.06))
    o = bpy.context.object; o.scale = (dai, rong, 1)
    m = chat('nuoc', (0.16, 0.42, 0.58), 0.12)
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Specular IOR Level'].default_value = 0.9
    return gan(o, m)

def da(x, y, r=0.8, seed=1):
    random.seed(seed + 300)
    o = cau(x, y, r*0.6, r, chat(f'da{seed}', (0.74, 0.72, 0.68), 0.92), 10)
    o.scale = (1, random.uniform(.8, 1.3), random.uniform(.5, .7))

def co_lac(x, y, cao=0.5, n=7, seed=1, mau=None):
    """Tum co nhon — rai rac cho dat do tron."""
    random.seed(seed + 900)
    m = mau or chat(f'cl{seed}', (0.34, 0.54, 0.16), 0.92)
    for i in range(n):
        a = random.uniform(0, 6.28); r = random.uniform(0, .28)
        o = chop(x + math.cos(a)*r, y + math.sin(a)*r, cao*0.5,
                 0.05, cao * random.uniform(.7, 1.3), m, 3, a)
        o.rotation_euler[0] = random.uniform(-.34, .34)

def tien_canh(loai='co', mat_do=1.0, seed=1):
    """Vat the NGAY TRUOC may quay -> bi lam mo -> khung co chieu sau that.
       Day la thu khien video mau 'nhin that', khong phai nhan vat."""
    random.seed(seed + 1500)
    if loai == 'tre':
        la = chat(f'tcl{seed}', (0.26, 0.48, 0.13), 0.88)
        for i in range(int(6 * mat_do)):
            x = random.choice([-1, 1]) * random.uniform(0.58, 1.25)
            y = random.uniform(-11.9, -11.0)
            c = random.uniform(2.4, 4.6)
            tru(x, y, c/2, 0.035, c, chat(f'tct{seed}{i}', (0.22, 0.42, 0.10)), 8)
            for j in range(13):
                a = random.uniform(0, 6.28)
                o = chop(x + math.cos(a)*random.uniform(.06,.22),
                         y + math.sin(a)*random.uniform(.06,.22),
                         c*random.uniform(.34, .97), 0.022, 0.80, la, 3, a)
                o.rotation_euler[0] = random.uniform(1.1, 1.95)
                o.rotation_euler[2] = a        # la DAI MANH: ban kinh nho, dai gap 36 lan
    elif loai == 'la':
        la = chat(f'tcla{seed}', (0.20, 0.44, 0.12), 0.90)
        for i in range(int(13 * mat_do)):
            x = random.choice([-1, 1]) * random.uniform(0.52, 1.30)
            y = random.uniform(-11.9, -11.1)
            o = chop(x, y, random.uniform(.2, 1.5), 0.16, 0.62, la, 3,
                     random.uniform(0, 3))
            o.rotation_euler[0] = random.uniform(-.7, .7)
    else:                                     # co cao truoc ong kinh
        m = chat(f'tcc{seed}', (0.24, 0.46, 0.12), 0.92)
        for i in range(int(22 * mat_do)):
            co_lac(random.choice([-1,1]) * random.uniform(0.50, 1.30),
                   random.uniform(-11.9, -11.1),
                   random.uniform(0.40, 0.95), 7, seed * 100 + i, m)

# ---------------------------------------------------------------- anh sang, may quay
def troi_va_nang(gio=11, am=0.34):
    """Troi xanh + mat troi cheo, bong do mem nhu video mau."""
    w = bpy.data.worlds.new('troi'); bpy.context.scene.world = w
    w.use_nodes = True
    n = w.node_tree.nodes; l = w.node_tree.links
    for x in list(n):
        if x.type != 'OUTPUT_WORLD': n.remove(x)
    bt = n.new('ShaderNodeTexSky'); bt.sky_type = 'NISHITA'
    bt.sun_elevation = math.radians(30 + gio * 2.4)
    bt.sun_rotation  = math.radians(142)
    bt.altitude = 0                      # 0 = khong co suong mu lam bac mau
    bt.air_density = 0.9
    bt.dust_density = 0.3
    bg = n.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = am
    l.new(bt.outputs[0], bg.inputs[0])
    l.new(bg.outputs[0], n['World Output'].inputs['Surface'])

    bpy.ops.object.light_add(type='SUN', location=(16, -22, 30))
    s = bpy.context.object.data
    s.energy = 2.3; s.angle = math.radians(3.4)      # goc rong -> bong MEM
    bpy.context.object.rotation_euler = (math.radians(50), 0, math.radians(38))

def may_quay(nhin=(0, 0, 2.4), tu=(0, -26, 9), ong=42, mo_tu=1.4, lay_net=None):
    bpy.ops.object.camera_add(location=tu)
    c = bpy.context.object
    bpy.context.scene.camera = c
    d = Vector(nhin) - Vector(tu)
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = ong
    c.data.dof.use_dof = True                        # LAM MO XA/GAN — chia khoa "nhin that"
    c.data.dof.focus_distance = lay_net or d.length
    c.data.dof.aperture_fstop = mo_tu
    return c

def dung_may(ra, mau_sac=1.18, nhanh=True):
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE_NEXT'
    s.render.resolution_x, s.render.resolution_y = W, H
    s.render.film_transparent = False
    s.render.image_settings.file_format = 'PNG'
    s.render.filepath = ra
    e = s.eevee
    e.taa_render_samples = 24 if nhanh else 64
    for t, v in (('use_shadows', True), ('use_raytracing', True),
                 ('use_bokeh_jittered', False), ('use_volumetric_shadows', True)):
        if hasattr(e, t): setattr(e, t, v)
    if hasattr(e, 'bokeh_max_size'): e.bokeh_max_size = 140   # cho phep mo MANH
    s.view_settings.view_transform = 'Standard'
    s.view_settings.look = 'None'
    s.view_settings.exposure = -0.35
    s.view_settings.gamma = 1.0
    # tang do bao hoa cho mau tuoi nhu phim hoat hinh
    s.use_nodes = True
    nt = s.node_tree
    for n in list(nt.nodes):
        if n.type not in ('R_LAYERS', 'COMPOSITE'): nt.nodes.remove(n)
    rl, cp = nt.nodes['Render Layers'], nt.nodes['Composite']
    hs = nt.nodes.new('CompositorNodeHueSat'); hs.inputs['Saturation'].default_value = 1.26
    nt.links.new(rl.outputs['Image'], hs.inputs['Image'])
    nt.links.new(hs.outputs['Image'], cp.inputs['Image'])
    bpy.ops.render.render(write_still=True)

# ---------------------------------------------------------------- bon boi canh
def lang_que():
    mat_dat((0.30, 0.52, 0.14))
    for i, (x, y, c) in enumerate(((-13, 16, 1.1), (-2, 21, 1.0), (11, 17, 1.05),
                                   (22, 25, .95), (-24, 24, .9))):
        nha_tranh(x, y, random.uniform(-.3, .3), c)
    for i, (x, y) in enumerate(((-19, 7), (-11, 10), (16, 8), (25, 12), (-28, 13))):
        bui_tre(x, y, 7.6, 10, i)
    for i, (x, y) in enumerate(((-7, 12), (7, 13), (20, 6), (-24, 5))):
        cay_tan(x, y, 6.8, i)
    for i, (x, y, c, r) in enumerate(((-52, 104, 16, 30), (-12, 132, 22, 40),
                                      (44, 112, 18, 32), (86, 134, 15, 27))):
        nui_xa(x, y, c, r)
    for i in range(54):
        co_lac(random.uniform(-26, 26), random.uniform(-3, 26),
               random.uniform(.6, 1.5), 7, i + 400)
    # loi mon dat di qua lang
    khoi(0, 9, 0.03, 3.1, 70, 0.05, chat('mon', (0.54, 0.45, 0.30), 0.96), 0.08)
    tien_canh('tre', 1.0, 1)
    troi_va_nang(11, 0.34)

def ven_song():
    mat_dat((0.56, 0.45, 0.26))
    nuoc(23)
    for i, (x, y) in enumerate(((-16, 40), (-4, 44), (13, 41), (26, 46))):
        nha_tranh(x, y, random.uniform(-.3, .3), .9)
    for i, (x, y) in enumerate(((-22, 34), (-9, 36), (10, 35), (24, 38))):
        bui_tre(x, y, 6.8, 8, i + 20)
    for i, (x, y) in enumerate(((-13, 8), (16, 6), (-26, 11))):
        cay_tan(x, y, 6.2, i + 30)
    for i in range(9):
        da(random.uniform(-26, 26), random.uniform(2, 14), random.uniform(.4, 1.0), i)
    for i, (x, y, c, r) in enumerate(((-34, 92, 28, 24), (12, 104, 36, 30), (52, 94, 26, 22))):
        nui_xa(x, y, c, r)
    for i in range(42):
        co_lac(random.uniform(-26, 26), random.uniform(-3, 16),
               random.uniform(.5, 1.3), 6, i + 500)
    tien_canh('co', 1.0, 2)
    troi_va_nang(10, 0.34)

def thanh_pho():
    mat_dat((0.44, 0.43, 0.42))
    random.seed(9)
    for i in range(14):
        x = -34 + i * 5.2 + random.uniform(-1, 1)
        y = 22 + random.uniform(0, 26)
        nha_tang(x, y, random.randint(4, 11),
                 random.choice([(0.84,0.82,0.76), (0.72,0.74,0.78),
                                (0.80,0.72,0.64), (0.68,0.70,0.72)]),
                 random.uniform(3.0, 4.4), random.uniform(-.2, .2))
    # via he va duong
    khoi(0, 4, 0.08, 90, 13, 0.16, chat('duong', (0.28, 0.28, 0.30), 0.90))
    for i in range(8):
        khoi(-30 + i * 8.6, 4, 0.20, 2.1, 0.22, 0.04, chat(f'vach{i}', (0.90,0.90,0.86)))
    for i, x in enumerate((-20, -7, 8, 21)):
        cay_tan(x, 13, 5.0, i + 50)
    tien_canh('la', 0.7, 3)
    troi_va_nang(12, 0.30)

def ruong():
    mat_dat((0.42, 0.56, 0.16))
    random.seed(4)
    ma = chat('ma', (0.38, 0.64, 0.14), 0.92)
    bun = chat('bun', (0.40, 0.36, 0.26), 0.88)
    for h in range(7):                       # cac thua ruong bac thang
        y = 9 + h * 7.0
        khoi(random.uniform(-3, 3), y, 0.05, 44 - h, 3.0, 0.10, bun)
        for i in range(22):
            x = -32 + i * 3.0 + random.uniform(-.6, .6)
            chop(x, y + random.uniform(-1.4, 1.4), 0.42, 0.26, 0.85, ma, 4,
                 random.uniform(0, 3))
    for i, (x, y) in enumerate(((-26, 15), (24, 19), (-30, 30))):
        cay_tan(x, y, 6.0, i + 70)
    for i, (x, y, c, r) in enumerate(((-30, 86, 27, 23), (16, 96, 33, 27), (56, 88, 25, 21))):
        nui_xa(x, y, c, r)
    tien_canh('co', 1.2, 4)
    troi_va_nang(9, 0.36)

CANH = {'lang_que': lang_que, 'ven_song': ven_song,
        'thanh_pho': thanh_pho, 'ruong': ruong}

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from gocmay import GOC
    a   = sys.argv[sys.argv.index('--') + 1:]
    ten = a[0] if a else 'lang_que'
    thu = os.path.abspath(a[1]) if len(a) > 1 else os.path.dirname(__file__)
    chi = a[2].split(',') if len(a) > 2 else list(GOC)
    xoa_het()
    CANH[ten]()                      # dung canh MOT LAN
    for g in chi:                    # roi chi doi may quay -> render nhieu goc
        nhin, dat, ong, khau, net, _ = GOC[g]
        for o in [x for x in bpy.data.objects if x.type == 'CAMERA']:
            bpy.data.objects.remove(o, do_unlink=True)
        may_quay(nhin, dat, ong, khau, net)
        dung_may(os.path.join(thu, f'{ten}__{g}'))
        print('XONG:', ten, g, flush=True)
