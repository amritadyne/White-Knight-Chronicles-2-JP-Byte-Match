S=/tmp/claude-0/s/551377546439/scratchpad
r(){ ADDR=$1 OFF=$2 AD=$3 python3 $S/climb.py $1 $S/g_look2.py $S/look_$1.cpp $4 | tail -1 | sed "s/^/$1 /"; }
T=${T:-1.5}
for x in "001f1e80 64" "001f2084 92" "001f2288 120"; do r $x inc $T; done
for x in "001f2554 232" "001f276c 204" "001f2984 176" "001f2b9c 376" "001f2db4 348" "001f2fcc 148" "001f32f8 316" "001f3510 288"; do r $x call $T; done
