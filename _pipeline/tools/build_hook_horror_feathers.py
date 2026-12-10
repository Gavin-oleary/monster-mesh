"""Hook horror 'feathered' attachment variant (VARIANTS.md: attachment kind). asot.creature_attachment 0.1.0

Builds the older-edition plumage (hook-horror.lore.03 / .18: feathered neck crest, red feathers ringing the hooks)
as separate closed meshes that sit on the bare body. Landmarks are found on the finished bare mesh:
crest = highest point of the central column; hook bases = walking geodesic rings from each hook tip until the arm thickens.
They are first-pass placements; at the rig stage they bind to sockets neck_02, hand_l, hand_r.

blender -b --factory-startup --python build_hook_horror_feathers.py -- --body SM_bare.glb --out DIR [--seed 3]
"""
import bpy, bmesh, sys, os, json, math, argparse, random, hashlib
from mathutils import Vector, Matrix, Quaternion
import numpy as np
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument('--body', required=True); ap.add_argument('--out', required=True); ap.add_argument('--seed', type=int, default=3)
A = ap.parse_args(a); os.makedirs(A.out, exist_ok=False); random.seed(A.seed)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=A.body)
body = [o for o in sc.objects if o.type == 'MESH'][0]
_bm = bmesh.new(); _bm.from_mesh(body.data); bmesh.ops.remove_doubles(_bm, verts=_bm.verts, dist=1e-5); _bm.to_mesh(body.data); _bm.free()   # weld glTF UV-seam splits so geodesic walks cross seams
V = np.array([body.matrix_world @ v.co for v in body.data.vertices])
zmax = V[:, 2].max(); H = zmax - V[:, 2].min()

def mat(name, rgb, rough=0.7):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*rgb, 1); p.inputs['Roughness'].default_value = rough; return m
M_CREST = mat('MI_HookHorror_Feathered_Crest', (0.16, 0.15, 0.14)); M_TIP = mat('MI_HookHorror_Feathered_CrestTip', (0.05, 0.045, 0.045))
M_RED = mat('MI_HookHorror_Feathered_HookPlume', (0.45, 0.04, 0.03))

