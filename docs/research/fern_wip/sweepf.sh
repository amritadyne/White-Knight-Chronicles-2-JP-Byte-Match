while pgrep -f "pad.py 00b9e8e8" >/dev/null; do sleep 3; done
for a in 1120 1420 1720 2020 2320 2620 2920; do python3 $S/u2/pad.py 00b9dac4 $a $((a+300)) $S/dl_ffi/dl_f1.c > $S/pad_f$a.out 2>&1; done
