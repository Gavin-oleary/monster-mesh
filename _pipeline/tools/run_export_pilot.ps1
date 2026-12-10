# Builds export packages (FBX + textures + round trip) from a motion tag without recording anything. Usage: run_export_pilot.ps1 -Tag motion_proof_v003 -Ver v003
param([string]$Tag = 'motion_proof_v003', [string]$Ver = 'v003')
$B = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'; $T = 'Z:\creatures-monsters\_pipeline\tools\export_package.py'; $R = 'Z:\creatures-monsters\_pipeline\creatures'
$jobs = @(@{s='troll';v='base';a='Troll'}, @{s='hook-horror';v='bare';a='HookHorror'}, @{s='griffon';v='base';a='Griffon'}, @{s='guard-drake';v='base';a='GuardDrake'}, @{s='animated-stove';v='base';a='AnimatedStove'})
foreach ($j in $jobs) {
  $c = Join-Path $R $j.s; $out = Join-Path $c "09_exports\packages\$($j.v)\$Ver"; $man = Join-Path $c "07_rig\$($j.v)\$Tag\clip_manifest.json"
  $o = & $B -b --factory-startup --python $T -- --manifest $man --out $out --asset $j.a 2>&1
  $ok = $o | Select-String 'EXPORT_OK' | select -First 1
  "== $($j.s) " + $(if ($ok) { $ok.Line.Substring(0, [Math]::Min(300, $ok.Line.Length)) } else { 'FAILED ' + (($o | select -Last 8) -join ' | ') })
}
