# puts the new hand matches into the landing tree and checks them
cd /home/user/land; rm -f $S/hand/*.cpp $S/hand_syms.txt
git clean -fdq src/game; git checkout -q config/symbols.txt; [ -f $S/extra.sh ] && sh $S/extra.sh
python3 $S/dtcp.py | tail -1; cp $S/hand/*.cpp src/game/; cat $S/hand_syms.txt >> config/symbols.txt
python3 tools/check.py -v > build/c1.log 2>&1; grep "functions match" build/c1.log; grep "warning:" build/c1.log | cut -c1-200| head
for a in $(ls $S/hand | grep -oE '[0-9a-f]{8}'); do grep -q "^$a.*MATCH" build/c1.log || echo miss $a; done
