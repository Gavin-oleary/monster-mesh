& powershell -NoProfile -ExecutionPolicy Bypass -File Z:\creatures-monsters\_pipeline\tools\finish_wave.ps1 -Wave w05 -Ver v002 -Only wolf -Job spark_pixal_a1 -Yaw 180
Copy-Item Z:\creatures-monsters\_pipeline\_batches\w05\finish_v002.log Z:\creatures-monsters\_pipeline\_batches\w05\finish_v002_wolf.log
& powershell -NoProfile -ExecutionPolicy Bypass -File Z:\creatures-monsters\_pipeline\tools\finish_wave.ps1 -Wave w05 -Ver v002 -Only purple-worm -Job spark_pixal_a1 -Yaw 90
'W05_V002_DONE' | Add-Content Z:\creatures-monsters\_pipeline\_batches\w05\finish_v002_wolf.log
