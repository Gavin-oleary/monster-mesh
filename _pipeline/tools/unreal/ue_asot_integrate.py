"""Runs in a rendering editor on a SIDE COPY of ASOT_Unreal (same binaries, config and class names) so the live project's
build files are never locked. Builds /Game/ASOT/Tests/Creatures/{DA_CreatureTestCatalog, L_CreatureTest} using ASOT's own
UASOTAssemblyCatalog class, places the five creature BPs from a layout (asot.visual-layout v3), and runs checks that mirror
ASOT's C++: catalog resolution (AASOTAuthoringWorld::ParseLayoutJson) and body collision / placement occupancy
(ASOTHostCreatureBody: query collision, registered, not simulating, aggregate shape, non-zero scale, blocked vs clear destination).
Env ASOT_UE_ARGS = '<layout.json>|<out dir>'."""
import unreal, json, os, math
layout_path, out = os.environ['ASOT_UE_ARGS'].split('|')
os.makedirs(out, exist_ok=True)
layout = json.load(open(layout_path, encoding='utf-8'))
cat_meta = json.load(open(os.path.join(os.path.dirname(layout_path), 'catalog_entries.json'), encoding='utf-8'))
eal, at = unreal.EditorAssetLibrary, unreal.AssetToolsHelpers.get_asset_tools()
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
TEST = '/Game/ASOT/Tests/Creatures'
rep = {'catalog': None, 'layout': layout_path, 'checks': {}, 'errors': []}
def log(*a): unreal.log('ASOT_INTEGRATE ' + ' '.join(str(x) for x in a))
# 1. catalog (UASOTAssemblyCatalog data asset)
cat_path = f'{TEST}/DA_CreatureTestCatalog'
if eal.does_asset_exist(cat_path): cat = eal.load_asset(cat_path)
else:
    fac = unreal.DataAssetFactory(); fac.set_editor_property('data_asset_class', unreal.ASOTAssemblyCatalog)
    cat = at.create_asset('DA_CreatureTestCatalog', TEST, unreal.ASOTAssemblyCatalog, fac)
entries = []
for e in cat_meta:
    cls = unreal.EditorAssetLibrary.load_blueprint_class(e['bp'])
    ent = unreal.ASOTAssemblyEntry(); ent.set_editor_property('display_name', e['display_name']); ent.set_editor_property('source_key', e['asset_key'])
    ent.set_editor_property('actor_class', cls); entries.append(ent)
cat.set_editor_property('entries', entries); eal.save_loaded_asset(cat)
rep['catalog'] = cat_path
# 2. resolution check mirroring ParseLayoutJson
keys = [e.get_editor_property('source_key') for e in cat.get_editor_property('entries')]
lookup = {}
for i, k in enumerate(keys):
    if not k or k in lookup: rep['errors'].append('Catalog source keys are missing or duplicated.')
    lookup[k] = i
classes = {}
for p in layout['placements']:
    i = lookup.get(p['asset_key'])
    if i is None: rep['errors'].append(f"Missing catalog asset {p['asset_key']}"); continue
    soft = cat.get_editor_property('entries')[i].get_editor_property('actor_class')
    cls = soft if isinstance(soft, unreal.Class) else unreal.load_class(None, str(soft))
    ok = cls is not None and unreal.MathLibrary.class_is_child_of(cls, unreal.Actor)
    if not ok: rep['errors'].append(f"Unavailable assembly {p['asset_key']}")
    classes[p['asset_key']] = cls
# 3. test level
lvl = f'{TEST}/L_CreatureTest'
if eal.does_asset_exist(lvl):
    les.load_level(lvl)
    for x in eas.get_all_level_actors():
        if not isinstance(x, (unreal.WorldSettings,)): eas.destroy_actor(x)
else: les.new_level(lvl)
def spawn(c, loc, rot=unreal.Rotator(0, 0, 0)):
    return eas.spawn_actor_from_object(c, loc, rot) if isinstance(c, unreal.Object) and not isinstance(c, unreal.Class) else eas.spawn_actor_from_class(c, loc, rot)
floor = spawn(eal.load_asset('/Engine/BasicShapes/Plane'), unreal.Vector(0, 0, 0)); floor.set_actor_scale3d(unreal.Vector(80, 80, 1)); floor.set_actor_label('TestFloor')
spawn(unreal.DirectionalLight, unreal.Vector(0, 0, 1000), unreal.Rotator(roll=0, pitch=-40, yaw=60)); spawn(unreal.SkyLight, unreal.Vector(0, 0, 500))
wall = spawn(eal.load_asset('/Engine/BasicShapes/Cube'), unreal.Vector(0, 1500, 150)); wall.set_actor_scale3d(unreal.Vector(30, 1, 3)); wall.set_actor_label('TestWall_Blocker')
world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
placed = {}
for p in layout['placements']:
    cls = classes.get(p['asset_key'])
    if not cls: continue
    t = p['translation']; q = unreal.Quat(*p['rotation'])
    a = eas.spawn_actor_from_class(cls, unreal.Vector(*t), q.rotator()); a.set_actor_scale3d(unreal.Vector(*p['scale']))
    a.set_actor_label(p['authoring_label']['text'] if 'authoring_label' in p else p['asset_key'])
    if 'entity' in p: a.tags = [unreal.Name(p['entity']['id']), unreal.Name('ASOT.Editable')]
    placed[p['asset_key']] = (p, a)
