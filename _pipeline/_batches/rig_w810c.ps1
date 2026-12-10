# waits for any running w01_rig_one batch, then rigs drider + ochre-jelly (MF-1 re-finishes)
while (Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'w01_rig_one.ps1' -and $_.ProcessId -ne $PID }) { Start-Sleep 30 }
& powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\w01_rig_one.ps1 -Ver w810c drider ochre-jelly
