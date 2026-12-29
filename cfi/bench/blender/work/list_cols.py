import bpy
from mathutils import Vector
def bb(objs):
    cs=[o.matrix_world@Vector(c) for o in objs for c in o.bound_box]
    return [round(min(c[i] for c in cs),2) for i in range(3)],[round(max(c[i] for c in cs),2) for i in range(3)]
for c in bpy.data.collections:
    obs=[o for o in c.all_objects if o.type in('MESH','CURVE')]
    if obs: print(c.name,'hide',c.hide_render,len(obs),bb(obs))
print('camera',bpy.context.scene.camera.name)
