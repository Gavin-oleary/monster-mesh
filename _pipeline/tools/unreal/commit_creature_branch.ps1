# Commits the pilot creature assets to a NEW branch of D:\AI\ASOT_Unreal using git plumbing and a temporary index.
# The working tree, the real index and master are never touched (lanes keep building and committing on master).
# Files come from the side copy X:\UE_Projects\ASOT_CreatureIntegration and the pipeline folder.
param([string]$Branch = 'creatures/pilot-test-scene', [string]$Message = 'Creatures: five pilot creatures + test catalog and test scene (staging handoff)')
$ErrorActionPreference = 'Continue'   # git writes warnings to stderr; check exit codes instead
$Repo = 'D:\AI\ASOT_Unreal'; $Side = 'X:\UE_Projects\ASOT_CreatureIntegration'; $Pipe = 'Z:\creatures-monsters\_pipeline'
Set-Location $Repo
if (git rev-parse --verify --quiet "refs/heads/$Branch") { $parent = git rev-parse "refs/heads/$Branch" } else { $parent = git rev-parse HEAD }
$tmp = Join-Path $env:TEMP "asot_creature_index_$PID"; $env:GIT_INDEX_FILE = $tmp
try {
  git read-tree $parent
  $map = @()
  Get-ChildItem "$Side\Content\ASOT\Creatures" -Recurse -File | ? { $_.Extension -in '.uasset', '.umap' } | % { $map += ,@($_.FullName, ('Content/ASOT/Creatures/' + $_.FullName.Substring("$Side\Content\ASOT\Creatures\".Length).Replace('\', '/'))) }
  Get-ChildItem "$Side\Content\ASOT\Tests\Creatures" -Recurse -File | ? { $_.Extension -in '.uasset', '.umap' } | % { $map += ,@($_.FullName, ('Content/ASOT/Tests/Creatures/' + $_.Name)) }
  Get-ChildItem "$Pipe\creature_test" -File | % { $map += ,@($_.FullName, ('SourceData/Creatures/pilot/' + $_.Name)) }
  foreach ($s in 'troll', 'hook-horror', 'griffon', 'guard-drake', 'animated-stove') {
    $lp = Get-ChildItem "$Pipe\creatures\$s\09_exports\handoff" -Recurse -Filter lane_package.json | Sort-Object FullName -Descending | select -First 1
    $map += ,@($lp.FullName, "SourceData/Creatures/pilot/lane_packages/$s.lane_package.json")
  }
  foreach ($m in $map) {
    $sha = git hash-object -w --path=$($m[1]) -- $m[0] 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $sha) { throw "hash-object failed for $($m[0])" }
    git update-index --add --cacheinfo "100644,$sha,$($m[1])"
    if ($LASTEXITCODE -ne 0) { throw "update-index failed for $($m[1])" }
  }
  $tree = git write-tree; if ($LASTEXITCODE -ne 0) { throw 'write-tree failed' }
  $commit = ($Message + "`n`nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`nClaude-Session: https://claude.ai/code/session_01X7fGiZxzqodgg6zg9ftiye") | git commit-tree $tree -p $parent
  git update-ref "refs/heads/$Branch" $commit
  "branch $Branch -> $commit ($($map.Count) files) parent $parent"
  git show --stat --format='%h %s' $commit | select -Last 6
} finally { Remove-Item $tmp -ErrorAction SilentlyContinue; Remove-Item Env:GIT_INDEX_FILE }
