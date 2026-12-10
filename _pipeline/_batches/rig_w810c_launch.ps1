$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine = 'powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\rig_w810c.ps1'}
"LAUNCHED $($r.ReturnValue)"
