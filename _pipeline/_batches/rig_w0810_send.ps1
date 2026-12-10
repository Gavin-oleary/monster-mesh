# Claude 2026-12-10: send provisional look picks of waves 7-10 to ACOLYTE for UniRig (-Ver w810).
$R = 'Z:\creatures-monsters\_pipeline\creatures'
$picks = @('pit-fiend|v003','neh-thalggu|v001','red-dragon|v002','scarecrow|v002','white-dragon|v003','drider|v002','chitine|v001',
  'black-dragon|v002','flesh-golem|v002','green-dragon|v002','ochre-jelly|v001',
  'banderhobb|v002','brass-dragon|v002','devourer|v002','gold-dragon|v002','lemure|v001')
$slugs = @()
foreach ($p in $picks) {
  $s, $v = $p.Split('|')
  $g = Get-ChildItem "$R\$s\04_mesh\finished\base\$v" -Filter *.glb | Select -First 1
  if (-not $g) { "MISSING $s $v"; continue }
  scp -q $g.FullName "acolyte:C:/AI/_claude/w01_fin/${s}_fin_w810.glb"; "sent $s $v"; $slugs += $s
}
$launch = "`$cmd = 'powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\w01_rig_one.ps1 -Ver w810 $($slugs -join ' ')'`r`n`$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine = `$cmd}`r`n`"LAUNCHED `$(`$r.ReturnValue)`""
$f = 'Z:\creatures-monsters\_pipeline\_batches\rig_w810_launch.ps1'; [IO.File]::WriteAllText($f, $launch)
scp -q $f acolyte:C:/AI/_claude/rig_w810_launch.ps1
ssh acolyte 'powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\_claude\rig_w810_launch.ps1'
