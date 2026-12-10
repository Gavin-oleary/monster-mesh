"""List not-yet-started non-humanoid creatures in tiers A/B with their best image (Claude 2026-12-10).
python _left_nonhuman.py [A,B]"""
import csv, os, re, sys
idx = 'Z:/creatures-monsters/_master_index/creature_master_index.csv'
done = set(os.listdir('Z:/creatures-monsters/_pipeline/creatures'))
tiers = (sys.argv[1] if len(sys.argv) > 1 else 'A,B').split(',')
f = open(idx, encoding='utf-8-sig'); f.readline(); rows = list(csv.DictReader(f))
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
seen = set(); n = 0
for r in rows:
    t = r.get('tier') or r.get('image_tier') or ''
    if t not in tiers: continue
    ct = (r.get('creature_type') or '').lower()
    if 'humanoid' in ct: continue
    s = slug(r.get('model') or '')
    if not s or s in done or s in seen: continue
    seen.add(s); n += 1
    print(t, s, '|', ct, '|', r.get('size', ''), '|', r.get('image_folder', ''), '|', r.get('best_image', ''), '|', r.get('clean_candidates', '')[:80])
print('LEFT', n)
