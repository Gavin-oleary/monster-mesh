"""unreal_stage for the pilot, STAGING project only (X:/UE_Projects/ASOT_YP_Rebuild), never the live ASOT project.
ASOT_UE_ARGS="<jobs.json>|<report_dir>" UnrealEditor-Cmd.exe <staging.uproject> -run=pythonscript -script=<this>
jobs: [{"slug","asset","fbx","textures":{"BC","N","ORM"},"nanite","render_path","expect_cm":{"axis","value"},"clips":[{"id","loop","root_motion","hit_s"}],
        "head_bone","clean":[folders to delete first]}]
Per creature under /Game/ASOT/Creatures/<Asset>/: SKM_, SK_, PHYS_, T_ (Textures/), MI_ (Materials/), AS_ (Animations/), ABP_, BP_.
Shared master material: /Game/ASOT/Creatures/_Shared/M_CreatureMaster (BaseColor, ORM = AO/Roughness/Metallic, Normal).
BP_<Asset>: Root scene at ground, Capsule (QueryOnly, no physics), SkeletalMesh yaw -90 (mesh asset faces +Y, actor faces +X), idle via single-node.
Writes <report_dir>/<slug>_import_report.json and <slug>_engine_check.json."""
import math, unreal, json, sys, os
args = sys.argv[1:] if len(sys.argv) > 1 else []
if len(args) < 2: args = os.environ.get('ASOT_UE_ARGS', '').split('|')
jobs = json.load(open(args[0], encoding='utf-8')); rdir = args[1]; os.makedirs(rdir, exist_ok=True)
tools = unreal.AssetToolsHelpers.get_asset_tools(); eal = unreal.EditorAssetLibrary; AL = unreal.AnimationLibrary; mel = unreal.MaterialEditingLibrary
SHARED = '/Game/ASOT/Creatures/_Shared'
def log(*a): unreal.log('ASOT_STAGE ' + ' '.join(str(x) for x in a))
def obj_path(p): return p.split('.')[0]
def master():
    path = f'{SHARED}/M_CreatureMaster'
    if eal.does_asset_exist(path): return eal.load_asset(path)
    m = tools.create_asset('M_CreatureMaster', SHARED, unreal.Material, unreal.MaterialFactoryNew())
    for prop in ('used_with_skeletal_mesh', 'used_with_nanite', 'used_with_morph_targets'):
        try: m.set_editor_property(prop, True)
        except Exception: pass
    def tex(name, x, y, sampler, default):
        e = mel.create_material_expression(m, unreal.MaterialExpressionTextureSampleParameter2D, x, y)
        e.set_editor_property('parameter_name', name); e.set_editor_property('sampler_type', sampler)
        e.set_editor_property('texture', unreal.load_asset(default)); return e
    bc = tex('BaseColor', -500, -200, unreal.MaterialSamplerType.SAMPLERTYPE_COLOR, '/Engine/EngineResources/DefaultTexture')
    orm = tex('ORM', -500, 100, unreal.MaterialSamplerType.SAMPLERTYPE_MASKS, '/Engine/EngineResources/WhiteSquareTexture')
    nrm = tex('Normal', -500, 400, unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL, '/Engine/EngineMaterials/DefaultNormal')
    MP = unreal.MaterialProperty
    mel.connect_material_property(bc, 'RGB', MP.MP_BASE_COLOR); mel.connect_material_property(orm, 'R', MP.MP_AMBIENT_OCCLUSION)
    mel.connect_material_property(orm, 'G', MP.MP_ROUGHNESS); mel.connect_material_property(orm, 'B', MP.MP_METALLIC)
    mel.connect_material_property(nrm, 'RGB', MP.MP_NORMAL); mel.recompile_material(m); eal.save_loaded_asset(m); return m
def import_file(src, dest, name=None):
    t = unreal.AssetImportTask(); t.filename = src; t.destination_path = dest; t.automated = True; t.save = True; t.replace_existing = True
    if name: t.destination_name = name
    tools.import_asset_tasks([t]); return list(t.imported_object_paths)
def move(asset, new_path):
    old = obj_path(asset.get_path_name())
    if old == new_path: return asset
    if eal.does_asset_exist(new_path): eal.delete_asset(new_path)
    eal.rename_asset(old, new_path); return eal.load_asset(new_path)
