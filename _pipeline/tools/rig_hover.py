"""Procedural rig for a small rigid hovering creature (flameskull): root (ground) > body > jaw.

blender -b --factory-startup --python rig_hover.py -- --mesh FINISHED.glb --out RIG.glb [--lift 1.2] [--jaw-split 0.36]

Assumes the mesh_finish convention: forward -Y, up +Z, ground at z=0. The mesh is lifted by --lift metres so the
root bone stays at the ground origin (actor origin) while the creature floats. Jaw = vertices below the jaw split
(fraction of height) in the front 70% of the length, blended over a band; everything else is body.
Writes RIG.glb and RIG.rig_report.json.
"""
import bpy, sys, os, json
from mathutils import Vector
import argparse
ap = argparse.ArgumentParser(); ap.add_argument('--mesh', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--lift', type=float, default=1.2); ap.add_argument('--jaw-split', type=float, default=0.36)
A = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=A.mesh)
mesh = max([o for o in sc.objects if o.type == 'MESH'], key=lambda o: len(o.data.vertices))
bpy.context.view_layer.objects.active = mesh; mesh.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); mesh.parent = None
for v in mesh.data.vertices: v.co.z += A.lift
V = [v.co.copy() for v in mesh.data.vertices]
zmin = min(v.z for v in V); zmax = max(v.z for v in V); H = zmax - zmin
xs = [v.x for v in V]; cx = 0.5 * (max(xs) + min(xs)); ys = [v.y for v in V]; ymin, ymax = min(ys), max(ys); L = ymax - ymin
cy = 0.5 * (ymin + ymax)
def smooth(e0, e1, x):
    t = min(1.0, max(0.0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)
jz = zmin + A.jaw_split * H; band = 0.06 * H
yb = ymin + 0.7 * L          # jaw only in the front 70% (forward is -Y)
def jaw_w(v): return (1 - smooth(jz - band, jz + band, v.z)) * (1 - smooth(yb - 0.08 * L, yb + 0.08 * L, v.y))
ad = bpy.data.armatures.new('Armature'); arm = bpy.data.objects.new('Armature', ad); sc.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; mesh.select_set(False); arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
eb = ad.edit_bones
def bone(n, h, t, p=None):
    b = eb.new(n); b.head = Vector(h); b.tail = Vector(t); b.roll = 0
    if p: b.parent = eb[p]
    return b
bone('root', (0, 0, 0), (0, -0.15 * max(H, L), 0))
zc = zmin + 0.5 * H
bone('body', (cx, cy, zc), (cx, cy, zc + 0.45 * H), 'root')
hinge = (cx, ymin + 0.75 * L, jz + 0.08 * H)          # jaw hinge towards the back of the skull
bone('jaw', hinge, (cx, ymin + 0.05 * L, zmin + 0.1 * H), 'body')
bpy.ops.object.mode_set(mode='OBJECT')
vg = {n: mesh.vertex_groups.new(name=n) for n in ('body', 'jaw')}; counts = {'body': 0, 'jaw': 0}
for i, v in enumerate(V):
    wj = jaw_w(v); wb = 1 - wj
    if wb > 1e-4: vg['body'].add([i], wb, 'REPLACE'); counts['body'] += 1
    if wj > 1e-4: vg['jaw'].add([i], wj, 'REPLACE'); counts['jaw'] += 1
mod = mesh.modifiers.new('Armature', 'ARMATURE'); mod.object = arm; mesh.parent = arm
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); mesh.select_set(True); bpy.context.view_layer.objects.active = arm
os.makedirs(os.path.dirname(A.out), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=A.out, export_format='GLB', use_selection=True, export_skins=True, export_animations=False)
rep = {'tool': 'rig_hover.py 0.1.0', 'mesh': A.mesh, 'out': A.out, 'lift_m': A.lift, 'H_m': H, 'L_m': L, 'jaw_split_z': jz,
       'bones': [b.name for b in ad.bones], 'weighted_vertices': counts,
       'method': 'mesh lifted by lift_m above the ground root; jaw = low front slice, smooth seam; rigid parts'}
json.dump(rep, open(os.path.splitext(A.out)[0] + '.rig_report.json', 'w'), indent=1)
print('RIG_OK', json.dumps({k: rep[k] for k in ('bones', 'weighted_vertices', 'lift_m')}))
