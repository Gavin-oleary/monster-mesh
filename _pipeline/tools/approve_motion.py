"""Record Gavin's motion_proof approval (decision card, 2026-12-07 21:40 UTC: 'Approve all five')."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
GAVIN = ('Gavin', "Gavin, decision card 2026-12-07T21:40:40Z: chose 'Approve all five' on 'Approve the five motion proofs so export to the game can start?' "
         "(review videos in _pipeline/pilot_run/motion_proof; Griffon on the SkinTokens rig)")
PILOT = {'troll': 'base', 'hook-horror': 'bare', 'griffon': 'base', 'guard-drake': 'base', 'animated-stove': 'base'}
for slug, var in PILOT.items():
    p = CP.CreaturePipeline(ROOT, slug, var); r = p.latest('motion_proof') or {}
    if r.get('status') == 'approved': print(slug, 'already approved'); continue
    for a in CP.P.ASPECTS.get('motion_proof', []) or []: p.review('motion_proof', a, 'approved', *GAVIN)
    p.approve('motion_proof', *GAVIN); print(slug, 'motion_proof approved by Gavin')
