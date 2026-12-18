# -*- coding: utf-8 -*-
"""Dung boi canh 3D bang Blender, render ra PNG lam nen cho nhan vat 2D.
Chay:  blender -b -P nen3d.py -- <ten_canh> <file_ra>
"""
import bpy, bmesh, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vatlieu, kho3d, vai
from mathutils import Vector

W, H = 1080, 1920        # KHO DOC cho TikTok / Shorts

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

def tru(x, y, z, r, cao, mau, canh=12, xoay=(0.085, 0.085, 0.085)):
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
def mat_dat(mau, r=900, mau2=None, chia=48, nhap_nho=0.10):
    """Mat dat co VAN va hoi NHAP NHO — khong phang li nhu tam bia."""
    bpy.ops.mesh.primitive_plane_add(size=r, location=(0.085, 0.085, 0.085))
    o = bpy.context.object
    # chia luoi roi keo len xuong nhe -> bat sang khong deu
    m = o.modifiers.new('chia', 'SUBSURF'); m.subdivision_type = 'SIMPLE'
    m.levels = m.render_levels = 5
    s = o.modifiers.new('nhap', 'DISPLACE')
    t = bpy.data.textures.new('dat_nhap', 'CLOUDS')
    t.noise_scale = 0.9; t.noise_depth = 4
    s.texture = t; s.strength = nhap_nho
    bpy.ops.object.mode_set(mode='EDIT') if False else None
    # trai UV deu theo met -> anh be mat lap dung ti le that
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.editmode_toggle()
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=1.15)
    bpy.ops.object.editmode_toggle()
    if vai.co_vai('co'):
        return gan(o, vai.vai('co', lap=r/2.6, dam_go=1.5, pha_mau=mau, pha=0.42))
    m2 = mau2 or tuple(min(1, c * 1.42 + .04) for c in mau)
    return gan(o, vatlieu.dat_co('dat', mau, m2, 16.0, 0.7))

def bui_tre(x, y, cao=9.0, n=16, seed=1):
    """Bui tre: than tru manh + la nhon toa ra. Dac trung lang Viet."""
    random.seed(seed)
    than = vatlieu.than_tre(f'tre{seed}')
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

def cay_that(x, y, co=1.0, xoay=None):
    """Cay nhiet doi CO ANH BE MAT THAT tu kho Poly Haven (CC0)."""
    import random as _r
    return kho3d.mo_hinh('island_tree_01', x=x, y=y, co=co,
                         xoay_z=_r.uniform(0, 360) if xoay is None else xoay)

def bui_that(x, y, co=1.0):
    import random as _r
    return kho3d.mo_hinh('shrub_02', x=x, y=y, co=co, xoay_z=_r.uniform(0, 360))

def co_that(x, y, co=1.0):
    import random as _r
    return kho3d.mo_hinh('grass_medium_01', x=x, y=y, co=co, xoay_z=_r.uniform(0, 360))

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

def nui_xa(x, y, cao, r, mau=(0.34,0.40,0.44), chim=0.24):
    """Nui xa phai CHIM vao mau troi, cang xa cang nhat — khong noi nhu khoi trang."""
    troi = (0.52, 0.60, 0.70)
    t = min(0.90, chim + y / 420.0)
    m = tuple(mau[i] * (1 - t) + troi[i] * t for i in range(3))
    mt = bpy.data.materials.new(f'nx{x:.0f}')
    mt.use_nodes = True
    n = mt.node_tree.nodes; l = mt.node_tree.links
    b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (*m, 1)
    b.inputs['Roughness'].default_value = 1.0
    # tu phat sang nhe -> khong bi do bong, nhin nhu o rat xa
    e = n.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*m, 1)
    e.inputs['Strength'].default_value = 0.55
    tron = n.new('ShaderNodeMixShader'); tron.inputs['Fac'].default_value = 0.62
    l.new(b.outputs[0], tron.inputs[1]); l.new(e.outputs[0], tron.inputs[2])
    l.new(tron.outputs[0], n['Material Output'].inputs['Surface'])
    return chop(x, y, cao/2, r, cao, mt, 5)

def dai_cay_xa(y=90, dai=300, n=40, cao=(7, 13), seed=5, chim=0.26):
    """Duong chan troi la MOT DAI CAY lo nho, khong phai khoi nui tam giac."""
    random.seed(seed)
    troi = (0.56, 0.64, 0.74)
    goc = (0.17, 0.26, 0.14)
    m = tuple(goc[i] * (1 - chim) + troi[i] * chim for i in range(3))
    mt = bpy.data.materials.new(f'dcx{seed}')
    mt.use_nodes = True
    nn = mt.node_tree.nodes; ll = mt.node_tree.links
    b = nn['Principled BSDF']
    b.inputs['Base Color'].default_value = (*m, 1)
    b.inputs['Roughness'].default_value = 1.0
    e = nn.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*m, 1)
    e.inputs['Strength'].default_value = 0.62
    tr = nn.new('ShaderNodeMixShader'); tr.inputs['Fac'].default_value = 0.66
    ll.new(b.outputs[0], tr.inputs[1]); ll.new(e.outputs[0], tr.inputs[2])
    ll.new(tr.outputs[0], nn['Material Output'].inputs['Surface'])
    for i in range(n):
        x = -dai/2 + dai * (i + random.uniform(-.4, .4)) / n
        yy = y + random.uniform(-14, 14)
        c = random.uniform(*cao)
        r = c * random.uniform(0.42, 0.78)
        o = cau(x, yy, c * 0.62, r, mt, 12)
        o.scale = (1.0, 0.72, 0.80 + random.uniform(-.15, .25))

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
    m = mau or chat(f'cl{seed}', (0.21, 0.27, 0.095), 0.95)
    for i in range(n):
        a = random.uniform(0, 6.28); r = random.uniform(0, .28)
        o = chop(x + math.cos(a)*r, y + math.sin(a)*r, cao*0.5,
                 0.05, cao * random.uniform(.7, 1.3), m, 3, a)
        o.rotation_euler[0] = random.uniform(-.34, .34)

def tam(x, y, z, rx, ry, dz=0.07, mau=(0.62, 0.64, 0.62), doc=0.0, xoay=0.0):
    """Tam mai ton / tam phang, co the nghieng theo truc X."""
    o = khoi(x, y, z, rx, ry, dz, mau, xoay)
    o.rotation_euler[0] = doc
    return o

def mai_ton(x, y, z, rx, ry, mau=(0.60, 0.63, 0.62), doc=0.10, n_song=9):
    """Mai ton: tam nghieng + song doc -> bat sang thanh soc, khong phang li."""
    m = chat(f'ton{x:.0f}{y:.0f}', mau, 0.52, 0.0)
    tam(x, y, z, rx, ry, 0.06, m, doc)
    for i in range(n_song):
        sx = x - rx/2 + rx * (i + 0.5) / n_song
        o = khoi(sx, y, z + 0.055, 0.055, ry, 0.055, m)
        o.rotation_euler[0] = doc
    # dien mai truoc cho day dan
    khoi(x, y - ry/2, z - 0.10, rx, 0.06, 0.16, m)

def cot_go(x, y, cao=3.4, r=0.09, mau=(0.40, 0.29, 0.18)):
    return tru(x, y, cao/2, r, cao, chat(f'cg{x:.1f}{y:.1f}', mau, 0.93), 8)

def cay_dua(x, y, cao=9.0, seed=1, nghieng=0.12):
    """Cay dua: than cong, tau la DAI MANH ru xuong. Dac trung mien Tay."""
    random.seed(seed + 2200)
    tm = chat(f'dut{seed}', (0.50, 0.43, 0.30), 0.95)
    lm = chat(f'dul{seed}', (0.21, 0.45, 0.14), 0.88)
    ng = nghieng * random.uniform(-1, 1)
    doan = 7
    for i in range(doan):
        h = cao * i / doan
        tru(x + ng * h * 0.55, y, h + cao/(2*doan), 0.175 - i * 0.013,
            cao/doan * 1.08, tm, 8, (0, ng, 0))
    dx = x + ng * cao * 0.55
    cau(dx, y, cao, 0.46, lm, 10)
    for j in range(14):                       # tau la: non manh, dai 2.1
        a = j * 6.283 / 14 + random.uniform(-.14, .14)
        o = chop(dx + math.cos(a) * 0.80, y + math.sin(a) * 0.80,
                 cao - 0.26, 0.058, 2.1, lm, 3, a)
        o.rotation_euler[0] = random.uniform(1.78, 2.42)
        o.rotation_euler[2] = a

def cay_chuoi(x, y, cao=3.4, seed=1):
    """Cay chuoi: than mong nuoc + tau la xoe."""
    random.seed(seed + 2600)
    tm = chat(f'cht{seed}', (0.41, 0.47, 0.23), 0.93)
    lm = chat(f'chl{seed}', (0.25, 0.56, 0.16), 0.86)
    tru(x, y, cao*0.5, 0.17, cao, tm, 8)
    for j in range(8):
        a = j * 0.785 + random.uniform(-.2, .2)
        o = chop(x + math.cos(a)*0.52, y + math.sin(a)*0.52, cao*0.94,
                 0.040, 2.0, lm, 3, a)
        o.rotation_euler[0] = random.uniform(1.30, 2.15)
        o.rotation_euler[2] = a

