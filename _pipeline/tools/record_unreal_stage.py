"""unreal_stage for the pilot: merge the lineup run (facing, crowd GPU) into each engine_check, then record + validate.
Does NOT approve: unreal_stage is a Gavin gate (scale_vs_player, lighting, collision).
Usage: record_unreal_stage.py <stage_dir> <lineup_dir> [slug ...] [--force] [--ver=v002]"""
import sys, json, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
VAR = {'troll': 'base', 'hook-horror': 'bare', 'griffon': 'base', 'guard-drake': 'base', 'animated-stove': 'base'}
VER = next((a.split('=',1)[1] for a in sys.argv[1:] if a.startswith('--ver=')), 'v001')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
stage, lineup = Path(args[0]), Path(args[1]); slugs = args[2:] or list(VAR)
rep = json.loads((lineup / 'lineup_report.json').read_text())
for slug in slugs:
    ec_p = stage / f'{slug}_engine_check.json'; ec = json.loads(ec_p.read_text())
    f = rep['facing'].get(slug)
    if f:
        ec['forward_ok'] = f['forward_ok']; ec['facing'] = f; ec['forward_note'] = f'measured by ue_lineup.py in {lineup.name}: head bone minus actor location'
    c = rep['crowd'].get(slug)
    if c and c.get('gpu_delta_ms') is not None:
        ec['crowd_gpu_ms'] = c['gpu_delta_ms']; ec['crowd'] = c
        ec['crowd_note'] = 'PD-01 proxy: GPUTime median over 80 frames, 24 idle copies in view minus empty view, editor -RenderOffScreen on SAGE (not a packaged-game number)'
    elif ec.get('render_path') != 'nanite_skinned':
        ec['crowd_note'] = 'crowd test runs for Nanite creatures only in this pilot; classic-LOD creature not measured'
    shot = lineup / f'{slug}.png'
    ec['screenshots'] = [str(shot), str(lineup / 'lineup.png')]
    ec_p.write_text(json.dumps(ec, indent=1))
    # the runner only records outputs inside the creature workspace: keep a versioned copy there
    dst = ROOT / 'creatures' / slug / '09_exports' / 'unreal' / VAR[slug] / VER; dst.mkdir(parents=True, exist_ok=True)
    for src in (stage / f'{slug}_import_report.json', ec_p, shot, lineup / 'lineup.png'):
        shutil.copy2(src, dst / src.name)
    ec_p, shot = dst / ec_p.name, dst / shot.name
    stage_ir = dst / f'{slug}_import_report.json'
    p = CP.CreaturePipeline(ROOT, slug, VAR[slug]); st = p.latest('unreal_stage') or {}
    if st.get('status') != 'approved' or '--force' in sys.argv:
        p.record('unreal_stage', {'import_report': str(stage_ir), 'engine_check': str(ec_p),
                                  'engine_screenshots': str(shot)},
                 notes=f'Staging project only (X:\\UE_Projects\\ASOT_YP_Rebuild /Game/ASOT/Creatures/). Lineup level /Game/ASOT/Creatures/_Shared/L_CreatureLineup_{lineup.name}')
    else:
        print(slug, 'already approved'); continue
    try: v = p.validate('unreal_stage')
    except CP.GateError as e: v = {'errors': [str(e)], 'warnings': []}
    print(slug, 'status', (p.latest('unreal_stage') or {}).get('status'), 'errors', v.get('errors'), 'warn', v.get('warnings'),
          'fwd', ec['forward_ok'], 'crowd_ms', ec.get('crowd_gpu_ms'), 'size_err', ec.get('height_error_pct'))
