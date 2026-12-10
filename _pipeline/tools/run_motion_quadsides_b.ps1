# Claude 2026-12-09: SkinTokens rigs for worg + owlbear under the quadruped side fix (UniRig still misses one hind leg). Tag motion_proof_qs_st_v001.
$R = 'Z:\creatures-monsters\_pipeline'; Set-Location $R
$T = "$R\tools\run_motion_w01.ps1"
$L = "$R\_batches\motion_quadsides_b.log"
while (-not (Select-String -Path "$R\_batches\motion_quadsides.log" -Pattern 'ALL_DONE' -Quiet)) { Start-Sleep 10 }
$jobs = @(
  @('worg', '07_rig\base\skintokens_a1\worg_skintokens.glb', 'Worg', 'v002'),
  @('owlbear', '07_rig\base\skintokens_a1\owlbear_skintokens.glb', 'Owlbear', 'v002')
)
foreach ($j in $jobs) {
  "== $($j[0]) start $(Get-Date -Format o)" | Add-Content $L
  & $T -Slug $j[0] -Rig $j[1] -Asset $j[2] -Tag 'motion_proof_qs_st_v001' -Bible $j[3] *>> $L
  "== $($j[0]) done" | Add-Content $L
}
'ALL_DONE' | Add-Content $L
