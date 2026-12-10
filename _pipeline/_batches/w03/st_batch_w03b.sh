#!/usr/bin/env bash
OUT=/mnt/c/AI/_claude/st_out; mkdir -p $OUT; LOG=$OUT/batch_w03b.log
while ! grep -q 'DONE clay-golem,frost-giant,hezrou' /mnt/c/AI/_claude/w01_rig_results.txt; do sleep 30; done
for n in owlbear_w03 gargoyle_w03; do
  echo "== $n $(date -u)" >> $LOG
  ~/tools/skintokens_rig.sh /mnt/c/AI/_claude/st_in/$n.glb $OUT/${n}_skintokens.glb >> $LOG 2>&1
done
echo "== BATCH DONE $(date -u)" >> $LOG
