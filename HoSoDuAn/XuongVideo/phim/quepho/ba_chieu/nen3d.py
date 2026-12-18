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
def mat_dat(mau, r=900, mau2=None, chia=48, nhap_nho=0.10):
    """Mat dat co VAN va hoi NHAP NHO — khong phang li nhu tam bia."""
    bpy.ops.mesh.primitive_plane_add(size=r, location=(0, 0, 0))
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

def nui_xa(x, y, cao, r, mau=(0.34,0.40,0.44), chim=0.55):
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

def dai_cay_xa(y=90, dai=300, n=40, cao=(7, 13), seed=5, chim=0.58):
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
    cau(dx, y, cao, 0.30, lm, 10)
    for j in range(11):                       # tau la: non r=0.035, dai 2.1
        a = j * 6.283 / 11 + random.uniform(-.18, .18)
        o = chop(dx + math.cos(a) * 0.78, y + math.sin(a) * 0.78,
                 cao - 0.26, 0.035, 2.1, lm, 3, a)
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
    th = chat(f'xb{x:.1f}{y:.1f}', (0.09, 0.09, 0.10), 0.80)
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

def day_dien(a, b, vong=0.5, day=0.035, mau=(0.07, 0.07, 0.08)):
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
    m = chat(f'ct{seed}', (0.52, 0.47, 0.26), 0.94)
    tru(x, y, cao/2, 0.055, cao, m, 6,
        (random.uniform(-nghieng, nghieng), random.uniform(-nghieng, nghieng), 0))

def dat_nut(x, y, dai=3.0, xoay=0.0, mau=(0.19, 0.16, 0.12)):
    """Vet nut tren mat dat kho — ranh toi manh."""
    khoi(x, y, 0.055, 0.07, dai, 0.03, chat(f'nut{x:.1f}{y:.1f}', mau, 1.0), xoay)

def guong_quat(x, y, xoay=0.6, nghieng=0.42):
    """Guong quat nuoc nuoi tom — dung im, nghieng han mot ben."""
    kh = chat(f'gq{x:.0f}', (0.46, 0.46, 0.48), 0.86)
    ph = chat(f'gp{x:.0f}', (0.72, 0.66, 0.30), 0.88)
    c, s = math.cos(xoay), math.sin(xoay)
    for dx in (-1.5, 1.5):                        # hai phao do
        tru(x + dx*c, y + dx*s, 0.50, 0.22, 2.6, kh, 10,
            (math.pi/2 + 0, 0, xoay + math.pi/2))
    truc = (x, y, 1.05)
    tru(truc[0], truc[1], truc[2], 0.07, 3.4, kh, 8,
        (nghieng, math.pi/2, xoay))
    for j in range(8):                            # canh quat hinh sao
        a = j * 6.283 / 8
        for dx in (-1.1, 0.0, 1.1):
            px = x + dx*c - math.sin(a)*0.0
            py = y + dx*s
            o = khoi(px, py, truc[2] + math.sin(a)*0.62,
                     0.10, 0.30, 0.62, ph, xoay)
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
    s.energy = 1.45; s.angle = math.radians(1.1)      # goc HEP -> bong GAT, vien sac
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
    s.view_settings.exposure = 0.18
    s.view_settings.gamma = 1.0
    # tang do bao hoa cho mau tuoi nhu phim hoat hinh
    s.use_nodes = True
    nt = s.node_tree
    for n in list(nt.nodes):
        if n.type not in ('R_LAYERS', 'COMPOSITE'): nt.nodes.remove(n)
    rl, cp = nt.nodes['Render Layers'], nt.nodes['Composite']
    hs = nt.nodes.new('CompositorNodeHueSat'); hs.inputs['Saturation'].default_value = 1.04
    nt.links.new(rl.outputs['Image'], hs.inputs['Image'])
    # CAN BANG MAU AM — do duoc tren kenh mau: R - B = +56
    cb = nt.nodes.new('CompositorNodeColorBalance')
    cb.correction_method = 'LIFT_GAMMA_GAIN'
    cb.gain  = (1.09, 1.01, 0.91)      # vung sang: am nhe, khong giet troi
    cb.gamma = (1.03, 1.00, 0.96)      # vung giua: am rat nhe
    cb.lift  = (0.020, 0.012, 0.004)   # nang bong toi len, khong den dac
    nt.links.new(hs.outputs['Image'], cb.inputs['Image'])
    nt.links.new(cb.outputs['Image'], cp.inputs['Image'])
    bpy.ops.render.render(write_still=True)

