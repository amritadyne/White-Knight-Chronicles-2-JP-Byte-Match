# ls2.sh ADDR... : compact listing + callees
for a in "$@"; do echo "=== $a"; python3 $S/lst.py $a | sed 's/clrldi/zx/g; s/ # [0-9a-f]*//g' | sed 's/std r[0-9]*,[0-9]*(r1);//g;s/ld r[0-9]*,[0-9]*(r1);//g'; echo; done | head -c ${LIM:-24000}
