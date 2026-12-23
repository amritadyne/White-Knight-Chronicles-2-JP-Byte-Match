S=/tmp/claude-0/s/551377546439/scratchpad
for a in 0050655c 00504d84 005083fc 00508658 00504af8 00506ff0 0050794c 0050255c 005022e8 004faa58 00501488 00502050 00504fdc; do
 [ -f $S/pad/$a.cpp ] && continue
 echo "$a $(ADDR=$a python3 $S/climb.py $a $S/g_fn.py $S/cc_$a.cpp 2.5 | tail -1)"; done
for x in "001f1e80 64 inc" "001f2084 92 inc" "001f2288 120 inc" "001f2554 232 call" "001f2984 176 call" "001f2b9c 376 call" "001f32f8 316 call" "001f3510 288 call"; do set -- $x
 echo "$1 $(ADDR=$1 OFF=$2 AD=$3 python3 $S/climb.py $1 $S/g_look3.py $S/look_$1.cpp 2.5 | tail -1)"; done
