@echo off
set "ASOT_UE_ARGS=Z:/creatures-monsters/_pipeline/creature_test/layout-creature-test.json|Z:\creatures-monsters\_pipeline\pilot_run\unreal\asot_integration_v001"
"D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe" "X:\UE_Projects\ASOT_CreatureIntegration\ASOTWorld.uproject" -ExecCmds="py Z:/creatures-monsters/_pipeline/tools/unreal/ue_asot_integrate.py" -RenderOffScreen -nosplash -nopause -unattended -abslog=Z:\creatures-monsters\_pipeline\pilot_run\unreal\asot_integration_v001\integrate.log

