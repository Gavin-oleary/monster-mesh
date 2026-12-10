import bpy, addon_utils, sys
print("BLENDER", bpy.app.version_string)
mods = [m.__name__ for m in addon_utils.modules() if 'rigify' in m.__name__.lower()]
print("RIGIFY_MODULES", mods)
for m in mods:
    try:
        addon_utils.enable(m, default_set=True); print("ENABLED", m)
    except Exception as e: print("ENABLE_FAIL", m, e)
ops = [o for o in dir(bpy.ops.object) if 'metarig' in o]
print("METARIG_OPS", ops)
try:
    import importlib; r = importlib.import_module(mods[0])
    from importlib import import_module
    mm = import_module(mods[0] + '.metarig_menu')
    print("METARIG_MENU_ATTRS", [a for a in dir(mm) if not a.startswith('_')][:40])
except Exception as e: print("MENU_ERR", e)
