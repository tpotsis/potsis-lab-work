import bpy, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
sc=bpy.context.scene; cam=sc.camera
W=sc.render.resolution_x*sc.render.resolution_percentage/100; H=sc.render.resolution_y*sc.render.resolution_percentage/100
def px(p):
    v=w2c(sc,cam,Vector(p)); return [round(v.x*W,1),round((1-v.y)*H,1)]
out={}
for cn in ['03C-TRACKING','03B-PROBE-A','03B-PROBE-B','01C-INCIDENT-RAKE','02-SUPPLY-CARTS','04-WIND-TWIN','04-GPU-SERVER']:
    for o in bpy.data.collections[cn].objects:
        cs=[o.matrix_world@Vector(c) for c in o.bound_box]; c=sum(cs,Vector())/8
        out[cn+'|'+o.name]=[px(c),[round(x,2) for x in c]]
pts={'1a':(10.02,-0.6,1.3),'1b':(6.2,-0.35,0.12),'1c':(0.82,0,0.3),'2b':(-0.12,-1.5,0.0),'2c':(0.55,-1.52,0.7),
'3a':(-1.6,-0.5,0.9),'4a':(4.08,-2.55,0.2),'4b':(2.0,-2.45,0.85)}
for k,p in pts.items(): out['A'+k]=[px(p),p]
print('W,H',W,H)
json.dump(out,open('proj.json','w'),indent=0)
