# Import finished pilot GLBs into TRELLIS Studio; append "<name> <job_id>" to studio_import_jobs.txt
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$u = 'http://127.0.0.1:7860/api/v1'; $out = @()
foreach($n in @('hookhorror_fin_v016','griffon_fin_v003','gdrake_fin_v003')){
 $up = & curl.exe -s -F "file=@C:\AI\_claude\pilot_fin\$n.glb" "$u/uploads" | ConvertFrom-Json
 $body = @{ upload_id = $up.id; name = $n } | ConvertTo-Json -Compress
 try { $job = Invoke-RestMethod "$u/imports" -Method Post -ContentType 'application/json' -Body $body; $out += "$n $($job.id)"; Start-Sleep 12 }
 catch { $out += "$n ERR $($_.Exception.Message) $($_.ErrorDetails.Message)" }
}
$out | Add-Content C:\AI\_claude\studio_import_jobs.txt; $out
