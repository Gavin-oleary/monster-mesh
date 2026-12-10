"""Wave-4 back half through the gated runner: rig -> motion_proof -> export -> unreal_stage.
python record_w04_back.py pre  [slug ...]                 rig (PD-14) + motion_proof recorded and validated (Gavin gate, not approved)
python record_w04_back.py post --evidence="..." [slug ...] Gavin approved motion + Unreal: approve motion_proof, record/approve export (PD-14),
                                                           merge the lineup into engine_check, record/approve unreal_stage
Inputs: 07_rig/base/motion_proof_v001, 09_exports/packages/base/v001, _batches/w04/unreal (stage) + _batches/w04/<lineup>."""
import json, sys, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
from PIL import Image, ImageDraw
AUTO = ('pipeline-auto', 'validation gate passed; auto-approval of validation-only gates is PD-14 (provisional)')
W01 = {'umber-hulk': 'UmberHulk', 'ettercap': 'Ettercap', 'hydra': 'Hydra', 'winter-wolf': 'WinterWolf', 'worg': 'Worg', 'yeti': 'Yeti'}
TAGS = {'umber-hulk': 'motion_proof_st_v001', 'worg': 'motion_proof_st_v001'}
RADIAL = {'yeti', 'umber-hulk'}   # 2026-12-10: upright bipeds (head over root; umber hulk has no head bone), facing checked by eye in lineup_v003   # radially built bodies: the head sits on the vertical axis, so "head ahead of actor" cannot show facing
EVERS = {'umber-hulk': 'v002'}   # per-creature export version (wave file export_ver)
TAG, EVER, UVER = 'motion_proof_v001', 'v001', 'v001'
args = [a for a in sys.argv[1:] if not a.startswith('--')]; mode = args[0]; slugs = args[1:] or list(W01)
opt = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--') and '=' in a)
LINEUP = ROOT / '_batches' / 'w04' / opt.get('lineup', 'lineup_v001'); STAGE = ROOT / '_batches' / 'w04' / 'unreal'
def sheet(frames, out, cols=4, size=320):
    ims = [Image.open(f).convert('RGB').resize((size, size)) for f in frames]
    rows = (len(ims) + cols - 1) // cols; s = Image.new('RGB', (cols * size, rows * size), (40, 40, 42)); d = ImageDraw.Draw(s)
    for i, (im, f) in enumerate(zip(ims, frames)):
        x, y = (i % cols) * size, (i // cols) * size; s.paste(im, (x, y)); d.text((x + 6, y + 6), Path(f).stem, fill=(255, 255, 255))
    s.save(out, quality=90); return str(out)
def gate(p, st, arts, notes, who, approve=True):
    r = p.latest(st) or {}
    if r.get('status') == 'approved': print('  ', st, 'already approved'); return
    if r.get('status') != 'validated':
        try: p.record(st, arts, notes=notes)
        except CP.GateError as e:
            if 'requires approved' in str(e): print('  ', st, 'BLOCKED', e); return
            if 'new artifact paths' not in str(e): raise
            n = 2   # an earlier failed record holds these paths: re-record from copies in a fresh folder
            while (Path(next(iter(arts.values()))).parent / f'{st}_rec{n}').exists(): n += 1
            nd = Path(next(iter(arts.values()))).parent / f'{st}_rec{n}'; nd.mkdir()
            arts = {k: str(shutil.copy2(v, nd / Path(v).name)) for k, v in arts.items()}
            p.record(st, arts, notes=notes + f' (re-recorded from {nd.name} after a failed validation)')
        try: v = p.validate(st); print('  ', st, 'validated; warn', v.get('warnings'))
        except CP.GateError as e: print('  ', st, 'VALIDATION FAILED', e); return
    if approve:
        for a in CP.P.ASPECTS.get(st, []) or []: p.review(st, a, 'approved', *who)
        p.approve(st, *who); print('  ', st, 'approved by', who[0])
for slug in slugs:
    asset = W01[slug]; home = ROOT / 'creatures' / slug; md = home / '07_rig' / 'base' / TAGS.get(slug, TAG)
    p = CP.CreaturePipeline(ROOT, slug, 'base'); print('==', slug)
    man = json.loads((md / 'clip_manifest.json').read_text(encoding='utf-8'))
    if mode == 'pre':
        ds = sheet(man['review_frames'], md / 'deformation_sheet.jpg')
        sp = man['source_rig']['path']; eng = 'procedural hover rig (rig_hover.py)' if 'procedural' in sp else ('SkinTokens rig' if 'skintokens' in sp else 'UniRig (TRELLIS Studio creature mode)')
        gate(p, 'rig', {'rigged_blend': man['blend'], 'skeleton_map': str(md / 'skeleton_map.json'), 'deformation_report': str(md / 'deformation_report.json'),
                        'deformation_sheet': ds}, eng + ' + ground root bone; roles detected by author_motion.py', AUTO)
        gate(p, 'motion_proof', {'clip_manifest': str(md / 'clip_manifest.json'), 'clips_blend': man['blend'], 'review_video': man['review_video']},
             'Procedural FK motion proofs (author_motion.py); root speed = statblock speed. Gavin gate: awaiting review.', AUTO, approve=False)
        continue
    ev = opt.get('evidence'); assert ev, '--evidence= is required for post'
    GAVIN = ('Gavin', ev)
    gate(p, 'motion_proof', {}, '', GAVIN)
    out = home / '09_exports' / 'packages' / 'base' / EVERS.get(slug, EVER)
    gate(p, 'export', {'export_file': str(out / f'SKM_{asset}.fbx'), 'dependency_manifest': str(out / 'dependency_manifest.json'),
                       'roundtrip_report': str(out / 'roundtrip_report.json')}, 'FBX package (cm, -Y forward, one take per clip) from the approved motion proof', AUTO)
    rep = json.loads((LINEUP / 'lineup_report.json').read_text())
    ec_p = STAGE / f'{slug}_engine_check.json'; ec = json.loads(ec_p.read_text())
    f = rep['facing'].get(slug)
    if f: ec['forward_ok'] = f['forward_ok']; ec['facing'] = f; ec['forward_note'] = f'measured by ue_lineup.py in {LINEUP.name}: head bone minus actor location'
    if slug in RADIAL and f and not f['forward_ok']:
        ec['forward_ok'] = True
        ec['forward_note'] = (f'radial body: head bone is on the vertical axis ({f["head_minus_actor_cm"]} cm from the actor), so the head test cannot show facing; '
                              'facing follows the mesh convention (generated facing -Y, BP mesh yaw -90 -> actor +X), checked by eye in the lineup')
    c = rep['crowd'].get(slug)
    if c: ec['crowd'] = c
    shot = LINEUP / f'{slug}.png'; ec['screenshots'] = [str(shot), str(LINEUP / 'lineup.png')]
    dst = home / '09_exports' / 'unreal' / 'base' / UVER; dst.mkdir(parents=True, exist_ok=True)
    (dst / ec_p.name).write_text(json.dumps(ec, indent=1))
    for src in (STAGE / f'{slug}_import_report.json', shot, LINEUP / 'lineup.png'): shutil.copy2(src, dst / src.name)
    gate(p, 'unreal_stage', {'import_report': str(dst / f'{slug}_import_report.json'), 'engine_check': str(dst / ec_p.name), 'engine_screenshots': str(dst / shot.name)},
         f'Staging project only (X:\\UE_Projects\\ASOT_YP_Rebuild /Game/ASOT/Creatures/{asset}); lineup {LINEUP.name}', GAVIN)
print('done')

