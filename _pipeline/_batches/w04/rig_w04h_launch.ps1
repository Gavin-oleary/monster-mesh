$busy = @(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'w01_rig_one|st_batch|skintokens' }).Count
"BUSY $busy"
$cmd = 'powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\w01_rig_one.ps1 -Ver w04h hydra'
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine = $cmd}
"LAUNCHED $($r.ReturnValue) pid $($r.ProcessId)"
