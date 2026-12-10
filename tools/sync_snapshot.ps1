# Copies the text side of the live creature pipeline into this repo.
# Read-only on the live tree: robocopy only reads from Z:\creatures-monsters.
# Re-run any time, then commit. Binaries (images, meshes, renders, .blend) stay out.
param(
    [string]$Live = 'Z:\creatures-monsters',
    [string]$Repo = (Split-Path $PSScriptRoot -Parent)
)
$ErrorActionPreference = 'Stop'
$text = '*.py','*.ps1','*.cmd','*.bat','*.sh','*.md','*.json','*.jsonl','*.txt','*.csv','*.yaml','*.yml','*.toml','*.ini','*.cfg'
$xd   = '.ruff_cache','__pycache__','.git','anim_sources','node_modules','.venv','venv'
$xf   = '*.log','*.pyc','.env','*.env'

function Sync($src, $dst) {
    robocopy $src $dst $text /MIR /XD $xd /XF $xf /NFL /NDL /NJH /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "robocopy failed ($LASTEXITCODE) for $src" }
}
Sync "$Live\_pipeline"      "$Repo\_pipeline"
Sync "$Live\_lore_interim"  "$Repo\_lore_interim"
Sync "$Live\_master_index"  "$Repo\_master_index"

# Source data: root manifests plus each creature folder's data CSV (images skipped).
$src = "$Repo\source_data"
New-Item -ItemType Directory -Force $src | Out-Null
Get-ChildItem $Live -File | Copy-Item -Destination $src -Force
Get-ChildItem $Live -Directory | Where-Object { $_.Name -notlike '_*' -and $_.Name -notlike '.*' } | ForEach-Object {
    $csv = Get-ChildItem $_.FullName -File -Filter *.csv
    if ($csv) {
        $d = Join-Path "$src\creatures" $_.Name
        New-Item -ItemType Directory -Force $d | Out-Null
        $csv | Copy-Item -Destination $d -Force
    }
}
# Public repo: swap home-network IPs for placeholders.
if (Get-Command py -ErrorAction SilentlyContinue) { & py -I "$Repo\tools\scrub_private.py" $Repo } else { & python -I "$Repo\tools\scrub_private.py" $Repo }
if ($LASTEXITCODE -ne 0) { throw 'IP scrub failed: do not commit' }
$global:LASTEXITCODE = 0
Write-Host "Snapshot synced into $Repo"
