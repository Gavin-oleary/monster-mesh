$T='Z:\creatures-monsters\_pipeline\tools\run_motion_w01.ps1'
$L='Z:\creatures-monsters\_pipeline\_batches\w05\motion_v001.log'
& $T -Slug iron-golem -Rig "07_rig\base\studio_unirig_a1\iron-golem_rig_unirig.glb" -Asset IronGolem -Bible v001 *>> $L; "== iron-golem done" | Add-Content $L
& $T -Slug beholder -Rig "07_rig\base\procedural_a1\beholder_rig.glb" -Asset Beholder -Bible v001 *>> $L; "== beholder done" | Add-Content $L
'ALL_DONE_A' | Add-Content $L
