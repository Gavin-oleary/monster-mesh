"""Export stage for the pilot: run export_package.py per creature (if not done) and record/validate/approve (validation gate, PD-14)."""
import sys, json, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
AUTO = ('pipeline-auto', 'validation gate passed; auto-approval of validation-only gates is PD-14 (provisional)')
BLENDER = r'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
PILOT = {'troll': ('base', 'Troll', 'motion_proof_v003'), 'hook-horror': ('bare', 'HookHorror', 'motion_proof_v003'),
         'griffon': ('base', 'Griffon', 'motion_proof_v003'), 'guard-drake': ('base', 'GuardDrake', 'motion_proof_v003'),
         'animated-stove': ('base', 'AnimatedStove', 'motion_proof_v003')}
EXPORT_VER = 'v003'   # v003 = motion retimed to statblock speed (MP-4)
for slug in ([x for x in sys.argv[1:] if not x.startswith('--')] or PILOT):
    var, asset, tag = PILOT[slug]; home = ROOT / 'creatures' / slug; out = home / '09_exports' / 'packages' / var / EXPORT_VER
    if not (out / 'roundtrip_report.json').exists():
        r = subprocess.run([BLENDER, '-b', '--factory-startup', '--python', str(HERE / 'export_package.py'), '--', '--manifest',
                            str(home / '07_rig' / var / tag / 'clip_manifest.json'), '--out', str(out), '--asset', asset], capture_output=True, text=True)
        line = [l for l in r.stdout.splitlines() if l.startswith('EXPORT_OK')]
        print(slug, line[0][:300] if line else ('FAILED ' + r.stdout[-800:] + r.stderr[-800:]))
        if not line: continue
    p = CP.CreaturePipeline(ROOT, slug, var); st = p.latest('export') or {}
    if st.get('status') != 'approved' or '--force' in sys.argv:
        p.record('export', {'export_file': str(out / f'SKM_{asset}.fbx'), 'dependency_manifest': str(out / 'dependency_manifest.json'),
                            'roundtrip_report': str(out / 'roundtrip_report.json')}, notes='FBX package (cm, -Y forward, one take per clip) from the approved motion proof')
        v = p.validate('export'); print('  validate warn', v.get('warnings'))
        for a in CP.P.ASPECTS.get('export', []) or []: p.review('export', a, 'approved', *AUTO)
        p.approve('export', *AUTO)
    rt = json.loads((out / 'roundtrip_report.json').read_text()); print('  export approved (PD-14)', rt['source'], 'takes', rt['takes_found'])
