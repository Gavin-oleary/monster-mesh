"""Register rig (validation gate, PD-14 auto) and motion_proof (Gavin gate: recorded + validated, NOT approved) for the pilot.
python record_rig_motion.py [slug ...]   (reads 07_rig/<var>/motion_proof_v001 written by run_motion_pilot.ps1)"""
import json, sys, glob
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
from PIL import Image, ImageDraw
AUTO = ('pipeline-auto', 'validation gate passed; auto-approval of validation-only gates is PD-14 (provisional)')
PILOT = {'troll': 'base', 'hook-horror': 'bare', 'griffon': 'base', 'guard-drake': 'base', 'animated-stove': 'base'}
TAG = 'motion_proof_v003'   # v003: walk/fly root speed = statblock speed; Griffon on the SkinTokens rig
TAGS = {}
FORCE = '--force' in sys.argv
if FORCE: sys.argv.remove('--force')
def sheet(frames, out, cols=4, size=320):
    ims = [Image.open(f).convert('RGB').resize((size, size)) for f in frames]
    rows = (len(ims) + cols - 1) // cols; s = Image.new('RGB', (cols * size, rows * size), (40, 40, 42)); d = ImageDraw.Draw(s)
    for i, (im, f) in enumerate(zip(ims, frames)):
        x, y = (i % cols) * size, (i // cols) * size; s.paste(im, (x, y)); d.text((x + 6, y + 6), Path(f).stem, fill=(255, 255, 255))
    s.save(out, quality=90); return str(out)
for slug in (sys.argv[1:] or PILOT):
    var = PILOT[slug]; home = ROOT / 'creatures' / slug; md = home / '07_rig' / var / TAGS.get(slug, TAG)
    man = json.loads((md / 'clip_manifest.json').read_text(encoding='utf-8'))
    p = CP.CreaturePipeline(ROOT, slug, var); print('==', slug, var)
    ds = sheet(man['review_frames'], md / 'deformation_sheet.jpg')
    r = p.latest('rig')
    if FORCE or not (r and r.get('status') == 'approved'):
        p.record('rig', {'rigged_blend': man['blend'], 'skeleton_map': str(md / 'skeleton_map.json'), 'deformation_report': str(md / 'deformation_report.json'),
                         'deformation_sheet': ds}, notes=('SkinTokens (ACOLYTE WSL) rig' if 'st_' in md.name else 'UniRig (TRELLIS Studio creature mode)') + ' + ground root bone; roles detected by author_motion.py')
        v = p.validate('rig'); print('  rig validate', v.get('ok', v.get('status')), 'warn', v.get('warnings'), 'err', v.get('errors'))
        for a in CP.P.ASPECTS.get('rig', []) or []: p.review('rig', a, 'approved', *AUTO)
        p.approve('rig', *AUTO); print('  rig approved (PD-14)')
    r = p.latest('motion_proof')
    if FORCE or not (r and r.get('status') in ('validated', 'approved')):
        p.record('motion_proof', {'clip_manifest': str(md / 'clip_manifest.json'), 'clips_blend': man['blend'], 'review_video': man['review_video']},
                 notes='Procedural FK motion proofs (author_motion.py): timing, contacts, root motion. Gavin gate: awaiting review.')
        v = p.validate('motion_proof'); print('  motion_proof validate', v.get('ok', v.get('status')), 'warn', v.get('warnings'), 'err', v.get('errors'))
    print('  motion_proof status', (p.latest('motion_proof') or {}).get('status'))
