#!/usr/bin/env bash
OUT=/mnt/c/AI/_claude/st_out; mkdir -p $OUT; LOG=$OUT/batch_w05.log
for n in purple-worm_w05; do
  echo "== $n $(date -u)" >> $LOG
  ~/tools/skintokens_rig.sh /mnt/c/AI/_claude/st_in/$n.glb $OUT/${n}_skintokens.glb >> $LOG 2>&1
done
echo "== BATCH DONE $(date -u)" >> $LOG
