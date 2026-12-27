cd /home/user/land; while [ $(date -u +%H) -lt 22 ]; do sleep 2; done
python3 tools/land.py "MSG" > build/land.out 2>&1
