# Edits Concordia_Laboratory.blend (v8) -> v9 for the supervisor's request of 29 Dec 2026.
import bpy, bmesh, sys
from mathutils import Vector, Matrix
D=bpy.data

# 1. Remove the Concordia sign and lettering (LAB-IDENTITY: sign panel, maroon bar, logo, lab name).
for n in ['LAB-IDENTITY / milk','LAB-IDENTITY / maroon','Concordia',
          'W I N D    E N G I N E E R I N G    L A B O R A T O R Y']:
    D.objects.remove(D.objects[n], do_unlink=True)

# 2. Remove the wall benches with instruments and the five wall racks (loose parts inside boxes).
boxes=[((1.2,3.15,-0.45),(12.8,4.15,0.80)),   # three benches and bench instruments
       ((-3.1,3.05,-0.45),(0.70,4.05,1.70))]  # five rack cabinets, vents and LEDs
def inside(mn,mx,b):
    return all(mn[i]>=b[0][i] and mx[i]<=b[1][i] for i in range(3))
removed=0
for o in list(D.collections['LAB-SERVICES'].objects):
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
    seen=set(); kill=[]
    for v in bm.verts:
        if v.index in seen: continue
        st=[v]; seen.add(v.index); vs=[]
        while st:
            x=st.pop(); vs.append(x)
            for e in x.link_edges:
                w=e.other_vert(x)
                if w.index not in seen: seen.add(w.index); st.append(w)
        P=[o.matrix_world@x.co for x in vs]
        mn=[min(p[i] for p in P) for i in range(3)]; mx=[max(p[i] for p in P) for i in range(3)]
        if any(inside(mn,mx,b) for b in boxes): kill+=vs; removed+=1
    if kill:
        bmesh.ops.delete(bm, geom=list(set(kill)), context='VERTS'); bm.to_mesh(o.data)
    bm.free()
    if len(o.data.vertices)==0: D.objects.remove(o, do_unlink=True)
print("removed parts",removed)

# 3. Enlarge the control desk: scale about its rear-left floor corner, length x1.75, depth x1.35.
desk=[o for o in D.collections['04-CONTROL-DESK'].objects]
piv=Vector((0.72,-1.98,0.0))
S=Matrix.Diagonal((1.75,1.35,1.0,1.0))
T=Matrix.Translation(piv)@S@Matrix.Translation(-piv)
for o in desk: o.matrix_world=T@o.matrix_world
# desk top now x 0.72..3.66, y -3.06..-1.98 ; move monitor group to stay centred-left on the bigger top
for o in D.collections['04-WIND-TWIN'].objects:
    o.location.x+=0.35; o.location.y-=0.12

# 4. GPU server: move the 4U chassis out from under the desk onto an open 19-inch rack at the desk's right end.
#    Keep the original server meshes, scale them to a 4U front (0.45 m wide, 0.18 m high) look via a new rack.
gpu=D.collections['04-GPU-SERVER']
for o in list(gpu.objects): D.objects.remove(o, do_unlink=True)
def mat(name): return D.materials[name]
def box(name,mn,mx,m,col):
    me=D.meshes.new(name); bm=bmesh.new()
    bmesh.ops.create_cube(bm,size=1.0)
    for v in bm.verts:
        v.co=Vector([ (mn[i]+mx[i])/2+v.co[i]*(mx[i]-mn[i]) for i in range(3)])
    bm.to_mesh(me); bm.free()
    ob=D.objects.new(name,me); me.materials.append(m); col.objects.link(ob)
    bev=ob.modifiers.new("bevel",'BEVEL'); bev.width=0.003; bev.segments=2; bev.limit_method='ANGLE'
    return ob
fl=-0.40           # floor level
x0,x1=3.78,4.38    # rack width 0.60 m
y0,y1=-3.05,-2.05  # rack depth 1.0 m
h=0.75             # 12U-ish rack height up to about desk height (0.78 m)
blk=mat('ink'); st=mat('steel'); gr=mat('green'); rb=mat('rubber')
# frame posts and top/bottom
for i,(xa,xb) in enumerate([(x0,x0+0.04),(x1-0.04,x1)]):
    for j,(ya,yb) in enumerate([(y0,y0+0.04),(y1-0.04,y1)]):
        box(f"GPU rack post {i}{j}",(xa,ya,fl+0.04),(xb,yb,fl+h),blk,gpu)
box("GPU rack top",(x0,y0,fl+h),(x1,y1,fl+h+0.025),blk,gpu)
box("GPU rack base",(x0,y0,fl),(x1,y1,fl+0.04),blk,gpu)
for xx in (x0+0.06,x1-0.06):
    box("GPU rack castor",(xx-0.025,y0+0.05,fl-0.0),(xx+0.025,y0+0.10,fl+0.03),rb,gpu)
# rails
for xa in (x0+0.04,x1-0.06):
    box("GPU rack rail",(xa,y0+0.04,fl+0.06),(xa+0.02,y0+0.06,fl+h-0.02),st,gpu)
# 4U GPU server (ESC8000A-E13P class): 0.44 wide, 0.177 high, 0.80 deep, upper position
sz0=fl+0.42; sz1=sz0+0.177
box("GPU server chassis",(x0+0.08,y0+0.035,sz0),(x1-0.08,y0+0.85,sz1),st,gpu)
box("GPU server bezel",(x0+0.06,y0+0.025,sz0),(x1-0.06,y0+0.04,sz1),blk,gpu)
# front drive bays / grille strips
for k in range(8):
    xa=x0+0.085+k*0.05
    box(f"GPU server bay {k}",(xa,y0+0.02,sz0+0.03),(xa+0.042,y0+0.026,sz0+0.15),rb,gpu)
box("GPU server LED",(x1-0.085,y0+0.018,sz1-0.025),(x1-0.075,y0+0.022,sz1-0.015),gr,gpu)
# 1U switch and 2U UPS below
box("Network switch",(x0+0.06,y0+0.03,sz0-0.10),(x1-0.06,y0+0.40,sz0-0.056),blk,gpu)
for k in range(12):
    xa=x0+0.09+k*0.03
    box(f"Switch port {k}",(xa,y0+0.026,sz0-0.09),(xa+0.02,y0+0.03,sz0-0.075),gr if k%3==0 else rb,gpu)
box("UPS",(x0+0.06,y0+0.03,fl+0.06),(x1-0.06,y0+0.70,fl+0.149),blk,gpu)
box("UPS display",(x0+0.25,y0+0.026,fl+0.09),(x0+0.33,y0+0.03,fl+0.12),gr,gpu)

# 5. Show item 1c (flow monitoring probe rake at the turntable entrance).
D.collections['01C-INCIDENT-RAKE'].hide_render=False
D.collections['01C-INCIDENT-RAKE'].hide_viewport=False
for vl in bpy.context.scene.view_layers:
    def walk(lc):
        if lc.collection.name=='01C-INCIDENT-RAKE': lc.exclude=False; lc.hide_viewport=False
        for c in lc.children: walk(c)
    walk(vl.layer_collection)
