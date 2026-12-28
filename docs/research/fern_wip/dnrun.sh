for m in v 1; do for k in 0 1 2 3; do DV=$m python3 $S/dnb.py 5400 $k/4 a1ff20 c80000 24 > $S/dnm_$m$k.log 2>&1 & done; wait; done
