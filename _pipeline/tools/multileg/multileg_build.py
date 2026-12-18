"""Many-legged addendum, ML route (Claude 2026-12-18): body core from the generated mesh + procedural legs + named-role rig.
asot.multileg_build 0.1.0

Image-to-3D fuses and tangles thin legs (drider v001-v004, giant spider), and UniRig then maps them to arms or misses them.
This tool keeps what generation does well (body, abdomen, a rider's torso, head, weapon) and rebuilds what it does badly:
  1. segment  - voxel local thickness (opening); thin parts that reach the floor or splay outside the body are legs and are cut away
  2. legs     - procedural legs from tools/multileg/bodyplans.json (count, attach ring, yaw, segment pitches), feet solved onto
                the floor, textured from the colours of the cut-away leg faces
  3. rig      - one bone chain per leg plus body / rider bones, named ml__<role>__<i> so author_motion takes roles from names
                (no guessing), deterministic weights
blender -b --factory-startup --python multileg_build.py -- --mesh SM.glb --slug drider --out DIR [--plan P] [--target-cm 300]
Writes DIR/SM_<slug>.glb (static), DIR/<slug>_rig_multileg.glb (skinned), DIR/textures/T_<slug>_legs_BC.png,
DIR/multileg_report.json and DIR/debug_segment_*.png, DIR/look_*.png.
"""
import bpy, bmesh, sys, os, json, math, argparse
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument('--mesh', required=True); ap.add_argument('--slug', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--plan'); ap.add_argument('--plans', default=os.path.join(HERE, 'bodyplans.json'))
ap.add_argument('--target-cm', type=float, default=None); ap.add_argument('--tex', type=int, default=1024)
ap.add_argument('--px', type=int, default=900)
A = ap.parse_args(a); os.makedirs(os.path.join(A.out, 'textures'), exist_ok=True)

P_ALL = json.load(open(A.plans, encoding='utf-8'))
cre = P_ALL['creatures'].get(A.slug, {})
plan_name = A.plan or cre.get('plan')
if not plan_name: raise SystemExit(f'no body plan for {A.slug}: add it to bodyplans.json creatures or pass --plan')
def resolve(n):
    p = dict(P_ALL['plans'][n]); b = p.pop('extends', None)
    if b: q = resolve(b); q.update(p); p = q
    return p
plan = resolve(plan_name); plan.update(cre.get('params', {})); plan.update(cre.get('overrides', {}))
NPS = plan['legs_per_side']
for k in ('attach_spread_frac', 'yaw_deg', 'leg_scale'):
    assert len(plan[k]) == NPS, f'{k} needs {NPS} values'
TAUR = plan.get('upper_body') == 'humanoid'
report = {'format': 'asot.multileg_report', 'schema_version': '0.1.0', 'tool': 'multileg_build.py 0.1.0', 'slug': A.slug,
          'plan': plan_name, 'params': plan, 'source_mesh': A.mesh, 'flags': [], 'warnings': []}
def log(*x): print('ML', *x, flush=True)

# ---- load -----------------------------------------------------------------------------------------------------------
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=A.mesh)
meshes = [o for o in sc.objects if o.type == 'MESH']
for o in meshes:
    mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
for o in [o for o in sc.objects if o.type != 'MESH']: bpy.data.objects.remove(o)
bpy.ops.object.select_all(action='DESELECT')
for o in meshes: o.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
if len(meshes) > 1: bpy.ops.object.join()
body = bpy.context.view_layer.objects.active; body.name = f'SM_{A.slug}'
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
me = body.data
bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bm.verts.ensure_lookup_table(); bm.edges.ensure_lookup_table()
NF = len(bm.faces)
FC = np.array([f.calc_center_median()[:] for f in bm.faces]); FA = np.array([f.calc_area() for f in bm.faces])
zmin = float(FC[:, 2].min()); H = float(FC[:, 2].max() - zmin)
L0 = float(np.ptp(FC[:, 1])); W0 = float(np.ptp(FC[:, 0]))
log('faces', NF, 'H', round(H, 3), 'L', round(L0, 3), 'W', round(W0, 3))

# ---- 1. segment: local thickness in a voxel grid ---------------------------------------------------------------------
# mesh_finish closes open generator shells by solidifying them, so a body is a thin double wall around a hollow: per-face ray
# thickness only sees the wall. Voxelise instead (ray parity along all three axes, conservative), fill the closed hollows by
# flooding from outside, then a morphological opening with a ball of radius thick_r_frac * length keeps the thick body and
# drops legs, arms and weapons.
bvh = BVHTree.FromBMesh(bm)
vs_m = max(L0, W0, H) / plan.get('vox_div', 160)
lo3 = np.array([FC[:, 0].min(), FC[:, 1].min(), zmin]) - 2 * vs_m
dimv = np.ceil((np.array([FC[:, 0].max(), FC[:, 1].max(), zmin + H]) + 2 * vs_m - lo3) / vs_m).astype(int) + 1
solid = np.zeros(dimv, bool)
def raster(ax):
    o1, o2 = [k for k in range(3) if k != ax]; dv = Vector([1.0 if k == ax else 0.0 for k in range(3)])
    for i in range(dimv[o1]):
        for j in range(dimv[o2]):
            p = [0.0, 0.0, 0.0]; p[o1] = lo3[o1] + (i + 0.5) * vs_m; p[o2] = lo3[o2] + (j + 0.5) * vs_m; p[ax] = lo3[ax]
            org = Vector(p); hits = []; t0 = 0.0; span = dimv[ax] * vs_m
            while t0 < span:
                loc, nrm, idx, dist = bvh.ray_cast(org + dv * t0, dv, span - t0)
                if loc is None: break
                hits.append((t0 + dist, nrm.dot(dv) > 0)); t0 += dist + 1e-5
            inside = None
            for t, exiting in hits:
                if not exiting: inside = t
                elif inside is not None:
                    a0 = int(max(0, math.floor(inside / vs_m))); a1 = int(min(dimv[ax] - 1, math.floor(t / vs_m)))
                    sl_ = [i, j]; sl_.insert(ax, slice(a0, a1 + 1)); solid[tuple(sl_)] = True; inside = None
