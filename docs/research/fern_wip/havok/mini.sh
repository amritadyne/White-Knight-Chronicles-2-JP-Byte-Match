# mini.sh FILE ADDR "FLAGS": undo the walk's cosmetic changes one by one, keep each that still matches (in FILE)
f=$1; a=$2; F=${3:--O3 -fno-strict-aliasing -fno-exceptions}; z=build/try/mini_$a.cpp
r(){ python3 - "$1" "$2" $f $z <<'P' || return
import sys
s=open(sys.argv[3]).read()
if sys.argv[1] not in s: sys.exit(1)
open(sys.argv[4],'w').write(s.replace(sys.argv[1],sys.argv[2]))
P
python3 tools/try.py $z $F 2>&1 | grep "^$a" | grep -q MATCH && cp $z $f && echo "ok: $1"; }
while IFS='|' read x y; do r "$x" "$y"; done <<'P'
 __attribute__((pure))|
 throw()|
long |int |
(void*)p,|p,
!(!(!(|!((
P
