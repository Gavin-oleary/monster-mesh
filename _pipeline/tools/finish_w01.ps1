# Wave 1: mesh_finish each Spark candidate to its bible measure, then render the bible's views (look review).
# Run detached; log in _batches\w01\finish.log. Outputs: creatures\<slug>\04_mesh\finished\base\v001, 08_review\views\base\v001
param([string]$Ver = 'v001', [string[]]$Only = @('ogre', 'troglodyte', 'xorn', 'mimic', 'roper', 'behir'), [string]$Job = 'spark_t2hi3d_a1', [int]$Yaw = 0)
$ErrorActionPreference = 'Continue'; $Only = @($Only | % { $_ -split ',' } | ? { $_ })
$R = 'Z:\creatures-monsters\_pipeline'; $B = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
$log = "$R\_batches\w01\finish_$Ver.log"; New-Item -ItemType Directory -Force "$R\_batches\w01" | Out-Null
$J = @{ 'ogre' = @('height', 305, 500000); 'troglodyte' = @('height', 168, 300000); 'xorn' = @('height', 152, 300000);
        'mimic' = @('length', 152, 300000); 'roper' = @('height', 274, 500000); 'behir' = @('length', 1219, 500000); 'brown-bear' = @('length', 274, 300000) }
foreach ($s in $Only) {
  $src = "$R\creatures\$s\02_generation\jobs\base\$Job\model.glb"; $out = "$R\creatures\$s\04_mesh\finished\base\$Ver"
  $ref = Get-ChildItem "$R\creatures\$s\02_generation\jobs\base\$Job" -Filter 'ref.*' | select -First 1
  "== $s $(Get-Date -Format o)" | Add-Content $log
  if (-not (Test-Path "$out\mesh_report.json")) {
    & $B -b --factory-startup --python "$R\tools\mesh_finish.py" -- --in $src --out $out --slug $s --measure $J[$s][0] --target-cm $J[$s][1] --tris $J[$s][2] --tex 4096 --yaw-deg $Yaw --match-ref $ref.FullName 2>&1 | Select-String -Pattern 'MESH_|Error|Traceback|OK' | Add-Content $log
  }
  $glb = Get-ChildItem $out -Filter *.glb | select -First 1
  $vw = "$R\creatures\$s\08_review\views\base\$Ver"
  if ($glb -and -not (Test-Path "$vw\contact_sheet.png")) {
    & $B -b --factory-startup --python "$R\tools\render_views.py" -- --mesh $glb.FullName --bible "$R\creatures\$s\00_brief\creature.json" --variant base --out $vw --px 1024 2>&1 | Select-String -Pattern 'VIEWS|Error|Traceback' | Add-Content $log
  }
}
"== ALL DONE $(Get-Date -Format o)" | Add-Content $log