# ---------------------------------------------------------------- bon boi canh
def lang_que():
    mat_dat((0.115, 0.145, 0.055), mau2=(0.185, 0.215, 0.085))
    for i, (x, y, c) in enumerate(((-13, 16, 1.1), (-2, 21, 1.0), (11, 17, 1.05),
                                   (22, 25, .95), (-24, 24, .9))):
        nha_tranh(x, y, random.uniform(-.3, .3), c)
    for i, (x, y) in enumerate(((-19, 7), (-11, 10), (16, 8), (25, 12), (-28, 13))):
        bui_tre(x, y, 7.6, 10, i)
    for i, (x, y) in enumerate(((-7, 12), (7, 13), (20, 6), (-24, 5))):
        cay_that(x, y, co=1.0)
    dai_cay_xa(y=150, dai=460, n=72, cao=(7, 12), seed=5, chim=0.70)
    dai_cay_xa(y=232, dai=620, n=56, cao=(9, 15), seed=6, chim=0.84)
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
        cay_that(x, y, co=1.0)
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
        cay_that(x, 13, co=1.0)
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
        cay_that(x, y, co=1.0)
    for i, (x, y, c, r) in enumerate(((-30, 86, 27, 23), (16, 96, 33, 27), (56, 88, 25, 21))):
        nui_xa(x, y, c, r)
    tien_canh('co', 1.2, 4)
    troi_va_nang(9, 0.36)

