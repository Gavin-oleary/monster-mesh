# Creature-mode rig (draft -> complete, bones unchanged, motion none) for each "name modelId" line in rig_queue.txt.
# Writes rig_results.txt lines: name rigModelId state bones family
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$u = 'http://127.0.0.1:7860/api/v1'
function waitjob($id){ for($i=0;$i -lt 120;$i++){ $j = Invoke-RestMethod "$u/jobs/$id"; if($j.state -in 'done','error','cancelled'){ return $j }; Start-Sleep 5 }; return $j }
foreach($line in Get-Content C:\AI\_claude\rig_queue.txt){
  $n, $mid = $line.Split(' ')
  try {
    $r = Invoke-RestMethod "$u/models/$mid/rig" -Method Post -ContentType 'application/json' -Body '{"mode":"creature"}'
    $j = waitjob $r.id
    $pv = Invoke-RestMethod "$u/models/$($r.id)/rig-preview"
    $pv | ConvertTo-Json -Depth 8 | Set-Content "C:\AI\_claude\${n}_rig_preview.json" -Encoding utf8
    $bones = @($pv.bones | % { @{ name = $_.name; parent = $_.parent; head = $_.head; tail = $_.tail } })
    $body = @{ revision = $pv.revision; bones = $bones; motion = 'none' } | ConvertTo-Json -Depth 6 -Compress
    $c = Invoke-RestMethod "$u/models/$($r.id)/rig-complete" -Method Post -ContentType 'application/json' -Body $body
    $j2 = waitjob $r.id
    "$n $($r.id) $($j2.state) $($j2.result.bones) $($pv.creature_family.family)/$($pv.creature_family.status)" | Add-Content C:\AI\_claude\rig_results.txt
  } catch { "$n ERR $($_.Exception.Message) $($_.ErrorDetails.Message)" | Add-Content C:\AI\_claude\rig_results.txt }
}
"ALL_DONE" | Add-Content C:\AI\_claude\rig_results.txt
