"""Stage validation for creatures, driven by 00_governance/qa_criteria.json. Stdlib only."""
from __future__ import annotations
import json
from pathlib import Path
from validate_bible import validate as validate_bible

GOV = Path(__file__).resolve().parent.parent / '00_governance'

def _read(p): return json.loads(Path(p).read_text(encoding='utf-8-sig'))

def _get(obj, path):
    for part in path.split('/'):
        if isinstance(obj, dict) and part in obj: obj = obj[part]
        else: return KeyError
    return obj

def _resolve(value, ctx):
    return ctx[value[1:]] if isinstance(value, str) and value.startswith('@') else value

def _ok(op, v, want):
    if v is KeyError: return False
    if op == 'eq': return v == want
    if op == 'le': return v is not None and v <= want
    if op == 'ge': return v is not None and v >= want
    if op == 'abs_le': return v is not None and abs(v) <= want
    if op == 'between': return v is not None and want[0] <= v <= want[1]
    if op == 'between_pair': return v is not None and want[0] <= v[0] and v[1] <= want[1]
    if op == 'in': return v in want
    if op == 'truthy': return bool(v)
    if op == 'len_ge': return hasattr(v, '__len__') and len(v) >= want
    if op == 'len_le0': return hasattr(v, '__len__') and len(v) == 0
    raise ValueError('unknown op ' + op)

def context(bible):
    crit = _read(GOV / 'qa_criteria.json')
    path = bible['production']['render_path']; cls = bible['production']['budget_class']
    tris, tex = crit['budgets'][path][cls]
    return crit, {'budget_tris': tris, 'budget_tex': tex, 'tolerance_pct': bible['scale']['tolerance_pct']}

def run_checks(stage, artifacts, bible, previous_bible_version=None):
    """artifacts: role -> path. Returns (errors, warnings, results)."""
    crit, ctx = context(bible)
    errors, warnings, results = [], [], []
    for c in crit['stages'].get(stage, {}).get('checks', []):
        p = artifacts.get(c['role'])
        if p is None: errors.append(f"{c['id']}: artifact role {c['role']} missing"); continue
        data = _read(p) if str(p).lower().endswith('.json') else None
        if 'only_if' in c and data is not None and _get(data, c['only_if']['path']) != c['only_if']['eq']: continue
        if 'only_if_bible' in c and _get(bible, c['only_if_bible']['path']) != c['only_if_bible']['eq']: continue
        if c.get('special') == 'validate_bible':
            errs = validate_bible(data); ok = not errs; detail = '; '.join(errs[:5])
        elif c.get('special') == 'bible_version_bumped':
            ok = previous_bible_version is None or data.get('bible_version', 0) > previous_bible_version; detail = f"v{data.get('bible_version')}"
        else:
            v = _get(data, c['path']) if data is not None else KeyError
            want = _resolve(c.get('value'), ctx); ok = _ok(c['op'], v, want)
            detail = f"{c['path']}={'MISSING' if v is KeyError else v!r} {c['op']} {want!r}"
        results.append({'id': c['id'], 'ok': ok, 'severity': c['severity'], 'text': c['text'], 'detail': detail})
        if not ok: (errors if c['severity'] == 'error' else warnings).append(f"{c['id']} {c['text']}: {detail}")
    return errors, warnings, results

def validate_stage(pipe, stage, record):
    arts = {k: v['path'] for k, v in record['artifacts'].items()}
    prev = None
    if stage == 'references':
        bd = pipe.latest('bible_draft')
        if bd: prev = _read(bd['artifacts']['creature_json']['path']).get('bible_version')
    errors, warnings, _ = run_checks(stage, arts, pipe.bible(), prev)
    return errors, warnings
