@echo off
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/tools/unreal/pilot_stage_jobs.json|Z:\creatures-monsters\_pipeline\pilot_run\unreal\lineup_v005"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_lineup.py" -RenderOffScreen -nosplash -nopause -abslog=Z:\creatures-monsters\_pipeline\pilot_run\unreal\lineup_v005\lineup.log

