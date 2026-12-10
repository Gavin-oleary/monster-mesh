"""Statblock pins by creature name (read-only over the Dnd-Engine 5etools bestiary).
python make_pins.py --bestiary-dir D:\\AI\\Dnd-Engine\\KB\\CREATURE\\_5etools_json --out pins.json "Ogre" "Brown Bear" ...
Same format as phase0/pilot_statblock_pins.json: one row per book entry with that exact name (case-insensitive), entries that are
_copy stubs flagged. Order: MM, XMM, MPMM, then the rest alphabetically, so the first row is the primary statblock."""
import argparse, hashlib, json
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument('--bestiary-dir', required=True); ap.add_argument('--out', required=True); ap.add_argument('names', nargs='+'); a = ap.parse_args()
canon = lambda e: hashlib.sha256(json.dumps(e, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()
ORDER = {'MM': 0, 'XMM': 1, 'MPMM': 2}
want = {n.lower(): n for n in a.names}; rows = []
for f in sorted(Path(a.bestiary_dir).glob('bestiary_*.json')):
    raw = f.read_bytes(); fsha = hashlib.sha256(raw).hexdigest()
    for i, e in enumerate(json.loads(raw).get('monster', [])):
        n = (e.get('name') or '').lower()
        if n not in want: continue
        size = e.get('size') or []; typ = e.get('type'); typ = typ.get('type') if isinstance(typ, dict) else typ
        typ = typ.get('choose', [typ])[0] if isinstance(typ, dict) else typ
        cr = e.get('cr'); cr = cr.get('cr') if isinstance(cr, dict) else cr
        rows.append({'creature': want[n], 'source': e.get('source'), 'file': f.name, 'file_sha256': fsha, 'pointer': f'/monster/{i}',
                     'statblock_sha256': canon(e), 'size': size, 'type': typ, 'cr': cr, 'hasFluff': bool(e.get('hasFluff')),
                     'hasFluffImages': bool(e.get('hasFluffImages')), 'copy': '_copy' in e})
rows = [r for r in rows if not r['copy']] + [r for r in rows if r['copy']]
rows.sort(key=lambda r: (r['creature'], r['copy'], ORDER.get(r['source'], 9), r['source']))
Path(a.out).write_text(json.dumps(rows, indent=1), encoding='utf-8')
for n in a.names:
    rs = [r for r in rows if r['creature'] == n]
    print(n, '->', ', '.join(f"{r['source']}{'(copy)' if r['copy'] else ''}" for r in rs) or 'NOT FOUND')
