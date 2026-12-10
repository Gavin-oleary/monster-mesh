$T='Z:\creatures-monsters\_pipeline\tools\run_motion_w01.ps1'; $L='Z:\creatures-monsters\_pipeline\_batches\w02\motion_st_v001.log'
$m=[ordered]@{'bronze-dragon'='AdultBronzeDragon';'manticore'='Manticore'}
foreach($k in $m.Keys){ & $T -Slug $k -Rig "07_rig\base\skintokens_a1\${k}_skintokens.glb" -Asset $m[$k] -Tag motion_proof_st_v001 *>> $L; "== $k done" | Add-Content $L }
'ALL_DONE' | Add-Content $L
