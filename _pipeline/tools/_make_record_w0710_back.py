"""Make record_w0710_back.py from record_w04_back.py (Claude 2026-12-10)."""
import re
from pathlib import Path
T = Path(r'Z:\creatures-monsters\_pipeline\tools')
src = (T / 'record_w04_back.py').read_text(encoding='utf-8')
lines = src.splitlines(keepends=True); out = []
for l in lines:
    if l.startswith('W01 = '): l = "W01 = {'pit-fiend': 'PitFiend', 'neh-thalggu': 'NehThalggu', 'chitine': 'Chitine', 'flesh-golem': 'FleshGolem', 'banderhobb': 'Banderhobb', 'lemure': 'Lemure', 'drider': 'Drider', 'ochre-jelly': 'OchreJelly'}\n"
    elif l.startswith('TAGS = '): l = 'TAGS = {}\n'
    elif l.startswith('RADIAL = '): l = 'RADIAL = set()\n'
    elif l.startswith('EVERS = '): l = 'EVERS = {}\n'
    out.append(l)
t = ''.join(out).replace("'_batches' / 'w04'", "'_batches' / 'w0710'").replace('_batches/w04', '_batches/w0710').replace('record_w04_back', 'record_w0710_back').replace('Wave-4', 'Wave 7-10')
assert "'PitFiend'" in t and "'w04'" not in t
(T / 'record_w0710_back.py').write_text(t, encoding='utf-8'); print('ok')
