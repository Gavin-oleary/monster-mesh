"""Build the master creature index (read-only over Z:\\creatures-monsters).
Writes creature_master_index.csv/.json + tier_counts.csv next to this script.
Inputs: FR_Creature_Model_List_2026-11-19.xlsx (Models, Statblock pairing), per-folder manifest.csv,
_review/ folders, and Fab type coverage from fab-asset-index/gaps_by_type.csv (embedded below)."""
import csv, json, os, re, collections, datetime, statistics
import openpyxl
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.dirname(os.path.abspath(__file__))
XLSX = 'FR_Creature_Model_List_2026-11-19.xlsx'
FMT, VER = 'asot.creature_master_index', '1.0.0'
TODAY = datetime.date.today().isoformat()
USABLE, HIRES = 512, 768   # short-side px thresholds (heuristic)
IMG = re.compile(r'\.(jpe?g|png|webp|gif|bmp)$', re.I)
VIEW_KW = re.compile(r'turnaround|model sheet|front|side view|profile|back view|rear|three.quarter|3/4', re.I)
CLEAN_KW = re.compile(r'monster manual|monstrous (manual|compendium)|bestiary|fiend folio|- ?p\d+|miniature|\bmini\b|figur', re.I)
SCENE_KW = re.compile(r'battle|fight|attack|vs\.?|versus|cover|party|group|scene|map|token', re.I)

# Fab base coverage by creature type (from /mnt/project-files/fab-asset-index/gaps_by_type.csv, 2026-12-05)
TYPE_COVER = {'monstrosity':'partial','construct':'none','undead':'thin','beast':'partial','fiend':'thin',
  'dragon':'thin','aberration':'thin','giant':'partial','elemental':'thin','humanoid':'partial','fey':'none',
  'plant':'none','celestial':'none','ooze':'none','unknown':'unmapped'}
# Name-pattern guesses at a specific Fab base mesh (from fab-asset-index README / creature_assets.csv). GUESSES.
FAB_RULES = [
 (r'faerie dragon|pseudodragon', None),
 (r'dragon|drake|wyrmling|wyvern|dracolich', 'DwarvenCitadel SKM_Dragon (only rigged dragon, 2 anims)'),
 (r'\bbear\b|bear$', 'Animals_Warrior Bear'),
 (r'\bbull\b|\box\b|aurochs|cattle|bison', 'Animals_Warrior Bull'),
 (r'crocodile|alligator', 'Animals_Warrior Crocodile'),
 (r'elephant|mammoth|mastodon', 'Animals_Warrior Elephant'),
 (r'\bhorse|warhorse|pony|\bmule|nightmare|unicorn|pegasus|zebra', 'DarkMedieval horse (body only for magical equines)'),
 (r'\brats?\b|wererat|ratling', 'DarkMedieval rat'),
 (r'spider|ettercap|drider', 'Creatures_Pack Spider'),
 (r'\btroll', 'Creatures_Pack Troll'),
 (r'giant$|\bogre|cyclops|ettin|fomorian|oni\b|verbeeg', 'Creatures_Pack Titan (humanoid giant proxy)'),
 (r'earth elemental|galeb duhr|xorn|stone golem', 'Creatures_Pack Rock'),
 (r'\bant\b|beetle|wasp|\bbee\b|centipede|mantis|ankheg|kruthik|scorpion|tick|insect|fly$', 'Insects_Pack / Creatures_Pack Insect,Bug'),
 (r'\bdog\b|hound|\bwolf|jackal|mastiff|worg|hyena|warg', 'Creatures_Pack Ripper_dog (canine proxy)'),
 (r'demon|devil|fiend|balor|glabrezu|hezrou|vrock|nalfeshnee|marilith|pit fiend|barbazu|rakshasa', 'Creatures_Pack Daemon/Horned (fiend proxy); Sculptiq infernal line owned not downloaded'),
 (r'skeleton|zombie|ghoul|ghast|mummy|wight', 'Skeleton boss BP + MorbidMotions zombie anims'),
 (r'shark|eel|aboleth|kraken|sea serpent|fish', 'Monsters_Underwater_Pack (loose fit)'),
 (r'pangolin|armadillo|bulette', 'Creatures_Pack Pangolin/Shell'),
]
def fab_guess(name, pipeline, ctype):
    n = name.lower()
    for pat, base in FAB_RULES:
        if re.search(pat, n):
            return (base, 'name-pattern guess') if base else (None, 'no base')
    if pipeline != 'Creature model':
        return ('MetaHuman / NPC_Characters_Pack body (character pipeline)', 'pipeline rule')
    cov = TYPE_COVER.get(ctype, 'unmapped')
    if cov in ('partial', 'thin'):
        return (f'type-level only ({ctype}: {cov}); see gaps_by_type.csv', 'type coverage')
    return (None, f'type coverage {cov}')

