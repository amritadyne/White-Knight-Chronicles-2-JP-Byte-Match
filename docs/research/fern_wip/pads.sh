cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match; S=/tmp/claude-0/s/551377546439/scratchpad; export PYTHONPATH=tools
for x in "001f1e80 build/try/lk/001f1e80_c.cpp" "001f2084 build/try/lk/001f2084_c.cpp" "001f2288 build/try/lk/001f2288_c.cpp" "001f2984 build/try/lk/001f2984_001f276c.cpp" "001f2984 $S/look_001f2984.cpp"; do set -- $x; python3 $S/pad.py $1 $2 $S/ok/$1.cpp 480; done
