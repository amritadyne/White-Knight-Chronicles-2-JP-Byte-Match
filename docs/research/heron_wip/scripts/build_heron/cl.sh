# climb the given templates of a folder: cl.sh DIR SECONDS LINES ADDR...
d=$1; t=$2; n=$3; shift 3; L=""; for a in "$@"; do rm -f "${d:?}/$a.state" "${d:?}/$a.cpp.state"; L="$L $d/$a.cpp"; done
WKC2_JOBS=4 timeout 280 python3 tools/research/climb.py $L -t $t -r 8 -s 50 -d > build/heron/u.out 2>&1
grep -v "^  \|round" build/heron/u.out | awk '/match|%/{n=0} {if(n++<'$n') print}' | cut -c1-120; date -u +%H:%M
