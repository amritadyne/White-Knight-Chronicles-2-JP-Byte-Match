#!/bin/sh
# Unpruned lift and check into build/check_unpruned.log (permute.py's and
# deltas.py's input), with compile failures pruned in up to six rounds.
# Rewrites src/lift: restore afterwards with
#   git checkout -- src config progress && git clean -fd src/lift
PY=${1:-python3}
rm -f build/lift_pruned.txt
$PY tools/lift.py > /dev/null && $PY tools/check.py -v > build/check_unpruned.log
for round in 1 2 3 4 5 6; do
  [ "$(grep -c 'compile failed' build/check_unpruned.log)" = 0 ] && break
  $PY tools/lift.py --prune-errors build/check_unpruned.log > /dev/null && $PY tools/check.py -v > build/check_unpruned.log
done
tail -1 build/check_unpruned.log
