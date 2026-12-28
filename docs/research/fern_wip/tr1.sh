cd /home/user/land
python3 tools/check.py -v > build/c0.log 2>&1; tail -1 build/c0.log; grep MATCH build/c0.log | grep -oE '^[0-9a-f]{8}' | sort -u > $S/m_now.txt; wc -l < $S/m_now.txt
cp $S/qout/*.cpp src/game/; cat $S/qsyms.txt >> config/symbols.txt
python3 tools/check.py -v > build/c2.log 2>&1; grep "functions match" build/c2.log | cut -c1-200; grep "warning:" build/c2.log | cut -c1-200 | head -30
grep MATCH build/c2.log | grep -oE '^[0-9a-f]{8}' | sort -u > $S/m_new.txt; echo lost $(comm -23 $S/m_now.txt $S/m_new.txt | tr '\n' ' '); echo gained $(comm -13 $S/m_now.txt $S/m_new.txt | wc -l)
echo TRDONE
