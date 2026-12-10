# Provisional UniRig for wave 11-13 look picks (Claude 2026-12-10), before look approval; nothing recorded.
$C = 'Z:\creatures-monsters\_pipeline\creatures'
$P = @{ 'horse'='v002'; 'stone-giant'='v002'; 'cloud-giant'='v004'; 'otyugh'='v003'; 'kruthik'='v001'; 'merrow'='v001'; 'elephant'='v002'; 'shambling-mound'='v001'; 'remorhaz'='v001' }
foreach ($s in $P.Keys) {
  $src = "$C\$s\04_mesh\finished\base\$($P[$s])\SM_$s.glb"
  scp -q $src "acolyte:C:/AI/_claude/w01_fin/${s}_fin_w1113.glb"
  "copied $s $($P[$s])"
}
$slugs = ($P.Keys -join ' ')
ssh acolyte "powershell -NoProfile -Command `"Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine='powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\w01_rig_one.ps1 -Ver w1113 $slugs'} | Select ReturnValue`""
