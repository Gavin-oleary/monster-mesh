"""Creature mesh_finish chain (Blender headless). asot.creature_mesh_finish 0.3.0 (de-lighting keeps hue; optional --match-ref colour match)

Raw generator GLB (TRELLIS.2 / Pixal3D / Hi3D: open, many pieces, metres, Y-up)
-> one closed mesh, UVs, baked PBR set (BC / N / ORM), scaled to the bible measure,
   grounded origin, facing set, plus a mesh_report.json and four review renders.

Run:  blender -b --factory-startup --python mesh_finish.py -- --in raw.glb --out DIR
        --slug hook-horror --measure height --target-cm 274 --tris 300000 --tex 4096 [--yaw-deg 0]
Nothing here contacts a network or paid service. Outputs are written to a new DIR only.
"""
import bpy, bmesh, sys, json, math, time, argparse, os, hashlib
from mathutils import Vector, Matrix
import numpy as np

def args():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument('--in', dest='src', required=True); p.add_argument('--out', required=True)
    p.add_argument('--slug', required=True)
    p.add_argument('--measure', choices=['height', 'length', 'wingspan', 'diameter'], default='height')
    p.add_argument('--target-cm', type=float, required=True)
    p.add_argument('--tris', type=int, default=300000); p.add_argument('--tex', type=int, default=4096)
    p.add_argument('--yaw-deg', type=float, default=0.0)
    p.add_argument('--pitch-deg', type=float, default=0.0, help='rotate about X before yaw (+90 turns an up-facing face toward -Y)')
    p.add_argument('--voxel-div', type=float, default=400.0, help='voxel = longest bbox side / this')
    p.add_argument('--close', choices=['solidify', 'points', 'voxel'], default='solidify',
                   help='solidify (default): thicken every open piece into a slab, then voxel remesh; handles open triangle soup. points (experimental, bakes blank in 5.3): surface samples -> SDF (radius 1.5 voxel) -> erode 1 voxel -> mesh; handles open triangle soup. voxel: Blender voxel remesh (closed-ish input only)')
    p.add_argument('--min-shell-frac', type=float, default=0.002, help='drop shells under this share of faces')
    p.add_argument('--floater-frac', type=float, default=0.05, help='drop detached outer shells under this share of faces (MF-1: one piece)')
    p.add_argument('--keep-largest', action='store_true', help='drop every shell but the largest (MF-1; for fused shadow slabs or a detached part)')
    p.add_argument('--device', default='GPU')
    p.add_argument('--no-delight', action='store_true', help='skip the de-lighting pass on base colour')
    p.add_argument('--match-ref', default=None, help='source art image: after de-light, match base-colour mean/spread per channel to the creature pixels of this image (generators often return dark, desaturated albedo)')
    return p.parse_args(a)

A = args(); T0 = time.time(); timings = {}
def lap(k):
    timings[k] = round(time.time() - T0 - sum(timings.values()), 2)
os.makedirs(A.out, exist_ok=False)
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''): h.update(c)
    return h.hexdigest()

def tri_count(o):
    return sum(len(p.vertices) - 2 for p in o.data.polygons)
def topo(o):
    bm = bmesh.new(); bm.from_mesh(o.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    bnd = sum(1 for e in bm.edges if e.is_boundary)
    # shells
    seen = set(); shells = []
    for f in bm.faces:
        if f.index in seen: continue
        stack = [f]; seen.add(f.index); n = 0
        while stack:
            g = stack.pop(); n += 1
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen: seen.add(h.index); stack.append(h)
        shells.append(n)
    bm.free()
    return {'non_manifold_edges': nm, 'boundary_edges': bnd, 'shells': len(shells), 'largest_shell_faces': max(shells) if shells else 0}
def bbox(o):
    # from the vertices, not o.bound_box: bound_box is stale right after a bmesh write (it kept deleted floaters)
    n = len(o.data.vertices)
    if n == 0: return Vector((0, 0, 0)), Vector((0, 0, 0))
    co = np.empty(n * 3, dtype=np.float64); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    M = np.array(o.matrix_world); co = co @ M[:3, :3].T + M[:3, 3]
    return Vector(co.min(0).tolist()), Vector(co.max(0).tolist())
def select_only(*objs, active=None):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = active or objs[0]

# 1. import + join -------------------------------------------------------
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=A.src)
meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
for o in meshes:   # keep each piece where the file put it before dropping glTF parent nodes
    mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
