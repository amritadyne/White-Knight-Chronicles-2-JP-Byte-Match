cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
for a in "$@"; do echo "== $a"; python3 /tmp/claude-0/fd.py build/heron/uk/$a.cpp 9000 | cut -c1-78 | sed 's/   */  /g'| grep '^\*' | grep -v 'std r\|ld r[0-9]*,[0-9]*(r1)' | head -${H:-24}; done
