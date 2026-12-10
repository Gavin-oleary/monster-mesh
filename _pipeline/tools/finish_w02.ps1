# Wave 2: mesh_finish each Spark candidate to its bible measure, then render the bible's views (look review).
# Usage: finish_w02.ps1 -Ver v001 -Only a,b -Job spark_t2hi3d_a1 [-Yaw 0]
# Input  creatures\<slug>\02_generation\jobs\base\<Job>\model.glb (+ ref.*); outputs 04_mesh\finished\base\<Ver>, 08_review\views\base\<Ver>
param([string]$Ver = 'v001', [string[]]$Only = @('fire-giant', 'bronze-dragon', 'bulette', 'displacer-beast', 'manticore', 'earth-elemental', 'flameskull'),
      [string]$Job = 'spark_t2hi3d_a1', [int]$Yaw = 0)
$ErrorActionPreference = 'Continue'; $Only = @($Only | % { $_ -split ',' } | ? { $_ })
$R = 'Z:\creatures-monsters\_pipeline'; $B = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
$log = "$R\_batches\w02\finish_$Ver.log"; New-Item -ItemType Directory -Force "$R\_batches\w02" | Out-Null
$J = @{ 'fire-giant' = @('height', 549, 500000); 'bronze-dragon' = @('length', 1500, 500000); 'bulette' = @('length', 366, 300000);
        'displacer-beast' = @('length', 274, 300000); 'manticore' = @('length', 305, 300000); 'earth-elemental' = @('height', 366, 300000);
        'flameskull' = @('length', 30, 100000) }
foreach ($s in $Only) {
  $jd = "$R\creatures\$s\02_generation\jobs\base\$Job"; $src = "$jd\model.glb"; $out = "$R\creatures\$s\04_mesh\finished\base\$Ver"
  $ref = Get-ChildItem $jd -Filter 'ref.*' | select -First 1
  "== $s $Job $(Get-Date -Format o)" | Add-Content $log
  if (-not (Test-Path $src)) { "   missing $src" | Add-Content $log; continue }
  if (-not (Test-Path "$out\mesh_report.json")) {
    & $B -b --factory-startup --python "$R\tools\mesh_finish.py" -- --in $src --out $out --slug $s --measure $J[$s][0] --target-cm $J[$s][1] --tris $J[$s][2] --tex 4096 --yaw-deg $Yaw --match-ref $ref.FullName 2>&1 | Select-String -Pattern 'MESH_|Error|Traceback|OK' | Add-Content $log
  }
  $glb = Get-ChildItem $out -Filter *.glb | select -First 1
  $vw = "$R\creatures\$s\08_review\views\base\$Ver"
  if ($glb -and -not (Test-Path "$vw\side_left.png")) {
    & $B -b --factory-startup --python "$R\tools\render_views.py" -- --mesh $glb.FullName --bible "$R\creatures\$s\00_brief\creature.json" --variant base --out $vw --px 1024 2>&1 | Select-String -Pattern 'VIEWS|Error|Traceback' | Add-Content $log
  }
}
"== ALL DONE $(Get-Date -Format o)" | Add-Content $log
