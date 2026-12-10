$R='Z:\creatures-monsters\_pipeline'; Set-Location $R
while (-not (Select-String -Path "$R\_batches\w05\motion_st_v001b.log" -Pattern 'ALL_DONE' -Quiet -ErrorAction SilentlyContinue)) { Start-Sleep 10 }
& "$R\tools\run_motion_w01.ps1" -Slug bronze-dragon -Rig '07_rig\base\skintokens_a1\bronze-dragon_skintokens.glb' -Asset BronzeDragon -Tag 'motion_proof_qs_v002' -Bible v002 *>> "$R\_batches\motion_quadsides_c.log"
'ALL_DONE' | Add-Content "$R\_batches\motion_quadsides_c.log"