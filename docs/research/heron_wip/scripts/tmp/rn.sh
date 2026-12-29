# rn.sh SCRIPT K... : run in parallel, print first 28 differing lines each
f=$1; shift
for k in "$@"; do timeout 105 python3 /tmp/claude-0/$f.py $k > /tmp/claude-0/no_$k.txt 2>&1 & done; wait
for k in "$@"; do cut -c1-110 /tmp/claude-0/no_$k.txt | grep -v "std rS\|ld rS\|\.long" | head -${L:-30}; done
