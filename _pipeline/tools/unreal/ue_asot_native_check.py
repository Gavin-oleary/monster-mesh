"""Runs ASOT's OWN compiled C++ (no rebuild) on the creature test content, in a side copy of ASOT_Unreal:
an AASOTAuthoringWorld with the creature test catalog loads the layout through AASOTAuthoringWorld::LoadLayout
(ParseLayoutJson + FASOTAuthoredLayoutData::Parse + Spawn) inside a real PIE game world, then the spawned bodies get
the collision/occupancy checks. Env ASOT_UE_ARGS = '<layout.json>|<out dir>'. Writes native_check_report.json."""
import unreal, json, os, shutil
layout_path, out = os.environ['ASOT_UE_ARGS'].split('|'); os.makedirs(out, exist_ok=True)
layout = json.load(open(layout_path, encoding='utf-8'))
eal = unreal.EditorAssetLibrary; les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); ues = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
SLOT = 'creature-test'
saved = os.path.join(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()), 'ASOT', 'Layouts'); os.makedirs(saved, exist_ok=True)
shutil.copyfile(layout_path, os.path.join(saved, f'layout-{SLOT}.json'))
lvl = '/Game/ASOT/Tests/Creatures/L_CreatureTest_Native'
if eal.does_asset_exist(lvl):
    les.load_level(lvl)
    for x in eas.get_all_level_actors():
        if not isinstance(x, unreal.WorldSettings): eas.destroy_actor(x)
else: les.new_level(lvl)
def spawn(o, loc, rot=unreal.Rotator(0, 0, 0)):
    return eas.spawn_actor_from_class(o, loc, rot) if isinstance(o, (type, unreal.Class)) else eas.spawn_actor_from_object(o, loc, rot)
floor = spawn(eal.load_asset('/Engine/BasicShapes/Plane'), unreal.Vector(0, 0, 0)); floor.set_actor_scale3d(unreal.Vector(80, 80, 1))
spawn(unreal.DirectionalLight, unreal.Vector(0, 0, 1000), unreal.Rotator(roll=0, pitch=-40, yaw=60))
wall = spawn(eal.load_asset('/Engine/BasicShapes/Cube'), unreal.Vector(0, 1500, 150)); wall.set_actor_scale3d(unreal.Vector(30, 1, 3)); wall.set_actor_label('TestWall_Blocker')
aw = eas.spawn_actor_from_class(unreal.ASOTAuthoringWorld, unreal.Vector(0, -2000, 0))
aw.set_editor_property('catalog', eal.load_asset('/Game/ASOT/Tests/Creatures/DA_CreatureTestCatalog'))
aw.set_editor_property('layout_scene_id', layout['scene_revision']); aw.set_actor_label('CreatureTestAuthoringWorld')
ws = ues.get_editor_world().get_world_settings()
try: ws.set_editor_property('default_game_mode', unreal.GameModeBase)   # keep ASOT's DM game mode (campaign services) out of this test
except Exception as e: unreal.log_warning(f'game mode override: {e}')
les.save_current_level()
rep = {'level': lvl, 'slot_file': os.path.join(saved, f'layout-{SLOT}.json'), 'native': {}, 'bodies': {}, 'errors': []}
st = {'phase': 'start', 'n': 0}
OT = [unreal.ObjectTypeQuery.ECC_WORLD_STATIC, unreal.ObjectTypeQuery.ECC_WORLD_DYNAMIC, unreal.ObjectTypeQuery.ECC_PAWN]
def overlap(world, pos, r, hh, ignore):
    res = unreal.SystemLibrary.capsule_overlap_actors(world, pos, r, hh, OT, None, ignore)
    acts = res[1] if isinstance(res, tuple) else res
    return [x for x in (acts or []) if x]
def finish():
    rep['all_pass'] = bool(rep['native'].get('load_ok')) and rep['native'].get('assembly_count') == len(layout['placements']) \
        and len(rep['bodies']) == len(layout['placements']) and all(b['pass'] for b in rep['bodies'].values()) and not rep['errors']
    json.dump(rep, open(os.path.join(out, 'native_check_report.json'), 'w'), indent=1, default=str)
    unreal.log('ASOT_NATIVE DONE ' + json.dumps({'all_pass': rep['all_pass'], 'native': rep['native'], 'errors': rep['errors']}, default=str))
    try: les.editor_request_end_play()
    except Exception: pass
    st['phase'] = 'quit'; st['n'] = 0
