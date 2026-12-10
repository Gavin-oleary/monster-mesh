import unreal
mel = unreal.MaterialEditingLibrary; eal = unreal.EditorAssetLibrary
for A in ('Troll', 'GuardDrake'):
    mi = eal.load_asset(f'/Game/ASOT/Creatures/{A}/Materials/MI_{A}')
    skm = eal.load_asset(f'/Game/ASOT/Creatures/{A}/SKM_{A}')
    vals = {p: (mel.get_material_instance_texture_parameter_value(mi, p).get_path_name() if mel.get_material_instance_texture_parameter_value(mi, p) else None) for p in ('BaseColor', 'ORM', 'Normal')}
    mats = [m.material_interface.get_path_name() if m.material_interface else None for m in skm.materials]
    tx = eal.load_asset(f'/Game/ASOT/Creatures/{A}/Textures/T_{A}_BC')
    unreal.log('ASOT_PROBE ' + str({'A': A, 'mi_params': vals, 'parent': mi.parent.get_path_name() if mi.parent else None, 'skm_mats': mats,
                                    'tex_size': [tx.blueprint_get_size_x(), tx.blueprint_get_size_y()], 'srgb': tx.srgb}))
