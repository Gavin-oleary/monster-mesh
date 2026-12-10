"""Rescale a rigged GLB so its body path (longest bone path through the skeleton, head to tail) matches a target length.
For coiled serpents the bounding-box length under-measures the body. blender -b --factory-startup --python rescale_rig_by_body.py --
  --rig IN.glb --out OUT.glb --target-cm 1219 [--dry-run]"""
import bpy, sys, json, os, argparse
a = sys.argv[sys.argv.index('--') + 1:]; ap = argparse.ArgumentParser()
ap.add_argument('--rig', required=True); ap.add_argument('--out', required=True); ap.add_argument('--target-cm', type=float, required=True); ap.add_argument('--dry-run', action='store_true'); ap.add_argument('--scale', type=float, default=None); ap.add_argument('--reason', default='')
A = ap.parse_args(a)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=A.rig)
arm = next(o for o in sc.objects if o.type == 'ARMATURE'); M = arm.matrix_world
bones = [b for b in arm.data.bones]
ln = {b.name: (M @ b.tail_local - M @ b.head_local).length for b in bones}
adj = {b.name: [] for b in bones}
for b in bones:
    if b.parent: adj[b.name].append(b.parent.name); adj[b.parent.name].append(b.name)
def far(s0):
    dist = {s0: ln[s0]}; prev = {s0: None}; st = [s0]
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in dist: dist[v] = dist[u] + ln[v]; prev[v] = u; st.append(v)
    e = max(dist, key=dist.get); out = []
    while e: out.append(e); e = prev[e]
    return out, dist
p1, _ = far(bones[0].name); path, dist = far(p1[0])
# joint-to-joint length along the path (bone heads/tails), plus the end bones
pts = []
for n in path:
    b = arm.data.bones[n]; pts += [M @ b.head_local, M @ b.tail_local]
body = sum(ln[n] for n in path)
meshes = [o for o in sc.objects if o.type == 'MESH']
V = [o.matrix_world @ v.co for o in meshes for v in o.data.vertices]
bbox = [max(v[i] for v in V) - min(v[i] for v in V) for i in range(3)]
k = A.scale if A.scale else A.target_cm / 100.0 / body
rep = {'rig': A.rig, 'path': path, 'body_path_m': round(body, 4), 'bbox_m': [round(x, 4) for x in bbox], 'target_cm': A.target_cm, 'scale': round(k, 5), 'reason': A.reason}
print('BODY', json.dumps(rep))
if not A.dry_run:
    for o in sc.objects:
        if o.parent is None: o.scale = [s * k for s in o.scale]; o.location = o.location * k
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.export_scene.gltf(filepath=A.out, export_format='GLB', use_selection=True, export_skins=True, export_animations=False)
    json.dump(rep, open(os.path.splitext(A.out)[0] + '.rescale_report.json', 'w'), indent=1); print('RESCALE_OK', A.out)