for ax in range(3): raster(ax)
def shifts(m, fill):
    out = []
    for ax in range(3):
        for sft in (1, -1):
            r = np.roll(m, sft, axis=ax); idx = [slice(None)] * 3; idx[ax] = 0 if sft == 1 else -1; r[tuple(idx)] = fill; out.append(r)
    return out
outside = np.zeros_like(solid); outside[0, :, :] = outside[-1, :, :] = outside[:, 0, :] = outside[:, -1, :] = outside[:, :, 0] = outside[:, :, -1] = True
outside &= ~solid
while True:
    grow = outside.copy()
    for r in shifts(outside, False): grow |= r
    grow &= ~solid
    if (grow == outside).all(): break
    outside = grow
filled = ~outside
rv = max(1, int(round(plan.get('thick_r_frac', 0.045) * max(L0, W0) / vs_m)))
er = filled.copy()
for _ in range(rv):
    n_ = er.copy()
    for r in shifts(er, False): n_ &= r
    er = n_
op = er.copy()
for _ in range(rv):
    n_ = op.copy()
    for r in shifts(op, False): n_ |= r
    op = n_
op &= filled
vi = np.clip(((FC - lo3) / vs_m).astype(int), 0, dimv - 1)
s = op[vi[:, 0], vi[:, 1], vi[:, 2]].astype(float)
for k in range(3):   # face centre on a voxel edge: look one voxel inward too
    sh = np.zeros(3, int); sh[k] = 1
    for sg in (1, -1):
        vj = np.clip(vi + sg * sh, 0, dimv - 1); s = np.maximum(s, 0.5 * op[vj[:, 0], vj[:, 1], vj[:, 2]])
S95 = float(rv * vs_m)
log('voxel', round(vs_m, 4), 'grid', dimv.tolist(), 'solid', int(solid.sum()), 'filled', int(filled.sum()), 'opened', int(op.sum()), 'r_vox', rv)
pairs = [(e.link_faces[0].index, e.link_faces[1].index) for e in bm.edges if len(e.link_faces) == 2]
I = np.array([p[0] for p in pairs]); J = np.array([p[1] for p in pairs])
def components(mask):
    lab = np.arange(NF); sel = mask[I] & mask[J]; i, j = I[sel], J[sel]
    while True:
        old = lab.copy(); li, lj = lab[i], lab[j]; m = np.minimum(li, lj)
        np.minimum.at(lab, li, m); np.minimum.at(lab, lj, m)
        while True:
            nl = lab[lab]
            if (nl == lab).all(): break
            lab = nl
        if (lab == old).all(): return lab
z = FC[:, 2] - zmin
thick = (s >= 0.5) & (z > plan['belly_band_frac'] * H)
lab = components(thick)
ids, cnts = np.unique(lab[thick], return_counts=True); areas = np.array([FA[thick & (lab == k)].sum() for k in ids])
core = thick & np.isin(lab, ids[areas > 0.05 * areas.max()])
CC = FC[core]
log('S95', round(S95, 3), 'thick faces', int(thick.sum()), 'core faces', int(core.sum()), 'core comps', int((areas > 0.05 * areas.max()).sum()))

# protected rider (taur): vertical torso column above the spider body
prot = np.zeros(NF, bool); axis = None; waist_z = None
if TAUR:
    # rider column = where most filled volume stands high up (a raised sword or spear is thin and weighs little)
    zi0 = int((zmin + 0.62 * H - lo3[2]) / vs_m); zi1 = int((zmin + 0.92 * H - lo3[2]) / vs_m)
    mass = filled[:, :, zi0:zi1].sum(axis=2).astype(float)
    for _ in range(3): mass = (mass + np.roll(mass, 1, 0) + np.roll(mass, -1, 0) + np.roll(mass, 1, 1) + np.roll(mass, -1, 1)) / 5
    ix, iy = np.unravel_index(np.argmax(mass), mass.shape)
    axis = np.array([lo3[0] + (ix + 0.5) * vs_m, lo3[1] + (iy + 0.5) * vs_m])
    rt = plan.get('torso_radius_frac', 0.11) * L0
    near = np.hypot(CC[:, 0] - axis[0], CC[:, 1] - axis[1]) < rt
    # waist = top of the spider body under the rider: highest core face away from the column centre, else a fixed fraction
    ring = np.hypot(CC[:, 0] - axis[0], CC[:, 1] - axis[1])
    band = CC[(ring > rt) & (ring < 2.5 * rt)]
    waist_z = float(np.percentile(band[:, 2], 90)) if len(band) > 50 else zmin + 0.55 * H
    col = np.hypot(FC[:, 0] - axis[0], FC[:, 1] - axis[1]) < rt
    prot = col & (FC[:, 2] > waist_z - 0.03 * H)
    core = core & ~(prot & (FC[:, 2] > waist_z + 0.04 * H))   # a thick torso is rider, not spider body
    CC = FC[core]
    log('rider axis', np.round(axis, 3), 'waist_z', round(waist_z, 3), 'protected faces', int(prot.sum()))
