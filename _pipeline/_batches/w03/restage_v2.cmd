@echo off
rem Facing fix (Claude 2026-12-09): basilisk 75, gargoyle 115, rust-monster 0, hill-giant 45 mesh_yaw; waits for w04 stage
cd /d Z:\creatures-monsters\_pipeline
:wait
findstr /c:STAGE_DONE _batches\w04\batch_runner.log >nul 2>&1 || (timeout /t 30 /nobreak >nul & goto wait)
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w03.wave.json --through-gates > _batches\w03\batch_runner_v2.log 2>&1
mkdir _batches\w03\lineup_v002
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w03/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w03\lineup_v002"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w03\lineup_v002\lineup.log
echo RESTAGE_DONE >> _batches\w03\batch_runner_v2.log
