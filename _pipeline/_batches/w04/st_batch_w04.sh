#!/usr/bin/env bash
OUT=/mnt/c/AI/_claude/st_out; mkdir -p $OUT; LOG=$OUT/batch_w04.log
while ! grep -q 'BATCH DONE' $OUT/batch_w03b.log 2>/dev/null; do sleep 30; done
for n in umber-hulk_w04 hydra_w04 worg_w04; do
  echo "== $n $(date -u)" >> $LOG
  ~/tools/skintokens_rig.sh /mnt/c/AI/_claude/st_in/$n.glb $OUT/${n}_skintokens.glb >> $LOG 2>&1
done
echo "== BATCH DONE $(date -u)" >> $LOG