cx = float(np.median(CC[:, 0])); cy = float(np.median(CC[:, 1]))
cw = float(np.percentile(np.abs(CC[:, 0] - cx), 97))
thin = ~core
# a thin part is a leg when it reaches the floor, or when most of it sticks out of the body (thin ridges and spikes lying on the
# body stay); a rider's arms (touching the protected column, above the waist) and anything held stay
near = op.copy()
for _ in range(3):
    n_ = near.copy()
    for r in shifts(near, False): n_ |= r
    near = n_
nearf = near[vi[:, 0], vi[:, 1], vi[:, 2]]
padj = np.zeros(NF, bool)
if prot.any():
    pm = prot[I] | prot[J]; padj[I[pm]] = True; padj[J[pm]] = True
tlab = components(thin & ~prot)
dele = np.zeros(NF, bool); n_leg_comps = 0
for k in np.unique(tlab[thin & ~prot]):
    m = thin & ~prot & (tlab == k)
    grounded = z[m].min() < plan['ground_frac'] * H
    outside_frac = 1.0 - float(np.mean(nearf[m]))
    rider_part = TAUR and padj[m].any() and not grounded and float(np.median(FC[m, 2])) > waist_z - 0.08 * H
    if grounded or (outside_frac > 0.3 and not rider_part):
        dele |= m
        if m.sum() > 200: n_leg_comps += 1
# loose protrusions (Gavin 2026-12-18, drider ml_a4: a sword left standing on the abdomen after its arm was cut): thin parts
# that stick out of the body shell, are not the rider's, and are longer than protrude_frac * H go too. Short spines and
# ridges lying on the body stay.
# judged on the part outside the body shell only: a rider's raised arm reaches the rider column outside the shell, a weapon
# stuck on the abdomen joins the body only through surface ridges inside the shell
out = thin & ~dele & ~prot & ~nearf
col_top = float(FC[prot, 2].max()) if prot.any() else zmin + H
olab = components(out); n_debris = 0
for k in np.unique(olab[out]):
    m = out & (olab == k); ext = float(np.linalg.norm(np.ptp(FC[m], axis=0)))
    # a rider's arm joins the rider column at shoulder height; a weapon or limb left over from the cut joins it low (the waist)
    # or only through other debris (drider v004 sword: joined at the waist, 0.55 m out)
    cz = FC[m & padj, 2]
    rider_arm = TAUR and len(cz) > 0 and float(np.median(cz)) > waist_z + 0.35 * (col_top - waist_z)
    if ext > 0.1 * H: log('protrusion', int(m.sum()), 'ext', round(ext, 2), 'contact_z', round(float(np.median(cz)), 2) if len(cz) else None, 'rider_arm', rider_arm)
    if ext > plan.get('protrude_frac', 0.12) * H and not rider_arm:
        dele |= m; n_debris += 1
if n_debris: report['warnings'].append(f'ML-8 removed {n_debris} loose protrusion(s) (detached weapon or limb debris): check debug_segment')
log('debris removed', n_debris)
report['segment'] = {'faces': NF, 'debris_removed': n_debris, 'open_radius_m': round(S95, 4), 'voxel_m': round(vs_m, 4), 'core_faces': int(core.sum()), 'protected_faces': int(prot.sum()),
                     'deleted_faces': int(dele.sum()), 'deleted_frac': round(float(dele.sum()) / NF, 4), 'leg_components': n_leg_comps}
log('delete', int(dele.sum()), 'leg comps', n_leg_comps)

# palette of the cut-away legs (their texels in the body texture)
def body_image():
    for mat in me.materials:
        if not mat or not mat.use_nodes: continue
        bsdf = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if bsdf and bsdf.inputs['Base Color'].links:
            n = bsdf.inputs['Base Color'].links[0].from_node
            if n.type == 'TEX_IMAGE' and n.image: return n.image
    return None
img = body_image(); palette = None
uvl = bm.loops.layers.uv.active
if img is not None and uvl is not None and dele.any():
    w, h = img.size; px = np.empty(w * h * 4, np.float32); img.pixels.foreach_get(px); px = px.reshape(h, w, 4)
    idx = np.nonzero(dele)[0]; idx = idx[np.linspace(0, len(idx) - 1, min(20000, len(idx))).astype(int)]
    uv = np.array([bm.faces[i].loops[0][uvl].uv[:] for i in idx]) % 1.0
    col = px[(uv[:, 1] * (h - 1)).astype(int), (uv[:, 0] * (w - 1)).astype(int), :3]
    lum = col @ np.array([0.2126, 0.7152, 0.0722]); q = np.percentile(lum, [10, 50, 90])
    palette = [col[np.abs(lum - qq) < 0.03 + 0.1 * qq].mean(axis=0).tolist() if (np.abs(lum - qq) < 0.03 + 0.1 * qq).any() else [qq] * 3 for qq in q]
    del px
report['leg_palette'] = palette

# debug render of the segmentation (grey core, red cut, green rider, blue thin kept)
def mk_mat(name, rgb):
    m = bpy.data.materials.new(name); m.diffuse_color = (*rgb, 1); return m
def render(objs, path, views=('three_quarter', 'side', 'top', 'front'), color='TEXTURE'):
    for o in sc.objects: o.hide_render = o not in objs
    vs = [o.matrix_world @ v.co for o in objs for v in o.data.vertices]
    mn = Vector([min(v[i] for v in vs) for i in range(3)]); mx = Vector([max(v[i] for v in vs) for i in range(3)]); c = (mn + mx) / 2; r = (mx - mn).length
    cam = bpy.data.objects.get('ml_cam') or bpy.data.objects.new('ml_cam', bpy.data.cameras.new('ml_cam'))
    if cam.name not in sc.collection.objects: sc.collection.objects.link(cam)
    sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = r * 1.05
    sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = color; sh.show_cavity = True
    sc.render.resolution_x = sc.render.resolution_y = A.px; sc.render.film_transparent = False
    sc.world = sc.world or bpy.data.worlds.new('w'); sc.world.color = (0.55, 0.55, 0.58)
    dirs = {'three_quarter': Vector((0.8, -1.0, 0.45)), 'side': Vector((1, 0, 0.05)), 'top': Vector((0.001, -0.001, 1)), 'front': Vector((0, -1, 0.08)), 'low': Vector((0.9, -1.0, 0.12))}
    out = []
    for v in views:
        d = dirs[v].normalized(); cam.location = c + d * r * 2; cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
        p = f'{path}_{v}.png'; sc.render.filepath = p; bpy.ops.render.render(write_still=True); out.append(p)
    return out
