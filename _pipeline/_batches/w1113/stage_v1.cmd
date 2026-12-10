@echo off
rem Waves 11-13 (horse, elephant) approved looks: export + Unreal stage + lineup_v001 (provisional, through gates). Staging project only.
cd /d Z:\creatures-monsters\_pipeline
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w1113.wave.json --through-gates > _batches\w1113\batch_runner.log 2>&1
mkdir _batches\w1113\lineup_v001
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w1113/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w1113\lineup_v001"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w1113\lineup_v001\lineup.log
echo STAGE_DONE >> _batches\w1113\batch_runner.log
