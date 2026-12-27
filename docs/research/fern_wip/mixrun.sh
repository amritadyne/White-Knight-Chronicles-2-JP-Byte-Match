S=$1; k=$2; cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match; export S PYTHONPATH=tools:$S MXT=45 RND=12 NP=120
awk -v k=$k 'NR%4==k' $S/mixl.txt | while read a f; do FL="$f" python3 $S/mix.py $S/best/$a.cpp; done > $S/mix_$k.out 2>&1
