[Console]::OutputEncoding = [Text.Encoding]::UTF8
$t = Get-Content C:\AI\TRELLIS-Studio\docs\API.md
$t[18..45] -join "`n"
"=== rig section"
$t[144..180] -join "`n"
"=== status features"
(Invoke-RestMethod http://127.0.0.1:7860/api/v1/status).features | ConvertTo-Json -Depth 3 | Select -First 60
