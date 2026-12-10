# Tiny Studio REST helper: st.ps1 <METHOD> <path> [json-body-or-@file] [maxchars]
param([string]$m='GET', [string]$p='/status', [string]$b='', [int]$max=4000)
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$u = 'http://127.0.0.1:7860/api/v1' + $p
if ($b.StartsWith('@')) { $b = Get-Content $b.Substring(1) -Raw }
try {
  if ($m -eq 'GET') { $r = Invoke-WebRequest $u -UseBasicParsing } else { $r = Invoke-WebRequest $u -Method $m -ContentType 'application/json' -Body $b -UseBasicParsing }
  $t = $r.Content
} catch { $t = "HTTP_ERR $($_.Exception.Message) $($_.ErrorDetails.Message)" }
$t | Set-Content C:\AI\_claude\last.json -Encoding utf8
if ($t.Length -gt $max) { $t.Substring(0, $max) } else { $t }