def vuon_chuoi(x0, y0, rong=26, sau=10, n=16, seed=1):
    random.seed(seed + 3100)
    for i in range(n):
        cay_chuoi(x0 + random.uniform(-rong/2, rong/2),
                  y0 + random.uniform(-sau/2, sau/2),
                  random.uniform(2.8, 4.2), seed * 40 + i)

def xe_may(x, y, xoay=0.0, mau=(0.74, 0.17, 0.14)):
    """Xe may dung chong ben duong — hai banh, than, yen, ghi dong."""
    th = chat(f'xb{x:.1f}{y:.1f}', (0.274, 0.274, 0.295), 0.80)
    sn = chat(f'xs{x:.1f}{y:.1f}', mau, 0.58)
    c, s = math.cos(xoay), math.sin(xoay)
    def P(dy, dx=0.0):
        return (x + dx*c - dy*s, y + dx*s + dy*c)
    for dy in (-0.62, 0.62):
        px, py = P(dy)
        tru(px, py, 0.27, 0.27, 0.095, th, 14, (0, math.pi/2, xoay))
    px, py = P(0.0);   khoi(px, py, 0.52, 1.00, 0.24, 0.30, sn, xoay)
    px, py = P(-0.30); khoi(px, py, 0.80, 0.54, 0.28, 0.15, sn, xoay)
    px, py = P(0.60);  tru(px, py, 0.72, 0.035, 0.78, th, 8, (0, 0.20, xoay))
    tru(px, py, 1.06, 0.028, 0.60, th, 8, (0, math.pi/2, xoay))

def thung_nhua(x, y, r=0.33, cao=0.70, mau=(0.16, 0.42, 0.62),
               nam=False, xoay=0.0):
    m = chat(f'tn{x:.1f}{y:.1f}{cao:.2f}', mau, 0.68)
    if nam:
        o = tru(x, y, r, r, cao, m, 14, (0, math.pi/2, xoay))
    else:
        o = tru(x, y, cao/2, r, cao, m, 14)
    return o

def xo_chau(x, y, r=0.24, cao=0.30, mau=(0.78, 0.46, 0.14)):
    return tru(x, y, cao/2, r, cao, chat(f'xc{x:.1f}{y:.1f}', mau, 0.62), 12)

def thung_mi(x, y, z=0.0, n=3, xoay=0.0, mau=(0.82, 0.48, 0.16)):
    """Chong thung mi tom — khoi carton xep len nhau."""
    m = chat(f'tm{x:.1f}{y:.1f}', mau, 0.90)
    for i in range(n):
        khoi(x + (0.05 if i % 2 else -0.04), y, z + 0.17 + i*0.34,
             0.86, 0.56, 0.32, m, xoay + (0.06 if i % 2 else -0.05))

def bao_gao(x, y, xoay=0.0, mau=(0.84, 0.80, 0.66)):
    """Bao gao nam — tru nam ngang, hoi bep."""
    o = tru(x, y, 0.26, 0.26, 0.92, chat(f'bg{x:.1f}{y:.1f}', mau, 0.94),
            12, (0, math.pi/2, xoay))
    o.scale = (1.0, 0.82, 1.0)
    return o

def ke_hang(x, y, rong=3.0, cao=2.0, tang=4, xoay=0.0):
    """Ke hang tap hoa: cac tang van + hang hoa nhieu mau."""
    kg = chat(f'kh{x:.0f}{y:.0f}', (0.46, 0.34, 0.22), 0.90)
    random.seed(int(abs(x)*7 + abs(y)*3) + 77)
    for t in range(tang):
        z = 0.22 + t * (cao / tang)
        khoi(x, y, z, rong, 0.52, 0.05, kg, xoay)
        for i in range(int(rong * 3)):
            hx = x - rong/2 + rong * (i + 0.5) / int(rong * 3)
            khoi(hx, y, z + 0.16, 0.20, 0.22, 0.26,
                 chat(f'hh{t}{i}{x:.0f}', (random.uniform(.45,.92),
                                           random.uniform(.35,.85),
                                           random.uniform(.25,.80)), 0.80), xoay)
    for s in (-1, 1):
        khoi(x + s*rong/2, y, cao/2, 0.07, 0.52, cao + 0.3, kg, xoay)

def cot_dien(x, y, cao=8.0, day_toi=None):
    """Cot dien be tong + xa ngang + su. day_toi: (x,y,z) de keo day sang."""
    be = chat(f'cd{x:.0f}{y:.0f}', (0.70, 0.69, 0.65), 0.95)
    o = tru(x, y, cao/2, 0.16, cao, be, 6)
    o.scale = (1.0, 1.0, 1.0)
    khoi(x, y, cao - 0.6, 1.9, 0.12, 0.10, be)
    khoi(x, y, cao - 1.5, 1.4, 0.12, 0.10, be)
    su = chat(f'su{x:.0f}{y:.0f}', (0.30, 0.30, 0.34), 0.60)
    for dx in (-0.8, 0.0, 0.8):
        tru(x + dx, y, cao - 0.45, 0.07, 0.22, su, 8)
    return (x, y, cao - 0.45)

def day_dien(a, b, vong=0.5, day=0.035, mau=(0.232, 0.232, 0.253)):
    """Mot soi day vong xuong giua — noi hai diem."""
    m = chat(f'dd{a[0]:.1f}{b[0]:.1f}{a[2]:.1f}', mau, 0.75)
    n = 7
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        def P(t):
            return (a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t,
                    a[2] + (b[2]-a[2])*t - vong * math.sin(math.pi * t))
        p0, p1 = P(t0), P(t1)
        mx = [(p0[k] + p1[k]) / 2 for k in range(3)]
        d = Vector((p1[0]-p0[0], p1[1]-p0[1], p1[2]-p0[2]))
        o = tru(mx[0], mx[1], mx[2], day, d.length, m, 6)
        o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()

def quan_ao_phoi(a, b, n=6, seed=1):
    """Quan ao vat tren day — tam vai mong nhieu mau."""
    random.seed(seed + 4100)
    for i in range(n):
        t = (i + 0.5) / n
        x = a[0] + (b[0]-a[0]) * t
        y = a[1] + (b[1]-a[1]) * t
        z = a[2] + (b[2]-a[2]) * t - 0.34 * math.sin(math.pi * t)
        h = random.uniform(0.55, 1.05)
        m = chat(f'qa{seed}{i}', (random.uniform(.30,.92), random.uniform(.30,.88),
                                  random.uniform(.28,.90)), 0.95)
        o = khoi(x, y, z - h/2, random.uniform(0.34, 0.60), 0.035, h, m,
                 random.uniform(-.12, .12))
        o.rotation_euler[1] = random.uniform(-.10, .10)

def coc_tre(x, y, cao=1.5, nghieng=0.25, seed=1):
    random.seed(seed + 5200)
    m = chat(f'ct{seed}', (0.26, 0.23, 0.13), 0.95)
    tru(x, y, cao/2, 0.055, cao, m, 6,
        (random.uniform(-nghieng, nghieng), random.uniform(-nghieng, nghieng), 0))

def dat_nut(x, y, dai=3.0, xoay=0.0, mau=(0.19, 0.16, 0.12)):
    """Vet nut tren mat dat kho — ranh toi manh."""
    khoi(x, y, 0.016, 0.10, dai, 0.014, chat(f'nut{x:.1f}{y:.1f}', mau, 1.0), xoay)

def guong_quat(x, y, xoay=0.6, nghieng=0.42):
    """Guong quat nuoc nuoi tom — dung im, nghieng han mot ben."""
    kh = chat(f'gq{x:.0f}', (0.316, 0.316, 0.327), 0.88)
    ph = chat(f'gp{x:.0f}', (0.28, 0.27, 0.23), 0.90)
    c, s = math.cos(xoay), math.sin(xoay)
    for dx in (-1.5, 1.5):                        # hai phao do
        tru(x + dx*c, y + dx*s, 0.50, 0.22, 2.6, kh, 10,
            (math.pi/2 + 0, 0, xoay + math.pi/2))
    truc = (x, y, 1.05)
    tru(truc[0], truc[1], truc[2], 0.07, 3.4, kh, 8,
        (nghieng, math.pi/2, xoay))
    for j in range(6):                            # canh quat xoay quanh truc
        a = j * 6.283 / 6
        for dx in (-0.95, 0.95):
            px = x + dx*c - math.cos(a) * 0.80 * s
            py = y + dx*s + math.cos(a) * 0.80 * c
            o = khoi(px, py, truc[2] + math.sin(a)*0.80,
                     0.13, 0.46, 0.95, ph, xoay)
            o.rotation_euler[0] = a + nghieng
    tru(x + 1.9*c, y + 1.9*s, 0.95, 0.13, 1.5, kh, 8, (0.9, 0, xoay))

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

