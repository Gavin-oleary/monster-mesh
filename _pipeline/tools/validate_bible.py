"""Validate a creature.json against asot.creature_bible 1.0.0. Stdlib only.

python validate_bible.py path/to/creature.json [--schema ../00_governance/creature_bible.schema.json]
Exit 0 = valid. Errors are printed one per line as  <json-pointer>: <message>.
"""
from __future__ import annotations
import json, re, sys, argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = HERE.parent / '00_governance' / 'creature_bible.schema.json'
TYPES = {'object': dict, 'array': list, 'string': str, 'boolean': bool, 'null': type(None)}

def _type_ok(v, t):
    if t == 'integer': return isinstance(v, int) and not isinstance(v, bool)
    if t == 'number': return isinstance(v, (int, float)) and not isinstance(v, bool)
    return isinstance(v, TYPES[t])

def check(v, s, root, path='', errs=None):
    """Subset of JSON Schema 2020-12 used by the creature schema."""
    errs = [] if errs is None else errs
    if '$ref' in s:
        node = root
        for part in s['$ref'].lstrip('#/').split('/'): node = node[part]
        return check(v, node, root, path, errs)
    if 'const' in s and v != s['const']: errs.append(f'{path or "/"}: must be {s["const"]!r}')
    if 'enum' in s and v not in s['enum']: errs.append(f'{path or "/"}: {v!r} not in {s["enum"]}')
    if 'type' in s:
        ts = s['type'] if isinstance(s['type'], list) else [s['type']]
        if not any(_type_ok(v, t) for t in ts):
            errs.append(f'{path or "/"}: expected {"/".join(ts)}'); return errs
    if isinstance(v, str):
        if 'pattern' in s and not re.search(s['pattern'], v): errs.append(f'{path}: {v!r} does not match {s["pattern"]}')
        if len(v) < s.get('minLength', 0): errs.append(f'{path}: too short')
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        if 'minimum' in s and v < s['minimum']: errs.append(f'{path}: below {s["minimum"]}')
        if 'maximum' in s and v > s['maximum']: errs.append(f'{path}: above {s["maximum"]}')
    if isinstance(v, list):
        if len(v) < s.get('minItems', 0): errs.append(f'{path}: needs at least {s["minItems"]} items')
        if 'items' in s:
            for i, x in enumerate(v): check(x, s['items'], root, f'{path}/{i}', errs)
    if isinstance(v, dict):
        for k in s.get('required', []):
            if k not in v: errs.append(f'{path}/{k}: required')
        if len(v) < s.get('minProperties', 0): errs.append(f'{path}: needs at least {s["minProperties"]} entries')
        props = s.get('properties', {}); extra = s.get('additionalProperties', True)
        for k, x in v.items():
            if 'propertyNames' in s: check(k, s['propertyNames'], root, f'{path}/{k}(name)', errs)
            if k in props: check(x, props[k], root, f'{path}/{k}', errs)
            elif extra is False: errs.append(f'{path}/{k}: unexpected field')
            elif isinstance(extra, dict): check(x, extra, root, f'{path}/{k}', errs)
    return errs

def rules(b):
    """Cross-field rules JSON Schema cannot express."""
    e = []
    sc = b.get('scale', {}); prim = sc.get('primary_measure')
    if prim and prim not in sc.get('measures', {}): e.append(f'/scale/measures: primary_measure {prim!r} has no value')
    if prim == 'height' and sc.get('stance') in ('quadruped', 'serpentine', 'flyer'):
        e.append('/scale/primary_measure: height is the wrong measure for a ' + sc['stance'] + '; use length or wingspan')
    vs = b.get('variants', []); ids = [v.get('id') for v in vs]
    if len(set(ids)) != len(ids): e.append('/variants: duplicate variant ids')
    if sum(1 for v in vs if v.get('default')) != 1: e.append('/variants: exactly one variant must be default')
    if sum(1 for v in vs if v.get('kind') == 'base') != 1: e.append('/variants: exactly one variant must be kind "base"')
    sources = {s.get('source') for s in b.get('identity', {}).get('statblocks', [])}
    for i, v in enumerate(vs):
        if v.get('kind') != 'base' and v.get('variant_of') not in ids: e.append(f'/variants/{i}/variant_of: must name another variant')
        for s in v.get('statblocks', []):
            if s not in sources: e.append(f'/variants/{i}/statblocks: {s!r} is not in identity.statblocks')
        if v.get('asset_key') and not v['asset_key'].startswith('creature.' + b.get('slug', '').replace('-', '_') + '.'):
            e.append(f'/variants/{i}/asset_key: must start with creature.<slug_with_underscores>.')
    beh = b.get('behaviour', {}); clips = beh.get('clips', [])
    cats = {c.get('category') for c in clips if c.get('status') == 'required'}
    for need in ('idle', 'move', 'hit_react', 'death'):
        if need not in cats: e.append(f'/behaviour/clips: no required {need} clip')
    if not any(c.get('category') == 'cast' for c in clips): e.append('/behaviour/clips: cast must be listed (required, or not_required with a reason)')
    for mode, ft in beh.get('movement_modes', {}).items():
        if ft > 0 and not any(c.get('category') == 'move' and c.get('mode') == mode for c in clips):
            e.append(f'/behaviour/clips: no move clip for movement mode {mode!r}')
    for i, c in enumerate(clips):
        if c.get('status') == 'not_required' and not c.get('reason'): e.append(f'/behaviour/clips/{i}: not_required needs a reason')
        if c.get('category') in ('move', 'attack', 'death', 'hit_react', 'cast') and c.get('status') == 'required' and c.get('root_motion') is not True:
            e.append(f'/behaviour/clips/{i}: root_motion must be true (Gavin, 2026-12-06)')
    pr = b.get('production', {})
    if pr.get('render_path') == 'classic_lod' and not pr.get('render_path_reason'): e.append('/production/render_path_reason: classic_lod needs a reason')
    if pr.get('budget_class') and b.get('identity', {}).get('size_category') and pr['budget_class'] != b['identity']['size_category']:
        e.append('/production/budget_class: differs from size_category (allowed only with a provisional note)') if 'budget-override' not in b.get('provisional', []) else None
    return e

def validate(bible: dict, schema: dict | None = None) -> list[str]:
    schema = schema or json.loads(SCHEMA.read_text(encoding='utf-8'))
    return check(bible, schema, schema) + rules(bible)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('bible', type=Path); ap.add_argument('--schema', type=Path, default=SCHEMA)
    a = ap.parse_args()
    errs = validate(json.loads(a.bible.read_text(encoding='utf-8-sig')), json.loads(a.schema.read_text(encoding='utf-8')))
    for x in errs: print(x)
    print('VALID' if not errs else f'INVALID ({len(errs)} errors)'); sys.exit(1 if errs else 0)
