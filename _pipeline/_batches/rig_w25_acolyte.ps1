$cmd = 'powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\w01_rig_one.ps1 -Ver w25 beholder-zombie clockwork-horror death-slaad draegloth'
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine = $cmd}
"LAUNCHED $($r.ReturnValue)"