def tien_canh_cao(loai='tre', mat_do=1.0, seed=1, cao=(5.6, 8.6)):
    """LOP TIEN CANH CAO — cot loi cua chieu sau.
       O cach may quay 1.5 don vi, khung 'toan' chi rong 0.80 don vi va nam o
       z = 4.4..5.8. Vat tien canh vi the phai: (1) CAO vuot qua 4.4,
       (2) THAT MANH (ban kinh ~0.02) neu khong se bit kin khung,
       (3) nam o RIA: x ~ 0.60 va x ~ 1.32 -> dung hai ben mep khung 'toan'."""
    random.seed(seed + 7700)
    mau_than, mau_la = {
        'tre':  ((0.13, 0.20, 0.06), (0.10, 0.21, 0.05)),
        'la':   ((0.379, 0.295, 0.211), (0.09, 0.19, 0.05)),
        'kho':  ((0.19, 0.16, 0.08), (0.20, 0.17, 0.07)),
        'coc':  ((0.20, 0.17, 0.09), (0.18, 0.15, 0.07)),
        'cot':  ((0.358, 0.358, 0.337), (0.11, 0.17, 0.09)),
    }.get(loai, ((0.13, 0.20, 0.06), (0.10, 0.21, 0.05)))
    tm = chat(f'tcc_t{seed}', mau_than, 0.95)
    lm = chat(f'tcc_l{seed}', mau_la, 0.93)
    for i, x0 in enumerate((0.60, 1.32, -1.18)):
        x = x0 + random.uniform(-.05, .05)
        y = random.uniform(-11.9, -11.0)
        c = random.uniform(*cao)
        ng = random.uniform(-.04, .04)
        tru(x, y, c/2, random.uniform(0.017, 0.026), c, tm, 8, (ng, ng, 0))
        for j in range(int(6 * mat_do)):
            a  = random.uniform(0, 6.28)
            lz = c * random.uniform(0.40, 1.00)
            o = chop(x + math.cos(a) * random.uniform(.03, .13),
                     y + math.sin(a) * random.uniform(.03, .12), lz,
                     random.uniform(0.014, 0.024), random.uniform(0.40, 0.80),
                     lm, 3, a)
            o.rotation_euler[0] = random.uniform(1.15, 2.30)
            o.rotation_euler[2] = a


def tien_canh_theo_may(tu, nhin, ong=40.0, loai='la', seed=1, xa=1.22):
    """Dat vat the ngay truoc ong kinh CUA GOC NAY — khong phai mot cho co dinh.
       Moi goc may o mot cho khac nhau, nen tien canh phai di theo no.
       Tra ve danh sach vat de xoa sau khi render xong goc do."""
    import math
    random.seed(seed * 977 + 31)
    d  = [nhin[i] - tu[i] for i in range(3)]
    n  = math.sqrt(sum(v*v for v in d)) or 1.0
    f  = [v/n for v in d]                                  # huong nhin
    rp = [f[1], -f[0], 0.0]                                # phai (ngang)
    nr = math.sqrt(rp[0]**2 + rp[1]**2) or 1.0
    rp = [rp[0]/nr, rp[1]/nr, 0.0]
    truoc = [tu[i] + f[i]*xa for i in range(3)]            # diem truoc ong kinh
    # Khung hinh RONG bao nhieu tai cho nay? (sensor_fit VERTICAL, cao 36mm)
    # cao khung = xa * 36 / ong ; rong = cao * 1080/1920
    nua = xa * 36.0 / ong * (1080.0 / 1920.0) / 2.0
    cu = set(bpy.data.objects)
    la = chat(f'tcm{seed}', (0.048, 0.078, 0.030), 0.97)
    than = chat(f'tct{seed}', (0.055, 0.042, 0.022), 0.96)
    for ben in (-1, 1):                                     # moc hai ben mep khung
        le = nua * random.uniform(0.66, 0.96)       # sat MEP khung, khong che giua
        bx = truoc[0] + rp[0] * ben * le
        by = truoc[1] + rp[1] * ben * le
        cao = random.uniform(5.0, 8.0)
        # than RAT MANH, neu day se bit kin khung
        tru(bx, by, truoc[2] - 1.0 + cao/2, random.uniform(0.011, 0.018), cao, than, 7)
        for j in range(5):
            a = random.uniform(0, 6.28)
            o = chop(bx + math.cos(a)*random.uniform(.04, .16),
                     by + math.sin(a)*random.uniform(.04, .16),
                     truoc[2] + random.uniform(-0.70, 0.30),         # thap hon
                     0.015, random.uniform(0.48, 0.78), la, 3, a)
            o.rotation_euler[0] = random.uniform(1.0, 2.0)
            o.rotation_euler[2] = a
    return [o for o in bpy.data.objects if o not in cu]


# ---------------------------------------------------------------- anh sang, may quay
def troi_va_nang(gio=11, am=0.34, troi=None):
    """Bau troi CHUP THAT (HDRI Poly Haven CC0) + mat troi gat nhu video mau."""
    kieu = troi or ('sang' if gio < 10 else 'trua' if gio < 15 else 'chieu')
    try:
        kho3d.troi_hdri(kieu, manh=am * 7.0, xoay_do=142)
    except Exception as e:
        print('  (khong nap duoc HDRI, dung troi tinh:', e, ')')
        w = bpy.data.worlds.new('troi'); bpy.context.scene.world = w
        w.use_nodes = True
        n = w.node_tree.nodes; l = w.node_tree.links
        for x in list(n):
            if x.type != 'OUTPUT_WORLD': n.remove(x)
        bt = n.new('ShaderNodeTexSky'); bt.sky_type = 'NISHITA'
        bt.sun_elevation = math.radians(30 + gio * 2.4)
        bt.sun_rotation = math.radians(142); bt.altitude = 0
        bt.air_density = 0.9; bt.dust_density = 0.3
        bg = n.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = am
        l.new(bt.outputs[0], bg.inputs[0])
        l.new(bg.outputs[0], n['World Output'].inputs['Surface'])

    bpy.ops.object.light_add(type='SUN', location=(16, -22, 30))
    s = bpy.context.object.data
    s.energy = float(os.environ.get('NEN_NANG', '1.45'))
    s.angle = math.radians(1.1)      # goc HEP -> bong GAT, vien sac
    _nang = bpy.context.object

    # DEN PHU: tu phia may quay roi toi, xoa vung den dac trong bong,
    # KHONG do bong de khong pha huong nang chinh.
    bpy.ops.object.light_add(type='SUN', location=(-6, -30, 14))
    _phu = bpy.context.object
    _phu.data.energy = float(os.environ.get('NEN_PHU', '0.62'))
    _phu.data.angle = math.radians(34)                # goc RONG -> anh sang mem
    _phu.data.use_shadow = False
    _phu.rotation_euler = (math.radians(62), 0, math.radians(-16))
    bpy.context.view_layer.objects.active = _nang
    bpy.context.object.rotation_euler = (math.radians(50), 0, math.radians(38))

def may_quay(nhin=(0, 0, 2.4), tu=(0, -26, 9), ong=42, mo_tu=1.4, lay_net=None):
    bpy.ops.object.camera_add(location=tu)
    c = bpy.context.object
    bpy.context.scene.camera = c
    d = Vector(nhin) - Vector(tu)
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = ong
    c.data.sensor_fit = 'VERTICAL'      # kho doc: chieu CAO moi la 36mm
    c.data.sensor_height = 36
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
    e.taa_render_samples = 64 if nhanh else 160
    for t, v in (('use_shadows', True), ('use_raytracing', True),
                 ('use_bokeh_jittered', False), ('use_volumetric_shadows', True)):
        if hasattr(e, t): setattr(e, t, v)
    if hasattr(e, 'bokeh_max_size'): e.bokeh_max_size = 140   # cho phep mo MANH
    s.view_settings.view_transform = 'AgX'
    s.view_settings.look = 'AgX - Medium High Contrast'
    s.view_settings.exposure = float(os.environ.get('NEN_EXP', '0.58'))
    s.view_settings.gamma = 1.0
    # tang do bao hoa cho mau tuoi nhu phim hoat hinh
    s.use_nodes = True
    nt = s.node_tree
    for n in list(nt.nodes):
        if n.type not in ('R_LAYERS', 'COMPOSITE'): nt.nodes.remove(n)
    rl, cp = nt.nodes['Render Layers'], nt.nodes['Composite']
    hs = nt.nodes.new('CompositorNodeHueSat'); hs.inputs['Saturation'].default_value = float(os.environ.get('NEN_SAT', '1.16'))
    nt.links.new(rl.outputs['Image'], hs.inputs['Image'])
    # CAN BANG MAU AM — do duoc tren kenh mau: R - B = +56
    cb = nt.nodes.new('CompositorNodeColorBalance')
    cb.correction_method = 'LIFT_GAMMA_GAIN'
    cb.gain  = (1.09, 1.01, 0.91)      # vung sang: am nhe, khong giet troi
    cb.gamma = (1.03, 1.00, 0.96)      # vung giua: am rat nhe
    _lf = float(os.environ.get('NEN_LIFT', '0.160'))
    cb.lift  = (_lf, _lf * 0.90, _lf * 0.70)   # nang bong toi len, khong den dac
    nt.links.new(hs.outputs['Image'], cb.inputs['Image'])
    nt.links.new(cb.outputs['Image'], cp.inputs['Image'])
    bpy.ops.render.render(write_still=True)

