mkdir -p $S/qout $S/gm_x
for a in 00bb34e4 00bb392c; do grep -v "^// as" $S/gm/u2_$a.cpp > $S/qout/sg_$a.cpp; mv $S/gm/u2_$a.cpp $S/gm_x/; done
