import csv, os, re
idx = 'Z:/creatures-monsters/_master_index/creature_master_index.csv'
done = set(os.listdir('Z:/creatures-monsters/_pipeline/creatures'))
f = open(idx, encoding='utf-8-sig'); f.readline(); rows = list(csv.DictReader(f))
print(list(rows[0].keys())[:30])
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
seen = set()
for r in rows:
    t = r.get('tier') or r.get('image_tier') or ''
    if t != 'A':
        continue
    name = r.get('model') or r.get('model_name') or r.get('name')
    s = slug(name)
    if s in done or s in seen:
        continue
    seen.add(s)
    print(s, '|', r.get('pipeline', ''), '|', r.get('folder', '') or r.get('source_folder', ''))
print('LEFT', len(seen))
