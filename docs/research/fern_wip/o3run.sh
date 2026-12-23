cd /home/user/bmtree
python3 tools/lift.py > /dev/null && python3 tools/check.py -v > build/check_unpruned.log 2>/dev/null
for r in 1 2 3; do
  [ "$(grep -c 'compile failed' build/check_unpruned.log)" = 0 ] && break
  python3 tools/lift.py --prune-errors build/check_unpruned.log > /dev/null && python3 tools/check.py -v > build/check_unpruned.log 2>/dev/null
done
grep "functions match" build/check_unpruned.log | tail -1