# ---------------------------------------------------------------- nam boi canh moi
def dau_cau():
    """Dau mot cay cau be tong bac qua song mien Tay.
       LOP: la tien canh -> nguoi dung dau cau -> quan nuoc + xe may
            -> than cau vuot song -> ran dua bo xa -> dai cay chan troi."""
    mat_dat((0.44, 0.38, 0.24), mau2=(0.55, 0.49, 0.32))
    random.seed(31)
    be  = chat('be_tong',  (0.73, 0.72, 0.68), 0.94)
    be2 = chat('be_tong2', (0.79, 0.78, 0.73), 0.92)

    # --- mat song: chi phu tu y=21 tro ra, bo gan van la dat
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 300, 0.20))
    o = bpy.context.object; o.scale = (620, 560, 1)
    mn = chat('nuoc_song', (0.20, 0.40, 0.43), 0.09)
    mn.node_tree.nodes['Principled BSDF'] \
      .inputs['Specular IOR Level'].default_value = 0.96
    gan(o, mn)
    khoi(0, 108, 0.45, 300, 46, 0.9, chat('bo_xa', (0.34, 0.40, 0.22), 0.96))

    # --- than cau: doan dau bang mat dat, roi vuot len cao dan
    khoi(0, 2, 0.22, 8.2, 34, 0.42, be)                 # duong dan len cau
    doan = [(20, 0.42), (28, 0.95), (36, 1.70), (44, 2.45),
            (54, 3.10), (66, 3.55), (80, 3.70)]
    for i in range(len(doan) - 1):
        (y0, z0), (y1, z1) = doan[i], doan[i+1]
        o = khoi(0, (y0+y1)/2, (z0+z1)/2, 7.6, (y1-y0) * 1.04, 0.44, be2)
        o.rotation_euler[0] = -math.atan2(z1 - z0, y1 - y0)
    for y, z in doan[1:]:                               # tru cau cam xuong nuoc
        for sx in (-2.8, 2.8):
            tru(sx, y, z/2 - 0.2, 0.42, z + 0.6, be, 8)
    # --- lan can hai ben: tru dung + tay vin chay doc
    lc = chat('lan_can', (0.86, 0.85, 0.80), 0.90)
    for sx in (-3.85, 3.85):
        for i in range(30):
            y = 1 + i * 2.6
            z = 0.42
            for (y0, z0), (y1, z1) in zip(doan[:-1], doan[1:]):
                if y0 <= y <= y1:
                    z = z0 + (z1 - z0) * (y - y0) / (y1 - y0)
            tru(sx, y, z + 0.52, 0.065, 1.05, lc, 6)
            if i:
                yp = 1 + (i-1) * 2.6
                o = khoi(sx, (y + yp)/2, z + 0.98, 0.09, 2.62, 0.10, lc)
                o.rotation_euler[0] = -0.04
                o2 = khoi(sx, (y + yp)/2, z + 0.62, 0.07, 2.62, 0.07, lc)
                o2.rotation_euler[0] = -0.04

    # --- quan nuoc mai ton ben trai dau cau
    mai_ton(-10.0, 12.0, 3.25, 7.0, 6.0, (0.58, 0.61, 0.60), 0.11, 8)
    khoi(-10.0, 14.6, 1.30, 6.0, 0.14, 2.60,
         vatlieu.tuong_vua('tq', (0.88, 0.85, 0.74)))
    for cx in (-13.2, -10.0, -6.8):
        cot_go(cx, 9.1, 3.1, 0.10)
        cot_go(cx, 14.6, 3.1, 0.10)
    khoi(-10.0, 10.6, 0.78, 2.3, 1.1, 0.10, vatlieu.go('ban_q', (0.52, 0.36, 0.20)))
    for dx, dy in ((-1.0,-.45), (1.0,-.45), (-1.0,.45), (1.0,.45)):
        tru(-10.0 + dx, 10.6 + dy, 0.36, 0.05, 0.72,
            chat('chan_b', (0.44, 0.31, 0.18)), 6)
    for i, (sx, sy) in enumerate(((-12.4, 9.4), (-8.0, 9.2), (-10.3, 8.4))):
        kho3d_ghe = chat(f'ghe_q{i}', (0.18, 0.45, 0.58), 0.70)
        khoi(sx, sy, 0.22, 0.44, 0.44, 0.08, kho3d_ghe, random.uniform(0, 1.2))
        for dx, dy in ((-.16,-.16), (.16,-.16), (-.16,.16), (.16,.16)):
            tru(sx+dx, sy+dy, 0.11, 0.028, 0.22, kho3d_ghe, 6)
    khoi(-6.3, 12.0, 0.55, 0.9, 0.9, 1.10, chat('tu_kinh', (0.62, 0.74, 0.76), 0.26))

    # --- xe may dung ben me duong
    xe_may(-5.4, 6.6, 0.22, (0.74, 0.17, 0.14))
    xe_may(-7.0, 7.8, -0.35, (0.16, 0.20, 0.26))
    xe_may(-8.6, 5.6, 0.48, (0.22, 0.44, 0.66))

    # --- tam bang go cam coc ben phai
    bg = vatlieu.go('bang_go', (0.56, 0.40, 0.22))
    for dx in (-0.62, 0.62):
        tru(5.6 + dx, 8.0, 0.80, 0.055, 1.60, bg, 6)
    khoi(5.6, 8.0, 1.72, 1.70, 0.08, 0.95, bg, 0.05)
    khoi(5.6, 7.94, 1.72, 1.42, 0.03, 0.62, chat('chu_bang', (0.90, 0.88, 0.80), 0.95))

    # --- ran dua bo ben kia + dai cay chan troi
    for i in range(11):
        cay_dua(-46 + i * 9.2 + random.uniform(-2.2, 2.2),
                100 + random.uniform(-9, 11),
                random.uniform(8.0, 12.5), seed=i + 60)
    for i, (x, y) in enumerate(((-21, 15), (19, 13), (-27, 7))):
        cay_that(x, y, co=1.0)
    for i in range(10):
        bui_that(random.uniform(-24, 24), random.uniform(1, 17),
                 co=random.uniform(0.7, 1.4))
    for i in range(26):
        co_lac(random.uniform(-23, 23), random.uniform(-6, 18),
               random.uniform(.5, 1.2), 7, i + 1200)
    dai_cay_xa(y=170, dai=520, n=66, cao=(8, 14), seed=21, chim=0.76)
    dai_cay_xa(y=252, dai=700, n=50, cao=(10, 16), seed=22, chim=0.88)

    tien_canh('la', 1.1, 11)
    troi_va_nang(10, 0.34)


