# Claude 2026-12-09 ~05:40Z: fetch SkinTokens rigs for purple-worm + wolf (UniRig gave 6 bones / missing 2 legs), then motion_proof_st_v001 (bible v001).
$R = 'Z:\creatures-monsters\_pipeline'
$T = "$R\tools\run_motion_w01.ps1"
$L = "$R\_batches\w05\motion_st_v001.log"
while (-not ((ssh acolyte 'type C:\AI\_claude\st_out\batch_w05b.log' 2>$null) -match 'BATCH DONE')) { Start-Sleep 20 }
foreach ($s in 'purple-worm', 'wolf') {
  $d = "$R\creatures\$s\07_rig\base\skintokens_a1"; New-Item -ItemType Directory -Force $d | Out-Null
  scp "acolyte:C:/AI/_claude/st_out/$($s)_w05_skintokens.glb" "$d\$($s)_skintokens.glb" *>> $L
}
$jobs = @(
  @('purple-worm', '07_rig\base\skintokens_a1\purple-worm_skintokens.glb', 'PurpleWorm'),
  @('wolf', '07_rig\base\skintokens_a1\wolf_skintokens.glb', 'Wolf')
)
Set-Location $R
foreach ($j in $jobs) {
  "== $($j[0]) start $(Get-Date -Format o)" | Add-Content $L
  & $T -Slug $j[0] -Rig $j[1] -Asset $j[2] -Tag 'motion_proof_st_v001' -Bible v001 *>> $L
  "== $($j[0]) done" | Add-Content $L
}
'ALL_DONE' | Add-Content $L
