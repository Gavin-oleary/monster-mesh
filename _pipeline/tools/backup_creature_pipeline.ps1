<#
Creature pipeline backup to the NAS (F: = \\<NAS_IP>). PROPOSED: not scheduled until Gavin says yes (audit Q5).
Default is a dry run (robocopy /L). Pass -Run to copy.
Additive copy: never deletes on the NAS (/E, no /MIR, no /PURGE), so a deletion or bad edit on Z:/X: can't erase the backup.
Pipeline versions are immutable folders, so additive copies are exact history.
#>
param([switch]$Run, [string]$Dest = 'F:\ASOT_Backups\creature_pipeline')
$ErrorActionPreference = 'Stop'
$stamp = Get-Date -Format 'yyyy-MM-dd_HHmm'
$log = Join-Path $Dest "_logs\$stamp.log"
New-Item -ItemType Directory -Force (Split-Path $log) | Out-Null
$mode = @(); if (-not $Run) { $mode = @('/L') }
$common = @('/E', '/COPY:DAT', '/DCOPY:DAT', '/R:2', '/W:5', '/MT:8', '/NP', '/XJ', "/UNILOG+:$log") + $mode
$xd = @('__pycache__', 'DerivedDataCache', 'Intermediate', '.git')
# Tier A: irreplaceable pipeline work
$jobs = @(
  @{src='Z:\creatures-monsters'; dst='Z_creatures-monsters'},
  @{src='Z:\characters\production'; dst='Z_characters_production'},
  @{src='Z:\Rodin_Character_Models'; dst='Z_Rodin_Character_Models'}   # paid outputs
)
# Staging project: config + project-owned content only. Fab packs are re-downloadable and excluded.
$ue = 'X:\UE_Projects\ASOT_YP_Rebuild'
$own = 'ASOT','Audio','Blockouts','Blueprints','Collections','Developers','FORGOTTEN_REALMS','Levels','LevelSequence','Materials','Meshes','Python','Splash','Textures','Trailer','YPFull','MetaHumans','MH_Agmundr','MH_Nyxen_Shaped','MH_Rose','__ExternalActors__','__ExternalObjects__'
$jobs += @{src="$ue\Config"; dst='X_ASOT_YP_Rebuild\Config'}
foreach ($d in $own) { if (Test-Path "$ue\Content\$d") { $jobs += @{src="$ue\Content\$d"; dst="X_ASOT_YP_Rebuild\Content\$d"} } }
foreach ($j in $jobs) {
  robocopy $j.src (Join-Path $Dest $j.dst) /XD @xd @common | Out-Null
  if ($LASTEXITCODE -ge 8) { Write-Warning "robocopy failed ($LASTEXITCODE) for $($j.src); see $log" }
}
robocopy $ue (Join-Path $Dest 'X_ASOT_YP_Rebuild') *.uproject /COPY:DAT /R:2 /W:5 "/UNILOG+:$log" @mode | Out-Null
# Spark job outputs: pull into Z: first (so they are also on SAGE), then they ride along with Z:\creatures-monsters next run.
if ($Run) {
  $sparkDst = 'Z:\creatures-monsters\_spark_mirror\jobs'
  New-Item -ItemType Directory -Force $sparkDst | Out-Null
  & C:\Windows\System32\OpenSSH\scp.exe -o BatchMode=yes -r -p goleary@<SPARK_IP>:trellis2_pipeline/jobs/out $sparkDst 2>&1 | Add-Content $log
}
"done ($(if($Run){'copied'}else{'dry run'})); log: $log"