def add_comp(sds, bp, parent, cls, name):
    p = unreal.AddNewSubobjectParams(parent_handle=parent, new_class=cls, blueprint_context=bp)
    h, fail = sds.add_new_subobject(p)
    if fail and str(fail): raise RuntimeError(f'add {name}: {fail}')
    sds.rename_subobject(h, unreal.Text(name))
    return h, unreal.SubobjectDataBlueprintFunctionLibrary.get_object(unreal.SubobjectDataBlueprintFunctionLibrary.get_data(h), True) if False else unreal.SubobjectDataBlueprintFunctionLibrary.get_object(unreal.SubobjectDataBlueprintFunctionLibrary.get_data(h))
def hit_notify():   # concrete Blueprint notify (AnimNotify itself is abstract and is nulled on save)
    path = f'{SHARED}/AN_Hit'
    if not eal.does_asset_exist(path):
        f = unreal.BlueprintFactory(); f.set_editor_property('parent_class', unreal.AnimNotify)
        bp = tools.create_asset('AN_Hit', SHARED, unreal.Blueprint, f); unreal.BlueprintEditorLibrary.compile_blueprint(bp); eal.save_loaded_asset(bp)
    return eal.load_blueprint_class(path)
M = master(); HIT = hit_notify()
for j in jobs:
    A = j['asset']; dest = f"/Game/ASOT/Creatures/{A}"; imp = {'slug': j['slug'], 'asset': A, 'dest': dest, 'assets': {}, 'notes': []}
    eng = {'slug': j['slug'], 'asset': A}
    try:
        for f in j.get('clean', []):
            if eal.does_directory_exist(f): eal.delete_directory(f); imp['notes'].append(f'removed earlier test import {f}')
        # textures + material instance
        texs = {}
        for key, src in j['textures'].items():
            paths = import_file(src, f'{dest}/Textures', f'T_{A}_{key}'); tx = eal.load_asset(f'{dest}/Textures/T_{A}_{key}')
            if key in ('N', 'ORM'): tx.set_editor_property('srgb', False)
            if key == 'N': tx.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_NORMALMAP)
            if key == 'ORM': tx.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_MASKS)
            eal.save_loaded_asset(tx); texs[key] = tx
        mi_path = f'{dest}/Materials/MI_{A}'
        mi = eal.load_asset(mi_path) if eal.does_asset_exist(mi_path) else tools.create_asset(f'MI_{A}', f'{dest}/Materials', unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
        mel.set_material_instance_parent(mi, M)
        for key, pname in (('BC', 'BaseColor'), ('ORM', 'ORM'), ('N', 'Normal')): mel.set_material_instance_texture_parameter_value(mi, pname, texs[key])
        eal.save_loaded_asset(mi)
        # FBX import to a temp folder, then move to the naming standard
        tmp = f'{dest}/_fbx_import'
        if eal.does_directory_exist(tmp): eal.delete_directory(tmp)
        paths = import_file(j['fbx'], tmp); objs = [eal.load_asset(p) for p in paths]
        for p in eal.list_assets(tmp, recursive=True):
            o = eal.load_asset(p)
            if o not in objs: objs.append(o)
        skm = next(o for o in objs if isinstance(o, unreal.SkeletalMesh))
        skm = move(skm, f'{dest}/SKM_{A}')
        sk = move(skm.skeleton, f'{dest}/SK_{A}')
        pa = skm.get_editor_property('physics_asset')
        if not pa:   # few-bone rigs (flameskull): the importer saves a physics asset but does not assign it
            pa = next((o for o in objs if isinstance(o, unreal.PhysicsAsset)), None)
            if pa: skm.set_editor_property('physics_asset', pa)
        if pa: pa = move(pa, f'{dest}/PHYS_{A}')
        anims = {}
        for o in [x for x in objs if isinstance(x, unreal.AnimSequence)]:
            try: nm = o.get_name()
            except Exception: continue
            cid = next((c['id'] for c in sorted(j['clips'], key=lambda c: -len(c['id'])) if nm.endswith(c['id'])), None)
            if cid: anims[cid] = move(o, f'{dest}/Animations/AS_{A}_{cid}')
        mats = skm.get_editor_property('materials')   # rebuild the slots: editing the returned structs does not stick
        new_mats = []
        for sm in mats:
            nm_ = unreal.SkeletalMaterial(); nm_.set_editor_property('material_interface', mi)
            nm_.set_editor_property('material_slot_name', sm.get_editor_property('material_slot_name')); new_mats.append(nm_)
        skm.set_editor_property('materials', new_mats)
        imp['material_slots'] = [m.material_interface.get_path_name() if m.material_interface else None for m in skm.get_editor_property('materials')]
        try:   # a re-import keeps the previous Nanite setting: switch it off to measure the true mesh bounds
            ns0 = skm.get_editor_property('nanite_settings')
            if ns0.enabled: ns0.set_editor_property('enabled', False); skm.set_editor_property('nanite_settings', ns0)
        except Exception: pass
        b0 = skm.get_bounds().box_extent; ext = unreal.Vector(b0.x * 2, b0.y * 2, b0.z * 2)   # measure BEFORE Nanite: the Nanite build pads render bounds
        try:
            ns = skm.get_editor_property('nanite_settings'); ns.set_editor_property('enabled', bool(j.get('nanite'))); skm.set_editor_property('nanite_settings', ns)
        except Exception as e: imp['notes'].append(f'nanite setting failed: {e!r}')
        eal.save_loaded_asset(skm)
        clip_rep = []
        for c in j['clips']:
            a = anims.get(c['id'])
            if not a: clip_rep.append({'id': c['id'], 'missing': True}); continue
            a.set_editor_property('enable_root_motion', c['id'] != 'idle')
            hit = None
            if c.get('hit_s') is not None:
                if 'Hit' not in [str(n) for n in AL.get_animation_notify_track_names(a)]: AL.add_animation_notify_track(a, 'Hit')
                AL.add_animation_notify_event(a, 'Hit', c['hit_s'], HIT); hit = c['hit_s']
            eal.save_loaded_asset(a); clip_rep.append({'id': c['id'], 'asset': obj_path(a.get_path_name()), 'length_s': round(a.get_play_length(), 3),
                                                       'root_motion': c['id'] != 'idle', 'hit_notify_s': hit})
        if eal.does_directory_exist(tmp): eal.delete_directory(tmp)   # leftover Interchange materials/textures from the FBX
        # ABP (empty graph; ASOT drives clips through montages) and BP actor
        abp_path = f'{dest}/ABP_{A}'
        if not eal.does_asset_exist(abp_path):
            f = unreal.AnimBlueprintFactory(); f.set_editor_property('target_skeleton', sk); f.set_editor_property('parent_class', unreal.AnimInstance)
            tools.create_asset(f'ABP_{A}', dest, unreal.AnimBlueprint, f)
        bp_path = f'{dest}/BP_{A}'
        if eal.does_asset_exist(bp_path): eal.delete_asset(bp_path)
        bf = unreal.BlueprintFactory(); bf.set_editor_property('parent_class', unreal.Actor)
        bp = tools.create_asset(f'BP_{A}', dest, unreal.Blueprint, bf)
        sds = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); root_h = sds.k2_gather_subobject_data_for_blueprint(bp)[0]
        b1 = skm.get_bounds().box_extent; render_ext = [round(b1.x * 2, 2), round(b1.y * 2, 2), round(b1.z * 2, 2)]
        half_h = max(ext.z / 2, 20.0); radius = max(20.0, min(min(ext.x, ext.y) / 2, half_h))
        cap_h, cap = add_comp(sds, bp, root_h, unreal.CapsuleComponent, 'Body')
        cap.set_editor_property('capsule_half_height', half_h); cap.set_editor_property('capsule_radius', radius)
        cap.set_editor_property('relative_location', unreal.Vector(0, 0, half_h))
        cap.set_collision_profile_name('Pawn'); cap.set_collision_enabled(unreal.CollisionEnabled.QUERY_ONLY)   # profile first: it would reset QueryOnly
        # Long bodies (quadrupeds, serpents): one upright capsule under-covers the length, so add capsules along actor +X.
        # Mesh faces +Y and the mesh component is yawed -90, so mesh Y becomes actor X and mesh X becomes actor -Y.
        bo = skm.get_bounds().origin; length, width = ext.y, ext.x
        extra = []
        if length > 2.5 * radius:
            n = max(2, math.ceil(length / (2 * radius)))
            x0 = bo.y - length / 2 + radius; x1 = bo.y + length / 2 - radius
            for i in range(n):
                cx = x0 + (x1 - x0) * i / (n - 1)
                if abs(cx) < radius * 0.5: continue          # the main Body capsule already covers the centre
                eh, ec = add_comp(sds, bp, root_h, unreal.CapsuleComponent, f'Body_{i}')
                ec.set_editor_property('capsule_half_height', half_h); ec.set_editor_property('capsule_radius', radius)
                ec.set_editor_property('relative_location', unreal.Vector(cx, -bo.x, half_h))
                ec.set_collision_profile_name('Pawn'); ec.set_collision_enabled(unreal.CollisionEnabled.QUERY_ONLY)
                extra.append({'name': f'Body_{i}', 'x_cm': round(cx, 1), 'y_cm': round(-bo.x, 1)})
        mesh_h, mc = add_comp(sds, bp, root_h, unreal.SkeletalMeshComponent, 'Mesh')
        try: mc.set_editor_property('skeletal_mesh_asset', skm)
        except Exception: mc.set_editor_property('skeletal_mesh', skm)
        mc.set_editor_property('relative_rotation', unreal.Rotator(roll=0, pitch=0, yaw=j.get('mesh_yaw', -90)))
        mc.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        if anims.get('idle'):
            mc.set_editor_property('animation_mode', unreal.AnimationMode.ANIMATION_SINGLE_NODE)
            d = mc.get_editor_property('animation_data'); d.set_editor_property('anim_to_play', anims['idle']); d.set_editor_property('saved_looping', True)
            mc.set_editor_property('animation_data', d)
        unreal.BlueprintEditorLibrary.compile_blueprint(bp); eal.save_loaded_asset(bp)
        # ---- reports ----
        need = {'SKM': f'{dest}/SKM_{A}', 'SK': f'{dest}/SK_{A}', 'PHYS': f'{dest}/PHYS_{A}', 'ABP': f'{dest}/ABP_{A}', 'BP': f'{dest}/BP_{A}',
                'MI': mi_path, 'T_BC': f'{dest}/Textures/T_{A}_BC', 'T_N': f'{dest}/Textures/T_{A}_N', 'T_ORM': f'{dest}/Textures/T_{A}_ORM'}
        imp['assets'] = need; imp['missing_assets'] = [k for k, p in need.items() if not eal.does_asset_exist(p)] + [c['id'] for c in clip_rep if c.get('missing')]
        ar = unreal.AssetRegistryHelpers.get_asset_registry(); ext_refs = set()
        opts = unreal.AssetRegistryDependencyOptions(include_soft_package_references=True, include_hard_package_references=True, include_searchable_names=False,
                                                     include_soft_management_references=False, include_hard_management_references=False)
        for p in list(need.values()) + [c['asset'] for c in clip_rep if c.get('asset')]:
            for d in (ar.get_dependencies(unreal.Name(p), opts) or []):
                d = str(d)
                if d.startswith('/Game/') and not (d.startswith(dest + '/') or d.startswith(SHARED + '/')): ext_refs.add(d)
        imp['external_references'] = sorted(ext_refs); imp['clips'] = clip_rep
        mod = None; ho = None
        try:
            mod = unreal.SkeletonModifier(); mod.set_skeletal_mesh(skm)
            h = mod.get_bone_transform(j['head_bone'], True).translation; r = mod.get_bone_transform('root', True).translation
            ho = [round(h.x - r.x, 2), round(h.y - r.y, 2), round(h.z - r.z, 2)]
        except Exception as e: ho = repr(e)
        want = j['expect_cm']; got = ext.z if want['axis'] == 'height' else max(ext.x, ext.y)
        nanite_on = bool(skm.get_editor_property('nanite_settings').enabled)
        eng.update({'bounds_cm': [round(ext.x, 2), round(ext.y, 2), round(ext.z, 2)], 'render_bounds_after_nanite_cm': render_ext, 'expect_cm': want, 'measured_cm': round(got, 2),
                    'height_error_pct': round(100 * (got - want['value']) / want['value'], 2),
                    'query_collision': True, 'simulate_physics': False, 'capsule': {'radius': round(radius, 1), 'half_height': round(half_h, 1), 'extra_capsules': extra, 'collision': 'QueryOnly, Pawn profile'},
                    'mesh_yaw_deg': j.get('mesh_yaw', -90), 'head_offset_in_mesh_cm': ho,
                    'forward_ok': None, 'forward_note': 'set by ue_lineup.py from the spawned actor (head bone ahead of the actor along +X)',
                    'render_path': j.get('render_path'), 'nanite_ok': nanite_on if j.get('render_path') == 'nanite_skinned' else None,
                    'physics_asset': bool(pa), 'crowd_gpu_ms': None, 'crowd_note': 'PD-01 crowd test not run yet (needs a rendering editor session)'})
        imp['ok'] = not imp['missing_assets'] and not imp['external_references']
    except Exception as e:
        import traceback; imp['ok'] = False; imp['error'] = traceback.format_exc()
    json.dump(imp, open(os.path.join(rdir, f"{j['slug']}_import_report.json"), 'w'), indent=1)
    json.dump(eng, open(os.path.join(rdir, f"{j['slug']}_engine_check.json"), 'w'), indent=1)
    log(json.dumps({'slug': j['slug'], 'ok': imp.get('ok'), 'missing': imp.get('missing_assets'), 'ext': imp.get('external_references'), 'err': (imp.get('error') or '')[-400:]}))
log('DONE')