dbg = body.copy(); dbg.data = body.data.copy(); sc.collection.objects.link(dbg)
dbg.data.materials.clear()
for nm, rgb in (('core', (0.6, 0.6, 0.6)), ('cut', (0.85, 0.1, 0.1)), ('rider', (0.1, 0.75, 0.2)), ('thin', (0.15, 0.3, 0.9))): dbg.data.materials.append(mk_mat('dbg_' + nm, rgb))
cls = np.where(dele, 1, np.where(prot, 2, np.where(core, 0, 3)))
dbg.data.polygons.foreach_set('material_index', cls.astype(np.int32))
render([dbg], os.path.join(A.out, 'debug_segment'), ('three_quarter', 'side', 'top'), 'MATERIAL')
bpy.data.objects.remove(dbg)

# ---- cut the legs, keep the main islands, close the holes -------------------------------------------------------------
bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.nonzero(dele)[0]], context='FACES')
bm.faces.ensure_lookup_table()
# drop small islands left behind (leg stubs only joined through the cut)
isl = []; seen = set()
for f in bm.faces:
    if f.index in seen: continue
    st = [f]; comp = []; seen.add(f.index)
    while st:
        g = st.pop(); comp.append(g)
        for e in g.edges:
            for h2 in e.link_faces:
                if h2.index not in seen: seen.add(h2.index); st.append(h2)
    isl.append(comp)
big = max(len(c) for c in isl)
drop = [f for c in isl if len(c) < 0.03 * big for f in c]
bmesh.ops.delete(bm, geom=drop, context='FACES')
bnd = [e for e in bm.edges if e.is_boundary]
res = bmesh.ops.holes_fill(bm, edges=bnd, sides=0)
if res.get('faces'): bmesh.ops.triangulate(bm, faces=res['faces'])
bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
report['segment'].update({'islands_dropped': sum(1 for c in isl if len(c) < 0.03 * big), 'holes_filled': len(res.get('faces', []))})
bm.to_mesh(me); me.update()

# yaw-align the body (generators often leave it turned): rider column -> abdomen (or the long axis) becomes +Y, body centred on X
V = np.array([v.co[:] for v in me.vertices])
if TAUR:
    rt0 = plan.get('torso_radius_frac', 0.11) * L0
    bb = V[(V[:, 2] < waist_z) & (np.hypot(V[:, 0] - axis[0], V[:, 1] - axis[1]) > 1.5 * rt0)]
    c0 = np.array(axis); dvec = np.median(bb[:, :2], axis=0) - c0
else:
    c0 = np.median(V[:, :2], axis=0); ev = np.linalg.eigh(np.cov((V[:, :2] - c0).T))[1][:, -1]; dvec = ev if ev[1] >= 0 else -ev
yaw = math.atan2(dvec[0], dvec[1])
if abs(math.degrees(yaw)) > 60: report['warnings'].append(f'ML-7 body yaw {math.degrees(yaw):.0f} deg: check the generator facing'); yaw = 0.0
cs, sn = math.cos(yaw), math.sin(yaw)
def rot(P):
    P = np.array(P, float); q = P.copy(); x_, y_ = P[..., 0] - c0[0], P[..., 1] - c0[1]
    q[..., 0] = x_ * cs - y_ * sn + c0[0]; q[..., 1] = x_ * sn + y_ * cs + c0[1]; return q
V = rot(V)
if TAUR: axis = rot(np.array([axis[0], axis[1], 0.0]))[:2]
xs = V[(V[:, 2] < waist_z)] if TAUR else V
dx = -float(np.median(xs[:, 0])); V[:, 0] += dx
if TAUR: axis = np.array([axis[0] + dx, axis[1]])
me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.update()
report['segment']['yaw_fix_deg'] = round(math.degrees(yaw), 2); report['segment']['x_shift_m'] = round(dx, 4)
log('yaw fix', round(math.degrees(yaw), 1), 'x shift', round(dx, 3))
# body frame after the cut (spider body only: no rider)
bodyv = V if not TAUR else V[~((np.hypot(V[:, 0] - axis[0], V[:, 1] - axis[1]) < plan.get('torso_radius_frac', 0.11) * L0) & (V[:, 2] > waist_z + 0.04 * H))]
lo = bodyv[bodyv[:, 2] < (waist_z if TAUR else np.inf)] if TAUR else bodyv
ymin, ymax = [float(v) for v in np.percentile(lo[:, 1], [1, 99])]; Lc = ymax - ymin
zb = float(np.percentile(lo[:, 2], 2)); zt = float(np.percentile(lo[:, 2], 98))
# lift the body if it sags onto the floor
lift = max(0.0, plan['belly_clear_frac'] * Lc - (zb - zmin))
if lift > 0:
    for v in me.vertices: v.co.z += lift
    V[:, 2] += lift; lo = lo + np.array([0, 0, lift]); zb += lift; zt += lift
    if TAUR: waist_z += lift
