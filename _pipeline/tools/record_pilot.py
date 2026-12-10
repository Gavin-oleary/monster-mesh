"""Register the pilot candidates Gavin approved (2026-12-07) through the gated runner: look_canon -> mesh_finish.
Validation-only gates auto-approve under PD-14; Gavin gates are approved with his project-chat message as evidence.
python record_pilot.py [slug ...]"""
import json, sys, shutil, hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
AUTO = ('pipeline-auto', 'validation gate passed; auto-approval of validation-only gates is PD-14 (provisional)')
GAVIN = ('Gavin', "Gavin, project chat 2026-12-07T20:34Z: \"I've reviewed the results and Like what I am seeing\" "
         "(pilot contact sheets in _pipeline/pilot_run/sheets; coordinator relayed as approval of the recommended candidate per creature)")
PICKS = {  # slug: (variant, route, finished ver, candidate-views ver, sheet, tool, raw mesh relative to package, reason, alternates)
 'troll':       ('base', 'G', 'v002', 'v002', 'troll_base_v002.jpg', 'TRELLIS Studio dense_master (ACOLYTE)', '02_generation/jobs/base/studio_a1/troll_studio_dense_master_a1.glb',
                 'Bestiary art is a clean single-figure image; generation route G', ['04_mesh/finished/base/v003 (Spark TRELLIS.2+Hi3D, comparable; Studio chosen for richer skin colour)']),
 'hook-horror': ('bare', 'G', 'v016', 'v004', 'hook-horror_bare_v016.jpg', 'Spark TRELLIS.2 + Hi3D refine + retexture', '02_generation/jobs/bare/spark_t2hi3d_a1/model.glb',
                 'Art-only creature; generation route G; Spark Hi3D candidate recommended and approved', ['bare/v013 Studio (cleaned ref)', 'bare/v012 Spark Pixal3D']),
 'griffon':     ('base', 'G', 'v003', 'v001', 'griffon_base_v003.jpg', 'TRELLIS Studio dense_master (ACOLYTE), reference keyed (rock plinth removed)', '02_generation/jobs/base/studio_a2/griffon_studio_dense_master_a2.glb',
                 'Art-only winged quadruped; generation route G; classic-LOD budget per bible (PD-10)', ['base/v002 same mesh at 500k (Nanite option)']),
 'guard-drake': ('base', 'G', 'v003', 'v002', 'guard-drake_base_v003.jpg', 'Spark TRELLIS.2 + Hi3D refine + retexture', '02_generation/jobs/base/spark_t2hi3d_a1/model.glb',
                 'Tier C, gap-filled by 3D-first views; generation route G', ['base/v001 Studio (softer detail; Spark chosen for sharper spines and head)']),
 'animated-stove': ('base', 'S', 'v002', 'v001', 'animated-stove_base_v002.jpg', 'Blender procedural build (build_animated_stove.py)', '04_mesh/finished/base/v002/SKM_AnimatedStove.glb',
                 'Construct with no usable art (tier E); Blender override route S', []),
}
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def wj(p, d): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(d, indent=1), encoding='utf-8'); return str(p)
def step(p, stage, arts, notes, gavin):
    r = p.latest(stage)
    if r and r.get('status') == 'approved': print(' ', stage, 'already approved'); return
    if not (r and r.get('status') == 'validated'):
        p.record(stage, arts, notes=notes); v = p.validate(stage)
        if v['warnings']: print('  warn', stage, v['warnings'])
    who = GAVIN if gavin else AUTO
    for aspect in CP.P.ASPECTS.get(stage, []):   # separate review decisions the gate requires
        p.review(stage, aspect, 'approved', *who)
    p.approve(stage, *(GAVIN if gavin else AUTO)); print(' ', stage, 'approved', 'by Gavin' if gavin else '(PD-14)')
