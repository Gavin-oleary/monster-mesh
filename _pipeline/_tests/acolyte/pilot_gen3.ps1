[Console]::OutputEncoding = [Text.Encoding]::UTF8
$u = 'http://127.0.0.1:7860/api/v1'
$out=@()
foreach($j in @(@('hh_bare_ref_keyed.png','hh_bare_studio_dense_master_a2',2.74,1),@('hh_bare_ref_keyed.png','hh_bare_studio_dense_master_a2s2',2.74,2),@('griffon_ref_keyed.png','griffon_studio_dense_master_a2',1.52,1))){
 $up = & curl.exe -s -F "file=@C:\AI\_claude\$($j[0])" "$u/uploads" | ConvertFrom-Json
 $body = @{ upload_id = $up.id; name = $j[1]; profile_id = 'dense_master'; height_m = $j[2]; seed = $j[3] } | ConvertTo-Json -Compress
 try { $job = Invoke-RestMethod "$u/generations" -Method Post -ContentType 'application/json' -Body $body; $out += "$($j[1]) $($job.id)" } catch { $out += "$($j[1]) ERR $($_.Exception.Message)" }
}
$out | Add-Content C:\AI\_claude\pilot_jobs3.txt
$out
