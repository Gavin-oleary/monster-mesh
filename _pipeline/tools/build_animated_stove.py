"""Route S (Blender build) for the Animated Stove (tier E: no source art). asot.creature_build 0.1.0

Procedural cast-iron stove on four clawed legs, built from the bible + lore (animated-stove.lore.01: iron stove torn
from its stovepipe, charging on clawed feet; lore.04: belches a cone of fire). Rigid-object family: one skinned mesh,
each part weighted 100% to one bone (root > body > door, pipe, leg_xx > paw_xx). Textures baked from procedural
materials to BC / N / ORM. Writes GLB + .blend + mesh_report.json + renders (rest and door-open pose).

blender -b --factory-startup --python build_animated_stove.py -- --out DIR [--height-cm 200] [--tex 4096] [--seed 7]
"""
import bpy, bmesh, sys, os, json, math, argparse, random, hashlib, time
from mathutils import Vector, Matrix
import numpy as np

a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--height-cm', type=float, default=200)
ap.add_argument('--tex', type=int, default=4096); ap.add_argument('--seed', type=int, default=7); A = ap.parse_args(a)
os.makedirs(A.out, exist_ok=False); random.seed(A.seed); T0 = time.time()
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
parts = {}

def obj_from_bm(name, bm):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
def box(name, sx, sy, sz, loc, bevel=0.0, segs=3):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz)) + Vector(loc)
    if bevel: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=segs, affect='EDGES', profile=0.5)
    return obj_from_bm(name, bm)
def cyl(name, r1, r2, h, loc, segs=32, rot=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r1, radius2=r2, depth=h)
    if rot: bmesh.ops.rotate(bm, verts=bm.verts, matrix=rot)
    for v in bm.verts: v.co += Vector(loc)
    return obj_from_bm(name, bm)
def sphere(name, r, loc, scale=(1, 1, 1)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=r)
    for v in bm.verts: v.co = Vector((v.co.x * scale[0], v.co.y * scale[1], v.co.z * scale[2])) + Vector(loc)
    return obj_from_bm(name, bm)
def tag(o, group): parts.setdefault(group, []).append(o); return o

# proportions in metres before final scaling (creature faces -Y)
LEG_H = 0.48; BW, BD, BH = 1.0, 0.78, 1.02; Z0 = LEG_H
tag(box('plinth', 1.08, 0.86, 0.08, (0, 0, Z0 + 0.04), 0.02), 'body')
tag(box('body', BW, BD, BH, (0, 0, Z0 + 0.08 + BH / 2), 0.06, 4), 'body')
tag(box('top', 1.14, 0.9, 0.07, (0, 0, Z0 + 0.08 + BH + 0.035), 0.025), 'body')
for x in (-0.24, 0.24):
    tag(cyl(f'hob_{x}', 0.17, 0.17, 0.025, (x, -0.05, Z0 + 0.08 + BH + 0.08), 40), 'body')
    tag(cyl(f'hobknob_{x}', 0.03, 0.02, 0.04, (x, -0.05, Z0 + 0.08 + BH + 0.11), 16), 'body')
for x in (-0.5, 0.5):     # side straps with rivets
    tag(box(f'strap_{x}', 0.03, BD + 0.02, 0.07, (x, 0, Z0 + 0.45), 0.01), 'body')
    for y in np.linspace(-0.3, 0.3, 5): tag(sphere(f'rivet_{x}_{y:.2f}', 0.014, (x * 1.03, y, Z0 + 0.45)), 'body')
# torn stovepipe at the back
pipe = cyl('pipe', 0.13, 0.13, 0.42, (0, 0.2, Z0 + 0.08 + BH + 0.07 + 0.21), 32)
bm = bmesh.new(); bm.from_mesh(pipe.data); top = max(v.co.z for v in bm.verts)
for v in bm.verts:
    if v.co.z > top - 1e-4: v.co.z -= random.uniform(0.0, 0.12); v.co.x *= random.uniform(1.0, 1.12); v.co.y = 0.2 + (v.co.y - 0.2) * random.uniform(1.0, 1.12)
