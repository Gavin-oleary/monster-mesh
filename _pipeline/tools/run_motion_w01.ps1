# Motion proof for one wave-1 creature. run_motion_w01.ps1 -Slug ogre -Rig 07_rig\base\studio_unirig_a1\ogre_rig_unirig.glb -Asset Ogre [-Tag motion_proof_v001] [-Bible v002]
param([string]$Slug, [string]$Rig, [string]$Asset, [string]$Tag = 'motion_proof_v001', [string]$Bible = 'v002', [string]$Var = 'base')
$B = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
$T = 'Z:\creatures-monsters\_pipeline\tools\author_motion.py'
$c = Join-Path 'Z:\creatures-monsters\_pipeline\creatures' $Slug
$out = Join-Path $c ("07_rig\" + $Var + "\" + $Tag)
& $B -b --factory-startup --python $T -- --rig (Join-Path $c $Rig) --bible (Join-Path $c ("00_brief\bible\" + $Var + "\" + $Bible + "\creature.json")) --variant $Var --out $out --asset $Asset *> "$out.log"
Select-String -Path "$out.log" -Pattern 'ROLES|ADDED_WINGS|MOTION_OK|Traceback|Error:|line \d' | % { $_.Line.Substring(0, [Math]::Min(900, $_.Line.Length)) }
if (Test-Path (Join-Path $out 'clip_manifest.json')) { & C:\Users\olear\miniconda3\python.exe Z:\creatures-monsters\_pipeline\tools\motion_sheet.py $out ("Z:\creatures-monsters\_pipeline\_batches\w01\" + $Slug + "_" + $Tag + ".jpg") 200 }
