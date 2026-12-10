$T='Z:\creatures-monsters\_pipeline\tools\run_motion_w01.ps1'
$L='Z:\creatures-monsters\_pipeline\_batches\w05\motion_v001b.log'
& $T -Slug wolf -Rig "07_rig\base\studio_unirig_a1\wolf_rig_unirig.glb" -Asset Wolf -Bible v001 *>> $L; "== wolf done" | Add-Content $L
'ALL_DONE_B' | Add-Content $L