# ---------------------------------------------------------------- bon boi canh
def lang_que():
    mat_dat((0.235, 0.430, 0.125), mau2=(0.310, 0.520, 0.170))
    for i, (x, y, c) in enumerate(((-13, 16, 1.1), (-2, 21, 1.0), (11, 17, 1.05),
                                   (22, 25, .95), (-24, 24, .9))):
        nha_tranh(x, y, random.uniform(-.3, .3), c)
    for i, (x, y) in enumerate(((-19, 7), (-11, 10), (16, 8), (25, 12), (-28, 13))):
        bui_tre(x, y, 7.6, 10, i)
    for i, (x, y) in enumerate(((-7, 12), (7, 13), (20, 6), (-24, 5))):
        cay_that(x, y, co=1.0)
    dai_cay_xa(y=150, dai=460, n=72, cao=(7, 12), seed=5, chim=0.30)
    dai_cay_xa(y=232, dai=620, n=56, cao=(9, 15), seed=6, chim=0.52)
    random.seed(411)
    for i in range(30):          # co THAT co anh be mat
        co_that(random.uniform(-26, 26), random.uniform(-2, 27),
                co=random.uniform(0.8, 1.7))
    for i in range(14):          # bui THAT
        bui_that(random.uniform(-27, 27), random.uniform(1, 26),
                 co=random.uniform(0.7, 1.5))
    for i in range(46):          # tum co dung bang ma, xen ke
        co_lac(random.uniform(-26, 26), random.uniform(-3, 26),
               random.uniform(.5, 1.3), 7, i + 400)
    # loi mon dat di qua lang
    khoi(0, 9, 0.03, 3.1, 70, 0.05, (vai.vai('dat', lap=9.0, dam_go=1.2) if vai.co_vai('dat') else chat('mon', (0.33, 0.27, 0.19), 0.98)), 0.08)
    # tat: tien_canh('tre', 1.0, 1)
    troi_va_nang(11, 0.53)

def ven_song():
    mat_dat((0.520, 0.470, 0.345))
    nuoc(23)
    for i, (x, y) in enumerate(((-16, 40), (-4, 44), (13, 41), (26, 46))):
        nha_tranh(x, y, random.uniform(-.3, .3), .9)
    for i, (x, y) in enumerate(((-22, 34), (-9, 36), (10, 35), (24, 38))):
        bui_tre(x, y, 6.8, 8, i + 20)
    for i, (x, y) in enumerate(((-13, 8), (16, 6), (-26, 11))):
        cay_that(x, y, co=1.0)
    for i in range(9):
        da(random.uniform(-26, 26), random.uniform(2, 14), random.uniform(.4, 1.0), i)
    for i, (x, y, c, r) in enumerate(((-34, 92, 28, 24), (12, 104, 36, 30), (52, 94, 26, 22))):
        nui_xa(x, y, c, r)
    for i in range(42):
        co_lac(random.uniform(-26, 26), random.uniform(-3, 16),
               random.uniform(.5, 1.3), 6, i + 500)
    # tat: tien_canh('co', 1.0, 2)
    troi_va_nang(10, 0.53)

def thanh_pho():
    """Pho Viet Nam: nha ong SAN SAT hai ben, bien hieu kin mat tien,
       day dien chang chit, xe may do via he. Nhin la biet ngay khong phai que."""
    mat_dat((0.355, 0.375, 0.420))
    random.seed(9)

    MAU_NHA = [(0.80, 0.78, 0.74), (0.70, 0.73, 0.78), (0.78, 0.70, 0.62),
               (0.66, 0.70, 0.73), (0.76, 0.74, 0.64), (0.62, 0.66, 0.70)]
    # Nhin doc pho, 26 bien hieu xep chong nhau thanh MOT DAI mau.
    # Nen phan lon phai TRUNG TINH, chi vai cai co mau, va mau cung phai diu.
    MAU_BIEN = [(0.72, 0.70, 0.66), (0.64, 0.63, 0.60), (0.78, 0.76, 0.71),
                (0.58, 0.57, 0.55), (0.70, 0.68, 0.63), (0.66, 0.65, 0.62),
                (0.52, 0.30, 0.24), (0.26, 0.34, 0.46), (0.56, 0.46, 0.24)]

    # ---- hai day nha ONG sat nhau, chay lui ve xa: tao HEM PHO ----
    for ben in (-1, 1):
        x0 = ben * 7.4
        for i in range(13):
            y = 9.0 + i * 4.6 + random.uniform(-0.4, 0.4)
            rong = random.uniform(3.6, 4.4)
            tang = random.randint(3, 7)
            cao_t = random.uniform(2.9, 3.5)
            m = random.choice(MAU_NHA)
            # than nha
            khoi(x0 + ben * rong * 0.5, y, tang * cao_t / 2,
                 rong, 4.3, tang * cao_t / 2, chat(f'np{ben}{i}', m, 0.86))
            # mat tien tang tret: cua kinh toi
            khoi(x0 - ben * 0.06, y, 1.5, 0.12, 3.6, 1.5,
                 chat(f'nk{ben}{i}', (0.11, 0.16, 0.20), 0.30))
            # BIEN HIEU nam ngang tren cua — thu lam pho ra pho
            khoi(x0 - ben * 0.16, y, 3.5, 0.10, 3.4, 0.46,
                 chat(f'nb{ben}{i}', random.choice(MAU_BIEN), 0.80))
            # ban cong tung tang, co lan can
            for t in range(1, tang):
                z = t * cao_t + 0.9
                khoi(x0 - ben * 0.42, y, z, 0.42, 3.2, 0.09,
                     chat(f'nbc{ben}{i}{t}', (0.52, 0.54, 0.55), 0.88))
                khoi(x0 - ben * 0.80, y, z + 0.44, 0.06, 3.2, 0.44,
                     chat(f'nlc{ben}{i}{t}', (0.40, 0.43, 0.46), 0.82))
                if random.random() < 0.30:          # quan ao / do phoi ban cong
                    khoi(x0 - ben * 0.60, y + random.uniform(-1.2, 1.2),
                         z + 0.70, 0.06, 0.38, 0.34,
                         chat(f'nq{ben}{i}{t}', random.choice(
                             [(0.58,0.34,0.30),(0.34,0.40,0.52),(0.80,0.78,0.72),
                              (0.68,0.66,0.60)]), 0.95))
            # may lanh gan tuong
            if random.random() < 0.6:
                khoi(x0 - ben * 0.46, y + 1.4, cao_t * random.randint(1, 2) + 1.4,
                     0.34, 0.48, 0.30, chat(f'nml{ben}{i}', (0.80,0.80,0.78), 0.84))

    # ---- duong nhua + vach ke giua + VIA HE co go ----
    khoi(0, 30, 0.02, 6.6, 60, 0.04, chat('duong', (0.215, 0.225, 0.245), 0.92))
    for i in range(22):
        khoi(0, 2 + i * 3.4, 0.055, 0.20, 1.15, 0.03,
             chat(f'vach{i}', (0.88, 0.88, 0.82), 0.80))
    for ben in (-1, 1):                       # go via he
        khoi(ben * 6.9, 30, 0.16, 0.55, 60, 0.16,
             chat(f'vh{ben}', (0.56, 0.57, 0.56), 0.90))

    # ---- cot dien + DAY DIEN chang chit: dau an pho Viet ----
    cot = []
    for ben in (-1, 1):
        for i in range(7):
            y = 10.0 + i * 8.4
            c = (ben * 6.6, y, 8.6)
            cot_dien(ben * 6.6, y, cao=8.6)
            cot.append(c)
    for ben in (-1, 1):
        day = [c for c in cot if (c[0] < 0) == (ben < 0)]
        for a, b in zip(day, day[1:]):
            for k in range(4):                 # nhieu day, vong khac nhau
                day_dien((a[0] + k*0.11 - 0.16, a[1], a[2] - k*0.26),
                         (b[0] + k*0.11 - 0.16, b[1], b[2] - k*0.26),
                         vong=0.42 + k*0.12, day=0.028)
    for i in range(0, 6, 2):                   # day bang ngang qua duong
        day_dien((-6.6, 12 + i*8.4, 8.3), (6.6, 12 + i*8.4, 8.3), vong=0.95, day=0.030)

    # ---- xe may do doc via he ----
    for ben in (-1, 1):
        for i in range(9):
            if random.random() < 0.72:
                xe_may(ben * 6.0, 11 + i * 4.2 + random.uniform(-0.8, 0.8),
                       xoay=random.uniform(-0.2, 0.2) + (0 if ben > 0 else 3.14),
                       mau=random.choice([(0.72,0.16,0.13), (0.14,0.16,0.20),
                                          (0.16,0.34,0.58), (0.78,0.74,0.70)]))

    # ---- vai cay troc lap tren via he, khong xanh muot nhu que ----
    for x, y in ((-6.2, 16), (6.2, 24), (-6.2, 34), (6.2, 44)):
        cay_that(x, y, co=0.82)

    os.environ['NEN_PHU'] = '1.35'      # pho: nha cao che nang, phai bu manh
    os.environ['NEN_NANG'] = '0.78'     # ha nang chinh cho bong bot gat
    troi_va_nang(12, 0.86)              # troi moi truong CAO -> khong con mang den
    os.environ.pop('NEN_PHU', None); os.environ.pop('NEN_NANG', None)

