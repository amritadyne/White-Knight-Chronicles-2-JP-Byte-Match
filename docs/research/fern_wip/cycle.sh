cd /home/user/land; git checkout -q -- src config progress; git clean -fdq src
cat $S/hand_syms.txt >> config/symbols.txt
B=${BASE:-build/check_base26.log}
cp /home/user/White-Knight-Chronicles-2-JP-Byte-Match/include/wkc2_ref.h include/; cp $S/hand/*.cpp src/game/ 2>/dev/null
PYTHONPATH=tools python3 $S/inst.py $B "$@"; rm -f build/check.log
(sh tools/lift_all.sh python3 && python3 tools/port_usa.py --write && python3 tools/check.py -v > build/check.log) > $S/cyc.log 2>&1; echo CYCLEDONE; tail -1 build/check.log; grep warning: build/check.log | head -3; sh tools/research/lost.sh $B build/check.log | cut -c1-400
if [ -n "$CLONE" ]; then python3 tools/clone.py | tail -3; (sh tools/lift_all.sh python3 && python3 tools/port_usa.py --write && python3 tools/check.py -v > build/check.log) >> $S/cyc.log 2>&1; echo CLONED; tail -1 build/check.log; grep warning: build/check.log | head -3; sh tools/research/lost.sh $B build/check.log | cut -c1-400; fi