select_only(*meshes)
if len(meshes) > 1: bpy.ops.object.join()
high = bpy.context.view_layer.objects.active; high.name = 'HIGH_source'
for o in list(bpy.context.scene.objects):
    if o is not high and o.type != 'MESH': bpy.data.objects.remove(o)
high.parent = None
select_only(high); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
raw = {'tris': tri_count(high), **topo(high)}
lap('import')

# 3. closed low mesh: voxel remesh, drop specks, decimate to budget ----------
low = high.copy(); low.data = high.data.copy(); low.name = f'SM_{A.slug}'
bpy.context.scene.collection.objects.link(low)
low.data.materials.clear()
mn, mx = bbox(high); voxel = max(mx - mn) / A.voxel_div
select_only(low)
if A.close in ('voxel', 'solidify'):
    if A.close == 'solidify':
        sol = low.modifiers.new('thicken', 'SOLIDIFY'); sol.thickness = voxel * 2.5; sol.offset = 0.0; sol.use_even_offset = False
        bpy.ops.object.modifier_apply(modifier=sol.name)
    m = low.modifiers.new('remesh', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel; m.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=m.name)
else:
    area = sum(p.area for p in low.data.polygons)
    spacing = max(voxel * 0.5, math.sqrt(area / 12e6))          # cap at ~12M surface samples
    ng = bpy.data.node_groups.new('close_points', 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N = ng.nodes; gi = N.new('NodeGroupInput'); go = N.new('NodeGroupOutput')
    dp = N.new('GeometryNodeDistributePointsOnFaces'); dp.inputs['Density'].default_value = 1.0 / spacing ** 2; dp.inputs['Seed'].default_value = 1
    ps = N.new('GeometryNodePointsToSDFGrid'); ps.inputs['Radius'].default_value = voxel * 1.5; ps.inputs['Voxel Size'].default_value = voxel
    off = N.new('GeometryNodeSDFGridOffset'); off.inputs['Distance'].default_value = -voxel * 1.0
    gm = N.new('GeometryNodeGridToMesh'); gm.inputs['Threshold'].default_value = 0.0
    L = ng.links; L.new(gi.outputs[0], dp.inputs['Mesh']); L.new(dp.outputs['Points'], ps.inputs['Points'])
    L.new(ps.outputs[0], off.inputs['Grid']); L.new(off.outputs[0], gm.inputs['Grid']); L.new(gm.outputs['Mesh'], go.inputs[0])
    gmod = low.modifiers.new('close', 'NODES'); gmod.node_group = ng
    bpy.ops.object.modifier_apply(modifier=gmod.name)
    # the SDF mesh is closed now; one plain voxel remesh turns it into an ordinary mesh datablock (bakes and UVs
    # misbehaved on the raw geometry-nodes output in testing) and evens out the triangles
    m = low.modifiers.new('remesh', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel; m.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=m.name)
bm = bmesh.new(); bm.from_mesh(low.data); bm.faces.ensure_lookup_table()
total = len(bm.faces); seen = set(); drop = []; shells = []
for f in bm.faces:
    if f.index in seen: continue
    stack = [f]; seen.add(f.index); shell = []
    while stack:
        g = stack.pop(); shell.append(g)
        for e in g.edges:
            for h in e.link_faces:
                if h.index not in seen: seen.add(h.index); stack.append(h)
    shells.append((shell, sum(x.calc_center_median().dot(x.normal) * x.calc_area() for x in shell) / 3.0))  # signed volume
big = max(shells, key=lambda t: len(t[0])) if shells else None
flipped = bool(big and big[1] < 0)
if flipped:   # grid-to-mesh wound the surface inward: flip everything so the main body has positive volume
    bmesh.ops.reverse_faces(bm, faces=list(bm.faces)); shells = [(sh, -v) for sh, v in shells]
from mathutils.bvhtree import BVHTree
big_faces = big[0] if big else []
_vi = {}; _verts = []; _polys = []
for f in big_faces:
    idx = []
    for v in f.verts:
        if v.index not in _vi: _vi[v.index] = len(_verts); _verts.append(v.co.copy())
        idx.append(_vi[v.index])
    _polys.append(idx)
big_bvh = BVHTree.FromPolygons(_verts, _polys) if big_faces else None
def inside_big(shell):
    # parity ray test from a vertex of the shell against the main shell: odd hits = enclosed
    o = shell[0].verts[0].co.copy(); d = Vector((0.0123, 0.0071, 1.0)).normalized(); hits = 0; start = o
    for _ in range(200):
        loc, n, i, dist = big_bvh.ray_cast(start, d)
        if loc is None: break
        hits += 1; start = loc + d * 1e-5
    return hits % 2 == 1
reasons = {'speck': 0, 'cavity': 0, 'nested': 0, 'floater': 0}
for shell, vol in shells:
    if big and shell is big[0]: continue
    if A.keep_largest: reasons['floater'] += 1; drop += shell; continue
    if len(shell) < A.min_shell_frac * total: reasons['speck'] += 1; drop += shell; continue
    if vol <= 0: reasons['cavity'] += 1; drop += shell; continue          # inner cavity walls
    if big_bvh and inside_big(shell): reasons['nested'] += 1; drop += shell; continue   # inner skin left by solidify
    if len(shell) < A.floater_frac * total: reasons['floater'] += 1; drop += shell; continue  # detached bits
print('SHELLS_DROPPED', reasons)
print('BBOX high', [tuple(round(x, 4) for x in v) for v in bbox(high)], 'low', [tuple(round(x, 4) for x in v) for v in bbox(low)], 'hidden', high.hide_get(), high.hide_render, low.hide_render)
print('CLOSE', A.close, 'faces', total, 'shells', len(shells), 'kept', len(shells) - sum(reasons.values()), 'flipped', flipped)
bmesh.ops.delete(bm, geom=drop, context='FACES'); bm.to_mesh(low.data); bm.free()
# 2. orient, scale to the bible measure and ground, measured on the CLOSED mesh (raw soup has stray fragments)
def xform_both(M):
    for o in (high, low): o.data.transform(M); o.data.update()
if A.pitch_deg: xform_both(Matrix.Rotation(math.radians(A.pitch_deg), 4, 'X'))
if A.yaw_deg: xform_both(Matrix.Rotation(math.radians(A.yaw_deg), 4, 'Z'))
mn, mx = bbox(low); ext = mx - mn
axis = {'height': ext.z, 'length': ext.y, 'wingspan': ext.x, 'diameter': max(ext.x, ext.y)}[A.measure]
s_ = (A.target_cm / 100.0) / axis; xform_both(Matrix.Scale(s_, 4))
mn, mx = bbox(low); xform_both(Matrix.Translation((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z)))
voxel *= s_
lap('orient_scale')
remeshed_tris = tri_count(low)
if remeshed_tris > A.tris:
    d = low.modifiers.new('decimate', 'DECIMATE'); d.ratio = A.tris / remeshed_tris
    bpy.ops.object.modifier_apply(modifier=d.name)
lap('remesh_decimate')

# 4. UVs -------------------------------------------------------------------
select_only(low); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.002)
bpy.ops.object.mode_set(mode='OBJECT')
lap('uv')