def ruong():
    mat_dat((0.360, 0.520, 0.180))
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
        cay_that(x, y, co=1.0)
    for i, (x, y, c, r) in enumerate(((-30, 86, 27, 23), (16, 96, 33, 27), (56, 88, 25, 21))):
        nui_xa(x, y, c, r)
    # tat: tien_canh('co', 1.2, 4)
    troi_va_nang(9, 0.56)

# ---------------------------------------------------------------- nam boi canh moi
# LUU Y CHUNG (do duoc tu lan render thu dau tien):
#  - khung 'toan' rong khoang x = -5..+7 o cho nhan vat dung -> vat gi muon
#    thay phai nam trong do, dat xa hon la ra ngoai khung.
#  - mai hien dua ra truoc se CHE KIN mat tien; phai nang mai len cho mep mai
#    cao hon dinh tuong trong khung.
#  - be tong / ton / nuoc de bi chay trang: mau goc giu duoi 0.50.

def dau_cau():
    """Dau mot cay cau be tong bac qua song mien Tay.
       LOP 1 tien canh tre mo | 2 nguoi dung dau cau | 3 quan nuoc, xe may,
       bang go | 4 than cau vuot song | 5 ran dua bo xa + dai cay chan troi."""
    mat_dat((0.340, 0.335, 0.295), mau2=(0.420, 0.410, 0.355))
    random.seed(31)
    be  = chat('be_tong',  (0.348, 0.341, 0.320), 0.96)
    be2 = chat('be_tong2', (0.185, 0.182, 0.168), 0.94)
    lc  = chat('lan_can',  (0.26, 0.255, 0.24), 0.92)

    # --- mat song: chi phu tu y=24 tro ra, bo gan van la dat
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 320, 0.22))
    o = bpy.context.object; o.scale = (640, 580, 1)
    mn = chat('nuoc_song', (0.11, 0.22, 0.26), 0.16)
    mn.node_tree.nodes['Principled BSDF'] \
      .inputs['Specular IOR Level'].default_value = 0.72
    gan(o, mn)
    khoi(0, 112, 0.50, 320, 44, 1.0, chat('bo_xa', (0.22, 0.28, 0.14), 0.96))
    for cx, cw in ((33.0, 56.0), (-38.0, 60.0)):        # song an sat hai ben duong dan
        bpy.ops.mesh.primitive_plane_add(size=1, location=(cx, 4, 0.20))
        o2 = bpy.context.object; o2.scale = (cw, 50, 1); gan(o2, mn)

    # --- than cau: doan dau bang mat dat, roi vuot len cao dan
    khoi(0, 2, 0.20, 5.0, 38, 0.40, be)                 # duong dan len cau
    doan = [(22, 0.40), (29, 0.95), (37, 1.75), (46, 2.55),
            (57, 3.20), (70, 3.65), (86, 3.80)]
    for i in range(len(doan) - 1):
        (y0, z0), (y1, z1) = doan[i], doan[i+1]
        o = khoi(0, (y0+y1)/2, (z0+z1)/2, 5.0, (y1-y0) * 1.22, 0.42, be2)
        o.rotation_euler[0] = -math.atan2(z1 - z0, y1 - y0)
    for i in range(len(doan) - 1):                      # vach hong cau -> lien khoi
        (y0, z0), (y1, z1) = doan[i], doan[i+1]
        for sx in (-2.54, 2.54):
            o = khoi(sx, (y0+y1)/2, (z0+z1)/2 - 0.20, 0.20, (y1-y0) * 1.22, 0.40, be2)
            o.rotation_euler[0] = -math.atan2(z1 - z0, y1 - y0)
    khoi(0, 2, -0.05, 5.4, 38, 0.52, be)                # vai duong dan
    for y, z in doan[1:]:                               # tru cau cam xuong nuoc
        for sx in (-1.7, 1.7):
            tru(sx, y, z/2 - 0.2, 0.34, z + 0.8, be, 8)

    def cao_cau(y):
        z = 0.40
        for (y0, z0), (y1, z1) in zip(doan[:-1], doan[1:]):
            if y0 <= y <= y1:
                z = z0 + (z1 - z0) * (y - y0) / (y1 - y0)
        return z
    for sx in (-2.46, 2.46):                            # lan can hai ben
        for i in range(34):
            y = 1 + i * 2.6
            z = cao_cau(y)
            tru(sx, y, z + 0.52, 0.06, 1.05, lc, 6)
            if i:
                yp = 1 + (i-1) * 2.6
                zm = (z + cao_cau(yp)) / 2
                for dz, dr in ((0.98, 0.09), (0.60, 0.065)):
                    oo = khoi(sx, (y + yp)/2, zm + dz, dr, 2.64, 0.09, lc)
                    oo.rotation_euler[0] = -math.atan2(z - cao_cau(yp), 2.6)

    # --- quan nuoc mai ton ben trai dau cau (phai nam trong khung: x > -6.5)
    QX, QY = -4.8, 15.0
    mai_ton(QX, QY + 0.4, 3.80, 4.6, 5.2, (0.16, 0.18, 0.175), 0.12, 7)
    bpy.ops.object.light_add(type='AREA', location=(QX, QY - 3.4, 2.5))
    ql = bpy.context.object.data
    ql.energy = 240; ql.size = 5.0; ql.color = (1.0, 0.93, 0.82)
    bpy.context.object.rotation_euler = (math.radians(92), 0, 0)
    khoi(QX, QY + 2.6, 1.35, 4.6, 0.14, 2.70,
         vatlieu.tuong_vua('tq', (0.52, 0.50, 0.42)))
    for cx in (QX - 2.4, QX + 2.4):
        cot_go(cx, QY - 2.0, 3.15, 0.10)
        cot_go(cx, QY + 2.6, 3.15, 0.10)
    khoi(QX, QY - 0.4, 0.78, 1.9, 1.0, 0.10, vatlieu.go('ban_q', (0.40, 0.27, 0.15)))
    for dx, dy in ((-.82,-.40), (.82,-.40), (-.82,.40), (.82,.40)):
        tru(QX + dx, QY - 0.4 + dy, 0.36, 0.05, 0.72,
            chat('chan_b', (0.34, 0.24, 0.14)), 6)
    for i, (sx, sy) in enumerate(((QX - 1.5, QY - 1.4), (QX + 1.4, QY - 1.5))):
        gm = chat(f'ghe_q{i}', (0.14, 0.34, 0.44), 0.70)
        khoi(sx, sy, 0.22, 0.44, 0.44, 0.08, gm, random.uniform(0, 1.2))
        for dx, dy in ((-.16,-.16), (.16,-.16), (-.16,.16), (.16,.16)):
            tru(sx+dx, sy+dy, 0.11, 0.028, 0.22, gm, 6)
    khoi(QX + 1.9, QY + 1.4, 0.60, 0.8, 0.8, 1.20,
         chat('tu_kinh', (0.34, 0.44, 0.46), 0.26))

    # --- xe may dung ben me duong (ben trai, ngoai vung nhan vat)
    xe_may(-3.6, 12.4, 0.24, (0.48, 0.12, 0.10))
    xe_may(-4.4, 13.9, -0.32, (0.11, 0.14, 0.19))
    xe_may(-3.3, 10.8, 0.50, (0.14, 0.30, 0.46))

    # --- tam bang go cam coc ben phai
    bg = vatlieu.go('bang_go', (0.42, 0.29, 0.16))
    for dx in (-0.62, 0.62):
        tru(3.5 + dx, 11.0, 0.80, 0.055, 1.60, bg, 6)
    khoi(3.5, 11.0, 1.74, 1.72, 0.08, 0.98, bg, 0.05)
    khoi(3.5, 10.93, 1.74, 1.44, 0.03, 0.64, chat('chu_bang', (0.50, 0.48, 0.40), 0.95))

    # --- ran dua bo ben kia + dai cay chan troi
    for i in range(13):
        cay_dua(-54 + i * 9.0 + random.uniform(-2.2, 2.2),
                104 + random.uniform(-9, 11),
                random.uniform(8.5, 13.0), seed=i + 60)
    for i, (x, y) in enumerate(((-13, 19), (11, 17))):
        cay_that(x, y, co=1.0)
    for i in range(10):
        bui_that(random.choice([-1, 1]) * random.uniform(3.6, 9.5),
                 random.uniform(2, 19),
                 co=random.uniform(0.7, 1.4))
    for i in range(30):                      # co chi moc o dat, khong moc tren cau
        co_lac(random.choice([-1, 1]) * random.uniform(3.4, 10.0),
               random.uniform(-8, 20), random.uniform(.5, 1.2), 7, i + 1200)
    dai_cay_xa(y=170, dai=520, n=66, cao=(8, 14), seed=21, chim=0.50)
    dai_cay_xa(y=252, dai=700, n=50, cao=(10, 16), seed=22, chim=0.53)

    # tat: tien_canh('la', 1.1, 11)
    # tat: tien_canh_cao('tre', 1.0, 11)
    troi_va_nang(10, 0.53)


