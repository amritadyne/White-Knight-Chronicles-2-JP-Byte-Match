S=/tmp/claude-0/s/551377546439/scratchpad; export S
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match; rm -f $S/hand/*.cpp; (cd /home/user/land; python3 $S/dtcp18.py | tail -1)
export PYTHONPATH=tools:$S; python3 $S/fixnop.py $(ls $S/hand/o3_*.cpp $S/hand/sg_*.cpp $S/hand/sn_*.cpp 2>/dev/null)
cd /home/user/land; git checkout -q config/symbols.txt; cat $S/hand_syms.txt >> config/symbols.txt; git clean -fdq src/game; cp $S/hand/*.cpp src/game/ 2>/dev/null; cp $S/lnd/*.c src/game/ 2>/dev/null; cp $S/qout/*.cpp src/game/; cat $S/qsyms.txt >> config/symbols.txt; cp $S/lnd/*.h $S/inc/*.h include/ 2>/dev/null; for c in $S/gm/oz_*.c; do [ -f $c ] && cp $c src/game/o0/fn_$(basename $c .c | cut -c4-).c; done
python3 tools/check.py -v > build/c2.log 2>&1; grep "functions match" build/c2.log | cut -c1-200; grep "warning:" build/c2.log | cut -c1-200 | head -30
grep MATCH build/c2.log | grep -oE '^[0-9a-f]{8}' | sort -u > $S/m_new.txt; echo lost $(comm -23 $S/m_now.txt $S/m_new.txt | tr '\n' ' '); echo gained $(comm -13 $S/m_now.txt $S/m_new.txt | wc -l)
for a in $(ls $S/hand $S/gm | grep "cpp" | grep -oE '[0-9a-f]{8}' | sort -u); do grep -q "^$a.*MATCH" build/c2.log || grep "^$a" build/c2.log | cut -c1-80; done
