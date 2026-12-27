S=$1; k=$2; cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match; export S PYTHONPATH=tools:$S MXT=60 RND=16 NP=120
awk -v k=$k 'NR%2==k' $S/mixl2.txt | while read a f; do FL="$f" python3 $S/mix.py $S/best/$a.cpp; done > $S/mix2_$k.out 2>&1
