cd /home/user/land; while [ $(date -u +%H) = 23 ]; do sleep 5; done
python3 tools/land.py "the sorted cache's insert and reserve, 28 functions of 1.2-3.4 KB (Fern)" > build/land.out 2>&1; tail -1 build/land.out
