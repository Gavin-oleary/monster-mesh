"""Render one clip frame from top / side / front. blender -b BLEND --python probe_pose_views.py -- ACTION_SUFFIX FRAME OUT_PREFIX"""
import bpy, sys, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; suf, fr, outp = a[0], int(a[1]), a[2]
sc = bpy.context.scene; arm = next(o for o in sc.objects if o.type == 'ARMATURE')
mesh = next(o for o in sc.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers))
act = next(x for x in bpy.data.actions if x.name.endswith(suf)); arm.animation_data.action = act
for tr in arm.animation_data.nla_tracks: tr.mute = True
sc.frame_set(fr)
dg = bpy.context.evaluated_depsgraph_get(); me = mesh.evaluated_get(dg).to_mesh(); P = [mesh.matrix_world @ v.co for v in me.vertices]
lo = Vector([min(p[i] for p in P) for i in range(3)]); hi = Vector([max(p[i] for p in P) for i in range(3)]); c = (lo + hi) / 2; s = max(hi - lo) * 1.2
sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.color_type = 'TEXTURE'; sc.render.resolution_x = sc.render.resolution_y = 600
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = s
for nm, d in (('top', Vector((0, 0, 1))), ('side', Vector((1, 0, 0))), ('front', Vector((0, -1, 0)))):
    cam.location = c + d * s * 2; cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = f'{outp}_{nm}.png'; bpy.ops.render.render(write_still=True)
print('VIEWS_DONE')
