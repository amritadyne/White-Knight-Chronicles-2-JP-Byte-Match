q() { [ -f $S/qs_$1.txt ] || python3 $S/u2/qn.py $1 $2 $3; }
for f in base jin; do
q 00e6be80 3 $f; q 00e6be80 0 $f; q 00e75698 2 $f; q 00e00a60 18 $f; q 00e00a60 11 $f; q 00d32830 2 $f; q 00d31e38 7 $f; q 00d31e38 17 $f; q 00da65c8 2 $f; q 00da65c8 5 $f; q 00fc4598 2 $f; q 00fc4598 5 $f; q 00da08e8 0 $f; q 00da08e8 3 $f; q 00d33038 2 $f; q 00d33038 5 $f; q 00dfa410 2 $f; q 00dfa410 5 $f; q 00e045b8 3 $f; q 00e045b8 10 $f; q 00e045b8 13 $f; q 00e75698 5 $f
done
