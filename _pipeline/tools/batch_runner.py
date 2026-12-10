"""Phase 4 batch runner v0 (asot.creature_batch 0.1.0): rig -> motion -> export -> Unreal staging for a wave, resumable.

python batch_runner.py WAVE.json [--only slug] [--through-gates] [--no-unreal] [--dry-run]

WAVE.json: {"wave": "w01", "motion_tag": "motion_proof_v003", "export_ver": "v003",
            "creatures": [{"slug": "troll", "variant": "base", "rig": "07_rig/base/studio_unirig_a1/troll_rig_unirig.glb"}, ...]}
Per creature, every step is idempotent: it is skipped when its output already exists, so a re-run resumes where it stopped.
Gavin gates (motion_proof, unreal_stage) are read from the gated runner; without --through-gates the runner stops a creature
at a gate that is not approved and lists it for the wave's review sheet. Nothing is recorded or approved here.
State: _batches/<wave>/<slug>.json; summary: _batches/<wave>/SUMMARY.md and stage_jobs.json (input for ue_stage.py)."""
import sys, json, subprocess, time, argparse, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
BLENDER = r'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
ap = argparse.ArgumentParser(); ap.add_argument('wave'); ap.add_argument('--only'); ap.add_argument('--through-gates', action='store_true')
ap.add_argument('--no-unreal', action='store_true'); ap.add_argument('--dry-run', action='store_true'); A = ap.parse_args()
W = json.loads(Path(A.wave).read_text(encoding='utf-8-sig')); wave = W['wave']; TAG = W.get('motion_tag', 'motion_proof_v001'); EVER = W.get('export_ver', 'v001')
BD = ROOT / '_batches' / wave; BD.mkdir(parents=True, exist_ok=True)
def camel(s): return ''.join(w[:1].upper() + w[1:] for w in re.split(r'[^A-Za-z0-9]+', s) if w)
def latest_bible(slug, var):
    vs = sorted((ROOT / 'creatures' / slug / '00_brief' / 'bible' / var).glob('v*/creature.json'))
    if not vs: raise RuntimeError(f'no bible for {slug}/{var}')
    return vs[-1], json.loads(vs[-1].read_text(encoding='utf-8-sig'))
def run(cmd, log):
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
    Path(log).write_text(r.stdout[-200000:] + '\n--- stderr ---\n' + r.stderr[-50000:], encoding='utf-8'); return r, round(time.time() - t, 1)
def gate(p, stage, must_contain=None):
    # approved AND the approved record is for the outputs in use (a newer unrecorded version does not inherit the approval)
    r = p.latest(stage) or {}
    if r.get('status') != 'approved': return False
    return must_contain is None or str(must_contain).replace('\\', '/').lower() in json.dumps(r).replace('\\\\', '/').replace('\\', '/').lower()