def quan_hanh():
    """Quan tap hoa nho o que, nhin tu ngoai san vao.
       LOP: la tien canh -> nguoi dung giua san -> thung mi/bao gao/phan go
            -> quan mai ton cua cuon -> nha hang xom -> dai cay xa."""
    mat_dat((0.49, 0.43, 0.30), mau2=(0.58, 0.52, 0.38))
    random.seed(52)
    tuong = vatlieu.tuong_vua('tq_tuong', (0.87, 0.84, 0.73))
    QX, QY = -3.0, 21.0                         # tam quan, lech trai chua san giua

    # --- khoi nha + mai ton co dua ra truoc
    khoi(QX, QY, 1.75, 11.0, 6.4, 3.50, tuong)
    khoi(QX, QY + 3.4, 1.75, 11.0, 0.2, 3.50, tuong)        # tuong sau
    mai_ton(QX, QY - 1.6, 3.85, 12.6, 9.6, (0.57, 0.60, 0.59), 0.09, 11)
    for cx in (QX - 5.4, QX, QX + 5.4):
        cot_go(cx, QY - 6.2, 3.7, 0.11, (0.46, 0.33, 0.20))

    # --- long quan toi + ke hang ben trong
    khoi(QX, QY + 1.0, 1.70, 10.4, 4.0, 3.30, chat('long_q', (0.13, 0.12, 0.12), 1.0))
    ke_hang(QX - 2.6, QY + 2.0, 4.2, 2.2, 4)
    ke_hang(QX + 2.8, QY + 2.0, 3.6, 2.0, 4)

    # --- mat tien: tuong chia lam hai manh, chua o giua lam cua cuon
    for dx, w in ((-4.05, 2.9), (4.05, 2.9)):
        khoi(QX + dx, QY - 3.2, 1.75, w, 0.22, 3.50, tuong)
    khoi(QX, QY - 3.2, 3.10, 5.2, 0.22, 0.80, tuong)         # lanh to tren cua
    cc = chat('cua_cuon', (0.54, 0.58, 0.58), 0.48)
    for i in range(7):                                        # nan cua cuon cuon len
        khoi(QX, QY - 3.26, 1.92 + i * 0.105, 5.05, 0.07, 0.085, cc)
    khoi(QX, QY - 3.26, 2.72, 5.25, 0.14, 0.30, cc)
    for sx in (-2.6, 2.6):                                    # ray cua
        khoi(QX + sx, QY - 3.30, 1.35, 0.14, 0.10, 2.70, cc)
    khoi(QX, QY - 3.4, 0.09, 5.2, 0.9, 0.18,
         chat('nguong', (0.66, 0.64, 0.58), 0.94))            # nguong cua

    # --- hang bay truoc cua (chua trong giua san)
    thung_mi(-7.6, 16.3, 0.0, 3, 0.18)
    thung_mi(-6.1, 16.6, 0.0, 2, -0.22, (0.86, 0.70, 0.22))
    bao_gao(2.6, 16.8, 0.15)
    bao_gao(3.6, 16.5, -0.22, (0.78, 0.76, 0.62))
    bao_gao(3.1, 17.3, 0.40)
    thung_nhua(-8.8, 15.4, 0.33, 0.70, (0.18, 0.44, 0.64))
    xo_chau(5.2, 16.2, 0.26, 0.32, (0.80, 0.44, 0.14))

    # --- phan go + cot dien ben phai
    pg = vatlieu.go('phan_go', (0.50, 0.35, 0.20))
    khoi(6.4, 13.0, 0.46, 2.4, 1.5, 0.12, pg, 0.10)
    for dx, dy in ((-1.05,-.62), (1.05,-.62), (-1.05,.62), (1.05,.62)):
        tru(6.4 + dx, 13.0 + dy, 0.21, 0.07, 0.42, pg, 6)
    dinh = cot_dien(10.2, 11.0, 8.2)
    day_dien(dinh, (10.2 - 24, 14.0, 7.0), 0.9)
    day_dien(dinh, (10.2 + 18, 7.0, 7.2), 0.8)
    day_dien(dinh, (QX + 5.0, QY - 6.0, 3.6), 0.45)

    # --- hau canh: nha hang xom, cay, dai cay xa
    nha_tranh(-19, 35, 0.22, 0.95)
    nha_tranh(15, 38, -0.30, 1.0)
    for i, (x, y) in enumerate(((-13, 26), (12, 27), (22, 20), (-24, 19))):
        cay_that(x, y, co=1.0)
    for i, (x, y) in enumerate(((-17, 14), (18, 22)), start=40):
        bui_tre(x, y, 7.2, 9, i)
    for i in range(12):
        bui_that(random.uniform(-24, 24), random.uniform(4, 28),
                 co=random.uniform(0.7, 1.4))
    for i in range(30):
        co_lac(random.uniform(-24, 24), random.uniform(-6, 28),
               random.uniform(.4, 1.0), 6, i + 1400)
    dai_cay_xa(y=130, dai=460, n=62, cao=(7, 12), seed=23, chim=0.74)
    dai_cay_xa(y=210, dai=640, n=48, cao=(9, 15), seed=24, chim=0.87)

    tien_canh('la', 0.9, 12)
    troi_va_nang(13, 0.33)


