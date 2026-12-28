# q2.sh ADDR1 ADDR2 FILE [PREFIX] [FLAGS]: verify and queue ADDR1 and its twin (C1->C2, D1->D2) from one file
A=$1; B=$2; F=$3; P=${4:-hkt}; FL=${5:--O3 -fno-strict-aliasing -fno-exceptions}
Y=$(grep '^// as \.' $F | tail -1 | sed 's/.* as \.\([^ ]*\) .*/\1/'); Z=$(echo $Y | sed 's/C1E/C2E/; s/D1E/D2E/')
[ "$Y" = "$Z" ] && { echo same name; exit 1; }
f=build/try/${P}_$A.cpp; grep -v '^// as' $F > $f; python3 $S/stubx.py $f; printf '// as .%s %s\n// as .%s %s\n' "$Y" $A "$Z" $B >> $f
r=$(python3 tools/try.py $f $FL 2>&1 | grep "^$A\|^$B"); echo "$r"
[ $(echo "$r" | grep -c MATCH) = 2 ] || exit 1
cp $f $S/qout/; sed -i "/^$A /d;/^$B /d" $S/qsyms.txt; echo "$A src/game/${P}_$A.cpp:.$Y" >> $S/qsyms.txt; echo "$B src/game/${P}_$A.cpp:.$Z" >> $S/qsyms.txt
