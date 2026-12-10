# List not-yet-started candidates (tier A/B) with type, size, best image (Claude 2026-12-10).
import csv, os, re, sys
idx = 'Z:/creatures-monsters/_master_index/creature_master_index.csv'
done = set(os.listdir('Z:/creatures-monsters/_pipeline/creatures'))
f = open(idx, encoding='utf-8-sig'); f.readline(); rows = list(csv.DictReader(f))
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
tiers = sys.argv[1].split(',') if len(sys.argv) > 1 else ['A', 'B']
skip_types = ('humanoid',)
seen = set()
for r in rows:
    t = r.get('tier') or r.get('image_tier') or ''
    if t not in tiers:
        continue
    s = slug(r.get('model') or '')
    if s in done or s in seen or r.get('pipeline') != 'Creature model':
        continue
    ct = (r.get('creature_type') or '').lower()
    if any(k in ct for k in skip_types):
        continue
    seen.add(s)
    print(t, s, '|', ct, '|', r.get('size'), '|', r.get('image_folder'), '|', r.get('best_image'), r.get('best_short_side'), '| wdmm', r.get('in_wdmm'), '| clean', r.get('clean_candidates'))
print('LEFT', len(seen))
