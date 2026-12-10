# Wave-2 export packages (FBX + textures + round trip) from a motion tag; records nothing. run_export_w02.ps1 -Only ogre,mimic [-Tag motion_proof_v001] [-Ver v001]
param([string[]]$Only = @('fire-giant','bulette','displacer-beast','earth-elemental','manticore','bronze-dragon','flameskull'), [string]$Tag = 'motion_proof_v001', [string]$Ver = 'v001')
$Only = $Only | % { $_ -split ',' } | ? { $_ }
$B = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'; $T = 'Z:\creatures-monsters\_pipeline\tools\export_package.py'; $R = 'Z:\creatures-monsters\_pipeline\creatures'
$assets = @{ 'fire-giant'='FireGiant'; 'bulette'='Bulette'; 'displacer-beast'='DisplacerBeast'; 'earth-elemental'='EarthElemental'; 'manticore'='Manticore'; 'bronze-dragon'='AdultBronzeDragon'; 'flameskull'='Flameskull' }
foreach ($s in $Only) {
  $c = Join-Path $R $s; $out = Join-Path $c "09_exports\packages\base\$Ver"; $man = Join-Path $c "07_rig\base\$Tag\clip_manifest.json"
  if (Test-Path $out) { "== $s exists $out"; continue }
  $o = & $B -b --factory-startup --python $T -- --manifest $man --out $out --asset $assets[$s] 2>&1
  $ok = $o | Select-String 'EXPORT_OK' | select -First 1
  "== $s " + $(if ($ok) { $ok.Line.Substring(0, [Math]::Min(300, $ok.Line.Length)) } else { 'FAILED ' + (($o | select -Last 8) -join ' | ') })
}

