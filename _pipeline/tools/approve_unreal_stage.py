"""Record Gavin's unreal_stage approval (decision card, 2026-12-07 22:14 UTC: 'Approve all five')."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
GAVIN = ('Gavin', "Gavin, decision card 2026-12-07T22:14:53Z: chose 'Approve all five' on 'Approve the five creatures as staged in Unreal, so the game handoff can start?' "
         "(screenshots pilot_run/unreal/lineup_v004, level _Shared/L_CreatureLineup_lineup_v004)")
PILOT = {'troll': 'base', 'hook-horror': 'bare', 'griffon': 'base', 'guard-drake': 'base', 'animated-stove': 'base'}
for slug, var in PILOT.items():
    p = CP.CreaturePipeline(ROOT, slug, var); r = p.latest('unreal_stage') or {}
    if r.get('status') == 'approved': print(slug, 'already approved'); continue
    for a in CP.P.ASPECTS.get('unreal_stage', []) or []: p.review('unreal_stage', a, 'approved', *GAVIN)
    p.approve('unreal_stage', *GAVIN); print(slug, 'unreal_stage approved by Gavin')
