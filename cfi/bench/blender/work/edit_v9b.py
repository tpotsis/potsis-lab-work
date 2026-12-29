# Second pass: smoke generator (2b) and helium cylinder (2c) visible beside the tunnel, cable cover, material realism.
import bpy, bmesh, math
from mathutils import Vector
D=bpy.data
col=D.collections.new("02-SUPPLY-CARTS"); D.collections['Environment'].children.link(col)
def newmat(name,rgb,rough,metal=0.0):
    m=D.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    return m
def box(name,mn,mx,m,bevel=0.004):
    me=D.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1.0)
    for v in bm.verts: v.co=Vector([(mn[i]+mx[i])/2+v.co[i]*(mx[i]-mn[i]) for i in range(3)])
    bm.to_mesh(me); bm.free(); ob=D.objects.new(name,me); me.materials.append(m); col.objects.link(ob)
    if bevel: b=ob.modifiers.new("bevel",'BEVEL'); b.width=bevel; b.segments=3
    return ob
def cyl(name,c,r,h,m,seg=48):
    me=D.meshes.new(name); bm=bmesh.new()
    bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=h)
    bm.to_mesh(me); bm.free(); ob=D.objects.new(name,me); me.materials.append(m); col.objects.link(ob)
    ob.location=Vector(c); 
    for p in me.polygons: p.use_smooth=True
    b=ob.modifiers.new("bevel",'BEVEL'); b.width=0.006; b.segments=3; b.limit_method='ANGLE'
    return ob
def hose(name,pts,r,m):
    cu=D.curves.new(name,'CURVE'); cu.dimensions='3D'; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
    for bp,p in zip(sp.bezier_points,pts):
        bp.co=Vector(p); bp.handle_left_type=bp.handle_right_type='AUTO'
    cu.bevel_depth=r; cu.bevel_resolution=4; ob=D.objects.new(name,cu); cu.materials.append(m); col.objects.link(ob); return ob
fl=-0.40
gas_grey=newmat("cyl grey",(0.36,0.37,0.37),0.45,0.2)
gas_brown=newmat("cyl brown",(0.23,0.12,0.06),0.45,0.1)
brass=newmat("brass",(0.62,0.45,0.20),0.30,1.0)
fog_black=newmat("fogger case",(0.02,0.02,0.022),0.55)
hose_m=newmat("hose",(0.04,0.04,0.045),0.6)
label=newmat("label",(0.75,0.74,0.70),0.6)
blk=D.materials['ink']; st=D.materials['steel']; rb=D.materials['rubber']; amber=D.materials['amber']
# helium cylinder on a hand truck, chained, at the tunnel side near the turntable
cx,cy=0.55,-1.52
box("Cylinder cart base",(cx-0.18,cy-0.18,fl),(cx+0.18,cy+0.14,fl+0.03),st)
for dx in (-0.16,0.16):
    box("Cylinder cart upright",(cx+dx-0.012,cy+0.12,fl),(cx+dx+0.012,cy+0.15,fl+1.05),st,0.002)
    cyl("Cylinder cart wheel",(cx+dx,cy+0.16,fl+0.07),0.07,0.04,rb).rotation_euler=(0,math.pi/2,0)
box("Cylinder cart chain bar",(cx-0.17,cy+0.12,fl+0.85),(cx+0.17,cy+0.15,fl+0.87),st,0.002)
cyl("Helium cylinder body",(cx,cy,fl+0.03+0.62),0.115,1.24,gas_grey)
cyl("Helium cylinder shoulder",(cx,cy,fl+0.03+1.24+0.06),0.105,0.12,gas_brown)
cyl("Helium valve",(cx,cy,fl+1.44),0.025,0.08,brass)
cyl("Helium regulator",(cx,cy-0.07,fl+1.50),0.035,0.06,brass).rotation_euler=(math.pi/2,0,0)
cyl("Regulator gauge",(cx+0.05,cy-0.08,fl+1.52),0.03,0.015,label).rotation_euler=(math.pi/2,0,0)
box("Cylinder tag",(cx-0.05,cy-0.12,fl+0.95),(cx+0.05,cy-0.113,fl+1.07),label,0.001)
hose("Helium line",[(cx,cy-0.10,fl+1.50),(cx-0.02,cy+0.10,fl+0.9),(0.50,-1.08,-0.10),(0.48,-1.02,-0.05)],0.004,D.materials.get('turq') or hose_m)
# heavy smoke generator (fogger) on the floor upstream of the turntable side
fx0,fx1,fy0,fy1=-0.45,0.20,-1.66,-1.34
box("Smoke generator case",(fx0,fy0,fl+0.05),(fx1,fy1,fl+0.40),fog_black,0.01)
box("Smoke generator panel",(fx0+0.04,fy0-0.003,fl+0.28),(fx0+0.22,fy0,fl+0.36),label,0.001)
box("Smoke generator handle",(fx0+0.20,fy0+0.10,fl+0.40),(fx1-0.20,fy0+0.13,fl+0.44),st,0.003)
for x in (fx0+0.06,fx1-0.06):
    for y in (fy0+0.05,fy1-0.05): cyl("Fogger foot",(x,y,fl+0.025),0.025,0.05,rb)
hose("Smoke duct",[(fx1-0.05,fy1-0.06,fl+0.30),(fx1+0.15,-1.20,-0.25),(0.70,-1.06,-0.08),(0.78,-1.02,-0.04)],0.022,hose_m)
# floor cable cover from the GPU rack / desk to the tunnel subframe
box("Cable cover",(3.10,-1.98,fl),(3.22,-1.02,fl+0.018),D.materials.get('amber') or label,0.004)
box("Cable cover2",(3.90,-2.05,fl),(4.30,-1.93,fl+0.018),D.materials.get('amber') or label,0.004)
# Material realism: less plastic sheen on white parts, muted arm colour rings
for n,r in [('milk',0.42),('bright',None)]:
    m=D.materials.get(n)
    if m and r: m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=r
for n,c in [('teal',(0.035,0.11,0.10)),('purple',(0.10,0.06,0.09))]:
    m=D.materials.get(n)
    if m: m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1)
# Slight photographic lens character: subtle barrel distortion, dispersion and vignette in the compositor
sc=bpy.context.scene; sc.use_nodes=True; nt=sc.node_tree
rl=nt.nodes.get('Render Layers') or nt.nodes.new('CompositorNodeRLayers')
comp=nt.nodes.get('Composite') or nt.nodes.new('CompositorNodeComposite')
ld=nt.nodes.new('CompositorNodeLensdist'); ld.inputs[1].default_value=-0.008; ld.inputs[2].default_value=0.004
# vignette: ellipse mask blurred, multiply
em=nt.nodes.new('CompositorNodeEllipseMask'); em.width=1.25; em.height=1.25
bl=nt.nodes.new('CompositorNodeBlur'); bl.filter_type='GAUSS'; bl.use_relative=True; bl.factor_x=bl.factor_y=0.35; bl.size_x=bl.size_y=400
mx=nt.nodes.new('CompositorNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=0.22
for l in list(comp.inputs['Image'].links): nt.links.remove(l)
src=rl.outputs['Image']
nt.links.new(src,ld.inputs['Image']); nt.links.new(ld.outputs['Image'],mx.inputs[1])
nt.links.new(em.outputs['Mask'],bl.inputs['Image']); nt.links.new(bl.outputs['Image'],mx.inputs[2])
nt.links.new(mx.outputs['Image'],comp.inputs['Image'])
