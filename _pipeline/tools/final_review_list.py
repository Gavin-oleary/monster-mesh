"""Build the list of every creature mesh for Gavin's final adjudication (Claude 2026-12-10).
Approved = mesh_finish approved in the creature's state file (version from the finished_glb path).
Everything else comes from HAND below (Claude's picks, open cards, Gavin's holds, parked).
Writes _batches/final_review/mesh_list.json."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
CARD1416 = 'On your open wave 14-16 look card'
CARD1719 = 'On your open wave 17-19 look card'
NEW = 'Claude pick, not on a card yet'
HELD = 'Held by you'
PARK = 'Parked by you'
HAND = {
 # wave 14-16 card
 'gnoll': ('v002', CARD1416, 'weak: thin shadow puddle at the feet'), 'redcap': ('v001', CARD1416, ''), 'azer': ('v002', CARD1416, ''),
 'mane': ('v001', CARD1416, ''), 'glabrezu': ('v002', CARD1416, ''), 'treant': ('v002', CARD1416, ''), 'aurochs': ('v003', CARD1416, ''),
 'barbazu': ('v002', CARD1416, ''), 'barghest': ('v002', CARD1416, ''), 'blue-slaad': ('v002', CARD1416, ''),
 # wave 17-19 card
 'amnizu': ('v002', CARD1719, ''), 'arcanaloth': ('v002', CARD1719, 'weak: small white scrap'), 'canoloth': ('v001', CARD1719, ''),
 'awakened-tree': ('v001', CARD1719, ''), 'giant-crab': ('v001', CARD1719, ''), 'giant-venomous-snake': ('v001', CARD1719, ''),
 'dimetrodon': ('v003', CARD1719, ''), 'kelubar': ('v002', CARD1719, ''), 'monodrone': ('v002', CARD1719, ''),
 'bone-naga': ('v001', CARD1719, ''), 'atropal': ('v002', CARD1719, 'weak: small reddish base patch'),
 # waves 21-30, not on a card
 'farastu': ('v002', NEW, 'weak'), 'grell': ('v002', NEW, 'weak'), 'carrion-crawler': ('v001', NEW, ''), 'giant-eagle': ('v001', NEW, ''),
 'couatl': ('v002', NEW, 'weak'), 'aurumvorax': ('v002', NEW, 'weak'), 'chuul': ('v001', NEW, ''), 'psurlon': ('v002', NEW, ''),
 'ankylosaurus': ('v003', NEW, ''), 'boar': ('v003', NEW, ''), 'beholder-zombie': ('v002', NEW, 'weak'), 'clockwork-horror': ('v002', NEW, ''),
 'death-slaad': ('v002', NEW, ''), 'draegloth': ('v002', NEW, ''), 'bodak': ('v002', NEW, ''), 'gauth': ('v002', NEW, ''),
 'gray-render': ('v002', NEW, ''), 'flail-snail': ('v003', NEW, ''), 'giant-lynx': ('v003', NEW, ''), 'hippogriff': ('v003', NEW, ''),
 'intellect-devourer': ('v002', NEW, 'weak: wash scrap, tiny'), 'giant-frog': ('v002', NEW, ''), 'gynosphinx': ('v002', NEW, ''),
 'marut': ('v001', NEW, ''), 'gray-slaad': ('v001', NEW, ''), 'red-abishai': ('v001', NEW, ''), 'hydroloth': ('v002', NEW, ''),
 'green-slaad': ('v002', NEW, ''), 'red-slaad': ('v001', NEW, ''), 'marilith': ('v001', NEW, ''), 'tlincalli': ('v001', NEW, ''),
 'yeth-hound': ('v002', NEW, ''), 'stegosaurus': ('v002', NEW, 'weak: facing to confirm'), 'molydeus': ('v001', NEW, ''),
 'orthon': ('v001', NEW, ''), 'retriever': ('v001', NEW, ''),
 # held by Gavin
 'cloaker': ('v001', HELD, 'w06/07 card: hold all for changes'), 'guardian-naga': ('v002', HELD, 'w06/07 card'), 'ice-troll': ('v001', HELD, 'w06/07 card'),
 'nightmare': ('v002', HELD, 'w06/07 card'), 'shield-guardian': ('v002', HELD, 'w06/07 card'), 'spectator': ('v003', HELD, 'w06/07 card'),
 'tarrasque': ('v001', HELD, 'w06/07 card'), 'vrock': ('v001', HELD, 'w06/07 card'), 'aboleth': ('v004', HELD, 'w06/07 card'),
 'balor': ('v002', HELD, 'w06/07 card'), 'barlgura': ('v001', HELD, 'w06/07 card'), 'nalfeshnee': ('v002', HELD, 'w06/07 card'),
 'stirge': ('v001', HELD, 'w06/07 card'), 'yochlol': ('v001', HELD, 'w06/07 card'),
 'scarecrow': ('v002', HELD, 'w07-10 holds'), 'red-dragon': ('v002', HELD, 'adult dragons'), 'white-dragon': ('v003', HELD, 'adult dragons'),
 'black-dragon': ('v002', HELD, 'adult dragons'), 'green-dragon': ('v002', HELD, 'adult dragons'), 'brass-dragon': ('v002', HELD, 'adult dragons'),
 'gold-dragon': ('v002', HELD, 'adult dragons'), 'devourer': ('v002', HELD, 'w07-10 holds'), 'darkmantle': ('v001', HELD, 'w07-10 holds'),
 'stone-giant': ('v002', HELD, 'w11-13 holds'), 'cloud-giant': ('v004', HELD, 'w11-13 holds'), 'otyugh': ('v003', HELD, 'w11-13 holds'),
 'kruthik': ('v001', HELD, 'w11-13 holds'), 'merrow': ('v001', HELD, 'w11-13 holds'), 'shambling-mound': ('v001', HELD, 'w11-13 holds'),
 'remorhaz': ('v001', HELD, 'w11-13 holds'), 'hydra': ('v007', PARK, 'parked after 4 rebuilds'),
}
rows = []
for d in sorted((ROOT / 'creatures').iterdir()):
    st = d / '00_brief' / 'state' / 'base.json'
    if not st.exists(): continue
    s = json.load(open(st, encoding='utf-8'))
    mf = [v for v in s['stages'].get('mesh_finish', []) if v.get('status') == 'approved']
    stages = {k: any(v.get('status') == 'approved' and (v.get('approval') or {}).get('reviewer') not in (None, 'pipeline-auto') for v in vs) for k, vs in s['stages'].items()}
    if mf:
        p = mf[-1]['artifacts']['finished_glb']['path']; ver = re.search(r'\\(v\d{3})\\', p).group(1)
        status = 'Approved by you'; note = (mf[-1].get('notes') or '')
        if d.name in HAND and HAND[d.name][1] == PARK: status, note = PARK, HAND[d.name][2]
    elif d.name in HAND:
        ver, status, note = HAND[d.name]
    else: continue
    fin = d / '04_mesh' / 'finished' / 'base' / ver
    rep = json.load(open(fin / 'mesh_report.json', encoding='utf-8')) if (fin / 'mesh_report.json').exists() else {}
    job = Path(rep.get('params', {}).get('src', '')).parent.name
    bib = json.load(open(d / '00_brief' / 'creature.json', encoding='utf-8'))
    sc = bib.get('scale', {})
    rows.append({'slug': d.name, 'name': bib.get('display_name') or d.name.replace('-', ' ').title(), 'ver': ver, 'job': job, 'status': status, 'note': note,
                 'family': bib.get('family') or sc.get('family', ''), 'stance': sc.get('stance', ''),
                 'measure': rep.get('params', {}).get('measure', ''), 'cm': rep.get('params', {}).get('target_cm', ''),
                 'yaw': rep.get('params', {}).get('yaw_deg', ''), 'tris': (rep.get('finished') or {}).get('tris', ''),
                 'stages_by_gavin': [k for k, v in stages.items() if v], 'has_views': (d / '08_review' / 'views' / 'base' / ver / 'front.png').exists(),
                 'has_renders': (fin / 'renders' / 'front.png').exists()})
out = ROOT / '_batches' / 'final_review'; out.mkdir(parents=True, exist_ok=True)
json.dump(rows, open(out / 'mesh_list.json', 'w', encoding='utf-8'), indent=1)
from collections import Counter
print(len(rows), Counter(r['status'] for r in rows))
print('missing views:', [r['slug'] for r in rows if not r['has_views']]); print('missing renders:', [r['slug'] for r in rows if not r['has_renders']])
print('HAND not found:', [k for k in HAND if not (ROOT / 'creatures' / k).exists()])
