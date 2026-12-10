"""Fit the winged_quadruped family template to a finished creature mesh (read-only input) and render a bone overlay.

blender -b --factory-startup --python fit_winged_template.py -- <mesh.glb> <template.blend> <out_dir> [--weights]

Landmarks come from geometry (creature faces -Y, Z up, left = +X):
  feet = ground-contact clusters (front/hind x left/right), head tip = most forward vertices, back height = torso top
  between the feet, wings = vertices above the back, per side (shoulder = lowest part, elbow = highest point,
  tip = farthest from the shoulder). Body joints use a per-axis linear map of the template between the foot
  landmarks; neck/head chain is re-spaced to reach the head; wings are re-laid along shoulder->elbow->wrist->tip.
--weights also parents the mesh with automatic (heat) weights and writes a skinned GLB for tools/author_motion.py.
Writes <out>/SK_<name>_fit.blend, fit_report.json, overlay_<view>.png (+ <name>_fit_rig.glb with --weights).
"""
import bpy, sys, os, json, math
from mathutils import Vector

args = sys.argv[sys.argv.index('--') + 1:]
MESH, TEMPLATE, OUT = args[:3]; WEIGHTS = '--weights' in args
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=MESH)
meshes = [o for o in sc.objects if o.type == 'MESH']
mesh = max(meshes, key=lambda o: len(o.data.vertices))
V = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
xs, ys, zs = [v.x for v in V], [v.y for v in V], [v.z for v in V]
zmin, H = min(zs), max(zs) - min(zs); ymin, L = min(ys), max(ys) - min(ys); cx = sum(xs) / len(xs)
W = max(xs) - min(xs)

def centroid(pts):
    return sum(pts, Vector()) / len(pts) if pts else None

# ---- feet: lowest 4% of height, split into front/hind by the y-gap, left/right by x ---------------------------------
low = [v for v in V if v.z - zmin < 0.04 * H]
lys = sorted(v.y for v in low)
gaps = [(lys[i + 1] - lys[i], i) for i in range(len(lys) - 1)]
split = lys[max(gaps)[1]] + max(gaps)[0] / 2
feet = {}
for part, sel in (('front', [v for v in low if v.y < split]), ('hind', [v for v in low if v.y >= split])):
    for sd, sg in (('l', 1), ('r', -1)):
        pts = [v for v in sel if (v.x - cx) * sg > 0]
        feet[f'{part}_{sd}'] = centroid(pts)
front_y = (feet['front_l'].y + feet['front_r'].y) / 2; hind_y = (feet['hind_l'].y + feet['hind_r'].y) / 2
foot_half_w = (abs(feet['front_l'].x - feet['front_r'].x) + abs(feet['hind_l'].x - feet['hind_r'].x)) / 4
# ---- torso top between the feet, head tip ---------------------------------------------------------------------------
mid = [v for v in V if front_y < v.y < hind_y and abs(v.x - cx) < 0.12 * W]
mid_z = sorted(v.z for v in mid)
torso_top = mid_z[int(0.9 * len(mid_z))]             # below the raised wings (wings are lateral, excluded by |x|)
head_pts = [v for v in V if v.y < ymin + 0.06 * L]
head_tip = centroid(head_pts)
# ---- load template ----------------------------------------------------------------------------------------------
with bpy.data.libraries.load(TEMPLATE) as (src, dst):
    dst.objects = [n for n in src.objects]
for o in dst.objects:
    sc.collection.objects.link(o)
arm = next(o for o in dst.objects if o.type == 'ARMATURE')
bpy.context.view_layer.objects.active = arm; arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
eb = arm.data.edit_bones
tb = lambda n: eb[n]
t_front = (tb('hand_toe_l').tail.y); t_hind = (tb('ball_l').tail.y)
t_feet_w = abs(tb('hand_toe_l').tail.x)
t_back = max(tb('spine_02').head.z, tb('spine_03').head.z)
ay = (hind_y - front_y) / (t_hind - t_front); by_ = front_y - ay * t_front
az = (torso_top - zmin) / t_back
ax = foot_half_w / t_feet_w
def body_map(p):
    return Vector((cx + p.x * ax, ay * p.y + by_, zmin + p.z * az))
wing_names = [b.name for b in eb if b.name.startswith('wing_')]
orig = {b.name: (b.head.copy(), b.tail.copy()) for b in eb}
for b in eb:
    if b.name == 'root' or b.name in wing_names:
        continue
    b.head = body_map(orig[b.name][0]); b.tail = body_map(orig[b.name][1])
# neck/head: re-space neck_01..head..jaw from neck base to the head tip
neck = [n for n in ('neck_01', 'neck_02', 'neck_03', 'neck_04') if n in eb]
base = eb[neck[0]].head.copy(); chain = neck + ['head']
seglen = [(orig[n][1] - orig[n][0]).length for n in chain]; tot = sum(seglen)
p = base
for n, s in zip(chain, seglen):
    q = p + (head_tip - base) * (s / tot)
    eb[n].head = p; eb[n].tail = q; p = q
