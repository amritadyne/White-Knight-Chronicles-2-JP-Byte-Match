S=$1; k=$2; cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match; export S PYTHONPATH=tools:$S MXT=60 RND=30 NP=120 FL=-O2
ls $S/ut/*.cpp | awk -v k=$k 'NR%2==k' | while read f; do python3 $S/mix.py $f; done > $S/ut_$k.out 2>&1