def quan_hanh():
    """Quan tap hoa nho o que, nhin tu ngoai san vao.
       LOP 1 la tien canh mo | 2 nguoi giua san | 3 thung mi, bao gao, phan go
       | 4 quan mai ton cua cuon keo len nua | 5 nha hang xom + dai cay xa."""
    mat_dat((0.215, 0.395, 0.135), mau2=(0.290, 0.480, 0.185))
    random.seed(52)
    tuong = vatlieu.tuong_vua('tq_tuong', (0.56, 0.54, 0.46))
    QX, QY = -1.0, 20.5                      # tam quan; san giua van trong

    # --- MAT TIEN CAO VUOT MAI (kieu quan ven duong).
    #     Do duoc o lan render truoc: may quay o z=5.2 nhin xuong, BAT CU mai
    #     nao dua ra truoc cung che kin mat tien. Vi the mai ton lui han ve
    #     sau, con mat tien xay cao hon mai -> cua cuon va hang luon nhin thay.
    FY = QY - 2.6
    khoi(QX, QY + 3.2, 1.90, 10.0, 0.26, 3.80, tuong)          # tuong sau
    for s2 in (-1, 1):                                          # hai tuong hong
        khoi(QX + s2 * 4.9, QY + 0.4, 1.90, 0.26, 6.0, 3.80, tuong)
    khoi(QX, QY + 0.4, 0.06, 10.0, 6.0, 0.14,
         chat('nen_q', (0.24, 0.23, 0.20), 0.95))
    mai_ton(QX, QY + 0.6, 4.05, 10.6, 6.4, (0.30, 0.33, 0.32), 0.10, 9)

    # ke hang + den trong quan
    ke_hang(QX - 2.5, QY + 2.2, 4.0, 2.2, 4)
    ke_hang(QX + 2.7, QY + 2.2, 3.4, 2.0, 4)
    bpy.ops.object.light_add(type='POINT', location=(QX, QY - 0.6, 3.0))
    dl = bpy.context.object.data
    dl.energy = 620; dl.color = (1.0, 0.86, 0.62); dl.shadow_soft_size = 0.9

    # mat tien: hai manh tuong hai ben + mang tren, chua o giua lam cua cuon
    for dx, w in ((-3.55, 2.9), (3.55, 2.9)):
        khoi(QX + dx, FY, 2.45, w, 0.26, 4.90, tuong)
    khoi(QX, FY, 3.78, 4.3, 0.26, 2.24, tuong)                 # mang tren cua
    khoi(QX, FY - 0.16, 4.28, 10.2, 0.10, 0.84,                # bien hieu
         chat('bien_q', (0.46, 0.14, 0.11), 0.80))
    khoi(QX, FY - 0.16, 4.28, 7.0, 0.04, 0.34,
         chat('chu_bien', (0.74, 0.70, 0.56), 0.90))
    cc = chat('cua_cuon', (0.26, 0.30, 0.30), 0.48)
    for i in range(7):                                          # cua cuon keo len nua
        khoi(QX, FY - 0.08, 1.60 + i * 0.105, 4.15, 0.08, 0.085, cc)
    khoi(QX, FY - 0.08, 2.40, 4.35, 0.15, 0.30, cc)
    for sx in (-2.15, 2.15):
        khoi(QX + sx, FY - 0.12, 1.30, 0.14, 0.12, 2.60, cc)
    khoi(QX, FY - 0.70, 0.12, 4.6, 1.2, 0.22,
         chat('nguong', (0.30, 0.29, 0.26), 0.94))
    khoi(QX - 3.55, FY - 0.10, 2.35, 1.5, 0.10, 1.25,          # cua so ben trai
         chat('cs_quan', (0.14, 0.20, 0.22), 0.40))
    for k in range(5):
        khoi(QX - 4.25 + k * 0.35, FY - 0.16, 2.35, 0.06, 0.05, 1.25,
             chat(f'song_q{k}', (0.26, 0.24, 0.20), 0.90))
    khoi(QX + 3.55, FY - 0.14, 2.20, 1.1, 0.05, 1.50,          # ap phich quang cao
         chat('ap_phich', (0.40, 0.46, 0.18), 0.88))

    # --- hang bay truoc cua (chua trong o giua san)
    thung_mi(-4.4, 15.6, 0.0, 3, 0.18)
    thung_mi(-3.1, 16.0, 0.0, 2, -0.22, (0.60, 0.48, 0.16))
    bao_gao(2.3, 16.1, 0.15)
    bao_gao(3.2, 15.7, -0.22, (0.52, 0.50, 0.40))
    bao_gao(2.8, 16.7, 0.40)
    thung_nhua(-5.3, 14.8, 0.33, 0.70, (0.12, 0.32, 0.48))
    xo_chau(4.2, 15.4, 0.26, 0.32, (0.56, 0.30, 0.10))

    # --- phan go + cot dien ben phai
    pg = vatlieu.go('phan_go', (0.40, 0.28, 0.16))
    khoi(4.9, 12.0, 0.46, 2.4, 1.5, 0.12, pg, 0.10)
    for dx, dy in ((-1.05,-.62), (1.05,-.62), (-1.05,.62), (1.05,.62)):
        tru(4.9 + dx, 12.0 + dy, 0.21, 0.07, 0.42, pg, 6)
    khoi(4.6, 11.7, 0.60, 0.5, 0.5, 0.16, chat('non_la', (0.52, 0.44, 0.24), 0.92))
    dinh = cot_dien(6.6, 16.5, 8.4)
    day_dien(dinh, (6.6 - 26, 19.0, 7.0), 0.9)
    day_dien(dinh, (6.6 + 20, 11.0, 7.2), 0.8)
    day_dien(dinh, (QX + 4.4, QY - 5.4, 4.0), 0.45)

    # --- hau canh: nha hang xom, cay, dai cay xa
    nha_tranh(-13, 37, 0.22, 0.95)
    nha_tranh(12, 40, -0.30, 1.0)
    for i, (x, y) in enumerate(((-9.5, 30), (9.0, 31), (-12.0, 21))):
        cay_that(x, y, co=1.0)
    for i, (x, y) in enumerate(((-8.5, 17), (8.0, 19)), start=40):
        bui_tre(x, y, 7.6, 9, i)
    vuon_chuoi(-16, 33, 12, 8, 8, 9)
    for i in range(12):
        bui_that(random.uniform(-10, 10), random.uniform(4, 22),
                 co=random.uniform(0.7, 1.4))
    for i in range(30):
        co_lac(random.uniform(-10, 10), random.uniform(-8, 22),
               random.uniform(.4, 1.0), 6, i + 1400)
    dai_cay_xa(y=130, dai=460, n=62, cao=(7, 12), seed=23, chim=0.49)
    dai_cay_xa(y=210, dai=640, n=48, cao=(9, 15), seed=24, chim=0.53)

    # tat: tien_canh('la', 0.9, 12)
    # tat: tien_canh_cao('la', 1.0, 12)
    troi_va_nang(13, 0.51)


