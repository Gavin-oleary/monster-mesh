# Wave-1 export packages (FBX + textures + round trip) from a motion tag; records nothing. run_export_w01.ps1 -Only ogre,mimic [-Tag motion_proof_v001] [-Ver v001]
param([string[]]$Only = @('ogre','troglodyte','xorn','mimic','roper','behir','brown-bear'), [string]$Tag = 'motion_proof_v001', [string]$Ver = 'v001')
$Only = $Only | % { $_ -split ',' } | ? { $_ }
$B = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'; $T = 'Z:\creatures-monsters\_pipeline\tools\export_package.py'; $R = 'Z:\creatures-monsters\_pipeline\creatures'
$assets = @{ 'ogre'='Ogre'; 'troglodyte'='Troglodyte'; 'xorn'='Xorn'; 'mimic'='Mimic'; 'roper'='Roper'; 'behir'='Behir'; 'brown-bear'='BrownBear' }
foreach ($s in $Only) {
  $c = Join-Path $R $s; $out = Join-Path $c "09_exports\packages\base\$Ver"; $man = Join-Path $c "07_rig\base\$Tag\clip_manifest.json"
  if (Test-Path $out) { "== $s exists $out"; continue }
  $o = & $B -b --factory-startup --python $T -- --manifest $man --out $out --asset $assets[$s] 2>&1
  $ok = $o | Select-String 'EXPORT_OK' | select -First 1
  "== $s " + $(if ($ok) { $ok.Line.Substring(0, [Math]::Min(300, $ok.Line.Length)) } else { 'FAILED ' + (($o | select -Last 8) -join ' | ') })
}
