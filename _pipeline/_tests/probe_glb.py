import bpy, sys
p = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=p)
for o in bpy.context.scene.objects:
    print('OBJ', o.type, o.name, o.parent.name if o.parent else None, tuple(round(x, 3) for x in o.matrix_world.to_euler()), len(o.data.polygons) if o.type == 'MESH' else '',
          [a.name for a in o.data.color_attributes] if o.type == 'MESH' else '', [m.name for m in o.data.materials] if o.type == 'MESH' else '')
for m in bpy.data.materials:
    print('MAT', m.name, [(n.type, n.name) for n in m.node_tree.nodes] if m.node_tree else None)
    if m.node_tree:
        for l in m.node_tree.links: print('  LINK', l.from_node.name, l.from_socket.name, '->', l.to_node.name, l.to_socket.name)
