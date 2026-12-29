# Cycle 58: bake the v9 scene lighting into lightmap atlases and export a GLB for the HTML (three.js).
# usage: blender -b v9.blend --python bake_glb.py -- out.glb RES SPP
import bpy, sys, os, bmesh, time
a = sys.argv[sys.argv.index('--')+1:]
out, RES, SPP = a[0], int(a[1]), int(a[2])
RESROOM = int(a[3]) if len(a) > 3 else RES
odir = os.path.dirname(os.path.abspath(out))
sc = bpy.context.scene
p = bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type = 'OPTIX'; p.get_devices()
for d in p.devices: d.use = d.type == 'OPTIX'
sc.render.engine = 'CYCLES'; sc.cycles.device = 'GPU'; sc.cycles.samples = SPP
sc.render.bake.margin = 6; sc.render.bake.use_clear = True

# 1. visible geometry only, everything as plain meshes
for o in list(sc.objects):
    if o.type in ('MESH', 'CURVE', 'FONT') and (o.hide_render or not o.visible_get()):
        bpy.data.objects.remove(o)
bpy.ops.object.select_all(action='DESELECT')
for o in sc.objects:
    if o.type in ('CURVE', 'FONT', 'MESH'):
        o.select_set(True); bpy.context.view_layer.objects.active = o
bpy.ops.object.convert(target='MESH')
meshes = [o for o in sc.objects if o.type == 'MESH']
for o in meshes:
    if o.data.users > 1: o.data = o.data.copy()

# split combined per-element parts so they can move with their prism / flap in the HTML
def split_assign(name, targets, prefix, axes, parent):
    o = bpy.data.objects[name]
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='LOOSE')
    bpy.ops.object.mode_set(mode='OBJECT')
    parts = [x for x in bpy.context.selected_objects]
    for x in parts:
        bpy.ops.object.select_all(action='DESELECT'); x.select_set(True); bpy.context.view_layer.objects.active = x
        bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='BOUNDS')
        t = min(targets, key=lambda q: sum((q.location[k] - x.location[k])**2 for k in axes))
        x.name = prefix + t.name.split(' ', 1)[1]
        if parent:
            mw = x.matrix_world.copy(); x.parent = t; x.matrix_world = mw
    print('split', name, len(parts), flush=True)
    return parts
flaps = [o for o in sc.objects if o.name.startswith('Flap ')]
prisms = [o for o in sc.objects if o.name.startswith('Prism ')]
split_assign('01A-100-FLAPS / turq', flaps, 'FlapEdge ', (1, 2), True)
split_assign('01B-ROUGHNESS / blue', prisms, 'Cap ', (0, 1), False)
meshes = [o for o in sc.objects if o.type == 'MESH']

def is_glass(o):
    return any(s.material and any(k in s.material.name.lower() for k in ('glass', 'window', 'lens'))
               for s in o.material_slots) and len(o.material_slots) == 1
def coll(o): return o.users_collection[0].name if o.users_collection else ''
room = [o for o in meshes if coll(o).startswith('LAB-') and not is_glass(o)]
rig = [o for o in meshes if not coll(o).startswith('LAB-') and not is_glass(o)]
glass = [o for o in meshes if is_glass(o)]
print('room', len(room), 'rig', len(rig), 'glass', [o.name for o in glass])

def unwrap(objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        if 'LM' not in o.data.uv_layers: o.data.uv_layers.new(name='LM')
        o.data.uv_layers.active = o.data.uv_layers['LM']
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.0, area_weight=0.0, correct_aspect=True, scale_to_bounds=False)
    bpy.ops.uv.pack_islands(udim_source='CLOSEST_UDIM', rotate=True, margin_method='FRACTION', margin=0.002)
    bpy.ops.object.mode_set(mode='OBJECT')

def bake(objs, name):
    r = RESROOM if name == 'lm_room' else RES
    img = bpy.data.images.new(name, r, r, alpha=False, float_buffer=True)
    mats = {s.material for o in objs for s in o.material_slots if s.material}
    for m in mats:
        m.use_nodes = True
        n = m.node_tree.nodes.get('LMBAKE') or m.node_tree.nodes.new('ShaderNodeTexImage')
        n.name = 'LMBAKE'; n.image = img
        for x in m.node_tree.nodes: x.select = False
        n.select = True; m.node_tree.nodes.active = n
    # bake one joined copy (same LM UVs as the separate objects): one Cycles sync instead of hundreds
    bpy.ops.object.select_all(action='DESELECT')
    cps = []
    for o in objs:
        c = o.copy(); c.data = o.data.copy(); sc.collection.objects.link(c); cps.append(c)
    for o in objs: o.hide_render = True
    for c in cps: c.select_set(True)
    bpy.context.view_layer.objects.active = cps[0]
    bpy.ops.object.join(); j = bpy.context.view_layer.objects.active
    j.data.uv_layers.active = j.data.uv_layers['LM']
    bpy.ops.object.select_all(action='DESELECT'); j.select_set(True); bpy.context.view_layer.objects.active = j
    t0 = time.time(); print('bake start', name, len(j.data.polygons), flush=True)
    bpy.ops.object.bake(type='COMBINED', pass_filter={'DIRECT', 'INDIRECT', 'DIFFUSE', 'EMIT', 'TRANSMISSION'},
                        margin=6, use_clear=True)
    print('bake done', name, round(time.time()-t0), 's', flush=True)
    bpy.data.objects.remove(j)
    for o in objs: o.hide_render = False
    # store with filmic-like view transform baked in: save as 8-bit PNG through scene colour management
    path = os.path.join(odir, name + '.png')
    img.filepath_raw = path; img.file_format = 'PNG'
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_depth = '8'
    img.save_render(path, scene=sc)
    print('baked', name, path)
    return path

for g, nm in ((rig, 'lm_rig'), (room, 'lm_room')):
    t0 = time.time(); unwrap(g); print('unwrap', nm, round(time.time()-t0), 's', flush=True)
paths = {nm: bake(g, nm) for g, nm in ((rig, 'lm_rig'), (room, 'lm_room'))}

# 2. replace materials with one emissive-style material per atlas (three.js uses it unlit)
def lm_mat(name, path):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission')
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path); uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'LM'
    nt.links.new(uv.outputs[0], t.inputs[0]); nt.links.new(t.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o.inputs[0])
    return m
for g, nm in ((rig, 'lm_rig'), (room, 'lm_room')):
    m = lm_mat(nm, paths[nm])
    for o in g:
        o.data.materials.clear(); o.data.materials.append(m)
        for u in [u for u in o.data.uv_layers if u.name != 'LM']: o.data.uv_layers.remove(u)
gm = bpy.data.materials.new('glass'); gm.use_nodes = True
b = gm.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.75, .85, .9, 1); b.inputs['Alpha'].default_value = .12
gm.blend_method = 'BLEND'
for o in glass:
    o.data.materials.clear(); o.data.materials.append(gm)

bpy.ops.object.select_all(action='DESELECT')
for o in rig + room + glass: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True, export_normals=False,
                          export_image_format='JPEG', export_image_quality=85, export_apply=True,
                          export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=6,
                          export_draco_position_quantization=14, export_draco_texcoord_quantization=12,
                          export_lights=False, export_cameras=False)
print('GLB', out, os.path.getsize(out)//1024, 'kB')
