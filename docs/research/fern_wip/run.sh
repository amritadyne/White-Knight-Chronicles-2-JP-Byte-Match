# run.sh N secs : build + run a batch, short output
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
python3 $S/dedup.py $S/$1.body; python3 $S/mk.py $S/$1.py < $S/$1.body
timeout ${3:-118} python3 $S/$1.py $2 > $S/$1.out 2>&1
echo "KEPT: $(grep KEPT $S/$1.out | cut -c6-13 | tr '\n' ' ')"
sed -E "s/'_bc'.*'_rd': [0-9],?//" $S/$1.out | grep -v "^$\|KEPT" | cut -c1-${CW:-260} | head -c ${MX:-9000}; date -u +%T
