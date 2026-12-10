"""Skeletal import of the pilot motion proofs into the STAGING project (never the live ASOT project).
ASOT_UE_ARGS="<jobs.json>|<report.json>" UnrealEditor-Cmd.exe <staging.uproject> -run=pythonscript -script=<this>
jobs.json: [{"slug","asset","glb","nanite":bool,"expect_cm":{"axis","value"},"head_bone","hits":{"attack_x": seconds}}]
Imports SKM_<Asset>.glb (mesh + skeleton + clips) to /Game/ASOT/Creatures/<Asset>/, then per asset:
 root motion on every clip except idle, a 'Hit' notify on each attack, Nanite on the skinned mesh where asked,
 engine checks: bounds/height error, forward (head bone ahead of root along +Y = UE mesh-asset forward), physics asset, clip list."""
import unreal, json, sys, os
args = sys.argv[1:] if len(sys.argv) > 1 else []
if len(args) < 2: args = os.environ.get('ASOT_UE_ARGS', '').split('|')
jobs = json.load(open(args[0], encoding='utf-8')); report_path = args[1]
tools = unreal.AssetToolsHelpers.get_asset_tools(); eal = unreal.EditorAssetLibrary; AL = unreal.AnimationLibrary
out = []
def head_offset(skm, bone):
    try:
        mod = unreal.SkeletonModifier(); mod.set_skeletal_mesh(skm)
        h = mod.get_bone_transform(bone, True).translation; r = mod.get_bone_transform('root', True).translation
        return [round(h.x - r.x, 2), round(h.y - r.y, 2), round(h.z - r.z, 2)]
    except Exception as e:
        return repr(e)
for j in jobs:
    dest = f"/Game/ASOT/Creatures/{j['asset']}"; rec = {'slug': j['slug'], 'asset': j['asset'], 'glb': j['glb'], 'dest': dest}
    try:
        t = unreal.AssetImportTask(); t.filename = j['glb']; t.destination_path = dest; t.automated = True; t.save = True; t.replace_existing = True
        tools.import_asset_tasks([t]); paths = list(t.imported_object_paths); rec['imported'] = paths
        objs = [eal.load_asset(p) for p in paths]
        skms = [o for o in objs if isinstance(o, unreal.SkeletalMesh)]; anims = [o for o in objs if isinstance(o, unreal.AnimSequence)]
        if not anims:   # Interchange may not list every sub-asset: search the import folder
            for p in eal.list_assets(dest, recursive=True):
                o = eal.load_asset(p)
                if isinstance(o, unreal.AnimSequence) and o not in anims: anims.append(o)
                if isinstance(o, unreal.SkeletalMesh) and o not in skms: skms.append(o)
        rec['skeletal_meshes'] = [m.get_path_name() for m in skms]; rec['clips'] = []
        for a in anims:
            nm = a.get_name(); cid = nm.split('_', 1)[1] if '_' in nm else nm
            for key in list(j.get('hits', {})):
                if nm.endswith(key): cid = key
            idle = cid == 'idle' or nm.endswith('idle')
            a.set_editor_property('enable_root_motion', not idle)
            try: a.set_editor_property('force_root_lock', False)
            except Exception: pass
            hit = None
            for key, sec in j.get('hits', {}).items():
                if nm.endswith(key):
                    try:
                        if 'Hit' not in [str(n) for n in AL.get_animation_notify_track_names(a)]: AL.add_animation_notify_track(a, 'Hit')
                        AL.add_animation_notify_event(a, 'Hit', sec, unreal.AnimNotify); hit = sec
                    except Exception as e: hit = repr(e)
            eal.save_loaded_asset(a)
            rec['clips'].append({'asset': a.get_path_name(), 'length_s': round(a.get_play_length(), 3), 'root_motion': not idle, 'hit_notify_s': hit})
        for m in skms:
            b = m.get_bounds().box_extent; ext = unreal.Vector(b.x * 2, b.y * 2, b.z * 2)
            rec['bounds_cm'] = [round(ext.x, 2), round(ext.y, 2), round(ext.z, 2)]
            want = j.get('expect_cm')
            if want:
                got = ext.z if want['axis'] == 'height' else max(ext.x, ext.y)
                rec['measured_cm'] = round(got, 2); rec['height_error_pct'] = round(100 * (got - want['value']) / want['value'], 2)
            try:
                ns = m.get_editor_property('nanite_settings'); ns.set_editor_property('enabled', bool(j.get('nanite'))); m.set_editor_property('nanite_settings', ns)
                rec['nanite_enabled'] = bool(m.get_editor_property('nanite_settings').enabled)
            except Exception as e:
                rec['nanite_enabled'] = None; rec['nanite_error'] = repr(e)
            rec['skeleton'] = m.skeleton.get_path_name() if m.skeleton else None
            pa = m.get_editor_property('physics_asset'); rec['physics_asset'] = pa.get_path_name() if pa else None
            ho = head_offset(m, j.get('head_bone', 'root')); rec['head_offset_from_root_cm'] = ho
            rec['forward_ok'] = (isinstance(ho, list) and ho[1] > abs(ho[0]))   # mesh asset faces +Y (Blueprint yaws -90 to +X)
            eal.save_loaded_asset(m)
        rec['ok'] = bool(skms) and bool(anims)
    except Exception as e:
        rec['ok'] = False; rec['error'] = repr(e)
    out.append(rec); unreal.log(f'ASOT_SKEL {json.dumps(rec)}')
json.dump({'project': unreal.Paths.get_project_file_path(), 'engine': unreal.SystemLibrary.get_engine_version(), 'results': out,
           'missing_assets': [r['slug'] for r in out if not r.get('ok')], 'external_references': []}, open(report_path, 'w', encoding='utf-8'), indent=1)
unreal.log('ASOT_SKEL_DONE ' + report_path)