def hien_nha():
    """Hien truoc can nha cap bon mai ngoi o que.
       LOP: co tien canh -> nguoi dung san dat -> chong tre/chum nuoc/ghe
            -> hien nha + bac them -> vuon chuoi -> dai cay xa."""
    mat_dat((0.48, 0.42, 0.30), mau2=(0.57, 0.51, 0.37))
    random.seed(73)
    tuong = vatlieu.tuong_vua('hn_tuong', (0.88, 0.86, 0.78))
    ngoi  = vatlieu.mai_ngoi('hn_mai', (0.58, 0.30, 0.20))
    HY = 22.0

    # --- than nha + mai ngoi hai doc
    khoi(0, HY, 1.60, 13.0, 7.0, 3.20, tuong)
    for s in (-1, 1):
        o = khoi(0, HY + s * 2.0, 4.05, 13.8, 4.6, 0.22, ngoi)
        o.rotation_euler[0] = s * 0.46
    khoi(0, HY, 4.78, 13.8, 0.30, 0.20, ngoi)                 # noc
    # cua + cua so mat truoc
    khoi(0, HY - 3.54, 1.15, 1.9, 0.10, 2.30,
         vatlieu.go('hn_cua', (0.44, 0.27, 0.15)))
    for sx in (-4.1, 4.1):
        khoi(sx, HY - 3.54, 1.75, 1.5, 0.10, 1.30,
             chat('hn_cs', (0.30, 0.38, 0.40), 0.40))
        khoi(sx, HY - 3.60, 1.75, 1.6, 0.05, 0.08,
             vatlieu.go('song_cs', (0.42, 0.27, 0.15)))
    # mai hien dua ra + cot hien
    o = khoi(0, HY - 5.2, 3.05, 12.4, 4.4, 0.18, ngoi); o.rotation_euler[0] = 0.22
    for cx in (-4.8, 0.0, 4.8):
        cot_go(cx, HY - 7.0, 2.85, 0.12, (0.45, 0.32, 0.19))
    # bac them (ngoai vung nhan vat, y > 17)
    for i, (dy, w) in enumerate(((0.0, 5.4), (0.62, 6.0))):
        khoi(0, HY - 4.3 + dy - 0.5, 0.42 - i * 0.20, w, 0.62, 0.22,
             chat(f'them{i}', (0.72, 0.70, 0.64), 0.93))
    khoi(0, HY - 3.0, 0.52, 11.0, 2.6, 0.14,
         chat('nen_hien', (0.74, 0.72, 0.66), 0.93))

    # --- chong tre ben trai, chum nuoc ben phai
    ctm = vatlieu.than_tre('chong')
    khoi(-5.6, 14.4, 0.52, 2.3, 1.3, 0.10, ctm, 0.12)
    for i in range(9):
        khoi(-6.65 + i * 0.26, 14.4, 0.58, 0.10, 1.26, 0.05, ctm, 0.12)
    for dx, dy in ((-1.0,-.55), (1.0,-.55), (-1.0,.55), (1.0,.55)):
        tru(-5.6 + dx, 14.4 + dy, 0.24, 0.055, 0.48, ctm, 6)
    cm = chat('chum', (0.32, 0.22, 0.16), 0.88)
    o = cau(4.9, 15.6, 0.62, 0.72, cm, 16); o.scale = (1, 1, 0.92)
    tru(4.9, 15.6, 1.20, 0.44, 0.16, cm, 16)
    tru(4.9, 15.6, 1.26, 0.40, 0.05, chat('nuoc_chum', (0.26, 0.44, 0.46), 0.10), 16)
    khoi(5.9, 15.0, 0.14, 0.42, 0.42, 0.28, chat('gao_mua', (0.72, 0.52, 0.22), 0.80))

    # --- day phoi quan ao: lech han sang phai, khong che cho nhan vat
    cot_go(3.6, 11.2, 2.7, 0.07, (0.48, 0.34, 0.20))
    cot_go(9.4, 11.6, 2.7, 0.07, (0.48, 0.34, 0.20))
    day_dien((3.6, 11.2, 2.6), (9.4, 11.6, 2.6), 0.22, 0.025, (0.80, 0.78, 0.70))
    quan_ao_phoi((3.6, 11.2, 2.6), (9.4, 11.6, 2.6), 6, 7)

    # --- ghe nhua
    for i, (gx, gy, gm) in enumerate(((3.3, 13.4, (0.74, 0.22, 0.18)),
                                      (-3.5, 12.6, (0.18, 0.46, 0.60)),
                                      (-4.6, 10.8, (0.74, 0.60, 0.16)))):
        m = chat(f'ghe{i}', gm, 0.62)
        khoi(gx, gy, 0.26, 0.44, 0.44, 0.07, m, random.uniform(0, 1.3))
        khoi(gx, gy + 0.19, 0.50, 0.42, 0.06, 0.42, m)
        for dx, dy in ((-.16,-.16), (.16,-.16), (-.16,.16), (.16,.16)):
            tru(gx+dx, gy+dy, 0.13, 0.026, 0.26, m, 6)

    # --- hang rao thap chay ngang truoc san, chua cong giua
    hr = vatlieu.go('hang_rao', (0.50, 0.38, 0.22))
    for i in range(34):
        x = -24 + i * 1.45
        if abs(x) < 1.9: continue
        tru(x, 4.6 + random.uniform(-.12, .12), 0.46, 0.055,
            0.92 + random.uniform(-.08, .12), hr, 6,
            (0, random.uniform(-.05, .05), 0))
    for seg_x, seg_w in ((-13.0, 22.0), (13.0, 22.0)):
        for z in (0.80, 0.46):
            khoi(seg_x, 4.6, z, seg_w, 0.05, 0.07, hr)

    # --- vuon chuoi phia xa + dai cay xa
    vuon_chuoi(-14, 33, 20, 9, 14, 3)
    vuon_chuoi(16, 36, 20, 9, 13, 4)
    for i, (x, y) in enumerate(((-21, 27), (20, 25), (-26, 17))):
        cay_that(x, y, co=1.0)
    for i, (x, y) in enumerate(((-16, 18), (17, 19)), start=70):
        bui_tre(x, y, 7.4, 9, i)
    for i in range(14):
        bui_that(random.uniform(-24, 24), random.uniform(6, 28),
                 co=random.uniform(0.7, 1.4))
    for i in range(40):
        co_lac(random.uniform(-24, 24), random.uniform(-6, 26),
               random.uniform(.4, 1.1), 7, i + 1600)
    dai_cay_xa(y=120, dai=460, n=64, cao=(7, 13), seed=25, chim=0.76)
    dai_cay_xa(y=205, dai=640, n=48, cao=(9, 15), seed=26, chim=0.88)

    tien_canh('co', 1.0, 13)
    troi_va_nang(9, 0.36)


