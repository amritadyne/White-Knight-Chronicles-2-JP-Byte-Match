# ixall.sh K: ixp.py over every open near source (3 parts)
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
awk -v k=$1 'NR%3==k' $S/ixl.txt | while read a f fl; do timeout 60 python3 $S/ixp.py $a $f "$fl" 2>&1 | grep -- '->' | awk '{gsub(/[(,]/,"",$2); gsub(/[(,]/,"",$5); if ($5+0<$2+0) print}' ; done > $S/ixall_$1.out; echo done >> $S/ixall_$1.out
