"""asot_handoff for the pilot: build a Dnd-Engine lane package per staged variant and record + validate it.
Reads D:\\AI\\Dnd-Engine (bestiary) read-only to re-verify statblock pins. Never writes D:\\AI\\ASOT_Unreal.
Does NOT approve: asot_handoff is the integration owner's gate (D19).
Usage: build_handoff.py [slug ...] [--force]"""
import json, sys, json, hashlib, datetime, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
BEST = Path(r'D:\AI\Dnd-Engine\KB\CREATURE\_5etools_json')
CAMPAIGN = 'waterdeep-1482'; STAGING = r'X:\UE_Projects\ASOT_YP_Rebuild'
PILOT = {'troll': ('base', 'Troll'), 'hook-horror': ('bare', 'HookHorror'), 'griffon': ('base', 'Griffon'),
         'guard-drake': ('base', 'GuardDrake'), 'animated-stove': ('base', 'AnimatedStove')}
W01 = {'ogre': ('base', 'Ogre'), 'troglodyte': ('base', 'Troglodyte'), 'xorn': ('base', 'Xorn'), 'mimic': ('base', 'Mimic'), 'roper': ('base', 'Roper'), 'behir': ('base', 'Behir')}
# WAVES_AUTO: wave files _batches/wNN.wave.json give slug -> (variant, asset) for later waves
WAVES = {}
for _wf in sorted((Path(__file__).resolve().parent.parent / '_batches').glob('w*.wave.json')):
    if _wf.name.startswith(('w00', 'w01')): continue
    for _c in json.loads(_wf.read_text())['creatures']: WAVES[_c['slug']] = (_c['variant'], _c['asset'])
