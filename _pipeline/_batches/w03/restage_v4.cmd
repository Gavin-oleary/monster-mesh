@echo off
rem Claude 2026-12-09: quadruped leg-side fix; w02 manticore motion_proof_qs_v001 export v002, then w03 owlbear SkinTokens rig motion_proof_qs_st_v001 export v002
cd /d Z:\creatures-monsters\_pipeline
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w02.wave.json --through-gates > _batches\w02\batch_runner_v4.log 2>&1
mkdir _batches\w02\lineup_v004
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w02/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w02\lineup_v004"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w02\lineup_v004\lineup.log
echo RESTAGE_DONE >> _batches\w02\batch_runner_v4.log
C:\Users\olear\miniconda3\python.exe tools\batch_runner.py _batches\w03.wave.json --through-gates > _batches\w03\batch_runner_v4.log 2>&1
mkdir _batches\w03\lineup_v004
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/_batches/w03/stage_jobs.json|Z:\creatures-monsters\_pipeline\_batches\w03\lineup_v004"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\_batches\w03\lineup_v004\lineup.log
echo RESTAGE_DONE >> _batches\w03\batch_runner_v4.log
