for a in $1 $(($1+120)) $(($1+240)) $(($1+360)); do python3 $S/u2/pade.py 00b9e8e8 $a $((a+120)) $S/dl_ffi/dl_mB.c > $S/pad_r$a.out 2>&1; done
