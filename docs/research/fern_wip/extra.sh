grep -q 'src/game/u2_' config/flags.txt || sed -i 's#^src/game/o3_\*\.cpp -O3$#&\nsrc/game/u2_*.cpp -O2 -fno-optimize-sibling-calls#' config/flags.txt
cp /tmp/claude-0/s/551377546439/scratchpad/rj.py /tmp/claude-0/s/551377546439/scratchpad/h0.py /tmp/claude-0/s/551377546439/scratchpad/tyord.py /tmp/claude-0/s/551377546439/scratchpad/ce.py tools/research/fast/
grep -q 'rj.py' tools/research/fast/README.md || cat /tmp/claude-0/s/551377546439/scratchpad/fast_readme.txt >> tools/research/fast/README.md
grep -q 'src/game/hk3_' config/flags.txt || sed -i 's#^src/game/o3_\*\.cpp -O3$#&\nsrc/game/hk3_*.cpp -O3 -fno-strict-aliasing -fno-exceptions#' config/flags.txt
cp $S/lvl.py tools/research/fast/lvl.py
