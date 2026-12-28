# qadd.sh ADDR FILE PREFIX FLAGS: verify and queue
a=$1; f=build/try/$3_$a.cpp; cp $2 $f 2>/dev/null; python3 $S/stubx.py $f; r=$(python3 tools/try.py $f $4 $5 $6 2>&1 | grep "^$a" | head -1); echo "$r"
case "$r" in *MATCH*) cp $f $S/qout/$3_$a.cpp; y=$(grep -oE '^// as \.\S+ '$a $f | awk '{print $3}'); sed -i "/^$a /d" $S/qsyms.txt; echo "$a src/game/$3_$a.cpp:$y" >> $S/qsyms.txt;; esac
