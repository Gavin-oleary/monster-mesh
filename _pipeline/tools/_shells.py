import bpy, bmesh, sys
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:]
for path in argv:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)
    for o in [o for o in bpy.context.scene.objects if o.type == 'MESH']:
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.faces.ensure_lookup_table()
        seen = set(); shells = []
        for f in bm.faces:
            if f.index in seen: continue
            stack = [f]; seen.add(f.index); fs = []
            while stack:
                g = stack.pop(); fs.append(g)
                for e in g.edges:
                    for h in e.link_faces:
                        if h.index not in seen: seen.add(h.index); stack.append(h)
            vs = [v.co for g in fs for v in g.verts]
            mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
            mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
            shells.append((len(fs), [round(x, 2) for x in mn], [round(x, 2) for x in mx]))
        shells.sort(reverse=True)
        print('SHELLS', path.split('\\')[-1], o.name, shells[:4])