ALL = {**PILOT, **W01, **WAVES}
def canon_sha(e): return hashlib.sha256(json.dumps(e, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()
def resolve(doc, ptr):
    for part in ptr.strip('/').split('/'): doc = doc[int(part)] if isinstance(doc, list) else doc[part]
    return doc
def bible_for(slug, var):
    vs = sorted((ROOT / 'creatures' / slug / '00_brief' / 'bible' / var).glob('v*/creature.json'))
    return vs[-1], json.loads(vs[-1].read_text(encoding='utf-8'))
def check_pin(sb):
    f = BEST / sb['file']; raw = f.read_bytes(); file_ok = hashlib.sha256(raw).hexdigest() == sb['file_sha256']
    entry = resolve(json.loads(raw), sb['pointer']); sh = canon_sha(entry)
    return {'source': sb['source'], 'file': sb['file'], 'file_sha256': sb['file_sha256'], 'pointer': sb['pointer'], 'statblock_sha256': sb['statblock_sha256'],
            'role': sb.get('role'), 'file_sha_ok': file_ok, 'statblock_sha_recomputed': sh, 'statblock_sha_ok': sh == sb['statblock_sha256'],
            'name_in_file': entry.get('name'), 'speed': entry.get('speed')}
for slug in ([a for a in sys.argv[1:] if not a.startswith('--')] or PILOT):
    var, asset = ALL[slug]; p = CP.CreaturePipeline(ROOT, slug, var)
    if (p.latest('asot_handoff') or {}).get('status') in ('validated', 'approved') and '--force' not in sys.argv: print(slug, 'already'); continue
    bpath, bible = bible_for(slug, var)
    v = next(x for x in bible['variants'] if x['id'] == var)
    pins = [check_pin(sb) for sb in bible['identity']['statblocks']]
    prim = next((x for x in pins if x['role'] == 'primary'), pins[0])
    ue = sorted((ROOT / 'creatures' / slug / '09_exports' / 'unreal' / var).glob('v[0-9][0-9][0-9]'))[-1]   # newest staged version
    ec = json.loads((ue / f'{slug}_engine_check.json').read_text()); ir = json.loads((ue / f'{slug}_import_report.json').read_text())
    walk_ft = (prim['speed'] or {}).get('walk'); walk_ft = walk_ft.get('number') if isinstance(walk_ft, dict) else walk_ft
    base = f'/Game/ASOT/Creatures/{asset}'
    pkg = {
        'format': 'asot.creature_lane_package', 'schema_version': '0.1.0', 'created': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'slug': slug, 'variant': var, 'name': bible['identity']['name'], 'bible': str(bpath),
        'asset_keys': [{'asset_key': v['asset_key'], 'actor_class': f'{base}/BP_{asset}.BP_{asset}_C', 'content_root': base,
                        'shared_dependencies': ['/Game/ASOT/Creatures/_Shared/M_CreatureMaster', '/Game/ASOT/Creatures/_Shared/AN_Hit'],
                        'assets': ir.get('assets'), 'source_project': STAGING}],
        'statblock_binding': {'primary': prim, 'all_pins': pins, 'note': 'pin = file sha256 + JSON pointer + canonical entry sha256 (draft_bible.canon_sha)'},
        'statblock_pins_ok': all(x['file_sha_ok'] and x['statblock_sha_ok'] for x in pins),
        'catalog_entry': {'asset_key': v['asset_key'], 'actor_class': f'{base}/BP_{asset}.BP_{asset}_C',
                          'note': 'for the scene UASOTAssemblyCatalog; the Yawning Portal catalog list is hard-coded in ASOTDmGameMode.cpp, so the integration owner adds it'},
        'layout_example': {'id': f'{slug}_01', 'asset_key': v['asset_key'], 'translation_cm': [0, 0, 0], 'quaternion': [0, 0, 0, 1], 'scale': [1, 1, 1],
                           'entity': {'id': f"cc:instance:{CAMPAIGN}:{slug.replace('-', '_')}_01", 'campaign_id': CAMPAIGN}},
        'body_contract': {'units': 'cm', 'up': 'Z', 'forward': '+X', 'forward_ok': ec.get('forward_ok'), 'root_bone': 'root', 'origin': 'ground',
                          'query_collision': ec.get('query_collision'), 'simulate_physics': ec.get('simulate_physics'), 'capsule_cm': ec.get('capsule'),
                          'size_error_pct': ec.get('height_error_pct'), 'render_path': ec.get('render_path'), 'nanite_ok': ec.get('nanite_ok'),
                          'crowd_gpu_ms_24_copies': ec.get('crowd_gpu_ms'), 'root_motion': 'from montages; idle has none', 'hit_notify': '_Shared/AN_Hit on attack clips',
                          'clips': ir.get('clips')},
        'movement': {'statblock_walk_ft': walk_ft, 'statblock_walk_cm_per_round': walk_ft * 30.48 if isinstance(walk_ft, (int, float)) else None,
                     'note': 'ASOT reads walk speed from the statblock; the move clip is not yet matched to it (MP-4 warning)'},
        'approvals': {s: (p.latest(s) or {}).get('status') for s in ('look_canon', 'mesh_finish', 'rig', 'motion_proof', 'export', 'unreal_stage')},
        'provenance': {'pipeline': 'CREATURE_BIBLE_FIRST_V1', 'mesh_route': (bible.get('production') or {}).get('route'),
                       'licence_basis': 'ASOT is private and non-commercial (Gavin, D1 2026-12-05)', 'lore': 'provisional_lore (D6 stopgap)'},
        'migration': {'how': f'Migrate {base} (and _Shared) from the staging project into ASOT_Unreal via the Dnd-Engine lane; this package does not write the live project.',
                      'owner': 'integration owner (D19, not named yet)'},
        'known_issues': {'troll': ['UE bounds 3.6% over bible height (bones past mesh)'], 'griffon': ['wings folded in mesh', 'flight clip to swap', 'classic LOD, crowd test not run'],
                         'guard-drake': [], 'animated-stove': ['leg names fl/fr mirrored'], 'hook-horror': [], 'xorn': ['UniRig gave a two-legged skeleton (third leg not rigged separately)', 'radial body: facing check overridden'], 'roper': ['radial body: facing check overridden'], 'behir': ['modelled coiled: bible length 780 cm (lore 1219 cm uncoiled)'], 'mimic': ['procedural rigid-object rig (lid + tongue), chest form only'], 'troglodyte': ['skin colour on the red side'], 'ogre': []}.get(slug, [])}
    hd = ROOT / 'creatures' / slug / '09_exports' / 'handoff' / var; old = sorted(hd.glob('v[0-9][0-9][0-9]'))
    out = hd / (f'v{int(old[-1].name[1:]) + 1:03d}' if old and '--force' in sys.argv else 'v001'); out.mkdir(parents=True, exist_ok=True)
    lp = out / 'lane_package.json'; lp.write_text(json.dumps(pkg, indent=1, ensure_ascii=False), encoding='utf-8')
    p.record('asot_handoff', {'lane_package': str(lp)}, notes='Dnd-Engine lane package; integration owner gate (D19)')
    try: val = p.validate('asot_handoff')
    except CP.GateError as e: val = {'errors': [str(e)], 'warnings': []}
    print(slug, v['asset_key'], 'pins_ok', pkg['statblock_pins_ok'], [(x['source'], x['file_sha_ok'], x['statblock_sha_ok']) for x in pins],
          'walk_ft', walk_ft, 'status', (p.latest('asot_handoff') or {}).get('status'), 'err', val.get('errors'), 'warn', val.get('warnings'))

