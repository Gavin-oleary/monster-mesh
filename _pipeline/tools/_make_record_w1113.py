# Build record_w1113_looks.py from record_w0710_looks.py (Claude 2026-12-10).
import re, shutil
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = H.parent
src = (H / 'record_w0710_looks.py').read_text(encoding='utf-8')
head, rest = src.split('PICKS = {', 1)
_, tail = rest.split('REV = {', 1)
tail = 'REV = {' + tail
head = re.sub(r'^""".*?"""', '"""Register the wave 11-13 looks Gavin approved in words, 2026-12-10T05:56:36Z, in the thread: \'hold everything in the 1111_13 list except elephant and horse\'\n(answering the 9-creature look card). Approved: horse, elephant. look_canon -> mesh_finish. python record_w1113_looks.py [slug ...]"""', head, count=1, flags=re.S)
head = re.sub(r"WHEN = '[^']*'", "WHEN = '2026-12-10T05:56:36Z'", head)
head = re.sub(r"GAVIN = \(.*?\)\n", "GAVIN = ('Gavin', f\"Gavin, thread message {WHEN} after choosing 'Hold some, I\\'ll name them' on 'Approve these nine looks from waves 11 to 13?': 'hold everything in the 1111_13 list except elephant and horse'\")\n", head, count=1, flags=re.S)
picks = '''PICKS = {
 'horse':    ('base', 'G', 'v002', 'v002', PX.format(90), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art keyed; route G', ['04_mesh/finished/base/v001 (lay along X)'], 'w11'),
 'elephant': ('base', 'G', 'v002', 'v002', PX.format(-90), '02_generation/jobs/base/spark_pixal_a1/model.glb', 'art keyed (_pale_key); route G', ['04_mesh/finished/base/v001 (lay along X)'], 'w12'),
}
CARD = {}
'''
tail = re.sub(r"REV = \{[^}]*\}", "REV = {}", tail, count=1)
tail = tail.replace("SHEET = ROOT / '_batches' / wv / f'{wv}_looks_for_review.jpg'", "SHEET = ROOT / '_batches' / 'w11' / 'review' / 'w11_13_looks_for_review.jpg'")
tail = tail.replace('Wave 7-10 look approved by Gavin (thread message)', 'Wave 11-13 look approved by Gavin (thread message)')
assert "'w11' / 'review'" in tail and 'REV = {}' in tail
(H / 'record_w1113_looks.py').write_text(head + picks + tail, encoding='utf-8')
print('ok')
