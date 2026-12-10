#!/usr/bin/env bash
OUT=/mnt/c/AI/_claude/st_out; mkdir -p $OUT; LOG=$OUT/batch_w18.log
while ! grep -q 'DONE bone-naga,atropal' /mnt/c/AI/_claude/w01_rig_results.txt 2>/dev/null; do sleep 30; done
for n in giant-venomous-snake_w18; do
  echo "== $n $(date -u)" >> $LOG
  ~/tools/skintokens_rig.sh /mnt/c/AI/_claude/st_in/$n.glb $OUT/${n}_skintokens.glb >> $LOG 2>&1
done
echo "== BATCH DONE $(date -u)" >> $LOG
