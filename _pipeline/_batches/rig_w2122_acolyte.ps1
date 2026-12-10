$cmd = 'powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\w01_rig_one.ps1 -Ver w2122 farastu grell carrion-crawler giant-eagle'
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine = $cmd}
"LAUNCHED $($r.ReturnValue)"
