from pathlib import Path
H = Path(__file__).resolve().parent
src = (H / 'record_w04_looks.py').read_text(encoding='utf-8')
head, rest = src.split("PICKS = {", 1)
_, tail = rest.split("CARD = {}", 1)
new_head = '''"""Register the wave 7-10 looks Gavin approved in words, 2026-12-10T03:29:36Z, in the thread: 'hold on scarecrow, all adult dragons, devourer, and dark mantle.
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
'''
picks = '''PICKS = {
 'pit-fiend':   ('base', 'G', 'v003', 'v003', PX.format(180), '02_generation/jobs/base/spark_pixal_a2/model.glb', 'MM 5e art keyed; route G', ['04_mesh/finished/base/v001 (backwards)', 'v002 (a1, splash fragments)'], 'w07'),
 'neh-thalggu': ('base', 'G', 'v001', 'v001', PX.format(0), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art drop white; route G', [], 'w08'),
 'drider':      ('base', 'G', 'v002', 'v002', PX.format(0), '02_generation/jobs/base/spark_pixal_a2/model.glb', 'MM 5e art, shadow removed; route G', ['04_mesh/finished/base/v001 (fused shadow)'], 'w08'),
 'chitine':     ('base', 'G', 'v001', 'v001', PX.format(0), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art drop white; route G (thin ground plate known issue)', ['v002/v003 a2 (crumpled)'], 'w08'),
 'flesh-golem': ('base', 'G', 'v002', 'v002', PX.format(180), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'MM 5e art keyed; route G', ['04_mesh/finished/base/v001 (backwards)'], 'w09'),
 'ochre-jelly': ('base', 'G', 'v001', 'v001', PX.format(0), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'MM 5e art keyed; route G (small shadow slab known issue)', [], 'w09'),
 'banderhobb':  ('base', 'G', 'v002', 'v002', PX.format(180), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art keyed; route G', ['04_mesh/finished/base/v001 (backwards)'], 'w10'),
 'lemure':      ('base', 'G', 'v001', 'v001', PX.format(0), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art keyed; route G', [], 'w10'),
}
CARD = {}'''
tail = tail.replace("    var, route, fv, cv, tool, raw, reason, alts = PICKS[slug]; home = ROOT / 'creatures' / slug",
  "    var, route, fv, cv, tool, raw, reason, alts, wv = PICKS[slug]; home = ROOT / 'creatures' / slug; SHEET = ROOT / '_batches' / wv / f'{wv}_looks_for_review.jpg'")
tail = tail.replace("/ 'w04' / SHEET.name", "/ wv / SHEET.name").replace('Wave-4 look approved by Gavin (decision card)', 'Wave 7-10 look approved by Gavin (thread message)')
assert 'wv = PICKS' in tail and '/ wv / SHEET.name' in tail
(H / 'record_w0710_looks.py').write_text(new_head + picks + tail, encoding='utf-8')
print('ok')
