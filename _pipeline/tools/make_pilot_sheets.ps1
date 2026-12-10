$py='C:\Users\olear\miniconda3\python.exe'; $r='Z:\creatures-monsters\_pipeline'; $o="$r\pilot_run\sheets"; New-Item -ItemType Directory -Force $o | Out-Null
$rows = @(
 @('troll','base','v002','v002','Troll - Studio TRELLIS.2, finished v002 (274 cm, 500k tris)'),
 @('troll','base','v003','v003','Troll - Spark TRELLIS.2 + Hi3D refine, finished v003 (274 cm, 500k)'),
 @('hook-horror','bare','v013','v002','Hook horror bare - Studio, cleaned reference, finished v013 (274 cm, 500k)'),
 @('hook-horror','bare','v012','v003','Hook horror bare - Spark Pixal3D, finished v012 (274 cm, 500k)'),
 @('hook-horror','bare','v016','v004','Hook horror bare - Spark TRELLIS.2 + Hi3D refine, finished v016 (274 cm, 500k)'),
 @('guard-drake','base','v003','v002','Guard drake - Spark TRELLIS.2 + Hi3D refine, finished v003 (180 cm long, 300k)'),
 @('griffon','base','v003','v001','Griffon - Studio, plinth removed, finished v003 (244 cm long, 50k classic LOD0)'),
 @('guard-drake','base','v001','v001','Guard drake - Studio, finished v001 (180 cm long, 300k)'),
 @('animated-stove','base','v002','v001','Animated Stove - procedural Blender build v002 (200 cm, 14k, rigged)')
)
$all=@()
foreach($x in $rows){
  $c="$r\creatures\$($x[0])"; $f="$c\04_mesh\finished\$($x[1])\$($x[2])\renders"; $v="$c\01_references\candidates\$($x[1])\$($x[3])"
  $imgs=@(Get-ChildItem $f -Filter *.png | Sort Name | Select -Expand FullName) + @(Get-ChildItem $v -Filter *.png | ? { $_.Name -ne 'scale_check.png' } | Sort Name | Select -Expand FullName) + @(Get-ChildItem $v -Filter scale_check.png | Select -Expand FullName)
  $out="$o\$($x[0])_$($x[1])_$($x[2]).jpg"; & $py $r\tools\contact_sheet.py $out $x[4] @imgs; $all += $out
}
$fe="$r\creatures\hook-horror\04_mesh\finished\feathered\v004\renders"
& $py $r\tools\contact_sheet.py "$o\hook-horror_feathered_v004.jpg" 'Hook horror feathered - attachment set on bare v013 (crest + hook plumes)' @(Get-ChildItem $fe -Filter *.png | Sort Name | Select -Expand FullName)
Get-ChildItem $o | Select Name,Length
