# Any wave: mesh_finish each Spark candidate to its bible measure (read from the package's creature.json), then render the views.
# Usage: finish_wave.ps1 -Wave w03 -Ver v001 -Only a,b -Job spark_t2hi3d_a1 [-Yaw 0]
# Input creatures\<slug>\02_generation\jobs\base\<Job>\model.glb (+ ref.*); outputs 04_mesh\finished\base\<Ver>, 08_review\views\base\<Ver>
# Triangle budget from the bible size class: Tiny/Small 100k, Medium/Large 300k, Huge+ 500k.
param([string]$Wave = 'w03', [string]$Ver = 'v001', [string[]]$Only = @(), [string]$Job = 'spark_t2hi3d_a1', [int]$Yaw = 0, [int]$Pitch = 0, [double]$Floater = 0.05, [string]$Close = 'solidify', [double]$VoxelDiv = 400, [switch]$KeepLargest)
$ErrorActionPreference = 'Continue'; $Only = @($Only | % { $_ -split ',' } | ? { $_ })
$R = 'Z:\creatures-monsters\_pipeline'; $B = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
$log = "$R\_batches\$Wave\finish_$Ver.log"; New-Item -ItemType Directory -Force "$R\_batches\$Wave" | Out-Null
foreach ($s in $Only) {
  $bible = Get-Content "$R\creatures\$s\00_brief\creature.json" -Raw | ConvertFrom-Json
  $m = $bible.scale.primary_measure; $cm = $bible.scale.measures.$m.cm
  if (-not $cm) { $cm = $bible.scale.measures.$m.value_cm }
  $size = "$($bible.identity.size_category)"
  $tris = if ($size -in 'H', 'G') { 500000 } elseif ($size -in 'T', 'S') { 100000 } else { 300000 }
  $jd = "$R\creatures\$s\02_generation\jobs\base\$Job"; $src = "$jd\model.glb"; $out = "$R\creatures\$s\04_mesh\finished\base\$Ver"
  $ref = Get-ChildItem $jd -Filter 'ref.*' -ErrorAction SilentlyContinue | select -First 1
  "== $s $Job measure=$m cm=$cm tris=$tris $(Get-Date -Format o)" | Add-Content $log
  if (-not (Test-Path $src) -or -not $cm) { "   missing $src or measure" | Add-Content $log; continue }
  if (-not (Test-Path "$out\mesh_report.json")) {
    & $B -b --factory-startup --python "$R\tools\mesh_finish.py" -- --in $src --out $out --slug $s --measure $m --target-cm $cm --tris $tris --tex 4096 --yaw-deg $Yaw --pitch-deg $Pitch --floater-frac $Floater --close $Close --voxel-div $VoxelDiv $(if ($KeepLargest) { '--keep-largest' }) --match-ref $ref.FullName 2>&1 | Select-String -Pattern 'MESH_|Error|Traceback|OK' | Add-Content $log
  }
  $glb = Get-ChildItem $out -Filter *.glb -ErrorAction SilentlyContinue | select -First 1
  $vw = "$R\creatures\$s\08_review\views\base\$Ver"
  if ($glb -and -not (Test-Path "$vw\side_left.png")) {
    & $B -b --factory-startup --python "$R\tools\render_views.py" -- --mesh $glb.FullName --bible "$R\creatures\$s\00_brief\creature.json" --variant base --out $vw --px 1024 2>&1 | Select-String -Pattern 'VIEWS|Error|Traceback' | Add-Content $log
  }
}
"== ALL DONE $(Get-Date -Format o)" | Add-Content $log