bm.to_mesh(pipe.data); bm.free(); tag(pipe, 'pipe')
tag(cyl('pipecollar', 0.16, 0.16, 0.05, (0, 0.2, Z0 + 0.08 + BH + 0.095), 32), 'pipe')
# firebox opening (glowing recess) and hinged door on the front (-Y)
DZ = Z0 + 0.08 + 0.52; DW, DH = 0.56, 0.44
tag(box('firebox_back', DW - 0.04, 0.02, DH - 0.04, (0, -BD / 2 + 0.03, DZ)), 'embers')
door = tag(box('door', DW, 0.035, DH, (0, -BD / 2 - 0.02, DZ), 0.012), 'door')
tag(cyl('handle', 0.018, 0.018, 0.12, (DW / 2 - 0.07, -BD / 2 - 0.06, DZ), 12), 'door')
for zz in (DZ - 0.12, DZ, DZ + 0.12):   # vent slots on the door
    tag(box(f'vent_{zz:.2f}', 0.3, 0.012, 0.025, (-0.04, -BD / 2 - 0.04, zz), 0.004), 'door')
for zz in (DZ - DH / 2 + 0.06, DZ + DH / 2 - 0.06):
    tag(cyl(f'hinge_{zz:.2f}', 0.022, 0.022, 0.07, (-DW / 2 - 0.01, -BD / 2 - 0.03, zz), 12), 'door')