# 5. bake ------------------------------------------------------------------
sc = bpy.context.scene; sc.render.engine = 'CYCLES'
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    for t in ('OPTIX', 'CUDA'):
        try:
            prefs.compute_device_type = t; prefs.get_devices()
            if any(d.type == t for d in prefs.devices):
                for d in prefs.devices: d.use = d.type == t
                sc.cycles.device = A.device; break
        except Exception: pass
except Exception: sc.cycles.device = 'CPU'
sc.cycles.samples = 1
bk = sc.render.bake; bk.margin = 8; bk.cage_extrusion = voxel * 3; bk.max_ray_distance = voxel * 6
lowmat = bpy.data.materials.new(f'M_{A.slug}_bake'); lowmat.use_nodes = True; low.data.materials.append(lowmat)
tex_node = lowmat.node_tree.nodes.new('ShaderNodeTexImage'); lowmat.node_tree.nodes.active = tex_node
def new_img(name, noncolor):
    img = bpy.data.images.new(name, A.tex, A.tex, alpha=False, float_buffer=False)
    img.colorspace_settings.name = 'Non-Color' if noncolor else 'sRGB'; return img
def principled_links(mat):
    nt = mat.node_tree; return nt, next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None), next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None)
orig = {}
def route_to_emission(socket_name):
    """Rewire every HIGH material so the given Principled input drives emission; returns restore info."""
    for mat in high.data.materials:
        if not mat or not mat.use_nodes: continue
        nt, p, out = principled_links(mat)
        if not p or not out: continue
        orig.setdefault(mat.name, out.inputs['Surface'].links[0].from_socket if out.inputs['Surface'].links else None)
        em = nt.nodes.get('_bake_emit') or nt.nodes.new('ShaderNodeEmission'); em.name = '_bake_emit'
        for l in list(em.inputs['Color'].links): nt.links.remove(l)
        src = p.inputs[socket_name]
        if src.links: nt.links.new(src.links[0].from_socket, em.inputs['Color'])
        else:
            v = src.default_value; em.inputs['Color'].default_value = (v[0], v[1], v[2], 1) if hasattr(v, '__len__') else (v, v, v, 1)
        nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
