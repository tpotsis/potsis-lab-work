import bpy
from mathutils import Vector
for cn in ['00-SUBFRAME','00-DECK','00-GLAZING','03A-ARM-A','03A-ARM-B','LAB-SHELL']:
    mn=[1e9]*3; mx=[-1e9]*3
    for o in bpy.data.collections[cn].objects:
        for c in o.bound_box:
            p=o.matrix_world@Vector(c)
            for i in range(3): mn[i]=min(mn[i],p[i]); mx[i]=max(mx[i],p[i])
    print(cn,[round(v,2) for v in mn],[round(v,2) for v in mx])
for n in ['milk','teal','purple','epoxy','oak','ink','steel']:
    m=bpy.data.materials.get(n)
    if m and m.node_tree:
        b=m.node_tree.nodes.get('Principled BSDF')
        if b: print(n,[round(x,3) for x in b.inputs['Base Color'].default_value],round(b.inputs['Roughness'].default_value,2), [l.from_node.type for l in m.node_tree.links][:5])