report['body'] = {'Lc_m': round(Lc, 4), 'belly_z_m': round(zb - zmin, 4), 'top_z_m': round(zt - zmin, 4), 'lift_m': round(lift, 4)}
log('body Lc', round(Lc, 3), 'belly', round(zb - zmin, 3), 'lift', round(lift, 3))
bm.free(); bm = bmesh.new(); bm.from_mesh(me); cbvh = BVHTree.FromBMesh(bm); bm.free()

# ---- 2. legs ----------------------------------------------------------------------------------------------------------
y_a = ymin + plan['attach_y_frac'] * Lc
sl = lo[np.abs(lo[:, 1] - y_a) < 0.08 * Lc]
zs0, zs1 = [float(v) for v in np.percentile(sl[:, 2], [3, 97])]; z_a = zs0 + plan['attach_z_frac'] * (zs1 - zs0); x_a = float(np.median(sl[:, 0]))
Z = Vector((0, 0, 1)); legs = []
SEGN = ('coxa', 'femur', 'tibia', 'tarsus')
for side, sgn in (('r', -1), ('l', 1)):
    for i in range(NPS):
        y_i = y_a + plan['attach_spread_frac'][i] * Lc
        hws = []
        for sg2 in (-1, 1):   # outer surface of the body at the attach height, both sides averaged so the legs mirror
            d2 = Vector((sg2, 0, 0)); hit = cbvh.ray_cast(Vector((x_a, y_i, z_a)) + d2 * 3 * Lc, -d2)
            if hit[0] is not None: hws.append(abs(hit[0].x - x_a))
        hw = (sum(hws) / len(hws)) if hws else 0.25 * Lc
        p0 = Vector((x_a + sgn * max(0.02 * Lc, hw - 0.025 * Lc), y_i, z_a))
        th = math.radians(plan['yaw_deg'][i]); u = Vector((sgn * math.cos(th), -math.sin(th), 0)).normalized()
        Lref = plan['leg_len_frac'] * plan['leg_scale'][i] * Lc
        segs = [f * Lref for f in plan['seg_frac']]; cp, fp, tp, mp = plan['pitch_deg']
        def build(fpd):
            pts = [p0.copy()]
            for ln, pd in ((segs[0], cp), (segs[1], fpd), (segs[2], tp)):
                r_ = math.radians(pd); pts.append(pts[-1] + ln * (u * math.cos(r_) + Z * math.sin(r_)))
            dz = pts[-1].z - zmin; r_ = math.radians(mp)
            if dz <= 0: return pts + [pts[-1] + u * 0.05 * Lref], 1e9
            ln = dz / math.sin(-r_); pts.append(pts[-1] + ln * (u * math.cos(r_) + Z * math.sin(r_))); pts[-1].z = zmin
            return pts, abs(ln - segs[3])
        best = min((build(f_) for f_ in np.linspace(fp - 35, fp + 30, 66)), key=lambda t: t[1])
        pts = best[0]
        legs.append({'role': None, 'side': side, 'pair': i, 'pts': pts, 'Lref': Lref})
# numbering: front to back, right then left (author_motion orders them around the body itself)
legs.sort(key=lambda g: (g['pair'], g['side'] == 'l'))
for k, g in enumerate(legs): g['role'] = f'leg_{k}'

def tube(bmx, p0, p1, r0, r1, vg, deform, sides=12, rings=(0, .06, .2, .4, .6, .8, .94, 1), cap_tip=False, v0=0.0, bulge=0.0):
    """tapered tube p0->p1; returns new verts with their (group, weight) lists; uv u around, v along (aspect kept)"""
    dax = (p1 - p0); ln = dax.length; dax = dax / ln
    ref = Z if abs(dax.dot(Z)) < 0.9 else Vector((1, 0, 0))
    e1 = (ref - dax * dax.dot(ref)).normalized(); e2 = dax.cross(e1)
    ringv = []
    for t in rings:
        r = (r0 + (r1 - r0) * t) * (1 + bulge * math.sin(math.pi * t))
        r *= 1.15 if t in (0, 1) and not (cap_tip and t == 1) else 1.0
        if cap_tip and t == 1: r = max(r1 * 0.15, 1e-4)
        c = p0 + dax * (ln * t); rv = []
        for k in range(sides):
            ang = 2 * math.pi * k / sides
            v = bmx.verts.new(c + (e1 * math.cos(ang) + e2 * math.sin(ang)) * r); deform.append((v, vg(t))); rv.append(v)
        ringv.append(rv)
    uvl = bmx.loops.layers.uv.verify(); circ = 2 * math.pi * max(r0, 1e-4)
    for a_ in range(len(rings) - 1):
        for k in range(sides):
            q = (ringv[a_][k], ringv[a_][(k + 1) % sides], ringv[a_ + 1][(k + 1) % sides], ringv[a_ + 1][k])
            f = bmx.faces.new(q)
            for lp, (uu, tt) in zip(f.loops, ((k, rings[a_]), (k + 1, rings[a_]), (k + 1, rings[a_ + 1]), (k, rings[a_ + 1]))):
                lp[uvl].uv = (uu / sides, v0 + tt * ln / circ)
    for rv, flip in ((ringv[0], True), (ringv[-1], False)):
        f = bmx.faces.new(list(reversed(rv)) if flip else rv)
        for lp in f.loops: lp[uvl].uv = (0.5, v0)
    return e1, e2

def spine_cone(bmx, base, dirv, ln, r, vg, deform):
    dirv = dirv.normalized(); ref = Z if abs(dirv.dot(Z)) < 0.9 else Vector((1, 0, 0))
    e1 = (ref - dirv * dirv.dot(ref)).normalized(); e2 = dirv.cross(e1)
    ring = [bmx.verts.new(base + (e1 * math.cos(2 * math.pi * k / 5) + e2 * math.sin(2 * math.pi * k / 5)) * r) for k in range(5)]
    tip = bmx.verts.new(base + dirv * ln)
    for v in ring + [tip]: deform.append((v, vg(0.5)))
    uvl = bmx.loops.layers.uv.verify()
    for k in range(5):
        f = bmx.faces.new((ring[k], ring[(k + 1) % 5], tip))
        for lp in f.loops: lp[uvl].uv = (0.3, 0.3)

