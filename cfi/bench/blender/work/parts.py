import bpy, bmesh
from mathutils import Vector
c=bpy.data.collections['LAB-SERVICES']
for o in c.objects:
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
    seen=set(); out=[]
    for v in bm.verts:
        if v.index in seen: continue
        st=[v]; seen.add(v.index); vs=[]
        while st:
            x=st.pop(); vs.append(o.matrix_world@x.co)
            for e in x.link_edges:
                w=e.other_vert(x)
                if w.index not in seen: seen.add(w.index); st.append(w)
        mn=[round(min(p[i] for p in vs),2) for i in range(3)]; mx=[round(max(p[i] for p in vs),2) for i in range(3)]
        out.append((mn,mx))
    # summarize unique-ish
    print("##",o.name,len(out))
    for mn,mx in out[:8]: print("   ",mn,mx)
    bm.free()
