[Console]::OutputEncoding = [Text.Encoding]::UTF8
Select-String -Path C:\AI\TRELLIS-Studio\docs\*.md -Pattern 'rig|motion|animat|skelet|retarget' | Select -First 80 | % { "$($_.Filename):$($_.LineNumber): $($_.Line.Trim())" }
