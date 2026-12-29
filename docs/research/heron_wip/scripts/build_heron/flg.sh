# flg.sh DIR ADDR.. : tries flag sets on templates (first/best version of each)
d=build/try/$1; shift; mkdir -p build/try/flg; rm -rf build/try/flg/x_*; 
for a in "$@"; do i=0; while read -r fl; do i=$((i+1)); o=build/try/flg/${a}_$i.cpp; grep -v "^// flags" $d/$a.cpp | sed "1a // flags: $fl" > $o; r=$(timeout 60 python3 tools/research/tpl.py $o 2>&1 | grep "/1 match" | head -1); echo "$r | $fl"; done <<'F' | sort -t/ -k3 | grep -o "[0-9]/1.*" | awk '{print}' | sed "s/^/$a /" | sort -t/ -k3 -g | head -3
-O2
-O3
-O1
-Os
-O2 -fno-schedule-insns
-O2 -fno-schedule-insns2
-O2 -fno-crossjumping
-O2 -fno-gcse
-O2 -fno-ivopts
-O2 -fno-strict-aliasing
-O2 -fno-tree-pre
-O2 -fno-tree-ter
-O2 -fno-tree-fre
-O2 -fno-reorder-blocks
-O2 -fno-tree-dominator-opts
-O2 -fno-regmove
-O2 -fno-cse-follow-jumps
-O2 -fno-if-conversion
F
done
