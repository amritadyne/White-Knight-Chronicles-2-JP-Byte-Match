cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match; export PYTHONPATH=tools:$S:$S/u2 ONLY=00b9e8e8
for x in $@; do SRC=$S/dl_ffi/dl_g$x.c python3 $S/u2/full.py $S/fh$x.txt 1 1500 7 "[[0,n] for n in range(256,1300)]"; done