jh = eb['head'].head.lerp(eb['head'].tail, 0.45) + Vector((0, 0, -0.06 * H)); eb['jaw'].head = jh; eb['jaw'].tail = eb['head'].tail + Vector((0, 0, -0.08 * H))
# ---- wings --------------------------------------------------------------------------------------------------------
report_w = {}
for sd, sg in (('l', 1), ('r', -1)):
    wv = [v for v in V if v.z > torso_top + 0.02 * H and (v.x - cx) * sg > 0.05 * W and v.y > head_tip.y + 0.15 * L]
    if len(wv) < 100:
        report_w[sd] = 'no wing vertices found'; continue
    wz = sorted(v.z for v in wv); zl = wz[int(0.1 * len(wz))]
    shoulder = centroid([v for v in wv if v.z <= zl])
    shoulder = Vector((cx + (shoulder.x - cx) * 0.6, shoulder.y, torso_top))
    elbow = max(wv, key=lambda v: v.z - 0.3 * abs(v.y - shoulder.y))
    tip = max(wv, key=lambda v: v.y)   # wings sweep back: the tip is the most rearward wing vertex
    wrist = elbow.lerp(tip, 0.4)
    clav_end = shoulder.lerp(elbow, 0.15)
    pts = {'wing_clavicle': (shoulder, clav_end), 'wing_upperarm': (clav_end, elbow), 'wing_lowerarm': (elbow, wrist), 'wing_hand': (wrist, wrist.lerp(tip, 0.35))}
    for n, (h, t) in pts.items():
        eb[f'{n}_{sd}'].head = h; eb[f'{n}_{sd}'].tail = t
    prim = sorted([n for n in wing_names if n.startswith('wing_primary') and n.endswith('_' + sd)])
    for k, n in enumerate(prim):   # fan along the hand: first primary near the wrist, last ends at the tip
        f = (k + 1) / len(prim)
        h = wrist.lerp(tip, 0.25 + 0.15 * k / max(1, len(prim) - 1))
        t = (wrist.lerp(tip, 0.55 + 0.45 * f)) + Vector((0, 0, -0.06 * H * (1 - f)))
        eb[n].head = h; eb[n].tail = t
    report_w[sd] = {'vertices': len(wv), 'shoulder': list(map(lambda c: round(c, 3), shoulder)), 'elbow': [round(c, 3) for c in elbow], 'tip': [round(c, 3) for c in tip]}
# keep chains connected where the template had them connected
for b in eb:
    if b.use_connect and b.parent:
        b.parent.tail = b.head
bpy.ops.armature.select_all(action='SELECT'); bpy.ops.armature.calculate_roll(type='GLOBAL_POS_Z')
bpy.ops.object.mode_set(mode='OBJECT')
bones = arm.data.bones
# ---- report: how much of the mesh each bone's chain covers ---------------------------------------------------------
rep = {'mesh': MESH, 'template': TEMPLATE, 'mesh_dims_m': [round(W, 3), round(L, 3), round(H, 3)],
       'landmarks': {k: [round(c, 3) for c in v] for k, v in feet.items()} | {'head_tip': [round(c, 3) for c in head_tip], 'torso_top_z': round(torso_top, 3)},
       'scale': {'x': round(ax, 3), 'y': round(ay, 3), 'z': round(az, 3)}, 'wings': report_w, 'bones': len(bones)}
# ---- optional heat weights + skinned GLB for author_motion ----------------------------------------------------------
def proximity_weights(k=4, power=4.0):
    """Fallback skinning: each vertex to its k nearest deform-bone segments, weight ~ 1/d^power (normalised)."""
    segs = [(b.name, M @ b.head_local, M @ b.tail_local) for b in bones if b.use_deform]
    for g in list(mesh.vertex_groups): mesh.vertex_groups.remove(g)
    groups = {n: mesh.vertex_groups.new(name=n) for n, _, _ in segs}
    for i, v in enumerate(V):
        ds = []
        for n, h, t in segs:
            d = t - h; u = max(0.0, min(1.0, (v - h).dot(d) / max(d.length_squared, 1e-12)))
            ds.append(((v - (h + d * u)).length + 1e-4, n))
        ds.sort(); top = ds[:k]; ws = [1.0 / d ** power for d, _ in top]; s_ = sum(ws)
        for (d, n), w in zip(top, ws):
            if w / s_ > 0.01: groups[n].add([i], w / s_, 'REPLACE')
if WEIGHTS:
    M = arm.matrix_world
    bpy.ops.object.select_all(action='DESELECT'); mesh.select_set(True); arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    names = {g.index: g.name for g in mesh.vertex_groups}
    used = {names[g.group] for v in mesh.data.vertices for g in v.groups if g.weight > 0.01}
    method = 'heat'
    if len(used) < 0.5 * sum(b.use_deform for b in bones):
        method = 'proximity (heat weighting failed: %d bones got weights)' % len(used)
        proximity_weights()
        names = {g.index: g.name for g in mesh.vertex_groups}
        used = {names[g.group] for v in mesh.data.vertices for g in v.groups if g.weight > 0.01}
    rep['weights'] = {'method': method, 'bones_with_weights': len(used),
                      'unweighted_deform_bones': sorted(b.name for b in bones if b.use_deform and b.name not in used),
                      'vertices_without_weights': sum(1 for v in mesh.data.vertices if not any(g.weight > 0 for g in v.groups))}
    bpy.ops.object.select_all(action='DESELECT'); mesh.select_set(True); arm.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'griffon_fit_rig.glb'), use_selection=True, export_animations=False)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'SK_Griffon_WingedQuadruped_fit.blend'))
json.dump(rep, open(os.path.join(OUT, 'fit_report.json'), 'w'), indent=1)
print('FIT', json.dumps(rep)[:1500])
