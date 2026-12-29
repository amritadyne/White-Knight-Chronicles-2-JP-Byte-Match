cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
for a in "$@"; do python3 /tmp/claude-0/ls.py $a | sed 's/clrldi \(r[0-9]*\),\(r[0-9]*\),32/ext \1,\2/g'; echo; done