def phong_tro():
    """Day phong tro cong nhan, nhin doc theo hanh lang hep.
       LOP: co tien canh -> nguoi trong hanh lang -> cua ton hai ben
            -> tuong cuoi day co cong -> khoi nha xa -> dai cay mo."""
    mat_dat((0.40, 0.38, 0.36), mau2=(0.47, 0.45, 0.43))
    random.seed(88)
    gach = vatlieu.tuong_vua('pt_gach', (0.56, 0.33, 0.25))
    ton  = chat('pt_ton', (0.16, 0.40, 0.34), 0.56)
    xi   = chat('pt_xi',  (0.52, 0.51, 0.49), 0.93)

    khoi(0, 17, 0.06, 7.0, 64, 0.14, xi)                  # nen hanh lang
    for s in (-1, 1):                                     # ranh thoat nuoc hai ben
        khoi(s * 3.1, 17, 0.11, 0.5, 64, 0.05,
             chat(f'ranh{s}', (0.26, 0.26, 0.25), 1.0))

    # --- hai buc tuong gach tho chay doc
    for s in (-1, 1):
        for i in range(10):
            y = -10 + i * 6.0
            khoi(s * 3.6, y, 1.75, 0.34, 6.02, 3.50, gach)
        khoi(s * 3.6, 17, 3.58, 0.46, 64, 0.18, xi)       # dam be tong tren tuong
        mai_ton(s * 3.3, 17, 3.78, 3.2, 64, (0.50, 0.52, 0.50), 0.0, 1)

    # --- cua ton xanh, hai ben so le nhau
    for s, ys in ((-1, (-6, 0, 6, 12, 18, 24, 30, 36, 42)),
                  (1,  (-3, 3, 9, 15, 21, 27, 33, 39, 45))):
        for y in ys:
            khoi(s * 3.40, y, 1.10, 0.10, 1.25, 2.20, ton)
            for k in range(6):                            # nan cua
                khoi(s * 3.33, y - 0.52 + k * 0.21, 1.10, 0.03, 0.08, 2.18, ton)
            khoi(s * 3.40, y, 2.40, 0.10, 1.45, 0.45,     # o thoang tren cua
                 chat(f'oth{s}{y}', (0.10, 0.10, 0.11), 1.0))
            khoi(s * 3.28, y, 2.36, 0.06, 1.30, 0.06, xi)
            khoi(s * 3.20, y + 0.80, 2.60, 0.14, 0.14, 0.30,   # dong ho dien
                 chat(f'dh{s}{y}', (0.72, 0.70, 0.62), 0.80))

    # --- day dien chang chit vat ngang tren dau (cao hon dau nguoi)
    for i, y in enumerate((2, 8, 14, 20, 26, 32, 38)):
        day_dien((-3.3, y, 3.35), (3.3, y + 1.2, 3.30), 0.42)
        if i % 2 == 0:
            day_dien((-3.3, y, 3.20), (3.3, y - 1.4, 3.45), 0.30, 0.028,
                     (0.18, 0.14, 0.10))
    for s in (-1, 1):
        for i in range(8):
            day_dien((s*3.3, -8 + i*6.5, 3.46), (s*3.3, -1.5 + i*6.5, 3.46),
                     0.20, 0.028)

    # --- quan ao phoi: bam sat hai ben tuong, chua giua hanh lang
    for s in (-1, 1):
        for i, y in enumerate((4, 16, 28, 40)):
            day_dien((s*3.2, y, 2.95), (s*2.1, y + 4.6, 2.90), 0.18, 0.022,
                     (0.78, 0.76, 0.70))
            quan_ao_phoi((s*3.2, y, 2.90), (s*2.1, y + 4.6, 2.85), 4,
                         90 + i + (0 if s < 0 else 9))

    # --- xo chau, thung nuoc duoi chan tuong
    for i in range(16):
        s = random.choice([-1, 1])
        xo_chau(s * random.uniform(2.45, 3.05), random.uniform(-8, 44),
                random.uniform(.20, .30), random.uniform(.24, .36),
                random.choice([(0.78,0.44,0.14), (0.20,0.46,0.62),
                               (0.70,0.68,0.62), (0.22,0.52,0.30)]))
    for i in range(6):
        s = random.choice([-1, 1])
        thung_nhua(s * random.uniform(2.5, 3.0), random.uniform(-6, 42),
                   0.32, random.uniform(.6, .9),
                   random.choice([(0.16,0.42,0.62), (0.68,0.66,0.60)]))
    for i in range(10):                                   # co moc ke ranh
        co_lac(random.choice([-1,1]) * random.uniform(2.6, 3.1),
               random.uniform(-8, 44), random.uniform(.25, .5), 5, i + 1800)

    # --- tuong cuoi day + cong, con nhin thay troi va nha xa ben tren
    khoi(0, 49, 1.20, 8.4, 0.30, 2.40, gach)
    khoi(-2.4, 49, 1.05, 2.0, 0.34, 2.10, ton)            # canh cong ton
    khoi(2.4, 49, 1.05, 2.0, 0.34, 2.10, ton)
    khoi(0, 49, 2.52, 8.8, 0.44, 0.24, xi)
    nha_tang(-8, 74, 6, (0.74, 0.72, 0.68), 4.0, 0.10)
    nha_tang(9, 80, 8, (0.68, 0.70, 0.72), 4.4, -0.14)
    nha_tang(1, 96, 5, (0.78, 0.74, 0.68), 3.6, 0.20)
    dai_cay_xa(y=150, dai=420, n=48, cao=(8, 13), seed=27, chim=0.86)

    tien_canh('co', 0.8, 14)
    # vat tien canh rieng: xo va day dien ngay truoc ong kinh
    xo_chau(-0.95, -11.5, 0.30, 0.38, (0.74, 0.42, 0.14))
    thung_nhua(1.05, -11.7, 0.34, 0.76, (0.18, 0.44, 0.62))
    day_dien((-1.3, -11.4, 3.1), (1.3, -11.6, 3.1), 0.35, 0.04)
    troi_va_nang(7, 0.22, 'am_u')