jobs, review = [], []
for c in W['creatures']:
    slug, var = c['slug'], c['variant']
    if A.only and slug != A.only: continue
    sp = BD / f'{slug}.json'; st = json.loads(sp.read_text()) if sp.exists() else {'slug': slug, 'variant': var, 'steps': {}}
    def done(step, **kw): st['steps'][step] = {'status': 'done', 'at': time.strftime('%Y-%m-%dT%H:%M:%S'), **kw}; sp.write_text(json.dumps(st, indent=1))
    def fail(step, msg): st['steps'][step] = {'status': 'failed', 'error': msg[-1500:]}; sp.write_text(json.dumps(st, indent=1)); print(slug, step, 'FAILED', msg[-300:])
    home = ROOT / 'creatures' / slug
    try:
        bpath, bible = latest_bible(slug, var)
        asset = c.get('asset') or camel(bible['identity']['name']); st['asset'] = asset
        p = CP.CreaturePipeline(ROOT, slug, var)
        rig = home / c['rig']
        if not rig.exists(): fail('rig', f'rig input missing: {rig}'); continue
        done('rig', path=str(rig))
        # motion proof
        mdir = home / '07_rig' / var / c.get('motion_tag', TAG); man_p = mdir / 'clip_manifest.json'
        if not man_p.exists():
            if A.dry_run: print(slug, 'would author motion'); continue
            r, secs = run([BLENDER, '-b', '--factory-startup', '--python', str(HERE / 'author_motion.py'), '--', '--rig', str(rig), '--bible', str(bpath),
                           '--variant', var, '--out', str(mdir), '--asset', asset], str(mdir) + '.log')
            if 'MOTION_OK' not in r.stdout: fail('motion', r.stdout[-1500:] + r.stderr[-800:]); continue
            st['steps']['motion_secs'] = secs
        man = json.loads(man_p.read_text()); qa = {k: man.get(k) for k in ('missing_required', 'root_motion_ok', 'worst_loop_error_cm', 'attacks_have_hit_notify', 'worst_speed_error_pct')}
        done('motion', dir=str(mdir), qa=qa)
        if not gate(p, 'motion_proof', mdir) and not A.through_gates:
            review.append((slug, 'motion_proof', man.get('review_video'))); st['stopped_at'] = 'motion_proof (Gavin gate)'; sp.write_text(json.dumps(st, indent=1)); continue
        # export
        edir = home / '09_exports' / 'packages' / var / c.get('export_ver', EVER)
        if not (edir / 'roundtrip_report.json').exists():
            if A.dry_run: print(slug, 'would export'); continue
            r, secs = run([BLENDER, '-b', '--factory-startup', '--python', str(HERE / 'export_package.py'), '--', '--manifest', str(man_p), '--out', str(edir), '--asset', asset], str(edir) + '.log')
            if 'EXPORT_OK' not in r.stdout: fail('export', r.stdout[-1500:] + r.stderr[-800:]); continue
        rt = json.loads((edir / 'roundtrip_report.json').read_text())
        done('export', dir=str(edir), roundtrip={k: rt.get(k) for k in ('bones_match', 'vertices_match', 'triangles_match') if k in rt})
        # Unreal stage job, derived from the bible + motion outputs (replaces the hand-written pilot_stage_jobs.json)
        tex = {k: next(iter(sorted((edir / 'textures').glob(f'T_*_{k}.png'))), None) for k in ('BC', 'N', 'ORM')}
        if not all(tex.values()): fail('stage_job', f'textures missing in {edir}'); continue
        sc = bible['scale']; meas = sc['primary_measure']; prod = bible.get('production') or {}
        skel = json.loads((mdir / 'skeleton_map.json').read_text()); head = (skel['roles'].get('tongue') or skel['roles'].get('head') or [None])[-1]   # a chest's lid hinges at the back: its tongue tip leads
        fps = man.get('fps', 30)
        clips = [{'id': k['id'], 'hit_s': round((k['notifies'][0]['frame'] - 1) / fps, 3) if k.get('notifies') else None} for k in man['clips']]
        job = {'slug': slug, 'asset': asset, 'fbx': str(edir / f'SKM_{asset}.fbx').replace('\\', '/'), 'textures': {k: str(v).replace('\\', '/') for k, v in tex.items()},
               'nanite': prod.get('render_path') == 'nanite_skinned', 'render_path': prod.get('render_path'),
               'expect_cm': {'axis': 'height' if meas == 'height' else 'length', 'value': sc['measures'][meas]['cm']},
               'head_bone': head, 'forward_by_stride': str(prod.get('family', '')).startswith('biped'), 'clips': clips,
               'clean': [f'/Game/ASOT/Creatures/{asset}/SKM_{asset}']}
        if c.get('mesh_yaw') is not None: job['mesh_yaw'] = c['mesh_yaw']   # per-creature facing fix (wave file)
        jobs.append(job); done('stage_job', head_bone=head)
        if gate(p, 'unreal_stage'): st['note'] = 'unreal_stage already approved for the recorded version'
    except Exception as e:
        import traceback; fail('runner', traceback.format_exc())
jp = BD / 'stage_jobs.json'; jp.write_text(json.dumps(jobs, indent=1))
if jobs and not A.no_unreal and not A.dry_run:
    out = BD / 'unreal'; r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(HERE / 'unreal' / 'run_ue_stage.ps1'),
                                             '-Jobs', str(jp), '-Out', str(out), '-WaitSec', str(240 + 120 * len(jobs))], capture_output=True, text=True, errors='replace')
    (BD / 'unreal_stage.log').write_text(r.stdout + r.stderr)
    ok = re.findall(r'ASOT_STAGE (\{.*?\})', r.stdout)
    for line in ok:
        d = json.loads(line); sp = BD / f"{d['slug']}.json"
        if sp.exists():
            s = json.loads(sp.read_text()); s['steps']['unreal_stage'] = {'status': 'done' if d.get('ok') else 'failed', 'report_dir': str(out), 'missing': d.get('missing'), 'ext': d.get('ext')}
            sp.write_text(json.dumps(s, indent=1))
rows = []
for sp in sorted(BD.glob('*.json')):
    if sp.name == 'stage_jobs.json': continue
    s = json.loads(sp.read_text())
    if not isinstance(s, dict) or 'steps' not in s: continue   # skip gen plans etc.
    last = [k for k, v in s['steps'].items() if isinstance(v, dict) and v.get('status') == 'done']
    bad = [k for k, v in s['steps'].items() if isinstance(v, dict) and v.get('status') == 'failed']
    rows.append(f"| {s['slug']} | {s['variant']} | {last[-1] if last else '-'} | {', '.join(bad) or '-'} | {s.get('stopped_at', '-')} |")
(BD / 'SUMMARY.md').write_text(f'# Wave {wave}\n\n| Creature | Variant | Last step done | Failed | Stopped at |\n|---|---|---|---|---|\n' + '\n'.join(rows) +
                               ('\n\n## Waiting on Gavin\n' + '\n'.join(f'- {s}: {g} ({v})' for s, g, v in review) if review else '') + '\n', encoding='utf-8')
print((BD / 'SUMMARY.md').read_text())