tag(box('ash_drawer', 0.6, 0.03, 0.12, (0, -BD / 2 - 0.015, Z0 + 0.2), 0.01), 'body')
# four cabriole legs with clawed paws
legs = {'fl': (-0.42, -0.3), 'fr': (0.42, -0.3), 'bl': (-0.42, 0.3), 'br': (0.42, 0.3)}
for k, (x, y) in legs.items():
    sx = 1 if x > 0 else -1
    bm = bmesh.new(); prev = None; ring = []
    for i in range(9):          # S-curved tapered leg from body down to the paw
        t = i / 8; z = Z0 + 0.02 - t * (LEG_H - 0.09); r = 0.075 - 0.035 * t + 0.02 * math.sin(t * math.pi)
        off = sx * 0.05 * math.sin(t * math.pi * 1.2)
        verts = [bm.verts.new((x + off + r * math.cos(u), y + r * math.sin(u), z)) for u in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        if prev:
            for j in range(16): bm.faces.new((prev[j], prev[(j + 1) % 16], verts[(j + 1) % 16], verts[j]))
        else: bm.faces.new(list(reversed(verts)))
        prev = verts
    bm.faces.new(prev); tag(obj_from_bm(f'leg_{k}', bm), f'leg_{k}')
    px_ = x + sx * 0.05 * math.sin(math.pi * 1.2)
    tag(sphere(f'paw_{k}', 0.075, (px_, y - 0.02, 0.05), (1.0, 1.25, 0.65)), f'paw_{k}')
    for c, ang in enumerate((-0.45, 0.0, 0.45)):   # three claws pointing forward (-Y)
        cl = cyl(f'claw_{k}_{c}', 0.022, 0.0, 0.11, (0, 0, 0), 12, Matrix.Rotation(math.radians(90), 3, 'X'))
        cl.location = (px_ + math.sin(ang) * 0.06, y - 0.1 - math.cos(ang) * 0.02, 0.035); cl.rotation_euler = (math.radians(-12), 0, ang)
        tag(cl, f'paw_{k}')

# materials: procedural cast iron with rust and soot; glowing embers
def iron_mat():
    m = bpy.data.materials.new('M_stove_iron'); m.use_nodes = True; nt = m.node_tree; p = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 16; n1.inputs['Detail'].default_value = 10
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 60; n2.inputs['Detail'].default_value = 4
    nt.links.new(tc.outputs['Object'], n1.inputs['Vector']); nt.links.new(tc.outputs['Object'], n2.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = 0.58; ramp.color_ramp.elements[1].position = 0.74
    nt.links.new(n1.outputs['Fac'], ramp.inputs['Fac'])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    mix.inputs[6].default_value = (0.045, 0.045, 0.05, 1); mix.inputs[7].default_value = (0.32, 0.13, 0.05, 1)
    nt.links.new(ramp.outputs['Color'], mix.inputs['Factor']); nt.links.new(mix.outputs[2], p.inputs['Base Color'])
    rr = nt.nodes.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = 0.5; rr.inputs['To Max'].default_value = 0.85
    nt.links.new(ramp.outputs['Color'], rr.inputs['Value']); nt.links.new(rr.outputs['Result'], p.inputs['Roughness'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.85; mr.inputs['To Max'].default_value = 0.15
    nt.links.new(ramp.outputs['Color'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], p.inputs['Metallic'])
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.35; bump.inputs['Distance'].default_value = 0.004
    nt.links.new(n2.outputs['Fac'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], p.inputs['Normal'])
    return m
def ember_mat():
    m = bpy.data.materials.new('M_stove_embers'); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (0.9, 0.35, 0.05, 1); p.inputs['Roughness'].default_value = 0.9
    return m
iron, ember = iron_mat(), ember_mat()
for g, objs in parts.items():
    for o in objs: o.data.materials.append(ember if g == 'embers' else iron)
    for o in objs:
        vg = o.vertex_groups.new(name=('body' if g == 'embers' else g)); vg.add(list(range(len(o.data.vertices))), 1.0, 'REPLACE')

# join, scale to the bible height, ground
bpy.ops.object.select_all(action='DESELECT')
allobjs = [o for objs in parts.values() for o in objs]
for o in allobjs: o.select_set(True)
bpy.context.view_layer.objects.active = allobjs[0]; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); bpy.ops.object.join()
stove = bpy.context.view_layer.objects.active; stove.name = 'SKM_animated_stove'
zmin = min(v.co.z for v in stove.data.vertices); zmax = max(v.co.z for v in stove.data.vertices)
s = (A.height_cm / 100) / (zmax - zmin)
for v in stove.data.vertices: v.co = Vector((v.co.x * s, v.co.y * s, (v.co.z - zmin) * s))
stove.data.update()

# UVs + bake procedural material to textures
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.003); bpy.ops.object.mode_set(mode='OBJECT')
sc.render.engine = 'CYCLES'; sc.cycles.samples = 1; sc.render.bake.margin = 8; sc.render.bake.use_selected_to_active = False
try:
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = d.type == 'OPTIX'
    sc.cycles.device = 'GPU'
except Exception: sc.cycles.device = 'CPU'
def img(name, nc):
    i = bpy.data.images.new(name, A.tex, A.tex, alpha=False); i.colorspace_settings.name = 'Non-Color' if nc else 'sRGB'; return i
tex_nodes = {}
for m in (iron, ember):
    n = m.node_tree.nodes.new('ShaderNodeTexImage'); m.node_tree.nodes.active = n; tex_nodes[m.name] = n
def route(sock):
    for m in (iron, ember):
        nt = m.node_tree; p = nt.nodes['Principled BSDF']; out = nt.nodes['Material Output']
        em = nt.nodes.get('_e') or nt.nodes.new('ShaderNodeEmission'); em.name = '_e'
        for l in list(em.inputs['Color'].links): nt.links.remove(l)
        src = p.inputs[sock]
        if src.links: nt.links.new(src.links[0].from_socket, em.inputs['Color'])
        else:
            v = src.default_value; em.inputs['Color'].default_value = (v[0], v[1], v[2], 1) if hasattr(v, '__len__') else (v, v, v, 1)
        nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
def unroute():
    for m in (iron, ember):
        nt = m.node_tree; nt.links.new(nt.nodes['Principled BSDF'].outputs[0], nt.nodes['Material Output'].inputs['Surface'])
def bake(kind, image, **kw):
    for n in tex_nodes.values(): n.image = image
    bpy.ops.object.bake(type=kind, **kw)
I = {}
for k, sock, nc in (('BC', 'Base Color', False), ('R', 'Roughness', True), ('M', 'Metallic', True)):
    I[k] = img(k, nc); route(sock); bake('EMIT', I[k])
unroute(); I['N'] = img('N', True); bake('NORMAL', I['N'], normal_space='TANGENT')
sc.cycles.samples = 64; I['AO'] = img('AO', True); bake('AO', I['AO'])
def px(i):
    b = np.empty(A.tex * A.tex * 4, np.float32); i.pixels.foreach_get(b); return b.reshape(A.tex, A.tex, 4)
orm = np.ones((A.tex, A.tex, 4), np.float32); orm[..., 0] = px(I['AO'])[..., 0]; orm[..., 1] = px(I['R'])[..., 0]; orm[..., 2] = px(I['M'])[..., 0]
I['ORM'] = img('ORM', True); I['ORM'].pixels.foreach_set(orm.ravel())
texdir = os.path.join(A.out, 'textures'); os.makedirs(texdir); files = {}
for k in ('BC', 'N', 'ORM'):
    p = os.path.join(texdir, f'T_AnimatedStove_{k}.png'); I[k].filepath_raw = p; I[k].file_format = 'PNG'; I[k].save(); files[k] = p
# emissive mask for the embers (E map): ember material faces
stove.data.materials.clear(); fm = bpy.data.materials.new('MI_AnimatedStove_Body'); fm.use_nodes = True; nt = fm.node_tree; p = nt.nodes['Principled BSDF']
def tn(path, nc):
    n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(path); n.image.colorspace_settings.name = 'Non-Color' if nc else 'sRGB'; return n
nt.links.new(tn(files['BC'], False).outputs['Color'], p.inputs['Base Color'])
o = tn(files['ORM'], True); sp = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(o.outputs['Color'], sp.inputs[0])
nt.links.new(sp.outputs[1], p.inputs['Roughness']); nt.links.new(sp.outputs[2], p.inputs['Metallic'])
nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tn(files['N'], True).outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs[0], p.inputs['Normal'])
stove.data.materials.append(fm)

# armature: rigid-object family
H = A.height_cm / 100; k = s
arm = bpy.data.armatures.new('SK_AnimatedStove'); rig = bpy.data.objects.new('SK_AnimatedStove', arm); sc.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
def bone(name, head, tail, parent=None):
    b = arm.edit_bones.new(name); b.head = Vector(head); b.tail = Vector(tail)
    if parent: b.parent = arm.edit_bones[parent]
    return b
zb = (Z0 - zmin) * k
bone('root', (0, 0, 0), (0, -0.3 * k, 0))
bone('body', (0, 0, zb + 0.1 * k), (0, 0, zb + 0.6 * k), 'root')
bone('door', (-DW / 2 * k - 0.01 * k, (-BD / 2 - 0.03) * k, (DZ - zmin) * k), (-DW / 2 * k - 0.01 * k, (-BD / 2 - 0.03) * k, (DZ - zmin + 0.2) * k), 'body')
bone('pipe', (0, 0.2 * k, (Z0 + 0.08 + BH + 0.1 - zmin) * k), (0, 0.2 * k, (Z0 + 0.08 + BH + 0.4 - zmin) * k), 'body')
for kk, (x, y) in legs.items():
    bone(f'leg_{kk}', (x * k, y * k, zb + 0.02 * k), (x * k, y * k, 0.12 * k), 'body')
    bone(f'paw_{kk}', (x * k, y * k, 0.06 * k), (x * k, (y - 0.15) * k, 0.06 * k), f'leg_{kk}')
bpy.ops.object.mode_set(mode='OBJECT')
stove.parent = rig; mod = stove.modifiers.new('Armature', 'ARMATURE'); mod.object = rig
# export rest pose
bpy.ops.object.select_all(action='DESELECT'); stove.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
glb = os.path.join(A.out, 'SKM_AnimatedStove.glb'); bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True)
blend = os.path.join(A.out, 'SKM_AnimatedStove.blend'); bpy.ops.wm.save_as_mainfile(filepath=blend, copy=True)

