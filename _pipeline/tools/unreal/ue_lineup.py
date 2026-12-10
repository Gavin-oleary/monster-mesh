"""Off-screen editor session (UnrealEditor.exe -RenderOffScreen) in the STAGING project: lineup screenshots + crowd cost proxy.
ASOT_UE_ARGS="<jobs.json>|<out_dir>"; jobs as for ue_stage.py. Builds /Game/ASOT/Creatures/_Shared/L_CreatureLineup:
floor, sun, sky, a player-size reference cylinder (radius 34 cm, height 176 cm = ASOT player capsule), every BP_<Asset> in a row.
Screenshots: lineup (front three-quarter), each creature beside the reference. Crowd: average frame time with 0 vs 24 animating copies
of each nanite creature (editor frame-time proxy for UE-7; not a GPU-only timer). Quits the editor when done."""
import unreal, json, os, math
args = os.environ.get('ASOT_UE_ARGS', '').split('|'); jobs = json.load(open(args[0], encoding='utf-8')); out = args[1]; os.makedirs(out, exist_ok=True)
eal = unreal.EditorAssetLibrary; les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
ues = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
LEVEL = '/Game/ASOT/Creatures/_Shared/L_CreatureLineup_' + os.path.basename(os.path.normpath(out))
les.new_level(LEVEL)
def spawn(cls_or_asset, loc, rot=unreal.Rotator(0, 0, 0)):
    return eas.spawn_actor_from_object(cls_or_asset, loc, rot) if not isinstance(cls_or_asset, type) else eas.spawn_actor_from_class(cls_or_asset, loc, rot)
floor = spawn(eal.load_asset('/Engine/BasicShapes/Plane'), unreal.Vector(0, 0, 0)); floor.set_actor_scale3d(unreal.Vector(80, 80, 1))
sun = spawn(unreal.DirectionalLight, unreal.Vector(0, 0, 1000), unreal.Rotator(roll=0, pitch=-40, yaw=60))
spawn(unreal.SkyLight, unreal.Vector(0, 0, 500)); spawn(unreal.SkyAtmosphere, unreal.Vector(0, 0, 0)); spawn(unreal.ExponentialHeightFog, unreal.Vector(0, 0, 0))
try: sun.light_component.set_editor_property('atmosphere_sun_light', True)
except Exception: pass
for a in eas.get_all_level_actors():
    if isinstance(a, unreal.SkyLight): a.light_component.set_editor_property('real_time_capture', True)
world = ues.get_editor_world()
def cmd(c): unreal.SystemLibrary.execute_console_command(world, c)
for c in ('t.MaxFPS 0', 'r.VSync 0', 't.IdleWhenNotForeground 0', 'r.Streaming.FullyLoadUsedTextures 1', 'r.Streaming.PoolSize 6000', 'r.GPUCsvStatsEnabled 1'): cmd(c)
ppv = spawn(unreal.PostProcessVolume, unreal.Vector(0, 0, 0)); ppv.set_editor_property('unbound', True)
pps = ppv.get_editor_property('settings'); pps.set_editor_property('override_auto_exposure_bias', True); pps.set_editor_property('auto_exposure_bias', -1.5)
ppv.set_editor_property('settings', pps)
ref_mesh = eal.load_asset('/Engine/BasicShapes/Cylinder')   # 100 cm tall, 50 cm radius, pivot at centre
def player_ref(x, y):
    r = spawn(ref_mesh, unreal.Vector(x, y, 88)); r.set_actor_scale3d(unreal.Vector(0.68, 0.68, 1.76)); r.set_actor_label('PlayerSizeRef_176cm'); return r
x = 0.0; placed = []
for j in jobs:
    cls = eal.load_blueprint_class(f"/Game/ASOT/Creatures/{j['asset']}/BP_{j['asset']}")
    span = j['expect_cm']['value'] if j['expect_cm']['axis'] == 'length' else 150
    x += span / 2 + 120
    a = eas.spawn_actor_from_class(cls, unreal.Vector(x, 0, 0), unreal.Rotator(0, 0, 0)); a.set_actor_label(f"BP_{j['asset']}_Lineup")
    placed.append((j, a, x)); x += span / 2 + 120
