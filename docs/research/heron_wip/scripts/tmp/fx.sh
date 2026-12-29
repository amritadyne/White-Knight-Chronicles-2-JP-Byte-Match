cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
for a in "$@"; do f=$(sed -n 's,^// flags: ,,p' build/heron/uk/$a.cpp|head -1); bash /tmp/claude-0/wf.sh "$f" $a; done