def restore():
    for mat in high.data.materials:
        if not mat or mat.name not in orig or orig[mat.name] is None: continue
        nt, p, out = principled_links(mat); nt.links.new(orig[mat.name], out.inputs['Surface'])
def bake(kind, img, selected=True, **kw):
    tex_node.image = img
    if selected: select_only(high, low, active=low)
    else: select_only(low)
    bk.use_selected_to_active = selected
    bpy.ops.object.bake(type=kind, **kw)
imgs = {}
for key, sock, nc in (('BC', 'Base Color', False), ('R', 'Roughness', True), ('M', 'Metallic', True)):
    imgs[key] = new_img(f'T_{A.slug}_{key}', nc); route_to_emission(sock); bake('EMIT', imgs[key])
    _a = np.empty(A.tex * A.tex * 4, dtype=np.float32); imgs[key].pixels.foreach_get(_a); print('BAKE', key, 'mean', float(_a.reshape(-1, 4)[:, :3].mean()))
restore(); lap('bake_emit')
imgs['N'] = new_img(f'T_{A.slug}_N', True); bake('NORMAL', imgs['N'], normal_space='TANGENT'); lap('bake_normal')
imgs['ON'] = new_img('objnormal', True); bake('NORMAL', imgs['ON'], selected=False, normal_space='OBJECT'); lap('bake_objnormal')
sc.cycles.samples = 64; imgs['AO'] = new_img('ao', True); bake('AO', imgs['AO'], selected=False); lap('bake_ao')

def px(img):
    a = np.empty(A.tex * A.tex * 4, dtype=np.float32); img.pixels.foreach_get(a); return a.reshape(A.tex, A.tex, 4)
orm = np.ones((A.tex, A.tex, 4), dtype=np.float32)
orm[..., 0] = px(imgs['AO'])[..., 0]; orm[..., 1] = px(imgs['R'])[..., 0]; orm[..., 2] = px(imgs['M'])[..., 0]
imgs['ORM'] = new_img(f'T_{A.slug}_ORM', True); imgs['ORM'].pixels.foreach_set(orm.ravel())
texdir = os.path.join(A.out, 'textures'); os.makedirs(texdir)
files = {}

# 5b. de-light base colour --------------------------------------------------------
# Generator colour often carries the source picture's lighting: lit from above, dark underneath and in cavities.
# Measure log-luminance per (normal.z, AO) cell over all baked texels (albedo itself should not correlate with
# which way a surface faces), divide that shading field out, renormalise to the same mean, clamp to the PBR range.
def delight_metrics(bc_srgb, on, covered):
    nz = on[..., 2] * 2 - 1
    lum = 0.2126 * bc_srgb[..., 0] + 0.7152 * bc_srgb[..., 1] + 0.0722 * bc_srgb[..., 2]
    up = covered & (nz > 0.5); dn = covered & (nz < -0.5)
    m = {'lum_up': float(lum[up].mean()) if up.any() else None, 'lum_down': float(lum[dn].mean()) if dn.any() else None}
    if m['lum_up'] and m['lum_down']: m['ratio_up_over_down'] = round(m['lum_up'] / max(m['lum_down'], 1e-4), 3)
    srgb = np.clip(lum[covered], 0, 1) * 255
    m['bc_srgb_p02_p98'] = [round(float(np.percentile(srgb, 2)), 1), round(float(np.percentile(srgb, 98)), 1)] if covered.any() else None
    return m
