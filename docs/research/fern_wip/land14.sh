S=/tmp/claude-0/s/551377546439/scratchpad; export S
cd /home/user/land && git checkout -q -- . && git clean -fdq src && git fetch -q && git checkout -q --detach origin/main || exit 1
python3 tools/check.py -v > build/check.log 2>&1; tail -n 1 build/check.log
grep MATCH build/check.log | grep -oE '^[0-9a-f]{8}' | sort -u > $S/m_now.txt; wc -l < $S/m_now.txt
rm -f $S/hand/*.cpp $S/hand_syms.txt
python3 $S/dtcp14.py | tail -1
cp $S/hand/*.cpp $S/pl/sg_*.cpp src/game/; for f in $S/pl/o0_*.cpp; do cp $f src/game/o0/$(basename $f | cut -c4-); done
for f in $S/gm/hk3_*.cpp; do grep -q '^// as' $f || cp $f src/game/; done
cat $S/hand_syms.txt >> config/symbols.txt
grep -q 'src/game/x2_' config/flags.txt || sed -i 's#^src/game/o3_\*\.cpp -O3$#&\nsrc/game/x2_*.cpp -O2 -fno-exceptions#' config/flags.txt
for f in $S/permnew/*.cpp; do cp $f src/perm/; done
git apply --3way $S/permute_const_globals.diff && git reset -q
python3 tools/check.py -v > build/c2.log 2>&1; tail -n 1 build/c2.log; grep -c "warning:" build/c2.log; grep "warning:" build/c2.log | cut -c1-200 | head -30
grep MATCH build/c2.log | grep -oE '^[0-9a-f]{8}' | sort -u > $S/m_new.txt; echo lost $(comm -23 $S/m_now.txt $S/m_new.txt | tr '\n' ' '); echo gained $(comm -13 $S/m_now.txt $S/m_new.txt | wc -l)
for a in $(ls $S/hand $S/gm | grep -oE '[0-9a-f]{8}' | sort -u); do grep -q "^$a" $S/m_new.txt || echo miss $a; done
