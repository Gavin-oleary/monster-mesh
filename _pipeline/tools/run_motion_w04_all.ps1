$T='Z:\creatures-monsters\_pipeline\tools\run_motion_w01.ps1'
$L='Z:\creatures-monsters\_pipeline\_batches\w04\motion_v001.log'
$m=[ordered]@{'umber-hulk'='UmberHulk';'ettercap'='Ettercap';'hydra'='Hydra';'winter-wolf'='WinterWolf';'worg'='Worg';'yeti'='Yeti'}
foreach($k in $m.Keys){ & $T -Slug $k -Rig "07_rig\base\studio_unirig_a1\${k}_rig_unirig.glb" -Asset $m[$k] -Bible v002 *>> $L; "== $k done" | Add-Content $L }
'ALL_DONE' | Add-Content $L
