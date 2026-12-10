$cmd = 'powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\w01_rig_one.ps1 -Ver w1113 horse stone-giant cloud-giant otyugh kruthik merrow elephant shambling-mound remorhaz'
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine = $cmd}
"LAUNCHED $($r.ReturnValue)"