bc0 = px(imgs['BC']); on = px(imgs['ON']); ao = px(imgs['AO'])[..., 0]; covered = px(imgs['AO'])[..., 3] > 0
delight = {'before': delight_metrics(bc0, on, covered), 'applied': False}
p_raw = os.path.join(texdir, f'T_{A.slug}_BC_raw.png'); imgs['BC'].filepath_raw = p_raw; imgs['BC'].file_format = 'PNG'; imgs['BC'].save(); files['BC_raw'] = p_raw
if not A.no_delight and covered.sum() > 1000:
    lin = np.clip(bc0[..., :3], 0, 1) ** 2.2
    L = 0.2126 * lin[..., 0] + 0.7152 * lin[..., 1] + 0.0722 * lin[..., 2]
    nrm = on[..., :3] * 2 - 1
    fit = covered & (L > 0.002)
    # Non-parametric shading field: mean log-luminance per (normal.z, AO) cell, relative to the global median.
    logL = np.log(np.maximum(L, 1e-4)); nzb = np.clip(((nrm[..., 2] + 1) / 2 * 12).astype(int), 0, 11); aob = np.clip((ao * 6).astype(int), 0, 5)
    cell = nzb * 6 + aob
    cnt = np.bincount(cell[fit], minlength=72); tot = np.bincount(cell[fit], weights=logL[fit], minlength=72)
    g = logL[fit].mean(); table = np.where(cnt > 200, tot / np.maximum(cnt, 1) - g, 0.0)
    field = table[cell]; beta = table
    shade = np.clip(np.exp(field), 0.25, 4.0)
    out_lin = lin / shade[..., None]                                   # clamp luminance to sRGB ~30..240 but keep hue
    Lo = 0.2126 * out_lin[..., 0] + 0.7152 * out_lin[..., 1] + 0.0722 * out_lin[..., 2]
    out_lin = np.clip(out_lin * (np.clip(Lo, 0.009, 0.87) / np.maximum(Lo, 1e-5))[..., None], 0, 1)
    bc1 = bc0.copy(); bc1[..., :3] = np.where(covered[..., None], out_lin ** (1 / 2.2), bc0[..., :3])
    imgs['BC'] = new_img(f'T_{A.slug}_BC', False); imgs['BC'].pixels.foreach_set(bc1.ravel())
    delight.update({'applied': True, 'model': 'mean log-luminance per (normal.z x12, AO x6) cell, divided out', 'coef': [round(float(b), 4) for b in beta],
                    'shade_p05_p95': [round(float(np.percentile(shade[fit], 5)), 3), round(float(np.percentile(shade[fit], 95)), 3)],
                    'after': delight_metrics(bc1, on, covered)})
if A.match_ref and covered.sum() > 1000:
    # 5c. colour match to the source art: per-channel mean and spread of the covered texels -> those of the art's creature pixels
    ri = bpy.data.images.load(A.match_ref); ri.colorspace_settings.name = 'sRGB'
    ra = np.empty(ri.size[0] * ri.size[1] * 4, dtype=np.float32); ri.pixels.foreach_get(ra); ra = ra.reshape(-1, 4)
    rm = (ra[:, 3] > 0.5) & (ra[:, :3].min(1) < 0.88)                  # drop white paper and transparent pixels
    tgt = ra[rm, :3]; bcm = px(imgs['BC']); src = bcm[covered][:, :3]
    mu_s, sd_s, mu_r, sd_r = src.mean(0), src.std(0) + 1e-4, tgt.mean(0), tgt.std(0)
    k = np.clip(sd_r / sd_s, 0.7, 1.6)
    out = np.clip((bcm[..., :3] - mu_s) * k + mu_r, 30 / 255, 240 / 255)
    bcm[..., :3] = np.where(covered[..., None], out, bcm[..., :3])
    imgs['BC'] = new_img(f'T_{A.slug}_BC', False); imgs['BC'].pixels.foreach_set(bcm.ravel())
    delight['colour_match'] = {'ref': A.match_ref, 'ref_mean_srgb': [round(float(x) * 255, 1) for x in mu_r], 'before_mean_srgb': [round(float(x) * 255, 1) for x in mu_s],
                               'spread_gain': [round(float(x), 3) for x in k], 'after': delight_metrics(bcm, on, covered)}
