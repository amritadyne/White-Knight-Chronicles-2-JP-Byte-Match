# side-by-side differing lines of a kept draft: nd.sh ADDR [N]
f=""; for x in $S/keep/hj_$1.cpp $S/keep/near_$1.cpp $S/hp/so_$1.cpp $S/best/so_$1.cpp $S/best/$1.cpp; do [ -f $x ] && { f=$x; break; }; done; [ -z "$f" ] && { echo "== $1 none"; exit; }
y=$(grep "// as .*$1" $f | sed "s/.*as \.//;s/ .*//" | tail -1); { grep -q wkc2.h $f || printf "#include \"wkc2.h\"\n#include <altivec.h>\n"; cat $f; } > build/try/nd_$1.cpp
echo "== $1 $(basename $(dirname $f))/$(basename $f) $(python3 tools/try.py build/try/nd_$1.cpp -O3 -fno-strict-aliasing -fno-exceptions 2>&1 | grep "$1" | head -1 | cut -c1-60)"
python3 $S/sbs.py $1 $y build/try/nd_$1.cpp 2>/dev/null | grep '\*' | head -${2:-8} | cut -c1-100
