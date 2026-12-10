import bpy, addon_utils
addon_utils.enable('rigify', default_set=True)
for name in ["horse", "bird", "wolf"]:
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('rigify', default_set=True)
    getattr(bpy.ops.object, f"armature_{name}_metarig_add")(); a = bpy.context.active_object
    print("##", name, len(a.data.bones))
    for b in a.data.bones:
        if name == "wolf" and any(k in b.name for k in ("lip", "lid", "brow", "cheek", "nose", "ear", "tongue", "teeth", "chin", "jaw", "forehead", "temple", "eye")): continue
        h, t = b.head_local, b.tail_local
        print(f"{b.name:22s} p={b.parent.name if b.parent else '-':18s} h=({h.x:.3f},{h.y:.3f},{h.z:.3f}) t=({t.x:.3f},{t.y:.3f},{t.z:.3f})")