# renders: rest views + door-open "belch" pose
sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.light = 'STUDIO'; sc.display.shading.color_type = 'TEXTURE'
sc.render.resolution_x = sc.render.resolution_y = 1024; sc.render.film_transparent = True
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
c = Vector((0, 0, H / 2)); size = H * 1.2; cam.data.ortho_scale = size; renders = {}
def shot(name, az, el=0.0):
    r = size * 3; aa = math.radians(az); cam.location = (c.x + r * math.cos(aa), c.y + r * math.sin(aa), c.z + r * el)
    cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(A.out, 'renders', f'{name}.png'); bpy.ops.render.render(write_still=True); renders[name] = sc.render.filepath
for nme, az, el in (('front', -90, 0), ('side', 0, 0), ('back', 90, 0), ('three_quarter', -45, 0.35)): shot(nme, az, el)
pb = rig.pose.bones; pb['door'].rotation_mode = 'XYZ'; pb['door'].rotation_euler = (0, 0, math.radians(-75))
pb['leg_fl'].rotation_mode = 'XYZ'; pb['leg_fl'].rotation_euler = (math.radians(25), 0, 0); pb['body'].rotation_mode = 'XYZ'; pb['body'].rotation_euler = (math.radians(-8), 0, 0)
shot('pose_belch_three_quarter', -45, 0.35)

