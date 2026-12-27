# staging on top of land2: reflection, hand initialisers, docs, full check (all in /home/user/land)
M=/home/user/White-Knight-Chronicles-2-JP-Byte-Match
cd /home/user/land || exit 1
git clean -fdq src/hkrefl; cp $M/tools/hkrefl.py tools/; python3 tools/hkrefl.py | tail -1
sed 's/extern Q g; Q g(/extern Q g_00c8ab28; Q g_00c8ab28(/' $S/extra/hkt_init_00c8ab28.cpp > src/game/hkt_sing_00c8ab28.cpp
sed 's/extern const hkTypeInfo TI; const hkTypeInfo TI(/extern const hkTypeInfo TI_00c916b8; const hkTypeInfo TI_00c916b8(/' $S/extra/hkt_init_00c916b8.cpp > src/game/hkt_sing_00c916b8.cpp
n=$(grep -n "^src/game/hkt_setref.cpp" config/flags.txt | cut -d: -f1); sed -i "${n}{h;r $S/fl.txt
}" config/flags.txt
for a in 00c8ab28 00c916b8; do echo "$a src/game/hkt_sing_$a.cpp:._Z41__static_initialization_and_destruction_0ii"; done >> config/symbols.txt
echo "00c8ab74 src/game/hkt_sing_00c8ab28.cpp:._GLOBAL__I_g_00c8ab28
00c91734 src/game/hkt_sing_00c916b8.cpp:._GLOBAL__I_TI_00c916b8" >> config/symbols.txt
python3 $S/docs08.py; cp $S/hj.py $S/hd.py $S/gg.py $S/base.body tools/research/fast/
sed -i "s#^L='/home/user/land/'#L=os.environ.get('WKC2_ROOT','.')+'/'#" tools/research/fast/hd.py
git show origin/main:config/symbols.txt > /dev/null; python3 tools/check.py -v > build/c2.log 2>&1; grep "functions match" build/c2.log; grep "warning:" build/c2.log | cut -c1-200 | head
grep MATCH build/c2.log | grep -oE '^[0-9a-f]{8}' | sort -u > $S/m_c2.txt; wc -l < $S/m_c2.txt; comm -23 $S/m_now.txt $S/m_c2.txt | head
