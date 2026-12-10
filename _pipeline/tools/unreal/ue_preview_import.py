"""Preview import of approved pilot meshes into the STAGING project (never the live ASOT project).
UnrealEditor-Cmd.exe X:/UE_Projects/ASOT_YP_Rebuild/ASOT_YP_Rebuild.uproject -run=pythonscript -script="<this> <jobs.json> <report.json>"
jobs.json: [{"slug","asset","glb","skeletal":bool,"nanite":bool,"expect_cm":{"axis":"height|length","value":274}}]
Imports to /Game/ASOT/Creatures/<Asset>/Preview/, sets Nanite, saves, writes report (bounds in cm, tris, nanite, materials)."""
import unreal, json, sys, os
args = sys.argv[1:] if len(sys.argv) > 1 else []
if len(args) < 2:
    raw = os.environ.get('ASOT_UE_ARGS', ''); args = raw.split('|')
jobs = json.load(open(args[0], encoding='utf-8')); report_path = args[1]
tools = unreal.AssetToolsHelpers.get_asset_tools(); eal = unreal.EditorAssetLibrary
out = []
for j in jobs:
    dest = f"/Game/ASOT/Creatures/{j['asset']}/Preview"; rec = {'slug': j['slug'], 'asset': j['asset'], 'glb': j['glb'], 'dest': dest}
    try:
        t = unreal.AssetImportTask(); t.filename = j['glb']; t.destination_path = dest; t.automated = True; t.save = True; t.replace_existing = True
        tools.import_asset_tasks([t]); paths = list(t.imported_object_paths); rec['imported'] = paths
        meshes = [eal.load_asset(p) for p in paths]; meshes = [m for m in meshes if isinstance(m, (unreal.StaticMesh, unreal.SkeletalMesh))]
        rec['mesh_assets'] = [m.get_path_name() for m in meshes]
        for m in meshes:
            if isinstance(m, unreal.StaticMesh):
                ns = m.get_editor_property('nanite_settings'); ns.set_editor_property('enabled', bool(j.get('nanite')))
                m.set_editor_property('nanite_settings', ns)
                b = m.get_bounding_box(); ext = b.max - b.min
                rec.update({'type': 'StaticMesh', 'nanite_enabled': bool(m.get_editor_property('nanite_settings').enabled),
                            'materials': len(m.static_materials)})
            else:
                b = m.get_bounds().box_extent; ext = unreal.Vector(b.x * 2, b.y * 2, b.z * 2)
                rec.update({'type': 'SkeletalMesh', 'skeleton': m.skeleton.get_path_name() if m.skeleton else None, 'materials': len(m.materials)})
            rec['bounds_cm'] = [round(ext.x, 2), round(ext.y, 2), round(ext.z, 2)]
            want = j.get('expect_cm')
            if want:
                got = ext.z if want['axis'] == 'height' else max(ext.x, ext.y)
                rec['measured_cm'] = round(got, 2); rec['height_error_pct'] = round(100 * (got - want['value']) / want['value'], 2)
            eal.save_loaded_asset(m)
        rec['ok'] = bool(meshes)
    except Exception as e:
        rec['ok'] = False; rec['error'] = repr(e)
    out.append(rec); unreal.log(f'ASOT_PREVIEW {json.dumps(rec)}')
json.dump({'project': unreal.Paths.get_project_file_path(), 'engine': unreal.SystemLibrary.get_engine_version(), 'results': out,
           'missing_assets': [r['slug'] for r in out if not r.get('ok')]}, open(report_path, 'w', encoding='utf-8'), indent=1)
unreal.log('ASOT_PREVIEW_DONE ' + report_path)
