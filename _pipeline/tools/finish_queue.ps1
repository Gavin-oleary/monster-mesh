# Run finish_wave jobs one after another, after any finish_wave already running (Claude 2026-12-09).
# Usage: finish_queue.ps1 "w06|v001|cloaker,guardian-naga|0" "w05|v003|purple-worm|-90" ...
# Each entry: wave|ver|slugs|yaw[|job[|pitch[|flags]]] (flags: k = -KeepLargest) (job default spark_pixal_a1). Progress: _batches\finish_queue.log
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Entries)
$F = 'Z:\creatures-monsters\_pipeline\tools\finish_wave.ps1'
$L = 'Z:\creatures-monsters\_pipeline\_batches\finish_queue.log'
function Busy { @(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'finish_wave\.ps1' -and $_.ProcessId -ne $PID }).Count -gt 0 }
foreach ($e in $Entries) {
  while (Busy) { Start-Sleep 20 }
  $w, $v, $s, $y, $j, $p, $x = $e.Split('|'); $xa = @(); if ($x -match 'k') { $xa += '-KeepLargest' }; if (-not $p) { $p = 0 }; if (-not $j) { $j = 'spark_pixal_a1' }
  "== start $e $(Get-Date -Format o)" | Add-Content $L
  & powershell -NoProfile -ExecutionPolicy Bypass -File $F -Wave $w -Ver $v -Only $s -Job $j -Yaw $y -Pitch $p @xa
  "== done $e $(Get-Date -Format o)" | Add-Content $L
}
"== QUEUE DONE $(Get-Date -Format o)" | Add-Content $L