def tick(dt):
    st['n'] += 1
    try:
        if st['phase'] == 'start' and st['n'] > 30:
            les.editor_request_begin_play(); st['phase'] = 'wait'; st['n'] = 0
        elif st['phase'] == 'wait':
            gw = ues.get_game_world()
            if gw and st['n'] > 60:
                st['gw'] = gw; st['phase'] = 'load'
            elif st['n'] > 1200: rep['errors'].append('PIE did not start'); finish()
        elif st['phase'] == 'load':
            gw = st['gw']; ws_ = unreal.GameplayStatics.get_all_actors_of_class(gw, unreal.ASOTAuthoringWorld)
            if not ws_: rep['errors'].append('no AuthoringWorld in PIE'); finish(); return
            a = ws_[0]; a.set_build_mode(True)
            rep['native']['build_mode'] = a.get_editor_property('build_mode')
            ok = a.load_layout(SLOT, True)
            rep['native'].update({'load_ok': ok, 'message': a.get_editor_property('message'), 'assembly_count': a.get_assembly_count()})
            st['phase'] = 'settle'; st['n'] = 0
        elif st['phase'] == 'settle' and st['n'] > 30:
            gw = st['gw']
            for p in layout['placements']:
                key = p['asset_key']; asset = key  # find the spawned actor by class name from the catalog
                cls_name = {'creature.troll.base': 'BP_Troll_C', 'creature.hook_horror.bare': 'BP_HookHorror_C', 'creature.griffon.base': 'BP_Griffon_C',
                            'creature.guard_drake.base': 'BP_GuardDrake_C', 'creature.animated_stove.base': 'BP_AnimatedStove_C'}[key]
                acts = [x for x in unreal.GameplayStatics.get_all_actors_of_class(gw, unreal.Actor) if x.get_class().get_name() == cls_name]
                b = {'spawned': len(acts)}
                if acts:
                    a = acts[0]; loc = a.get_actor_location(); t = p['translation']
                    b['placed_at_layout'] = abs(loc.x - t[0]) < 1 and abs(loc.y - t[1]) < 1 and abs(loc.z - t[2]) < 1
                    cap = a.get_components_by_class(unreal.CapsuleComponent)[0]; r, hh = cap.get_scaled_capsule_radius(), cap.get_scaled_capsule_half_height(); cl = cap.get_world_location()
                    b['collision'] = str(cap.get_collision_enabled()); b['simulating'] = cap.is_simulating_physics()
                    b['grounded'] = abs(cl.z - hh - loc.z) < 2.0
                    b['clear_blockers'] = [x.get_actor_label() if hasattr(x, 'get_actor_label') else x.get_name() for x in overlap(gw, unreal.Vector(cl.x, cl.y - 600, cl.z + 5), r, hh, [a])]
                    wall_hits = [x.get_name() for x in overlap(gw, unreal.Vector(cl.x, 1500, cl.z + 5), r, hh, [a])]
                    b['wall_blocked'] = any('Cube' in n or 'StaticMeshActor' in n for n in wall_hits); b['wall_hits'] = wall_hits
                    b['player_probe_hits_body'] = a in overlap(gw, unreal.Vector(loc.x, loc.y, loc.z + 93), 34, 88, [])
                    b['pass'] = b['spawned'] == 1 and b['placed_at_layout'] and not b['simulating'] and b['grounded'] and not b['clear_blockers'] and b['wall_blocked'] and b['player_probe_hits_body']
                else: b['pass'] = False
                rep['bodies'][key] = b
            finish()
        elif st['phase'] == 'quit' and st['n'] > 60:
            st['phase'] = 'done'; unreal.SystemLibrary.quit_editor()
    except Exception as e:
        rep['errors'].append(repr(e)); finish()
unreal.register_slate_post_tick_callback(tick)