def hien_nha():
    """Hien truoc can nha cap bon mai ngoi o que.
       LOP 1 co cao tien canh mo | 2 nguoi dung san dat | 3 chong tre, chum
       nuoc, ghe nhua, day phoi | 4 hien nha + bac them | 5 vuon chuoi + dai cay."""
    mat_dat((0.225, 0.410, 0.140), mau2=(0.300, 0.495, 0.190))
    random.seed(73)
    tuong = vatlieu.tuong_vua('hn_tuong', (0.60, 0.58, 0.50))
    ngoi  = vatlieu.mai_ngoi('hn_mai', (0.40, 0.19, 0.13))
    HY = 23.0

    # --- than nha + mai ngoi hai doc, NOC CAO de nhin ra hinh ngoi nha
    khoi(0, HY, 1.75, 11.5, 7.0, 3.50, tuong)
    for s in (-1, 1):
        o = khoi(0, HY + s * 2.0, 4.50, 12.4, 4.8, 0.24, ngoi)
        o.rotation_euler[0] = s * 0.50
    khoi(0, HY, 5.42, 12.4, 0.34, 0.22, ngoi)                 # noc
    for s in (-1, 1):                                          # dau hoi hai ben
        khoi(s * 5.75, HY, 2.95, 0.22, 6.6, 2.4, tuong)
    # cua + cua so mat truoc
    khoi(0, HY - 3.56, 1.20, 1.9, 0.10, 2.40,
         vatlieu.go('hn_cua', (0.33, 0.20, 0.12)))
    for sx in (-3.7, 3.7):
        khoi(sx, HY - 3.56, 1.95, 1.5, 0.10, 1.30,
             chat('hn_cs', (0.16, 0.22, 0.24), 0.40))
        khoi(sx, HY - 3.62, 1.95, 1.6, 0.05, 0.08,
             vatlieu.go('song_cs', (0.34, 0.22, 0.12)))
    # mai hien: NANG len 3.9, dua ra vua phai -> van thay mat tien
    o = khoi(0, HY - 5.1, 3.90, 11.6, 4.0, 0.20, ngoi); o.rotation_euler[0] = 0.20
    for cx in (-4.4, 4.4):
        cot_go(cx, HY - 6.7, 3.70, 0.13, (0.36, 0.25, 0.15))
    # bac them (ngoai vung nhan vat, y > 17)
    for i, (dy, w) in enumerate(((0.0, 5.0), (0.60, 5.8))):
        khoi(0, HY - 4.9 + dy, 0.42 - i * 0.20, w, 0.60, 0.22,
             chat(f'them{i}', (0.44, 0.42, 0.38), 0.93))
    khoi(0, HY - 3.1, 0.52, 10.0, 2.6, 0.14,
         chat('nen_hien', (0.29, 0.28, 0.25), 0.93))
    # den hat nhe vao hien -> mat tien khong chim hoan toan trong bong mai
    bpy.ops.object.light_add(type='AREA', location=(0, HY - 6.4, 2.9))
    hl = bpy.context.object.data
    hl.energy = 380; hl.size = 9.0; hl.color = (1.0, 0.94, 0.84)
    bpy.context.object.rotation_euler = (math.radians(92), 0, 0)

    # --- chong tre + chum nuoc: keo HAN ra ngoai bong mai hien
    ctm = vatlieu.than_tre('chong')
    khoi(-4.6, 12.6, 0.52, 2.3, 1.3, 0.10, ctm, 0.12)
    for i in range(9):
        khoi(-5.65 + i * 0.26, 12.6, 0.58, 0.10, 1.26, 0.05, ctm, 0.12)
    for dx, dy in ((-1.0,-.55), (1.0,-.55), (-1.0,.55), (1.0,.55)):
        tru(-4.6 + dx, 12.6 + dy, 0.24, 0.055, 0.48, ctm, 6)
    cm = chat('chum', (0.21, 0.14, 0.10), 0.88)
    o = cau(4.2, 14.6, 0.62, 0.72, cm, 16); o.scale = (1, 1, 0.92)
    tru(4.2, 14.6, 1.20, 0.44, 0.16, cm, 16)
    tru(4.2, 14.6, 1.26, 0.40, 0.05, chat('nuoc_chum', (0.14, 0.26, 0.28), 0.14), 16)
    khoi(5.1, 14.1, 0.14, 0.42, 0.42, 0.28, chat('gao_mua', (0.48, 0.33, 0.14), 0.80))

    # --- day phoi quan ao: lech han sang phai
    cot_go(2.9, 10.6, 2.8, 0.08, (0.36, 0.25, 0.15))
    cot_go(7.6, 11.4, 2.8, 0.08, (0.36, 0.25, 0.15))
    day_dien((2.9, 10.6, 2.7), (7.6, 11.4, 2.7), 0.22, 0.025, (0.50, 0.48, 0.42))
    quan_ao_phoi((2.9, 10.6, 2.7), (7.6, 11.4, 2.7), 5, 7)

    # --- ghe nhua
    for i, (gx, gy, gm) in enumerate(((2.9, 13.0, (0.46, 0.14, 0.11)),
                                      (-2.9, 12.4, (0.11, 0.30, 0.40)),
                                      (-3.9, 10.6, (0.46, 0.37, 0.10)))):
        m = chat(f'ghe{i}', gm, 0.62)
        khoi(gx, gy, 0.26, 0.44, 0.44, 0.07, m, random.uniform(0, 1.3))
        khoi(gx, gy + 0.19, 0.50, 0.42, 0.06, 0.42, m)
        for dx, dy in ((-.16,-.16), (.16,-.16), (-.16,.16), (.16,.16)):
            tru(gx+dx, gy+dy, 0.13, 0.026, 0.26, m, 6)

    # --- hang rao thap chay ngang truoc san, chua cong giua
    hr = vatlieu.go('hang_rao', (0.38, 0.28, 0.16))
    for i in range(26):
        x = -13 + i * 1.05
        if abs(x) < 1.9: continue
        tru(x, 4.6 + random.uniform(-.12, .12), 0.46, 0.055,
            0.92 + random.uniform(-.08, .12), hr, 6,
            (0, random.uniform(-.05, .05), 0))
    for seg_x, seg_w in ((-7.4, 11.0), (7.4, 11.0)):
        for z in (0.80, 0.46):
            khoi(seg_x, 4.6, z, seg_w, 0.05, 0.07, hr)

    # --- vuon chuoi HAI BEN nha (trong khung) + dai cay xa
    for i in range(9):
        cay_chuoi(-10.0 + random.uniform(-3, 3), 27 + random.uniform(-4, 5),
                  random.uniform(4.2, 6.0), 300 + i)
    for i in range(9):
        cay_chuoi(10.0 + random.uniform(-3, 3), 29 + random.uniform(-4, 5),
                  random.uniform(4.2, 6.0), 330 + i)
    for i, (x, y) in enumerate(((-11.5, 22), (11.0, 21))):
        bui_tre(x, y, 7.6, 9, i + 70)
    for i in range(14):
        bui_that(random.uniform(-10, 10), random.uniform(6, 20),
                 co=random.uniform(0.7, 1.4))
    for i in range(40):
        co_lac(random.uniform(-11, 11), random.uniform(-8, 20),
               random.uniform(.4, 1.1), 7, i + 1600)
    dai_cay_xa(y=120, dai=460, n=64, cao=(7, 13), seed=25, chim=0.50)
    dai_cay_xa(y=205, dai=640, n=48, cao=(9, 15), seed=26, chim=0.53)

    # tat: tien_canh('co', 1.0, 13)
    # tat: tien_canh_cao('tre', 1.0, 13)
    troi_va_nang(9, 0.65)


def phong_tro():
    """Day phong tro cong nhan, nhin doc theo hanh lang hep.
       LOP 1 co tien canh mo | 2 nguoi trong hanh lang | 3 cua ton xanh hai ben
       | 4 tuong cuoi day co cong | 5 khoi nha cao tang xa + dai cay mo."""
    mat_dat((0.190, 0.200, 0.225), mau2=(0.245, 0.255, 0.280))
    random.seed(88)
    gach = vatlieu.tuong_vua('pt_gach', (0.34, 0.20, 0.15))
    ton  = chat('pt_ton', (0.14, 0.34, 0.28), 0.58)
    xi   = chat('pt_xi',  (0.17, 0.168, 0.162), 0.95)
    tonm = (0.264, 0.274, 0.270)

    khoi(0, 17, 0.06, 7.0, 64, 0.14, xi)                  # nen hanh lang
    for s in (-1, 1):                                     # ranh thoat nuoc hai ben
        khoi(s * 3.1, 17, 0.11, 0.5, 64, 0.05,
             chat(f'ranh{s}', (0.337, 0.337, 0.327), 1.0))

    # --- hai buc tuong gach tho CAO 4.4 -> may quay o trong hanh lang
    for s in (-1, 1):
        for i in range(10):
            y = -10 + i * 6.0
            khoi(s * 3.6, y, 2.20, 0.34, 6.02, 4.40, gach)
        khoi(s * 3.6, 17, 4.50, 0.46, 64, 0.20, xi)       # dam be tong tren tuong
        mai_ton(s * 3.3, 17, 4.62, 3.2, 64, tonm, 0.0, 1)

    # --- cua ton xanh, hai ben so le nhau
    for s, ys in ((-1, (-6, 0, 6, 12, 18, 24, 30, 36, 42)),
                  (1,  (-3, 3, 9, 15, 21, 27, 33, 39, 45))):
        for y in ys:
            khoi(s * 3.40, y, 1.10, 0.10, 1.25, 2.20, ton)
            for k in range(6):                            # nan cua
                khoi(s * 3.33, y - 0.52 + k * 0.21, 1.10, 0.03, 0.08, 2.18, ton)
            khoi(s * 3.40, y, 2.42, 0.10, 1.45, 0.50,     # o thoang tren cua
                 chat(f'oth{s}{y}', (0.190, 0.190, 0.201), 1.0))
            khoi(s * 3.28, y, 2.38, 0.06, 1.30, 0.06, xi)
            khoi(s * 3.20, y + 0.80, 3.10, 0.14, 0.14, 0.30,   # dong ho dien
                 chat(f'dh{s}{y}', (0.42, 0.40, 0.34), 0.80))

    # --- day dien chang chit vat ngang, cao hon dau nguoi
    for i, y in enumerate((2, 8, 14, 20, 26, 32, 38)):
        day_dien((-3.3, y, 4.15), (3.3, y + 1.2, 4.10), 0.45)
        if i % 2 == 0:
            day_dien((-3.3, y, 4.00), (3.3, y - 1.4, 4.25), 0.32, 0.028,
                     (0.337, 0.274, 0.232))
    for s in (-1, 1):
        for i in range(8):
            day_dien((s*3.3, -8 + i*6.5, 4.26), (s*3.3, -1.5 + i*6.5, 4.26),
                     0.20, 0.028)

    # --- quan ao phoi: bam sat hai ben tuong, chua giua hanh lang
    for s in (-1, 1):
        for i, y in enumerate((4, 16, 28, 40)):
            day_dien((s*3.2, y, 3.30), (s*2.1, y + 4.6, 3.25), 0.18, 0.022,
                     (0.48, 0.46, 0.40))
            quan_ao_phoi((s*3.2, y, 3.25), (s*2.1, y + 4.6, 3.20), 4,
                         90 + i + (0 if s < 0 else 9))

    # --- xo chau, thung nuoc duoi chan tuong
    for i in range(16):
        s = random.choice([-1, 1])
        xo_chau(s * random.uniform(2.45, 3.05), random.uniform(-8, 44),
                random.uniform(.20, .30), random.uniform(.24, .36),
                random.choice([(0.50,0.28,0.09), (0.12,0.30,0.42),
                               (0.40,0.38,0.34), (0.13,0.32,0.19)]))
    for i in range(6):
        s = random.choice([-1, 1])
        thung_nhua(s * random.uniform(2.5, 3.0), random.uniform(-6, 42),
                   0.32, random.uniform(.6, .9),
                   random.choice([(0.11,0.28,0.42), (0.40,0.38,0.34)]))
    for i in range(10):                                   # co moc ke ranh
        co_lac(random.choice([-1,1]) * random.uniform(2.6, 3.1),
               random.uniform(-8, 44), random.uniform(.25, .5), 5, i + 1800)

    # --- tuong cuoi day + cong, van ho troi va nha xa ben tren
    khoi(0, 49, 1.30, 8.4, 0.30, 2.60, gach)
    khoi(-2.4, 49, 1.15, 2.0, 0.34, 2.30, ton)            # canh cong ton
    khoi(2.4, 49, 1.15, 2.0, 0.34, 2.30, ton)
    khoi(0, 49, 2.72, 8.8, 0.44, 0.24, xi)
    nha_tang(-16, 104, 6, (0.56, 0.55, 0.52), 9.0, 0.10)
    nha_tang(13, 112, 7, (0.52, 0.54, 0.55), 9.6, -0.14)
    nha_tang(-2, 138, 8, (0.58, 0.56, 0.52), 11.0, 0.20)
    dai_cay_xa(y=150, dai=420, n=48, cao=(8, 13), seed=27, chim=0.52)

    # tat: tien_canh('co', 0.8, 14)
    # tat: tien_canh_cao('cot', 1.0, 14, cao=(5.2, 7.4))
    xo_chau(-0.95, -11.5, 0.30, 0.38, (0.50, 0.28, 0.09))
    thung_nhua(1.05, -11.7, 0.34, 0.76, (0.11, 0.28, 0.42))
    day_dien((-1.4, -11.4, 5.9), (1.4, -11.6, 5.9), 0.42, 0.018)
    troi_va_nang(7, 0.22, 'am_u')


