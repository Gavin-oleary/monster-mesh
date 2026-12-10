"""Record Gavin's re-approval of the v003 follow-up (decision card 2026-12-07T23:48:48Z: 'Approve the updated five'):
motion_proof (walk/fly at statblock speed, Griffon SkinTokens) and unreal_stage (stage_v006 extra capsules + lineup_v005)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
GAVIN = ('Gavin', "Gavin, decision card 2026-12-07T23:48:48Z: chose 'Approve the updated five' on 'Approve the retimed walk and fly clips and the extra body capsules?' "
         "(motion_proof_v003 videos, Unreal stage_v006 + lineup_v005)")
PILOT = {'troll': 'base', 'hook-horror': 'bare', 'griffon': 'base', 'guard-drake': 'base', 'animated-stove': 'base'}
stages = [s for s in sys.argv[1:]] or ['motion_proof', 'unreal_stage']
for slug, var in PILOT.items():
    p = CP.CreaturePipeline(ROOT, slug, var)
    for st in stages:
        r = p.latest(st) or {}
        if r.get('status') == 'approved': print(slug, st, 'already approved'); continue
        for a in CP.P.ASPECTS.get(st, []) or []: p.review(st, a, 'approved', *GAVIN)
        p.approve(st, *GAVIN); print(slug, st, 'approved by Gavin')
