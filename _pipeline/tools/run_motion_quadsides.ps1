# Claude 2026-12-09 ~05:50Z: re-author motion after the quadruped leg-side fix in author_motion.py (backup .bak_quadsides).
# Tag motion_proof_qs_v001 so earlier proofs stay untouched.
$R = 'Z:\creatures-monsters\_pipeline'; Set-Location $R
$T = "$R\tools\run_motion_w01.ps1"
$L = "$R\_batches\motion_quadsides.log"
$jobs = @(
  @('wolf', '07_rig\base\skintokens_a1\wolf_skintokens.glb', 'Wolf', 'v001'),
  @('worg', '07_rig\base\studio_unirig_a1\worg_rig_unirig.glb', 'Worg', 'v002'),
  @('owlbear', '07_rig\base\studio_unirig_a1\owlbear_rig_unirig.glb', 'Owlbear', 'v002'),
  @('manticore', '07_rig\base\studio_unirig_a1\manticore_rig_unirig.glb', 'Manticore', 'v002'),
  @('bronze-dragon', '07_rig\base\skintokens_a1\bronze-dragon_skintokens.glb', 'BronzeDragon', 'v002')
)
foreach ($j in $jobs) {
  "== $($j[0]) start $(Get-Date -Format o)" | Add-Content $L
  & $T -Slug $j[0] -Rig $j[1] -Asset $j[2] -Tag 'motion_proof_qs_v001' -Bible $j[3] *>> $L
  "== $($j[0]) done" | Add-Content $L
}
'ALL_DONE' | Add-Content $L
