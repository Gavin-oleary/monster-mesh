# Motion proofs for approved wave 7-10 looks (UniRig -Ver w810). Usage: run_motion_w0710.ps1 slug[,slug...]
param([string[]]$Only = @())
$T = 'Z:\creatures-monsters\_pipeline\tools\run_motion_w01.ps1'
$L = 'Z:\creatures-monsters\_pipeline\_batches\w0710_motion_v001.log'
$A = @{ 'pit-fiend' = 'PitFiend'; 'neh-thalggu' = 'NehThalggu'; 'chitine' = 'Chitine'; 'flesh-golem' = 'FleshGolem'; 'banderhobb' = 'Banderhobb'; 'lemure' = 'Lemure'; 'drider' = 'Drider'; 'ochre-jelly' = 'OchreJelly'; 'horse' = 'Horse'; 'elephant' = 'Elephant' }
$Only = @($Only | % { $_ -split ',' } | ? { $_ })
foreach ($s in $Only) {
  $bv = (Get-ChildItem "Z:\creatures-monsters\_pipeline\creatures\$s\00_brief\bible\base" -Directory | Sort-Object Name | Select-Object -Last 1).Name
  "== $s start bible $bv $(Get-Date -Format o)" | Add-Content $L
  & $T -Slug $s -Rig "07_rig\base\studio_unirig_a1\${s}_rig_unirig.glb" -Asset $A[$s] -Bible $bv *>> $L
  "== $s done" | Add-Content $L
}
'ALL_DONE' | Add-Content $L