def ao_chet():
    """Ao nuoi tom nhiem man da chet. Troi xam, guong quat dung im.
       LOP: co kho tien canh -> nguoi dung tren bo -> coc tre/thung nhua
            -> mat nuoc duc xam + guong quat -> bo xa -> dai cay mo het."""
    mat_dat((0.45, 0.41, 0.33), mau2=(0.54, 0.50, 0.41))
    random.seed(96)
    dat = chat('ao_dat', (0.42, 0.38, 0.30), 0.98)

    # --- bo dat dap cao: go chay ngang PHIA SAU cho nhan vat dung
    o = khoi(0, 19.6, 0.55, 80, 3.2, 1.10, dat); o.rotation_euler[0] = 0.0
    khoi(0, 18.0, 0.30, 80, 1.4, 0.60, dat)
    for s in (-1, 1):                                    # bo chay doc hai ben ao
        khoi(s * 24, 46, 0.55, 3.2, 58, 1.10, dat)
    khoi(0, 74, 0.55, 54, 3.4, 1.10, dat)                # bo cuoi ao

    # --- mat nuoc duc xam, khong bong
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 46, 0.42))
    w = bpy.context.object; w.scale = (46, 54, 1)
    mn = chat('nuoc_duc', (0.33, 0.345, 0.325), 0.42)
    b = mn.node_tree.nodes['Principled BSDF']
    b.inputs['Specular IOR Level'].default_value = 0.22
    gan(w, mn)
    for i in range(16):                                  # vang bot / xac rong noi
        o = cau(random.uniform(-20, 20), random.uniform(24, 68), 0.44,
                random.uniform(0.6, 2.4),
                chat(f'bot{i}', (0.46, 0.45, 0.40), 0.88), 10)
        o.scale = (1, random.uniform(.5, 1.4), 0.05)

    # --- coc tre cam quanh bo ao
    for i in range(26):
        coc_tre(-23 + i * 1.84, 21.3 + random.uniform(-.5, .5),
                random.uniform(1.1, 1.9), 0.28, i + 10)
    for s in (-1, 1):
        for i in range(14):
            coc_tre(s * 22.4 + random.uniform(-.4, .4), 25 + i * 3.4,
                    random.uniform(1.0, 1.8), 0.26, i + 50 + (0 if s < 0 else 30))
    for i in range(7):                                   # coc gay nam trong nuoc
        o = tru(random.uniform(-16, 16), random.uniform(26, 60), 0.46, 0.05,
                random.uniform(1.2, 2.4),
                chat(f'cg{i}', (0.48, 0.43, 0.24), 0.95), 6,
                (math.pi/2 + random.uniform(-.2,.2), 0, random.uniform(0, 3)))

    # --- guong quat nuoc dung im, nghieng han mot ben
    guong_quat(-9.0, 31.0, 0.55, 0.42)
    guong_quat(8.5, 42.0, -0.35, 0.30)

    # --- dat bo nut ne
    for i in range(44):
        dat_nut(random.uniform(-22, 22), random.uniform(-6, 18),
                random.uniform(1.6, 4.6), random.uniform(0, 3.14))

    # --- thung nhua lan loc
    thung_nhua(-6.2, 13.2, 0.36, 0.78, (0.20, 0.44, 0.60), nam=True, xoay=0.5)
    thung_nhua(5.8, 12.0, 0.33, 0.70, (0.70, 0.68, 0.60))
    thung_nhua(7.4, 15.4, 0.35, 0.74, (0.74, 0.44, 0.16), nam=True, xoay=-0.8)
    thung_nhua(-8.8, 16.6, 0.30, 0.64, (0.22, 0.50, 0.30))
    xo_chau(4.4, 9.6, 0.26, 0.30, (0.66, 0.64, 0.58))

    # --- co kho, bui thua, dai cay mo het o chan troi
    for i in range(34):
        co_lac(random.uniform(-23, 23), random.uniform(-7, 17),
               random.uniform(.3, .9), 6, i + 2000,
               chat(f'co_kho{i}', (0.42, 0.38, 0.18), 0.97))
    for i in range(8):
        bui_that(random.uniform(-23, 23), random.uniform(-4, 16),
                 co=random.uniform(0.6, 1.1))
    for i, (x, y) in enumerate(((-25, 84), (23, 88))):
        cay_dua(x, y, random.uniform(8.0, 10.5), seed=i + 130)
    dai_cay_xa(y=130, dai=440, n=52, cao=(6, 11), seed=28, chim=0.86)
    dai_cay_xa(y=200, dai=620, n=42, cao=(8, 13), seed=29, chim=0.93)

    tien_canh('co', 0.9, 15)
    coc_tre(-1.05, -11.6, 1.7, 0.30, 311)                # coc gay ngay truoc ong kinh
    thung_nhua(1.15, -11.8, 0.36, 0.78, (0.22, 0.46, 0.60), nam=True, xoay=0.7)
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
        dung_may(os.path.join(thu, f'{ten}__{g}'))
        print('XONG:', ten, g, flush=True)
