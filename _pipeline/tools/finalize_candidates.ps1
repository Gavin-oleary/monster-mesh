# Render gap-fill views and dry-run QA for the chosen finished candidates; writes pilot_run\qa_summary.json
$b='C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'; $py='C:\Users\olear\miniconda3\python.exe'; $r='Z:\creatures-monsters\_pipeline'
$rows = @(
 @('troll','base','v002','v002','studio'),
 @('troll','base','v003','v003','spark_trellis2_hi3d'),
 @('hook-horror','bare','v013','v002','studio'),
 @('hook-horror','bare','v012','v003','spark_pixal3d'),
 @('hook-horror','bare','v016','v004','spark_trellis2_hi3d'),
 @('griffon','base','v003','v001','studio'),
 @('guard-drake','base','v003','v002','spark_trellis2_hi3d'),
 @('guard-drake','base','v001','v001','studio'),
 @('animated-stove','base','v002','v001','blender_procedural')
)
$out=@(); Set-Location $r\tools
foreach($x in $rows){
  $c="$r\creatures\$($x[0])"; $fin="$c\04_mesh\finished\$($x[1])\$($x[2])"; $cand="$c\01_references\candidates\$($x[1])\$($x[3])"
  $m=Get-ChildItem $fin -Filter *.glb | Select -First 1 -Expand FullName
  if(!(Test-Path "$cand\candidate_manifest.json")){ & $b -b --factory-startup --python $r\tools\render_views.py -- --mesh $m --bible $c\00_brief\creature.json --variant $x[1] --out $cand 2>&1 | Out-Null }
  $mf=(& $py creature_pipeline.py --creature $x[0] --variant $x[1] qa mesh_finish "mesh_report=$fin\mesh_report.json" 2>&1 | Out-String | ConvertFrom-Json).result
  $rg=(& $py creature_pipeline.py --creature $x[0] --variant $x[1] qa ref_gapfill "candidate_manifest=$cand\candidate_manifest.json" 2>&1 | Out-String | ConvertFrom-Json).result
  $rep=Get-Content "$fin\mesh_report.json" -Raw | ConvertFrom-Json
  $out += [pscustomobject]@{creature=$x[0]; variant=$x[1]; finished=$fin; candidates=$cand; tool=$x[4]; tris=$rep.finished.tris; shells=$rep.finished.shells; bbox_cm=$rep.finished.bbox_cm; measure=$rep.finished.measure; measured_cm=$rep.finished.measured_cm;
     delight_before=$rep.delight.detail.before.ratio_up_over_down; delight_after=$rep.delight.ratio_up_over_down; mf_errors=@($mf.errors); mf_warnings=@($mf.warnings); rg_errors=@($rg.errors); rg_warnings=@($rg.warnings)}
}
New-Item -ItemType Directory -Force $r\pilot_run | Out-Null
$out | ConvertTo-Json -Depth 5 | Set-Content $r\pilot_run\qa_summary.json -Encoding utf8
$out | % { "$($_.creature)/$($_.variant) $($_.tool): tris $($_.tris) shells $($_.shells) $($_.measure) $($_.measured_cm) delight $($_.delight_before)->$($_.delight_after) MFerr $($_.mf_errors.Count) MFwarn $($_.mf_warnings.Count) RGerr $($_.rg_errors.Count) RGwarn $($_.rg_warnings.Count)" }
