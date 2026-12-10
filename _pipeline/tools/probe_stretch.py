"""Max edge stretch of the skinned mesh per clip (last frame vs rest). blender -b BLEND --python probe_stretch.py"""
import bpy, json
sc = bpy.context.scene
arm = next(o for o in sc.objects if o.type == 'ARMATURE')
mesh = next(o for o in sc.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers))
edges = [tuple(e.vertices) for e in mesh.data.edges]
rest = [v.co.copy() for v in mesh.data.vertices]
rl = [(rest[a] - rest[b]).length for a, b in edges]
out = {}
for act in [a for a in bpy.data.actions if a.use_fake_user or a.users]:
    arm.animation_data.action = act
    fr = int(act.frame_range[1]); res = {}
    for f in (int(act.frame_range[0]), (int(act.frame_range[0]) + fr) // 2, fr):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); me = mesh.evaluated_get(dg).to_mesh()
        P = [v.co for v in me.vertices]
        st = sorted(((P[a] - P[b]).length / max(1e-6, rl[i]) for i, (a, b) in enumerate(edges)), reverse=True)
        res[f] = [round(st[0], 2), round(st[100], 2), sum(1 for s in st if s > 3)]
        mesh.evaluated_get(dg).to_mesh_clear()
    out[act.name] = res
print('STRETCH', json.dumps(out))
