$R='Z:\creatures-monsters\_pipeline'; Set-Location $R
while (-not (Select-String -Path "$R\_batches\motion_quadsides_b.log" -Pattern 'ALL_DONE' -Quiet -ErrorAction SilentlyContinue)) { Start-Sleep 10 }
& "$R\tools\run_motion_w01.ps1" -Slug purple-worm -Rig '07_rig\base\skintokens_a1\purple-worm_skintokens.glb' -Asset PurpleWorm -Tag 'motion_proof_st_v001' -Bible v001 *>> "$R\_batches\w05\motion_st_v001b.log"
'ALL_DONE' | Add-Content "$R\_batches\w05\motion_st_v001b.log"