import bpy, bmesh
from mathutils import Vector
def bb(o):
    cs=[o.matrix_world@Vector(c) for c in o.bound_box]
    mn=[min(c[i] for c in cs) for i in range(3)]; mx=[max(c[i] for c in cs) for i in range(3)]
    return [round(v,2) for v in mn],[round(v,2) for v in mx]
want=['LAB-SERVICES','04-CONTROL-DESK','04-GPU-SERVER','04-WIND-TWIN','LAB-IDENTITY','02B-SMOKE-S1','02C-HELIUM-H1','01C-INCIDENT-RAKE','02A-PROCAP-PLANE','03C-TRACKING','02-MONTREAL','00-TURNTABLE']
for cn in want:
    c=bpy.data.collections[cn]
    print("==",cn,"hide_render",c.hide_render)
    for o in c.objects:
        n=len(o.data.polygons) if o.type=='MESH' else 0
        # loose part count
        parts=0
        if o.type=='MESH' and cn=='LAB-SERVICES':
            bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
            seen=set()
            for v in bm.verts:
                if v.index in seen: continue
                parts+=1; st=[v]; seen.add(v.index)
                while st:
                    x=st.pop()
                    for e in x.link_edges:
                        w=e.other_vert(x)
                        if w.index not in seen: seen.add(w.index); st.append(w)
            bm.free()
        print(o.name,o.type,n,"parts",parts,bb(o), [m.name for m in getattr(o.data,'materials',[])][:2])
