# Motion proofs for the five pilot creatures (author_motion.py). Usage: run_motion_pilot.ps1 -Tag motion_v010
param([string]$Tag = 'motion_final')
$B = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
$T = 'Z:\creatures-monsters\_pipeline\tools\author_motion.py'
$R = 'Z:\creatures-monsters\_pipeline\creatures'
$jobs = @(
  @{slug='guard-drake'; var='base'; rig='07_rig\base\studio_unirig_a1\gdrake_rig_unirig.glb'; bible='v002'; asset='GuardDrake'},
  @{slug='troll'; var='base'; rig='07_rig\base\studio_unirig_a1\troll_rig_unirig.glb'; bible='v002'; asset='Troll'},
  @{slug='hook-horror'; var='bare'; rig='07_rig\bare\studio_unirig_a1\hookhorror_rig_unirig.glb'; bible='v003'; asset='HookHorror'},
  @{slug='griffon'; var='base'; rig='07_rig\base\skintokens_a1\griffon_v003_skintokens.glb'; bible='v002'; asset='Griffon'},
  @{slug='animated-stove'; var='base'; rig='04_mesh\finished\base\v002\SKM_AnimatedStove.glb'; bible='v002'; asset='AnimatedStove'}
)
foreach ($j in $jobs) {
  $c = Join-Path $R $j.slug
  $out = Join-Path $c ("07_rig\" + $j.var + "\" + $Tag)
  $log = "$out.log"
  & $B -b --factory-startup --python $T -- --rig (Join-Path $c $j.rig) --bible (Join-Path $c ("00_brief\bible\" + $j.var + "\" + $j.bible + "\creature.json")) --variant $j.var --out $out --asset $j.asset *> $log
  $hit = Select-String -Path $log -Pattern 'ROLES|ADDED_WINGS|MOTION_OK|Traceback|Error:' | % { $_.Line.Substring(0, [Math]::Min(700, $_.Line.Length)) }
  "== $($j.slug)"; $hit
}
