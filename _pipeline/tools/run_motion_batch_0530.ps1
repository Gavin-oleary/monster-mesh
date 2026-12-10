# Motion proofs (Claude 2026-12-09 ~05:30Z): SkinTokens retries for rigs that failed RG-R1, plus wave-5 provisional UniRig rigs.
$T = 'Z:\creatures-monsters\_pipeline\tools\run_motion_w01.ps1'
$L = 'Z:\creatures-monsters\_pipeline\_batches\motion_batch_0530.log'
$jobs = @(
  @('owlbear', '07_rig\base\skintokens_a1\owlbear_skintokens.glb', 'Owlbear', 'motion_proof_st_v001', 'v002'),
  @('gargoyle', '07_rig\base\skintokens_a1\gargoyle_skintokens.glb', 'Gargoyle', 'motion_proof_st_v001', 'v002'),
  @('umber-hulk', '07_rig\base\skintokens_a1\umber-hulk_skintokens.glb', 'UmberHulk', 'motion_proof_st_v001', 'v002'),
  @('worg', '07_rig\base\skintokens_a1\worg_skintokens.glb', 'Worg', 'motion_proof_st_v001', 'v002'),
  @('clay-golem', '07_rig\base\studio_unirig_a1\clay-golem_rig_unirig.glb', 'ClayGolem', 'motion_proof_v001', 'v001'),
  @('frost-giant', '07_rig\base\studio_unirig_a1\frost-giant_rig_unirig.glb', 'FrostGiant', 'motion_proof_v001', 'v001'),
  @('hezrou', '07_rig\base\studio_unirig_a1\hezrou_rig_unirig.glb', 'Hezrou', 'motion_proof_v001', 'v001')
)
foreach ($j in $jobs) {
  "== $($j[0]) $($j[3]) start $(Get-Date -Format o)" | Add-Content $L
  & $T -Slug $j[0] -Rig $j[1] -Asset $j[2] -Tag $j[3] -Bible $j[4] *>> $L
  "== $($j[0]) done" | Add-Content $L
}
'ALL_DONE' | Add-Content $L