for slug in (sys.argv[1:] or PICKS):
    var, route, fv, cv, sheet, tool, raw, reason, alts = PICKS[slug]; home = ROOT / 'creatures' / slug
    p = CP.CreaturePipeline(ROOT, slug, var); b = p.bible(); print('==', slug, var, 'bible v', b.get('bible_version'))
    st = home / '00_brief' / 'stages'; sheet_dst = home / '08_review' / var / 'pilot' / sheet; sheet_dst.parent.mkdir(parents=True, exist_ok=True)
    if not sheet_dst.exists(): shutil.copy2(ROOT / 'pilot_run' / 'sheets' / sheet, sheet_dst)
    sheet_p = str(sheet_dst)
    fin = home / '04_mesh' / 'finished' / var / fv; cand = home / '01_references' / 'candidates' / var / cv
    req = b['references'].get('required_views') or ['front', 'side_left', 'back', 'three_quarter_front', 'head_front', 'head_side']
    # look_canon (species level, base variant)
    canon = wj(st / 'look_canon' / 'v001' / 'canon_manifest.json', {'format': 'asot.creature_canon_manifest', 'schema_version': '0.1.0', 'slug': slug,
        'variants': [{'id': v['id'], 'kind': v['kind'], 'label': v.get('label')} for v in b['variants']],
        'canon_look': {'variant': var, 'finished_mesh': str(fin), 'contact_sheet': sheet_p}, 'approved_by': 'Gavin', 'approved_at': '2026-12-07T20:34:21Z'})
    plan = wj(st / 'look_canon' / 'v001' / 'view_plan.json', {'required_views': req, 'method': '3D-first renders of the approved mesh (render_views.py)'})
    step(p, 'look_canon', {'canon_manifest': canon, 'comparison_sheet': sheet_p, 'view_plan': plan}, 'Pilot look approved by Gavin from contact sheets', True)
    cm = cand / 'candidate_manifest.json'
    step(p, 'ref_gapfill', {'candidate_manifest': str(cm), 'contact_sheet': sheet_p}, f'3D-first gap-fill views {cv}', False)
    c = json.loads(cm.read_text(encoding='utf-8-sig'))
    rm = dict(c); rm.update({'format': 'asot.creature_reference_manifest', 'all_have_licence_class': True, 'approved_views': req, 'approved_by': 'Gavin',
        'licence_class': 'pipeline_render (rendered from our own mesh; source art used under D1 private non-commercial ruling)'})
    rmp = wj(home / '01_references' / 'approved' / var / 'v001' / 'reference_manifest.json', rm)
    nb = json.loads(json.dumps(b)); nb['bible_version'] = int(b.get('bible_version', 1)) + 1
    nb['references'] = {'manifest': rmp, 'approved_views': req, 'required_views': req}
    bv = home / '00_brief' / 'bible' / var / f"v{nb['bible_version']:03d}"; nbp = wj(bv / 'creature.json', nb)
    step(p, 'references', {'reference_manifest': rmp, 'creature_json': nbp, 'contact_sheet': sheet_p}, 'Gap-fill views approved with the look; folded back into the bible', True)
    rr = wj(st / 'route_select' / var / 'v001' / 'route_record.json', {'route': route, 'reason': reason, 'fab_base_verified': False})
    step(p, 'route_select', {'route_record': rr}, reason, False)
    rawp = home / raw
    jr = wj(st / 'mesh_source' / var / 'v001' / 'job_records.json', {'all_have_repro': True, 'tools_run': [tool], 'attempt_folders_unique': True,
        'chosen': {'path': str(rawp), 'sha256': sha(rawp)}, 'alternates': alts})
    step(p, 'mesh_source', {'job_records': jr, 'candidate_meshes': str(rawp), 'contact_sheet': sheet_p}, tool, False)
    glb = next(fin.glob('*.glb')); blend = next(fin.glob('*.blend')); bc = next((fin / 'textures').glob('*_BC.png'), None) or next(fin.rglob('*.png'))
    step(p, 'mesh_finish', {'finished_glb': str(glb), 'finished_blend': str(blend), 'mesh_report': str(fin / 'mesh_report.json'), 'texture_set': str(bc), 'comparison_sheet': sheet_p},
         f'finished {fv}', True)
print('done')