for key in ('BC', 'N', 'ORM'):
    p = os.path.join(texdir, f'T_{A.slug}_{key}.png'); imgs[key].filepath_raw = p; imgs[key].file_format = 'PNG'; imgs[key].save(); files[key] = p

# 6. de-light result (metrics computed in 5b)
lap('delight_check')

# 7. final material + export ----------------------------------------------------
nt = lowmat.node_tree; nt.nodes.clear()
out = nt.nodes.new('ShaderNodeOutputMaterial'); p = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(p.outputs[0], out.inputs[0])
def tex(key, nc):
    n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(files[key]); n.image.colorspace_settings.name = 'Non-Color' if nc else 'sRGB'; return n
nt.links.new(tex('BC', False).outputs['Color'], p.inputs['Base Color'])
o = tex('ORM', True); sep = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(o.outputs['Color'], sep.inputs[0])
nt.links.new(sep.outputs[1], p.inputs['Roughness']); nt.links.new(sep.outputs[2], p.inputs['Metallic'])
nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tex('N', True).outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs[0], p.inputs['Normal'])
lowmat.name = f'MI_{A.slug}'
bpy.data.objects.remove(high)
select_only(low)
glb = os.path.join(A.out, f'SM_{A.slug}.glb')
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True)
blend = os.path.join(A.out, f'SM_{A.slug}.blend'); bpy.ops.wm.save_as_mainfile(filepath=blend, copy=True)
lap('export')

# 8. review renders (front -Y, side +X, back +Y, three-quarter) ---------------------
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'
sc.render.resolution_x = sc.render.resolution_y = 1024; sc.render.film_transparent = True
mn, mx = bbox(low); c = (mn + mx) / 2; size = max(mx - mn) * 1.15
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'; cam.data.ortho_scale = size
renders = {}
for name, az in (('front', -90), ('side', 0), ('back', 90), ('three_quarter', -45)):
    r = size * 3; a = math.radians(az)
    cam.location = (c.x + r * math.cos(a), c.y + r * math.sin(a), c.z + (r * 0.35 if name == 'three_quarter' else 0))
    d = Vector(c) - cam.location; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(A.out, 'renders', f'{name}.png'); bpy.ops.render.render(write_still=True); renders[name] = sc.render.filepath
lap('renders')

mn, mx = bbox(low); ext = (mx - mn) * 100
fin = {'tris': tri_count(low), **topo(low)}
measured = {'height': ext.z, 'length': ext.y, 'wingspan': ext.x, 'diameter': max(ext.x, ext.y)}[A.measure]
report = {
    'format': 'asot.creature_mesh_report', 'schema_version': '0.1.0', 'slug': A.slug, 'tool': 'mesh_finish.py 0.3.0', 'blender': bpy.app.version_string,
    'source': {'path': A.src, 'sha256': sha(A.src), **raw},
    'params': vars(A) | {'voxel_m': voxel},
    'finished': {**fin, 'bbox_cm': [round(ext.x, 2), round(ext.y, 2), round(ext.z, 2)], 'origin_z_min_cm': round(mn.z * 100, 3),
                 'measure': A.measure, 'measured_cm': round(measured, 2), 'target_cm': A.target_cm,
                 'scale_error_pct': round(100 * (measured - A.target_cm) / A.target_cm, 2), 'uv_layers': len(low.data.uv_layers)},
    'textures': {k: {'path': v, 'px': A.tex, 'sha256': sha(v)} for k, v in files.items()},
    'delight': {**(delight.get('after') or delight['before']), 'detail': delight}, 'outputs': {'glb': glb, 'blend': blend, 'renders': renders}, 'timings_s': timings,
    'axes_note': 'Blender Z-up metres, creature faces -Y. Unreal import (FBX or glTF) gives cm, Z-up; facing is verified at unreal_stage.'}
json.dump(report, open(os.path.join(A.out, 'mesh_report.json'), 'w'), indent=1)
print('MESH_FINISH_OK', json.dumps(report['finished']), json.dumps(report['delight']), json.dumps(timings))
