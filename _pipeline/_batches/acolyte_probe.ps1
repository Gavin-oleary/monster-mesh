Get-ChildItem C:\AI\TRELLIS-Studio -File | Where-Object { $_.Extension -in @('.bat','.ps1','.cmd') } | Select-Object -Expand Name
'BOOT ' + (Get-CimInstance Win32_OperatingSystem).LastBootUpTime
Get-Process python* -ErrorAction SilentlyContinue | Select-Object Id,StartTime,Path | Format-Table -Auto | Out-String -Width 200
Get-ChildItem C:\AI\_claude -File | Where-Object { $_.Name -match 'studio|start|launch' } | Select-Object -Expand Name
Get-ScheduledTask | Where-Object { $_.TaskName -match 'trellis|studio' } | Select-Object TaskName,State | Format-Table -Auto | Out-String
