# Any wave: copy finished Spark jobs (DONE) into each creature's 02_generation\jobs\base\spark_<engine>_<try>\ with the ref + spec used.
# Usage: fetch_wave.ps1 -Wave w03 [-Try a1]. Skips jobs already copied or not DONE. Prints extents (a flat card has one extent near 0).
param([string]$Wave = 'w03', [string]$Try = 'a1')
$R = 'Z:\creatures-monsters\_pipeline'; $G = "$R\_batches\$Wave\gen"
foreach ($d in Get-ChildItem $G -Directory | ? { $_.Name -like "${Wave}_*_$Try" }) {
  if ($d.Name -notmatch "^${Wave}_(.+)_(t2hi3d|pixal)_(a\d+)$") { continue }
  $slug = $Matches[1]; $dst = "$R\creatures\$slug\02_generation\jobs\base\spark_$($Matches[2])_$($Matches[3])"
  if (Test-Path "$dst\model.glb") { "$($d.Name) already"; continue }
  $done = ssh spark "test -f trellis2_pipeline/jobs/out/$($d.Name)/DONE && echo yes"
  if ($done -ne 'yes') { "$($d.Name) not done"; continue }
  New-Item -ItemType Directory -Force $dst | Out-Null
  Copy-Item "$($d.FullName)\ref.png", "$($d.FullName)\spec.json", "$($d.FullName)\source.txt" $dst
  foreach ($f in 'model.glb', 'stats.json', 'timings.json') { scp "spark:trellis2_pipeline/jobs/out/$($d.Name)/$f" "$dst\" | Out-Null }
  $ext = (Get-Content "$dst\stats.json" -Raw | ConvertFrom-Json).extents
  "$($d.Name) -> $dst extents $($ext -join ',')"
}
