@echo off
rem Wave 4 export + Unreal stage + lineup_v001 (provisional, through gates). Waits for the w03 stage to finish (one editor at a time).
cd /d Z:\creatures-monsters\_pipeline
:wait
findstr /c:STAGE_DONE _batches\w03\batch_runner.log >nul 2>&1 || (timeout /t 30 /nobreak >nul & goto wait)
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w04.wave.json --through-gates > _batches\w04\batch_runner.log 2>&1
mkdir _batches\w04\lineup_v001
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w04/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w04\lineup_v001"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w04\lineup_v001\lineup.log
echo STAGE_DONE >> _batches\w04\batch_runner.log


