import bpy
s = bpy.context.scene
s.render.engine = 'BLENDER_EEVEE_NEXT'
e = s.eevee
print('EEVEE thuoc tinh DOF:', [x for x in dir(e) if 'bokeh' in x or 'dof' in x])
bpy.ops.object.camera_add()
c = bpy.context.object.data
print('CAMERA dof:', [x for x in dir(c.dof) if not x.startswith('_')])
print('engine thuc te:', s.render.engine)
