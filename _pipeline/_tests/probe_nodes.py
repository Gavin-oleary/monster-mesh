import bpy
ng = bpy.data.node_groups.new('t','GeometryNodeTree')
for t in ['GeometryNodeDistributePointsOnFaces','GeometryNodePointsToVolume','GeometryNodeVolumeToMesh','GeometryNodePointsToSDFGrid','GeometryNodeGridToMesh','GeometryNodeMeshToSDFGrid','GeometryNodeSDFGridOffset']:
    try:
        n = ng.nodes.new(t); print('NODE', t, [i.name for i in n.inputs], [o.name for o in n.outputs], [p.identifier for p in n.bl_rna.properties if not p.is_readonly and p.identifier not in ('name','label','location','width','height','color','select','hide','mute','show_options','show_preview','show_texture','use_custom_color','parent','width_hidden','location_absolute','warning_propagation')])
    except Exception as e: print('NODE', t, 'ERR', e)
