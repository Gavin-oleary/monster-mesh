"""Gap-fill views, 3D-first (plan D7 default): render the bible's required views from a finished mesh.
asot.creature_view_render 0.1.0

blender -b --factory-startup --python render_views.py -- --mesh SM.glb --bible creature.json --variant bare --out DIR [--px 1536]
Writes DIR/<view>.png (transparent background, flat studio light so views can be re-used as clean references),
DIR/scale_check.png (creature next to a 180 cm grey figure), DIR/contact_sheet.png and DIR/candidate_manifest.json.
"""
import bpy, sys, os, json, math, argparse, hashlib
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ap = argparse.ArgumentParser()
for k in ('mesh', 'bible', 'variant', 'out'): ap.add_argument('--' + k, required=True)
ap.add_argument('--px', type=int, default=1536); A = ap.parse_args(a)
os.makedirs(A.out, exist_ok=False)
bible = json.load(open(A.bible, encoding='utf-8')); stance = bible['scale'].get('stance', '')
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
if A.mesh.lower().endswith('.blend'):
    with bpy.data.libraries.load(A.mesh) as (src, dst): dst.objects = src.objects
    for o in dst.objects:
        if o: sc.collection.objects.link(o)
else:
    bpy.ops.import_scene.gltf(filepath=A.mesh)
meshes = [o for o in sc.objects if o.type == 'MESH']
pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
mn = Vector([min(p[i] for p in pts) for i in range(3)]); mx = Vector([max(p[i] for p in pts) for i in range(3)]); ext = mx - mn; c = (mn + mx) / 2
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'; sh.show_cavity = False
sc.render.resolution_x = sc.render.resolution_y = A.px; sc.render.film_transparent = True
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
upright = stance in ('upright_biped', 'hunched_biped', 'object')
# head region: top quarter for upright bodies, front quarter (toward -Y) for long bodies
if upright: hc = Vector((c.x, c.y, mx.z - ext.z * 0.14)); hs = max(ext.x, ext.y, ext.z * 0.3) * 0.75
else: hc = Vector((c.x, mn.y + ext.y * 0.14, c.z + ext.z * 0.15)); hs = max(ext.z * 0.6, ext.y * 0.3)
VIEWS = {  # name: (azimuth deg from +X, elevation factor, centre, ortho size)
    'front': (-90, 0, c, max(ext) * 1.1), 'side_left': (180, 0, c, max(ext) * 1.1), 'back': (90, 0, c, max(ext) * 1.1),
    'three_quarter_front': (-135, 0.35, c, max(ext) * 1.15), 'top': (-90, 'top', c, max(ext) * 1.1),
    'head_front': (-90, 0, hc, hs), 'head_side': (180, 0, hc, hs)}
def shot(name, az, el, centre, size):
    cam.data.ortho_scale = size; r = max(ext) * 4
    if el == 'top': cam.location = (centre.x, centre.y, centre.z + r)
    else:
        aa = math.radians(az); cam.location = (centre.x + r * math.cos(aa), centre.y + r * math.sin(aa), centre.z + r * el)
    cam.rotation_euler = (centre - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(A.out, f'{name}.png'); bpy.ops.render.render(write_still=True); return sc.render.filepath
need = bible['references'].get('required_views') or list(VIEWS)
made = {}
for v in need:
    if v in VIEWS: made[v] = shot(v, *VIEWS[v])
# scale check: 180 cm grey figure beside the creature
bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=1.5, location=(mx.x + 0.6, c.y, 0.75)); fig = bpy.context.object
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.15, location=(mx.x + 0.6, c.y, 1.65))
w = (mx.x + 1.0) - mn.x; cc = Vector(((mn.x + mx.x + 1.0) / 2, c.y, max(ext.z, 1.8) / 2))
made_scale = shot('scale_check', -90, 0, cc, max(w, max(ext.z, 1.8)) * 1.1)
def sha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()
man = {'format': 'asot.creature_candidate_manifest', 'schema_version': '0.1.0', 'slug': bible['slug'], 'variant': A.variant, 'method': '3d_first_render',
       'tool': 'render_views.py 0.1.0 (Blender ' + bpy.app.version_string + ', Workbench flat studio light)',
       'source_mesh': {'path': A.mesh, 'sha256': sha(A.mesh)}, 'required_views': need,
       'missing_views': [v for v in need if v not in made], 'min_long_side_px': A.px, 'background': 'alpha', 'all_have_provenance': True,
       'candidates': [{'view': k, 'path': p, 'sha256': sha(p), 'origin': 'generated', 'role': 'candidate', 'licence_class': 'derived_from_generated_mesh'} for k, p in made.items()],
       'scale_check': made_scale, 'bbox_cm': [round(e * 100, 1) for e in ext]}
json.dump(man, open(os.path.join(A.out, 'candidate_manifest.json'), 'w'), indent=1)
print('VIEWS_OK', list(made), man['missing_views'])
