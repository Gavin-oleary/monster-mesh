@echo off
rem Claude 2026-12-09: w03 v3 (hill-giant mesh_yaw -45) then w04 v3 (yeti -90, umber-hulk SkinTokens rig, export v002)
cd /d Z:\creatures-monsters\_pipeline
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w03.wave.json --through-gates > _batches\w03\batch_runner_v3.log 2>&1
mkdir _batches\w03\lineup_v003
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w03/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w03\lineup_v003"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w03\lineup_v003\lineup.log
echo RESTAGE_DONE >> _batches\w03\batch_runner_v3.log
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w04.wave.json --through-gates > _batches\w04\batch_runner_v3.log 2>&1
mkdir _batches\w04\lineup_v003
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w04/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w04\lineup_v003"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w04\lineup_v003\lineup.log
echo RESTAGE_DONE >> _batches\w04\batch_runner_v3.log