def feather(length, width, base, direction, roll, material, curl=0.15):
    """Closed, flattened, tapered and slightly curled feather (Nanite-safe opaque geometry, no cards)."""
    bm = bmesh.new(); rings = 10; seg = 8; prev = None; first = None
    for i in range(rings + 1):
        t = i / rings; w = width * math.sin(math.pi * min(t * 1.1, 1.0)) ** 0.6 + 0.002; th = w * 0.18
        ring = [bm.verts.new((w * math.cos(u), th * math.sin(u), length * t + 0)) for u in np.linspace(0, 2 * math.pi, seg, endpoint=False)]
        for v in ring: v.co.y += curl * length * t * t
        if prev:
            for j in range(seg): bm.faces.new((prev[j], prev[(j + 1) % seg], ring[(j + 1) % seg], ring[j]))
        else: first = ring
        prev = ring
    bm.faces.new(list(reversed(first))); bm.faces.new(prev)
    me = bpy.data.meshes.new('feather'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('feather', me); sc.collection.objects.link(o)
    q = Vector((0, 0, 1)).rotation_difference(direction.normalized()); q = q @ Quaternion((0, 0, 1), roll)
    o.matrix_world = Matrix.Translation(base) @ q.to_matrix().to_4x4(); o.data.materials.append(material); return o

made = []
# landmarks (v2): torso centre from the mid-height band; works for any facing/arm pose
torso = V[(V[:, 2] > V[:, 2].min() + 0.45 * H) & (V[:, 2] < V[:, 2].min() + 0.75 * H)]
cx, cy = np.median(torso[:, 0]), np.median(torso[:, 1]); W = V[:, 0].max() - V[:, 0].min()
centre = np.array([cx, cy, V[:, 2].min() + 0.6 * H])
# crest: highest point of the central column (not a raised arm), fanned up and back (+Y is behind the creature)
col = V[np.hypot(V[:, 0] - cx, V[:, 1] - cy) < 0.18 * max(W, H)]
ztop = col[:, 2].max(); top = col[col[:, 2] > ztop - 0.03 * H]; crest_c = Vector(top.mean(0))
for i in range(26):
    t = i / 25; base = crest_c + Vector((random.uniform(-0.03, 0.03) * H, (t - 0.35) * 0.18 * H, -0.015 * H))
    d = Vector((random.uniform(-0.25, 0.25), 0.6 + 0.6 * t, 1.0)); L = (0.10 + 0.07 * math.sin(math.pi * t)) * H
    made.append(feather(L, 0.012 * H, base, d, random.uniform(-0.4, 0.4), M_CREST if i % 4 else M_TIP))
# hook bases: from each hook tip (farthest point from the torso centre per side, above the knees) walk the
# surface by geodesic rings (BFS over edges of the even voxel-remeshed mesh) until the ring thickens at the wrist
nbr = [[] for _ in range(len(V))]
for e in body.data.edges:
    i, j = e.vertices; nbr[i].append(j); nbr[j].append(i)
elen = float(np.median([np.linalg.norm(V[e.vertices[0]] - V[e.vertices[1]]) for e in list(body.data.edges)[:5000]]))
landmarks = {'crest': list(crest_c), 'method': 'v2 torso-centre + geodesic rings'}
for side, sgn in (('hand_l', -1), ('hand_r', 1)):
    cand = np.where(((V[:, 0] - cx) * sgn > 0) & (V[:, 2] > V[:, 2].min() + 0.35 * H))[0]
    if len(cand) < 100: continue
    tip_i = int(cand[np.argmax(np.hypot(V[cand, 0] - cx, V[cand, 1] - cy) + 0.5 * np.clip(V[cand, 2] - centre[2], 0, None))])   # far from the torso axis, raised hooks favoured
    hop = {tip_i: 0}; frontier = [tip_i]; step_h = max(1, int(round(0.015 * H / elen))); max_h = step_h * 60
    while frontier:
        nxt = []
        for i in frontier:
            if hop[i] >= max_h: continue
            for j in nbr[i]:
                if j not in hop: hop[j] = hop[i] + 1; nxt.append(j)
        frontier = nxt
    idx = np.fromiter(hop.keys(), int); hh = np.fromiter(hop.values(), int); radii = []
    for k in range(60):
        ring = V[idx[(hh >= k * step_h) & (hh < (k + 1) * step_h)]]
        if len(ring) < 12: radii.append(None); continue
        c = ring.mean(0); radii.append((float(np.linalg.norm(ring - c, axis=1).max()), c))
    firsts = [r[0] for r in radii[1:6] if r]; tip_r = float(np.median(firsts)) if firsts else 0.01 * H
    # hook base = first sharp widening (radius x1.5 over two rings) once we are past the hook's own length (>=25% H)
    k_min = max(3, int(0.25 * H / (step_h * elen))); wrist = None; best = (0, None)
    for k in range(k_min, len(radii)):
        r, q = radii[k], radii[k - 2]
        if not (r and q): continue
        jump = r[0] / max(q[0], 1e-6)
        if jump > best[0]: best = (jump, r)
        if jump > 1.5 and r[0] > 0.035 * H: wrist = r; break
    if wrist is None: wrist = best[1] or next(r for r in reversed(radii) if r)
    k_w = radii.index(wrist); prev = next(r for r in reversed(radii[:k_w]) if r)   # last thin ring = hook base
    wc = Vector(prev[1]); tipc = Vector(V[tip_i]); axis = (tipc - wc).normalized(); ring_r = min(max(prev[0] * 1.1, 0.02 * H), 0.05 * H)
    landmarks[side] = {'tip': list(tipc), 'wrist': list(wc), 'axis_to_tip': list(axis), 'ring_radius_m': ring_r,
                       'geodesic_to_base_m': round(k_w * step_h * elen, 3)}
    ortho = axis.orthogonal().normalized()
    for j in range(16):
        ang = 2 * math.pi * j / 16; radial = (Quaternion(axis, ang) @ ortho)
        base = wc + radial * ring_r; d = (radial * 0.8 - axis * 0.5)   # plumes sweep back from the hook
        made.append(feather(random.uniform(0.07, 0.1) * H, 0.01 * H, base, d, random.uniform(-0.3, 0.3), M_RED, curl=0.25))
# join attachments, export alone, then render composites with the body
bpy.ops.object.select_all(action='DESELECT')
for o in made: o.select_set(True)
bpy.context.view_layer.objects.active = made[0]; bpy.ops.object.join(); att = bpy.context.view_layer.objects.active; att.name = 'SM_HookHorror_Feathered_Attachments'
glb = os.path.join(A.out, 'SM_HookHorror_Feathered_Attachments.glb'); bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True)
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'
sc.render.resolution_x = sc.render.resolution_y = 1024; sc.render.film_transparent = True
for m in (M_CREST, M_TIP, M_RED): m.diffuse_color = m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value
pts = [body.matrix_world @ Vector(c) for c in body.bound_box]; mn = Vector([min(p[i] for p in pts) for i in range(3)]); mx = Vector([max(p[i] for p in pts) for i in range(3)])
c = (mn + mx) / 2; size = max(mx - mn) * 1.15
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = size
renders = {}
for name, az, el in (('front', -90, 0), ('three_quarter', -45, 0.35), ('side', 0, 0), ('back', 90, 0.2)):
    r = size * 3; aa = math.radians(az); cam.location = (c.x + r * math.cos(aa), c.y + r * math.sin(aa), c.z + r * el)
    cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(A.out, 'renders', f'feathered_{name}.png'); bpy.ops.render.render(write_still=True); renders[name] = sc.render.filepath
h = hashlib.sha256(open(glb, 'rb').read()).hexdigest()
man = {'format': 'asot.creature_attachment', 'schema_version': '0.1.0', 'slug': 'hook-horror', 'variant': 'feathered', 'kind': 'attachment',
       'body': A.body, 'attachments_glb': {'path': glb, 'sha256': h}, 'tris': sum(len(p.vertices) - 2 for p in att.data.polygons),
       'pieces': {'crest_feathers': 26, 'hook_plumes_per_side': 16}, 'landmarks_m': landmarks,
       'sockets_at_rig': {'crest': 'neck_02', 'hand_l': 'hand_l', 'hand_r': 'hand_r'},
       'lore': ['hook-horror.lore.03', 'hook-horror.lore.18'], 'renders': renders, 'seed': A.seed,
       'note': 'First pass: placements come from geometry landmarks on the bare mesh and bind to sockets at the rig stage.'}
json.dump(man, open(os.path.join(A.out, 'attachment_manifest.json'), 'w'), indent=1, default=float)
print('FEATHERS_OK', man['tris'], json.dumps(landmarks, default=float)[:400])