lbm = bmesh.new(); deform = []
for g in legs:
    pts = g['pts']; rr = plan['radius_frac']; names = [f"ml__{g['role']}__{k}" for k in range(4)]
    for k in range(4):
        r0, r1 = rr[k][0] * Lc, rr[k][1] * Lc
        def vg(t, k=k):
            if k > 0 and t == 0: return [(names[k - 1], 0.5), (names[k], 0.5)]
            if k > 0 and t < 0.1: return [(names[k - 1], 0.15), (names[k], 0.85)]
            return [(names[k], 1.0)]
        e1, e2 = tube(lbm, pts[k], pts[k + 1], r0, r1, vg, deform, cap_tip=(k == 3), bulge=plan.get('bulge', [0, .22, .15, .05])[k])
        nsp = plan['spines'][k]
        dax = (pts[k + 1] - pts[k]).normalized(); dors = (Z - dax * dax.dot(Z)); dors = dors.normalized() if dors.length > 1e-6 else e1
        for j in range(nsp):
            t = (j + 1) / (nsp + 1); r = r0 + (r1 - r0) * t
            base = pts[k] + (pts[k + 1] - pts[k]) * t + dors * r * 0.85
            spine_cone(lbm, base, dors * 0.8 + dax * 0.6, 1.4 * r, 0.3 * r, lambda tt, k=k: [(names[k], 1.0)], deform)
lbm.verts.index_update(); legs_me = bpy.data.meshes.new(f'{A.slug}_legs'); lbm.to_mesh(legs_me)
legs_ob = bpy.data.objects.new(f'{A.slug}_legs', legs_me); sc.collection.objects.link(legs_ob)
for v, gw in deform:
    for gname, w in gw:
        vgp = legs_ob.vertex_groups.get(gname) or legs_ob.vertex_groups.new(name=gname); vgp.add([v.index], w, 'REPLACE')
lbm.free()
for p in legs_me.polygons: p.use_smooth = True

# leg texture: tileable chitin noise in the palette of the cut-away legs
N = A.tex; rng = np.random.default_rng(7)
def lowpass(feat):   # tileable (FFT) gaussian-filtered noise with about `feat` blobs across the tile
    f = np.fft.fftfreq(N); k2 = f[:, None] ** 2 + f[None, :] ** 2; spx = N / feat / 2
    x = np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N, N))) * np.exp(-2 * np.pi ** 2 * spx ** 2 * k2)))
    return (x - x.mean()) / (x.std() + 1e-9)
nz = 0.55 * lowpass(24) + 0.3 * lowpass(64) + 0.15 * lowpass(200)
streak = np.sin(np.linspace(0, 2 * math.pi * 6, N))[:, None] * 0.25   # faint lengthwise ridges (v runs along the leg)
t = np.clip(0.5 + 0.28 * (nz + streak), 0, 1)
pal = np.array(palette if palette else [[0.03, 0.03, 0.035], [0.08, 0.075, 0.08], [0.2, 0.19, 0.2]], dtype=np.float64)
rgb = np.where(t[..., None] < 0.5, pal[0] + (pal[1] - pal[0]) * (t[..., None] / 0.5), pal[1] + (pal[2] - pal[1]) * ((t[..., None] - 0.5) / 0.5))
tex = bpy.data.images.new(f'T_{A.slug}_legs_BC', N, N, alpha=False)
tex.pixels.foreach_set(np.concatenate([rgb, np.ones((N, N, 1))], axis=2).astype(np.float32).ravel())
tex.filepath_raw = os.path.join(A.out, 'textures', f'T_{A.slug}_legs_BC.png'); tex.file_format = 'PNG'; tex.save()
lm = bpy.data.materials.new(f'M_{A.slug}_legs'); lm.use_nodes = True
nt = lm.node_tree; bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = tex
nt.links.new(tn.outputs['Color'], bsdf.inputs['Base Color']); bsdf.inputs['Roughness'].default_value = 0.42
legs_me.materials.append(lm)

