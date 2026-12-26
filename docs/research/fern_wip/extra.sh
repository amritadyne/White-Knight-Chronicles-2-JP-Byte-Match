grep -q 'src/game/u2_' config/flags.txt || sed -i 's#^src/game/o3_\*\.cpp -O3$#&\nsrc/game/u2_*.cpp -O2 -fno-optimize-sibling-calls#' config/flags.txt
