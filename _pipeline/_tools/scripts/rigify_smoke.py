"""Headless Rigify smoke test: build animal metarigs, generate rigs, export FBX, report bone counts.
blender -b --factory-startup --python rigify_smoke.py -- <out_dir> [glb_to_check ...]"""
import bpy, addon_utils, sys, os, json, time
argv = sys.argv[sys.argv.index('--') + 1:]
out_dir = argv[0]; glbs = argv[1:]
addon_utils.enable('rigify', default_set=True)
report = {"blender": bpy.app.version_string, "rigs": {}, "glb_import": {}}
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('rigify', default_set=True)
for name in ["horse", "wolf", "bird", "basic_quadruped"]:
    reset(); t = time.time(); entry = {}
    try:
        getattr(bpy.ops.object, f"armature_{name}_metarig_add")()
        meta = bpy.context.active_object; meta.name = f"META_{name}"
        entry["metarig_bones"] = len(meta.data.bones)
        bpy.ops.object.mode_set(mode='OBJECT')
        bpy.ops.pose.rigify_generate()
        rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE' and o is not meta)
        entry["rig_name"] = rig.name
        entry["rig_bones_total"] = len(rig.data.bones)
        entry["rig_deform_bones"] = sum(b.use_deform for b in rig.data.bones)
        # export metarig + generated rig (deform-only export is what game engines want)
        for obj, tag, deform_only in [(meta, "metarig", False), (rig, "rig_deform", True)]:
            bpy.ops.object.select_all(action='DESELECT'); obj.hide_set(False); obj.select_set(True)
            bpy.context.view_layer.objects.active = obj
            p = os.path.join(out_dir, f"{name}_{tag}.fbx")
            bpy.ops.export_scene.fbx(filepath=p, use_selection=True, object_types={'ARMATURE'},
                                     use_armature_deform_only=deform_only, add_leaf_bones=False, bake_anim=False)
            entry[f"{tag}_fbx_bytes"] = os.path.getsize(p)
        entry["seconds"] = round(time.time() - t, 2); entry["ok"] = True
    except Exception as e:
        entry["ok"] = False; entry["error"] = repr(e)
    report["rigs"][name] = entry
for g in glbs:
    reset()
    try:
        bpy.ops.import_scene.gltf(filepath=g)
        meshes = [o for o in bpy.context.scene.objects if o.type == 'MESH']
        tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in meshes)
        imgs = [i.name for i in bpy.data.images if i.size[0] > 0]
        uv = all(len(o.data.uv_layers) > 0 for o in meshes)
        report["glb_import"][os.path.basename(g)] = {"ok": True, "meshes": len(meshes), "tris": tris, "has_uv": uv, "images_loaded": imgs}
    except Exception as e:
        report["glb_import"][os.path.basename(g)] = {"ok": False, "error": repr(e)}
with open(os.path.join(out_dir, "rigify_report.json"), "w") as f: json.dump(report, f, indent=2)
print("REPORT", json.dumps(report))
