@echo off
rem Facing fix (Claude 2026-12-09): ettercap + yeti mesh_yaw 180; waits for w03 restage
cd /d Z:\creatures-monsters\_pipeline
:wait
findstr /c:RESTAGE_DONE _batches\w03\batch_runner_v2.log >nul 2>&1 || (timeout /t 30 /nobreak >nul & goto wait)
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w04.wave.json --through-gates > _batches\w04\batch_runner_v2.log 2>&1
mkdir _batches\w04\lineup_v002
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w04/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w04\lineup_v002"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w04\lineup_v002\lineup.log
echo RESTAGE_DONE >> _batches\w04\batch_runner_v2.log
