# ch1.sh MAX: one pass of every variant tool over the open near misses (score <= MAX), 3 workers; improvements merged after each tool
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match; export PYTHONPATH=tools:$S:$S/u2 MAX=$1 LST=$S/open.txt
for r in 1 2 3; do for T in nmb clt pct arn vc dn oc; do
  python3 $S/mko.py $1 > /dev/null
  for k in 0 1 2; do
    case $T in
      nmb|clt|pct|arn) timeout 1500 python3 $S/$T.py 1400 $k/3 > $S/ch_$T$k.out 2>&1 &;;
      vc) (awk -v k=$k 'NR%3==k{print $1}' $S/open.txt | while read a; do timeout 60 python3 $S/vwt.py $a $S/best/$a.cpp 40 $(grep "^$a" $S/open.txt | cut -d' ' -f4-); timeout 60 python3 $S/crf.py $a $S/best/$a.cpp 40 $(grep "^$a" $S/open.txt | cut -d' ' -f4-); done) > $S/ch_$T$k.out 2>&1 &;;
      dn) (awk -v k=$k 'NR%3==k{print $1}' $S/open.txt | while read a; do h=$(printf %x $((16#$a+1))); timeout 45 python3 $S/dnb.py 40 0/1 $a $h 999; done) > $S/ch_$T$k.out 2>&1 &;;
      oc) DUP=1 timeout 3000 python3 $S/oca.py 25 $k/3 2900 > $S/ch_$T$k.out 2>&1 &;;
    esac
  done; wait
  echo "== $r $T $(date -u +%H:%M)"; python3 $S/ub.py
done; done; echo finished
