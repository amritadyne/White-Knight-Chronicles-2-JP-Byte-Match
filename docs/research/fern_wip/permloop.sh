cd /home/user/bmtree
for q in $S/pq.[0-9]*; do
  WKC2_JOBS=3 WKC2_PERM_ADDRS=$q python3 tools/permute.py build/check_unpruned.log 2>&1 | grep -E "functions match|variants of|Error" | tail -2 >> build/permo3.log
  echo "$q $(date +%H:%M)" >> build/permo3.log
done
