import bpy
sc=bpy.context.scene
print("ENGINE",sc.render.engine,sc.render.resolution_x,sc.render.resolution_y,sc.cycles.samples, "cam",sc.camera.name if sc.camera else None)
for t in bpy.data.texts: print("TEXT",t.name); print(t.as_string()[:3000])
def walk(c,d=0):
    print("  "*d+"[C] "+c.name, "excl" if False else "", len(c.objects))
    for ch in c.children: walk(ch,d+1)
walk(sc.collection)
for c in bpy.data.collections:
    names=[o.name for o in c.objects]
    print("COL",c.name,len(names),names[:40])
for o in bpy.data.objects:
    if o.type=='CAMERA': print("CAMOBJ",o.name,tuple(round(v,2) for v in o.location),tuple(round(v,2) for v in o.rotation_euler),o.data.lens)
