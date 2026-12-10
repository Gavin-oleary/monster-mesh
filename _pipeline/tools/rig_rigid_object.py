"""Procedural rig for a 'revealed' chest-type rigid object (mimic): body box, hinged lid/upper jaw, tongue chain.

blender -b --factory-startup --python rig_rigid_object.py -- --mesh FINISHED.glb --out RIG.glb [--tongue-bones 5]

Assumes the mesh_finish convention: forward -Y, up +Z, ground at z=0. Segmentation from geometry:
  box front  = most-forward y of the low slice (z < 0.25 H), which only the chest touches;
  tongue     = forward of the box front (central strip just in front, everything further out);
  lid / jaw  = the rest above the lid split (blended 0.46..0.56 H), body below.
Writes RIG.glb (mesh + armature root > body > lid, tongue_0..n) and RIG.rig_report.json.
"""
import bpy, sys, os, json, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
import argparse
ap = argparse.ArgumentParser(); ap.add_argument('--mesh', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--tongue-bones', type=int, default=5); ap.add_argument('--lid-split', type=float, default=0.51)
A = ap.parse_args(a)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=A.mesh)
meshes = [o for o in sc.objects if o.type == 'MESH']
mesh = max(meshes, key=lambda o: len(o.data.vertices))
for o in [o for o in sc.objects if o is not mesh and o.type != 'MESH']: pass
bpy.context.view_layer.objects.active = mesh; mesh.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
mesh.parent = None
V = [v.co.copy() for v in mesh.data.vertices]
zmin = min(v.z for v in V); H = max(v.z for v in V) - zmin
xs = [v.x for v in V]; W = max(xs) - min(xs); cx = 0.5 * (max(xs) + min(xs))
L = max(v.y for v in V) - min(v.y for v in V); ymax = max(v.y for v in V)
low = [v for v in V if v.z - zmin < 0.25 * H]
y_f = min(v.y for v in low)                        # box front
def smooth(e0, e1, x):
    t = min(1.0, max(0.0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)
# tongue membership weight
def tongue_w(v):
    d = y_f - v.y                                  # >0 in front of the box
    central = abs(v.x - cx) < 0.28 * W and v.z - zmin > 0.25 * H
    return smooth(0.03 * L, 0.06 * L, d) if central else smooth(0.12 * L, 0.16 * L, d)
tw = [tongue_w(v) for v in V]
T = [i for i, w in enumerate(tw) if w > 0.5]
nb = A.tongue_bones
joints = []
if T:
    ys = sorted(V[i].y for i in T); qs = [ys[int((len(ys) - 1) * (1 - k / nb))] for k in range(nb + 1)]   # y from root (larger) to tip
    for k in range(nb):
        hi, lo = qs[k], qs[k + 1]
        sel = [V[i] for i in T if lo <= V[i].y <= hi] or [V[T[0]]]
        joints.append(sum(sel, Vector()) / len(sel))
    tip = min((V[i] for i in T), key=lambda v: v.y)
    root_j = Vector((cx, y_f, joints[0].z)); joints = [root_j] + joints[1:] + [tip]
# ---- armature ----
ad = bpy.data.armatures.new('Armature'); arm = bpy.data.objects.new('Armature', ad); sc.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; mesh.select_set(False); arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
eb = ad.edit_bones
def bone(n, h, t, p=None, conn=False):
    b = eb.new(n); b.head = Vector(h); b.tail = Vector(t); b.roll = 0
    if p: b.parent = eb[p]; b.use_connect = conn
    return b
cyb = 0.5 * (y_f + ymax)
bone('root', (0, 0, 0), (0, -0.15 * H, 0))
bone('body', (cx, cyb, zmin + 0.05 * H), (cx, cyb, zmin + 0.45 * H), 'root')
hz = zmin + A.lid_split * H
bone('lid', (cx, ymax, hz), (cx, y_f, zmin + 0.78 * H), 'body')
for k in range(len(joints) - 1):
    bone(f'tongue_{k}', joints[k], joints[k + 1], 'body' if k == 0 else f'tongue_{k-1}', k > 0)
bpy.ops.object.mode_set(mode='OBJECT')
# ---- weights ----
vg = {n: mesh.vertex_groups.new(name=n) for n in [b.name for b in ad.bones] if n != 'root'}
segs = [(joints[k], joints[k + 1]) for k in range(len(joints) - 1)]
def seg_param(p):
    best = (1e9, 0, 0.0)
    for k, (h, t) in enumerate(segs):
        d = t - h; u = max(0.0, min(1.0, (p - h).dot(d) / max(1e-9, d.length_squared))); dist = (h + d * u - p).length
        if dist < best[0]: best = (dist, k, u)
    return best[1], best[2]
counts = {n: 0 for n in vg}
for i, v in enumerate(V):
    wt = tw[i] if segs else 0.0
    rest = 1.0 - wt
    wl = rest * smooth(hz - 0.05 * H, hz + 0.05 * H, v.z)
    wb = rest - wl
    if wb > 1e-4: vg['body'].add([i], wb, 'REPLACE'); counts['body'] += 1
    if wl > 1e-4: vg['lid'].add([i], wl, 'REPLACE'); counts['lid'] += 1
    if wt > 1e-4:
        k, u = seg_param(v)
        # blend across the joint: second half of a segment shares with the next bone
        if u > 0.5 and k + 1 < len(segs):
            s = (u - 0.5); pairs = [(k, wt * (1 - s)), (k + 1, wt * s)]
        elif u < 0.5 and k > 0:
            s = (0.5 - u); pairs = [(k, wt * (1 - s)), (k - 1, wt * s)]
        else: pairs = [(k, wt)]
        for kk, w in pairs:
            vg[f'tongue_{kk}'].add([i], w, 'ADD'); counts[f'tongue_{kk}'] += 1
mod = mesh.modifiers.new('Armature', 'ARMATURE'); mod.object = arm; mesh.parent = arm
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); mesh.select_set(True); bpy.context.view_layer.objects.active = arm
os.makedirs(os.path.dirname(A.out), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=A.out, export_format='GLB', use_selection=True, export_skins=True, export_animations=False)
rep = {'tool': 'rig_rigid_object.py 0.1.0', 'mesh': A.mesh, 'out': A.out, 'H_m': H, 'L_m': L, 'W_m': W, 'box_front_y': y_f,
       'lid_hinge_z': hz, 'tongue_vertices': len(T), 'bones': [b.name for b in ad.bones], 'weighted_vertices': counts,
       'method': 'geometric segmentation (box front from low slice, tongue forward of it, lid above split); rigid parts, smooth seams'}
json.dump(rep, open(os.path.splitext(A.out)[0] + '.rig_report.json', 'w'), indent=1)
print('RIG_OK', json.dumps({k: rep[k] for k in ('bones', 'tongue_vertices', 'weighted_vertices')}))
