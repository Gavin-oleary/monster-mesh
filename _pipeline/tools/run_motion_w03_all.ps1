$T='Z:\creatures-monsters\_pipeline\tools\run_motion_w01.ps1'
$L='Z:\creatures-monsters\_pipeline\_batches\w03\motion_v001.log'
$m=[ordered]@{'owlbear'='Owlbear';'hill-giant'='HillGiant';'stone-golem'='StoneGolem';'gargoyle'='Gargoyle';'rust-monster'='RustMonster';'giant-spider'='GiantSpider';'basilisk'='Basilisk'}
foreach($k in $m.Keys){ & $T -Slug $k -Rig "07_rig\base\studio_unirig_a1\${k}_rig_unirig.glb" -Asset $m[$k] -Bible v001 *>> $L; "== $k done" | Add-Content $L }
'ALL_DONE' | Add-Content $L
