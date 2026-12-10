$cmd = 'wsl.exe -d Ubuntu-22.04 -e bash -c "sed s/\r$// /mnt/c/AI/_claude/st_batch_w03b.sh > ~/tools/st_batch_w03b.sh; bash ~/tools/st_batch_w03b.sh"'
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd }; "pid=$($r.ProcessId) rc=$($r.ReturnValue)"

