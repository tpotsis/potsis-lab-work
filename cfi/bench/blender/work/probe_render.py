import bpy
sc=bpy.context.scene
p=bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'; p.get_devices()
for d in p.devices: d.use = d.type=='OPTIX'; print(d.name,d.type,d.use)
sc.cycles.device='GPU'
print("view",sc.view_settings.view_transform,sc.view_settings.look,sc.view_settings.exposure,"denoise",sc.cycles.use_denoising,"world",bpy.context.scene.world.name)
for o in bpy.data.collections['Illumination'].objects: print(o.name,o.data.type,round(o.data.energy,1),tuple(round(v,2) for v in o.location))
