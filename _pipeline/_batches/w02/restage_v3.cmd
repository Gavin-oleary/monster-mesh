@echo off
rem Facing fix (Claude 2026-12-09): displacer + earth elemental mesh_yaw 90; re-stage whole wave, then lineup_v003
cd /d Z:\creatures-monsters\_pipeline
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w02.wave.json --through-gates > _batches\w02\batch_runner_v3.log 2>&1
mkdir _batches\w02\lineup_v003
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w02/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w02\lineup_v003"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w02\lineup_v003\lineup.log
echo RESTAGE_DONE >> _batches\w02\batch_runner_v3.log