player_ref(-60, 0)
facing = {}
for j, a, px in placed:
    comp = a.get_component_by_class(unreal.SkeletalMeshComponent)
    try:
        hl = comp.get_socket_location(j['head_bone']); al = a.get_actor_location(); dx, dy = hl.x - al.x, hl.y - al.y
        facing[j['slug']] = {'head_bone': j['head_bone'], 'head_minus_actor_cm': [round(dx, 1), round(dy, 1), round(hl.z - al.z, 1)],
                             'forward_ok': dx > 0 and (dx > abs(dy) or bool(j.get('forward_by_stride'))), 'mesh_yaw_deg': j.get('mesh_yaw', -90)}
    except Exception as e: facing[j['slug']] = {'error': repr(e)}
unreal.log('ASOT_FACING ' + json.dumps(facing))
les.save_current_level()
def cam(loc, look):
    d = look - loc; yaw = math.degrees(math.atan2(d.y, d.x)); pitch = math.degrees(math.atan2(d.z, math.hypot(d.x, d.y)))
    ues.set_level_viewport_camera_info(loc, unreal.Rotator(roll=0, pitch=pitch, yaw=yaw))
shots = [('lineup', unreal.Vector(x / 2, -x * 0.9, 380), unreal.Vector(x / 2, 0, 120))]
for j, a, px in placed:
    h = j['expect_cm']['value'] if j['expect_cm']['axis'] == 'height' else 200
    shots.append((j['slug'], unreal.Vector(px - 160, -max(450, h * 2.2), h * 0.7 + 60), unreal.Vector(px - 60, 0, h * 0.45)))
state = {'tick': 0, 'phase': 'warm', 'i': 0, 'wait': 0, 'times': [], 'crowd': {}, 'copies': [], 'ci': 0, 'report': {'screenshots': [], 'crowd': {}, 'facing': facing}}
crowd_jobs = [(j, a) for j, a, _ in placed if j.get('nanite')]
def frame_avg(): return sum(state['times']) / max(1, len(state['times'])) * 1000
def tick(dt):
    s = state; s['tick'] += 1; s['times'].append(dt); s['times'] = s['times'][-90:]
    if s['phase'] == 'warm':
        if s['tick'] > 1500:   # let shaders, Nanite builds and 4K texture streaming settle
            s['phase'] = 'shots'; s['wait'] = 0
        return
    if s['phase'] == 'shots':
        if s['wait'] == 0:
            name, loc, look = shots[s['i']]; cam(loc, look)
        s['wait'] += 1
        if s['wait'] == 60:
            name = shots[s['i']][0]; p = os.path.join(out, f'{name}.png')
            unreal.AutomationLibrary.take_high_res_screenshot(1920, 1080, p); s['report']['screenshots'].append(p)
        if s['wait'] >= 120:
            s['i'] += 1; s['wait'] = 0
            if s['i'] >= len(shots): s['phase'] = 'crowd'; s['wait'] = 0
        return
    if s['phase'] == 'crowd':
        if s['ci'] >= len(crowd_jobs):
            json.dump(s['report'], open(os.path.join(out, 'lineup_report.json'), 'w'), indent=1); les.save_current_level()
            unreal.log('ASOT_LINEUP_DONE'); s['phase'] = 'done'; unreal.SystemLibrary.quit_editor(); return
        j, a = crowd_jobs[s['ci']]; s['wait'] += 1
        base = unreal.Vector(0, 3000 + 2000 * s['ci'], 0)
        if s['wait'] == 1: cam(base + unreal.Vector(-1200, -1200, 900), base + unreal.Vector(600, 600, 0))
        if s['wait'] == 60: cmd('csvprofile frames=80')
        if s['wait'] == 150: s['base_ms'] = frame_avg()
        if s['wait'] == 151:
            cls = eal.load_blueprint_class(f"/Game/ASOT/Creatures/{j['asset']}/BP_{j['asset']}")
            s['copies'] = [eas.spawn_actor_from_class(cls, base + unreal.Vector((k % 6) * 260, (k // 6) * 260, 0), unreal.Rotator(0, 0, 0)) for k in range(24)]
        if s['wait'] == 300: cmd('csvprofile frames=80')
        if s['wait'] == 450:
            with_ms = frame_avg(); s['report']['crowd'][j['slug']] = {'frame_ms_empty': round(s['base_ms'], 2), 'frame_ms_24_copies': round(with_ms, 2),
                                                                       'delta_ms': round(with_ms - s['base_ms'], 2), 'method': 'editor frame-time proxy (capped by editor), GPU time from csvprofile parsed afterwards', 'csv_order': ['empty', '24_copies']}
            for c in s['copies']: eas.destroy_actor(c)
            s['ci'] += 1; s['wait'] = 0
handle = unreal.register_slate_post_tick_callback(tick)
