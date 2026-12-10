"""Auto-draft creature.json (bible_draft input) + BIBLE.md for one creature. Stdlib only.

python draft_bible.py --slug hook-horror --pins pilot_statblock_pins.json --lore hook-horror.lore.json
    --bestiary-dir D:\\AI\\Dnd-Engine\\KB\\CREATURE\\_5etools_json --overrides pilot_overrides.json --out DIR
Reads the statblocks by pointer and checks their sha256 against the pins before using them.
Writes DIR/creature.json and DIR/BIBLE.md; refuses to overwrite.
"""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_bible import validate

SIZE_DEFAULT_CM = {'T': 60, 'S': 120, 'M': 180, 'L': 340, 'H': 680, 'G': 1200}   # PD-05
SPACE_FT = {'T': 2.5, 'S': 5, 'M': 5, 'L': 10, 'H': 15, 'G': 20}
CAPSULE_R_PER_SPACE = 34 / 152.4                                                # PD-06: ASOT player r34 on a 5 ft square

def canon_sha(entry):
    return hashlib.sha256(json.dumps(entry, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()

def tok(s): return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')

def flatten(e):
    if isinstance(e, str): return e
    if isinstance(e, list): return ' '.join(flatten(x) for x in e)
    if isinstance(e, dict): return ' '.join(flatten(x) for k, x in e.items() if k in ('entries', 'items', 'entry', 'name'))
    return ''

def clips_from(stat_entries, modes):
    clips = [{'id': 'idle', 'category': 'idle', 'status': 'required', 'loop': True, 'root_motion': False}]
    for m in modes:
        clips.append({'id': f'move_{m}', 'category': 'move', 'mode': m, 'status': 'required', 'loop': True, 'root_motion': True})
    seen, casting = set(), False
    for st in stat_entries:
        if st.get('spellcasting'): casting = True
        for sect in ('action', 'bonus', 'reaction', 'legendary'):
            for a in st.get(sect) or []:
                name = re.sub(r'\{@[a-z]+ ([^}|]+)[^}]*\}', r'\1', re.sub(r'\{@recharge[^}]*\}', '', a.get('name', ''))).strip(); txt = flatten(a.get('entries', []))
                if name.lower().startswith('multiattack'): continue
                if 'spellcasting' in name.lower(): casting = True; continue
                is_attack = '{@atk' in txt or '{@atkr' in txt
                is_special = ('{@dc' in txt or 'saving throw' in txt.lower() or '{@recharge' in a.get('name', ''))
                if not (is_attack or is_special): continue
                cid = 'attack_' + tok(re.sub(r'\(.*?\)', '', name))
                if cid in seen: continue
                seen.add(cid)
                clips.append({'id': cid, 'category': 'attack', 'status': 'required', 'source_action': f'{sect}:{name}', 'root_motion': True, 'loop': False})
    clips += [{'id': 'hit_react', 'category': 'hit_react', 'status': 'required', 'root_motion': True, 'loop': False},
              {'id': 'death', 'category': 'death', 'status': 'required', 'root_motion': True, 'loop': False}]
    clips.append({'id': 'cast', 'category': 'cast', 'status': 'required', 'root_motion': True, 'loop': False} if casting else
                 {'id': 'cast', 'category': 'cast', 'status': 'not_required', 'reason': 'No spellcasting or innate magic in the pinned statblocks (PD-09)'})
    return clips

def main():
    ap = argparse.ArgumentParser()
    for k in ('slug', 'pins', 'lore', 'bestiary-dir', 'overrides', 'out'): ap.add_argument('--' + k, required=True)
    ap.add_argument('--bible-version', type=int, default=1)
    ap.add_argument('--pin-name', default=None, help='creature name slug in the pins file when it differs from --slug (e.g. adult-bronze-dragon)')
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    if (out / 'creature.json').exists(): sys.exit('refusing to overwrite ' + str(out / 'creature.json'))
    lore_path = Path(a.lore); lore = json.loads(lore_path.read_text(encoding='utf-8'))
    ov = json.loads(Path(a.overrides).read_text(encoding='utf-8'))['creatures'][a.slug]
    pins = [p for p in json.loads(Path(a.pins).read_text(encoding='utf-8')) if tok(p['creature']).replace('_', '-') == (a.pin_name or a.slug)]
    if not pins: sys.exit('no statblock pins for ' + a.slug)
    stats, sblocks = [], []
    for i, p in enumerate(pins):
        f = Path(a.bestiary_dir) / p['file']; raw = f.read_bytes()
        if hashlib.sha256(raw).hexdigest() != p['file_sha256']: sys.exit(f'{f}: file sha256 differs from pin; re-pin before drafting')
        entry = json.loads(raw)['monster'][int(p['pointer'].rsplit('/', 1)[1])]
        if entry.get('name', '').lower() != p['creature'].lower(): sys.exit(f'{p["pointer"]} is {entry.get("name")}, not {p["creature"]}')
        sh = canon_sha(entry)
        if sh != p['statblock_sha256']: print(f'warning: statblock sha recomputed {sh[:12]} differs from pin {p["statblock_sha256"][:12]} (hash recipe may differ); keeping pin')
        stats.append(entry)
        sblocks.append({'source': p['source'], 'file': p['file'], 'file_sha256': p['file_sha256'], 'pointer': p['pointer'], 'statblock_sha256': p['statblock_sha256'], 'role': 'primary' if i == 0 else 'reprint'})
    size = pins[0]['size'][0]
    modes = {}
    for st in stats:
        for m, v in (st.get('speed') or {}).items():
            if m == 'canHover':
                if v: modes['hover'] = modes.get('fly', 0); continue
            ft = v.get('number', 0) if isinstance(v, dict) else v
            if isinstance(ft, int) and m in ('walk', 'fly', 'swim', 'climb', 'burrow'): modes[m] = max(modes.get(m, 0), ft)
    facts = {f['id']: f for f in lore['facts']}
    def lore_prov(fid):
        f = facts[fid]; return {'status': 'provisional_lore', 'fact_id': fid, 'source_id': f['provenance'].get('source_id', ''), 'locator': f['provenance'].get('locator', '')}
    measures = {}
    for k, m in ov['measures'].items():
        if m.get('default'): measures[k] = {'cm': m['cm'], 'provenance': {'status': 'provisional_default', 'note': f'size-category default for {size} (PD-05)'}}
        else: measures[k] = {'cm': m['cm'], 'provenance': lore_prov(m['fact_id'])}
    h = measures.get('height', {}).get('cm', SIZE_DEFAULT_CM[size])
    r = round(SPACE_FT[size] * 30.48 * CAPSULE_R_PER_SPACE, 1)
    slug_u = a.slug.replace('-', '_')
    variants = []
    for v in ov['variants']:
        vv = {'id': v['id'], 'kind': v['kind'], 'label': v['label'], 'default': v['default'], 'statblocks': [s['source'] for s in sblocks],
              'asset_key': f'creature.{slug_u}.{v["id"]}'}
        if v.get('variant_of'): vv['variant_of'] = v['variant_of']
        if v.get('changes'): vv['changes'] = v['changes']
        vv['provenance'] = lore_prov(v['fact_ids'][0]) if v.get('fact_ids') else {'status': 'provisional_default', 'note': 'single base variant'}
        if a.slug == 'hook-horror': vv['provenance'] = {'status': 'gavin_decided', 'decided_by': 'Gavin', 'date': '2026-12-06', 'note': 'EDITION-LOOK-VARIANTS: build both looks', 'fact_id': v['fact_ids'][0]}
        variants.append(vv)
    bible = {
        'format': 'asot.creature_bible', 'schema_version': '1.0.0', 'kind': 'creature', 'slug': a.slug, 'index_id': lore.get('index_id', a.slug), 'bible_version': a.bible_version,
        'identity': {'name': pins[0]['creature'], 'aliases': [], 'model_list_row': None, 'statblocks': sblocks, 'creature_type': pins[0]['type'], 'size_category': size, 'cr': pins[0]['cr']},
        'scale': {'primary_measure': ov['primary_measure'], 'measures': measures, 'stance': ov['stance'], 'forward': '+X_actor', 'up': '+Z', 'origin': 'ground_center',
                  'tolerance_pct': 5, 'space_ft': SPACE_FT[size], 'capsule_cm': {'radius': r, 'half_height': round(max(h / 2, r), 1)}},
        'appearance': {'canon_edition': ov['canon_edition'], 'canon_reason': 'Pinned statblock edition; older-edition looks become variants (Gavin 2026-12-06)',
                       'features': [{'id': f['id'], 'text': f['text'], 'provenance': lore_prov(f['id'])} for f in lore['facts'] if f['category'] == 'appearance'],
                       'palette': [], 'materials': ov['materials']},
        'variants': variants,
        'behaviour': {'movement_modes': modes, 'clips': clips_from(stats, [m for m, v in modes.items() if v > 0]),
                      'idle_notes': [{'id': f['id'], 'text': f['text'], 'provenance': lore_prov(f['id'])} for f in lore['facts'] if f['category'] == 'behaviour']},
        'lore': {'status': 'provisional_lore', 'source_file': lore_path.name, 'source_sha256': hashlib.sha256(lore_path.read_bytes()).hexdigest(),
                 'fact_ids': sorted(facts), 'conflicts_open': [c['topic'] for c in lore.get('conflicts', []) if c.get('resolution', {}).get('status') != 'decided']},
        'references': {'manifest': None, 'approved_views': [], 'required_views': required_views(ov['stance'])},
        'production': {'family': ov['family'], 'route': ov['route'], 'budget_class': size, 'render_path': ov.get('render_path', 'nanite_skinned'),
                       **({'render_path_reason': ov['render_path_reason']} if ov.get('render_path_reason') else {})},
        'provisional': ov.get('provisional', []),
    }
    errs = validate(bible)
    if errs: print('\n'.join(errs)); sys.exit('draft does not validate')
    (out / 'creature.json').write_text(json.dumps(bible, indent=1, ensure_ascii=False), encoding='utf-8')
    (out / 'BIBLE.md').write_text(render_md(bible, lore), encoding='utf-8')
    print('DRAFTED', out / 'creature.json')

def required_views(stance):
    base = ['front', 'side_left', 'back', 'three_quarter_front', 'head_front', 'head_side']
    if stance in ('quadruped', 'serpentine', 'flyer', 'hover', 'amorphous'): base.append('top')
    return base

def render_md(b, lore):
    i, s, p = b['identity'], b['scale'], b['production']
    L = [f'# {i["name"]}: creature bible (draft v{b["bible_version"]})', '',
         f'> Generated from `creature.json` ({b["format"]} {b["schema_version"]}). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.', '',
         '## At a glance', '', '| | |', '|---|---|',
         f'| Type / size / CR | {i["creature_type"]} / {i["size_category"]} / {i["cr"]} |',
         f'| Statblocks | {", ".join(x["source"] + " " + x["pointer"] for x in i["statblocks"])} |',
         f'| Body plan family | {p["family"]} |', f'| Route | {p["route"]} |', f'| Render path | {p["render_path"]} |',
         f'| Primary measure | {s["primary_measure"]} = {s["measures"][s["primary_measure"]]["cm"]} cm ({s["measures"][s["primary_measure"]]["provenance"]["status"]}) |',
         f'| Collision capsule | r {s["capsule_cm"]["radius"]} cm, half-height {s["capsule_cm"]["half_height"]} cm (space {s["space_ft"]} ft) |',
         f'| Movement | {", ".join(f"{k} {v} ft" for k, v in b["behaviour"]["movement_modes"].items())} |', '',
         '## Appearance', '', f'Canon: {b["appearance"]["canon_edition"]}.', '']
    L += [f'- {f["text"]} `[{f["id"]}]`' for f in b['appearance']['features']]
    L += ['', '## Variants', '', '| id | kind | default | asset_key | changes |', '|---|---|---|---|---|']
    L += [f'| {v["id"]} | {v["kind"]} | {"yes" if v["default"] else ""} | `{v["asset_key"]}` | {"; ".join(v.get("changes", [])) or "-"} |' for v in b['variants']]
    L += ['', '## Animation need list (root motion)', '', '| clip | category | status | from |', '|---|---|---|---|']
    L += [f'| {c["id"]} | {c["category"]} | {c["status"]} | {c.get("source_action") or c.get("mode") or c.get("reason") or "-"} |' for c in b['behaviour']['clips']]
    L += ['', '## Behaviour (drives idle and ambient)', ''] + [f'- {f["text"]} `[{f["id"]}]`' for f in b['behaviour']['idle_notes']]
    L += ['', '## Open conflicts', ''] + ([f'- {c}' for c in b['lore']['conflicts_open']] or ['- none'])
    L += ['', '## References', '', f'Required views: {", ".join(b["references"]["required_views"])}. Approved: {len(b["references"]["approved_views"])}.', '',
          '## Provisional defaults relied on', '', ', '.join(b['provisional']) or 'none', '']
    return '\n'.join(L)

if __name__ == '__main__': main()
