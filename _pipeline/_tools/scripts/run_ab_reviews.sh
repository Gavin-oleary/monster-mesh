#!/usr/bin/env bash
# SkinTokens vs UniRig rig reviews (Blender headless on SAGE, CPU/Workbench only).
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
C="Z:/creatures-monsters/_pipeline/creatures"; O='Z:\creatures-monsters\_pipeline\_tools\smoke\skintokens_vs_unirig'
S='Z:\creatures-monsters\_pipeline\_tools\scripts\rig_review.py'
while read -r label rel; do
  "$B" -b --factory-startup --python "$S" -- "$C/$rel" "$O" "$label" --chains 8 2>&1 | grep -E "^REVIEW|Error|Traceback" | cut -c1-400
done <<L
griffon_unirig griffon\07_rig\base\studio_unirig_a1\griffon_rig_unirig.glb
griffon_skintokens griffon\07_rig\base\skintokens_a1\griffon_v003_skintokens.glb
hookhorror_unirig hook-horror\07_rig\bare\studio_unirig_a1\hookhorror_rig_unirig.glb
hookhorror_skintokens hook-horror\07_rig\bare\skintokens_a1\hookhorror_bare_v016_skintokens.glb
troll_unirig troll\07_rig\base\studio_unirig_a1\troll_rig_unirig.glb
troll_skintokens troll\07_rig\base\skintokens_a1\troll_v002_skintokens.glb
gdrake_unirig guard-drake\07_rig\base\studio_unirig_a1\gdrake_rig_unirig.glb
gdrake_skintokens guard-drake\07_rig\base\skintokens_a1\gdrake_v003_skintokens.glb
L
echo ALL_DONE
