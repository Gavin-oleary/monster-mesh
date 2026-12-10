"""Export stage: approved motion-proof .blend -> Unreal FBX package + dependency manifest + FBX round-trip report.
blender -b --factory-startup --python export_package.py -- --manifest clip_manifest.json --out 09_exports/packages/<var>/vNNN --asset Troll
FBX: cm via unit scale, Blender -Y forward (UE mesh asset faces +Y), no leaf bones, one take per clip (actions renamed AS_<Asset>_<clip>)."""
import bpy, sys, os, json, hashlib, argparse
a = sys.argv[sys.argv.index('--') + 1:]; ap = argparse.ArgumentParser()
for k in ('manifest', 'out', 'asset'): ap.add_argument('--' + k, required=True)
A = ap.parse_args(a); os.makedirs(A.out, exist_ok=False)
man = json.load(open(A.manifest, encoding='utf-8'))
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
bpy.ops.wm.open_mainfile(filepath=man['blend'])
sc = bpy.context.scene; sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 1.0
arm = next(o for o in sc.objects if o.type == 'ARMATURE')
mesh = next(o for o in sc.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers))
for o in [o for o in sc.objects if o not in (arm, mesh)]: bpy.data.objects.remove(o)
arm.name = 'Armature'   # UE drops an FBX armature node named 'Armature', so 'root' stays the skeleton root
src = {'bones': len(arm.data.bones), 'vertices': len(mesh.data.vertices), 'triangles': sum(len(p.vertices) - 2 for p in mesh.data.polygons)}
clips = []
if arm.animation_data:
    for tr in list(arm.animation_data.nla_tracks): arm.animation_data.nla_tracks.remove(tr)
    arm.animation_data.action = None
for c in man['clips']:
    act = bpy.data.actions.get(c['action'])
    if act: act.name = f"AS_{A.asset}_{c['id']}"; clips.append({'id': c['id'], 'take': act.name, 'frames': c['frames'], 'loop': c['loop'],
                                                               'root_motion': c['root_motion'], 'notifies': c.get('notifies', [])})
for act in [x for x in bpy.data.actions if not x.name.startswith('AS_')]: bpy.data.actions.remove(act)
tex_dir = os.path.join(A.out, 'textures'); os.makedirs(tex_dir)
textures = []
for img in bpy.data.images:
    if img.type != 'IMAGE' or not (img.packed_file or img.filepath): continue
    nm = bpy.path.clean_name(img.name).rsplit('.', 1)[0]
    p = os.path.join(tex_dir, nm + '.png'); img.filepath_raw = p; img.file_format = 'PNG'; img.save()
    textures.append({'name': nm, 'path': p, 'sha256': sha(p)})
fbx = os.path.join(A.out, f'SKM_{A.asset}.fbx')
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); mesh.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.export_scene.fbx(filepath=fbx, use_selection=True, object_types={'ARMATURE', 'MESH'}, apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS',
                         add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X', mesh_smooth_type='FACE', use_tspace=True,
                         bake_anim=True, bake_anim_use_all_actions=True, bake_anim_use_nla_strips=False, bake_anim_force_startend_keying=True,
                         bake_anim_simplify_factor=0.0, path_mode='STRIP', embed_textures=False)
# ---- round trip --------------------------------------------------------------------------------------------------------
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=fbx, use_anim=True, automatic_bone_orientation=False)
ra = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE'); rm = next(o for o in bpy.context.scene.objects if o.type == 'MESH')
rt = {'bones': len(ra.data.bones), 'vertices': len(rm.data.vertices), 'triangles': sum(len(p.vertices) - 2 for p in rm.data.polygons)}
takes = sorted(x.name for x in bpy.data.actions)
dims = [round(v, 4) for v in rm.dimensions]
round_trip = {'format': 'asot.creature_roundtrip_report', 'schema_version': '0.1.0', 'fbx': fbx, 'source': src, 'reimport': rt,
              'bone_count_match': src['bones'] == rt['bones'], 'vertex_count_match': src['vertices'] == rt['vertices'],
              'triangle_count_match': src['triangles'] == rt['triangles'], 'takes_found': len(takes), 'takes_expected': len(clips), 'reimport_dimensions_m': dims}
json.dump(round_trip, open(os.path.join(A.out, 'roundtrip_report.json'), 'w'), indent=1)
deps = {'format': 'asot.creature_dependency_manifest', 'schema_version': '0.1.0', 'asset': A.asset,
        'files': [{'role': 'skeletal_mesh_fbx', 'path': fbx, 'sha256': sha(fbx)}] + [dict(role='texture', **t) for t in textures],
        'clips': [dict(c, sha256=sha(fbx), container='SKM fbx take') for c in clips],
        'sources': {'clip_manifest': {'path': A.manifest, 'sha256': sha(A.manifest)}, 'blend': {'path': man['blend'], 'sha256': sha(man['blend'])},
                    'glb': man.get('glb')}}
deps['all_hashed'] = all(f.get('sha256') for f in deps['files']) and all(c.get('sha256') for c in deps['clips']) and len(textures) > 0
json.dump(deps, open(os.path.join(A.out, 'dependency_manifest.json'), 'w'), indent=1)
print('EXPORT_OK', json.dumps({'fbx_mb': round(os.path.getsize(fbx) / 1e6, 1), 'textures': len(textures), 'clips': len(clips), 'src': src, 'rt': rt,
                               'takes': takes, 'all_hashed': deps['all_hashed']}))