def num(x):
    try: return int(x)
    except: return 0

os.chdir(ROOT)
wb = openpyxl.load_workbook(XLSX, read_only=True)
H = None; models = []
for r in wb['Models'].iter_rows(values_only=True):
    if H is None: H = r; continue
    if r[0]: models.append(dict(zip(H, r)))
SH = None; sbt = collections.defaultdict(collections.Counter)
for r in wb['Statblock pairing'].iter_rows(values_only=True):
    if SH is None: SH = r; continue
    d = dict(zip(SH, r))
    et = str(d['Engine type'] or 'unknown').strip().lower()
    if et.startswith('{'): et = '/'.join(re.findall(r"'(\w+)'", et)[1:]) or 'mixed'  # 5etools {'choose': [...]}
    if d['Model']: sbt[d['Model']][et] += 1

# manifests: index by model (rows of _manifest_all carry model + wiki_page; per-folder manifest is the same data)
man = collections.defaultdict(list)
for r in csv.DictReader(open('_manifest_all.csv', encoding='utf-8')):
    man[r['model']].append(r)
folders = {d for d in os.listdir('.') if os.path.isdir(d) and not d.startswith('_')}

out = []
for m in models:
    name = m['Model']; pipe = m['Pipeline']; rows = man.get(name, [])
    folder = name if name in folders else ''
    present = set(os.listdir(name)) if folder else set()
    revdir = os.path.join(name, '_review')
    rev_files = [f for f in os.listdir(revdir) if IMG.search(f)] if folder and os.path.isdir(revdir) else []
    kept = [r for r in rows if r['status'] == 'kept' and r['file'] in present]
    missing_kept = sum(1 for r in rows if r['status'] == 'kept' and r['file'] not in present)
    ss = lambda r: min(num(r['width']), num(r['height']))
    usable = [r for r in kept if ss(r) >= USABLE]
    hires = [r for r in kept if ss(r) >= HIRES]
    ed = collections.Counter(r['edition'] for r in usable if r['edition'])
    top_ed, top_ed_n = (ed.most_common(1)[0] if ed else ('', 0))
    views = [r['file'] for r in kept if VIEW_KW.search(r['file'])]
    clean = [r['file'] for r in usable if CLEAN_KW.search(r['file']) and not SCENE_KW.search(r['file'])]
    scene = [r['file'] for r in kept if SCENE_KW.search(r['file'])]
    best = max(kept, key=ss) if kept else None
    types = sbt.get(name, collections.Counter())
    ctype = types.most_common(1)[0][0] if types else 'unknown'
    sb = num(m['Statblocks']); srcs = m['Sources'] or ''
    size = m['Sizes (wiki)'] or ''
    fab, fab_basis = fab_guess(name, pipe, ctype)
    # ---- tier (heuristic) ----
    if len(usable) >= 3 and top_ed_n >= 2: tier = 'A'
    elif hires or len(usable) >= 2: tier = 'B'
    elif kept or rev_files: tier = 'C'
    elif num(m['Wiki images']) > 0: tier = 'D'
    else: tier = 'E'
    gaps = []
    if not kept: gaps.append('no kept images' + (' (review-only)' if rev_files else '') +
                             (f" (wiki lists {num(m['Wiki images'])}, not scraped)" if tier == 'D' else ''))
    elif not usable: gaps.append('all kept images <512px')
    elif not hires: gaps.append('no image >=768px')
    if kept and not views: gaps.append('no turnaround/side/back views')
    if len(ed) >= 2 or (len(usable) >= 2 and not ed): gaps.append('mixed or unlabelled editions: pick canon look')
    if kept and not clean and len(scene) == len(kept): gaps.append('only scene/composite art: needs isolation')
    if sb == 0: gaps.append('no statblock')
    if not size: gaps.append('no wiki size (use statblock size)')
    if ctype == 'unknown': gaps.append('creature type unclassified')
    if not fab: gaps.append('no Fab base')
    if not m['FR Wiki page']: gaps.append('no FR wiki page')
    action = {'A': 'Pick canon edition, cut out subject, run TRELLIS/Pixal3D multi-view; bible gap-fill for back/top views',
              'B': 'Run TRELLIS single-image from best ref; bible gap-fill for side/back views + style lock',
              'C': 'Upscale or gap-fill generate clean front/side refs from bible text before 3D',
              'D': 'Scrape the wiki page images (scraper skipped it), then re-tier',
              'E': 'Write bible description from statblock/lore, then generate concept refs from scratch'}[tier]
    if pipe != 'Creature model' and kept: gaps.append('images are species-level, not this individual/outfit')
    out.append({
     'index_id': re.sub(r'[^a-z0-9]+', '-', f"{name}-{pipe.split(' ')[0]}".lower()).strip('-'),
     'model': name, 'pipeline': pipe, 'creature_type': ctype, 'cr_min': m['CR min'], 'cr_max': m['CR max'],
     'size': size, 'statblocks': sb, 'stat_sources': srcs, 'in_wdmm': 'WDMM' in srcs.split(', '),
     'variant_meshes': m['Variant meshes needed'] or '', 'wiki_page': m['FR Wiki page'] or '', 'wiki_images_listed': num(m['Wiki images']), 'wiki_5e_images': num(m['Wiki 5e images']), 'pairing': m['Pairing'] or '',
     'image_folder': folder, 'kept_images': len(kept), 'review_images': len(rev_files), 'kept_missing_on_disk': missing_kept,
     'usable_512': len(usable), 'hires_768': len(hires), 'best_image': best['file'] if best else '',
     'best_short_side': ss(best) if best else 0, 'editions_usable': ';'.join(f'{k}:{v}' for k, v in ed.most_common()),
     'top_edition': top_ed, 'top_edition_usable': top_ed_n, 'view_named_images': len(views),
     'clean_candidates': len(clean), 'scene_like_images': len(scene),
     'fab_base_guess': fab or '', 'fab_basis': fab_basis, 'tier': tier, 'gaps': '; '.join(gaps), 'next_action': action,
     'provenance': {
       'index_id': 'derived: model + pipeline (model names repeat across pipelines)',
     'model,pipeline,cr,size,statblocks,stat_sources,variant_meshes,wiki_page,wiki_images_listed,wiki_5e_images,pairing': f'{XLSX}#Models (2026-11-19)',
       'creature_type': f'{XLSX}#Statblock pairing, mode of Engine type',
       'images': f'_manifest_all.csv + {name}/manifest.csv, checked against files on disk {TODAY}',
       'fab_base_guess': f'heuristic: {fab_basis}; fab-asset-index 2026-12-05',
       'tier,gaps,clean/scene/view counts': 'heuristic rules in build_master_index.py (filename keywords; no image inspection)'}})