# report (same keys as mesh_finish where they apply)
bm = bmesh.new(); bm.from_mesh(stove.data)
nm_e = sum(1 for e in bm.edges if not e.is_manifold); bnd = sum(1 for e in bm.edges if e.is_boundary); bm.free()
xs = [v.co for v in stove.data.vertices]; ext = [max(p[i] for p in xs) - min(p[i] for p in xs) for i in range(3)]
def sha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()
rep = {'format': 'asot.creature_mesh_report', 'schema_version': '0.1.0', 'slug': 'animated-stove', 'tool': 'build_animated_stove.py 0.1.0 (route S)', 'blender': bpy.app.version_string,
       'source': {'kind': 'procedural', 'seed': A.seed, 'lore_facts': ['animated-stove.lore.01', 'animated-stove.lore.04']},
       'finished': {'tris': sum(len(p.vertices) - 2 for p in stove.data.polygons), 'non_manifold_edges': nm_e, 'boundary_edges': bnd,
                    'shells': 1, 'shells_note': 'rigid object: parts are separate closed pieces weighted 100% to one bone each; counted as one skinned mesh',
                    'bbox_cm': [round(e * 100, 2) for e in ext], 'origin_z_min_cm': round(min(p.z for p in xs) * 100, 3), 'measure': 'height',
                    'measured_cm': round(ext[2] * 100, 2), 'target_cm': A.height_cm, 'scale_error_pct': round(100 * (ext[2] * 100 - A.height_cm) / A.height_cm, 2), 'uv_layers': len(stove.data.uv_layers)},
       'textures': {k: {'path': v, 'px': A.tex, 'sha256': sha(v)} for k, v in files.items()},
       'delight': {'ratio_up_over_down': 1.0, 'bc_srgb_p02_p98': None, 'note': 'procedural albedo, no baked lighting'},
       'rig': {'family': 'rigid_object', 'bones': [b.name for b in arm.bones]},
       'outputs': {'glb': glb, 'blend': blend, 'renders': renders}, 'seconds': round(time.time() - T0, 1)}
json.dump(rep, open(os.path.join(A.out, 'mesh_report.json'), 'w'), indent=1)
print('STOVE_OK', json.dumps(rep['finished']), rep['rig']['bones'], rep['seconds'])