# ---- 3. rig ------------------------------------------------------------------------------------------------------------
V = np.array([v.co[:] for v in me.vertices])
petiole = Vector((x_a, ymin + plan['petiole_frac'] * Lc, z_a)); attach_c = Vector((x_a, y_a, z_a))
bones = {}   # name -> (head, tail, parent)
bones['ml__spine__0'] = (petiole, attach_c, 'root')
ab = V[(V[:, 1] > petiole.y) & (V[:, 2] < (waist_z if TAUR else np.inf))] if TAUR else V[V[:, 1] > petiole.y]
ab_c = Vector(np.median(ab, axis=0)) if len(ab) else petiole + Vector((0, 0.3 * Lc, 0))
bones['ml__abdomen__0'] = (petiole, Vector((ab_c.x, ymax - 0.1 * Lc, ab_c.z)), 'ml__spine__0')
arms = []
if TAUR:
    U = V[V[:, 2] > waist_z]; rt = plan.get('torso_radius_frac', 0.11) * L0
    colU = U[np.hypot(U[:, 0] - axis[0], U[:, 1] - axis[1]) < rt]
    head_top = float(np.percentile(colU[:, 2], 99.5)); Hu = head_top - waist_z
    def ctr(z0, z1):
        b = colU[(colU[:, 2] >= z0) & (colU[:, 2] < z1)]
        return Vector((*np.median(b[:, :2], axis=0), (z0 + z1) / 2)) if len(b) > 20 else Vector((axis[0], axis[1], (z0 + z1) / 2))
    w_ = ctr(waist_z, waist_z + 0.1 * Hu); w_.z = waist_z
    ch = ctr(waist_z + 0.4 * Hu, waist_z + 0.5 * Hu); nk = ctr(waist_z + 0.74 * Hu, waist_z + 0.8 * Hu)
    top = ctr(head_top - 0.08 * Hu, head_top); top.z = head_top
    bones['ml__spine__1'] = (w_, ch, 'ml__spine__0'); bones['ml__spine__2'] = (ch, nk, 'ml__spine__1'); bones['ml__head__0'] = (nk, top, 'ml__spine__2')
    z_sh = waist_z + 0.68 * Hu
    bandv = U[(np.abs(U[:, 2] - z_sh) < 0.06 * Hu) & (np.abs(U[:, 1] - nk.y) < 0.12 * Hu)]
    half = np.clip(np.percentile(np.abs(bandv[:, 0] - nk.x), 80) * 0.8 if len(bandv) > 20 else 0.22 * Hu, 0.14 * Hu, 0.3 * Hu)
    arm_len = 0.95 * Hu
    for k, sgn in ((0, -1), (1, 1)):   # arm_0 = right (-X), arm_1 = left
        sh = Vector((nk.x + sgn * half, nk.y, z_sh))
        sv = U[sgn * (U[:, 0] - nk.x) > 0.6 * half]; dd = np.linalg.norm(sv - np.array(sh[:]), axis=1)
        def band_c(f0, f1):
            b = sv[(dd > f0 * arm_len) & (dd < f1 * arm_len)]
            return Vector(np.median(b, axis=0)) if len(b) > 15 else None
        el = band_c(0.4, 0.55); wr = band_c(0.82, 0.97)
        if el is None: el = sh + Vector((sgn * 0.15, 0, -1)).normalized() * 0.47 * arm_len
        if wr is None or (wr - el).length < 0.2 * arm_len: wr = el + (el - sh).normalized() * 0.45 * arm_len
        hd = wr + (wr - el).normalized() * 0.18 * arm_len
        nm = f'ml__arm_{k}__'
        bones[nm + '0'] = (sh, el, 'ml__spine__2'); bones[nm + '1'] = (el, wr, nm + '0'); bones[nm + '2'] = (wr, hd, nm + '1')
        arms.append({'role': f'arm_{k}', 'shoulder': list(sh), 'elbow': list(el), 'wrist': list(wr)})
    report['rider'] = {'waist_z_m': round(waist_z - zmin, 4), 'head_top_m': round(head_top - zmin, 4), 'shoulder_half_m': round(float(half), 4), 'arms': [{k: (np.round(v, 3).tolist() if isinstance(v, list) else v) for k, v in a_.items()} for a_ in arms]}
else:
    front = Vector((x_a, ymin, z_a + 0.1 * (zt - zb)))
    bones['ml__head__0'] = (attach_c, front, 'ml__spine__0')
for g in legs:
    pts = g['pts']
    for k in range(4): bones[f"ml__{g['role']}__{k}"] = (pts[k], pts[k + 1], 'ml__spine__0' if k == 0 else f"ml__{g['role']}__{k - 1}")

arm_d = bpy.data.armatures.new(f'{A.slug}_rig'); arm = bpy.data.objects.new('Armature', arm_d); sc.collection.objects.link(arm)
bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = arm; arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
eb = arm_d.edit_bones; rb = eb.new('root'); rb.head = Vector((0, 0, zmin)); rb.tail = Vector((0, -0.15 * H, zmin))
for nm, (h_, t_, par) in bones.items():
    b = eb.new(nm); b.head = h_; b.tail = t_ if (t_ - h_).length > 1e-4 else h_ + Vector((0, -0.01, 0))
for nm, (h_, t_, par) in bones.items():
    eb[nm].parent = eb[par]; eb[nm].use_connect = False
    if nm.startswith('ml__leg_'): eb[nm].align_roll(Z)   # bend plane stays vertical for IK
bpy.ops.object.mode_set(mode='OBJECT')

# body weights: Gaussian distance to bone segments, limited by region (spider body bones below the waist, rider above,
# an arm only on its own side), top 2 normalised
def seg_dist(P, h_, t_):
    h_ = np.array(h_[:]); d_ = np.array(t_[:]) - h_; l2 = max(d_ @ d_, 1e-9)
    tt = np.clip(((P - h_) @ d_) / l2, 0, 1); return np.linalg.norm(P - (h_ + tt[:, None] * d_), axis=1)
bnames = [n for n in bones if not n.startswith('ml__leg_')]
D = np.stack([seg_dist(V, bones[n][0], bones[n][1]) for n in bnames], axis=1)
allow = np.ones_like(D, bool)
if TAUR:
    upper = V[:, 2] > waist_z + 0.02 * H
    for j, n in enumerate(bnames):
        if n in ('ml__spine__0', 'ml__abdomen__0'): allow[:, j] = ~upper | (V[:, 2] < waist_z + 0.06 * H)
        else: allow[:, j] = upper
        if n.startswith('ml__arm_'):
            sgn = -1 if '_0__' in n else 1; allow[:, j] &= sgn * (V[:, 0] - bones['ml__spine__2'][1].x) > 0.55 * half
    sig = np.array([0.12 * Hu if n not in ('ml__spine__0', 'ml__abdomen__0') else 0.3 * Lc for n in bnames])
else:
    sig = np.full(len(bnames), 0.3 * Lc)
