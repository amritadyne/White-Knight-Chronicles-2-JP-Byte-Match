# land2 plus the reflection files and hand-written initializers
S=/tmp/claude-0/s/551377546439/scratchpad
rm -f /home/user/land/src/hkrefl/hand_*.cpp; cd /home/user/land && git clean -fdq src/hkrefl
sh $S/land2.sh > $S/st.out 2>&1; tail -n 3 $S/st.out
cp $S/hkrefl_new2.py tools/hkrefl.py
for f in $S/hi/*.cpp; do a=$(basename $f .cpp); cp $f src/hkrefl/hand_$a.cpp; sed -i '/^\/\/ as \|^\/\/ flags/d' src/hkrefl/hand_$a.cpp; echo "$a src/hkrefl/hand_$a.cpp:._Z41__static_initialization_and_destruction_0ii" >> config/symbols.txt; done
PYTHONPATH=tools python3 tools/hkrefl.py $(cat $S/hr.new) | tail -n 1
sh $S/sibadd.sh
python3 tools/check.py -v > build/c2.log; tail -n 1 build/c2.log; grep warning: build/c2.log | head -5
