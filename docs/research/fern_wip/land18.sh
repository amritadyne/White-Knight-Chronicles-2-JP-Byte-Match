S=/tmp/claude-0/s/551377546439/scratchpad; export S
cd /home/user/land && git checkout -q -- . && git clean -fdq src && git fetch -q && git checkout -q --detach origin/main || exit 1
python3 tools/check.py -v > build/check.log 2>&1; tail -n 1 build/check.log
grep MATCH build/check.log | grep -oE '^[0-9a-f]{8}' | sort -u > $S/m_now.txt; wc -l < $S/m_now.txt
cp $S/m_now.txt $S/m_land14.txt
