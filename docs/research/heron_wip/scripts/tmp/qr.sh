#!/bin/bash
# queue runner: takes addresses from /tmp/claude-0/qr.txt one by one: stx 60 s, then mix 150 s, then clean+fx
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
while :; do a=$(head -1 /tmp/claude-0/qr.txt); [ -z "$a" ] && { sleep 30; continue; }
sed -i 1d /tmp/claude-0/qr.txt
[ -f build/try/ti/done/$a.cpp ] && continue
timeout 110 python3 build/heron/stx.py $a 60 2>&1 | tail -1 >> /tmp/claude-0/qr.log
[ -f build/try/ti/done/$a.cpp ] && { echo "DONE $a" >> /tmp/claude-0/qr.log; continue; }
NS=1 CH=2 W=1 J=2 timeout 200 python3 build/heron/mix.py 1 500000 120 $a 2>&1 | grep "^$a" >> /tmp/claude-0/qr.log
python3 build/heron/clean.py $a >/dev/null 2>&1; bash /tmp/claude-0/fx.sh $a 2>&1 | grep EXACT >> /tmp/claude-0/qr.log
done
