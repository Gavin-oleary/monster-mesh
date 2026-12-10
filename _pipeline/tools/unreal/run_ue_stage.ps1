# Runs ue_stage.py in a UE 5.8 commandlet against the STAGING project. Usage: run_ue_stage.ps1 -Jobs <jobs.json> -Out <report dir>
param([string]$Jobs, [string]$Out, [int]$WaitSec = 170)
New-Item -ItemType Directory -Force $Out | Out-Null
$env:ASOT_UE_ARGS = "$Jobs|$Out"
$U = 'Z:\creatures-monsters\_pipeline\tools\unreal'
$p = Start-Process D:\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe -ArgumentList @('X:\UE_Projects\ASOT_YP_Rebuild\ASOT_YP_Rebuild.uproject', '-run=pythonscript', "-script=$U\ue_stage.py", '-unattended', '-nopause', '-nosplash', "-abslog=$Out\ue_stage.log") -PassThru -WindowStyle Hidden
"PID $($p.Id)"
$null = $p.WaitForExit($WaitSec * 1000)
if ($p.HasExited) { "exited $($p.ExitCode)" } else { 'still running' }
Select-String -Path "$Out\ue_stage.log" -Pattern 'ASOT_STAGE' | % { $_.Line.Substring(0, [Math]::Min(1200, $_.Line.Length)) }
