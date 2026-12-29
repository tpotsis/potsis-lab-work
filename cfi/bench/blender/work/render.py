import bpy, sys
a=sys.argv[sys.argv.index('--')+1:]
pct,spp,out=int(a[0]),int(a[1]),a[2]
cam=a[3] if len(a)>3 else None
sc=bpy.context.scene
p=bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'; p.get_devices()
for d in p.devices: d.use = d.type=='OPTIX'
sc.cycles.device='GPU'; sc.render.resolution_percentage=pct; sc.cycles.samples=spp
sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'
if cam: sc.camera=bpy.data.objects[cam]
sc.render.filepath=out; bpy.ops.render.render(write_still=True)
