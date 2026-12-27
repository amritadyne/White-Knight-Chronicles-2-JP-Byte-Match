# dd.sh NAME ADDR...: the unified diff run.sh prints, in full, for the best source in keep/
for a in "$@"; do echo "== $a"; python3 $S/udiff.py $a; done
