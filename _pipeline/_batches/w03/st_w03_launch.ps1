$cmd = 'wsl.exe -d Ubuntu-22.04 -e bash -c "sed s/\r$// /mnt/c/AI/_claude/st_batch_w03.sh > ~/tools/st_batch_w03.sh; bash ~/tools/st_batch_w03.sh"'
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd }; "pid=$($r.ProcessId) rc=$($r.ReturnValue)"
