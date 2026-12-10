# Claude 2026-12-09 ~06:50Z: provisional motion for the rebuilt hydra (v005 mesh, UniRig a2), fixed author_motion.
$R = 'Z:\creatures-monsters\_pipeline'; Set-Location $R
$L = "$R\_batches\w04\motion_hydra_a2.log"
"== hydra start $(Get-Date -Format o)" | Add-Content $L
& "$R\tools\run_motion_w01.ps1" -Slug hydra -Rig '07_rig\base\studio_unirig_a2\hydra_rig_unirig.glb' -Asset Hydra -Tag 'motion_proof_a2_v001' -Bible v002 *>> $L
'ALL_DONE' | Add-Content $L
