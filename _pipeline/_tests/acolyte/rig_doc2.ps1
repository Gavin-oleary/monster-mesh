[Console]::OutputEncoding = [Text.Encoding]::UTF8
$t = Get-Content C:\AI\TRELLIS-Studio\docs\API.md
$t[180..262] -join "`n"
"=== import lines"
Select-String -Path C:\AI\TRELLIS-Studio\docs\API.md -Pattern 'import' | Select -First 20 | % { "$($_.LineNumber): $($_.Line.Trim())" }
