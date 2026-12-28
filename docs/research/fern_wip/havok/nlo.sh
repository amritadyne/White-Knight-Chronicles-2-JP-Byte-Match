f=$1; a=$(basename $f .cpp); a=${a#so_}
mkdir -p build/try/nlo; cp $f build/try/nlo/$a.cpp
b=$(python3 tools/try.py build/try/nlo/$a.cpp -O3 -fno-strict-aliasing -fno-exceptions 2>&1|tail -1)
case "$b" in *MATCH*) exit;; esac
for x in -fno-loop-optimize -fno-gcse -fno-tree-pre -fno-tree-loop-optimize "-fno-schedule-insns" -fno-tree-dominator-opts -fno-thread-jumps; do c=$(python3 tools/try.py build/try/nlo/$a.cpp -O3 -fno-strict-aliasing -fno-exceptions $x 2>&1|tail -1); echo "$x | $b | $c"; done
