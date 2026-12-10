$T='Z:\creatures-monsters\_pipeline\tools\run_motion_w01.ps1'
$m=[ordered]@{'fire-giant'='FireGiant';'bulette'='Bulette';'displacer-beast'='DisplacerBeast';'earth-elemental'='EarthElemental';'manticore'='Manticore';'bronze-dragon'='AdultBronzeDragon'}
foreach($k in $m.Keys){ & $T -Slug $k -Rig "07_rig\base\studio_unirig_a1\${k}_rig_unirig.glb" -Asset $m[$k] *>> Z:\creatures-monsters\_pipeline\_batches\w02\motion_v001.log; "== $k done" | Add-Content Z:\creatures-monsters\_pipeline\_batches\w02\motion_v001.log }
'ALL_DONE' | Add-Content Z:\creatures-monsters\_pipeline\_batches\w02\motion_v001.log