Dm = np.where(allow, D, np.inf); dmin = Dm.min(1, keepdims=True); dmin[~np.isfinite(dmin)] = 0
Wt = np.where(allow, np.exp(-((Dm - dmin) / sig) ** 2), 0.0)   # relative to the nearest allowed bone: far parts (a held sword) still pick it
none = Wt.sum(1) == 0; Wt[none, bnames.index('ml__spine__0')] = 1.0
top2 = np.argsort(-Wt, axis=1)[:, :2]; rows = np.arange(len(V))[:, None]
w2 = Wt[rows, top2]; w2 = w2 / w2.sum(1, keepdims=True)
for j, n in enumerate(bnames): body.vertex_groups.new(name=n)
for j, n in enumerate(bnames):
    for c_ in range(2):
        sel = np.nonzero((top2[:, c_] == j) & (w2[:, c_] > 0.02))[0]
        g = body.vertex_groups[n]
        for vi, w in zip(sel.tolist(), w2[sel, c_].tolist()): g.add([vi], w, 'REPLACE')

# join legs into the body mesh (one skinned mesh, two materials)
bpy.ops.object.select_all(action='DESELECT'); body.select_set(True); legs_ob.select_set(True); bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
Vf = np.array([v.co[:] for v in body.data.vertices])
dims = np.ptp(Vf, axis=0)
report['final'] = {'verts': len(Vf), 'tris_approx': sum(len(p.vertices) - 2 for p in body.data.polygons), 'bbox_cm': np.round(dims * 100, 2).tolist(),
                   'z_min_cm': round(float(Vf[:, 2].min() - zmin) * 100, 2)}
if A.target_cm:
    meas = max(dims[0], dims[1]) * 100; report['final']['length_cm'] = round(float(meas), 2); report['final']['target_cm'] = A.target_cm
    report['final']['scale_error_pct'] = round(100 * (meas - A.target_cm) / A.target_cm, 2)
    if abs(meas - A.target_cm) / A.target_cm > 0.1: report['warnings'].append(f'ML-6 length {meas:.0f} cm vs bible {A.target_cm:.0f} cm (legs are plan-sized; tune leg_len_frac)')

# ---- checks (ML-1..5) ------------------------------------------------------------------------------------------------
exp = plan.get('expect', {})
feet = [g['pts'][-1] for g in legs]
if len(legs) != exp.get('legs', len(legs)): report['flags'].append(f"ML-1 legs built {len(legs)}, plan expects {exp.get('legs')}")
if max(abs(f.z - zmin) for f in feet) > 0.01: report['flags'].append('ML-2 a foot is off the floor')
L_ = [g for g in legs if g['side'] == 'l']; R_ = [g for g in legs if g['side'] == 'r']
asym = max(((a_['pts'][-1] - Vector((2 * x_a - b_['pts'][-1].x, b_['pts'][-1].y, b_['pts'][-1].z))).length for a_, b_ in zip(sorted(L_, key=lambda g: g['pair']), sorted(R_, key=lambda g: g['pair']))), default=0)
if asym > 0.05 * Lc: report['flags'].append(f'ML-3 left/right feet not mirrored ({asym:.3f} m)')
mind = min(((f1 - f2).length for i1, f1 in enumerate(feet) for f2 in feet[i1 + 1:]), default=1)
if mind < 0.08 * Lc: report['flags'].append(f'ML-4 two feet too close ({mind:.3f} m): legs would cross')
if report['segment']['deleted_frac'] < 0.02: report['warnings'].append('ML-5 almost nothing cut: generated legs may still be fused to the body (check debug_segment)')
if TAUR and len(arms) != exp.get('arms', 2): report['flags'].append('ML-1 rider arms missing')
_bv = V if not TAUR else V[np.hypot(V[:, 0] - axis[0], V[:, 1] - axis[1]) > plan.get('torso_radius_frac', 0.11) * L0]
if len(_bv) and _bv[:, 2].max() > np.percentile(_bv[:, 2], 98) + plan.get('protrude_frac', 0.12) * H:
    report['flags'].append(f"ML-8 something still sticks up {(_bv[:, 2].max() - np.percentile(_bv[:, 2], 98)) * 100:.0f} cm above the body outside the rider (debris or a loose weapon)")
report['legs'] = [{'role': g['role'], 'side': g['side'], 'pair': g['pair'], 'foot_m': [round(c, 3) for c in g['pts'][-1]],
                   'seg_len_m': [round((g['pts'][k + 1] - g['pts'][k]).length, 3) for k in range(4)]} for g in legs]
report['bones'] = len(bones) + 1
report['pass'] = not report['flags']

# ---- export ------------------------------------------------------------------------------------------------------------
static = body.copy(); static.data = body.data.copy(); sc.collection.objects.link(static); static.vertex_groups.clear(); static.name = f'SM_{A.slug}_static'
bpy.ops.object.select_all(action='DESELECT'); static.select_set(True); bpy.context.view_layer.objects.active = static
bpy.ops.export_scene.gltf(filepath=os.path.join(A.out, f'SM_{A.slug}.glb'), export_format='GLB', use_selection=True)
report['look_renders'] = render([static], os.path.join(A.out, 'look'), ('three_quarter', 'side', 'front', 'top', 'low'))
bpy.data.objects.remove(static)
body.parent = arm; md = body.modifiers.new('Armature', 'ARMATURE'); md.object = arm
bpy.ops.object.select_all(action='DESELECT'); body.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.export_scene.gltf(filepath=os.path.join(A.out, f'{A.slug}_rig_multileg.glb'), export_format='GLB', use_selection=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(A.out, f'{A.slug}_rig_multileg.blend'))
json.dump(report, open(os.path.join(A.out, 'multileg_report.json'), 'w', encoding='utf-8'), indent=1, default=str)
print('ML_DONE', 'pass' if report['pass'] else 'flags', report['flags'], report['warnings'])