seen = collections.Counter()
for r in out:
    seen[r['index_id']] += 1
    if seen[r['index_id']] > 1: r['index_id'] += f"-{seen[r['index_id']]}"
order = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4}
out.sort(key=lambda r: (order[r['tier']], -r['statblocks'], r['model']))
cols = [k for k in out[0] if k != 'provenance']
with open(os.path.join(OUT, 'creature_master_index.csv'), 'w', newline='', encoding='utf-8') as f:
    f.write(f'# format={FMT}; schema_version={VER}; generated={TODAY}; provenance per field: see creature_master_index.json\n')
    w = csv.DictWriter(f, cols); w.writeheader()
    for r in out: w.writerow({k: r[k] for k in cols})
json.dump({'format': FMT, 'schema_version': VER, 'generated': TODAY, 'source_root': 'Z:\\creatures-monsters',
  'thresholds': {'usable_short_side_px': USABLE, 'hires_short_side_px': HIRES},
  'tiers': {'A': '>=3 usable (>=512px) kept images AND >=2 usable share a labelled edition',
            'B': '>=1 kept image >=768px OR >=2 usable >=512px', 'C': 'some kept or review images, below B',
            'D': 'no local images, but the FR wiki page lists images (not scraped)',
            'E': 'no images locally or on the wiki'},
  'creatures': out}, open(os.path.join(OUT, 'creature_master_index.json'), 'w', encoding='utf-8'), indent=1, default=str)
# tier counts
tc = collections.Counter((r['pipeline'], r['tier']) for r in out)
with open(os.path.join(OUT, 'tier_counts.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['pipeline', 'A', 'B', 'C', 'D', 'E', 'total'])
    for p in sorted({r['pipeline'] for r in out}):
        v = [tc[(p, t)] for t in 'ABCDE']; w.writerow([p] + v + [sum(v)])
print('rows', len(out), collections.Counter(r['tier'] for r in out))
