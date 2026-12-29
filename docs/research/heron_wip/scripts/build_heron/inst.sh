# inst.sh POOLDIR SRCDIRS... : installs new done templates, checks
P=build/try/$1; shift; mkdir -p $P; for d in "$@"; do for f in build/try/$d/done/*.cpp; do b=pair_$(basename $f); [ -e src/game/$b ] || cp $f $P/$b; done; done; ls $P | wc -l
python3 tools/research/tpl.py $P/*.cpp -i > build/heron/inst.out 2>&1; grep -c installed build/heron/inst.out
python3 tools/check.py -v > build/check.log; grep -A1 warning: build/check.log | cut -c1-200; tail -1 build/check.log
awk '/MATCH/{print $1}' build/check_base.log | sort -u > build/heron/a; awk '/MATCH/{print $1}' build/check.log | sort -u > build/heron/b
echo lost $(comm -23 build/heron/a build/heron/b | tr '\n' ' ') new $(comm -13 build/heron/a build/heron/b | wc -l)
