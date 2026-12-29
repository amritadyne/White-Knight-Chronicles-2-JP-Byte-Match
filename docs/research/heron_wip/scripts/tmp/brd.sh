cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
F=$(sed -n 's,^// flags: ,,p' build/heron/uk/$1.cpp); python3 tools/try.py build/heron/uk/$1.cpp -d $F 2>&1 | grep -vE 'REL24|TOC16|nop|sdata' | awk -F'|' '{a=$1; b=$2; sub(/^[~! ]* /,"",a); sub(/^ /,"",b); split(a,x," "); split(b,y," "); if (x[1]!=y[1]) print}' | head -${2:-20}
