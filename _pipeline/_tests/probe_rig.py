import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=a[0])
for o in bpy.context.scene.objects: print('OBJ', o.type, o.name, o.parent.name if o.parent else None, tuple(round(x,3) for x in o.matrix_world.to_translation()), tuple(round(x,3) for x in o.matrix_world.to_euler()), tuple(round(x,3) for x in o.matrix_world.to_scale()))
arm = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE')
for b in arm.data.bones: print('BONE', b.name, b.parent.name if b.parent else None, tuple(round(x,3) for x in (arm.matrix_world @ b.head_local)), tuple(round(x,3) for x in (arm.matrix_world @ b.tail_local)))
me = next(o for o in bpy.context.scene.objects if o.type == 'MESH')
mi = max(len([g for g in v.groups if g.weight > 1e-4]) for v in me.data.vertices); print('MESH', len(me.data.vertices), 'groups', len(me.vertex_groups), 'max_infl', mi, 'anims', [x.name for x in bpy.data.actions])
