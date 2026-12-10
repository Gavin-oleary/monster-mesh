$cmd = 'powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\w01_rig_one.ps1 -Ver w2829 hydroloth green-slaad red-slaad marilith tlincalli'
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine = $cmd}
"LAUNCHED $($r.ReturnValue)"