def ao_chet():
    """Ao nuoi tom nhiem man da chet. Troi xam, guong quat dung im.
       LOP 1 co kho tien canh mo | 2 nguoi dung tren bo | 3 thung nhua, dat nut
       | 4 mat nuoc duc xam + guong quat | 5 bo xa, dua chet + dai cay mo het."""
    mat_dat((0.275, 0.270, 0.245), mau2=(0.345, 0.335, 0.300))
    random.seed(96)
    dat = chat('ao_dat', (0.17, 0.15, 0.11), 0.99)

    # --- bo dat dap cao: go chay ngang PHIA SAU cho nhan vat dung
    khoi(0, 20.4, 0.60, 70, 3.4, 1.20, dat)
    khoi(0, 18.4, 0.32, 70, 1.6, 0.64, dat)
    for s in (-1, 1):                                    # bo chay doc hai ben ao
        khoi(s * 15.5, 46, 0.60, 3.4, 58, 1.20, dat)
    khoi(0, 74, 0.60, 36, 3.6, 1.20, dat)                # bo cuoi ao
    for i in range(70):                                  # dat dap go ghe, khong phang
        bx = random.uniform(-17, 17); by = 20.4 + random.uniform(-1.9, 1.9)
        o = cau(bx, by, 1.02 + random.uniform(-.30, .06),
                random.uniform(0.26, 0.70), dat, 8)
        o.scale = (1, random.uniform(.6, 1.3), random.uniform(.30, .55))

    # --- mat nuoc duc xam, khong bong
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 46, 0.46))
    w = bpy.context.object; w.scale = (29, 54, 1)
    mn = chat('nuoc_duc', (0.264, 0.270, 0.261), 0.70)
    b = mn.node_tree.nodes['Principled BSDF']
    b.inputs['Specular IOR Level'].default_value = 0.10
    gan(w, mn)
    for i in range(16):                                  # vang bot / xac rong noi
        o = cau(random.uniform(-12, 12), random.uniform(24, 68), 0.475,
                random.uniform(0.5, 1.6),
                chat(f'bot{i}', (0.327, 0.327, 0.285), 0.95), 10)
        o.scale = (1, random.uniform(.5, 1.4), 0.04)

    # --- coc tre cam quanh bo ao
    for i in range(20):
        coc_tre(-13.5 + i * 1.42, 22.0 + random.uniform(-.5, .5),
                random.uniform(1.1, 1.9), 0.28, i + 10)
    for s in (-1, 1):
        for i in range(14):
            coc_tre(s * 14.0 + random.uniform(-.4, .4), 25 + i * 3.4,
                    random.uniform(1.0, 1.8), 0.26, i + 50 + (0 if s < 0 else 30))
    for i in range(7):                                   # coc gay nam trong nuoc
        tru(random.uniform(-10, 10), random.uniform(26, 60), 0.50, 0.05,
            random.uniform(1.2, 2.4),
            chat(f'cg{i}', (0.34, 0.30, 0.16), 0.96), 6,
            (math.pi/2 + random.uniform(-.2,.2), 0, random.uniform(0, 3)))

    # --- guong quat nuoc dung im, nghieng han mot ben (keo vao gan cho thay ro)
    guong_quat(-5.2, 26.0, 0.55, 0.46)
    guong_quat(5.6, 34.0, -0.35, 0.30)

    # --- dat bo nut ne (manh, thua hon cho khoi giong que cui)
    for i in range(34):
        dat_nut(random.uniform(-11, 11), random.uniform(-6, 18),
                random.uniform(1.0, 2.8), random.uniform(0, 3.14))

    # --- thung nhua lan loc
    thung_nhua(-5.0, 13.2, 0.36, 0.78, (0.12, 0.30, 0.44), nam=True, xoay=0.5)
    thung_nhua(4.8, 12.0, 0.33, 0.70, (0.40, 0.38, 0.33))
    thung_nhua(6.2, 15.4, 0.35, 0.74, (0.50, 0.28, 0.10), nam=True, xoay=-0.8)
    thung_nhua(-7.2, 16.6, 0.30, 0.64, (0.13, 0.32, 0.19))
    xo_chau(3.6, 9.6, 0.26, 0.30, (0.38, 0.36, 0.32))

    # --- co kho, bui thua, dua chet, dai cay mo het o chan troi
    for i in range(34):
        co_lac(random.uniform(-12, 12), random.uniform(-7, 17),
               random.uniform(.3, .9), 6, i + 2000,
               chat(f'co_kho{i}', (0.30, 0.26, 0.12), 0.98))
    for i in range(8):
        bui_that(random.uniform(-11, 11), random.uniform(-4, 16),
                 co=random.uniform(0.6, 1.1))
    for i, (x, y) in enumerate(((-18, 84), (17, 88), (-5, 92), (8, 96))):
        cay_dua(x, y, random.uniform(8.0, 10.5), seed=i + 130)
    dai_cay_xa(y=130, dai=440, n=52, cao=(6, 11), seed=28, chim=0.52)
    dai_cay_xa(y=200, dai=620, n=42, cao=(8, 13), seed=29, chim=0.54)

    # tat: tien_canh('co', 0.9, 15)
    # tat: tien_canh_cao('kho', 1.0, 15, cao=(4.8, 7.2))
    coc_tre(-1.05, -11.6, 2.4, 0.30, 311)
    thung_nhua(1.15, -11.8, 0.36, 0.78, (0.14, 0.32, 0.44), nam=True, xoay=0.7)
    troi_va_nang(16, 0.20, 'am_u')


CANH = {'lang_que': lang_que, 'ven_song': ven_song,
        'thanh_pho': thanh_pho, 'ruong': ruong,
        'dau_cau': dau_cau, 'quan_hanh': quan_hanh, 'hien_nha': hien_nha,
        'phong_tro': phong_tro, 'ao_chet': ao_chet}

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
        tam = []   # tien canh ve bang SVG trong bo dung: kiem soat duoc chinh xac
        dung_may(os.path.join(thu, f'{ten}__{g}'))
        for o in tam:                       # xoa de goc sau dung tien canh cua no
            try: bpy.data.objects.remove(o, do_unlink=True)
            except Exception: pass
        print('XONG:', ten, g, flush=True)
