"""List skeletons and animation clips in FBX/GLB files (read-only import, nothing saved).

blender -b --factory-startup --python list_anim_assets.py -- <root_dir> <out.json>

For every .fbx/.glb/.gltf under root_dir (skipping OBJ folders): armature names, bone count, a bone-name sample,
body-plan keyword hits, and every action with its frame range.
"""
import bpy, sys, os, json, re

root, out = sys.argv[sys.argv.index('--') + 1:][:2]
KW = ['wing', 'leg', 'arm', 'tail', 'fin', 'jaw', 'head', 'neck', 'spine', 'tentacle', 'foot', 'hand']
res = []
for dp, _, fs in os.walk(root):
    for f in sorted(fs):
        if not f.lower().endswith(('.fbx', '.glb', '.gltf')):
            continue
        p = os.path.join(dp, f)
        bpy.ops.wm.read_factory_settings(use_empty=True)
        try:
            if f.lower().endswith('.fbx'):
                bpy.ops.import_scene.fbx(filepath=p)
            else:
                bpy.ops.import_scene.gltf(filepath=p)
        except Exception as e:  # noqa: BLE001 - record and continue
            res.append({'file': os.path.relpath(p, root), 'error': str(e)[:200]}); continue
        arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
        bones = [b.name for a in arms for b in a.data.bones]
        low = ' '.join(bones).lower()
        acts = [{'name': a.name, 'frames': [int(a.frame_range[0]), int(a.frame_range[1])]} for a in bpy.data.actions]
        res.append({'file': os.path.relpath(p, root), 'armatures': [a.name for a in arms], 'bones': len(bones),
                    'bone_sample': bones[:12], 'keywords': {k: len(re.findall(k, low)) for k in KW if k in low},
                    'actions': acts})
        print('ASSET', res[-1]['file'], len(bones), 'bones', len(acts), 'actions')
json.dump(res, open(out, 'w'), indent=1)
