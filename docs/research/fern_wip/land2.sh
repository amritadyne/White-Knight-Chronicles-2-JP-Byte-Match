cd /home/user/land && git checkout -q -- . && git fetch -q && git checkout -q --detach origin/main || exit 1
grep MATCH build/check.log | grep -oE '^[0-9a-f]{8}' | sort -u > $S/m_now.txt; wc -l < $S/m_now.txt
sh $S/stage.sh 2>&1 | tail -15
