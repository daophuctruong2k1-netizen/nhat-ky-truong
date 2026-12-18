# -*- coding: utf-8 -*-
"""Vat lieu CO VAN BE MAT — thay mau phang tron khien canh nhin ra do hoa may tinh."""
import bpy

def _nut(m):
    m.use_nodes = True
    return m.node_tree, m.node_tree.nodes, m.node_tree.links

def dat_co(ten='co', mau=(0.22, 0.44, 0.11), mau2=(0.34, 0.56, 0.16),
           co_van=14.0, go_ghe=0.6):
    """Co/dat co dom mau va go ghe — khong con la mang mau chet."""
    m = bpy.data.materials.new(ten)
    nt, n, l = _nut(m)
    b = n['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.95

    toado = n.new('ShaderNodeTexCoord')
    nhieu = n.new('ShaderNodeTexNoise')
    nhieu.inputs['Scale'].default_value = co_van
    nhieu.inputs['Detail'].default_value = 8.0
    nhieu.inputs['Roughness'].default_value = 0.62
    l.new(toado.outputs['Generated'], nhieu.inputs['Vector'])

    dai = n.new('ShaderNodeValToRGB')
    dai.color_ramp.elements[0].position = 0.36
    dai.color_ramp.elements[0].color = (*mau, 1)
    dai.color_ramp.elements[1].position = 0.64
    dai.color_ramp.elements[1].color = (*mau2, 1)
    l.new(nhieu.outputs['Fac'], dai.inputs['Fac'])
    l.new(dai.outputs['Color'], b.inputs['Base Color'])

    # go ghe: lam be mat bat sang khong deu -> het cam giac phang lì
    van = n.new('ShaderNodeTexNoise')
    van.inputs['Scale'].default_value = co_van * 9
    van.inputs['Detail'].default_value = 10.0
    l.new(toado.outputs['Generated'], van.inputs['Vector'])
    gan = n.new('ShaderNodeBump')
    gan.inputs['Strength'].default_value = go_ghe
    l.new(van.outputs['Fac'], gan.inputs['Height'])
    l.new(gan.outputs['Normal'], b.inputs['Normal'])
    return m

def tuong_vua(ten='tuong', mau=(0.86, 0.84, 0.76)):
    """Tuong voi: co vet o, co do nham — khong phai mang trang tinh."""
    m = bpy.data.materials.new(ten)
    nt, n, l = _nut(m)
    b = n['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.92
    toado = n.new('ShaderNodeTexCoord')
    nhieu = n.new('ShaderNodeTexNoise')
    nhieu.inputs['Scale'].default_value = 3.4
    nhieu.inputs['Detail'].default_value = 6.0
    l.new(toado.outputs['Generated'], nhieu.inputs['Vector'])
    dai = n.new('ShaderNodeValToRGB')
    dai.color_ramp.elements[0].position = 0.40
    dai.color_ramp.elements[0].color = (mau[0]*0.80, mau[1]*0.80, mau[2]*0.76, 1)
    dai.color_ramp.elements[1].position = 0.70
    dai.color_ramp.elements[1].color = (*mau, 1)
    l.new(nhieu.outputs['Fac'], dai.inputs['Fac'])
    l.new(dai.outputs['Color'], b.inputs['Base Color'])
    van = n.new('ShaderNodeTexNoise'); van.inputs['Scale'].default_value = 72
    van.inputs['Detail'].default_value = 8
    l.new(toado.outputs['Generated'], van.inputs['Vector'])
    gan = n.new('ShaderNodeBump'); gan.inputs['Strength'].default_value = 0.22
    l.new(van.outputs['Fac'], gan.inputs['Height'])
    l.new(gan.outputs['Normal'], b.inputs['Normal'])
    return m

def mai_ngoi(ten='mai', mau=(0.60, 0.42, 0.22)):
    """Mai la/ngoi: soc chay theo chieu doc mai."""
    m = bpy.data.materials.new(ten)
    nt, n, l = _nut(m)
    b = n['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.96
    toado = n.new('ShaderNodeTexCoord')
    song = n.new('ShaderNodeTexWave')
    song.wave_type = 'BANDS'; song.bands_direction = 'Z'
    song.inputs['Scale'].default_value = 26.0
    song.inputs['Distortion'].default_value = 2.2
    l.new(toado.outputs['Generated'], song.inputs['Vector'])
    dai = n.new('ShaderNodeValToRGB')
    dai.color_ramp.elements[0].color = (mau[0]*0.74, mau[1]*0.74, mau[2]*0.70, 1)
    dai.color_ramp.elements[1].color = (*mau, 1)
    l.new(song.outputs['Fac'], dai.inputs['Fac'])
    l.new(dai.outputs['Color'], b.inputs['Base Color'])
    gan = n.new('ShaderNodeBump'); gan.inputs['Strength'].default_value = 0.42
    l.new(song.outputs['Fac'], gan.inputs['Height'])
    l.new(gan.outputs['Normal'], b.inputs['Normal'])
    return m

def go(ten='go', mau=(0.40, 0.27, 0.16)):
    m = bpy.data.materials.new(ten)
    nt, n, l = _nut(m)
    b = n['Principled BSDF']; b.inputs['Roughness'].default_value = 0.88
    toado = n.new('ShaderNodeTexCoord')
    song = n.new('ShaderNodeTexWave')
    song.inputs['Scale'].default_value = 9.0
    song.inputs['Distortion'].default_value = 7.0
    song.inputs['Detail'].default_value = 3.0
    l.new(toado.outputs['Generated'], song.inputs['Vector'])
    dai = n.new('ShaderNodeValToRGB')
    dai.color_ramp.elements[0].color = (mau[0]*0.70, mau[1]*0.70, mau[2]*0.66, 1)
    dai.color_ramp.elements[1].color = (*mau, 1)
    l.new(song.outputs['Fac'], dai.inputs['Fac'])
    l.new(dai.outputs['Color'], b.inputs['Base Color'])
    return m

def than_tre(ten='tre'):
    """Than tre co DOT — vong sang toi deu nhau doc than."""
    m = bpy.data.materials.new(ten)
    nt, n, l = _nut(m)
    b = n['Principled BSDF']; b.inputs['Roughness'].default_value = 0.68
    toado = n.new('ShaderNodeTexCoord')
    song = n.new('ShaderNodeTexWave')
    song.wave_type = 'BANDS'; song.bands_direction = 'Z'
    song.wave_profile = 'SAW'
    song.inputs['Scale'].default_value = 3.2
    l.new(toado.outputs['Generated'], song.inputs['Vector'])
    dai = n.new('ShaderNodeValToRGB')
    dai.color_ramp.elements[0].position = 0.06
    dai.color_ramp.elements[0].color = (0.46, 0.52, 0.18, 1)
    dai.color_ramp.elements[1].position = 0.22
    dai.color_ramp.elements[1].color = (0.30, 0.50, 0.14, 1)
    l.new(song.outputs['Fac'], dai.inputs['Fac'])
    l.new(dai.outputs['Color'], b.inputs['Base Color'])
    return m
