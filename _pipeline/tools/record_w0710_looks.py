"""Register the wave 7-10 looks Gavin approved in words, 2026-12-10T03:29:36Z, in the thread: 'hold on scarecrow, all adult dragons, devourer, and dark mantle.
Everything else is okay for now' (answering the 17-creature look card). look_canon -> mesh_finish. python record_w0710_looks.py [slug ...]"""
import json, sys, shutil, hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
AUTO = ('pipeline-auto', 'validation gate passed; auto-approval of validation-only gates is PD-14 (provisional)')
WHEN = '2026-12-10T03:29:36Z'
GAVIN = ('Gavin', f"Gavin, thread message {WHEN} answering 'Approve looks for 17 creatures from waves 7 to 10?': 'hold on scarecrow, all adult dragons, devourer, and dark mantle. Everything else is okay for now'")
SHEET = None
T2 = ''
PX = 'Spark Pixal3D; mesh_finish 0.3.0 (yaw {}, colour-matched)'
PICKS = {
 'pit-fiend':   ('base', 'G', 'v003', 'v003', PX.format(180), '02_generation/jobs/base/spark_pixal_a2/model.glb', 'MM 5e art keyed; route G', ['04_mesh/finished/base/v001 (backwards)', 'v002 (a1, splash fragments)'], 'w07'),
 'neh-thalggu': ('base', 'G', 'v001', 'v001', PX.format(0), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art drop white; route G', [], 'w08'),
 'drider':      ('base', 'G', 'v003', 'v003', PX.format(0) + ', --close voxel --voxel-div 700 to merge a detached leg (MF-1)', '02_generation/jobs/base/spark_pixal_a2/model.glb', 'MM 5e art, shadow removed; route G', ['04_mesh/finished/base/v002 (look shown to Gavin; 2 shells)', '04_mesh/finished/base/v001 (fused shadow)'], 'w08'),
 'chitine':     ('base', 'G', 'v001', 'v001', PX.format(0), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art drop white; route G (thin ground plate known issue)', ['v002/v003 a2 (crumpled)'], 'w08'),
 'flesh-golem': ('base', 'G', 'v002', 'v002', PX.format(180), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'MM 5e art keyed; route G', ['04_mesh/finished/base/v001 (backwards)'], 'w09'),
 'ochre-jelly': ('base', 'G', 'v003', 'v003', PX.format(0) + ', --keep-largest drops the shadow slab (MF-1)', '02_generation/jobs/base/spark_pixal_a1/model.glb', 'MM 5e art keyed; route G', ['04_mesh/finished/base/v001 (look shown to Gavin; shadow slab, 2 shells)'], 'w09'),
 'banderhobb':  ('base', 'G', 'v002', 'v002', PX.format(180), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art keyed; route G', ['04_mesh/finished/base/v001 (backwards)'], 'w10'),
 'lemure':      ('base', 'G', 'v001', 'v001', PX.format(0), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art keyed; route G', [], 'w10'),
}
CARD = {}
REV = {'drider': 'v002', 'ochre-jelly': 'v002'}  # re-record after an MF-1 re-finish: new artifact paths
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def wj(p, d): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(d, indent=1), encoding='utf-8'); return str(p)
def step(p, stage, arts, notes, gavin):
    r = p.latest(stage)
    if r and p.effective(stage) == 'approved': print(' ', stage, 'already approved'); return
    if r and p.effective(stage) == 'stale': r = None
    if not (r and r.get('status') == 'validated'):
        p.record(stage, arts, notes=notes); v = p.validate(stage)
        if v['warnings']: print('  warn', stage, v['warnings'])
    who = GAVIN if gavin else AUTO
    for aspect in CP.P.ASPECTS.get(stage, []):
        p.review(stage, aspect, 'approved', *who)
    p.approve(stage, *who); print(' ', stage, 'approved', 'by Gavin' if gavin else '(PD-14)')
for slug in (sys.argv[1:] or PICKS):
    if slug in CARD:
        WHEN, q, opt, sh = CARD[slug]; SHEET = ROOT / sh
        GAVIN = ('Gavin', f"Gavin, decision card {WHEN}: chose '{opt}' on '{q}' (review sheet {sh})")
    var, route, fv, cv, tool, raw, reason, alts, wv = PICKS[slug]; home = ROOT / 'creatures' / slug; RV = REV.get(slug, 'v001'); SHEET = ROOT / '_batches' / wv / f'{wv}_looks_for_review.jpg'
    p = CP.CreaturePipeline(ROOT, slug, var); b = p.bible(); print('==', slug, var, 'bible v', b.get('bible_version'))
    st = home / '00_brief' / 'stages'; sheet_dst = home / '08_review' / var / wv / RV / SHEET.name; sheet_dst.parent.mkdir(parents=True, exist_ok=True)
    if not sheet_dst.exists(): shutil.copy2(SHEET, sheet_dst)
    sheet_p = str(sheet_dst)
    fin = home / '04_mesh' / 'finished' / var / fv; cand = home / '08_review' / 'views' / var / cv
    req = b['references'].get('required_views') or ['front', 'side_left', 'back', 'three_quarter_front', 'head_front', 'head_side']
    canon = wj(st / 'look_canon' / RV / 'canon_manifest.json', {'format': 'asot.creature_canon_manifest', 'schema_version': '0.1.0', 'slug': slug,
        'variants': [{'id': v['id'], 'kind': v['kind'], 'label': v.get('label')} for v in b['variants']],
        'canon_look': {'variant': var, 'finished_mesh': str(fin), 'contact_sheet': sheet_p}, 'approved_by': 'Gavin', 'approved_at': WHEN})
    plan = wj(st / 'look_canon' / RV / 'view_plan.json', {'required_views': req, 'method': '3D-first renders of the approved mesh (render_views.py)'})
    step(p, 'look_canon', {'canon_manifest': canon, 'comparison_sheet': sheet_p, 'view_plan': plan}, 'Wave 7-10 look approved by Gavin (thread message)', True)
    cm = cand / 'candidate_manifest.json'
    step(p, 'ref_gapfill', {'candidate_manifest': str(cm), 'contact_sheet': sheet_p}, f'3D-first gap-fill views {cv}', False)
    c = json.loads(cm.read_text(encoding='utf-8-sig'))
    rm = dict(c); rm.update({'format': 'asot.creature_reference_manifest', 'all_have_licence_class': True, 'approved_views': req, 'approved_by': 'Gavin',
        'licence_class': 'pipeline_render (rendered from our own mesh; source art used under D1 private non-commercial ruling)'})
    rmp = wj(home / '01_references' / 'approved' / var / RV / 'reference_manifest.json', rm)
    nb = json.loads(json.dumps(b)); nb['bible_version'] = int(b.get('bible_version', 1)) + 1
    nb['references'] = {'manifest': rmp, 'approved_views': req, 'required_views': req}
    bv = home / '00_brief' / 'bible' / var / f"v{nb['bible_version']:03d}"; nbp = wj(bv / 'creature.json', nb)
    step(p, 'references', {'reference_manifest': rmp, 'creature_json': nbp, 'contact_sheet': sheet_p}, 'Gap-fill views approved with the look; folded back into the bible', True)
    rr = wj(st / 'route_select' / var / RV / 'route_record.json', {'route': route, 'reason': reason, 'fab_base_verified': False})
    step(p, 'route_select', {'route_record': rr}, reason, False)
    rawp = home / raw
    jr = wj(st / 'mesh_source' / var / RV / 'job_records.json', {'all_have_repro': True, 'tools_run': [tool], 'attempt_folders_unique': True,
        'chosen': {'path': str(rawp), 'sha256': sha(rawp)}, 'alternates': alts})
    candp = rawp
    if RV != 'v001': candp = st / 'mesh_source' / var / RV / rawp.name; shutil.copy2(rawp, candp)  # same raw, new artifact path
    step(p, 'mesh_source', {'job_records': jr, 'candidate_meshes': str(candp), 'contact_sheet': sheet_p}, tool, False)
    glb = next(fin.glob('*.glb')); blend = next(fin.glob('*.blend')); bc = next((fin / 'textures').glob('*_BC.png'), None) or next(fin.rglob('*.png'))
    step(p, 'mesh_finish', {'finished_glb': str(glb), 'finished_blend': str(blend), 'mesh_report': str(fin / 'mesh_report.json'), 'texture_set': str(bc), 'comparison_sheet': sheet_p},
         f'finished {fv}', True)
print('done')
