"""Review a skinned creature rig: bone stats, skin stats, bone overlay and a 45-degree chain deformation test.

blender -b --factory-startup --python rig_review.py -- <rig.glb|rig.blend> <out_dir> <label> [--chains N] [--deg 45]

Stats: bone count, deform bones, unweighted deform bones, max / mean influences per vertex, vertices without weights.
Chains: linear leaf->base walks (same rule as tools/author_motion.py), the N longest by length (default 8).
Renders (Workbench, 2 views: side from +X, three-quarter front): rest with bone overlay, posed (each chain's base bone
rotated by --deg about the axis perpendicular to the chain and world Z, so limbs swing and necks/tails bend).
Writes <out>/<label>_review.json and <label>_{rest,pose}_{side,34}.png.
"""
import bpy, sys, os, json, math, bmesh
from mathutils import Vector, Quaternion, Matrix

args = sys.argv[sys.argv.index('--') + 1:]
SRC, OUT, LABEL = args[:3]
NCH = int(args[args.index('--chains') + 1]) if '--chains' in args else 8
DEG = float(args[args.index('--deg') + 1]) if '--deg' in args else 45.0
os.makedirs(OUT, exist_ok=True)
if SRC.endswith('.blend'):
    bpy.ops.wm.open_mainfile(filepath=SRC)
else:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC)
sc = bpy.context.scene
arm = next(o for o in sc.objects if o.type == 'ARMATURE')
skinned = [o for o in sc.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' and m.object == arm for m in o.modifiers)]
mesh = max(skinned, key=lambda o: len(o.data.vertices)) if skinned else None
for o in [o for o in sc.objects if o.type == 'MESH' and o is not mesh]:
    o.hide_render = True
bones = arm.data.bones; M = arm.matrix_world
# ---- stats --------------------------------------------------------------------------------------------------------
st = {'source': SRC, 'label': LABEL, 'bones': len(bones), 'deform_bones': sum(b.use_deform for b in bones)}
if mesh:
    names = {g.index: g.name for g in mesh.vertex_groups}
    infl = [sum(1 for g in v.groups if g.weight > 1e-4 and names.get(g.group) in bones) for v in mesh.data.vertices]
    used = {names[g.group] for v in mesh.data.vertices for g in v.groups if g.weight > 1e-4 and g.group in names}
    st.update({'vertices': len(infl), 'max_influences': max(infl), 'mean_influences': round(sum(infl) / len(infl), 2),
               'vertices_over_4_influences': sum(1 for i in infl if i > 4), 'vertices_without_weights': sum(1 for i in infl if i == 0),
               'unweighted_deform_bones': sorted(b.name for b in bones if b.use_deform and b.name not in used)})
    st['unweighted_deform_bone_count'] = len(st['unweighted_deform_bones'])
# ---- chains --------------------------------------------------------------------------------------------------------
def blen(b): return ((M @ b.tail_local) - (M @ b.head_local)).length
chains = []
for leaf in [b for b in bones if not b.children]:
    c = [leaf]
    while c[-1].parent and c[-1].parent.parent and len(c[-1].parent.children) == 1:
        c.append(c[-1].parent)
    c.reverse()
    if len(c) >= 2:
        chains.append(c)
chains.sort(key=lambda c: -sum(blen(b) for b in c))
chains = chains[:NCH]
st['test_chains'] = [[b.name for b in c] for c in chains]
# ---- scene: lights, camera, materials ---------------------------------------------------------------------------
pts = [mesh.matrix_world @ v.co for v in mesh.data.vertices] if mesh else [M @ b.head_local for b in bones]
lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
ctr = (lo + hi) / 2; size = (hi - lo).length
sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.light = 'STUDIO'; sc.display.shading.color_type = 'OBJECT'
sc.display.shading.show_xray = True; sc.display.shading.xray_alpha = 0.55
sc.render.resolution_x = sc.render.resolution_y = 900; sc.render.film_transparent = False
sc.world = sc.world or bpy.data.worlds.new('W')
if mesh:
    mesh.color = (0.75, 0.72, 0.68, 1)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = size * 0.95
def look(frm):
    cam.location = frm; d = ctr - frm; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
VIEWS = {'side': ctr + Vector((size * 2, 0, 0)), '34': ctr + Vector((size * 1.4, -size * 1.4, size * 0.6))}
# ---- bone sticks (re-built for each pose from pose-space matrices) -------------------------------------------------
role_col = {}
for i, c in enumerate(chains):
    col = [(0.95, 0.25, 0.2), (0.2, 0.6, 0.95), (0.2, 0.85, 0.35), (0.95, 0.8, 0.15), (0.75, 0.35, 0.95), (0.95, 0.55, 0.2), (0.2, 0.9, 0.9), (0.9, 0.4, 0.7)][i % 8]
    for b in c: role_col[b.name] = col
def sticks(name):
    old = bpy.data.objects.get(name)
    if old: bpy.data.objects.remove(old)
    bm = bmesh.new(); r = size * 0.006
    for pb in arm.pose.bones:
        h = M @ pb.head; t = M @ pb.tail; d = t - h
        if d.length < 1e-6: continue
        q = d.to_track_quat('Z', 'Y'); mat = Matrix.Translation(h) @ q.to_matrix().to_4x4()
        geom = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=r * 1.8, radius2=r * 0.6, depth=d.length,
                                     matrix=mat @ Matrix.Translation((0, 0, d.length / 2)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.color = (0.1, 0.9, 0.3, 1)
    return ob
def render_all(tag):
    s = sticks('bone_sticks')
    for vn, frm in VIEWS.items():
        look(frm); sc.render.filepath = os.path.join(OUT, f'{LABEL}_{tag}_{vn}.png'); bpy.ops.render.render(write_still=True)
    return s
for pb in arm.pose.bones:
    pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = Quaternion(); pb.location = Vector()
bpy.context.view_layer.update(); render_all('rest')
# ---- deformation pose ------------------------------------------------------------------------------------------
for c in chains:
    b0 = c[0]; pb = arm.pose.bones[b0.name]
    d = ((M @ c[-1].tail_local) - (M @ b0.head_local)).normalized()
    ax_w = d.cross(Vector((0, 0, 1)))
    if ax_w.length < 0.2: ax_w = d.cross(Vector((1, 0, 0)))
    ax_w.normalize()
    rest = M.to_quaternion() @ b0.matrix_local.to_quaternion()
    pb.rotation_quaternion = rest.inverted() @ Quaternion(ax_w, math.radians(DEG)) @ rest
bpy.context.view_layer.update(); render_all('pose')
# rough volume-loss proxy: bounding-box diagonal change of the deformed mesh
if mesh:
    dg = bpy.context.evaluated_depsgraph_get(); ev = mesh.evaluated_get(dg).to_mesh()
    pp = [mesh.matrix_world @ v.co for v in ev.vertices]
    st['posed_bbox_m'] = [round(max(p[i] for p in pp) - min(p[i] for p in pp), 3) for i in range(3)]
    st['rest_bbox_m'] = [round(hi[i] - lo[i], 3) for i in range(3)]
json.dump(st, open(os.path.join(OUT, f'{LABEL}_review.json'), 'w'), indent=1)
print('REVIEW', json.dumps({k: v for k, v in st.items() if k not in ('test_chains', 'unweighted_deform_bones')}))
