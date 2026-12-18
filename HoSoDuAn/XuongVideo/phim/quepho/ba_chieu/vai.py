# -*- coding: utf-8 -*-
"""Dan ANH BE MAT THAT (Poly Haven CC0) — thay van ve bang ma."""
import bpy, os
KHO = r"D:/blender/kho/vai"

def co_vai(ten):
    return os.path.isdir(os.path.join(KHO, ten))

def vai(ten, lap=1.0, dam_go=1.0, pha_mau=None, pha=0.0):
    """ten: co / dat / tuong / mai. lap: so lan lap tren vat the."""
    thu = os.path.join(KHO, ten)
    m = bpy.data.materials.new(f'vai_{ten}')
    m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n['Principled BSDF']

    toado = n.new('ShaderNodeTexCoord')
    bando = n.new('ShaderNodeMapping')
    bando.inputs['Scale'].default_value = (lap, lap, lap)
    l.new(toado.outputs['UV'], bando.inputs['Vector'])

    def anh(ten_file, phi_mau=False):
        p = os.path.join(thu, ten_file)
        if not os.path.exists(p): return None
        t = n.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(p, check_existing=True)
        if phi_mau: t.image.colorspace_settings.name = 'Non-Color'
        t.extension = 'REPEAT'
        l.new(bando.outputs['Vector'], t.inputs['Vector'])
        return t

    mau = anh('mau.jpg')
    if mau:
        if pha_mau and pha > 0:
            tron = n.new('ShaderNodeMixRGB')
            tron.blend_type = 'COLOR'; tron.inputs['Fac'].default_value = pha
            tron.inputs['Color2'].default_value = (*pha_mau, 1)
            l.new(mau.outputs['Color'], tron.inputs['Color1'])
            l.new(tron.outputs['Color'], b.inputs['Base Color'])
        else:
            l.new(mau.outputs['Color'], b.inputs['Base Color'])

    nham = anh('nham.jpg', True)
    if nham: l.new(nham.outputs['Color'], b.inputs['Roughness'])
    else:    b.inputs['Roughness'].default_value = 0.94

    pt = anh('phap_tuyen.jpg', True)
    if pt:
        g = n.new('ShaderNodeNormalMap')
        g.inputs['Strength'].default_value = dam_go
        l.new(pt.outputs['Color'], g.inputs['Color'])
        l.new(g.outputs['Normal'], b.inputs['Normal'])
    return m
