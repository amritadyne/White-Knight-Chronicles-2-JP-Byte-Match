cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
for a in "$@"; do grep -q "^$a" /tmp/claude-0/s/mt && continue; [ -f build/try/ti/done/$a.cpp ] && continue; echo "# $a"; timeout 100 python3 build/heron/stx.py $a ${S:-45} 2>&1 | tail -3 | cut -c1-300; done
