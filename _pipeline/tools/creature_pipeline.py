"""Creature pipeline runner: the character pipeline's state, versioning, fingerprint and
approval engine, driven by 00_governance/stage_contracts.creature.json.

Extends, does not fork: imports Z:\\characters\\...\\pipeline.py unchanged and swaps its stage
table in this process only. Character runs are unaffected.

  python creature_pipeline.py --creature hook-horror --variant bare init
  python creature_pipeline.py --creature hook-horror --variant bare record request.json
  python creature_pipeline.py --creature hook-horror --variant bare validate bible_draft
  python creature_pipeline.py --creature hook-horror --variant bare approve look_canon --reviewer Gavin --evidence "..."
  python creature_pipeline.py --creature hook-horror --variant bare status | progress | qa mesh_finish <mesh_report.json>
"""
from __future__ import annotations
import argparse, json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIPE_ROOT = HERE.parent
CHAR_TOOLS = Path(os.environ.get('ASOT_CHARACTER_TOOLS', r'Z:\characters\production\tools\character_pipeline'))
sys.path.insert(0, str(HERE)); sys.path.insert(1, str(CHAR_TOOLS))
import pipeline as P            # noqa: E402  (character runner, unchanged)
import review_policy as RP      # noqa: E402
import creature_validators as CV  # noqa: E402

CONTRACT = json.loads((PIPE_ROOT / '00_governance' / 'stage_contracts.creature.json').read_text(encoding='utf-8'))
P.STAGES.clear(); P.STAGES.update({k: {'requires': v['requires'], 'folder': v['folder'], 'outputs': v['outputs']} for k, v in CONTRACT['stages'].items()})
P.ASPECTS.clear(); P.ASPECTS.update({k: tuple(v) for k, v in CONTRACT['review_aspects'].items()})   # same dict object as RP.ASPECTS
P.REVISION = CONTRACT['workflow_revision']
P.RESTRICTED_EXECUTION.clear(); P.RESTRICTED_EXECUTION.update(CONTRACT['explicit_execution_stages'])
SPECIES = set(CONTRACT['variant_scope']['per_species'])
GateError = P.GateError

class CreaturePipeline(P.Pipeline):
    def __init__(self, root=PIPE_ROOT, creature='hook-horror', variant='base'):
        self.root = Path(root).resolve(); self.character = P.token(creature); self.variant = P.token(variant)
        self.home = self.root / 'creatures' / self.character
        meta = self.home / '00_brief' / 'creature.json'
        if not meta.exists(): raise GateError('Unknown creature (no 00_brief/creature.json): ' + creature)
        b = P.read(meta); ids = {v['id']: v for v in b['variants']}
        if self.variant not in ids: raise GateError(f'Unknown variant {variant}; bible lists {sorted(ids)}')
        self.base_variant = next(v['id'] for v in b['variants'] if v['kind'] == 'base')
        self.exercise = None
        self.state_path = self.home / '00_brief' / 'state' / f'{self.variant}.json'
        self.lock_path = self.state_path.with_suffix('.lock')
    def bible(self):
        """Current bible: the latest recorded creature_json (references, else bible_draft), else the package stub."""
        for st in ('references', 'bible_draft'):
            r = self.latest(st)
            if r and 'creature_json' in r['artifacts']: return P.read(r['artifacts']['creature_json']['path'])
        return P.read(self.home / '00_brief' / 'creature.json')
    def base_family(self): return 'creature'
    def _base(self):
        return CreaturePipeline(self.root, self.character, self.base_variant) if self.variant != self.base_variant else None
    def latest(self, stage, state=None):
        b = self._base()
        if stage in SPECIES and b: return b.latest(stage)          # species stages live on the base variant
        return super().latest(stage, state)
    def effective(self, stage, state=None, trail=None):
        b = self._base()
        if stage in SPECIES and b: return b.effective(stage)
        return super().effective(stage, state, trail)
    def record(self, stage, artifacts, tracked_inputs=None, notes='', expected_dependencies=None):
        if stage in SPECIES and self._base(): raise GateError(f'{stage} is species-level; record it on variant {self.base_variant}')
        return super().record(stage, artifacts, tracked_inputs, notes, expected_dependencies)
    def validate(self, stage):
        with self.transaction() as state:
            self.prerequisites(stage, state); r = super().latest(stage, state)
            if not r: raise GateError('No stage output')
            if not self.intact(r): raise GateError('Artifacts changed; create a new version')
            errors, warnings = CV.validate_stage(self, stage, r)
            r['validation'] = {'at': P.now(), 'errors': errors, 'warnings': warnings, 'fingerprint': r['fingerprint'], 'review_policy': P.REVISION}
            r['status'] = 'validated' if not errors else 'created'; r['approval'] = None
            state['events'].append({'time': P.now(), 'event': 'validation', 'stage': stage, 'errors': errors, 'warnings': warnings})
        if errors: raise GateError('; '.join(errors))
        return r['validation']
    def run(self, *a, **k): raise GateError('Creature stages run through their own tools (mesh_finish.py, ...) and are registered with record')
    def intake(self, *a, **k): raise GateError('Use record for intake')

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--root', type=Path, default=PIPE_ROOT); p.add_argument('--creature', required=True); p.add_argument('--variant', required=True)
    sub = p.add_subparsers(dest='command', required=True)
    for n in ('init', 'status', 'progress'): sub.add_parser(n)
    s = sub.add_parser('record'); s.add_argument('request', type=Path)
    s = sub.add_parser('validate'); s.add_argument('stage', choices=P.STAGES)
    s = sub.add_parser('approve'); s.add_argument('stage', choices=P.STAGES); s.add_argument('--reviewer', required=True); s.add_argument('--evidence', required=True)
    s = sub.add_parser('review'); s.add_argument('stage', choices=P.ASPECTS); s.add_argument('aspect'); s.add_argument('decision', choices=['approved', 'rejected', 'pending']); s.add_argument('--reviewer', required=True); s.add_argument('--evidence', required=True)
    s = sub.add_parser('authorize'); s.add_argument('stage', choices=sorted(P.RESTRICTED_EXECUTION)); s.add_argument('--reviewer', required=True); s.add_argument('--evidence', required=True)
    s = sub.add_parser('qa', help='dry-run a stage\'s QA checks on files without recording'); s.add_argument('stage', choices=P.STAGES); s.add_argument('artifacts', nargs='+', help='role=path')
    a = p.parse_args(); obj = CreaturePipeline(a.root, a.creature, a.variant)
    try:
        if a.command == 'init': res = obj.initialize()
        elif a.command == 'status': res = obj.status()
        elif a.command == 'progress': res = obj.progress()
        elif a.command == 'record': r = P.read(a.request); res = obj.record(r['stage'], r['artifacts'], r.get('tracked_inputs'), r.get('notes', ''))
        elif a.command == 'validate': res = obj.validate(a.stage)
        elif a.command == 'approve': res = obj.approve(a.stage, a.reviewer, a.evidence)
        elif a.command == 'review': res = obj.review(a.stage, a.aspect, a.decision, a.reviewer, a.evidence)
        elif a.command == 'authorize': res = obj.authorize(a.stage, a.reviewer, a.evidence)
        elif a.command == 'qa':
            errs, warns, results = CV.run_checks(a.stage, dict(x.split('=', 1) for x in a.artifacts), obj.bible()); res = {'errors': errs, 'warnings': warns, 'results': results}
        print(json.dumps({'result': res}, indent=2, default=str))
    except (GateError, KeyError, ValueError) as e:
        print(json.dumps({'blocked': str(e)}, indent=2)); raise SystemExit(2)

if __name__ == '__main__': main()