# 4. body checks (mirror ASOTHostCreatureBody)
OT = [unreal.ObjectTypeQuery.ECC_WORLD_STATIC, unreal.ObjectTypeQuery.ECC_WORLD_DYNAMIC, unreal.ObjectTypeQuery.ECC_PAWN]  # WorldStatic, WorldDynamic, Pawn
def overlap(pos, r, hh, ignore):
    res = unreal.SystemLibrary.capsule_overlap_actors(world, pos, r, hh, OT, None, ignore)
    acts = res[1] if isinstance(res, tuple) else res
    return [x for x in (acts or []) if x]
for key, (p, a) in placed.items():
    c = {'entity': p.get('entity', {}).get('id'), 'components': []}; shape_ok = False
    for comp in a.get_components_by_class(unreal.PrimitiveComponent):
        if isinstance(comp, unreal.BillboardComponent): continue
        ce = comp.get_collision_enabled()
        q = ce in (unreal.CollisionEnabled.QUERY_ONLY, unreal.CollisionEnabled.QUERY_AND_PHYSICS, unreal.CollisionEnabled.QUERY_AND_PROBE) if hasattr(unreal.CollisionEnabled, 'QUERY_AND_PROBE') else ce in (unreal.CollisionEnabled.QUERY_ONLY, unreal.CollisionEnabled.QUERY_AND_PHYSICS)
        row = {'name': comp.get_name(), 'class': comp.get_class().get_name(), 'collision': str(ce), 'query': q,
               'registered': (comp.is_registered() if hasattr(comp, 'is_registered') else comp.get_owner() is not None), 'simulating': comp.is_simulating_physics(), 'scale_min': (lambda s: min(abs(s.x), abs(s.y), abs(s.z)))(comp.get_world_scale())}
        if isinstance(comp, unreal.CapsuleComponent):
            r, hh = comp.get_scaled_capsule_radius(), comp.get_scaled_capsule_half_height(); row.update({'radius': r, 'half_height': hh, 'agg_shapes': 1 if r > 0 else 0})
        if q:
            ok = row['registered'] and not row['simulating'] and row['scale_min'] > 0 and row.get('agg_shapes', 1) >= 1
            row['ok'] = ok; shape_ok = shape_ok or ok
        c['components'].append(row)
    c['query_shape_ok'] = shape_ok
    caps = [x for x in a.get_components_by_class(unreal.CapsuleComponent)]
    if caps:
        cap = caps[0]; r, hh = cap.get_scaled_capsule_radius(), cap.get_scaled_capsule_half_height(); cl = cap.get_world_location()
        loc = a.get_actor_location()
        c['capsule_bottom_z_cm'] = round(cl.z - hh, 2); c['grounded'] = abs(cl.z - hh - loc.z) < 2.0
        def occupied(dest):
            return [x.get_actor_label() for x in overlap(dest, r, hh, [a])]
        clear_dest = unreal.Vector(cl.x, cl.y - 600, cl.z + 5)   # +5 cm so the floor itself isn't counted
        wall_dest = unreal.Vector(cl.x if abs(cl.x) < 1400 else 0, 1500, cl.z + 5)
        c['clear_destination_blockers'] = occupied(clear_dest); c['wall_destination_blockers'] = occupied(wall_dest)
        c['clear_destination_ok'] = len(c['clear_destination_blockers']) == 0
        c['blocked_destination_detected'] = 'TestWall_Blocker' in c['wall_destination_blockers']
        # Another body can't stand inside this one: probe with a player-size capsule at the creature's centre
        c['player_probe_hits_body'] = a.get_actor_label() in [x.get_actor_label() for x in overlap(unreal.Vector(loc.x, loc.y, loc.z + 93), 34, 88, [])]
    c['pass'] = bool(shape_ok and c.get('grounded') and c.get('clear_destination_ok') and c.get('blocked_destination_detected') and c.get('player_probe_hits_body'))
    rep['checks'][key] = c
les.save_current_level()
rep['level'] = lvl; rep['all_pass'] = (not rep['errors']) and len(rep['checks']) == len(layout['placements']) and all(v['pass'] for v in rep['checks'].values())
json.dump(rep, open(os.path.join(out, 'asot_integration_report.json'), 'w'), indent=1, default=str)
log('DONE', json.dumps({k: v['pass'] for k, v in rep['checks'].items()}), 'errors', rep['errors'])
unreal.SystemLibrary.quit_editor()
